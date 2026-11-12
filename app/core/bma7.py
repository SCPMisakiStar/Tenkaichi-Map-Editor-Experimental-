_F='<3i'
_E='<8i'
_D='<4i'
_C='<3f'
_B='<4f'
_A=None
import struct
from dataclasses import dataclass,field
from.import displaylist
from.idioma import t as _tr
MAGIC=1611373182
ANIM_GROUP=7
HDR_FIELDS=[(4,'const_1'),(8,'n_parts'),(12,'off_parts'),(16,'n_sp1'),(20,'off_sp1'),(24,'n_tex'),(28,'off_tex_aux'),(32,'n_groups'),(36,'off_groups'),(40,'off_sp3'),(44,'off_tex'),(60,'n_utx'),(64,'off_utx'),(68,'n_rel'),(72,'off_rel'),(76,'n_sp2'),(80,'off_sp2'),(84,'off_limits'),(88,'n_ex'),(92,'off_ex')]
@dataclass
class Header:
	values:dict=field(default_factory=dict);global_float:float=.0
	def __getattr__(self,name):
		try:return self.values[name]
		except KeyError:raise AttributeError(name)
@dataclass
class Part:
	group:int;index:int;record_off:int;dl_size:int;dl_off:int;tex_index:int;end_off:int;anim:int;f00:int;f10:int;f18:int;dl:object=_A
	@property
	def logic_id(self):return self.group<<20|self.index
@dataclass
class Group:index:int;n_parts:int;ptr_list:int;parts:list=field(default_factory=list)
@dataclass
class Texture:index:int;pix_off:int;clut_off:int;pix_size:int;clut_size:int;n_colors:int;vram_pix:int;vram_clut:int;w_shift:int;base_pix:int;base_clut:int;width:int;height:int;b2a:int;b2b:int;b2c:int;aux:list=field(default_factory=list)
@dataclass
class SubObject:
	node:int;index:int;offset:int;kind:int;n_refs:int;off_refs:int;sphere:tuple;rel_ptr:int;refs:list=field(default_factory=list)
	@property
	def logic_id(self):return self.node<<16|self.index
@dataclass
class Sp1Node:index:int;offset:int;node_id:int;n_sub:int;off_sub:int;sec_count:int;off_sec:int;subs:list=field(default_factory=list)
@dataclass
class CollFace:flag:int;idx:tuple;plane:tuple
@dataclass
class CollMesh:offset:int;n_sub:int;n_faces:int;p0:int;p1:int;p2:int;p3:int;faces:list=field(default_factory=list);vertices:list=field(default_factory=list)
@dataclass
class Sp2Zone:index:int;offset:int;off_mesh:int;n_neigh:int;off_neigh:int;n_sub:int;off_sub:int;radius_word:int;center:tuple;extent:tuple;neighbors:list=field(default_factory=list);submeshes:list=field(default_factory=list);mesh:object=_A
@dataclass
class Sp2Sub:flag:int;ex_ref:int;off_mesh:int;mesh:object=_A
@dataclass
class Sp3Node:offset:int;children:list;floats:tuple;n_refs:int;off_refs:int;refs:list=field(default_factory=list)
@dataclass
class RelTrack:index:int;offset:int;head_zero:bool;n_keys:int;off_keys:int;duration:int;tail:int;keys:list=field(default_factory=list)
@dataclass
class RelKey:pos:tuple;time:int;vec:tuple;tail:int
@dataclass
class ExEntry:index:int;offset:int;const_10:int;slots:list;n_refs:int;off_refs:int;duration:int;refs:list=field(default_factory=list)
@dataclass
class Bma7:
	data:bytes=b'';header:Header=_A;groups:list=field(default_factory=list);parts:list=field(default_factory=list);textures:list=field(default_factory=list);sp1:list=field(default_factory=list);sp2:list=field(default_factory=list);sp3:list=field(default_factory=list);rel:list=field(default_factory=list);ex:list=field(default_factory=list);limits:list=field(default_factory=list);anomalies:list=field(default_factory=list)
	def part_by_offset(self,off):return self._by_off.get(off)
def _i32(b,o):return struct.unpack_from('<i',b,o)[0]
def _f32(b,o):return struct.unpack_from('<f',b,o)[0]
def detect(data):return len(data)>=128 and struct.unpack_from('>I',data,0)[0]==MAGIC
def parse(data,load_vertices=True):
	if not detect(data):raise ValueError(_tr('no es un mapa de TTT'))
	m=Bma7(data=data);A=Header({name:_i32(data,A)for(A,name)in HDR_FIELDS},_f32(data,96));m.header=A;_parse_textures(m);_parse_geometry(m,load_vertices);_parse_sp1(m);_parse_sp3(m);_parse_sp2(m);_parse_rel(m);_parse_ex(m);_parse_limits(m);m._by_off={p.record_off:p for p in m.parts};return m
