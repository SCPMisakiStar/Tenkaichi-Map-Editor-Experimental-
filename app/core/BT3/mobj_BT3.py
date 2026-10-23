_E='<4sIII'
_D='ficha'
_C='nombre'
_B='piezas'
_A=None
import hashlib,os,struct
from..import recursos
from..idioma import t as _tr
MAGIA=b'MOBJ'
VERSION=1
EXT='.mobj'
CARPETA=recursos.assets('objetos')
PIEZAS=3
def escribir(piezas,nombre='',ficha=_A):
	C=ficha;B=b'\x00';crudo=nombre.encode('utf-8')[:120];D=-len(crudo)%4;A=list(piezas)[:PIEZAS]
	if C:A.append(bytes(C)[:64].ljust(64,B))
	out=bytearray();out+=struct.pack(_E,MAGIA,VERSION,len(A),len(crudo));out+=crudo+B*D
	for p in A:out+=struct.pack('<I',len(p));out+=p;out+=B*(-len(p)%4)
	return bytes(out)
def leer(datos):
	A=datos
	if len(A)<16 or A[:4]!=MAGIA:raise ValueError(_tr('el archivo no es un objeto animado'))
	G,D,E,B=struct.unpack_from(_E,A,0)
	if D!=VERSION:raise ValueError(_tr('versión de objeto no soportada'))
	p=16+B+-B%4;F=A[16:16+B].decode('utf-8','ignore');piezas=[]
	for H in range(E):
		if p+4>len(A):raise ValueError(_tr('el archivo está incompleto'))
		C=struct.unpack_from('<I',A,p)[0];p+=4;piezas.append(bytes(A[p:p+C]));p+=C+-C%4
	return{_C:F,_B:piezas[:PIEZAS],_D:piezas[PIEZAS]if len(piezas)>PIEZAS else _A}
def guardar(ruta,piezas,nombre='',ficha=_A):
	with open(ruta,'wb')as A:A.write(escribir(piezas,nombre,ficha))
def cargar(ruta):
	with open(ruta,'rb')as A:return leer(A.read())
def firma(piezas):
	if len(piezas)<2:return''
	return hashlib.sha1(piezas[1]).hexdigest()
def firma_suave(piezas):
	from.import epck_BT3 as A;B=list(piezas)[:PIEZAS]
	try:C=A.nodos(B);return len(C),tuple(len(A['tiras'])for A in C),tuple((A.width,A.height)for A in A.texturas(B))
	except Exception:return
def presets():
	B=[]
	if not os.path.isdir(CARPETA):return B
	for archivo in sorted(os.listdir(CARPETA)):
		if not archivo.lower().endswith(EXT):continue
		try:A=cargar(os.path.join(CARPETA,archivo))
		except Exception:continue
		C=_A;D=os.path.join(CARPETA,os.path.splitext(archivo)[0]+'.png')
		if os.path.exists(D):
			try:from PIL import Image;C=Image.open(D).convert('RGBA')
			except Exception:C=_A
		B.append({'archivo':archivo,_C:A[_C]or os.path.splitext(archivo)[0],_B:A[_B],_D:A.get(_D),'img':C,'firma':firma(A[_B]),'forma':firma_suave(A[_B])})
	return B
