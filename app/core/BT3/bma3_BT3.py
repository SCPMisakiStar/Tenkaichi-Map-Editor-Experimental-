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
	def __getattr__(A,name):
		try:return A.values[name]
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
	def part_by_offset(A,off):return A._by_off.get(off)
	def octree_half(A,depth):return A.header.global_float/2.**(depth+1)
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
	for(B,D,C)in HDR_FIELDS:
		A=_i32(data,B)
		if A<0:return _B
		if C and A and A<<SHIFT>=len(data):return _B
	return _i32(data,24)>0 and _i32(data,84)>0
def parse(data,load_vertices=True):
	if not detect(data):raise ValueError(_tr('no es un mapa de BT3'))
	m=Bma3(data=data);crudo={B:_i32(data,A)for(A,B,C)in HDR_FIELDS};A={A:crudo[A]<<SHIFT if B else crudo[A]for(C,A,B)in HDR_FIELDS};m.header=Header(A,crudo,_f32(data,76));m.textures=ctex.parse(data,m.header.off_tex);_parse_geometry(m,load_vertices);_parse_part_bytes(m);_parse_sp1(m);_parse_sp3(m);_parse_sp2(m);_parse_rel(m);_parse_ex(m);_parse_utx(m);_revisar_utx(m);_parse_limits(m);m._by_off={p.record_off:p for p in m.parts};return m
def _parse_geometry(m,load_vertices=True):
	Q='<HHI';A,H=m.data,m.header
	for B in range(H.n_groups):
		M=H.off_groups+8*B
		if M+8>len(A):m.anomalies.append(f"grupo {B} fuera del archivo");break
		R,N,S=struct.unpack_from(Q,A,M);G=Group(B,R,N,S<<SHIFT)
		for C in range(N):
			I=G.ptr_list+16*C
			if I+16>len(A):m.anomalies.append(f"sub-grupo {B}.{C} fuera del archivo");break
			tex,O,T=struct.unpack_from(Q,A,I);P,K=struct.unpack_from(_G,A,I+8);J=SubGroup(B,C,I,tex,O,T<<SHIFT,P,K)
			if K!=tex:m.anomalies.append(f"sub-grupo {B}.{C}: campos {P}/{K}")
			if not 0<=tex<max(1,len(m.textures)):m.anomalies.append(f"sub-grupo {B}.{C}: textura {tex} fuera de rango")
			for F in range(O):
				E=J.ptr_list+16*F
				if E+16>len(A):m.anomalies.append(f"parte {B}.{C}.{F} fuera del archivo");break
				U=_u24(A,E);flags=A[E+3];D=_u32(A,E+8)<<SHIFT;rel=_u32(A,E+12)<<SHIFT;L=(_u24(A,D)<<4)+32 if 0<D and D+4<=len(A)else 0;p=Part(B,C,F,len(G.parts),U,E,flags,_u32(A,E+4),D,L,rel,tex)
				if D<=0 or D+L>len(A):m.anomalies.append(f"parte {B}.{C}.{F}: geometria en {D:X}")
				else:
					p.dl=vif.parse(A,D,L,load_vertices)
					for V in p.dl.anomalies:m.anomalies.append(f"g{B}.{C} p{F}: {V}")
					if bool(p.flags&FLAG_REL)==p.dl.ext:m.anomalies.append(f"g{B}.{C} p{F}: flags {p.flags:02X} y cabecera extendida no concuerdan")
				J.parts.append(p);G.parts.append(p);m.parts.append(p)
			G.subgroups.append(J);m.subgroups.append(J)
		m.groups.append(G)
	if len(m.parts)!=H.n_parts:m.anomalies.append(f"hdr@0x28 = {H.n_parts} pero se leyeron {len(m.parts)} partes")
def _parse_part_bytes(m):
	A=m.header;B=(A.n_parts+15)//16*16
	if A.off_pbytes>0 and A.off_pbytes+B<=len(m.data):m.part_bytes=m.data[A.off_pbytes:A.off_pbytes+B]
