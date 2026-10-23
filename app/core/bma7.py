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
	def __getattr__(A,name):
		try:return A.values[name]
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
	def part_by_offset(A,off):return A._by_off.get(off)
def _i32(b,o):return struct.unpack_from('<i',b,o)[0]
def _f32(b,o):return struct.unpack_from('<f',b,o)[0]
def detect(data):return len(data)>=128 and struct.unpack_from('>I',data,0)[0]==MAGIC
def parse(data,load_vertices=True):
	if not detect(data):raise ValueError(_tr('no es un mapa de TTT'))
	m=Bma7(data=data);A=Header({B:_i32(data,A)for(A,B)in HDR_FIELDS},_f32(data,96));m.header=A;_parse_textures(m);_parse_geometry(m,load_vertices);_parse_sp1(m);_parse_sp3(m);_parse_sp2(m);_parse_rel(m);_parse_ex(m);_parse_limits(m);m._by_off={p.record_off:p for p in m.parts};return m
def _parse_textures(m):
	A,D=m.data,m.header;base=D.off_tex
	if base<=0 or base+16>len(A):return
	F,G,J,K=struct.unpack_from(_D,A,base);m.tex_header=F,G<<2,J,K;L=G<<2;E=D.off_tex_aux
	for C in range(min(F,D.n_tex)):
		B=L+96*C
		if B+96>len(A):m.anomalies.append(f"textura {C} fuera del archivo");break
		M,N,O,H,P,Q,R,U,S,T=struct.unpack_from('<10i',A,B);I=Texture(C,M<<2,N<<2,O,H,H>>2,P,Q,R,S,T,1<<A[B+41],1<<A[B+40],A[B+42],A[B+43],_i32(A,B+44))
		if E>0 and E+16*(C+1)<=len(A):I.aux=list(struct.unpack_from(_D,A,E+16*C))
		m.textures.append(I)
def _parse_geometry(m,load_vertices):
	C,D=m.data,m.header
	for A in range(D.n_groups):
		I=D.off_groups+8*A
		if I+8>len(C):m.anomalies.append(f"grupo {A} fuera del archivo");break
		J,K=struct.unpack_from('<2i',C,I);L=Group(A,J,K)
		for B in range(J):
			M=K+4*B
			if M+4>len(C):m.anomalies.append(f"puntero de parte g{A} p{B} fuera del archivo");break
			F=_i32(C,M)
			if F+32>len(C):m.anomalies.append(f"registro de parte g{A} p{B} fuera del archivo");break
			N,size,E,tex,O,G,P,H=struct.unpack_from(_E,C,F);p=Part(A,B,F,size,E,tex,G,H,N,O,P)
			if G!=E+size:m.anomalies.append(f"g{A} p{B}: offset final {G:X} != {E+size:X}")
			if H&~65535:m.anomalies.append(f"g{A} p{B}: animacion con bits altos = {H:08X}")
			if not 0<=tex<max(1,len(m.textures)):m.anomalies.append(f"g{A} p{B}: indice de textura {tex} fuera de rango")
			p.dl=displaylist.parse(C,E,size,load_vertices)
			for Q in p.dl.anomalies:m.anomalies.append(f"g{A} p{B}: {Q}")
			L.parts.append(p);m.parts.append(p)
		m.groups.append(L)
	if len(m.parts)!=D.n_parts:m.anomalies.append(f"hdr@0x08 = {D.n_parts} pero se leyeron {len(m.parts)} partes")
def _parse_sp1(m):
	A,H=m.data,m.header
	for B in range(H.n_sp1):
		E=H.off_sp1+20*B
		if E+20>len(A):m.anomalies.append(f"nodo SP1 {B} fuera del archivo");break
		M,I,J,N,O=struct.unpack_from('<5i',A,E);K=Sp1Node(B,E,M,I,J,N,O)
		for F in range(I):
			C=J+32*F
			if C+32>len(A):m.anomalies.append(f"sub-objeto {B}.{F} fuera del archivo");break
			kind,D,G=struct.unpack_from(_F,A,C);P=struct.unpack_from(_B,A,C+12);rel=_i32(A,C+28);L=SubObject(B,F,C,kind,D,G,P,rel)
			if D and G+4*D<=len(A):L.refs=list(struct.unpack_from(f"<{D}i",A,G))
			K.subs.append(L)
		m.sp1.append(K)
def _parse_sp3(m):
	B,A=m.data,m.header;E=set()
	def F(off,depth=0):
		G=depth;A=off
		if A<=0 or A+64>len(B)or A in E or G>32:return
		E.add(A);H=list(struct.unpack_from(_E,B,A));J=struct.unpack_from(_B,B,A+32);C,D=struct.unpack_from('<2i',B,A+56);I=Sp3Node(A,H,J,C,D)
		if C and D+4*C<=len(B):I.refs=list(struct.unpack_from(f"<{C}i",B,D))
		m.sp3.append(I)
		for K in H:F(K,G+1)
	F(A.off_sp3)