def _parse_textures(m):
	A,B=m.data,m.header;base=B.off_tex
	if base<=0 or base+16>len(A):return
	n,D,F,G=struct.unpack_from(_D,A,base);m.tex_header=n,D<<2,F,G;H=D<<2;C=B.off_tex_aux
	for i in range(min(n,B.n_tex)):
		e=H+96*i
		if e+96>len(A):m.anomalies.append(f"textura {i} fuera del archivo");break
		I,J,K,E,L,M,N,Q,O,P=struct.unpack_from('<10i',A,e);t=Texture(i,I<<2,J<<2,K,E,E>>2,L,M,N,O,P,1<<A[e+41],1<<A[e+40],A[e+42],A[e+43],_i32(A,e+44))
		if C>0 and C+16*(i+1)<=len(A):t.aux=list(struct.unpack_from(_D,A,C+16*i))
		m.textures.append(t)
def _parse_geometry(m,load_vertices):
	C,D=m.data,m.header
	for A in range(D.n_groups):
		e=D.off_groups+8*A
		if e+8>len(C):m.anomalies.append(f"grupo {A} fuera del archivo");break
		H,I=struct.unpack_from('<2i',C,e);g=Group(A,H,I)
		for B in range(H):
			J=I+4*B
			if J+4>len(C):m.anomalies.append(f"puntero de parte g{A} p{B} fuera del archivo");break
			F=_i32(C,J)
			if F+32>len(C):m.anomalies.append(f"registro de parte g{A} p{B} fuera del archivo");break
			K,size,E,tex,L,end,M,G=struct.unpack_from(_E,C,F);p=Part(A,B,F,size,E,tex,end,G,K,L,M)
			if end!=E+size:m.anomalies.append(f"g{A} p{B}: offset final {end:X} != {E+size:X}")
			if G&~65535:m.anomalies.append(f"g{A} p{B}: animacion con bits altos = {G:08X}")
			if not 0<=tex<max(1,len(m.textures)):m.anomalies.append(f"g{A} p{B}: indice de textura {tex} fuera de rango")
			p.dl=displaylist.parse(C,E,size,load_vertices)
			for a in p.dl.anomalies:m.anomalies.append(f"g{A} p{B}: {a}")
			g.parts.append(p);m.parts.append(p)
		m.groups.append(g)
	if len(m.parts)!=D.n_parts:m.anomalies.append(f"hdr@0x08 = {D.n_parts} pero se leyeron {len(m.parts)} partes")
def _parse_sp1(m):
	A,E=m.data,m.header
	for i in range(E.n_sp1):
		e=E.off_sp1+20*i
		if e+20>len(A):m.anomalies.append(f"nodo SP1 {i} fuera del archivo");break
		I,F,G,J,K=struct.unpack_from('<5i',A,e);node=Sp1Node(i,e,I,F,G,J,K)
		for s in range(F):
			B=G+32*s
			if B+32>len(A):m.anomalies.append(f"sub-objeto {i}.{s} fuera del archivo");break
			kind,C,D=struct.unpack_from(_F,A,B);L=struct.unpack_from(_B,A,B+12);rel=_i32(A,B+28);H=SubObject(i,s,B,kind,C,D,L,rel)
			if C and D+4*C<=len(A):H.refs=list(struct.unpack_from(f"<{C}i",A,D))
			node.subs.append(H)
		m.sp1.append(node)
def _parse_sp3(m):
	B,A=m.data,m.header;E=set()
	def F(off,depth=0):
		A=off
		if A<=0 or A+64>len(B)or A in E or depth>32:return
		E.add(A);G=list(struct.unpack_from(_E,B,A));H=struct.unpack_from(_B,B,A+32);C,D=struct.unpack_from('<2i',B,A+56);node=Sp3Node(A,G,H,C,D)
		if C and D+4*C<=len(B):node.refs=list(struct.unpack_from(f"<{C}i",B,D))
		m.sp3.append(node)
		for I in G:F(I,depth+1)
	F(A.off_sp3)
def _parse_coll_mesh(m,off):
	B=off;A=m.data
	if B<=0 or B+24>len(A):return
	I,G,J,K,L,M=struct.unpack_from('<6i',A,B);C=CollMesh(B,I,G,J<<2,K<<2,L<<2,M<<2);D=-1
	for k in range(G):
		E=C.p2+32*k
		if E+32>len(A):m.anomalies.append(f"malla {B:X}: cara {k} fuera del archivo");break
		N=_i32(A,E);H=struct.unpack_from(_F,A,E+4);O=struct.unpack_from(_B,A,E+16);C.faces.append(CollFace(N,H,O));D=max(D,*H)
	if D>=0:
		F=D+1
		if F>G*3 or C.p3+16*F>len(A):m.anomalies.append(f"malla {B:X}: numero de vertices implausible ({F})")
		else:
			for k in range(F):C.vertices.append(struct.unpack_from(_C,A,C.p3+16*k))
	return C
