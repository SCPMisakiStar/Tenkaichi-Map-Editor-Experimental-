_J='off_utx'
_I='value'
_H='kind'
_G='<2I'
_F='<4f'
_E='<I'
_D=None
_C='<3f'
_B=False
_A='refs'
import struct
from dataclasses import dataclass,field
from..bma7 import CollFace,CollMesh,ExEntry,RelKey,RelTrack,Sp1Node,Sp2Sub,Sp2Zone,Sp3Node,SubObject
from..idioma import t as _tr
from.import ctex_BT3 as ctex,vif_BT3 as vif
HDR_SIZE=96
ALIGN=32
SHIFT=2
HDR_FIELDS=[(16,'n_utx',0),(20,_J,1),(24,'n_groups',0),(28,'off_groups',1),(32,'n_sp1',0),(36,'off_sp1',1),(40,'n_parts',0),(44,'off_pbytes',1),(48,'n_rel',0),(52,'off_rel',1),(56,'n_sp2',0),(60,'off_sp2',1),(64,'off_limits',1),(68,'n_ex',0),(72,'off_ex',1),(80,'off_sp3',1),(84,'off_tex',1)]
FLAG_REL=2
NODO_ESTADOS=7
NODO_FRAGMENTOS=8
@dataclass
class Header:
	values:dict=field(default_factory=dict);raw:dict=field(default_factory=dict);global_float:float=.0
	def __getattr__(self,name):
		try:return self.values[name]
		except KeyError:raise AttributeError(name)
@dataclass
class Part:
	group:int;subgroup:int;local:int;index:int;gindex:int;record_off:int;flags:int;word04:int;dl_off:int;dl_size:int;rel_ptr:int;tex_index:int;anim:int=0;dl:object=_D
	@property
	def logic_id(self):return self.group<<20|self.gindex
@dataclass
class SubGroup:
	group:int;index:int;offset:int;tex_index:int;n_parts:int;ptr_list:int;zero:int;tex_copy:int;parts:list=field(default_factory=list)
	@property
	def utx_off(self):return self.zero<<SHIFT if self.zero else 0
@dataclass
class Group:
	index:int;stored:int;n_sub:int;ptr_list:int;subgroups:list=field(default_factory=list);parts:list=field(default_factory=list)
	@property
	def n_parts(self):return len(self.parts)
@dataclass
class UtxEntry:index:int;offset:int;kind:int;n_refs:int;off_refs:int;value:float;refs:list=field(default_factory=list)
@dataclass
class Bma3:
	data:bytes=b'';fmt:str='BT3';header:Header=_D;groups:list=field(default_factory=list);subgroups:list=field(default_factory=list);parts:list=field(default_factory=list);textures:list=field(default_factory=list);sp1:list=field(default_factory=list);sp2:list=field(default_factory=list);sp3:list=field(default_factory=list);rel:list=field(default_factory=list);ex:list=field(default_factory=list);utx:list=field(default_factory=list);limits:list=field(default_factory=list);part_bytes:bytes=b'';anomalies:list=field(default_factory=list)
	def part_by_offset(self,off):return self._by_off.get(off)
	def octree_half(self,depth):return self.header.global_float/2.**(depth+1)
def _i32(b,o):return struct.unpack_from('<i',b,o)[0]
def _u32(b,o):return struct.unpack_from(_E,b,o)[0]
def _f32(b,o):return struct.unpack_from('<f',b,o)[0]
def _u24(b,o):return b[o]|b[o+1]<<8|b[o+2]<<16
def _ptr(v):return-1 if v==4294967295 else v<<SHIFT
def detect(data):
	if len(data)<112:return _B
	if data[0]!=18 or _u24(data,1)!=0:return _B
	if struct.unpack_from('<q',data,4)[0]!=0:return _B
	if struct.unpack_from('>i',data,12)[0]!=-1:return _B
	for(A,C,B)in HDR_FIELDS:
		v=_i32(data,A)
		if v<0:return _B
		if B and v and v<<SHIFT>=len(data):return _B
	return _i32(data,24)>0 and _i32(data,84)>0
