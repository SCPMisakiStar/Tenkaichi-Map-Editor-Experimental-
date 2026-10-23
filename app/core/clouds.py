_F='especial'
_E='dl_bytes'
_D='color'
_C='Tarde'
_B='id'
_A=None
import hashlib,os,re,struct
from PIL import Image
from.import builder,displaylist,mpart,idioma,recursos
from.idioma import t as _tr
CARPETA=recursos.assets('nubes')
MALLAS=os.path.join(CARPETA,'mallas')
EXTRAS=os.path.join(MALLAS,'extra')
EXTRA='extra'
GRUPO_ANIM=7
COLORES=16
CAPAS={'Normales':('normal.mpart',),'Dobles':('doble_1.mpart','doble_2.mpart'),'Cielo':('cielo.mpart',)}
MOMENTOS=('Nubes','nube'),(_C,'tarde'),('Especiales',_F)
PRESETS_LUZ={_B:'Día',_D:(255,252,245)},{_B:_C,_D:(235,138,72)},{_B:'Noche',_D:(64,73,96)}
def preset_luz(nombre):
	for p in PRESETS_LUZ:
		if p[_B]==nombre:return p
EXTENSIONES='.png','.bmp','.tga','.jpg','.jpeg','.gif'
def momentos():return[m for(m,A)in MOMENTOS]
def _orden(nombre):A=nombre;B=re.findall('\\d+',os.path.splitext(A)[0]);return int(B[-1])if B else 0,A.lower()
def texturas(momento):
	B=dict(MOMENTOS).get(momento)
	if B is _A or not os.path.isdir(CARPETA):return[]
	A=[A for A in os.listdir(CARPETA)if A.lower().startswith(B+'_')and os.path.splitext(A)[1].lower()in EXTENSIONES];return sorted(A,key=_orden)
def imagen(archivo):
	A=os.path.join(CARPETA,archivo)
	if not os.path.exists(A):return
	try:return Image.open(A).convert('RGBA')
	except Exception:return
PREFIJOS={'nube':'Nube','tarde':_C,_F:'Especial'}
def etiqueta(archivo):base=os.path.splitext(archivo)[0];trozos=base.split('_');A=idioma.t(PREFIJOS.get(trozos[0],trozos[0].capitalize()));return' '.join([A]+trozos[1:])
def malla(archivo):
	A=os.path.join(MALLAS,archivo)
	if not os.path.isfile(A):raise ValueError(_tr('falta {0} en app/assets/nubes/mallas').format(archivo))
	C=mpart.load(A);B=C.get('parts',[])
	if not B:raise ValueError(_tr('{0} no contiene partes').format(archivo))
	return B[0]
def _huella(buf,off,size):
	C=displaylist.parse(buf,off,size);crudo=bytearray()
	for B in C.strips:
		crudo+=struct.pack('<2H',B.count&65535,B.prim&65535)
		for A in B.vertices:crudo+=struct.pack('<2H3h',A.raw_uv[0],A.raw_uv[1],A.raw_pos[0],A.raw_pos[1],A.raw_pos[2])
	return hashlib.md5(bytes(crudo)).hexdigest()
def _mallas_extra():
	if not os.path.isdir(EXTRAS):return[]
	return sorted((A for A in os.listdir(EXTRAS)if A.lower().endswith(mpart.EXT)),key=_orden)
_cache_huellas=_A
def huellas():
	global _cache_huellas
	if _cache_huellas is not _A:return _cache_huellas
	B={}
	for(C,D)in CAPAS.items():
		for archivo in D:
			try:A=malla(archivo)[_E];B[_huella(A,0,len(A))]=C
			except Exception:continue
	for archivo in _mallas_extra():
		try:E=mpart.load(os.path.join(EXTRAS,archivo))
		except Exception:continue
		for p in E.get('parts',[]):
			A=p.get(_E)or b''
			try:B.setdefault(_huella(A,0,len(A)),EXTRA)
			except Exception:continue
	_cache_huellas=B;return B
def marcar(m):
	C=huellas()
	if GRUPO_ANIM>=len(m.groups):return[]
	B=[]
	for p in m.groups[GRUPO_ANIM].parts:
		try:A=C.get(_huella(m.data,p.dl_off,p.dl_size))
		except Exception:A=_A
		if A is not _A:B.append((p.index,A))
	return B
def add(datos,capas):
	H='anim';G='f18';F='f10';E='f00';A=datos;D=[]
	for(archivo,C)in capas:
		B=malla(archivo);m=builder.bma7_parse(A)
		if GRUPO_ANIM>=len(m.groups):raise ValueError(_tr('el mapa no tiene grupo {0:02d}').format(GRUPO_ANIM))
		A,tex=builder.new_texture(m,C.width,C.height,COLORES,C);m=builder.bma7_parse(A);A,I=builder.add_parts(m,[{'dl':B[_E],'tex':tex,E:B.get(E,0),F:B.get(F,0),G:B.get(G,0),H:B.get(H,0)}],GRUPO_ANIM);m=builder.bma7_parse(A);D.append((GRUPO_ANIM,len(m.groups[GRUPO_ANIM].parts)-1))
	return A,D
