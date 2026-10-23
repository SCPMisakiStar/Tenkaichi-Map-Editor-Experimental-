_Z='superficies'
_Y='flag_b'
_X='flag_a'
_W='vertices'
_V='<f4'
_U='<12f'
_T='<2i'
_S='<4f'
_R='<3i'
_Q='<16f'
_P='dist'
_O='fuerza'
_N='superficie'
_M='filtro'
_L='luz'
_K='flag'
_J='tex'
_I='<I'
_H='<2I'
_G='orilla'
_F='id'
_E='relieve'
_D='vel'
_C=.0
_B=1.
_A=None
import struct
from dataclasses import dataclass,field
import os,numpy as np
from..import recursos
from..idioma import t as _tr
from.import ctex_BT3 as ctex
MAGIC=b'mdl3'
BASE=64
CAB=32
ENTRADA=64
SUP=96
VERT=48
ESCALA_PS2=128.
BIT_RELIEVE=2048
LADO_MINIMO=8
PREAMBULO=128.,128.,128.,8e1,1e1,164.,164.,128.,.5727459788322449,.8192319869995117,.028660999611020088,_B,_B,2.1019476964872256e-44,_C,_C
TCC=67108864
ALINEA=32
COLORES_PRESET=16
ESCALA_VERTICE=.5
GRIS_QUIETA=64.
ALFA_QUIETA=64.
FLAG_NORMAL=15
FLAG_LAVA=7
FLAG_RELIEVE=2055
PRESETS={_F:'Agua azul',_G:'azul_orilla.png','base':'azul_base.png',_E:'azul_relieve.png',_D:(_C,.002),_K:FLAG_NORMAL,_L:{_N:(82,85,185,128),_E:(70,70,70,100),_O:.8,_P:18e2},_M:(80,95,125,128)},{_F:'Agua verde',_G:'verde_orilla.png','base':'verde_base.png',_E:'verde_relieve.png',_D:(_C,.007),_K:FLAG_NORMAL,_L:{_N:(10,187,142,128),_E:(64,132,113,85),_O:_B,_P:2e3},_M:(120,163,166,128)},{_F:'Lava',_G:'lava.png',_D:(.002,_C),_K:FLAG_LAVA,_L:{_N:(185,90,40,128),_E:(90,60,40,100),_O:_B,_P:2e3},_M:(170,90,60,128)}
CARPETA=recursos.assets('agua')
@dataclass
class Superficie:
	index:int;off:int;tex:int;n_tri:int;v_ptr:int;vel_u:float;vel_v:float;vel_z:float;vel_w:float;flag_a:int;flag_b:int;caja:tuple=()
	@property
	def relieve(self):return bool(self.flag_b&BIT_RELIEVE)
@dataclass
class Mdl3:
	data:bytes=b'';preambulo:tuple=();cab:tuple=();tex_off:int=0;sup_off:int=0;texturas:list=field(default_factory=list);superficies:list=field(default_factory=list);anomalies:list=field(default_factory=list)
	@property
	def n_tex(self):return len(self.texturas)
	@property
	def n_sup(self):return len(self.superficies)
def valid(data):return len(data)>BASE+CAB and data[BASE:BASE+4]==MAGIC
def parse(data):
	m=Mdl3(bytes(data));D=m.anomalies.append
	if not valid(data):return m
	m.preambulo=struct.unpack_from(_Q,data,0);A=struct.unpack_from('<7i',data,BASE+4);m.cab=A;m.tex_off,G=BASE+A[2],A[3];H,m.sup_off=A[5],BASE+A[6]
	if(A[0],A[1],A[4])!=(4,0,64):D(_tr('cabecera inesperada'))
	if m.tex_off+ENTRADA*G>len(data)or m.sup_off+SUP*H>len(data):D(_tr('las tablas no caben en el archivo'));return m
	for B in range(G):E=m.tex_off+ENTRADA*B;K,L,M,N,O,P=struct.unpack_from('<6I',data,E);Q,R=struct.unpack_from(_H,data,E+32);S=struct.unpack_from(_I,data,E+49)[0];m.texturas.append(ctex.Texture(B,E,BASE+K,BASE+L,M,N,O,P,Q,R,S))
	for B in range(H):
		C=m.sup_off+SUP*B;tex,I,T=struct.unpack_from(_R,data,C);F=struct.unpack_from(_S,data,C+12);U,V=struct.unpack_from(_T,data,C+28);W=struct.unpack_from(_U,data,C+48);J=Superficie(B,C,tex,I,BASE+T,F[0],F[1],F[2],F[3],U,V,W)
		if not 0<=tex<G:D(_tr('superficie {0}: textura fuera de rango').format(B))
		if J.v_ptr+I*3*VERT>len(data):D(_tr('superficie {0}: vértices fuera del archivo').format(B))
		m.superficies.append(J)
	return m
