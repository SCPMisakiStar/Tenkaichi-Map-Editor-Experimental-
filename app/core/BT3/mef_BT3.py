_C='<3H'
_B='<6f'
_A='<7i'
import struct
from dataclasses import dataclass,field
from..idioma import t as _tr
MAGIC=b'MEF0'
CAB=32
REG=48
SECCIONES=3
ESCALA_PS2=255.
NOMBRES='Columna','Bruma','Especial'
@dataclass
class Emisor:seccion:int;index:int;off:int;pos:tuple;radio:float;altura:float;velocidad:float;tiempos:tuple;color:tuple;cola:bytes=b''
@dataclass
class Mef:
	data:bytes=b'';cab:tuple=();emisores:list=field(default_factory=list);anomalies:list=field(default_factory=list)
	def de(A,seccion):return[A for A in A.emisores if A.seccion==seccion]
def valid(data):return len(data)>=CAB and data[0:4]==MAGIC
def parse(data):
	m=Mef(bytes(data))
	if not valid(data):return m
	m.cab=struct.unpack_from(_A,data,4)
	for B in range(SECCIONES):
		D,E=m.cab[1+2*B],m.cab[2+2*B]
		if E+REG*D>len(data):m.anomalies.append(_tr('sección {0} fuera del archivo').format(B));continue
		for F in range(D):A=E+REG*F;C=struct.unpack_from(_B,data,A);G=struct.unpack_from(_C,data,A+24);H=tuple(data[A+30:A+34]);m.emisores.append(Emisor(B,F,A,C[0:3],C[3],C[4],C[5],G,H,bytes(data[A+34:A+REG])))
	return m
def build(m):
	out=bytearray(m.data)
	for A in m.emisores:struct.pack_into(_B,out,A.off,A.pos[0],A.pos[1],A.pos[2],A.radio,A.altura,A.velocidad);struct.pack_into(_C,out,A.off+24,*A.tiempos);out[A.off+30:A.off+34]=bytes(A.color);out[A.off+34:A.off+REG]=A.cola
	return bytes(out)
def vacio():return MAGIC+struct.pack(_A,0,0,CAB,0,CAB,0,CAB)
def nuevo(emisores):
	B=bytearray();C=[0]
	for E in range(SECCIONES):
		D=[A for A in emisores if A[0]==E];C+=[len(D),CAB+len(B)]
		for(J,pos,radio,F,G,H,I)in D:A=bytearray(REG);struct.pack_into(_B,A,0,pos[0],pos[1],pos[2],radio,F,G);struct.pack_into(_C,A,24,*H);A[30:34]=bytes(I);B+=A
	return MAGIC+struct.pack(_A,*C)+bytes(B)
def reconstruir(emisores):
	C=bytearray();D=[0]
	for F in range(SECCIONES):
		E=[A for A in emisores if A.seccion==F];D+=[len(E),CAB+len(C)]
		for A in E:B=bytearray(REG);struct.pack_into(_B,B,0,A.pos[0],A.pos[1],A.pos[2],A.radio,A.altura,A.velocidad);struct.pack_into(_C,B,24,*A.tiempos);B[30:34]=bytes(A.color);B[34:REG]=(A.cola or b'')[:REG-34].ljust(REG-34,b'\x00');C+=B
	return MAGIC+struct.pack(_A,*D)+bytes(C)
def plantilla(seccion,pos):
	A=seccion
	if A==0:return Emisor(0,0,0,pos,1e2,1e3,.1,(100,20,30),(255,180,134,120),bytes(REG-34))
	return Emisor(A,0,0,pos,1.,2e1,1.83,(90,1,27823),(93,8,153,99),bytes(REG-34))
def color_rgba(e):return tuple(A/ESCALA_PS2 for A in e.color)
def integrity(m):
	A='ok';out=[(_tr('emisores'),str(len(m.emisores)),A)]
	for B in range(SECCIONES):out.append((_tr(NOMBRES[B]),str(len(m.de(B))),A))
	out.append((_tr('round-trip'),'',A if build(m)==m.data else _tr('no reproduce el original')))
	if m.anomalies:out.append((_tr('avisos'),str(len(m.anomalies)),m.anomalies[0]))
	return out
