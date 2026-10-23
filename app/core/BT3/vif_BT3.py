_C='<11fi'
_B='>I'
_A=.0
import struct
from dataclasses import dataclass,field
TAG_DMA=96
EXT_TAG=8388972
STRIP_TAG=8389484
END_TAG=112
MSCNT=23
VSIZE=48
STRIP_HDR=56
EXT_WORDS=8388972,92274688,12594736,302252032,0,23
S_CFG_EXT=25165824
S_CFG_PLAIN=16777216
S_W08=16
S_W0C=1056964608
S_W24_LOW=8388608
S_W28=4206128
S_W2C=302252032
S_UNPACK=3,128,108
ALPHA_FULL=128.
COLOR_FULL=255.
def u24(buf,off):B=off;A=buf;return A[B]|A[B+1]<<8|A[B+2]<<16
def _be(buf,off):return struct.unpack_from(_B,buf,off)[0]
@dataclass
class Vertex:
	x:float;y:float;z:float;u:float;v:float;r:int;g:int;b:int;a:int;raw_pos:tuple=(_A,_A,_A);raw_uv:tuple=(_A,_A);raw_color:tuple=(_A,_A,_A,_A);w:float=1.;t:float=1.;tail:int=0;offset:int=0
	def raw(A):return A.raw_pos[0],A.raw_pos[1],A.raw_pos[2],A.w,A.raw_color[0],A.raw_color[1],A.raw_color[2],A.raw_color[3],A.raw_uv[0],A.raw_uv[1],A.t,A.tail
@dataclass
class Strip:
	vaddr:int;count:int;vertices:list=field(default_factory=list)
	def triangles(C):
		out=[];D=C.vertices
		for A in range(len(D)-2):
			B=(A,A+2,A+1)if A%2 else(A,A+1,A+2)
			if len(set(B))==3:out.append(B)
		return out
@dataclass
class Packet:
	offset:int;size:int;qwc:int=0;ext:bool=False;n_strips:int=0;strips:list=field(default_factory=list);anomalies:list=field(default_factory=list)
	@property
	def n_vertices(self):return sum(A.count for A in self.strips)
def read_vertex(buf,off):B,C,D,K,E,F,G,H,I,J,L,M=struct.unpack_from(_C,buf,off);A=COLOR_FULL/ALPHA_FULL;return Vertex(B,C,D,I,J,_byte(E*A),_byte(F*A),_byte(G*A),_byte(H*A),(B,C,D),(I,J),(E,F,G,H),K,L,M,off)
def _byte(value):return max(0,min(255,int(round(value))))
def packet_size(n_strips,n_vertices,ext):base=8+(24 if ext else 0)+(STRIP_HDR+4)*n_strips+VSIZE*n_vertices;return(base+15)//16*16+16
def parse(buf,off,size,load_vertices=True):
	C=off;B=buf;A=Packet(C,size);D=A.anomalies.append
	if C<=0 or C+12>len(B)or C+size>len(B):D('paquete fuera del archivo');return A
	A.qwc=u24(B,C)
	if B[C+3]!=TAG_DMA:D(f"tag DMA {B[C+3]:02X} != 60")
	if size!=(A.qwc<<4)+32:D(f"QWC {A.qwc} no cuadra con el tamano {size}")
	if struct.unpack_from('<i',B,C+4)[0]:D('campo +0x04 distinto de cero')
	A.ext=_be(B,C+8)==EXT_TAG
	if A.ext:
		for(G,K)in enumerate(EXT_WORDS):
			if _be(B,C+8+4*G)!=K:D(f"cabecera extendida: palabra {G} inesperada")
	pos=C+(28 if A.ext else 4);H=C+size;L=S_CFG_EXT if A.ext else S_CFG_PLAIN
	while pos+52<H:
		I=_be(B,pos)
		if I==END_TAG:break
		if I!=STRIP_TAG:pos+=4;continue
		E=_be(B,pos+36)>>24
		if _be(B,pos+4)!=L:D(f"tira {len(A.strips)}: configuracion inesperada")
		if _be(B,pos+36)&16777215!=S_W24_LOW:D(f"tira {len(A.strips)}: contador inesperado")
		F=B[pos+52:pos+56]
		if(F[0],F[1],F[3])!=S_UNPACK or F[2]!=E*3&255:D(f"tira {len(A.strips)}: UNPACK inesperado")
		base=pos+STRIP_HDR
		if base+VSIZE*E+4>H:D(f"tira {len(A.strips)}: vertices fuera del paquete");break
		J=Strip(base-C,E)
		if load_vertices:J.vertices=[read_vertex(B,base+VSIZE*A)for A in range(E)]
		if _be(B,base+VSIZE*E)!=MSCNT:D(f"tira {len(A.strips)}: MSCNT ausente")
		A.strips.append(J);pos=base+VSIZE*E+4
	A.n_strips=len(A.strips)
	if not A.strips:D('paquete sin tiras')
	elif packet_size(A.n_strips,A.n_vertices,A.ext)!=size:D('el tamano del paquete no cuadra con su contenido')
	return A
def write_packet(strips,ext=True):
	A=strips;D=sum(len(A)for A in A);size=packet_size(len(A),D,ext);out=bytearray();out+=bytes((size-32>>4&255,size-32>>12&255,size-32>>20&255,TAG_DMA));out+=struct.pack('<i',0)
	if ext:
		for E in EXT_WORDS:out+=struct.pack(_B,E)
	F=S_CFG_EXT if ext else S_CFG_PLAIN
	for B in A:
		C=len(B);out+=struct.pack('>4I',STRIP_TAG,F,S_W08,S_W0C);out+=bytes(20);out+=struct.pack('>3I',C<<24|S_W24_LOW,S_W28,S_W2C);out+=struct.pack('<i',0);out+=bytes((S_UNPACK[0],S_UNPACK[1],C*3&255,S_UNPACK[2]))
		for G in B:out+=struct.pack(_C,*G)
		out+=struct.pack(_B,MSCNT)
	while len(out)%16:out+=b'\x00'
	out+=struct.pack(_B,END_TAG);out+=bytes(12);return bytes(out)
def rebuild(pk,buf):
	B=[]
	for A in pk.strips:
		if A.vertices:B.append([A.raw()for A in A.vertices])
		else:base=pk.offset+A.vaddr;B.append([struct.unpack_from(_C,buf,base+VSIZE*A)for A in range(A.count)])
	return write_packet(B,pk.ext)
