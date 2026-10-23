_A=False
import os
from..import recursos
from..idioma import t as _tr
from.import ctex_BT3 as ctex
ENTRADA=13
COLORES=16
CARPETA=recursos.assets('tormenta')
RANURAS=('0_rayo_1',128,256),('1_rayo_2',128,256),('2_rayo_3',128,256),('3_destello_1',256,128),('4_destello_2',256,128),('5_destello_3',256,128)
RAYOS=3
def activa(datos):return bool(datos)
def texturas(datos):A=datos;return ctex.parse(A,0)if A else[]
def imagenes(datos):A=datos;return[ctex.decode(A,B,sangrar=_A)[0]for B in texturas(A)]
def con_rayos(datos):
	B=datos
	for A in texturas(B):
		if any(B[A.clut_off+3:A.clut_off+4*A.n_colors:4]):return True
	return _A
def apagar_rayos(datos):
	out=bytearray(datos)
	for A in texturas(bytes(out)):out[A.clut_off:A.clut_off+4*A.n_colors]=bytes(4*A.n_colors)
	return bytes(out)
def ranuras():
	from PIL import Image;A=[]
	for(C,D,E)in RANURAS:
		B=os.path.join(CARPETA,f"{C}.png")
		if not os.path.exists(B):return
		try:A.append((Image.open(B).convert('RGBA'),D,E))
		except Exception:return
	return A
def construir(rayos=True):
	A=ranuras()
	if A is None:raise ValueError(_tr('faltan las texturas en app/assets/tormenta'))
	B=ctex.banco([ctex.nueva(A,B,COLORES,C.resize((A,B)))for(C,A,B)in A],acumular=_A,base=ctex.BASE_EFECTO);return B if rayos else apagar_rayos(B)