def _parse_sp1(m):
	A,I=m.data,m.header
	for B in range(I.n_sp1):
		E=I.off_sp1+8*B
		if E+8>len(A):m.anomalies.append(f"nodo SP1 {B} fuera del archivo");break
		J,F=struct.unpack_from(_G,A,E);F<<=SHIFT;K=Sp1Node(B,E,B,J,F,0,0)
		for G in range(J):
			C=F+32*G
			if C+32>len(A):m.anomalies.append(f"sub-objeto {B}.{G} fuera del archivo");break
			D,kind=struct.unpack_from('<2H',A,C);H=_u32(A,C+4)<<SHIFT;rel=_u32(A,C+8)<<SHIFT;M=struct.unpack_from(_F,A,C+12);L=SubObject(B,G,C,kind,D,H,M,rel)
			if D and H+4*D<=len(A):L.refs=[_ptr(A)for A in struct.unpack_from(f"<{D}I",A,H)]
			K.subs.append(L)
		m.sp1.append(K)
def _parse_sp3(m):
	B,A=m.data,m.header;F=set()
	def G(off,depth=0):
		H=depth;A=off
		if A<=0 or A+64>len(B)or A in F or H>32:return
		F.add(A);I=[_ptr(A)for A in struct.unpack_from('<8I',B,A+4)];K=struct.unpack_from(_C,B,A+40);J=_u32(B,A+52);C,D=struct.unpack_from(_G,B,A+56);D<<=SHIFT;E=Sp3Node(A,I,K+(m.octree_half(J),),C,D);E.depth=J;E.parent=_u32(B,A)<<SHIFT
		if C and D+4*C<=len(B):E.refs=[_ptr(A)for A in struct.unpack_from(f"<{C}I",B,D)]
		m.sp3.append(E)
		for L in I:G(L,H+1)
	G(A.off_sp3)
def _parse_coll_mesh(m,off):
	B=off;A=m.data
	if B<=0 or B+48>len(A):return
	I,D,K,L,M,N=struct.unpack_from('<6I',A,B);C=CollMesh(B,I,D,K<<SHIFT,L<<SHIFT,M<<SHIFT,N<<SHIFT);C.aabb=struct.unpack_from('<6f',A,B+24)
	if I!=max(1,2*D-1):m.anomalies.append(f"malla {B:X}: {I} nodos BVH para {D} caras")
	E=-1
	for F in range(D):
		G=C.p2+32*F
		if G+32>len(A):m.anomalies.append(f"malla {B:X}: cara {F} fuera del archivo");break
		O=_i32(A,G);J=struct.unpack_from('<3i',A,G+4);P=struct.unpack_from(_F,A,G+16);C.faces.append(CollFace(O,J,P));E=max(E,*J)
	if E>=0:
		H=E+1
		if H>D*3 or C.p3+16*H>len(A):m.anomalies.append(f"malla {B:X}: numero de vertices implausible ({H})")
		else:
			for F in range(H):C.vertices.append(struct.unpack_from(_C,A,C.p3+16*F))
	return C
def _parse_sp2(m):
	A,J=m.data,m.header
	for H in range(J.n_sp2):
		B=J.off_sp2+64*H
		if B+64>len(A):m.anomalies.append(f"zona SP2 {H} fuera del archivo");break
		T,C,D,E,U,K,I,N=struct.unpack_from('<8I',A,B);C<<=SHIFT;E<<=SHIFT;I<<=SHIFT;O=struct.unpack_from(_F,A,B+32);P=struct.unpack_from(_F,A,B+48);F=Sp2Zone(H,B,C,D,E,K,I,N,O,P)
		if D and E+4*D<=len(A):F.neighbors=list(struct.unpack_from(f"<{D}i",A,E))
		if C:F.mesh=_parse_coll_mesh(m,C)
		for Q in range(K):
			L=I+16*Q
			if L+16>len(A):break
			R,S,G,V=struct.unpack_from('<4I',A,L);G<<=SHIFT;M=Sp2Sub(R,S,G)
			if G:M.mesh=_parse_coll_mesh(m,G)
			F.submeshes.append(M)
		m.sp2.append(F)
