_D='tamano'
_C='indice'
_B='frecuencia'
_A='datos'
import struct
from.import pck1
from.idioma import t as _tr
PPHD=b'PPHD'
PPVA=b'PPVA'
ALIGN=64
VACIO=4294967248
NULO=4294967295
AUDIOS=11
AMBIENTE=10
ROMPER=8
NOMBRES='Pisada 1','Pisada 2','Caída fuerte 1','Caída fuerte 2','Sin uso 1','Sin uso 2','Sin uso 3','Sin uso 4','Romper objeto','Impulso','Ambiente'
LISTADOS=0,1,2,3,8,9
def _ppva_offset(pphd):
	A=pphd
	if A[:4]!=PPHD:raise ValueError(_tr('la segunda entrada no es un PPHD'))
	B=16
	while B+4<=len(A):
		v=struct.unpack_from('<I',A,B)[0]
		if v==NULO:break
		if v+4<=len(A)and A[v:v+4]==PPVA:return v
		B+=4
	raise ValueError(_tr('el PPHD no contiene un bloque PPVA'))
class SfxPak:
	def __init__(self,path=''):self.path=path;self.pck=None;self.ppva=0;self.audios=[]
	@classmethod
	def load(cls,path):
		p=cls(path);p.pck=pck1.Pck1.load(path)
		if p.pck.count!=2:raise ValueError(_tr('un SFX de mapa tiene dos entradas'))
		p.ppva=_ppva_offset(p.pck.entries[1].data);p._read()
		if len(p.audios)!=AUDIOS:raise ValueError(_tr('tiene {0} audios y un SFX de mapa tiene {1}').format(len(p.audios),AUDIOS))
		return p
	def _read(self):
		E=self.pck.entries[1].data;fin=struct.unpack_from('<I',E,self.ppva+4)[0]+8;B=32;self.audios=[];G=self.pck.entries[0].data
		while B<fin and self.ppva+B+16<=len(E):
			F=E[self.ppva+B:self.ppva+B+12]
			if F==b'\x00'*12:break
			C,D,A=struct.unpack('<3I',F);C=0 if C==NULO else C;D=0 if D==NULO else D;A=0 if A in(VACIO,NULO)else A;i=len(self.audios);self.audios.append({_C:i,'nombre':NOMBRES[i]if i<len(NOMBRES)else f"Audio {i+1}",_B:D,_D:A,_A:bytes(G[C:C+A])if A else b''});B+=16
	def listados(self):return[a for a in self.audios if a[_C]in LISTADOS]
	def ambiente(self):return self.audios[AMBIENTE]
	def set_audio(self,indice,datos,frecuencia):a=self.audios[indice];a[_A]=bytes(datos);a[_D]=len(a[_A]);a[_B]=int(frecuencia)
	def build(self):
		A=bytearray();B=bytearray(self.pck.entries[1].data)
		for(i,a)in enumerate(self.audios):D=len(A);C=len(a[_A]);A+=a[_A];struct.pack_into('<3I',B,self.ppva+32+16*i,D,a[_B],C if C else VACIO)
		return pck1.build([bytes(A),bytes(B)],ispair=True,align=ALIGN)
	def save(self,path=None):
		A=self.build();destino=path or self.path
		with open(destino,'wb')as B:B.write(A)
		self.path=destino;return len(A)
	def round_trip(self):return self.build()==self.pck.raw