def _parse_coll_mesh(m,off):
	B=off;A=m.data
	if B<=0 or B+24>len(A):return
	J,H,K,L,M,N=struct.unpack_from('<6i',A,B);C=CollMesh(B,J,H,K<<2,L<<2,M<<2,N<<2);D=-1
	for E in range(H):
		F=C.p2+32*E
		if F+32>len(A):m.anomalies.append(f"malla {B:X}: cara {E} fuera del archivo");break
		O=_i32(A,F);I=struct.unpack_from(_F,A,F+4);P=struct.unpack_from(_B,A,F+16);C.faces.append(CollFace(O,I,P));D=max(D,*I)
	if D>=0:
		G=D+1
		if G>H*3 or C.p3+16*G>len(A):m.anomalies.append(f"malla {B:X}: numero de vertices implausible ({G})")
		else:
			for E in range(G):C.vertices.append(struct.unpack_from(_C,A,C.p3+16*E))
	return C
def _parse_sp2(m):
	A,I=m.data,m.header
	for E in range(I.n_sp2):
		B=I.off_sp2+64*E
		if B+64>len(A):m.anomalies.append(f"zona SP2 {E} fuera del archivo");break
		T,F,C,G,U,J,K,N=struct.unpack_from(_E,A,B);O=struct.unpack_from(_B,A,B+32);P=struct.unpack_from(_B,A,B+48);D=Sp2Zone(E,B,F,C,G,J,K,N,O,P)
		if C and G+4*C<=len(A):D.neighbors=list(struct.unpack_from(f"<{C}i",A,G))
		if F:D.mesh=_parse_coll_mesh(m,F)
		for Q in range(J):
			L=K+16*Q
			if L+16>len(A):break
			R,S,H,V=struct.unpack_from(_D,A,L);M=Sp2Sub(R,S,H)
			if H:M.mesh=_parse_coll_mesh(m,H)
			D.submeshes.append(M)
		m.sp2.append(D)
def _parse_rel(m):
	A,E=m.data,m.header
	for D in range(E.n_rel):
		B=E.off_rel+80*D
		if B+80>len(A):m.anomalies.append(f"entrada REL {D} fuera del archivo");break
		F,G,I,J=struct.unpack_from(_D,A,B+64);H=RelTrack(D,B,A[B:B+64]==b'\x00'*64,F,G,I,J)
		for K in range(F):
			C=G+32*K
			if C+32>len(A):break
			pos=struct.unpack_from(_C,A,C);L=_i32(A,C+12);M=struct.unpack_from(_C,A,C+16);H.keys.append(RelKey(pos,L,M,_i32(A,C+28)))
		m.rel.append(H)
def _parse_ex(m):
	A,F=m.data,m.header
	for D in range(F.n_ex):
		B=F.off_ex+80*D
		if B+80>len(A):m.anomalies.append(f"entrada EX {D} fuera del archivo");break
		H=_i32(A,B+8);slots=list(struct.unpack_from('<6i',A,B+12));C,E,I=struct.unpack_from(_F,A,B+36);G=ExEntry(D,B,H,slots,C,E,I)
		if C and E+4*C<=len(A):G.refs=list(struct.unpack_from(f"<{C}i",A,E))
		m.ex.append(G)
def _parse_limits(m):
	B,A=m.data,m.header
	if A.off_limits and A.off_limits+12<=len(B):m.limits=list(struct.unpack_from(_C,B,A.off_limits))
def integrity(m):
	out=[];A=m.sp3[0]if m.sp3 else _A
	if A:D=abs(A.floats[3]-m.header.global_float)<.001;out.append(('hdr@0x60 vs raiz del octree',f"{m.header.global_float:.4f} vs {A.floats[3]:.4f}",'coinciden'if D else'NO coinciden (paso por una herramienta)'))
	out.append(('partes declaradas vs leidas',f"{m.header.n_parts} vs {len(m.parts)}",'ok'if m.header.n_parts==len(m.parts)else'discrepancia'));B=[p for p in m.parts if p.anim];C=[p for p in B if p.group!=ANIM_GROUP];out.append(('partes con textura animada',str(len(B)),'ok'if not C else f"{len(C)} fuera del grupo {ANIM_GROUP}, no se moveran"))
	if m.header.n_utx:out.append(('UTX',str(m.header.n_utx),'inesperado en TTT'))
	return out
def anim_speeds(value):C=value;A,B=C&255,C>>8&255;return A-256 if A>127 else A,B-256 if B>127 else B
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
	struct.pack_into(_C,out,A,*[float(A)for A in values]);return bytes(out)
