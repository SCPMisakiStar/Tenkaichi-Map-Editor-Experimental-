_D='tamano'
_C='indice'
_B='frecuencia'
_A='datos'
import struct
from..idioma import t as _tr
from.import pck2_BT3 as pck2
ALIGN=64
VERS=b'IECSsreV'
HEAD=b'IECSdaeH'
VAGI=b'IECSigaV'
CUERPO=32
OFF_VAGI=48
VACIO=48
AUDIOS=11
AMBIENTE=10
ROMPER=8
NOMBRES='Pisada 1','Pisada 2','Caída fuerte 1','Caída fuerte 2','Sin uso 1','Sin uso 2','Sin uso 3','Sin uso 4','Romper objeto','Impulso','Ambiente'
LISTADOS=0,1,2,3,8,9
SONIDO_VACIO=bytes(16)+bytes((12,1))+bytes(14)+bytes((7,0))+bytes((119,)*14)
def _u(b,o):return struct.unpack_from('<I',b,o)[0]
def _i(b,o):return struct.unpack_from('<i',b,o)[0]
def _h(b,o):return struct.unpack_from('<H',b,o)[0]
def _registros(banco):
	B=banco
	if B[:8]!=VERS or B[16:24]!=HEAD:raise ValueError(_tr('la segunda entrada no es un banco de sonido'))
	A=_i(B,OFF_VAGI)
	if A<=0 or B[A:A+8]!=VAGI:raise ValueError(_tr('el banco no tiene tabla de sonidos'))
	n=_u(B,A+12)+1;return A,[A+_u(B,A+16+4*i)for i in range(n)]
class SfxPak:
	def __init__(self,path=''):self.path=path;self.pck=None;self.audios=[]
	@classmethod
	def load(cls,path):
		p=cls(path);p.pck=pck2.Pck2.load(path)
		if p.pck.count!=3:raise ValueError(_tr('un SFX de mapa tiene tres entradas'))
		p._read()
		if len(p.audios)!=AUDIOS:raise ValueError(_tr('tiene {0} audios y un SFX de mapa tiene {1}').format(len(p.audios),AUDIOS))
		return p
	def _read(self):
		A=self.pck.entries[1].data;F=self.pck.entries[0].data;H,C=_registros(A);D=[_u(A,r)for r in C];G=D[1:]+[_i(A,CUERPO)];self.audios=[]
		for(i,r)in enumerate(C):B=bytes(F[D[i]:G[i]]);E=len(B)<=VACIO;self.audios.append({_C:i,'nombre':NOMBRES[i]if i<len(NOMBRES)else f"Audio {i+1}",_B:_h(A,r+4),'banderas':_h(A,r+6),_D:0 if E else len(B),_A:b''if E else B})
	def listados(self):return[a for a in self.audios if a[_C]in LISTADOS]
	def ambiente(self):return self.audios[AMBIENTE]
	def set_audio(self,indice,datos,frecuencia):a=self.audios[indice];a[_A]=bytes(datos);a[_D]=len(a[_A]);a[_B]=int(frecuencia)
	def build(self):
		A=bytearray(self.pck.entries[1].data);E,C=_registros(A);B=bytearray()
		for(a,r)in zip(self.audios,C):D=a[_A]or SONIDO_VACIO;struct.pack_into('<I',A,r,len(B));struct.pack_into('<H',A,r+4,int(a[_B])&65535);B+=D
		struct.pack_into('<i',A,CUERPO,len(B));return pck2.build([bytes(B),bytes(A),self.pck.entries[2].data],ispair=self.pck.ispair,align=ALIGN)
	def save(self,path=None):
		A=self.build();destino=path or self.path
		with open(destino,'wb')as B:B.write(A)
		self.path=destino;return len(A)
	def round_trip(self):return self.build()==self.pck.raw
