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
	C=_u(B,A+12)+1;return A,[A+_u(B,A+16+4*C)for C in range(C)]
class SfxPak:
	def __init__(A,path=''):A.path=path;A.pck=None;A.audios=[]
	@classmethod
	def load(A,path):
		p=A(path);p.pck=pck2.Pck2.load(path)
		if p.pck.count!=3:raise ValueError(_tr('un SFX de mapa tiene tres entradas'))
		p._read()
		if len(p.audios)!=AUDIOS:raise ValueError(_tr('tiene {0} audios y un SFX de mapa tiene {1}').format(len(p.audios),AUDIOS))
		return p
	def _read(C):
		B=C.pck.entries[1].data;I=C.pck.entries[0].data;K,E=_registros(B);F=[_u(B,A)for A in E];J=F[1:]+[_i(B,CUERPO)];C.audios=[]
		for(A,G)in enumerate(E):D=bytes(I[F[A]:J[A]]);H=len(D)<=VACIO;C.audios.append({_C:A,'nombre':NOMBRES[A]if A<len(NOMBRES)else f"Audio {A+1}",_B:_h(B,G+4),'banderas':_h(B,G+6),_D:0 if H else len(D),_A:b''if H else D})
	def listados(A):return[A for A in A.audios if A[_C]in LISTADOS]
	def ambiente(A):return A.audios[AMBIENTE]
	def set_audio(B,indice,datos,frecuencia):A=B.audios[indice];A[_A]=bytes(datos);A[_D]=len(A[_A]);A[_B]=int(frecuencia)
	def build(B):
		A=bytearray(B.pck.entries[1].data);H,F=_registros(A);C=bytearray()
		for(D,E)in zip(B.audios,F):G=D[_A]or SONIDO_VACIO;struct.pack_into('<I',A,E,len(C));struct.pack_into('<H',A,E+4,int(D[_B])&65535);C+=G
		struct.pack_into('<i',A,CUERPO,len(C));return pck2.build([bytes(C),bytes(A),B.pck.entries[2].data],ispair=B.pck.ispair,align=ALIGN)
	def save(A,path=None):
		B=A.build();destino=path or A.path
		with open(destino,'wb')as C:C.write(B)
		A.path=destino;return len(B)
	def round_trip(A):return A.build()==A.pck.raw