def parse(data,load_vertices=True):
	if not detect(data):raise ValueError(_tr('no es un mapa de BT3'))
	m=Bma3(data=data);crudo={name:_i32(data,A)for(A,name,B)in HDR_FIELDS};A={name:crudo[name]<<SHIFT if A else crudo[name]for(B,name,A)in HDR_FIELDS};m.header=Header(A,crudo,_f32(data,76));m.textures=ctex.parse(data,m.header.off_tex);_parse_geometry(m,load_vertices);_parse_part_bytes(m);_parse_sp1(m);_parse_sp3(m);_parse_sp2(m);_parse_rel(m);_parse_ex(m);_parse_utx(m);_revisar_utx(m);_parse_limits(m);m._by_off={p.record_off:p for p in m.parts};return m
def _parse_geometry(m,load_vertices=True):
	N='<HHI';A,G=m.data,m.header
	for B in range(G.n_groups):
		e=G.off_groups+8*B
		if e+8>len(A):m.anomalies.append(f"grupo {B} fuera del archivo");break
		O,K,P=struct.unpack_from(N,A,e);g=Group(B,O,K,P<<SHIFT)
		for C in range(K):
			H=g.ptr_list+16*C
			if H+16>len(A):m.anomalies.append(f"sub-grupo {B}.{C} fuera del archivo");break
			tex,L,Q=struct.unpack_from(N,A,H);M,I=struct.unpack_from(_G,A,H+8);s=SubGroup(B,C,H,tex,L,Q<<SHIFT,M,I)
			if I!=tex:m.anomalies.append(f"sub-grupo {B}.{C}: campos {M}/{I}")
			if not 0<=tex<max(1,len(m.textures)):m.anomalies.append(f"sub-grupo {B}.{C}: textura {tex} fuera de rango")
			for F in range(L):
				E=s.ptr_list+16*F
				if E+16>len(A):m.anomalies.append(f"parte {B}.{C}.{F} fuera del archivo");break
				R=_u24(A,E);flags=A[E+3];D=_u32(A,E+8)<<SHIFT;rel=_u32(A,E+12)<<SHIFT;J=(_u24(A,D)<<4)+32 if 0<D and D+4<=len(A)else 0;p=Part(B,C,F,len(g.parts),R,E,flags,_u32(A,E+4),D,J,rel,tex)
				if D<=0 or D+J>len(A):m.anomalies.append(f"parte {B}.{C}.{F}: geometria en {D:X}")
				else:
					p.dl=vif.parse(A,D,J,load_vertices)
					for a in p.dl.anomalies:m.anomalies.append(f"g{B}.{C} p{F}: {a}")
					if bool(p.flags&FLAG_REL)==p.dl.ext:m.anomalies.append(f"g{B}.{C} p{F}: flags {p.flags:02X} y cabecera extendida no concuerdan")
				s.parts.append(p);g.parts.append(p);m.parts.append(p)
			g.subgroups.append(s);m.subgroups.append(s)
		m.groups.append(g)
	if len(m.parts)!=G.n_parts:m.anomalies.append(f"hdr@0x28 = {G.n_parts} pero se leyeron {len(m.parts)} partes")
def _parse_part_bytes(m):
	A=m.header;n=(A.n_parts+15)//16*16
	if A.off_pbytes>0 and A.off_pbytes+n<=len(m.data):m.part_bytes=m.data[A.off_pbytes:A.off_pbytes+n]
def _parse_sp1(m):
	A,F=m.data,m.header
	for i in range(F.n_sp1):
		e=F.off_sp1+8*i
		if e+8>len(A):m.anomalies.append(f"nodo SP1 {i} fuera del archivo");break
		G,D=struct.unpack_from(_G,A,e);D<<=SHIFT;node=Sp1Node(i,e,i,G,D,0,0)
		for s in range(G):
			B=D+32*s
			if B+32>len(A):m.anomalies.append(f"sub-objeto {i}.{s} fuera del archivo");break
			C,kind=struct.unpack_from('<2H',A,B);E=_u32(A,B+4)<<SHIFT;rel=_u32(A,B+8)<<SHIFT;I=struct.unpack_from(_F,A,B+12);H=SubObject(i,s,B,kind,C,E,I,rel)
			if C and E+4*C<=len(A):H.refs=[_ptr(v)for v in struct.unpack_from(f"<{C}I",A,E)]
			node.subs.append(H)
		m.sp1.append(node)
