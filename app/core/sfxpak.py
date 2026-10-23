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
	C=16
	while C+4<=len(A):
		B=struct.unpack_from('<I',A,C)[0]
		if B==NULO:break
		if B+4<=len(A)and A[B:B+4]==PPVA:return B
		C+=4
	raise ValueError(_tr('el PPHD no contiene un bloque PPVA'))
class SfxPak:
	def __init__(A,path=''):A.path=path;A.pck=None;A.ppva=0;A.audios=[]
	@classmethod
	def load(A,path):
		p=A(path);p.pck=pck1.Pck1.load(path)
		if p.pck.count!=2:raise ValueError(_tr('un SFX de mapa tiene dos entradas'))
		p.ppva=_ppva_offset(p.pck.entries[1].data);p._read()
		if len(p.audios)!=AUDIOS:raise ValueError(_tr('tiene {0} audios y un SFX de mapa tiene {1}').format(len(p.audios),AUDIOS))
		return p
	def _read(A):
		G=A.pck.entries[1].data;I=struct.unpack_from('<I',G,A.ppva+4)[0]+8;C=32;A.audios=[];J=A.pck.entries[0].data
		while C<I and A.ppva+C+16<=len(G):
			H=G[A.ppva+C:A.ppva+C+12]
			if H==b'\x00'*12:break
			D,E,B=struct.unpack('<3I',H);D=0 if D==NULO else D;E=0 if E==NULO else E;B=0 if B in(VACIO,NULO)else B;F=len(A.audios);A.audios.append({_C:F,'nombre':NOMBRES[F]if F<len(NOMBRES)else f"Audio {F+1}",_B:E,_D:B,_A:bytes(J[D:D+B])if B else b''});C+=16
	def listados(A):return[A for A in A.audios if A[_C]in LISTADOS]
	def ambiente(A):return A.audios[AMBIENTE]
	def set_audio(B,indice,datos,frecuencia):A=B.audios[indice];A[_A]=bytes(datos);A[_D]=len(A[_A]);A[_B]=int(frecuencia)
	def build(A):
		B=bytearray();D=bytearray(A.pck.entries[1].data)
		for(F,C)in enumerate(A.audios):G=len(B);E=len(C[_A]);B+=C[_A];struct.pack_into('<3I',D,A.ppva+32+16*F,G,C[_B],E if E else VACIO)
		return pck1.build([bytes(B),bytes(D)],ispair=True,align=ALIGN)
	def save(A,path=None):
		B=A.build();destino=path or A.path
		with open(destino,'wb')as C:C.write(B)
		A.path=destino;return len(B)
	def round_trip(A):return A.build()==A.pck.raw
