_G='domo.dbes'
_F='ambiente'
_E='color'
_D='nivel'
_C='capas'
_B='archivo'
_A='id'
import math,os,struct,numpy as np
from..import recursos
from..idioma import t as _tr
MAGIC=b'DBES'
PREAMBULO=16
CABECERA=32
ALINEACION=64
ESCALA,RESERVA,VELOCIDAD,DIRECCION=0,1,2,3
COLOR_UNO=128.
class Dbes:
	__slots__='pre','version','idx_off','dat_off','faces','verts','raw'
	def __init__(A,pre,version,idx_off,dat_off,faces,verts,raw):A.pre=pre;A.version=version;A.idx_off=idx_off;A.dat_off=dat_off;A.faces=faces;A.verts=verts;A.raw=raw
	@property
	def n_faces(self):return len(self.faces)
	@property
	def n_verts(self):return len(self.verts)
	def materiales(A):return sorted({int(A[3])for A in A.faces})
def valid(data):
	if not data or len(data)<32:return False
	if data[:4]==MAGIC:return True
	return len(data)>=48 and data[PREAMBULO:PREAMBULO+4]==MAGIC
def _base(data):return 0 if data[:4]==MAGIC else PREAMBULO
def parse(data):
	if not valid(data):raise ValueError('no es un domo de nubes')
	base=_base(data);D=list(struct.unpack_from('<4i',data,0))if base else[];E,A,B=struct.unpack_from('<3i',data,base+4);F,I=A+base,B+base;C=struct.unpack_from('<i',data,F-PREAMBULO)[0]
	if C<=0:return Dbes(D,E,A,B,[],[],data)
	G=np.frombuffer(data,dtype='<i4',count=C*4,offset=F).reshape(C,4);H=int(G[:,:3].max())+1;J=np.frombuffer(data,dtype='<f4',count=H*12,offset=I).reshape(H,12);return Dbes(D,E,A,B,G.copy(),J.copy(),data)
def build(d):
	base=PREAMBULO if d.pre else 0;out=bytearray()
	if base:out+=struct.pack('<4i',*d.pre)
	out+=MAGIC;out+=struct.pack('<3i',d.version,d.idx_off,d.dat_off);out+=bytes(d.idx_off+base-PREAMBULO-len(out));out+=struct.pack('<i',d.n_faces);out+=bytes(d.idx_off+base-len(out));out+=np.asarray(d.faces,dtype='<i4').tobytes();out+=bytes(d.dat_off+base-len(out));out+=np.asarray(d.verts,dtype='<f4').tobytes();A=-len(out)%ALINEACION;return bytes(out+bytes(A))
def preambulo(d,campo):return d.pre[campo]if d.pre else 0
def set_preambulo(d,campo,valor):
	if d.pre:d.pre[campo]=int(valor)
GRADOS_POR_DEFECTO=90
def direccion_uv(valor):A=math.radians(grados(valor));return math.cos(A),math.sin(A)
def grados(valor):A=int(valor);return GRADOS_POR_DEFECTO if A<0 else A%360
PRESETS_DOMO={_A:'Nubes',_B:_G,_C:1},{_A:'Cielo',_B:'domo_cielo.dbes',_C:2},{_A:'Habitación',_B:'domo_sala.dbes',_C:2}
def preset_domo(nombre):
	for p in PRESETS_DOMO:
		if p[_A]==nombre:return p
	return PRESETS_DOMO[0]
def plantilla(archivo=_G):
	A=os.path.join(recursos.assets('nubes'),'mallas',archivo)
	if not os.path.isfile(A):raise ValueError(_tr('falta {0} en app/assets/nubes/mallas').format(archivo))
	return parse(open(A,'rb').read())
PRESETS_COLOR={_A:'Día',_D:178.5,_E:(255,252,245),_F:((95,76,55),(90,80,70))},{_A:'Tarde',_D:15e1,_E:(255,150,78),_F:((150,88,45),(160,100,55))},{_A:'Noche',_D:60.5,_E:(150,170,225),_F:((25,24,22),(30,26,22))}
def preset_color(nombre):
	for p in PRESETS_COLOR:
		if p[_A]==nombre:return p
def nivel(d):
	if not len(d.verts):return COLOR_UNO
	return float(np.asarray(d.verts[:,4:7]).max())or COLOR_UNO
def set_nivel(d,valor):
	if not len(d.verts):return
	d.verts[:,4:7]=np.clip(d.verts[:,4:7]*(float(valor)/nivel(d)),.0,255.)
def color_medio(d):
	if not len(d.verts):return 255,255,255
	A=nivel(d);B=np.asarray(d.verts[:,4:7],dtype=np.float64).max(axis=0);return tuple(int(max(0,min(255,round(B/A*255.))))for B in B)
def set_color(d,rgb):
	if not len(d.verts):return
	gris=np.asarray(d.verts[:,4:7],dtype=np.float64).mean(axis=1);m=float(max(rgb))or 255.
	for A in range(3):d.verts[:,4+A]=np.clip(gris*(rgb[A]/m),.0,255.)
def escalar(d,factor):
	if len(d.verts):d.verts[:,0:3]=d.verts[:,0:3]*float(factor)
def radio(d):
	if not len(d.verts):return .0
	A=np.asarray(d.verts[:,[0,2]],dtype=np.float64);return float(np.sqrt((A**2).sum(axis=1)).max())
def escalar_alfa(d,factor):
	if not len(d.verts):return
	d.verts[:,7]=np.clip(d.verts[:,7]*float(factor),.0,255.)
def mallas(d,conv):
	C={}
	if not d.n_faces:return C
	for D in d.materiales():E=d.faces[d.faces[:,3]==D][:,:3].reshape(-1);B=d.verts[E];A=np.zeros((len(E),9),dtype=np.float32);A[:,0:3]=conv(B[:,0:3]);A[:,3:5]=B[:,8:10];A[:,5:8]=B[:,4:7]/COLOR_UNO;A[:,8]=np.clip(B[:,7]/COLOR_UNO,.0,1.);C[D]=A
	return C