def _parse_rel(m):
	A,F=m.data,m.header
	for D in range(F.n_rel):
		B=F.off_rel+80*D
		if B+80>len(A):m.anomalies.append(f"entrada REL {D} fuera del archivo");break
		G,E,I,J=struct.unpack_from('<4i',A,B+64);E<<=SHIFT;H=RelTrack(D,B,A[B:B+64]==b'\x00'*64,G,E,I,J)
		for K in range(G):
			C=E+32*K
			if C+32>len(A):break
			pos=struct.unpack_from(_C,A,C);L=_i32(A,C+12);M=struct.unpack_from(_C,A,C+16);H.keys.append(RelKey(pos,L,M,_i32(A,C+28)))
		m.rel.append(H)
def _parse_ex(m):
	A,F=m.data,m.header
	for E in range(F.n_ex):
		B=F.off_ex+80*E
		if B+80>len(A):m.anomalies.append(f"entrada EX {E} fuera del archivo");break
		H=_i32(A,B+8);slots=[_ptr(A)for A in struct.unpack_from('<6I',A,B+12)];C,D,I=struct.unpack_from('<3i',A,B+36);D<<=SHIFT;G=ExEntry(E,B,H,slots,C,D,I)
		if C and D+4*C<=len(A):G.refs=[_ptr(A)for A in struct.unpack_from(f"<{C}I",A,D)]
		m.ex.append(G)
def _parse_utx(m):
	A,F=m.data,m.header
	for D in range(F.n_utx):
		B=F.off_utx+16*D
		if B+16>len(A):m.anomalies.append(f"entrada UTX {D} fuera del archivo");break
		kind,C=struct.unpack_from('<hH',A,B);E=_u32(A,B+4)<<SHIFT;G=UtxEntry(D,B,kind,C,E,_f32(A,B+12))
		if C and E+4*C<=len(A):G.refs=list(struct.unpack_from(f"<{C}i",A,E))
		m.utx.append(G)
def _revisar_utx(m):
	B={A.offset for A in m.utx}
	for A in m.subgroups:
		if A.utx_off and A.utx_off not in B:m.anomalies.append(f"sub-grupo {A.group}.{A.index}: animación desconocida")
def ciclo_de(m,sub):
	for A in m.utx:
		if A.offset==sub.utx_off:return A
def _bloque_utx(m):
	trozos=[(m.header.off_utx,16*m.header.n_utx)]
	for A in m.utx:
		if A.off_refs and A.n_refs:trozos.append((A.off_refs,4*A.n_refs))
	B=min(A for(A,B)in trozos);C=max(A+B for(A,B)in trozos);return B,C
def set_sub_textura(data,sub,tex):out=bytearray(data);struct.pack_into('<H',out,sub.offset,int(tex));struct.pack_into(_E,out,sub.offset+12,int(tex));return bytes(out)
def parchear_utx(data,m,ciclos):
	out=bytearray(data)
	for(A,B)in zip(m.utx,ciclos):
		struct.pack_into('<h',out,A.offset,int(B[_H]));struct.pack_into('<f',out,A.offset+12,float(B[_I]))
		if A.n_refs:struct.pack_into(f"<{A.n_refs}i",out,A.off_refs,*[int(A)for A in B[_A]])
	return bytes(out)
def escribir_utx(m,ciclos,asigna=_D,aplicar=_B):
	I=asigna;B=ciclos;out=bytearray(m.data);E=16*len(B);J=sum(4*len(A[_A])for A in B);K,O=_bloque_utx(m)if m.header.n_utx else(len(out),len(out))
	if B and E+J<=O-K:base=K
	else:base=len(out)+3&~3;out.extend(b'\x00'*(base-len(out)+E+J))
	D=base+E;F=[]
	for(G,A)in enumerate(B):
		L=base+16*G;struct.pack_into('<hHII f',out,L,int(A[_H]),len(A[_A]),D>>SHIFT,0,float(A[_I]))
		if A[_A]:struct.pack_into(f"<{len(A[_A])}i",out,D,*[int(A)for A in A[_A]])
		F.append(L);D+=4*len(A[_A])
	struct.pack_into(_E,out,16,len(B));struct.pack_into(_E,out,20,base>>SHIFT if B else 0);P={B.offset:A for(A,B)in enumerate(m.utx)};M={}
	for C in m.subgroups:
		if I is not _D and C.offset in I:H=I[C.offset]
		else:H=P.get(C.utx_off)if C.utx_off else _D
		destino=F[H]if H is not _D and H<len(F)else 0;struct.pack_into(_E,out,C.offset+8,destino>>SHIFT);M[C.offset]=destino
	N=bytes(out)
	if aplicar:
		m.data=N;m.header.values['n_utx']=len(B);m.header.values[_J]=base if B else 0;m.utx=[];D=base+E
		for(G,A)in enumerate(B):m.utx.append(UtxEntry(G,F[G],int(A[_H]),len(A[_A]),D,float(A[_I]),[int(A)for A in A[_A]]));D+=4*len(A[_A])
		for C in m.subgroups:C.zero=M.get(C.offset,0)>>SHIFT
	return N
