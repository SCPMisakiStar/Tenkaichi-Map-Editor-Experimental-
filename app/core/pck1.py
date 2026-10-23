_C='ascii'
_B=None
_A='>I'
import struct
from dataclasses import dataclass,field
from.idioma import t as _tr
PCK1_ALIGN=32
BMA7_MAGIC=1611373182
FIRMA=b'Los ijue30s'
def firma_de(raw,count):A=4+(count+1)*4;hueco=raw[A:align_up(A)];B=hueco.split(b'\x00')[0];return B.decode(_C,'ignore')if B else''
@dataclass
class Pck1Entry:
	index:int;offset:int;size:int;data:bytes=b''
	@property
	def magic_be(self):
		if len(self.data)<4:return
		return struct.unpack_from(_A,self.data,0)[0]
	@property
	def tag(self):
		if len(self.data)<4:return''
		A=self.data[:4]
		if all(32<=A<127 for A in A):return A.decode(_C)
		return''
	@property
	def kind(self):
		A=self
		if A.size==0:return'vacio'
		if A.magic_be==BMA7_MAGIC:return'BMA7'
		return A.tag or'?'
@dataclass
class Pck1:
	path:str='';raw:bytes=b'';count:int=0;offsets:list=field(default_factory=list);entries:list=field(default_factory=list);ispair:bool=True
	@classmethod
	def load(A,path):
		with open(path,'rb')as B:C=B.read()
		return A.from_bytes(C,path)
	@classmethod
	def from_bytes(H,raw,path=''):
		B=raw
		if len(B)<8:raise ValueError(_tr('el archivo no es un pak de TTT'))
		count=struct.unpack_from(_A,B,0)[0]
		if count==0 or count>65535:raise ValueError(_tr('numero de archivos implausible: {0}').format(count))
		A=[]
		for C in range(count+1):
			pos=4+4*C
			if pos+4>len(B)or A and pos>=A[0]:break
			E=struct.unpack_from(_A,B,pos)[0]
			if C and E==0:break
			A.append(E)
		if len(A)<2:raise ValueError(_tr('indice fuera del archivo'))
		ispair=A[-1]==len(B)
		if not ispair and len(A)==count+1:A=A[:count]
		count=len(A)-1 if ispair else len(A)
		for(I,J)in zip(A,A[1:]):
			if J<I:raise ValueError(_tr('offsets no monotonos'))
		F=[]
		for C in range(count):D=A[C];G=A[C+1]if C+1<len(A)else len(B);F.append(Pck1Entry(C,D,G-D,B[D:G]))
		return H(path,B,count,A,F,ispair)
	def set_entry(B,index,data):A=B.entries[index];A.data=bytes(data);A.size=len(A.data)
	def rebuild(A,firma=_B):
		if firma is _B:B=A.firma();firma=B.encode(_C)if B else _B
		return build([A.data for A in A.entries],ispair=A.ispair,firma=firma)
	def firma(A):return firma_de(A.raw,A.count)
	def round_trip(A):
		C=False;B=A.rebuild()
		if B==A.raw:return True,'identico byte a byte'
		if len(B)!=len(A.raw):return C,f"tamano {len(B)} != original {len(A.raw)}"
		D=next(C for C in range(len(B))if B[C]!=A.raw[C]);return C,f"primera diferencia en {D:#x}"
	def save(A,path):
		data=A.rebuild(firma=FIRMA)
		with open(path,'wb')as B:B.write(data)
		return len(data)
	def find_map(B):
		for A in B.entries:
			if A.size>=128 and A.magic_be==BMA7_MAGIC:return A
	def header_report(A):B=4+(A.count+1)*4;C=(B+PCK1_ALIGN-1)//PCK1_ALIGN*PCK1_ALIGN;D=A.offsets[0]if A.offsets else 0;return{'archivos':A.count,'ispair':A.ispair,'cabecera':B,'align32':C,'primer_offset':D,'align_ok':D==C,'centinela':A.offsets[-1]if A.ispair else _B,'tamano':len(A.raw),'vacios':sum(1 for A in A.entries if A.size==0),'firma':A.firma()}
def align_up(value,align=PCK1_ALIGN):return(value+align-1)//align*align
def build(entries_data,ispair=True,align=PCK1_ALIGN,fill=0,firma=_B):
	E=entries_data;A=len(E);slots=A+1 if ispair else A;B=4+slots*4;C=align_up(B,align);F=[];G=bytearray();D=C
	for data in E:F.append(D);H=-len(data)%align;G+=data+bytes([fill])*H;D+=len(data)+H
	out=bytearray(C);struct.pack_into(_A,out,0,A)
	for(I,J)in enumerate(F):struct.pack_into(_A,out,4+4*I,J)
	if ispair:struct.pack_into(_A,out,4+4*A,D)
	if firma and C-B>len(firma):out[B:B+len(firma)]=firma
	out+=G;return bytes(out)
