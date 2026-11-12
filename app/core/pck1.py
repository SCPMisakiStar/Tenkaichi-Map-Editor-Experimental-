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
		raw=self.data[:4]
		if all(32<=b<127 for b in raw):return raw.decode(_C)
		return''
	@property
	def kind(self):
		if self.size==0:return'vacio'
		if self.magic_be==BMA7_MAGIC:return'BMA7'
		return self.tag or'?'
@dataclass
class Pck1:
	path:str='';raw:bytes=b'';count:int=0;offsets:list=field(default_factory=list);entries:list=field(default_factory=list);ispair:bool=True
	@classmethod
	def load(cls,path):
		with open(path,'rb')as A:raw=A.read()
		return cls.from_bytes(raw,path)
	@classmethod
	def from_bytes(cls,raw,path=''):
		if len(raw)<8:raise ValueError(_tr('el archivo no es un pak de TTT'))
		count=struct.unpack_from(_A,raw,0)[0]
		if count==0 or count>65535:raise ValueError(_tr('numero de archivos implausible: {0}').format(count))
		offsets=[]
		for i in range(count+1):
			pos=4+4*i
			if pos+4>len(raw)or offsets and pos>=offsets[0]:break
			v=struct.unpack_from(_A,raw,pos)[0]
			if i and v==0:break
			offsets.append(v)
		if len(offsets)<2:raise ValueError(_tr('indice fuera del archivo'))
		ispair=offsets[-1]==len(raw)
		if not ispair and len(offsets)==count+1:offsets=offsets[:count]
		count=len(offsets)-1 if ispair else len(offsets)
		for(a,b)in zip(offsets,offsets[1:]):
			if b<a:raise ValueError(_tr('offsets no monotonos'))
		entries=[]
		for i in range(count):start=offsets[i];end=offsets[i+1]if i+1<len(offsets)else len(raw);entries.append(Pck1Entry(i,start,end-start,raw[start:end]))
		return cls(path,raw,count,offsets,entries,ispair)
	def set_entry(self,index,data):e=self.entries[index];e.data=bytes(data);e.size=len(e.data)
	def rebuild(self,firma=_B):
		if firma is _B:actual=self.firma();firma=actual.encode(_C)if actual else _B
		return build([e.data for e in self.entries],ispair=self.ispair,firma=firma)
	def firma(self):return firma_de(self.raw,self.count)
	def round_trip(self):
		B=False;A=self.rebuild()
		if A==self.raw:return True,'identico byte a byte'
		if len(A)!=len(self.raw):return B,f"tamano {len(A)} != original {len(self.raw)}"
		C=next(i for i in range(len(A))if A[i]!=self.raw[i]);return B,f"primera diferencia en {C:#x}"
	def save(self,path):
		data=self.rebuild(firma=FIRMA)
		with open(path,'wb')as A:A.write(data)
		return len(data)
	def find_map(self):
		for e in self.entries:
			if e.size>=128 and e.magic_be==BMA7_MAGIC:return e
	def header_report(self):A=4+(self.count+1)*4;aligned=(A+PCK1_ALIGN-1)//PCK1_ALIGN*PCK1_ALIGN;first=self.offsets[0]if self.offsets else 0;return{'archivos':self.count,'ispair':self.ispair,'cabecera':A,'align32':aligned,'primer_offset':first,'align_ok':first==aligned,'centinela':self.offsets[-1]if self.ispair else _B,'tamano':len(self.raw),'vacios':sum(1 for e in self.entries if e.size==0),'firma':self.firma()}
def align_up(value,align=PCK1_ALIGN):return(value+align-1)//align*align
def build(entries_data,ispair=True,align=PCK1_ALIGN,fill=0,firma=_B):
	D=entries_data;n=len(D);slots=n+1 if ispair else n;A=4+slots*4;B=align_up(A,align);offsets=[];body=bytearray();C=B
	for data in D:offsets.append(C);pad=-len(data)%align;body+=data+bytes([fill])*pad;C+=len(data)+pad
	out=bytearray(B);struct.pack_into(_A,out,0,n)
	for(i,E)in enumerate(offsets):struct.pack_into(_A,out,4+4*i,E)
	if ispair:struct.pack_into(_A,out,4+4*n,C)
	if firma and B-A>len(firma):out[A:A+len(firma)]=firma
	out+=body;return bytes(out)