def _parse_sp3(m):
	B,A=m.data,m.header;E=set()
	def F(off,depth=0):
		A=off
		if A<=0 or A+64>len(B)or A in E or depth>32:return
		E.add(A);G=[_ptr(v)for v in struct.unpack_from('<8I',B,A+4)];I=struct.unpack_from(_C,B,A+40);H=_u32(B,A+52);C,D=struct.unpack_from(_G,B,A+56);D<<=SHIFT;node=Sp3Node(A,G,I+(m.octree_half(H),),C,D);node.depth=H;node.parent=_u32(B,A)<<SHIFT
		if C and D+4*C<=len(B):node.refs=[_ptr(v)for v in struct.unpack_from(f"<{C}I",B,D)]
		m.sp3.append(node)
		for J in G:F(J,depth+1)
	F(A.off_sp3)
def _parse_coll_mesh(m,off):
	B=off;A=m.data
	if B<=0 or B+48>len(A):return
	H,D,J,K,L,M=struct.unpack_from('<6I',A,B);C=CollMesh(B,H,D,J<<SHIFT,K<<SHIFT,L<<SHIFT,M<<SHIFT);C.aabb=struct.unpack_from('<6f',A,B+24)
	if H!=max(1,2*D-1):m.anomalies.append(f"malla {B:X}: {H} nodos BVH para {D} caras")
	E=-1
	for k in range(D):
		F=C.p2+32*k
		if F+32>len(A):m.anomalies.append(f"malla {B:X}: cara {k} fuera del archivo");break
		N=_i32(A,F);I=struct.unpack_from('<3i',A,F+4);O=struct.unpack_from(_F,A,F+16);C.faces.append(CollFace(N,I,O));E=max(E,*I)
	if E>=0:
		G=E+1
		if G>D*3 or C.p3+16*G>len(A):m.anomalies.append(f"malla {B:X}: numero de vertices implausible ({G})")
		else:
			for k in range(G):C.vertices.append(struct.unpack_from(_C,A,C.p3+16*k))
	return C
def _parse_sp2(m):
	A,G=m.data,m.header
	for i in range(G.n_sp2):
		e=G.off_sp2+64*i
		if e+64>len(A):m.anomalies.append(f"zona SP2 {i} fuera del archivo");break
		P,B,C,D,Q,H,F,K=struct.unpack_from('<8I',A,e);B<<=SHIFT;D<<=SHIFT;F<<=SHIFT;L=struct.unpack_from(_F,A,e+32);M=struct.unpack_from(_F,A,e+48);z=Sp2Zone(i,e,B,C,D,H,F,K,L,M)
		if C and D+4*C<=len(A):z.neighbors=list(struct.unpack_from(f"<{C}i",A,D))
		if B:z.mesh=_parse_coll_mesh(m,B)
		for s in range(H):
			I=F+16*s
			if I+16>len(A):break
			N,O,E,R=struct.unpack_from('<4I',A,I);E<<=SHIFT;J=Sp2Sub(N,O,E)
			if E:J.mesh=_parse_coll_mesh(m,E)
			z.submeshes.append(J)
		m.sp2.append(z)
def _parse_rel(m):
	A,D=m.data,m.header
	for i in range(D.n_rel):
		e=D.off_rel+80*i
		if e+80>len(A):m.anomalies.append(f"entrada REL {i} fuera del archivo");break
		E,C,F,G=struct.unpack_from('<4i',A,e+64);C<<=SHIFT;t=RelTrack(i,e,A[e:e+64]==b'\x00'*64,E,C,F,G)
		for k in range(E):
			B=C+32*k
			if B+32>len(A):break
			pos=struct.unpack_from(_C,A,B);H=_i32(A,B+12);I=struct.unpack_from(_C,A,B+16);t.keys.append(RelKey(pos,H,I,_i32(A,B+28)))
		m.rel.append(t)
