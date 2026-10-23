import struct
from dataclasses import dataclass,field
UV_SCALE=96.00452
UV_BIAS=48.00268
POS_DIV=2.,4.,2.
VTYPE_BBOX=384
VTYPE_VERT=282
PRIM_TRISTRIP=1028
RET_PAIR=b'\x00\x00\x00\x13\x00\x00\x00\x0b'
def u24(buf,off):B=off;A=buf;return A[B]|A[B+1]<<8|A[B+2]<<16
@dataclass
class Vertex:x:float;y:float;z:float;u:float;v:float;r:int;g:int;b:int;a:int;raw_pos:tuple=(0,0,0);raw_uv:tuple=(0,0);raw_color:int=0;offset:int=0
@dataclass
class Strip:
	vaddr:int;count:int;prim:int;vertices:list=field(default_factory=list)
	def triangles(C):
		out=[];D=C.vertices
		for A in range(len(D)-2):
			if A%2:B=A,A+1,A+2
			else:B=A,A+2,A+1
			if len(set(B))==3:out.append(B)
		return out
@dataclass
class DisplayList:offset:int;size:int;a_field:int=0;bjump:int=0;n_strips:int=0;vtype:int=0;bbox:list=field(default_factory=list);strips:list=field(default_factory=list);anomalies:list=field(default_factory=list)
def _nib(c):return 0 if c==0 else c<<4|15
def raw_to_unit(raw):return raw/65536.*UV_SCALE-UV_BIAS
def unit_to_raw(unit):return max(0,min(65535,int(round((unit+UV_BIAS)*65536./UV_SCALE))))
def read_vertex(buf,off):A=off;C,D,B=struct.unpack_from('<HHH',buf,A);E,F,G=struct.unpack_from('<hhh',buf,A+6);H=B&255;I=B>>8;return Vertex(E/POS_DIV[0],F/POS_DIV[1],G/POS_DIV[2],C/65536.*UV_SCALE-UV_BIAS,D/65536.*UV_SCALE-UV_BIAS,_nib(H&15),_nib(H>>4),_nib(I&15),_nib(I>>4),(E,F,G),(C,D),B,A)
def shift_y(buf,delta):
	A=buf;B=parse(A,0,len(A),load_vertices=False)
	if not B.strips or B.anomalies:return A
	out=bytearray(A);E=int(round(delta*POS_DIV[1]))
	for F in B.strips:
		for H in range(F.count):
			pos=F.vaddr+12*H+8
			if pos+2>len(out):continue
			C=struct.unpack_from('<h',out,pos)[0];struct.pack_into('<h',out,pos,max(-32768,min(32767,C+E)))
	D=36+8*len(B.strips)
	if D+96<=len(out):
		I=E/32768.
		for G in range(1,24,3):C=struct.unpack_from('<f',out,D+4*G)[0];struct.pack_into('<f',out,D+4*G,C+I)
	return bytes(out)
def parse(buf,off,size,load_vertices=True):
	C=off;B=buf;A=DisplayList(C,size);D=A.anomalies.append
	if C+28>len(B):D('display list fuera del archivo');return A
	A.a_field=u24(B,C+8);A.bjump=u24(B,C+20);A.vtype=struct.unpack_from('>I',B,C+24)[0];E=(A.bjump-28)//8
	if E<0 or A.bjump!=28+8*E:D(f"BJUMP incoherente ({A.bjump})");return A
	A.n_strips=E
	if A.a_field!=36+8*E:D(f"campo A {A.a_field} != {36+8*E}")
	if A.vtype!=436273170:D(f"VTYPE {A.vtype:08X} != 1A010012")
	if B[C+A.bjump:C+A.bjump+8]!=RET_PAIR:D('par 0x13/RET ausente')
	I=C+36+8*E
	if I+96<=len(B):A.bbox=list(struct.unpack_from('<24f',B,I))
	else:D('bbox fuera del archivo')
	for F in range(E):
		J=C+28+8*F;K=u24(B,J);G,H=struct.unpack_from('<HH',B,J+4);L=Strip(K,G,H)
		if H!=PRIM_TRISTRIP:D(f"tira {F}: PRIM {H:04X} != 0404")
		if load_vertices:
			base=C+K
			if base+12*G>len(B):D(f"tira {F}: vertices fuera del archivo")
			else:L.vertices=[read_vertex(B,base+12*A)for A in range(G)]
		A.strips.append(L)
	return A
def write_dl(strips,bbox24=None):
	G=b'\x00';C=strips;B=len(C);out=bytearray();out+=struct.pack('<7I',335544320,268435456,16777216|36+8*B,301989888|VTYPE_BBOX,117440520,150994944|28+8*B,301989888|VTYPE_VERT);D=36+8*B+96;E=[]
	for F in C:
		out+=struct.pack('<I',16777216|D);out+=struct.pack('<HH',len(F),PRIM_TRISTRIP);A=bytearray()
		for(H,I,J,K,L,M)in F:A+=struct.pack('<HHHhhh',H,I,J,K,L,M)
		while len(A)%16:A+=G
		E.append(bytes(A));D+=len(A)
	out+=RET_PAIR;out+=struct.pack('<24f',*(bbox24 or[.0]*24))
	for N in E:out+=N
	while len(out)%16:out+=G
	return bytes(out)
