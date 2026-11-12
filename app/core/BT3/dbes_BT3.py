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
	def __init__(self,pre,version,idx_off,dat_off,faces,verts,raw):self.pre=pre;self.version=version;self.idx_off=idx_off;self.dat_off=dat_off;self.faces=faces;self.verts=verts;self.raw=raw
	@property
	def n_faces(self):return len(self.faces)
	@property
	def n_verts(self):return len(self.verts)
	def materiales(self):return sorted({int(f[3])for f in self.faces})
def valid(data):
	if not data or len(data)<32:return False
	if data[:4]==MAGIC:return True
	return len(data)>=48 and data[PREAMBULO:PREAMBULO+4]==MAGIC
def _base(data):return 0 if data[:4]==MAGIC else PREAMBULO
def parse(data):
	if not valid(data):raise ValueError('no es un domo de nubes')
	base=_base(data);pre=list(struct.unpack_from('<4i',data,0))if base else[];version,A,B=struct.unpack_from('<3i',data,base+4);C,F=A+base,B+base;n=struct.unpack_from('<i',data,C-PREAMBULO)[0]
	if n<=0:return Dbes(pre,version,A,B,[],[],data)
	D=np.frombuffer(data,dtype='<i4',count=n*4,offset=C).reshape(n,4);E=int(D[:,:3].max())+1;G=np.frombuffer(data,dtype='<f4',count=E*12,offset=F).reshape(E,12);return Dbes(pre,version,A,B,D.copy(),G.copy(),data)
def build(d):
	base=PREAMBULO if d.pre else 0;out=bytearray()
	if base:out+=struct.pack('<4i',*d.pre)
	out+=MAGIC;out+=struct.pack('<3i',d.version,d.idx_off,d.dat_off);out+=bytes(d.idx_off+base-PREAMBULO-len(out));out+=struct.pack('<i',d.n_faces);out+=bytes(d.idx_off+base-len(out));out+=np.asarray(d.faces,dtype='<i4').tobytes();out+=bytes(d.dat_off+base-len(out));out+=np.asarray(d.verts,dtype='<f4').tobytes();A=-len(out)%ALINEACION;return bytes(out+bytes(A))
def preambulo(d,campo):return d.pre[campo]if d.pre else 0
def set_preambulo(d,campo,valor):
	if d.pre:d.pre[campo]=int(valor)
GRADOS_POR_DEFECTO=90
def direccion_uv(valor):a=math.radians(grados(valor));return math.cos(a),math.sin(a)
def grados(valor):v=int(valor);return GRADOS_POR_DEFECTO if v<0 else v%360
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
	ref=nivel(d);A=np.asarray(d.verts[:,4:7],dtype=np.float64).max(axis=0);return tuple(int(max(0,min(255,round(A/ref*255.))))for A in A)
def set_color(d,rgb):
	if not len(d.verts):return
	gris=np.asarray(d.verts[:,4:7],dtype=np.float64).mean(axis=1);m=float(max(rgb))or 255.
	for k in range(3):d.verts[:,4+k]=np.clip(gris*(rgb[k]/m),.0,255.)
def escalar(d,factor):
	if len(d.verts):d.verts[:,0:3]=d.verts[:,0:3]*float(factor)
def radio(d):
	if not len(d.verts):return .0
	A=np.asarray(d.verts[:,[0,2]],dtype=np.float64);return float(np.sqrt((A**2).sum(axis=1)).max())
def escalar_alfa(d,factor):
	if not len(d.verts):return
	d.verts[:,7]=np.clip(d.verts[:,7]*float(factor),.0,255.)
def mallas(d,conv):
	B={}
	if not d.n_faces:return B
	for C in d.materiales():D=d.faces[d.faces[:,3]==C][:,:3].reshape(-1);v=d.verts[D];A=np.zeros((len(D),9),dtype=np.float32);A[:,0:3]=conv(v[:,0:3]);A[:,3:5]=v[:,8:10];A[:,5:8]=v[:,4:7]/COLOR_UNO;A[:,8]=np.clip(v[:,7]/COLOR_UNO,.0,1.);B[C]=A
	return B
