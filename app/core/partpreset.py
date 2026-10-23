_f='lluvia.png'
_e='Salpicadura'
_d='medida'
_c='rayos_5.png'
_b='rayos_4.png'
_a='rayos_3.png'
_Z='rayos_2.png'
_Y='rayos_1.png'
_X='cosmos.png'
_W='calor.png'
_V='Clásico'
_U='niebla.png'
_T='polvo_desierto.png'
_S='polvo.png'
_R='por_variante'
_Q='nieve.png'
_P='BT3'
_O='entrada'
_N='TTT'
_M='Clásica'
_L='RGBA'
_K='carpeta'
_J='sistema'
_I='solo'
_H=None
_G=.0
_F='tex'
_E='id'
_D='size'
_C='vel'
_B='count'
_A='variantes'
import math,os,random
from.import recursos
from PIL import Image,ImageDraw,ImageFilter
CARPETA=recursos.assets('particulas')
CARPETA_SALP=recursos.assets('salpicadura')
CARPETA_GEI=recursos.assets('geiser')
CARPETA_TOR=recursos.assets('tormenta')
COLORES_EFECTO=16
RANURAS_SALP=('0_onda',64,64),('1_bruma',128,128),('2_ondas',128,128),('3_gotas',128,128),('4_gotitas',64,64)
RANURAS_GEI=('0_nucleo',64,64),('1_llama',128,128),('2_humo',128,128),('3_chispas',128,128)
PRESETS={_E:'Nieve',_A:((_M,_Q,16),),_C:(1.2,-.15,.002),_D:12.,_B:15,_F:(64,64)},{_E:'Polvo',_A:(('Rocoso',_S,16),('Desierto',_T,16)),_C:(1.11,.1,.4),_D:2e1,_B:30,_F:(64,64),_R:{1:{_C:(.5,-.2,.002),_D:25.,_B:20}}},{_E:'Niebla',_A:((_M,_U,16),),_C:(1.5,.01,.4),_D:2e1,_B:20,_F:(64,64)},{_E:'Calor',_A:((_V,_W,16),),_C:(1.11,.1,.4),_D:2e1,_B:30,_F:(64,64)},{_E:'Cosmos',_A:((_V,_X,16),),_C:(.4,.01,.4),_D:8.,_B:27,_F:(64,64)},{_E:'Rayos',_A:(('Variante 1',_Y,16),('Variante 2',_Z,16),('Variante 3',_a,16),('Variante 4',_b,16),('Variante 5',_c,16)),_C:(1.11,.1,.4),_D:2e1,_B:0,_F:(128,256),_I:_N,_J:{_O:13,_d:(32,32),'flag':1}},{_E:_e,_A:(('Azul','azul_3_gotas.png',16),('Verde','verde_3_gotas.png',16)),_K:CARPETA_SALP,_C:(.4,.01,.4),_D:2e1,_B:0,_F:(128,128),_J:{_O:17,_d:(16,16),'altura':-3e1,'bit':2}},{_E:'Géiseres',_A:(('Lava','1_llama.png',16),),_K:CARPETA_GEI,_I:_P,_C:(_G,_G,_G),_D:2e1,_B:0,_F:(128,128)},{_E:'Lluvia',_A:((_M,_f,16),),_I:_N,'malla':True,_C:(_G,_G,_G),_D:_G,_B:0,_F:(128,128)},{_E:'Tormenta',_A:(('Lluvia y rayos','0_rayo_1.png',16),),_K:CARPETA_TOR,_I:_P,_C:(_G,_G,_G),_D:2e1,_B:0,_F:(128,256)}
def _lienzo(w,h):return Image.new(_L,(w,h),(0,0,0,0))
def _nieve(rng,w=64,h=64):
	B=rng;C=_lienzo(w,h);F=ImageDraw.Draw(C)
	for G in range(26):D,E=B.uniform(2,w-2),B.uniform(2,h-2);A=B.uniform(.8,2.4);F.ellipse([D-A,E-A,D+A,E+A],fill=(255,255,255,255))
	return C.filter(ImageFilter.GaussianBlur(.4))
def _mancha(rng,tono,w=64,h=64):
	B=_lienzo(w,h);D=ImageDraw.Draw(B)
	for C in range(10):A=w//2-1-C*(w//20);E=min(255,20+C*24);D.ellipse([w/2-A,h/2-A*.75,w/2+A,h/2+A*.75],fill=tono+(E,))
	return B.filter(ImageFilter.GaussianBlur(4.))
def _lluvia(rng,w=64,h=64):
	A=rng;B=_lienzo(w,h);E=ImageDraw.Draw(B)
	for G in range(16):C,D=A.uniform(2,w-2),A.uniform(0,h*.7);F=A.uniform(10,20);E.line([C,D,C,D+F],fill=(206,226,255,210),width=1)
	return B.filter(ImageFilter.GaussianBlur(.3))
