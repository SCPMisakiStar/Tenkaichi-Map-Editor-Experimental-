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
	if len(raw)<12:return
	count=struct.unpack_from(_B,raw,0)[0]
	if count==0 or count>65535:return
	B=4+(count+1)*4
	if B>len(raw):return
	D=struct.unpack_from(_B,raw,4)[0];C=next((a for a in ALINEACIONES if D==align_up(B,a)),_A)
	if C is _A:return
	A=[struct.unpack_from(_B,raw,4+4*i)[0]for i in range(count+1)]
	if A[-1]>len(raw)or any(b<a for(a,b)in zip(A,A[1:])):return
	E=[A[i+1]-A[i]for i in range(count)];F=next((a for a in sorted(ALINEACIONES,reverse=_D)if all(A%a==0 for A in E)),1);return C,F
def detect(raw):return alineacion_de(raw)is not _A
@dataclass
class Pck2Entry:
	index:int;offset:int;size:int;data:bytes=b''
	@property
	def tag(self):
		if len(self.data)<4:return''
		raw=self.data[:4]
		if all(32<=b<127 for b in raw):return raw.decode(_C)
		return''
	@property
	def tag_10(self):
		if len(self.data)<20:return''
		raw=self.data[16:20]
		if all(32<=b<127 for b in raw):return raw.decode(_C)
		return''
	@property
	def kind(self):
		if self.size==0:return'vacio'
		if bma3.detect(self.data):return'BMA3'
		return self.tag or self.tag_10 or'?'
@dataclass
class Pck2:
	path:str='';raw:bytes=b'';count:int=0;offsets:list=field(default_factory=list);entries:list=field(default_factory=list);ispair:bool=_D;align:int=PCK2_ALIGN;align_cola:int=PCK2_ALIGN
	@classmethod
	def load(cls,path):
		with open(path,'rb')as A:raw=A.read()
		return cls.from_bytes(raw,path)
	@classmethod
	def from_bytes(cls,raw,path=''):
		A='indice fuera del archivo'
		if len(raw)<8:raise ValueError(_tr('el archivo no es un pak de BT3'))
		count=struct.unpack_from(_B,raw,0)[0]
		if count==0 or count>65535:raise ValueError(_tr('numero de archivos implausible: {0}').format(count))
		offsets=[]
		for i in range(count+1):
			pos=4+4*i
			if pos+4>len(raw)or offsets and pos>=offsets[0]:break
			offsets.append(struct.unpack_from(_B,raw,pos)[0])
		if len(offsets)<2:raise ValueError(_tr(A))
		ispair=offsets[-1]==len(raw)or len(offsets)==count+1;count=len(offsets)-1 if ispair else len(offsets)
		for(a,b)in zip(offsets,offsets[1:]):
			if b<a:raise ValueError(_tr('offsets no monotonos'))
		if offsets[-1]>len(raw):raise ValueError(_tr(A))
		entries=[]
		for i in range(count):start=offsets[i];end=offsets[i+1]if i+1<len(offsets)else len(raw);entries.append(Pck2Entry(i,start,end-start,raw[start:end]))
		obj=cls(path,raw,count,offsets,entries,ispair);obj.align,obj.align_cola=alineacion_de(raw)or(PCK2_ALIGN,PCK2_ALIGN);return obj
	def set_entry(self,index,data):e=self.entries[index];e.data=bytes(data);e.size=len(e.data)
	def rebuild(self,firma=_A):
		if firma is _A:actual=self.firma();firma=actual.encode(_C)if actual else _A
		return build([e.data for e in self.entries],ispair=self.ispair,align=getattr(self,'align',PCK2_ALIGN),firma=firma,align_cola=getattr(self,'align_cola',_A))
	def firma(self):return firma_de(self.raw,self.count)
	def round_trip(self):
		B=False;A=self.rebuild()
		if A==self.raw:return _D,'identico byte a byte'
		if len(A)!=len(self.raw):return B,f"tamano {len(A)} != original {len(self.raw)}"
		C=next(i for i in range(len(A))if A[i]!=self.raw[i]);return B,f"primera diferencia en {C:#x}"
	def save(self,path):
		data=self.rebuild(firma=FIRMA)
		with open(path,'wb')as A:A.write(data)
		return len(data)
	def find_map(self):
		for e in self.entries:
			if bma3.detect(e.data):return e
	def header_report(self):A=4+(self.count+1)*4;first=self.offsets[0]if self.offsets else 0;return{'archivos':self.count,'ispair':self.ispair,'cabecera':A,'align32':align_up(A),'primer_offset':first,'align_ok':first==align_up(A),'centinela':self.offsets[-1]if self.ispair else _A,'tamano':len(self.raw),'vacios':sum(1 for e in self.entries if e.size==0),'firma':self.firma()}
def build(entries_data,ispair=_D,align=PCK2_ALIGN,fill=0,firma=_A,align_cola=_A):
	D=entries_data;n=len(D);slots=n+1 if ispair else n;A=4+slots*4;B=align_up(A,align);offsets=[];body=bytearray();C=B;E=align_cola or align
	for data in D:offsets.append(C);pad=-len(data)%E;body+=data+bytes([fill])*pad;C+=len(data)+pad
	out=bytearray(B);struct.pack_into(_B,out,0,n)
	for(i,F)in enumerate(offsets):struct.pack_into(_B,out,4+4*i,F)
	if ispair:struct.pack_into(_B,out,4+4*n,C)
	if firma and B-A>len(firma):out[A:A+len(firma)]=firma
	out+=body;return bytes(out)
