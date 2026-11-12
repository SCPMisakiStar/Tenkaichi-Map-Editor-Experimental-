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
def u24(buf,off):A=off;return buf[A]|buf[A+1]<<8|buf[A+2]<<16
def _be(buf,off):return struct.unpack_from(_B,buf,off)[0]
@dataclass
class Vertex:
	x:float;y:float;z:float;u:float;v:float;r:int;g:int;b:int;a:int;raw_pos:tuple=(_A,_A,_A);raw_uv:tuple=(_A,_A);raw_color:tuple=(_A,_A,_A,_A);w:float=1.;t:float=1.;tail:int=0;offset:int=0
	def raw(self):return self.raw_pos[0],self.raw_pos[1],self.raw_pos[2],self.w,self.raw_color[0],self.raw_color[1],self.raw_color[2],self.raw_color[3],self.raw_uv[0],self.raw_uv[1],self.t,self.tail
@dataclass
class Strip:
	vaddr:int;count:int;vertices:list=field(default_factory=list)
	def triangles(self):
		out=[];v=self.vertices
		for n in range(len(v)-2):
			A=(n,n+2,n+1)if n%2 else(n,n+1,n+2)
			if len(set(A))==3:out.append(A)
		return out
@dataclass
class Packet:
	offset:int;size:int;qwc:int=0;ext:bool=False;n_strips:int=0;strips:list=field(default_factory=list);anomalies:list=field(default_factory=list)
	@property
	def n_vertices(self):return sum(s.count for s in self.strips)
def read_vertex(buf,off):x,y,z,w,r,g,b,a,B,v,t,C=struct.unpack_from(_C,buf,off);A=COLOR_FULL/ALPHA_FULL;return Vertex(x,y,z,B,v,_byte(r*A),_byte(g*A),_byte(b*A),_byte(a*A),(x,y,z),(B,v),(r,g,b,a),w,t,C,off)
def _byte(value):return max(0,min(255,int(round(value))))
def packet_size(n_strips,n_vertices,ext):base=8+(24 if ext else 0)+(STRIP_HDR+4)*n_strips+VSIZE*n_vertices;return(base+15)//16*16+16
def parse(buf,off,size,load_vertices=True):
	B=off;A=Packet(B,size);C=A.anomalies.append
	if B<=0 or B+12>len(buf)or B+size>len(buf):C('paquete fuera del archivo');return A
	A.qwc=u24(buf,B)
	if buf[B+3]!=TAG_DMA:C(f"tag DMA {buf[B+3]:02X} != 60")
	if size!=(A.qwc<<4)+32:C(f"QWC {A.qwc} no cuadra con el tamano {size}")
	if struct.unpack_from('<i',buf,B+4)[0]:C('campo +0x04 distinto de cero')
	A.ext=_be(buf,B+8)==EXT_TAG
	if A.ext:
		for(i,H)in enumerate(EXT_WORDS):
			if _be(buf,B+8+4*i)!=H:C(f"cabecera extendida: palabra {i} inesperada")
	pos=B+(28 if A.ext else 4);fin=B+size;I=S_CFG_EXT if A.ext else S_CFG_PLAIN
	while pos+52<fin:
		F=_be(buf,pos)
		if F==END_TAG:break
		if F!=STRIP_TAG:pos+=4;continue
		D=_be(buf,pos+36)>>24
		if _be(buf,pos+4)!=I:C(f"tira {len(A.strips)}: configuracion inesperada")
		if _be(buf,pos+36)&16777215!=S_W24_LOW:C(f"tira {len(A.strips)}: contador inesperado")
		E=buf[pos+52:pos+56]
		if(E[0],E[1],E[3])!=S_UNPACK or E[2]!=D*3&255:C(f"tira {len(A.strips)}: UNPACK inesperado")
		base=pos+STRIP_HDR
		if base+VSIZE*D+4>fin:C(f"tira {len(A.strips)}: vertices fuera del paquete");break
		G=Strip(base-B,D)
		if load_vertices:G.vertices=[read_vertex(buf,base+VSIZE*k)for k in range(D)]
		if _be(buf,base+VSIZE*D)!=MSCNT:C(f"tira {len(A.strips)}: MSCNT ausente")
		A.strips.append(G);pos=base+VSIZE*D+4
	A.n_strips=len(A.strips)
	if not A.strips:C('paquete sin tiras')
	elif packet_size(A.n_strips,A.n_vertices,A.ext)!=size:C('el tamano del paquete no cuadra con su contenido')
	return A
def write_packet(strips,ext=True):
	A=strips;D=sum(len(A)for A in A);size=packet_size(len(A),D,ext);out=bytearray();out+=bytes((size-32>>4&255,size-32>>12&255,size-32>>20&255,TAG_DMA));out+=struct.pack('<i',0)
	if ext:
		for w in EXT_WORDS:out+=struct.pack(_B,w)
	E=S_CFG_EXT if ext else S_CFG_PLAIN
	for B in A:
		C=len(B);out+=struct.pack('>4I',STRIP_TAG,E,S_W08,S_W0C);out+=bytes(20);out+=struct.pack('>3I',C<<24|S_W24_LOW,S_W28,S_W2C);out+=struct.pack('<i',0);out+=bytes((S_UNPACK[0],S_UNPACK[1],C*3&255,S_UNPACK[2]))
		for v in B:out+=struct.pack(_C,*v)
		out+=struct.pack(_B,MSCNT)
	while len(out)%16:out+=b'\x00'
	out+=struct.pack(_B,END_TAG);out+=bytes(12);return bytes(out)
def rebuild(pk,buf):
	B=[]
	for A in pk.strips:
		if A.vertices:B.append([v.raw()for v in A.vertices])
		else:base=pk.offset+A.vaddr;B.append([struct.unpack_from(_C,buf,base+VSIZE*k)for k in range(A.count)])
	return write_packet(B,pk.ext)
