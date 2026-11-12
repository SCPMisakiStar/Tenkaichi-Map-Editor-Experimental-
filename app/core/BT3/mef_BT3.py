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
	def de(self,seccion):return[e for e in self.emisores if e.seccion==seccion]
def valid(data):return len(data)>=CAB and data[0:4]==MAGIC
def parse(data):
	m=Mef(bytes(data))
	if not valid(data):return m
	m.cab=struct.unpack_from(_A,data,4)
	for s in range(SECCIONES):
		n,B=m.cab[1+2*s],m.cab[2+2*s]
		if B+REG*n>len(data):m.anomalies.append(_tr('sección {0} fuera del archivo').format(s));continue
		for i in range(n):A=B+REG*i;f=struct.unpack_from(_B,data,A);t=struct.unpack_from(_C,data,A+24);C=tuple(data[A+30:A+34]);m.emisores.append(Emisor(s,i,A,f[0:3],f[3],f[4],f[5],t,C,bytes(data[A+34:A+REG])))
	return m
def build(m):
	out=bytearray(m.data)
	for e in m.emisores:struct.pack_into(_B,out,e.off,e.pos[0],e.pos[1],e.pos[2],e.radio,e.altura,e.velocidad);struct.pack_into(_C,out,e.off+24,*e.tiempos);out[e.off+30:e.off+34]=bytes(e.color);out[e.off+34:e.off+REG]=e.cola
	return bytes(out)
def vacio():return MAGIC+struct.pack(_A,0,0,CAB,0,CAB,0,CAB)
def nuevo(emisores):
	B=bytearray();C=[0]
	for s in range(SECCIONES):
		D=[e for e in emisores if e[0]==s];C+=[len(D),CAB+len(B)]
		for(H,pos,radio,E,F,G,color)in D:A=bytearray(REG);struct.pack_into(_B,A,0,pos[0],pos[1],pos[2],radio,E,F);struct.pack_into(_C,A,24,*G);A[30:34]=bytes(color);B+=A
	return MAGIC+struct.pack(_A,*C)+bytes(B)
def reconstruir(emisores):
	B=bytearray();C=[0]
	for s in range(SECCIONES):
		D=[e for e in emisores if e.seccion==s];C+=[len(D),CAB+len(B)]
		for e in D:A=bytearray(REG);struct.pack_into(_B,A,0,e.pos[0],e.pos[1],e.pos[2],e.radio,e.altura,e.velocidad);struct.pack_into(_C,A,24,*e.tiempos);A[30:34]=bytes(e.color);A[34:REG]=(e.cola or b'')[:REG-34].ljust(REG-34,b'\x00');B+=A
	return MAGIC+struct.pack(_A,*C)+bytes(B)
def plantilla(seccion,pos):
	A=seccion
	if A==0:return Emisor(0,0,0,pos,1e2,1e3,.1,(100,20,30),(255,180,134,120),bytes(REG-34))
	return Emisor(A,0,0,pos,1.,2e1,1.83,(90,1,27823),(93,8,153,99),bytes(REG-34))
def color_rgba(e):return tuple(A/ESCALA_PS2 for A in e.color)
def integrity(m):
	A='ok';out=[(_tr('emisores'),str(len(m.emisores)),A)]
	for s in range(SECCIONES):out.append((_tr(NOMBRES[s]),str(len(m.de(s))),A))
	out.append((_tr('round-trip'),'',A if build(m)==m.data else _tr('no reproduce el original')))
	if m.anomalies:out.append((_tr('avisos'),str(len(m.anomalies)),m.anomalies[0]))
	return out