def _parse_limits(m):
	B,A=m.data,m.header
	if A.off_limits and A.off_limits+12<=len(B):m.limits=list(struct.unpack_from(_C,B,A.off_limits))
OFF_COLOR=16
OFF_ALFA=28
OFF_UV=32
COLOR_LLENO=128.
def set_vertex_uvs(data,edits):
	out=bytearray(data)
	for(offset,A,B)in edits:struct.pack_into('<2f',out,offset+OFF_UV,float(A),float(B))
	return bytes(out)
def set_vertex_colors(data,edits):
	out=bytearray(data)
	for(offset,A)in edits:struct.pack_into(_C,out,offset+OFF_COLOR,*[float(A)for A in A])
	return bytes(out)
def set_limits(data,values):
	out=bytearray(data);A=_i32(out,64)<<SHIFT
	if A<=0 or A+12>len(out):raise ValueError(_tr('el mapa no tiene bloque LIMITS'))
	struct.pack_into(_C,out,A,*[float(A)for A in values]);return bytes(out)
def flip_strips(m,tiras):
	from.import compactor3_BT3 as F,vif_BT3 as G;B={tuple(A)for A in tiras};C={};D=0
	for p in m.parts:
		if not any((p.group,p.index,A)in B for A in range(len(p.dl.strips))):continue
		E=[]
		for(H,I)in enumerate(p.dl.strips):
			A=[A.raw()for A in I.vertices]
			if(p.group,p.index,H)in B and len(A)>=3:
				A=list(reversed(A))
				if len(A)%2==0:A=[A[0]]+A
				D+=1
			E.append(A)
		C[p.record_off]=G.write_packet(E,p.dl.ext)
	return F.compact(m,C),D
def integrity(m):
	D='revisar';C='discrepancia';B='ok';A=m.header;out=[];out.append(('partes declaradas vs leidas',f"{A.n_parts} vs {len(m.parts)}",B if A.n_parts==len(m.parts)else C));out.append(('nodos SP1 vs grupos + 2',f"{A.n_sp1} vs {A.n_groups+2}",B if A.n_sp1==A.n_groups+2 else C));E={p.rel_ptr for p in m.parts if p.rel_ptr};ext=[p for p in m.parts if p.flags&FLAG_REL];out.append(('partes colocadas por REL',f"{len(ext)} en {len(E)} pistas",B if len(E)==A.n_rel else f"hdr@0x30 = {A.n_rel}"));F=sum(p.dl.n_strips for p in m.parts if p.dl);K=sum(p.dl.n_vertices for p in m.parts if p.dl);out.append(('tiras y vertices',f"{F} / {K}",B if F else'sin geometria'));G=[p.gindex for p in m.parts]==list(range(len(m.parts)));out.append(('indice global de parte','correlativo'if G else'con saltos',B if G else D))
	if len(m.sp1)>NODO_FRAGMENTOS:H=len(m.sp1[NODO_FRAGMENTOS].subs);out.append(('fragmentos vs pistas REL',f"{H} vs {A.n_rel}",B if H==A.n_rel else C))
	I=sum(len(B.faces)for A in m.sp2 for B in[A.mesh]+[A.mesh for A in A.submeshes]if B);out.append(('caras de colision',str(I),B if I else'sin suelo'));out.append(('nodos del octree',str(len(m.sp3)),B if m.sp3 else'sin octree'))
	if A.n_utx:out.append(('UTX',str(A.n_utx),'no visto en mapas originales'))
	if m.part_bytes and any(m.part_bytes):out.append(('bloque de 1 byte por parte','con datos',D))
	J=sorted({p.flags for p in m.parts}-{0,FLAG_REL})
	if J:out.append(('flags de parte inesperados',str(J),D))
	return out
