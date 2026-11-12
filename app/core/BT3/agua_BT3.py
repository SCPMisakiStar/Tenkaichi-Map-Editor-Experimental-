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
	m=Mdl3(bytes(data));B=m.anomalies.append
	if not valid(data):return m
	m.preambulo=struct.unpack_from(_Q,data,0);v=struct.unpack_from('<7i',data,BASE+4);m.cab=v;m.tex_off,C=BASE+v[2],v[3];D,m.sup_off=v[5],BASE+v[6]
	if(v[0],v[1],v[4])!=(4,0,64):B(_tr('cabecera inesperada'))
	if m.tex_off+ENTRADA*C>len(data)or m.sup_off+SUP*D>len(data):B(_tr('las tablas no caben en el archivo'));return m
	for i in range(C):e=m.tex_off+ENTRADA*i;F,G,H,I,J,K=struct.unpack_from('<6I',data,e);L,M=struct.unpack_from(_H,data,e+32);N=struct.unpack_from(_I,data,e+49)[0];m.texturas.append(ctex.Texture(i,e,BASE+F,BASE+G,H,I,J,K,L,M,N))
	for i in range(D):
		A=m.sup_off+SUP*i;tex,E,O=struct.unpack_from(_R,data,A);f=struct.unpack_from(_S,data,A+12);P,Q=struct.unpack_from(_T,data,A+28);R=struct.unpack_from(_U,data,A+48);s=Superficie(i,A,tex,E,BASE+O,f[0],f[1],f[2],f[3],P,Q,R)
		if not 0<=tex<C:B(_tr('superficie {0}: textura fuera de rango').format(i))
		if s.v_ptr+E*3*VERT>len(data):B(_tr('superficie {0}: vértices fuera del archivo').format(i))
		m.superficies.append(s)
	return m
def vertices(m,s):n=s.n_tri*3;return np.frombuffer(m.data,dtype=_V,count=n*12,offset=s.v_ptr).reshape(n,12).copy()
def build(m):
	out=bytearray(m.data);struct.pack_into(_Q,out,0,*m.preambulo)
	for t in m.texturas:struct.pack_into(_H,out,t.entry_off,t.pix_blk-BASE,t.clut_blk-BASE);struct.pack_into(_I,out,t.entry_off+49,t.gs_word)
	for s in m.superficies:struct.pack_into(_R,out,s.off,s.tex,s.n_tri,s.v_ptr-BASE);struct.pack_into(_S,out,s.off+12,s.vel_u,s.vel_v,s.vel_z,s.vel_w);struct.pack_into(_T,out,s.off+28,s.flag_a,s.flag_b);struct.pack_into(_U,out,s.off+48,*s.caja)
	return bytes(out)
def set_vertices(m,s,arr):out=bytearray(m.data);out[s.v_ptr:s.v_ptr+arr.size*4]=arr.astype(_V).tobytes();m.data=bytes(out);p=arr[:,0:3];A,B=p.min(0),p.max(0);C=A+(B-A)/np.float32(2.);s.caja=tuple(float(v)for v in list(A)+[_B]+list(B)+[_B]+list(C)+[_B])
def mallas(m,conv=_A):
	B,C={},[]
	for s in m.superficies:
		clave=s.tex,round(s.vel_u,6),round(s.vel_v,6),s.relieve
		if clave not in B:B[clave]=[];C.append(clave)
		B[clave].append(s)
	D=[]
	for clave in C:
		trozos=[vertices(m,s)for s in B[clave]];crudo=np.concatenate(trozos)if trozos else np.zeros((0,12),'f4');A=np.zeros((len(crudo),9),dtype=np.float32);A[:,0:3]=crudo[:,0:3];A[:,3:5]=crudo[:,4:6];A[:,5:9]=crudo[:,8:12]/ESCALA_PS2
		if clave[3]:A[:,5:8]=_B
		if conv is not _A:A[:,0:3]=conv(A[:,0:3])
		D.append({'datos':A,_J:clave[0],_D:(clave[1],clave[2]),_E:clave[3],_Z:[s.index for s in B[clave]]})
	return D
def imagenes(m):return[ctex.decode(m.data,t,sangrar=False)[0]for t in m.texturas]
def relieve(banco):
	B=banco
	if not B:return[]
	C=np.array([.45,.45,.77],dtype=np.float32);C/=np.linalg.norm(C);D=[]
	for t in ctex.parse(B,0):
		if t.width<LADO_MINIMO or t.height<LADO_MINIMO:continue
		E=ctex.decode(B,t,sangrar=False)[0]
		if E is _A:continue
		a=np.asarray(E.convert('RGB'),dtype=np.float32)/127.5-_B;n=a/np.maximum(np.linalg.norm(a,axis=2,keepdims=True),1e-06);s=np.clip(((n*C).sum(2)-.55)/.45,_C,_B)**3;gris=(s*255.).astype(np.uint8);A=np.zeros(gris.shape+(4,),dtype=np.uint8);A[...,0]=A[...,1]=A[...,2]=gris;A[...,3]=255;from PIL import Image;D.append(Image.fromarray(A,'RGBA'))
	return D
def tono(m,indices):
	gris=alfa=_C
	for i in indices:
		arr=vertices(m,m.superficies[i])
		if len(arr):gris=max(gris,float(arr[:,8:11].max()));alfa=max(alfa,float(arr[:,11].max()))
	return gris,alfa
