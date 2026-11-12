_B='especial'
_A='Especial'
import os,re
from.import idioma,recursos
from PIL import Image
CARPETA=recursos.assets('cielos')
COLORES=256
EXTENSIONES='.png','.bmp','.tga','.jpg','.jpeg','.gif'
MOMENTOS=('Día','dia'),('Tarde','tarde'),('Noche','noche'),(_A,_B)
def momentos():return[m for(m,A)in MOMENTOS]
def _orden(nombre):A=nombre;n=re.findall('\\d+',os.path.splitext(A)[0]);return int(n[-1])if n else 0,A.lower()
def texturas(momento):
	A=dict((m,p)for(m,p)in MOMENTOS).get(momento)
	if A is None or not os.path.isdir(CARPETA):return[]
	B=[f for f in os.listdir(CARPETA)if f.lower().startswith(A+'_')and os.path.splitext(f)[1].lower()in EXTENSIONES];return sorted(B,key=_orden)
def imagen(archivo):
	A=os.path.join(CARPETA,archivo)
	if not os.path.exists(A):return
	try:return Image.open(A).convert('RGBA')
	except Exception:return
PREFIJOS={'dia':'Día','tarde':'Tarde','noche':'Noche',_B:_A}
def etiqueta(archivo):base=os.path.splitext(archivo)[0];trozos=base.split('_');A=idioma.t(PREFIJOS.get(trozos[0],trozos[0].capitalize()));return' '.join([A]+trozos[1:])
