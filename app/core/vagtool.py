_B='>I'
_A=False
import struct
from pathlib import Path
import numpy as np
from.import vag
from.idioma import t as _tr
CABECERA=48
MAGIC=b'VAGp'
VERSION=3
SIN_DATOS=4294967280
FRECUENCIA_DEFECTO=22050
def disponible():return True
def cabecera(tamano,frecuencia,nombre='1'):A=tamano;out=MAGIC;out+=struct.pack(_B,VERSION);out+=struct.pack(_B,0);out+=struct.pack(_B,A if A else SIN_DATOS);out+=struct.pack(_B,int(frecuencia));out+=struct.pack(_B,0)*3;return out+nombre.encode('ascii','ignore')[:16].ljust(16,b'\x00')
def envolver(datos,frecuencia,nombre='1'):A=datos;return cabecera(len(A),frecuencia,nombre)+(A or b'\x00'*16)
def desenvolver(bruto):
	A=bruto
	if A[:4]!=MAGIC:raise ValueError(_tr('el archivo no es un VAG'))
	frecuencia=struct.unpack_from(_B,A,16)[0];B=A[CABECERA:]
	if all(b==0 for b in B):B=b''
	return B,frecuencia
FIN_FLUJO=1
FIN_REPRODUCCION=7
TRAMA=16
def sin_bucle_vag(datos):
	B=datos
	if len(B)<TRAMA*2:return B
	A=bytearray(B)
	for i in range(len(A)//TRAMA):A[i*TRAMA+1]=0
	n=len(A)//TRAMA;A[(n-2)*TRAMA+1]=FIN_FLUJO;A[(n-1)*TRAMA+1]=FIN_REPRODUCCION;return bytes(A)
def a_wav(datos,frecuencia,destino,nombre='1'):A=datos;B=vag.decodificar(A,saltar_muda=_lleva_muda(A));vag.escribir_wav(destino,B,frecuencia or FRECUENCIA_DEFECTO);return Path(destino)
def _lleva_muda(datos):A=datos;return len(A)>=vag.TRAMA and not any(A[:vag.TRAMA])
def desde_wav(wav,forzar_bucle=_A,sin_bucle=_A,como_ambiente=_A,frecuencia=None):
	B=forzar_bucle;A,origen=vag.leer_wav(str(wav));destino=int(frecuencia)if frecuencia else origen
	if destino!=origen:A=vag.remuestrear(A,origen,destino)
	if como_ambiente:B=_A
	return vag.codificar(A,bucle=B),destino
def importar(ruta,forzar_bucle=_A,sin_bucle=_A,como_ambiente=_A,frecuencia=None):
	A=ruta;A=Path(A)
	if A.suffix.lower()=='.vag':B,C=desenvolver(A.read_bytes())
	else:B,C=desde_wav(A,forzar_bucle,sin_bucle,como_ambiente,frecuencia)
	return sin_bucle_vag(B)if como_ambiente else B,C
