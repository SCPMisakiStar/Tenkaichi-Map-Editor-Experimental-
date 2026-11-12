import struct
from dataclasses import dataclass,field
UV_SCALE=96.00452
UV_BIAS=48.00268
POS_DIV=2.,4.,2.
VTYPE_BBOX=384
VTYPE_VERT=282
PRIM_TRISTRIP=1028
RET_PAIR=b'\x00\x00\x00\x13\x00\x00\x00\x0b'
def u24(buf,off):A=off;return buf[A]|buf[A+1]<<8|buf[A+2]<<16
@dataclass
class Vertex:x:float;y:float;z:float;u:float;v:float;r:int;g:int;b:int;a:int;raw_pos:tuple=(0,0,0);raw_uv:tuple=(0,0);raw_color:int=0;offset:int=0
@dataclass
class Strip:
	vaddr:int;count:int;prim:int;vertices:list=field(default_factory=list)
	def triangles(self):
		out=[];v=self.vertices
		for n in range(len(v)-2):
			if n%2:A=n,n+1,n+2
			else:A=n,n+2,n+1
			if len(set(A))==3:out.append(A)
		return out
@dataclass
class DisplayList:offset:int;size:int;a_field:int=0;bjump:int=0;n_strips:int=0;vtype:int=0;bbox:list=field(default_factory=list);strips:list=field(default_factory=list);anomalies:list=field(default_factory=list)
def _nib(c):return 0 if c==0 else c<<4|15
def raw_to_unit(raw):return raw/65536.*UV_SCALE-UV_BIAS
def unit_to_raw(unit):return max(0,min(65535,int(round((unit+UV_BIAS)*65536./UV_SCALE))))
def read_vertex(buf,off):A=off;B,C,col=struct.unpack_from('<HHH',buf,A);rx,D,E=struct.unpack_from('<hhh',buf,A+6);F=col&255;G=col>>8;return Vertex(rx/POS_DIV[0],D/POS_DIV[1],E/POS_DIV[2],B/65536.*UV_SCALE-UV_BIAS,C/65536.*UV_SCALE-UV_BIAS,_nib(F&15),_nib(F>>4),_nib(G&15),_nib(G>>4),(rx,D,E),(B,C),col,A)
def shift_y(buf,delta):
	A=parse(buf,0,len(buf),load_vertices=False)
	if not A.strips or A.anomalies:return buf
	out=bytearray(buf);raw=int(round(delta*POS_DIV[1]))
	for C in A.strips:
		for k in range(C.count):
			pos=C.vaddr+12*k+8
			if pos+2>len(out):continue
			v=struct.unpack_from('<h',out,pos)[0];struct.pack_into('<h',out,pos,max(-32768,min(32767,v+raw)))
	B=36+8*len(A.strips)
	if B+96<=len(out):
		D=raw/32768.
		for i in range(1,24,3):v=struct.unpack_from('<f',out,B+4*i)[0];struct.pack_into('<f',out,B+4*i,v+D)
	return bytes(out)
def parse(buf,off,size,load_vertices=True):
	B=off;A=DisplayList(B,size);C=A.anomalies.append
	if B+28>len(buf):C('display list fuera del archivo');return A
	A.a_field=u24(buf,B+8);A.bjump=u24(buf,B+20);A.vtype=struct.unpack_from('>I',buf,B+24)[0];n=(A.bjump-28)//8
	if n<0 or A.bjump!=28+8*n:C(f"BJUMP incoherente ({A.bjump})");return A
	A.n_strips=n
	if A.a_field!=36+8*n:C(f"campo A {A.a_field} != {36+8*n}")
	if A.vtype!=436273170:C(f"VTYPE {A.vtype:08X} != 1A010012")
	if buf[B+A.bjump:B+A.bjump+8]!=RET_PAIR:C('par 0x13/RET ausente')
	F=B+36+8*n
	if F+96<=len(buf):A.bbox=list(struct.unpack_from('<24f',buf,F))
	else:C('bbox fuera del archivo')
	for i in range(n):
		e=B+28+8*i;G=u24(buf,e);D,E=struct.unpack_from('<HH',buf,e+4);H=Strip(G,D,E)
		if E!=PRIM_TRISTRIP:C(f"tira {i}: PRIM {E:04X} != 0404")
		if load_vertices:
			base=B+G
			if base+12*D>len(buf):C(f"tira {i}: vertices fuera del archivo")
			else:H.vertices=[read_vertex(buf,base+12*k)for k in range(D)]
		A.strips.append(H)
	return A
def write_dl(strips,bbox24=None):
	F=b'\x00';B=strips;n=len(B);out=bytearray();out+=struct.pack('<7I',335544320,268435456,16777216|36+8*n,301989888|VTYPE_BBOX,117440520,150994944|28+8*n,301989888|VTYPE_VERT);C=36+8*n+96;D=[]
	for E in B:
		out+=struct.pack('<I',16777216|C);out+=struct.pack('<HH',len(E),PRIM_TRISTRIP);A=bytearray()
		for(G,H,col,rx,I,J)in E:A+=struct.pack('<HHHhhh',G,H,col,rx,I,J)
		while len(A)%16:A+=F
		D.append(bytes(A));C+=len(A)
	out+=RET_PAIR;out+=struct.pack('<24f',*(bbox24 or[.0]*24))
	for K in D:out+=K
	while len(out)%16:out+=F
	return bytes(out)