def escalar_tono(m,indices,gris=_A,alfa=_A):
	I='<f';H='<3f';D,E=tono(m,indices);B=gris if gris is not _A and D<=0 else _A;F=alfa if alfa is not _A and E<=0 else _A;C=_A if gris is _A or D<=0 else gris/D;G=_A if alfa is _A or E<=0 else alfa/E
	if C is _A and G is _A and B is _A and F is _A:return
	out=bytearray(m.data)
	for i in indices:
		s=m.superficies[i]
		for k in range(s.n_tri*3):
			A=s.v_ptr+VERT*k
			if B is not _A:struct.pack_into(H,out,A+32,B,B,B)
			elif C is not _A:r,g,b=struct.unpack_from(H,out,A+32);struct.pack_into(H,out,A+32,min(255.,r*C),min(255.,g*C),min(255.,b*C))
			if F is not _A:struct.pack_into(I,out,A+44,F)
			elif G is not _A:a=struct.unpack_from(I,out,A+44)[0];struct.pack_into(I,out,A+44,min(ESCALA_PS2,a*G))
	m.data=bytes(out)
def set_relieve(m,indices,on):
	for i in indices:s=m.superficies[i];s.flag_b=s.flag_b|BIT_RELIEVE if on else s.flag_b&~BIT_RELIEVE
def set_velocidad(m,indices,u,v):
	for i in indices:m.superficies[i].vel_u=float(u);m.superficies[i].vel_v=float(v)
def set_textura(m,indices,tex):
	for i in indices:m.superficies[i].tex=int(tex)
def _entrada(w,h,colores,pix_size,clut_size,pix_ptr,clut_ptr):C=clut_size;B=pix_size;A=colores;e=bytearray(ctex.entrada(w,h,A,B,C,0,0));struct.pack_into(_H,e,0,pix_ptr,clut_ptr);struct.pack_into(_H,e,16,B>>6,C>>6);struct.pack_into(_I,e,28,1);D=ctex.gs_word(w,h,ctex.psm_de(A))&~511|w>>6<<6;struct.pack_into(_I,e,49,D|TCC);return bytes(e)
def construir(texturas,superficies,preambulo=_A):
	H=superficies;G=texturas;out=bytearray(struct.pack(_Q,*(preambulo or PREAMBULO)));I,J=len(G),len(H);K=bytearray();L=bytearray();B=64+ENTRADA*I
	for t in G:C,D=t['pix'],t['clut'];K+=_entrada(t['w'],t['h'],t['colores'],len(C),len(D),B,B+len(C)if D else 0);L+=C+D;B+=len(C)+len(D)
	M=B;N=bytearray();O=bytearray();P=M+SUP*J
	for s in H:arr=np.asarray(s[_W],dtype=_V).reshape(-1,12);E=len(arr)//3;p=arr[:,0:3];F,Q=p.min(0),p.max(0);R=F+(Q-F)/np.float32(2.);A=bytearray(SUP);struct.pack_into(_R,A,0,int(s[_J]),E,P);struct.pack_into(_S,A,12,float(s[_D][0]),float(s[_D][1]),_C,_C);struct.pack_into(_T,A,28,int(s.get(_X,0)),int(s.get(_Y,15)));struct.pack_into(_U,A,48,*F,_B,*Q,_B,*R,_B);N+=A;O+=arr[:E*3].tobytes();P+=E*3*VERT
	out+=MAGIC+struct.pack('<7i',4,0,64,I,64,J,M);out+=bytes(BASE+64-len(out));out+=K+L+N+O
	if len(out)%ALINEA:out+=bytes(ALINEA-len(out)%ALINEA)
	return bytes(out)
def desmontar(m):A=ctex.tabla(m.data,m.texturas);B=[{_J:s.tex,_D:(s.vel_u,s.vel_v),_X:s.flag_a,_Y:s.flag_b,_W:vertices(m,s)}for s in m.superficies];return A,B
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
	for D in part.dl.strips:
		A=D.vertices
		for k in range(len(A)-2):a,b,B=A[k],A[k+1],A[k+2];tris.append((a,B,b)if k%2 else(a,b,B))
	C=[]
	for E in tris:
		for v in E:g=gris if gris is not _A else min(255.,(v.r+v.g+v.b)/3.*ESCALA_VERTICE);a=alfa if alfa is not _A else min(ESCALA_PS2,v.a*ESCALA_VERTICE);C.append((v.x,v.y,v.z,_B,v.u,v.v,_B,_C,g,g,g,a))
	return{_J:tex,_D:vel,_X:0,_Y:flag,_W:np.asarray(C,dtype=np.float32).reshape(-1,12)}
def integrity(m):
	A='ok';out=[(_tr(_Z),str(m.n_sup),A),(_tr('texturas'),str(m.n_tex),A)];fin=max((s.v_ptr+s.n_tri*3*VERT for s in m.superficies),default=0);B=len(m.data)-fin;out.append((_tr('relleno final'),str(B),A if 0<=B<64 else _tr('inesperado')));out.append((_tr('round-trip'),'',A if build(m)==m.data else _tr('no reproduce el original')))
	if m.anomalies:out.append((_tr('avisos'),str(len(m.anomalies)),m.anomalies[0]))
	return out
