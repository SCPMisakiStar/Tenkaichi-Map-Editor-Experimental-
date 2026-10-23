import os
from.import recursos
from PIL import Image
CARPETA=recursos.assets('genericas')
ARCHIVOS={5:'nubes.png',9:'relieve.png',10:'particulas.png',12:'agua.png',13:'tormenta.png',17:'efecto.png',19:'luna.png',20:'barrera.png'}
_cache={}
def especial(entrada):
	A=entrada
	if A in _cache:return _cache[A]
	archivo=ARCHIVOS.get(A);B=None
	if archivo:
		C=os.path.join(CARPETA,archivo)
		if os.path.exists(C):
			try:B=Image.open(C).convert('RGBA')
			except Exception:B=None
	_cache[A]=B;return B