def _parse_sp2(m):
	A,F=m.data,m.header
	for i in range(F.n_sp2):
		e=F.off_sp2+64*i
		if e+64>len(A):m.anomalies.append(f"zona SP2 {i} fuera del archivo");break
		P,C,B,D,Q,G,H,K=struct.unpack_from(_E,A,e);L=struct.unpack_from(_B,A,e+32);M=struct.unpack_from(_B,A,e+48);z=Sp2Zone(i,e,C,B,D,G,H,K,L,M)
		if B and D+4*B<=len(A):z.neighbors=list(struct.unpack_from(f"<{B}i",A,D))
		if C:z.mesh=_parse_coll_mesh(m,C)
		for s in range(G):
			I=H+16*s
			if I+16>len(A):break
			N,O,E,R=struct.unpack_from(_D,A,I);J=Sp2Sub(N,O,E)
			if E:J.mesh=_parse_coll_mesh(m,E)
			z.submeshes.append(J)
		m.sp2.append(z)
def _parse_rel(m):
	A,C=m.data,m.header
	for i in range(C.n_rel):
		e=C.off_rel+80*i
		if e+80>len(A):m.anomalies.append(f"entrada REL {i} fuera del archivo");break
		D,E,F,G=struct.unpack_from(_D,A,e+64);t=RelTrack(i,e,A[e:e+64]==b'\x00'*64,D,E,F,G)
		for k in range(D):
			B=E+32*k
			if B+32>len(A):break
			pos=struct.unpack_from(_C,A,B);H=_i32(A,B+12);I=struct.unpack_from(_C,A,B+16);t.keys.append(RelKey(pos,H,I,_i32(A,B+28)))
		m.rel.append(t)
def _parse_ex(m):
	A,D=m.data,m.header
	for i in range(D.n_ex):
		e=D.off_ex+80*i
		if e+80>len(A):m.anomalies.append(f"entrada EX {i} fuera del archivo");break
		const=_i32(A,e+8);slots=list(struct.unpack_from('<6i',A,e+12));B,C,E=struct.unpack_from(_F,A,e+36);x=ExEntry(i,e,const,slots,B,C,E)
		if B and C+4*B<=len(A):x.refs=list(struct.unpack_from(f"<{B}i",A,C))
		m.ex.append(x)
def _parse_limits(m):
	B,A=m.data,m.header
	if A.off_limits and A.off_limits+12<=len(B):m.limits=list(struct.unpack_from(_C,B,A.off_limits))
def integrity(m):
	out=[];root=m.sp3[0]if m.sp3 else _A
	if root:C=abs(root.floats[3]-m.header.global_float)<.001;out.append(('hdr@0x60 vs raiz del octree',f"{m.header.global_float:.4f} vs {root.floats[3]:.4f}",'coinciden'if C else'NO coinciden (paso por una herramienta)'))
	out.append(('partes declaradas vs leidas',f"{m.header.n_parts} vs {len(m.parts)}",'ok'if m.header.n_parts==len(m.parts)else'discrepancia'));A=[p for p in m.parts if p.anim];B=[p for p in A if p.group!=ANIM_GROUP];out.append(('partes con textura animada',str(len(A)),'ok'if not B else f"{len(B)} fuera del grupo {ANIM_GROUP}, no se moveran"))
	if m.header.n_utx:out.append(('UTX',str(m.header.n_utx),'inesperado en TTT'))
	return out
def anim_speeds(value):A,v=value&255,value>>8&255;return A-256 if A>127 else A,v-256 if v>127 else v
def anim_word(u,v):return int(u)&255|(int(v)&255)<<8
def can_animate(group):return group==ANIM_GROUP
def set_part_anim(data,part,u,v):out=bytearray(data);struct.pack_into('<i',out,part.record_off+28,anim_word(u,v));return bytes(out)
def set_part_texture(data,part,tex_index):out=bytearray(data);struct.pack_into('<i',out,part.record_off+12,int(tex_index));return bytes(out)
def set_vertex_uv(data,offset,raw_u,raw_v):out=bytearray(data);struct.pack_into('<HH',out,offset,int(raw_u)&65535,int(raw_v)&65535);return bytes(out)
def set_vertex_uvs(data,edits):
	out=bytearray(data)
	for(offset,A,B)in edits:struct.pack_into('<HH',out,offset,int(A)&65535,int(B)&65535)
	return bytes(out)
def set_vertex_colors(data,edits):
	out=bytearray(data)
	for(offset,A)in edits:struct.pack_into('<H',out,offset+4,int(A)&65535)
	return bytes(out)
def set_limits(data,values):
	out=bytearray(data);A=_i32(out,84)
	if A<=0 or A+12>len(out):raise ValueError(_tr('el mapa no tiene bloque LIMITS'))
	struct.pack_into(_C,out,A,*[float(v)for v in values]);return bytes(out)