def _parse_ex(m):
	A,D=m.data,m.header
	for i in range(D.n_ex):
		e=D.off_ex+80*i
		if e+80>len(A):m.anomalies.append(f"entrada EX {i} fuera del archivo");break
		const=_i32(A,e+8);slots=[_ptr(v)for v in struct.unpack_from('<6I',A,e+12)];B,C,E=struct.unpack_from('<3i',A,e+36);C<<=SHIFT;x=ExEntry(i,e,const,slots,B,C,E)
		if B and C+4*B<=len(A):x.refs=[_ptr(v)for v in struct.unpack_from(f"<{B}I",A,C)]
		m.ex.append(x)
def _parse_utx(m):
	A,D=m.data,m.header
	for i in range(D.n_utx):
		e=D.off_utx+16*i
		if e+16>len(A):m.anomalies.append(f"entrada UTX {i} fuera del archivo");break
		kind,B=struct.unpack_from('<hH',A,e);C=_u32(A,e+4)<<SHIFT;E=UtxEntry(i,e,kind,B,C,_f32(A,e+12))
		if B and C+4*B<=len(A):E.refs=list(struct.unpack_from(f"<{B}i",A,C))
		m.utx.append(E)
def _revisar_utx(m):
	A={A.offset for A in m.utx}
	for s in m.subgroups:
		if s.utx_off and s.utx_off not in A:m.anomalies.append(f"sub-grupo {s.group}.{s.index}: animación desconocida")
def ciclo_de(m,sub):
	for A in m.utx:
		if A.offset==sub.utx_off:return A
def _bloque_utx(m):
	trozos=[(m.header.off_utx,16*m.header.n_utx)]
	for A in m.utx:
		if A.off_refs and A.n_refs:trozos.append((A.off_refs,4*A.n_refs))
	B=min(A for(A,B)in trozos);fin=max(A+n for(A,n)in trozos);return B,fin
def set_sub_textura(data,sub,tex):out=bytearray(data);struct.pack_into('<H',out,sub.offset,int(tex));struct.pack_into(_E,out,sub.offset+12,int(tex));return bytes(out)
def parchear_utx(data,m,ciclos):
	out=bytearray(data)
	for(A,B)in zip(m.utx,ciclos):
		struct.pack_into('<h',out,A.offset,int(B[_H]));struct.pack_into('<f',out,A.offset+12,float(B[_I]))
		if A.n_refs:struct.pack_into(f"<{A.n_refs}i",out,A.off_refs,*[int(x)for x in B[_A]])
	return bytes(out)
def escribir_utx(m,ciclos,asigna=_D,aplicar=_B):
	G=asigna;B=ciclos;out=bytearray(m.data);D=16*len(B);H=sum(4*len(A[_A])for A in B);I,fin=_bloque_utx(m)if m.header.n_utx else(len(out),len(out))
	if B and D+H<=fin-I:base=I
	else:base=len(out)+3&~3;out.extend(b'\x00'*(base-len(out)+D+H))
	C=base+D;E=[]
	for(i,A)in enumerate(B):
		e=base+16*i;struct.pack_into('<hHII f',out,e,int(A[_H]),len(A[_A]),C>>SHIFT,0,float(A[_I]))
		if A[_A]:struct.pack_into(f"<{len(A[_A])}i",out,C,*[int(x)for x in A[_A]])
		E.append(e);C+=4*len(A[_A])
	struct.pack_into(_E,out,16,len(B));struct.pack_into(_E,out,20,base>>SHIFT if B else 0);L={A.offset:i for(i,A)in enumerate(m.utx)};J={}
	for s in m.subgroups:
		if G is not _D and s.offset in G:F=G[s.offset]
		else:F=L.get(s.utx_off)if s.utx_off else _D
		destino=E[F]if F is not _D and F<len(E)else 0;struct.pack_into(_E,out,s.offset+8,destino>>SHIFT);J[s.offset]=destino
	K=bytes(out)
	if aplicar:
		m.data=K;m.header.values['n_utx']=len(B);m.header.values[_J]=base if B else 0;m.utx=[];C=base+D
		for(i,A)in enumerate(B):m.utx.append(UtxEntry(i,E[i],int(A[_H]),len(A[_A]),C,float(A[_I]),[int(x)for x in A[_A]]));C+=4*len(A[_A])
		for s in m.subgroups:s.zero=J.get(s.offset,0)>>SHIFT
	return K