def vertices(m,s):A=s.n_tri*3;return np.frombuffer(m.data,dtype=_V,count=A*12,offset=s.v_ptr).reshape(A,12).copy()
def build(m):
	out=bytearray(m.data);struct.pack_into(_Q,out,0,*m.preambulo)
	for B in m.texturas:struct.pack_into(_H,out,B.entry_off,B.pix_blk-BASE,B.clut_blk-BASE);struct.pack_into(_I,out,B.entry_off+49,B.gs_word)
	for A in m.superficies:struct.pack_into(_R,out,A.off,A.tex,A.n_tri,A.v_ptr-BASE);struct.pack_into(_S,out,A.off+12,A.vel_u,A.vel_v,A.vel_z,A.vel_w);struct.pack_into(_T,out,A.off+28,A.flag_a,A.flag_b);struct.pack_into(_U,out,A.off+48,*A.caja)
	return bytes(out)
def set_vertices(m,s,arr):A=arr;out=bytearray(m.data);out[s.v_ptr:s.v_ptr+A.size*4]=A.astype(_V).tobytes();m.data=bytes(out);p=A[:,0:3];B,C=p.min(0),p.max(0);D=B+(C-B)/np.float32(2.);s.caja=tuple(float(A)for A in list(B)+[_B]+list(C)+[_B]+list(D)+[_B])
def mallas(m,conv=_A):
	B,D={},[]
	for C in m.superficies:
		clave=C.tex,round(C.vel_u,6),round(C.vel_v,6),C.relieve
		if clave not in B:B[clave]=[];D.append(clave)
		B[clave].append(C)
	E=[]
	for clave in D:
		trozos=[vertices(m,A)for A in B[clave]];crudo=np.concatenate(trozos)if trozos else np.zeros((0,12),'f4');A=np.zeros((len(crudo),9),dtype=np.float32);A[:,0:3]=crudo[:,0:3];A[:,3:5]=crudo[:,4:6];A[:,5:9]=crudo[:,8:12]/ESCALA_PS2
		if clave[3]:A[:,5:8]=_B
		if conv is not _A:A[:,0:3]=conv(A[:,0:3])
		E.append({'datos':A,_J:clave[0],_D:(clave[1],clave[2]),_E:clave[3],_Z:[A.index for A in B[clave]]})
	return E
def imagenes(m):return[ctex.decode(m.data,A,sangrar=False)[0]for A in m.texturas]
def relieve(banco):
	B=banco
	if not B:return[]
	C=np.array([.45,.45,.77],dtype=np.float32);C/=np.linalg.norm(C);E=[]
	for D in ctex.parse(B,0):
		if D.width<LADO_MINIMO or D.height<LADO_MINIMO:continue
		F=ctex.decode(B,D,sangrar=False)[0]
		if F is _A:continue
		G=np.asarray(F.convert('RGB'),dtype=np.float32)/127.5-_B;H=G/np.maximum(np.linalg.norm(G,axis=2,keepdims=True),1e-06);I=np.clip(((H*C).sum(2)-.55)/.45,_C,_B)**3;gris=(I*255.).astype(np.uint8);A=np.zeros(gris.shape+(4,),dtype=np.uint8);A[...,0]=A[...,1]=A[...,2]=gris;A[...,3]=255;from PIL import Image;E.append(Image.fromarray(A,'RGBA'))
	return E
def tono(m,indices):
	gris=alfa=_C
	for B in indices:
		A=vertices(m,m.superficies[B])
		if len(A):gris=max(gris,float(A[:,8:11].max()));alfa=max(alfa,float(A[:,11].max()))
	return gris,alfa
def escalar_tono(m,indices,gris=_A,alfa=_A):
	I='<f';H='<3f';D,E=tono(m,indices);B=gris if gris is not _A and D<=0 else _A;F=alfa if alfa is not _A and E<=0 else _A;C=_A if gris is _A or D<=0 else gris/D;G=_A if alfa is _A or E<=0 else alfa/E
	if C is _A and G is _A and B is _A and F is _A:return
	out=bytearray(m.data)
	for K in indices:
		J=m.superficies[K]
		for L in range(J.n_tri*3):
			A=J.v_ptr+VERT*L
			if B is not _A:struct.pack_into(H,out,A+32,B,B,B)
			elif C is not _A:M,N,O=struct.unpack_from(H,out,A+32);struct.pack_into(H,out,A+32,min(255.,M*C),min(255.,N*C),min(255.,O*C))
			if F is not _A:struct.pack_into(I,out,A+44,F)
			elif G is not _A:P=struct.unpack_from(I,out,A+44)[0];struct.pack_into(I,out,A+44,min(ESCALA_PS2,P*G))
	m.data=bytes(out)
