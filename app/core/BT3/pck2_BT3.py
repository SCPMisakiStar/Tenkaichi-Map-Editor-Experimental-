_D=True
_C='ascii'
_B='<I'
_A=None
import struct
from dataclasses import dataclass,field
from..idioma import t as _tr
from..pck1 import FIRMA
from.import bma3_BT3 as bma3
PCK2_ALIGN=32
ALINEACIONES=32,16,64,128
def align_up(value,align=PCK2_ALIGN):return(value+align-1)//align*align
def firma_de(raw,count):A=4+(count+1)*4;hueco=raw[A:align_up(A)];B=hueco.split(b'\x00')[0];return B.decode(_C,'ignore')if B else''
def alineacion_de(raw):
	A=raw
	if len(A)<12:return
	count=struct.unpack_from(_B,A,0)[0]
	if count==0 or count>65535:return
	C=4+(count+1)*4
	if C>len(A):return
	E=struct.unpack_from(_B,A,4)[0];D=next((A for A in ALINEACIONES if E==align_up(C,A)),_A)
	if D is _A:return
	B=[struct.unpack_from(_B,A,4+4*B)[0]for B in range(count+1)]
	if B[-1]>len(A)or any(B<A for(A,B)in zip(B,B[1:])):return
	F=[B[A+1]-B[A]for A in range(count)];G=next((A for A in sorted(ALINEACIONES,reverse=_D)if all(B%A==0 for B in F)),1);return D,G
def detect(raw):return alineacion_de(raw)is not _A
@dataclass
class Pck2Entry:
	index:int;offset:int;size:int;data:bytes=b''
	@property
	def tag(self):
		if len(self.data)<4:return''
		A=self.data[:4]
		if all(32<=A<127 for A in A):return A.decode(_C)
		return''
	@property
	def tag_10(self):
		if len(self.data)<20:return''
		A=self.data[16:20]
		if all(32<=A<127 for A in A):return A.decode(_C)
		return''
	@property
	def kind(self):
		A=self
		if A.size==0:return'vacio'
		if bma3.detect(A.data):return'BMA3'
		return A.tag or A.tag_10 or'?'
@dataclass
class Pck2:
	path:str='';raw:bytes=b'';count:int=0;offsets:list=field(default_factory=list);entries:list=field(default_factory=list);ispair:bool=_D;align:int=PCK2_ALIGN;align_cola:int=PCK2_ALIGN
	@classmethod
	def load(A,path):
		with open(path,'rb')as B:C=B.read()
		return A.from_bytes(C,path)
	@classmethod
	def from_bytes(I,raw,path=''):
		H='indice fuera del archivo';B=raw
		if len(B)<8:raise ValueError(_tr('el archivo no es un pak de BT3'))
		count=struct.unpack_from(_B,B,0)[0]
		if count==0 or count>65535:raise ValueError(_tr('numero de archivos implausible: {0}').format(count))
		A=[]
		for C in range(count+1):
			pos=4+4*C
			if pos+4>len(B)or A and pos>=A[0]:break
			A.append(struct.unpack_from(_B,B,pos)[0])
		if len(A)<2:raise ValueError(_tr(H))
		ispair=A[-1]==len(B)or len(A)==count+1;count=len(A)-1 if ispair else len(A)
		for(J,K)in zip(A,A[1:]):
			if K<J:raise ValueError(_tr('offsets no monotonos'))
		if A[-1]>len(B):raise ValueError(_tr(H))
		F=[]
		for C in range(count):D=A[C];G=A[C+1]if C+1<len(A)else len(B);F.append(Pck2Entry(C,D,G-D,B[D:G]))
		E=I(path,B,count,A,F,ispair);E.align,E.align_cola=alineacion_de(B)or(PCK2_ALIGN,PCK2_ALIGN);return E
	def set_entry(B,index,data):A=B.entries[index];A.data=bytes(data);A.size=len(A.data)
	def rebuild(A,firma=_A):
		if firma is _A:B=A.firma();firma=B.encode(_C)if B else _A
		return build([A.data for A in A.entries],ispair=A.ispair,align=getattr(A,'align',PCK2_ALIGN),firma=firma,align_cola=getattr(A,'align_cola',_A))
	def firma(A):return firma_de(A.raw,A.count)
	def round_trip(A):
		C=False;B=A.rebuild()
		if B==A.raw:return _D,'identico byte a byte'
		if len(B)!=len(A.raw):return C,f"tamano {len(B)} != original {len(A.raw)}"
		D=next(C for C in range(len(B))if B[C]!=A.raw[C]);return C,f"primera diferencia en {D:#x}"
	def save(A,path):
		data=A.rebuild(firma=FIRMA)
		with open(path,'wb')as B:B.write(data)
		return len(data)
	def find_map(B):
		for A in B.entries:
			if bma3.detect(A.data):return A
	def header_report(A):B=4+(A.count+1)*4;C=A.offsets[0]if A.offsets else 0;return{'archivos':A.count,'ispair':A.ispair,'cabecera':B,'align32':align_up(B),'primer_offset':C,'align_ok':C==align_up(B),'centinela':A.offsets[-1]if A.ispair else _A,'tamano':len(A.raw),'vacios':sum(1 for A in A.entries if A.size==0),'firma':A.firma()}
def build(entries_data,ispair=_D,align=PCK2_ALIGN,fill=0,firma=_A,align_cola=_A):
	E=entries_data;A=len(E);slots=A+1 if ispair else A;B=4+slots*4;C=align_up(B,align);F=[];G=bytearray();D=C;I=align_cola or align
	for data in E:F.append(D);H=-len(data)%I;G+=data+bytes([fill])*H;D+=len(data)+H
	out=bytearray(C);struct.pack_into(_B,out,0,A)
	for(J,K)in enumerate(F):struct.pack_into(_B,out,4+4*J,K)
	if ispair:struct.pack_into(_B,out,4+4*A,D)
	if firma and C-B>len(firma):out[B:B+len(firma)]=firma
	out+=G;return bytes(out)