def _cosmos(rng,w=64,h=64):
	D=rng;G=_lienzo(w,h);E=ImageDraw.Draw(G)
	for H in range(20):
		B,C=D.uniform(2,w-2),D.uniform(2,h-2);A=D.uniform(.6,1.8);F=D.choice(((255,255,255),(200,220,255),(255,230,190)));E.ellipse([B-A,C-A,B+A,C+A],fill=F+(255,))
		if A>1.4:E.line([B-A*3,C,B+A*3,C],fill=F+(110,),width=1);E.line([B,C-A*3,B,C+A*3],fill=F+(110,),width=1)
	return G.filter(ImageFilter.GaussianBlur(.4))
def _rayo(rng,w=128,h=256):
	A=rng;F=_lienzo(w,h);E=ImageDraw.Draw(F);B,C=w*.5,2.;D=[(B,C)]
	while C<h-4:
		B=min(w-4.,max(4.,B+A.uniform(-w*.12,w*.12)));C+=A.uniform(h*.05,h*.12);D.append((B,C))
		if A.random()<.35:
			G,H=B,C
			for I in range(3):G+=A.uniform(-w*.15,w*.15);H+=A.uniform(h*.04,h*.08);E.line([D[-1],(G,H)],fill=(255,250,210,160),width=1)
	E.line(D,fill=(200,220,255,140),width=5);E.line(D,fill=(255,255,255,255),width=2);return F.filter(ImageFilter.GaussianBlur(.6))
def _salpicadura(rng,w=32,h=32):
	B=rng;C=_lienzo(w,h);D=ImageDraw.Draw(C)
	for I in range(12):E=B.uniform(0,math.pi*2);F=B.uniform(3,w*.45);G,H=w/2+math.cos(E)*F,h/2+math.sin(E)*F*.8;A=B.uniform(1.,2.6);D.ellipse([G-A,H-A,G+A,H+A],fill=(232,246,255,235))
	D.ellipse([w*.3,h*.35,w*.7,h*.65],fill=(255,255,255,200));return C.filter(ImageFilter.GaussianBlur(.7))
_FALLBACK={_Q:_nieve,_S:lambda r,w=64,h=64:_mancha(r,(236,214,178),w,h),_T:lambda r,w=64,h=64:_mancha(r,(226,190,128),w,h),_U:lambda r,w=64,h=64:_mancha(r,(210,216,224),w,h),_W:lambda r,w=64,h=64:_mancha(r,(255,214,170),w,h),_f:_lluvia,_X:_cosmos,_Y:_rayo,_Z:_rayo,_a:_rayo,_b:_rayo,_c:_rayo,'salpicadura_1.png':_salpicadura,'salpicadura_2.png':_salpicadura,'salpicadura_3.png':_salpicadura}
ENTRADA_RAYOS=13
def tapa_barrera(entrada_llena,particulas_on):return bool(entrada_llena)and bool(particulas_on)
CANTIDAD_MAX={_P:32}
COLORES_BT3=256
def cantidad_max(fmt):return CANTIDAD_MAX.get(fmt,255)
def disponibles(fmt):return tuple(p for p in PRESETS if p.get(_I,fmt)==fmt)
def preset(nombre):
	for p in PRESETS:
		if p[_E]==nombre:return p
def es_propia(archivo):return os.path.exists(os.path.join(CARPETA,archivo))
def imagen(nombre,variante=0,semilla=3):
	A=variante;p=preset(nombre)
	if p is _H:return
	A=max(0,min(len(p[_A])-1,int(A)));archivo=p[_A][A][1];B=os.path.join(p.get(_K,CARPETA),archivo)
	if os.path.exists(B):
		try:return Image.open(B).convert(_L)
		except Exception:0
	C=_FALLBACK.get(archivo)
	if C is _H:return
	D,E=p[_F];return C(random.Random(semilla+A),D,E)
def ranuras_salpicadura(variante=0):
	A=variante;p=preset(_e)
	if p is _H:return
	A=max(0,min(len(p[_A])-1,int(A)));D=p[_A][A][1].split('_')[0];B=[]
	for(E,F,G)in RANURAS_SALP:
		C=os.path.join(CARPETA_SALP,f"{D}_{E}.png")
		if not os.path.exists(C):return
		try:B.append((Image.open(C).convert(_L),F,G))
		except Exception:return
	return B
def ranuras_geiser():
	A=[]
	for(C,D,E)in RANURAS_GEI:
		B=os.path.join(CARPETA_GEI,f"{C}.png")
		if not os.path.exists(B):return
		try:A.append((Image.open(B).convert(_L),D,E))
		except Exception:return
	return A
def valores(nombre,variante=0,fmt=_N):
	p=preset(nombre)
	if p is _H:return
	A={_C:p[_C],_D:p[_D],_B:p[_B]};A.update(p.get(_R,{}).get(int(variante),{}));A[_B]=min(int(A[_B]),cantidad_max(fmt));return A
def sistema(nombre):p=preset(nombre);return p.get(_J)if p else _H
def entradas_sistema():return sorted({A[_J][_O]for A in PRESETS if _J in A})
def colores(nombre,variante=0):
	A=variante;p=preset(nombre)
	if p is _H:return 16
	A=max(0,min(len(p[_A])-1,int(A)));return int(p[_A][A][2])