def set_relieve(m,indices,on):
	for B in indices:A=m.superficies[B];A.flag_b=A.flag_b|BIT_RELIEVE if on else A.flag_b&~BIT_RELIEVE
def set_velocidad(m,indices,u,v):
	for A in indices:m.superficies[A].vel_u=float(u);m.superficies[A].vel_v=float(v)
def set_textura(m,indices,tex):
	for A in indices:m.superficies[A].tex=int(tex)
def _entrada(w,h,colores,pix_size,clut_size,pix_ptr,clut_ptr):D=clut_size;C=pix_size;B=colores;A=bytearray(ctex.entrada(w,h,B,C,D,0,0));struct.pack_into(_H,A,0,pix_ptr,clut_ptr);struct.pack_into(_H,A,16,C>>6,D>>6);struct.pack_into(_I,A,28,1);E=ctex.gs_word(w,h,ctex.psm_de(B))&~511|w>>6<<6;struct.pack_into(_I,A,49,E|TCC);return bytes(A)
def construir(texturas,superficies,preambulo=_A):
	K=superficies;J=texturas;out=bytearray(struct.pack(_Q,*(preambulo or PREAMBULO)));L,M=len(J),len(K);N=bytearray();O=bytearray();D=64+ENTRADA*L
	for B in J:E,F=B['pix'],B['clut'];N+=_entrada(B['w'],B['h'],B['colores'],len(E),len(F),D,D+len(E)if F else 0);O+=E+F;D+=len(E)+len(F)
	P=D;Q=bytearray();R=bytearray();S=P+SUP*M
	for A in K:G=np.asarray(A[_W],dtype=_V).reshape(-1,12);H=len(G)//3;p=G[:,0:3];I,T=p.min(0),p.max(0);U=I+(T-I)/np.float32(2.);C=bytearray(SUP);struct.pack_into(_R,C,0,int(A[_J]),H,S);struct.pack_into(_S,C,12,float(A[_D][0]),float(A[_D][1]),_C,_C);struct.pack_into(_T,C,28,int(A.get(_X,0)),int(A.get(_Y,15)));struct.pack_into(_U,C,48,*I,_B,*T,_B,*U,_B);Q+=C;R+=G[:H*3].tobytes();S+=H*3*VERT
	out+=MAGIC+struct.pack('<7i',4,0,64,L,64,M,P);out+=bytes(BASE+64-len(out));out+=N+O+Q+R
	if len(out)%ALINEA:out+=bytes(ALINEA-len(out)%ALINEA)
	return bytes(out)
def desmontar(m):A=ctex.tabla(m.data,m.texturas);B=[{_J:A.tex,_D:(A.vel_u,A.vel_v),_X:A.flag_a,_Y:A.flag_b,_W:vertices(m,A)}for A in m.superficies];return A,B
def preset(nombre):
	for p in PRESETS:
		if p[_F]==nombre:return p
def banco_relieve():
	A=os.path.join(CARPETA,'relieve.bin')
	try:
		with open(A,'rb')as B:return B.read()
	except OSError:return b''
def imagen_preset(nombre,papel=_G):
	A=papel;p=preset(nombre)
	if p is _A or A not in p:return
	B=os.path.join(CARPETA,p[A])
	try:from PIL import Image;return Image.open(B).convert('RGBA')
	except Exception:return
def desde_parte(part,tex,vel,flag,gris=_A,alfa=_A):
	tris=[]
	for I in part.dl.strips:
		B=I.vertices
		for C in range(len(B)-2):D,F,G=B[C],B[C+1],B[C+2];tris.append((D,G,F)if C%2 else(D,F,G))
	H=[]
	for J in tris:
		for A in J:E=gris if gris is not _A else min(255.,(A.r+A.g+A.b)/3.*ESCALA_VERTICE);D=alfa if alfa is not _A else min(ESCALA_PS2,A.a*ESCALA_VERTICE);H.append((A.x,A.y,A.z,_B,A.u,A.v,_B,_C,E,E,E,D))
	return{_J:tex,_D:vel,_X:0,_Y:flag,_W:np.asarray(H,dtype=np.float32).reshape(-1,12)}
def integrity(m):
	A='ok';out=[(_tr(_Z),str(m.n_sup),A),(_tr('texturas'),str(m.n_tex),A)];C=max((A.v_ptr+A.n_tri*3*VERT for A in m.superficies),default=0);B=len(m.data)-C;out.append((_tr('relleno final'),str(B),A if 0<=B<64 else _tr('inesperado')));out.append((_tr('round-trip'),'',A if build(m)==m.data else _tr('no reproduce el original')))
	if m.anomalies:out.append((_tr('avisos'),str(len(m.anomalies)),m.anomalies[0]))
	return out