def _parse_limits(m):
	B,A=m.data,m.header
	if A.off_limits and A.off_limits+12<=len(B):m.limits=list(struct.unpack_from(_C,B,A.off_limits))
OFF_COLOR=16
OFF_ALFA=28
OFF_UV=32
COLOR_LLENO=128.
def set_vertex_uvs(data,edits):
	out=bytearray(data)
	for(offset,A,v)in edits:struct.pack_into('<2f',out,offset+OFF_UV,float(A),float(v))
	return bytes(out)
def set_vertex_colors(data,edits):
	out=bytearray(data)
	for(offset,A)in edits:struct.pack_into(_C,out,offset+OFF_COLOR,*[float(A)for A in A])
	return bytes(out)
def set_limits(data,values):
	out=bytearray(data);A=_i32(out,64)<<SHIFT
	if A<=0 or A+12>len(out):raise ValueError(_tr('el mapa no tiene bloque LIMITS'))
	struct.pack_into(_C,out,A,*[float(v)for v in values]);return bytes(out)
def flip_strips(m,tiras):
	from.import compactor3_BT3 as F,vif_BT3 as G;B={tuple(t)for t in tiras};C={};D=0
	for p in m.parts:
		if not any((p.group,p.index,i)in B for i in range(len(p.dl.strips))):continue
		E=[]
		for(i,H)in enumerate(p.dl.strips):
			A=[v.raw()for v in H.vertices]
			if(p.group,p.index,i)in B and len(A)>=3:
				A=list(reversed(A))
				if len(A)%2==0:A=[A[0]]+A
				D+=1
			E.append(A)
		C[p.record_off]=G.write_packet(E,p.dl.ext)
	return F.compact(m,C),D
def integrity(m):
	D='revisar';C='discrepancia';B='ok';A=m.header;out=[];out.append(('partes declaradas vs leidas',f"{A.n_parts} vs {len(m.parts)}",B if A.n_parts==len(m.parts)else C));out.append(('nodos SP1 vs grupos + 2',f"{A.n_sp1} vs {A.n_groups+2}",B if A.n_sp1==A.n_groups+2 else C));E={p.rel_ptr for p in m.parts if p.rel_ptr};ext=[p for p in m.parts if p.flags&FLAG_REL];out.append(('partes colocadas por REL',f"{len(ext)} en {len(E)} pistas",B if len(E)==A.n_rel else f"hdr@0x30 = {A.n_rel}"));F=sum(p.dl.n_strips for p in m.parts if p.dl);K=sum(p.dl.n_vertices for p in m.parts if p.dl);out.append(('tiras y vertices',f"{F} / {K}",B if F else'sin geometria'));G=[p.gindex for p in m.parts]==list(range(len(m.parts)));out.append(('indice global de parte','correlativo'if G else'con saltos',B if G else D))
	if len(m.sp1)>NODO_FRAGMENTOS:H=len(m.sp1[NODO_FRAGMENTOS].subs);out.append(('fragmentos vs pistas REL',f"{H} vs {A.n_rel}",B if H==A.n_rel else C))
	I=sum(len(x.faces)for z in m.sp2 for x in[z.mesh]+[s.mesh for s in z.submeshes]if x);out.append(('caras de colision',str(I),B if I else'sin suelo'));out.append(('nodos del octree',str(len(m.sp3)),B if m.sp3 else'sin octree'))
	if A.n_utx:out.append(('UTX',str(A.n_utx),'no visto en mapas originales'))
	if m.part_bytes and any(m.part_bytes):out.append(('bloque de 1 byte por parte','con datos',D))
	J=sorted({p.flags for p in m.parts}-{0,FLAG_REL})
	if J:out.append(('flags de parte inesperados',str(J),D))
	return out
