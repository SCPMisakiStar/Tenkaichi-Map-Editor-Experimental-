_AS='texturas_bytes'
_AR='caras_estaticas'
_AQ='capas_agua'
_AP='colision_destruct'
_AO='armando los destructibles'
_AN='margen_colision'
_AM='portando la colisión'
_AL='escribiendo la geometría'
_AK='convirtiendo las texturas'
_AJ='instancias'
_AI='separando las capas del suelo'
_AH='leyendo la geometría'
_AG='fragments'
_AF='el mapa de destino no tiene el grupo {0}'
_AE='salpicadura'
_AD='tormenta'
_AC='fiable'
_AB='caras_destruct'
_AA='particulas'
_A9='nubes'
_A8='verts_parte'
_A7='fusionar'
_A6='indice'
_A5='malla'
_A4='colores_origen'
_A3='quitar'
_A2='factor'
_A1='vertices'
_A0='parte'
_z='sub'
_y='objeto'
_x='camaras'
_w='agua'
_v='parts'
_u='colision'
_t='kind'
_s='orden'
_r='opaco'
_q='capas'
_p='despegar'
_o='slot'
_n='index'
_m='cabe'
_l='uint8'
_k='texturas'
_j='imagenes'
_i='flag'
_h='destruct'
_g='dl'
_f='triangulos'
_e='objetos'
_d='grupo'
_c='destructibles'
_b='plana'
_a='flags'
_Z='destructibles_elegidos'
_Y='partes'
_X='usos'
_W='caras'
_V='img'
_U='colors'
_T='bytes'
_S='origen'
_R='size'
_Q='pos'
_P='fijo'
_O='height'
_N='width'
_M='RGBA'
_L='anim'
_K='ex'
_J='offset'
_I='BT3'
_H=1.
_G='TTT'
_F='tex'
_E=False
_D=.0
_C='tris'
_B=True
_A=None
import collections,math,struct
from.import bma7,builder,compactor,destructibles,displaylist,geometry,malla,textures
from.idioma import t as _tr
RANGO_TTT=16383.5,8191.75,16383.5
MARGEN=.999
NEUTRO_BT3=128.
OPACO_BT3=128.
GRUPO_ANIM=7
GRUPO_FONDO=0
GRUPO_TRANSLUCIDO=5
PALETAS=16,256
MIN_ANCHO={16:32,256:16}
MIN_ALTO=8
DIVISION=2
DIVISION_MAX=8
PESO_ALFA=_H
def _nib(v):return max(0,min(15,int(round(v/16.))))
def color_a_ttt(c):A,B,C,D=c;alfa=max(0,min(15,int(round(float(D)*15./OPACO_BT3))));return alfa<<12|_nib(C)<<8|_nib(B)<<4|_nib(A)
def color_a_bt3(word):A=int(word);return float(A&15)*16.,float(A>>4&15)*16.,float(A>>8&15)*16.,float(A>>12&15)*OPACO_BT3/15.
def _convertir_color(c,fmt_destino):
	if fmt_destino==_I:return color_a_bt3(c)if not isinstance(c,tuple)else tuple(c)
	return c if not isinstance(c,tuple)else color_a_ttt(c)
def caja(tris):
	B=[1e30]*3;C=[-1e30]*3
	for E in tris:
		for D in E:
			for A in range(3):
				if D[A]<B[A]:B[A]=D[A]
				if D[A]>C[A]:C[A]=D[A]
	if B[0]>C[0]:return
	return B,C
def factor_rango(tris,rango=RANGO_TTT):
	C=caja(tris)
	if C is _A:return _H
	E,F=C;A=_H
	for B in range(3):
		D=max(abs(E[B]),abs(F[B]))
		if D>1e-06:A=min(A,rango[B]*MARGEN/D)
	return min(_H,A)
def escalar(tris,f):
	if abs(f-_H)<1e-09:return tris
	return[tuple((A[0]*f,A[1]*f,A[2]*f,A[3],A[4],A[5])for A in A)for A in tris]
def opaca(tris):
	for B in tris:
		for C in B:
			A=C[5]
			if isinstance(A,tuple):
				if A[3]<OPACO_BT3-.5:return _E
			elif int(A)>>12&15<15:return _E
	return _B
def forzar_opaco(tris):
	def B(c):
		if isinstance(c,tuple):return c[0],c[1],c[2],OPACO_BT3
		return int(c)&4095|61440
	return[tuple(A[:5]+(B(A[5]),)for A in A)for A in tris]
def con_alfa(tris,fmt):
	for B in tris:
		for C in B:
			A=C[5]
			if isinstance(A,tuple):
				if A[3]<OPACO_BT3-.5:return _B
			elif int(A)>>12&15<15:return _B
	return _E
def leer(m,fmt):
	C={}
	for A in m.groups:
		B=[]
		for p in A.parts:
			tris=malla.leer_parte(m,fmt,p)
			if not tris:continue
			B.append({_C:tris,_F:p.tex_index,_a:getattr(p,_a,0),_L:getattr(p,_L,0)or 0,'clave':(A.index,len(B)),_d:A.index,_A0:p.index})
		if B:C[A.index]=B
	return C
def analisis(m,fmt,fmt_destino=_G):
	C=leer(m,fmt);F=RANGO_TTT;D=[]
	for E in sorted(C):piezas=C[E];A=[A for p in piezas for A in p[_C]];B=caja(A);G=sum(len(set(B[:3]for A in p[_C]for B in A))for p in piezas);H=factor_rango(A,F)if fmt_destino==_G else _H;D.append({_d:E,_Y:len(piezas),_f:len(A),_A1:G,'lo':B[0]if B else _A,'hi':B[1]if B else _A,_A2:H,'alfa':con_alfa(A,fmt),_k:sorted({p[_F]for p in piezas})})
	return D
def convertir(m,fmt,fmt_destino=_G,escalas=_A,grupos_incluidos=_A,mapa_grupos=_A,mapa_tex=_A,tope=_A,fondo=_A3,grupo_fondo=GRUPO_FONDO):
	B=fmt_destino
	if tope is _A:tope=malla.TOPE_VERTICES[B]
	origen=leer(m,fmt);C={};F=[];I=RANGO_TTT
	for A in sorted(origen):
		if grupos_incluidos is not _A and A not in grupos_incluidos:continue
		destino=A if mapa_grupos is _A else mapa_grupos.get(A,A);G=_H if escalas is _A else float(escalas.get(A,_H))
		for p in origen[A]:
			D=destino;tris=escalar(p[_C],G)if G!=_H else p[_C]
			if fondo and A==grupo_fondo and not opaca(tris):
				if fondo==_r:tris=forzar_opaco(tris)
				elif fondo==_A3:continue
				else:D=int(fondo)
			tris=[tuple((A[0],A[1],A[2],A[3],A[4],_convertir_color(A[5],B))for A in A)for A in tris]
			if B==_G:
				E=caja(tris)
				if E and any(max(abs(E[0][A]),abs(E[1][A]))>I[A]for A in range(3)):F.append(_tr('una parte del grupo {0} se sale del rango del juego y sus vértices quedarán recortados').format(A))
			tex=p[_F]if mapa_tex is _A else mapa_tex.get(p[_F],0)
			for J in malla.partir(tris,tope):C.setdefault(D,[]).append({_C:J,_F:int(tex),_L:0,_S:[(A,p.get(_A0,-1))],_s:0 if D!=destino else 1})
	for(A,H)in C.items():
		H.sort(key=lambda p:p[_s])
		for p in H:del p[_s]
	return C,sorted(set(F))
def fondo_informe(m,fmt,grupo=GRUPO_FONDO):
	C=grupo;A=[]
	if C>=len(m.groups):return A
	for(D,p)in enumerate(m.groups[C].parts):
		tris=malla.leer_parte(m,fmt,p)
		if not tris:continue
		E=len({B[:3]for A in tris for B in A});B=caja(tris);F=max(abs(B[0][1]),abs(B[1][1]))if B else _D;A.append({_A0:D,_F:p.tex_index,_A1:E,_f:len(tris),'opaca':opaca(tris),'alcance':F})
	return A
def _plan_vacio(m):return[[]for A in m.groups]
def sembrar(m,fmt,piezas,texturas_nuevas=_A,vaciar=_B,envolvente=_B):
	if fmt!=_G:raise ValueError(_tr('por ahora solo se puede sembrar en mapas de TTT'))
	if texturas_nuevas:m=bma7.parse(builder.set_textures(m,texturas_nuevas))
	C=_plan_vacio(m)if vaciar else builder.plan_from(m)
	for A in sorted(piezas):
		if not 0<=A<len(C):raise ValueError(_tr(_AF).format(A))
		E=builder.node_for(m,A)
		for p in piezas[A]:F=malla.geometria(_G,p[_C],envolvente=envolvente);C[A].append({'src':_A,_g:F,_F:int(p[_F]),'node':E,'nuevo':_B,_L:int(p.get(_L,0))&65535,'campos':(0,0,0)})
	B=builder.build(m,C);D=compactor.compact(bma7.parse(B))
	if not compactor.verify(bma7.parse(B),bma7.parse(D)):B=D
	return B
TOPE_PARTE_BT3=256
HUECO_BT3=.4
VUELTAS_AGUA=8
GRUPOS_TTT=0,1,2,3,4,5,7
MAPA_GRUPOS_BT3={0:0,1:1,2:2,3:3,4:4,5:5,7:5}
def sembrar_bt3(m,piezas,vaciar=_B,ext=_B,prof_octree=_A,centrar_octree=_E,cenir_octree=_B,invertir=_E,por_sub=1):
	T='refs0';S='rel';R='off';Q='nuevo_off';K=vaciar;J='refs';from.BT3 import bma3_BT3 as U,destruct_BT3 as A;L=A.PROF_OCTREE if prof_octree is _A else int(prof_octree);F=[[]for A in m.groups]if K else A.plan_grupos(m)
	for G in sorted(piezas):
		if not 0<=G<len(F):raise ValueError(_tr(_AF).format(G))
		for p in piezas[G]:V=malla.geometria(_I,p[_C],ext=ext,invertir=invertir);A.anadir(F,G,int(p[_F]),V,flags=0)
	W,Y=A.escribir_grupos(m,F);M=[p[Q]for A in F for B in A for p in B[_Y]if p.get(Q)is not _A];B=U.parse(W)
	if not K:
		D=A.plano(B)
		for C in M:
			p=B.part_by_offset(C)
			if p is _A:continue
			E=A.nodo_escenario(p.group)
			if not D[E]:D[E].append({R:_A,_t:1,S:0,J:[],T:frozenset()})
			D[E][A._mas_cercano(B,E,p)][J].append(C)
		return A.escribir(B,D,octree=_B,prof_octree=L,centrar=centrar_octree,cenir=cenir_octree)
	D=[[]for A in B.sp1];N={}
	for C in M:
		p=B.part_by_offset(C)
		if p is _A:continue
		N.setdefault(A.nodo_escenario(p.group),[]).append(C)
	O=max(1,int(por_sub))
	for(E,X)in N.items():
		H=[]
		for C in X:I=geometry.sphere_of([B.part_by_offset(C)]);H.append(((I[1],I[3])if I else(_D,_D),C))
		H.sort(key=lambda x:(round(x[0][0]/3e2),round(x[0][1]/3e2)))
		for P in range(0,len(H),O):D[E].append({R:_A,_t:1,S:0,J:[A for(B,A)in H[P:P+O]],T:frozenset()})
	return A.escribir(B,D,ex_plan=[],octree=_B,prof_octree=L,centrar=centrar_octree,cenir=cenir_octree)
def coste(piezas):
	A=tris=0
	for C in piezas.values():
		for p in C:tris+=len(p[_C]);A+=len(set(A[:3]+(A[3],A[4],A[5])for B in p[_C]for A in B))
	B=sum(len(A)for A in piezas.values());return{_Y:B,_f:tris,_A1:A,_T:A*12+B*112}
def imagen(m,fmt,tex):
	if fmt==_I:from.BT3 import ctex_BT3 as C;A,B=C.decode(m.data,tex)
	else:A,B=textures.decode(m.data,tex)
	if A is _A:raise ValueError(_tr('no se pudo leer la textura {0}: {1}').format(tex.index,B))
	return A.convert(_M)
def peso_textura(w,h,colores):A=colores;return(w*h//2 if A<=16 else w*h)+A*4
def medida(w,h,colores,division,tope=_A):
	C=MIN_ANCHO.get(16 if colores<=16 else 256,16);A=max(C,1<<max(0,max(1,w//division).bit_length()-1));B=max(MIN_ALTO,1<<max(0,max(1,h//division).bit_length()-1));A,B=min(w,A),min(h,B)
	if tope:
		while max(A,B)>tope and A>C and B>MIN_ALTO:A,B=max(C,A//2),max(MIN_ALTO,B//2)
	return A,B
def colores_reales(m,fmt,tex):
	import numpy as B
	if fmt==_I:from.BT3 import ctex_BT3 as C;A,D=C.decode(m.data,tex,sangrar=_E)
	else:A,D=textures.decode(m.data,tex)
	if A is _A:return
	E=B.asarray(A.convert(_M)).reshape(-1,4);return len(B.unique(E,axis=0))
def paleta_para(n_reales,declarada):
	B=n_reales;A=declarada
	if B is _A:return A
	for C in PALETAS:
		if B<=C:return min(C,A)
	return A
def catalogo(m,fmt):
	D=[];E={};mapa={}
	for A in m.textures:
		B=imagen(m,fmt,A);clave=B.size,B.tobytes();C=E.get(clave)
		if C is _A:C=len(D);E[clave]=C;F=16 if A.n_colors<=16 else 256;D.append({_V:B,_N:B.size[0],_O:B.size[1],_U:paleta_para(colores_reales(m,fmt,A),F),_X:[]})
		D[C][_X].append(A.index);mapa[A.index]=C
	return D,mapa
def _coste_plan(cat,division,paleta):
	A=0
	for(B,C)in enumerate(cat):D=paleta[B];E,F=medida(C[_N],C[_O],D,division[B]);A+=peso_textura(E,F,D)
	return A
def _divisor(cat,i,div):return 1 if cat[i].get(_P)else div
def plan_texturas(cat,presupuesto=_A,division=DIVISION,division_max=DIVISION_MAX,bajar_paleta=_B):
	B=cat;C=[1 if A.get(_P)else division for A in B];D=[A[_U]for A in B];I=0
	if presupuesto is not _A:
		while _coste_plan(B,C,D)>presupuesto:
			J=sorted(range(len(B)),key=lambda i:-peso_textura(*medida(B[i][_N],B[i][_O],D[i],C[i]),D[i]));F=_E
			for A in J:
				if B[A].get(_P):continue
				G,H=medida(B[A][_N],B[A][_O],D[A],C[A])
				if C[A]<division_max and medida(B[A][_N],B[A][_O],D[A],C[A]*2)!=(G,H):C[A]*=2;F=_B;break
			if F:continue
			if bajar_paleta:
				for A in J:
					if D[A]>16:D[A]=16;I+=1;F=_B;break
			if not F:break
	K=[]
	for(A,E)in enumerate(B):G,H=medida(E[_N],E[_O],D[A],C[A],E.get('tope'));K.append({_N:G,_O:H,_U:D[A],'division':C[A],_S:(E[_N],E[_O]),_A4:E[_U],_V:E[_V],_b:E.get(_b,_E),_P:E.get(_P,_E),_X:E[_X]})
	return K,{_T:_coste_plan(B,C,D),'paletas':I,'divisiones':sorted(set(C))}
def _reducir(img,medida):import numpy as A;from PIL import Image as B;C=A.asarray(img.convert(_M),dtype=A.float32);E=C[:,:,3:4]/255.;F=A.concatenate([C[:,:,:3]*E,C[:,:,3:4]],2);D=A.asarray(B.fromarray(F.astype(_l),_M).resize(medida,B.LANCZOS),dtype=A.float32);G=A.clip(D[:,:,3:4]/255.,.001,_A);out=A.concatenate([A.clip(D[:,:,:3]/G,0,255),D[:,:,3:4]],2);return B.fromarray(out.astype(_l),_M)
def paleta_de_imagen(img,n):
	import numpy as A
	if img is _A:return
	C=A.asarray(img.convert(_M)).reshape(-1,4);B,D=A.unique(C,axis=0,return_counts=_B)
	if len(B)>n:return
	return B[A.argsort(-D)].astype(A.float32)
def paleta_nativa(m,fmt,index,n):
	if m is _A:return
	tex=m.textures[index]
	if fmt==_I:from.BT3 import ctex_BT3 as B;A,C=B.decode(m.data,tex,sangrar=_E)
	else:A,C=textures.decode(m.data,tex)
	return paleta_de_imagen(A,n)
def _con_paleta(img,pal,n,bpp,psp_alpha=_B,difuminar=_E):
	B=pal;import numpy as H;C,D=img.size;I=H.asarray(img.convert(_M),dtype=H.float32).reshape(-1,4);A=textures.asignar_difuso(I,B,C,D)if difuminar else textures._asignar(I,B);J=bytearray(n*4)
	for E in range(min(n,len(B))):
		L,M,N,F=(int(A)for A in B[E])
		if psp_alpha:F=min(128,(F*128+127)//255)
		J[E*4:E*4+4]=bytes((L,M,N,F))
	G=32 if bpp==4 else 16;A=A.reshape(D,C)
	if C%G or D%8:A=A.reshape(-1)
	else:A=A.reshape(D//8,8,C//G,G);A=A.transpose(0,2,1,3).reshape(-1)
	if bpp==4:A=A&15;K=(A[0::2]|A[1::2]<<4).astype(_l)
	else:K=(A%max(1,n)).astype(_l)
	return bytes(K.tobytes()),bytes(J)
def _error(img,pix,clut,w,h,bpp):
	import numpy as A;from..tools.tex_viewer import _render as F;C=F(pix,clut,w,h,_B,bpp)
	if C is _A:return float('inf')
	B=A.asarray(img,dtype=A.float32);D=A.asarray(C.convert(_M),dtype=A.float32);alfa=float(((B[:,:,3]-D[:,:,3])**2).mean());E=B[:,:,3]>=128
	if not E.any():return PESO_ALFA*alfa
	G=float(((B[:,:,:3]-D[:,:,:3])[E]**2).mean());return G+PESO_ALFA*alfa
def _paleta_de_clut(clut,n):import numpy as A;p=A.frombuffer(bytes(clut),dtype=A.uint8).reshape(-1,4)[:n];B=p.astype(A.float32).copy();B[:,3]=A.minimum(255.,B[:,3]*(255./128.));return B
def _degradado(img,n):
	import numpy as B;A=B.asarray(img.convert(_M)).reshape(-1,4)
	if len(A)>65536:A=A[::len(A)//65536+1]
	return len(B.unique(A,axis=0))>4*n
def _plano_sobre_gris(x):import numpy as A;from PIL import Image;B=A.asarray(x.convert(_M),dtype=A.float32);C=B[:,:,3:4]/255.;D=B[:,:,:3]*C+128.*(_H-C);return Image.fromarray(A.clip(D,0,255).astype(_l))
def _error_suave(img,pix,clut,w,h,bpp):
	import numpy as A;from PIL import ImageFilter as D;from..tools.tex_viewer import _render as E;B=E(pix,clut,w,h,_B,bpp)
	if B is _A:return float('inf')
	C=D.GaussianBlur(2.);F=A.asarray(_plano_sobre_gris(img).filter(C),dtype=A.float32);G=A.asarray(_plano_sobre_gris(B).filter(C),dtype=A.float32);return float(A.abs(F-G).mean())
def _vecino(img,medida):from PIL import Image;return img.convert(_M).resize(medida,Image.NEAREST)
def codificar(plan,m=_A,fmt=_A):
	J=[]
	for C in plan:
		D,E,A=C[_N],C[_O],C[_U];F=4 if A<=16 else 8;B=C[_V];K=paleta_de_imagen(B,A)if A>=C.get(_A4,A)else _A
		if B.size!=(D,E):Q=C.get(_b)and K is not _A;B=_vecino(B,(D,E))if Q else _reducir(B,(D,E))
		H,G=textures.encode(B,A,F,solo_visibles=_B);L=_B
		if A>=C.get(_A4,A):
			I=_A
			if m is not _A and C.get(_X):I=paleta_nativa(m,fmt,C[_X][0],A)
			if I is _A:I=K
			if I is not _A:
				M,N=_con_paleta(B,I,A,F)
				if _error(B,M,N,D,E,F)<_error(B,H,G,D,E,F):H,G=M,N;L=_E
		if not L and A<=16 and not C.get(_b)and _degradado(B,A):
			O,P=_con_paleta(B,_paleta_de_clut(G,A),A,F,difuminar=_B)
			if _error_suave(B,O,P,D,E,F)<_error_suave(B,H,G,D,E,F):H,G=O,P
		J.append({_N:D,_O:E,_U:A,'pix':H,'clut':G,'b2b':8 if A<=16 else 9,'b2c':256,'aux':[0,128,0,128]})
	return J
BYTES_VERTICE=13.2
BYTES_TIRA=3.6
BYTES_PARTE=264
def estimar(piezas):
	A=0
	for C in piezas.values():
		for p in C:E,B=malla.tiras(p[_C],malla.MAX_TIRA[_G]);D=sum(len(A)for A in B);A+=D*BYTES_VERTICE+len(B)*BYTES_TIRA+BYTES_PARTE
	return int(A)
def _diagonal(tris):
	A=caja(tris)
	if A is _A:return _D
	return math.sqrt(sum((A[1][B]-A[0][B])**2 for B in range(3)))
def _degenerada(tris):
	for D in tris:
		C,E,F=[A[:3]for A in D];A=[E[A]-C[A]for A in range(3)];B=[F[A]-C[A]for A in range(3)];G=A[1]*B[2]-A[2]*B[1],A[2]*B[0]-A[0]*B[2],A[0]*B[1]-A[1]*B[0]
		if sum(A*A for A in G)>1e-09:return _E
	return _B
def limpiar(piezas):
	C=0
	for A in list(piezas):
		B=[]
		for p in piezas[A]:
			if not p[_C]or _degenerada(p[_C]):C+=1;continue
			B.append(p)
		if B:piezas[A]=B
		else:del piezas[A]
	return C
FUERZA_CENTRO=15e2
PODA_TAM=25e1
PODA_FACTOR=1.3
def _lejos(lo,hi,limite):A=min(abs(lo[0]),abs(hi[0]))if lo[0]*hi[0]>0 else _D;B=min(abs(lo[2]),abs(hi[2]))if lo[2]*hi[2]>0 else _D;return math.hypot(A,B)>limite
def _solapa_xz(a,b,holgura=_H):A=holgura;return a[0][0]-A<=b[1][0]and b[0][0]-A<=a[1][0]and a[0][2]-A<=b[1][2]and b[0][2]-A<=a[1][2]
def podar(piezas,radio,tam=PODA_TAM,factor=PODA_FACTOR,grupos=_A):
	G=grupos;E=tam
	if not radio or radio<=_D or E<=_D:return piezas,0,0
	limite=float(radio)*float(factor);H,I,F={},[],[]
	for A in piezas:
		if A in(GRUPO_FONDO,GRUPO_ANIM)or G and A not in G:continue
		for(C,p)in enumerate(piezas[A]):
			B=caja(p[_C]);H[A,C]=B;J=math.dist(B[0],B[1])
			if p.get(_h)is not _A or p.get(_P):F.append(B)
			elif _lejos(B[0],B[1],limite)and J<float(E):I.append((A,C))
			elif J<float(E)*1.5:F.append(B)
	D=set()
	for K in I:
		B=H[K]
		if any(_solapa_xz(B,A)for A in F):continue
		D.add(K)
	if not D:return piezas,0,0
	tris=0
	for A in list(piezas):
		L=[]
		for(C,p)in enumerate(piezas[A]):
			if(A,C)in D:tris+=len(p[_C]);continue
			L.append(p)
		piezas[A]=L
	return piezas,len(D),tris
def _pesos_centro(verts,radio):
	if not radio or radio<=_D:return
	C=float(radio);A=[]
	for B in verts:D=math.hypot(float(B[0]),float(B[2]))/C;A.append(_H+FUERZA_CENTRO*max(_D,_H-D)**2)
	return A
def _decimar_global(piezas,objetivo,fijos,radio=_A):
	from.import collision as T;O,F,C,origen,P={},[],[],[],[]
	for A in sorted(piezas):
		for(L,p)in enumerate(piezas[A]):
			if A in fijos or p.get(_P):continue
			for B in p[_C]:
				Q=[]
				for M in B:
					clave=round(M[0],3),round(M[1],3),round(M[2],3);G=O.get(clave)
					if G is _A:G=len(F);O[clave]=G;F.append(clave)
					Q.append(G)
				C.append(tuple(Q));origen.append((A,L));P.append(B)
	if not C or objetivo>=len(C):return
	N={}
	for(D,H,I)in C:
		for R in((D,H),(H,I),(I,D)):E=min(R),max(R);N[E]=N.get(E,0)+1
	U={D for((A,B),C)in N.items()if C==1 for D in(A,B)};pos,V,X=T.decimar(F,C,objetivo=objetivo,detalle=_B,fijos=U,pesos=_pesos_centro(F,radio));J={A:[p if A in fijos or p.get(_P)else dict(p,tris=[])for p in piezas[A]]for A in piezas}
	for(E,K)in V:
		if len(set(K))<3:continue
		B=P[E];S=tuple((pos[K[A]][0],pos[K[A]][1],pos[K[A]][2],B[A][3],B[A][4],B[A][5])for A in range(3));D,H,I=[A[:3]for A in S];W=_cruz([H[A]-D[A]for A in range(3)],[I[A]-D[A]for A in range(3)])
		if sum(A*A for A in W)<1e-12:continue
		A,L=origen[E];J[A][L][_C].append(S)
	for A in piezas:J[A]=[p for p in J[A]if p[_C]]
	return{B:A for(B,A)in J.items()if A}
def _cruz(a,b):return a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]
def _total_tris(piezas,fijos):return sum(len(p[_C])for(A,B)in piezas.items()if A not in fijos for p in B if not p.get(_P))
def decimar(piezas,objetivo_bytes,grupos_fijos=(GRUPO_FONDO,GRUPO_ANIM),radio=_A):
	K='antes';C=objetivo_bytes;fijos=set(grupos_fijos);A=estimar(piezas)
	if C is _A or A<=C:return piezas,{_A2:_D,_T:A,K:A,_f:_total_tris(piezas,fijos)}
	D=_total_tris(piezas,fijos);E,F=1,D;B,I=piezas,A
	for L in range(8):
		G=(E+F)//2;H=_decimar_global(piezas,G,fijos,radio)
		if H is _A:break
		J=estimar(H)
		if J<=C:B,I=H,J;E=G
		else:F=G
		if F-E<=max(16,D//200):break
	return B,{_A2:_H-_total_tris(B,fijos)/max(1,D),_T:I,K:A,_f:_total_tris(B,fijos)}
BYTES_CARA=116
RESERVA=14000
ORDEN_RECORTE=_u,_k,_A5
def reparto(tope,otras,malla_b,texturas_b,colision_b,estructura=RESERVA,minimos=_A,orden=ORDEN_RECORTE):
	G=estructura;F=otras;E=minimos;E=dict(E or{});A={_A5:int(malla_b),_k:int(texturas_b),_u:int(colision_b)};H=int(tope)-int(F)-int(G);B=sum(A.values())-H;I={}
	for C in orden:
		if B<=0:break
		margen=max(0,A[C]-int(E.get(C,0)));D=min(margen,B)
		if D:A[C]-=D;B-=D;I[C]=D
	return A,{'disponible':H,'falta':max(0,B),'recorte':I,'estructura':int(G),'otras':int(F)}
MASCARA_SUPERFICIE=255
def mapear_bandera(flag,destino=_G):return int(flag)
def portar_limites(datos,m_origen,escala=_H):
	A=datos;B=list(m_origen.limits or[])
	if len(B)<3:return A
	return bma7.set_limits(A,[A*float(escala)for A in B[:3]])
def colision_origen(m,fmt,destino=_G):from.import collision as A;B,C,D,flags=A.existing_mesh(m);return B,C,D,[mapear_bandera(A,destino)for A in flags]
def decimar_colision(verts,caras,planos,flags,objetivo):
	H=verts;A=caras;from.import collision as I
	if objetivo is _A or objetivo>=len(A):return H,A,planos,flags
	F={}
	for(J,K,L)in A:
		for M in((J,K),(K,L),(L,J)):B=min(M),max(M);F[B]=F.get(B,0)+1
	S={D for((A,B),C)in F.items()if C==1 for D in(A,B)};pos,T,V=I.decimar(H,A,objetivo=objetivo,detalle=_B,fijos=S);C,N,O,P=[],[],[],[];Q={}
	for(B,U)in T:
		D=[]
		for G in U:
			clave=round(pos[G][0],3),round(pos[G][1],3),round(pos[G][2],3);E=Q.get(clave)
			if E is _A:E=len(C);Q[clave]=E;C.append(clave)
			D.append(E)
		if len(set(D))!=3:continue
		R=I.plane_of(C,tuple(D))
		if R is _A:continue
		N.append(tuple(D));O.append(R);P.append(flags[B])
	return C,N,O,P
SEG_RECORTE=32
MARGEN_RECORTE=25e1
def _recortar_tri(tri,limites,radio):
	A=list(tri)
	for(G,H)in limites:
		D=[];I=len(A)
		for J in range(I):
			B,E=A[J],A[(J+1)%I];C=G*B[0]+H*B[2]-radio;F=G*E[0]+H*E[2]-radio
			if C<=_D:D.append(B)
			if C<_D<F or F<_D<C:K=C/(C-F);D.append(tuple(B[A]+(E[A]-B[A])*K for A in range(3)))
		A=D
		if len(A)<3:return[]
	return[(A[0],A[B],A[B+1])for B in range(1,len(A)-1)]
def recortar_colision(verts,caras,planos,flags,radio,margen=MARGEN_RECORTE,segmentos=SEG_RECORTE):
	I=planos;E=segmentos;D=caras;C=verts;from.import collision as N;A=float(radio)+float(margen)
	if A<=_D:return C,D,I,flags
	O=[(math.cos(2*math.pi*(A+.5)/E),math.sin(2*math.pi*(A+.5)/E))for A in range(E)];P=A*A;B,F,J,K=[],[],[],[];L={}
	def Q(v):
		C=round(v[0],3),round(v[1],3),round(v[2],3);A=L.get(C)
		if A is _A:A=len(B);L[C]=A;B.append(C)
		return A
	for(R,S)in enumerate(D):
		G=tuple(C[A]for A in S)
		if all(A[0]*A[0]+A[2]*A[2]<=P for A in G):trozos=[G]
		else:trozos=_recortar_tri(G,O,A)
		for T in trozos:
			H=tuple(Q(A)for A in T)
			if len(set(H))!=3:continue
			M=N.plane_of(B,H)
			if M is _A:continue
			F.append(H);J.append(M);K.append(flags[R])
	if not F:return C,D,I,flags
	return B,F,J,K
CARAS_ESTATICO=40
def colision_estatica(m,excluidos,tope=CARAS_ESTATICO,radio=_A,margen=MARGEN_RECORTE):
	from.import collision as E;K={}
	for G in submallas_origen(m):
		if G[_i]!=0 or int(G[_K])not in excluidos:continue
		Q=K.setdefault(int(G[_K]),([],[]));Q[0].extend(G[_C]);Q[1].extend(G[_a])
	H,I,L,flags=[],[],[],[];R={}
	for V in sorted(K):
		tris,W=K[V];F,C,M=E.weld(tris,indices=_B);C,X,M=E.filter_faces(F,C,_A,AREA_MIN_DESTRUCT,orient=_E,origen=M)
		if not C:continue
		N=[W[A]for A in M]
		if tope and len(C)>tope:
			pos,Y,b=E.decimar(F,C,objetivo=tope,detalle=_B);J,O,S,T=[],[],[],[];U={}
			for(P,Z)in Y:
				A=[]
				for D in Z:
					key=round(pos[D][0],3),round(pos[D][1],3),round(pos[D][2],3);B=U.get(key)
					if B is _A:B=len(J);U[key]=B;J.append(key)
					A.append(B)
				if len(set(A))!=3:continue
				p=E.plane_of(J,tuple(A))
				if p is _A:continue
				O.append(tuple(A));S.append(p);T.append(N[P])
			if O:F,C,X,N=J,O,S,T
		for(P,a)in enumerate(C):
			A=[]
			for D in a:
				key=round(F[D][0],3),round(F[D][1],3),round(F[D][2],3);B=R.get(key)
				if B is _A:B=len(H);R[key]=B;H.append(key)
				A.append(B)
			if len(set(A))!=3:continue
			p=E.plane_of(H,A)
			if p is _A:continue
			I.append(tuple(A));L.append(p);flags.append(E.flag_for(int(N[P])&MASCARA_SUPERFICIE,p))
	if radio and I:return recortar_colision(H,I,L,flags,radio,margen)
	return H,I,L,flags
def unir_colision(a,b):
	from.import collision as I;A=[tuple(round(A,3)for A in A)for A in a[0]];E,F,flags=list(a[1]),list(a[2]),list(a[3]);G={B:A for(A,B)in enumerate(A)}
	for(D,J)in enumerate(b[1]):
		B=[]
		for K in J:
			key=tuple(round(A,3)for A in b[0][K]);C=G.get(key)
			if C is _A:C=len(A);G[key]=C;A.append(key)
			B.append(C)
		if len(set(B))!=3:continue
		H=b[2][D]if D<len(b[2])else I.plane_of(A,B)
		if H is _A:continue
		E.append(tuple(B));F.append(H);flags.append(b[3][D])
	return A,E,F,flags
LADO_REJILLA=3
def rejilla(verts,caras,lado=LADO_REJILLA):
	C=caras;B=verts;from.import collision as D;A,E=D.scaled_grid(B,C,lado)
	if A:D.assign(A,B,C)
	return A
def coste_colision(verts,caras,lado=LADO_REJILLA):
	E='faces';A=caras
	if not A:return 0
	F=rejilla(verts,A,lado);C=0
	for D in F:
		B=len(D[E])
		if not B:continue
		G=len({C for B in D[E]for C in A[B]});C+=48+16*G+32*B+32*max(1,2*B-1)+64
	return C
def plan_colision(verts,caras,planos,flags,presupuesto,lados=(5,6,8,LADO_REJILLA)):
	G=lados;F=planos;E=verts;C=caras;B=_A
	for objetivo in(len(C),2600,2200,1800,1500,1300,1100,900,700):
		if objetivo>len(C):continue
		A=decimar_colision(E,C,F,flags,objetivo)
		for lado in G:
			D=coste_colision(A[0],A[1],lado)
			if D<=presupuesto:
				if B is _A or len(A[1])>B[1]:B=A,len(A[1]),lado,D
				break
		if B is not _A:break
	if B is _A:A=decimar_colision(E,C,F,flags,700);lado=min(G);return A,{_W:len(A[1]),'lado':lado,_T:coste_colision(A[0],A[1],lado),_m:_E}
	A,H,lado,D=B;return A,{_W:H,'lado':lado,_T:D,_m:_B}
LADO_REJILLA_BT3=10
ALCANCE_COLISION_BT3=15e2
def rejilla_bt3(verts,caras,lado=LADO_REJILLA_BT3):
	C=caras;B=verts;from.import collision as D;from.BT3 import collision_BT3 as E;A,F=E.scaled_grid(B,C,lado)
	if A:D.assign(A,B,C)
	return A
def sembrar_colision_bt3(datos,verts,caras,planos,flags,lado=LADO_REJILLA_BT3):
	C=verts;A=caras;from.BT3 import bma3_BT3 as E,collision_BT3 as B;m=E.parse(datos,load_vertices=_E)
	if not A:return B.clear(m)
	D=rejilla_bt3(C,A,lado)
	if not D:return B.clear(m)
	return B.write(m,D,C,A,planos,flags,submallas=[])
MAPD_COPIA=1,2,9,10,11,12,13,14,15,16,17,18
MAPD_CABECERA_PROPIA=6,7,8
def _mapd_medio(a,b):return tuple((A+B)*.5 for(A,B)in zip(a,b))
def spawns_bt3(md_origen):
	from.import mapd as B;A=B.spawns(md_origen)
	if len(A)<4:return
	C=_mapd_medio(A[0][_Q],A[1][_Q]);D=_mapd_medio(A[2][_Q],A[3][_Q]);return C,D
ENTRADA_BARRERA=20
def _barrera_imagen(datos,destino):
	A=datos;from.import atex,textures as E;from.BT3 import ctex_BT3 as D
	if not A:return
	if destino==_I:
		B=atex.parse(A)
		if not B:return
		C,F=E.decode(A,B[0]);return C
	B=D.parse(A,0)
	if not B:return
	C,F=D.decode(A,B[0],sangrar=_E);return C
def _entrada(pck,i):
	A=pck
	if A is _A or i>=len(A.entries):return
	return A.entries[i].data or _A
def portar_barrera(pck_origen,pck_destino,destino=_I):
	from.import atex,textures as E;from.BT3 import ctex_BT3 as D;C=_entrada(pck_destino,ENTRADA_BARRERA);B=_barrera_imagen(_entrada(pck_origen,ENTRADA_BARRERA),destino)
	if B is _A or C is _A:return
	try:
		if destino==_I:
			A=D.parse(C,0)
			if not A:return
			if B.size!=(A[0].width,A[0].height):B=B.resize((A[0].width,A[0].height))
			return D.replace(C,A[0],B)
		A=atex.parse(C)
		if not A:return
		if B.size!=(A[0].width,A[0].height):B=B.resize((A[0].width,A[0].height))
		return E.replace(C,A[0],B)
	except(ValueError,IndexError,OSError):return
def pck_origen_mapd(pck):
	from.import mapd as B
	for A in pck.entries if pck else():
		if B.valid(A.data):return A.data
def portar_mapd_bt3(md_destino,md_origen,spawns=_B):
	F=md_destino;C=md_origen;from.import mapd as A
	if C is _A or not(A.valid(F)and A.valid(C)):return F,0
	J=bytearray(F);K={A[_n]:A for A in A.entries(C)};L={A[_n]:A for A in A.entries(F)};D=0
	def G(i,desde=0,hasta=_A):
		F=hasta;D=desde;A,B=K.get(i),L.get(i)
		if not A or not B or A[_J]<=0 or B[_J]<=0:return 0
		E=min(A[_R],B[_R])if F is _A else min(A[_R],B[_R],F)
		if E<=D:return 0
		J[B[_J]+D:B[_J]+E]=C[A[_J]+D:A[_J]+E];return 1
	for H in MAPD_COPIA:D+=G(H)
	for H in MAPD_CABECERA_PROPIA:D+=G(H,4)
	D+=G(0,4,12);B=bytes(J);B=A.set_destruction(B,0);I=A.ambient_sound(C)
	if I and I['on']:B=A.set_ambient_sound(B,_B,I['nivel'],bt3=_B)
	if spawns:
		E=spawns_bt3(C)
		if E:B=A.set_spawn(B,0,E[0],E[1]);B=A.set_spawn(B,1,E[1],E[0]);D+=1
	return B,D
GRUPO_ESTADOS_BT3=2
GRUPO_FRAGMENTOS_BT3=6
def _partes_destruct_bt3(m_origen,keys,mapa_tex,ext):
	A=m_origen;C=[]
	for(B,D)in keys:
		if not(0<=B<len(A.groups)and 0<=D<len(A.groups[B].parts)):continue
		p=A.groups[B].parts[D];tris=malla.leer_parte(A,_G,p)
		if not tris:continue
		tris=[tuple((A[0],A[1],A[2],A[3],A[4],_convertir_color(A[5],_I))for A in A)for A in tris]
		for E in malla.partir(tris,malla.TOPE_VERTICES[_I]):C.append({'dl_bytes':malla.geometria(_I,E,ext=ext),_F:int(mapa_tex.get(p.tex_index,0)),_a:0 if ext else 2})
	return C
def _colision_destruct_bt3(m_origen,ex):
	B=[]
	for E in m_origen.sp2:
		for A in E.submeshes:
			if A.ex_ref!=ex or not A.mesh or not A.mesh.faces:continue
			tris,C=[],[]
			for D in A.mesh.faces:tris.append([[float(A)for A in A.mesh.vertices[B][:3]]for B in D.idx]);C.append(int(D.flag))
			B.append({_i:int(A.flag),_C:tris,_a:C})
	return B
def cadena_destructibles(md_origen):
	A=md_origen;from.import mapd as B;C={}
	if A and B.valid(A):
		for D in B.objects(A):
			E=D['head'][3]
			if E not in(-1,4294967295):C[D[_K]]=int(E)
	return C
def _escribir_cadena(md,cadena,equivalencias):
	B=equivalencias;A=md;from.import mapd as C
	if not cadena or not A or not C.valid(A):return A
	D=bytearray(A)
	for E in C.objects(A):
		origen=B.get(E[_K]);destino=B.get(cadena.get(origen))if origen is not _A else _A
		if destino is not _A:struct.pack_into('<i',D,E[_J]+12,int(destino))
	return bytes(D)
def claves_destructibles(m_origen,elegidos=_A,md_origen=_A):
	C=elegidos;from.import destructibles as D;A=set()
	for B in D.collect(m_origen,md_origen):
		if C is not _A and B.index not in set(C):continue
		for E in B.states:A.update(tuple(A)for A in E.keys)
		for F in B.fragments:A.update(tuple(A)for A in F.keys)
	return A
CLAVES_TROZO_BT3='una'
DURACION_TROZO_BT3=0
def paquete_destructible_bt3(m_origen,d,mapa_tex,colision=_B,claves_trozo=CLAVES_TROZO_BT3,duracion=_A):
	K='radius';J='duration';I='group';D=m_origen;B=duracion;estados=[]
	for E in d.states:
		C=_partes_destruct_bt3(D,E.keys,mapa_tex,_B)
		if not C:continue
		estados.append({_o:int(E.slot),_t:0 if int(E.slot)%2 else 1,I:GRUPO_ESTADOS_BT3,_v:C})
	if not estados:return
	F=[]
	for A in d.fragments:
		C=_partes_destruct_bt3(D,A.keys,mapa_tex,_E);G=_A
		if A.rel is not _A and A.rel.keys:
			claves=list(A.rel.keys)
			if claves_trozo=='una':claves=claves[:1]
			G={J:int(A.rel.duration if B is _A else B),'keys':[{_Q:[float(A)for A in A.pos],'time':int(A.time)}for A in claves]}
		F.append({I:GRUPO_FRAGMENTOS_BT3,_v:C,'track':G})
	H=_A
	if d.trigger:H={_Q:[float(A)for A in d.trigger[_Q]],K:float(d.trigger.get(K,1e1))}
	return{'version':1,'fmt':_I,J:int(d.duration if B is _A else B),'states':estados,_AG:F,'trigger':H,'collision':_colision_destruct_bt3(D,d.index)if colision else[]}
def portar_destructibles_bt3(datos,md,m_origen,elegidos=_A,mapa_tex=_A,colision=_B,cabecera=_A,md_origen=_A,claves_trozo=CLAVES_TROZO_BT3,duracion=_A,avisar=_A):
	I=avisar;H=cabecera;G=elegidos;F=m_origen;B=datos;A=md;from.import destructibles as O,mapd as J;from.BT3 import bma3_BT3 as K,compactor3_BT3 as P,mdest_BT3 as Q;D=[A for A in O.collect(F,md_origen)if G is _A or A.index in set(G)]
	if not D:return B,A,0
	mapa_tex=mapa_tex or{};L={};E=0
	for(R,S)in enumerate(D):
		C=paquete_destructible_bt3(F,S,mapa_tex,colision,claves_trozo,duracion)
		if C is _A:continue
		for T in C['states']+C[_AG]:
			for p in T[_v]:L[p[_F]]=p[_F]
		try:U=K.parse(B,load_vertices=_E);B,M=Q.import_package(U,C,A,L)
		except Exception:continue
		if M is not _A:
			A=M
			if H:
				N=J.objects(A)
				if N:A=J.set_head(A,N[-1][_J],H)
		E+=1
		if I:I((R+1)/float(len(D)))
	if E:B=P.compact(K.parse(B))
	return B,A,E
def _compactar(datos):
	A=datos;m=bma7.parse(A);B=compactor.compact(m)
	if compactor.verify(m,bma7.parse(B)):return A
	return B
def sembrar_colision(datos,verts,caras,planos,flags,lado=LADO_REJILLA):
	D=verts;B=caras;A=datos;from.import collision as C
	if not B:return _compactar(C.clear(A))
	E=rejilla(D,B,lado)
	if not E:return _compactar(C.clear(A))
	return _compactar(C.write(A,E,D,B,planos,flags))
def suelo_falso(radio,altura,lado=4,flag=16):
	E=altura;F,G,H,flags=[],[],[],[];I=2.*radio/lado
	for A in range(lado+1):
		for B in range(lado+1):F.append((-radio+I*B,E,-radio+I*A))
	for A in range(lado):
		for B in range(lado):
			C=A*(lado+1)+B;J=C+1;D=C+lado+1;K=D+1
			for L in((C,D,J),(J,D,K)):G.append(L);H.append((_D,-_H,_D,-E));flags.append(flag)
	return F,G,H,flags
def solo_aereo(datos,radio=2e3,alto_combate=-14e2,holgura=4e1,mapd_datos=_A,techo=_A,profundidad=3e2):
	G=techo;F=mapd_datos;E=alto_combate;I=float(E)+float(holgura);J,K,p,L=suelo_falso(float(radio),I);A=sembrar_colision(datos,J,K,p,L)
	if G is not _A:C=list(bma7.parse(A).limits or[9e2,-3e2,1e3]);C[1]=float(G);C[2]=float(profundidad);A=bma7.set_limits(A,C)
	if F is not _A:
		from.import mapd as H;B=F
		for D in H.spawns(B):M,O,N=D[_Q];B=H.set_spawn(B,D[_A6],(M,float(E),N),D.get('mira'))
		return A,B
	return A
def ajustar_colision(verts,caras,planos,flags,objetivo_bytes,lado=LADO_REJILLA):
	F=objetivo_bytes;E=planos;C=verts;B=caras;entero=C,B,E,flags;K=coste_colision(C,B,lado)
	if F is _A or K<=F:return entero,{_W:len(B),_T:K,_m:_B}
	G,H=32,len(B);A,D=_A,_A
	for M in range(9):
		I=(G+H)//2;J=decimar_colision(C,B,E,flags,I);L=coste_colision(J[0],J[1],lado)
		if L<=F:A,D=J,L;G=I
		else:H=I
		if H-G<=16:break
	if A is _A:A=decimar_colision(C,B,E,flags,32);D=coste_colision(A[0],A[1],lado);return A,{_W:len(A[1]),_T:D,_m:_E}
	return A,{_W:len(A[1]),_T:D,_m:_B}
def fusionar(piezas,tope_verts=256,celda=6e2):
	G=celda;H={}
	for I in sorted(piezas):
		C={}
		for p in piezas[I]:
			A=caja(p[_C])
			if A is _A:continue
			J=int((A[0][0]+A[1][0])*.5//G);K=int((A[0][2]+A[1][2])*.5//G);C.setdefault((p[_F],p.get(_L,0),bool(p.get(_P)),p.get(_h,-1),J,K),[]).append(p)
		D=[]
		for clave in sorted(C):
			B,E=_A,0
			for p in C[clave]:
				F=len({B[:3]for A in p[_C]for B in A})
				if B is _A or E+F>tope_verts:B=dict(p,tris=list(p[_C]),origen=list(p.get(_S)or()));D.append(B);E=F
				else:B[_C].extend(p[_C]);B[_S].extend(p.get(_S)or());E+=F
		if D:H[I]=D
	return H
RANURAS_DIRECTAS=1,2,9,10,11,12,13,14,16,17,18
RANURAS_MARCADAS=6,7,8
MARCA_JUEGO={_G:2,_I:3}
SEPARACION=19.8
def _perpendicular(a,b):
	B,C=b[0]-a[0],b[2]-a[2];A=math.hypot(B,C)
	if A<1e-06:return _H,_D
	return-C/A,B/A
def repartir_spawns(md_destino,md_origen):
	G=md_destino;from.import mapd as H;origen=H.spawns(md_origen);destino=H.spawns(G)
	if not origen or not destino:return G
	if len(origen)>=len(destino):
		F=[A[_Q]for A in origen];D=G
		for(E,K)in enumerate(destino):p=F[E]if E<len(F)else F[-1];P=F[1]if E<1 else F[0];D=H.set_spawn(D,K[_A6],p,P)
		return D
	A=origen[0][_Q];B=origen[1][_Q]if len(origen)>1 else[-A[0],A[1],-A[2]];L=SEPARACION
	if len(destino)>=2:M,N=destino[0][_Q],destino[1][_Q];L=math.hypot(M[0]-N[0],M[2]-N[2])or SEPARACION
	I,J=_perpendicular(A,B);C=L*.5;O=[(A[0]+I*C,A[1],A[2]+J*C),(A[0]-I*C,A[1],A[2]-J*C),(B[0]+I*C,B[1],B[2]+J*C),(B[0]-I*C,B[1],B[2]-J*C),tuple(A),tuple(B)];Q=[B,B,A,A,B,A];D=G
	for(E,K)in enumerate(destino):
		if E>=len(O):break
		D=H.set_spawn(D,K[_A6],O[E],Q[E])
	return D
def portar_mapd(md_destino,md_origen,destino=_G,escenario=_A,spawns=_B,agua=_B,omitir=_A):
	I=escenario;G=md_destino;E=md_origen;from.import mapd as C
	if not(C.valid(G)and C.valid(E)):return G
	H=bytearray(G);J={A[_n]:A for A in C.entries(E)};K={A[_n]:A for A in C.entries(G)};L=[];saltar=set(omitir or())
	for F in RANURAS_DIRECTAS+RANURAS_MARCADAS:
		if F in saltar:continue
		A,B=J.get(F),K.get(F)
		if not A or not B or A[_J]<=0 or B[_J]<=0:continue
		if A[_R]!=B[_R]:continue
		H[B[_J]:B[_J]+B[_R]]=E[A[_J]:A[_J]+A[_R]]
		if F in RANURAS_MARCADAS:struct.pack_into('<i',H,B[_J],MARCA_JUEGO.get(destino,2))
		L.append(F)
	A,B=J.get(0),K.get(0)
	if A and B and A[_J]>0 and B[_J]>0 and A[_R]==B[_R]and A[_R]>4:H[B[_J]+4:B[_J]+B[_R]]=E[A[_J]+4:A[_J]+A[_R]];L.append(0)
	D=bytes(H)
	if agua:D=C.set_height(D,C.height(E))
	if I is not _A:D=C.set_scenario(D,int(I))
	if spawns:D=repartir_spawns(D,E)
	return D
VEL_TTT=96.00452/65536.*9.
VEL_MINIMA=10
def _paso_uv(v,escala):
	A=int(round(v*escala/VEL_TTT))
	if A and abs(A)<VEL_MINIMA:A=VEL_MINIMA if A>0 else-VEL_MINIMA
	return max(-128,min(127,A))
def _tira_a_tris(crudo,colores):
	B=[]
	for A in range(0,len(crudo)-2,3):
		C=tuple((float(crudo[A][0]),float(crudo[A][1]),float(crudo[A][2]),float(crudo[A][4]),float(crudo[A][5]),colores[A])for A in(A,A+1,A+2))
		if len({p[:3]for p in C})==3:B.append(C)
	return B
def orientar(tris):
	if not tris:return tris
	import collections as M;clave=[tuple(tuple(round(A,3)for A in A[:3])for A in A)for A in tris];J=M.defaultdict(list)
	for(B,C)in enumerate(clave):
		for E in range(3):A,D=C[E],C[(E+1)%3];J[frozenset((A,D))].append((B,A,D))
	giro=[_A]*len(tris);K=list(tris)
	for G in range(len(tris)):
		if giro[G]is not _A:continue
		giro[G]=_E;H=[G];I=[G]
		while H:
			B=H.pop();C=clave[B]
			for E in range(3):
				A,D=C[E],C[(E+1)%3]
				if giro[B]:A,D=D,A
				for(F,N,O)in J[frozenset((A,D))]:
					if F==B or giro[F]is not _A:continue
					giro[F]=(N,O)==(A,D);H.append(F);I.append(F)
		L=_D
		for B in I:
			A=[A[:3]for A in tris[B]]
			if giro[B]:A=[A[0],A[2],A[1]]
			Q=(A[1][1]-A[0][1])*(A[2][2]-A[0][2])-(A[1][2]-A[0][2])*(A[2][1]-A[0][1]);P=(A[1][2]-A[0][2])*(A[2][0]-A[0][0])-(A[1][0]-A[0][0])*(A[2][2]-A[0][2]);L+=P
		if L>_D:
			for B in I:giro[B]=not giro[B]
	for(B,C)in enumerate(tris):
		if giro[B]:K[B]=C[0],C[2],C[1]
	return K
def capas_agua(m_origen,escala_vel=_H):
	F=escala_vel;from.BT3 import agua_BT3 as C;D=C.parse(m_origen);B={};G=[]
	for A in D.superficies:
		clave=A.tex,round(A.vel_u,6),round(A.vel_v,6),A.relieve
		if clave not in B:B[clave]=[];G.append(clave)
		crudo=C.vertices(D,A)
		if len(crudo)<3:continue
		E=[color_a_ttt((float(A[0]),float(A[1]),float(A[2]),float(A[3])))for A in crudo[:,8:12]]
		if clave[3]:E=[A&61440|2184 for A in E]
		B[clave].extend(orientar(_tira_a_tris(crudo,E)))
	H=[]
	for clave in G:
		tris=B.get(clave)
		if not tris:continue
		I=bma7.anim_word(_paso_uv(clave[1],F),_paso_uv(clave[2],F));H.append({_C:tris,_F:clave[0],_L:I})
	return H,C.imagenes(D)
def separar_capas(capas,paso=_H,quitar=_E):
	D={};E=[]
	for A in capas:
		C=caja(A[_C]);clave=_A if C is _A else tuple(round(A,0)for A in tuple(C[0])+tuple(C[1]));B=D.get(clave,0);D[clave]=B+1
		if B and quitar:continue
		if B and paso:F=-float(paso)*B;A=dict(A,tris=[tuple((A[0],A[1]+F,A[2],A[3],A[4],A[5])for A in A)for A in A[_C]])
		E.append(A)
	return E
def _rejilla_llana(tris,celda):
	A=celda;E=[]
	for B in tris:
		if _horizontal(B)<HORIZ_CALCO:continue
		C=B[0][0],B[1][0],B[2][0];D=B[0][2],B[1][2],B[2][2];G=round(sum(A[1]for A in B)/3./PASO_Y)*PASO_Y
		if max(C)-min(C)>A*100 or max(D)-min(D)>A*100:F=[(int(sum(C)/3.//A),int(sum(D)/3.//A))]
		else:F=[(B,C)for B in range(int(min(C)//A),int(max(C)//A)+1)for C in range(int(min(D)//A),int(max(D)//A)+1)]
		for(H,I)in F:E.append((H,I,G))
	return E
def _extension(c):
	B=_D
	for A in c[_C]:C,D=A[0][0],A[0][2];B+=abs((A[1][0]-C)*(A[2][2]-D)-(A[2][0]-C)*(A[1][2]-D))
	return B*.5
def despegar_agua(capas,paso=_A,celda=_A,piezas=_A,grupos=_A):
	G=grupos;E=celda;C=paso;B=capas
	if C is _A:C=HUECO_CALCO
	if E is _A:E=CELDA_CALCO
	if G is _A:G=GRUPOS_CALCO
	H={}
	if piezas:
		I=[C[1]for A in B for B in A[_C]for C in B]
		if I:
			L,M=min(I)-4.*C,max(I)+4.*C
			for N in G:
				for p in piezas.get(N,()):
					O=[A for A in p[_C]if L<=sum(A[1]for A in A)/3.<=M]
					for F in _rejilla_llana(O,E):H[F]=_D
	J=[_A]*len(B);A=_D
	for F in sorted(range(len(B)),key=lambda i:-_extension(B[i])):
		D=B[F];K=_rejilla_llana(D[_C],E)
		for S in range(VUELTAS_AGUA):
			if not any((B,C,round((D-A)/PASO_Y)*PASO_Y)in H for(B,C,D)in K):break
			A+=C
		if A:D=dict(D,tris=[tuple((B[0],B[1]-A,B[2],B[3],B[4],B[5])for B in B)for B in D[_C]])
		for(P,Q,R)in K:H[P,Q,round((R-A)/PASO_Y)*PASO_Y]=A
		J[F]=D
	return J
def quitar_dobles(capas,criterio=_r,tol=2):
	E=capas;B={};J=[]
	for(A,C)in enumerate(E):
		for(D,F)in enumerate(C[_C]):
			clave=tuple(sorted(tuple(round(A,tol)for A in A[:3])for A in F));alfa=min(int(A[5])>>12&15 for A in F);G=B.get(clave)
			if G is _A:B[clave]=A,D,alfa;J.append(clave)
			elif criterio==_r and alfa>G[2]:B[clave]=A,D,alfa
	H={}
	for(A,D,K)in B.values():H.setdefault(A,set()).add(D)
	I=[]
	for(A,C)in enumerate(E):
		tris=[C for(B,C)in enumerate(C[_C])if B in H.get(A,())]
		if tris:I.append(dict(C,tris=tris))
	return I
def anadir_agua(piezas,capas,base_tex,tope=_A):
	if tope is _A:tope=malla.TOPE_VERTICES[_G]
	B=piezas.setdefault(GRUPO_ANIM,[])
	for A in capas:
		for C in malla.partir(A[_C],tope):B.append({_C:C,_F:base_tex+int(A[_F]),_L:A[_L]})
	return piezas
def textura_lluvia():
	from.import partpreset as B;A=B.imagen(PRESET_LLUVIA)
	if A is _A:return
	return{_V:A.convert(_M),_N:A.size[0],_O:A.size[1],_U:B.colores(PRESET_LLUVIA),_P:_B,_X:[]}
DISPERSION_PLANA=2e2
RADIO_MAR=125e2
REPETICIONES_MAR=9e1
ANIM_MAR=4096,15
def mar_plano(altura,tex,radio=RADIO_MAR,repeticiones=REPETICIONES_MAR,color=63624):
	A=float(radio);B=float(repeticiones)*.5;C=(-A,-A,-B,-B),(A,-A,B,-B),(A,A,B,B),(-A,A,-B,B)
	def D(e):return e[0],float(altura),e[1],e[2],e[3],color
	tris=[tuple(D(A)for A in(C[0],C[1],C[2])),tuple(D(A)for A in(C[0],C[2],C[3]))];return[{_C:tris,_F:int(tex),_L:A}for A in ANIM_MAR]
def _escalar_alfa(word,f):A=int(word);B=max(0,min(15,int(round((A>>12&15)*f))));return A&4095|B<<12
def agua_es_plana(capas,tope=DISPERSION_PLANA):
	import numpy as A;B=A.array([C[1]for A in capas for B in A[_C]for C in B])
	if not len(B):return _B,_D
	C,D,E=A.percentile(B,[5,50,95]);return bool(E-C<=tope),float(D)
def agua_en_juego(capas,radio):
	if not radio or radio<=_D:return _B
	B=float(radio)*float(radio)
	for A in capas:
		for C in A[_C]:
			if any(A[0]*A[0]+A[2]*A[2]<=B for A in C):return _B
	return _E
def anadir_lluvia(datos):
	L='f18';K='f10';J='f00';I='clut_bytes';H='pix_bytes';A=datos;from.import lluvia as D
	if not D.disponible():return A,_E
	E=D.paquete()
	if not E or not E.get(_v):return A,_E
	B=D.fusionar(E);F=bma7.parse(A);mapa={}
	for(M,C)in enumerate(E.get('textures',[])):
		G=builder.same_texture(F,C,C[H],C[I])
		if G is _A:A,G=builder.add_texture(F,C,C[H],C[I]);F=bma7.parse(A)
		mapa[M]=G
	A,N=builder.add_parts(F,[{_g:B[_g],_F:mapa.get(B[_F],0),J:B[J],K:B[K],L:B[L],_L:B[_L]}],D.GRUPO);return A,_B
GRUPOS_ORIGEN=0,1,2,4,5,6
ENTRADA_AGUA=12
def _kb(v):return int(v)*1024 if v else _A
def ejecutar(m_origen,pck_origen,m_destino,md_destino,ajustes,avisar=_A,pck_destino=_A):
	AA='recortar_colision';A9='malla_kb';l=avisar;k=m_destino;C=m_origen;B=pck_origen;A=dict(ajustes or{});m=[]
	def E(txt,n):
		m.append(txt)
		if l:l(txt,n)
	E(_tr(_AH),5);a=porte_grupos(C);escalas={}
	if A.get('escalar_cielo',_B)and GRUPO_FONDO in a:escalas[GRUPO_FONDO]=factor_rango([A for p in a[GRUPO_FONDO]for A in p[_C]])
	AB,mapa_tex=catalogo(C,_I);AC=tuple(A for A in GRUPOS_ORIGEN if A in a and A!=6);piezas,N=convertir(C,_I,_G,escalas=escalas,grupos_incluidos=AC,mapa_tex=mapa_tex,fondo=_A3 if A.get('fondo_opaco',_B)else _A)
	if B is not _A and C.ex:
		AD=claves_rotas(C,B.entries[1].data)
		for n in list(piezas):piezas[n]=[p for p in piezas[n]if not set(map(tuple,p.get(_S)or()))&AD]
	limpiar(piezas)
	if A.get(_c)and B is not _A:marcar_destructibles(piezas,C,B.entries[1].data,A.get(_Z))
	b=0;hueco=PASO_Y*max(1,int(A.get('hueco_calcos',2)))
	if A.get(_p,_B):E(_tr(_AI),18);piezas,b=despegar_calcos(piezas,hueco=hueco)
	if A.get(_A7,_B):piezas=fusionar(piezas,int(A.get(_A8,640)),11e2)
	H=[dict(A)for A in AB];c=_A;U=_A
	if A.get(_A9,_B):
		U=capas_nubes(B,velocidad=A.get('velocidad_nubes',VEL_NUBES_TTT),repeticiones=A.get('repeticiones_nubes',REP_NUBES),margen=float(A.get('margen_nubes',MARGEN_NUBES)))
		if U and U[_j]:E(_tr('convirtiendo el domo de nubes'),20);F=U[_j][0];J=paleta_de_imagen(F,16)is not _A;H.append({_V:F,_N:F.size[0],_O:F.size[1],_U:16 if J else 256,_b:J,_P:_B,_X:[]});anadir_nubes(piezas,U,len(H)-1)
	AE=len(H);D=[]
	if A.get(_w,_B)and B is not _A:
		d=B.entries[ENTRADA_AGUA]if len(B.entries)>ENTRADA_AGUA else _A
		if d is not _A and d.size:
			E(_tr('convirtiendo el agua'),25);D,L=capas_agua(d.data,float(A.get('velocidad_agua',4e1)));e,X={},[]
			for(f,F)in enumerate(L):
				if F is not _A:e[f]=len(X);X.append(F)
			if len(X)!=len(L):
				D=[dict(A,tex=e[A[_F]])for A in D if A[_F]in e];L=X
				if not D:N.append(_tr('el agua del origen no trae texturas válidas: no viaja'))
			g=A.get('modo_agua',_A5);o=-1;J,p=agua_es_plana(D);AF=float(C.limits[0])if C.limits else _D;q=agua_en_juego(D,AF)
			if g=='auto'and J and not q:N.append(_tr('el agua del origen no llega a la zona de combate: se porta su malla en vez de cubrir el mapa de mar'))
			if g=='planos'or g=='auto'and J and q:
				c=p;r=max(range(len(L)),key=lambda i:L[i].size[0]*L[i].size[1])if L else 0;o=r;limite=float(A.get('radio_orilla',12e2));s=[]
				for t in D:
					V=caja(t[_C])
					if V and max(abs(V[0][0]),abs(V[1][0]),abs(V[0][2]),abs(V[1][2]))<=limite:s.append(t)
				D=s+mar_plano(p,r,float(A.get('radio_mar',RADIO_MAR)));N.append(_tr('el agua es una lámina plana: el mar lejano se sustituye por dos planos con desplazamiento cruzado'))
			u=float(A.get('opacidad_agua',100))/1e2
			if u<.999:D=[dict(A,tris=[tuple(A[:5]+(_escalar_alfa(A[5],u),)for A in A)for A in A[_C]])for A in D]
			if A.get('quitar_dobles'):D=quitar_dobles(D,_r,int(A.get('tolerancia',2)))
			if A.get('separar_capas'):D=separar_capas(D,_H)
			if A.get(_p,_B):D=despegar_agua(D,hueco,piezas=piezas)
			for(f,F)in enumerate(L):v=F.convert(_M);J=paleta_de_imagen(v,16)is not _A;H.append({_V:v,_N:F.size[0],_O:F.size[1],_U:16 if J else 256,_b:J,_P:f==o,_X:[]})
			anadir_agua(piezas,D,AE)
	if D and c is _A:0
	M=_A;w=0
	if A.get(_e)and B is not _A:
		Y=capas_objetos(B,B.entries[1].data,int(A.get('frame_objetos',FRAME_OBJETOS)),bool(A.get('escalonar_objetos',_B)))
		if Y:
			E(_tr('congelando los objetos animados'),30);M=min(int(A.get('grupo_objetos',GRUPO_OBJETOS)),len(k.groups)-1);AG=len(H)
			for F in Y[_j]:J=paleta_de_imagen(F,16)is not _A;H.append({_V:F,_N:F.size[0],_O:F.size[1],_U:16 if J else 256,_b:J,_P:_E,_X:[]})
			anadir_objetos(piezas,Y,AG,M,destructibles=A.get(_Z)if A.get(_c)else[]);w=Y[_AJ]
			if A.get(_A7,_B)and piezas.get(M):AH=fusionar({M:piezas[M]},int(A.get(_A8,640)),11e2);piezas[M]=AH.get(M,piezas[M])
	AI=A.get('reducir_tex_anim',_B)
	for AJ in piezas.get(GRUPO_ANIM,()):
		S=int(AJ.get(_F,0))
		if not 0<=S<len(H):continue
		H[S][_P]=_B
		if AI:H[S][_U]=16;H[S][_b]=paleta_de_imagen(H[S][_V],16)is not _A;H[S]['tope']=TOPE_TEX_ANIM
	O=_A
	if C.limits:O=float(C.limits[0])or _A
	x=0
	if A.get('podar',_B)and O:E(_tr('quitando el decorado lejano'),38);piezas,x,AS=podar(piezas,O,float(A.get('poda_tam',PODA_TAM)))
	if A.get(A9):E(_tr('reduciendo la malla'),40);piezas,AT=decimar(piezas,_kb(A[A9]),radio=O if A.get('prioridad_centro',_B)else _A)
	if A.get(_p,_B):piezas,AK=despegar_calcos(piezas,hueco=hueco);b+=AK
	E(_tr(_AK),55);AL,AM=plan_texturas(H,presupuesto=_kb(A.get('tex_kb')),division=int(A.get('division',2)),bajar_paleta=A.get('bajar_paleta',_B));AN=codificar(AL,m=C,fmt=_I);E(_tr(_AL),70);G=sembrar(k,_G,piezas,texturas_nuevas=AN);y=A.get(_u,_S);h=0;z=0;Z=[];A0=set()
	if B is not _A and C.ex:
		Z=catalogo_destructibles(C,B.entries[1].data,piezas)
		if A.get(_c):W=A.get(_Z);A0={A[_K]for A in Z if W is _A or A[_K]in set(W)}
	A1=set(range(len(C.ex)))-A0
	if y=='aereo':E(_tr('creando el suelo de rescate'),85);G=solo_aereo(G);h=32
	elif y==_S:
		E(_tr(_AM),85);P,K,Q,R=colision_origen(C,_I);A2=float(A.get(_AN,MARGEN_RECORTE))
		if A.get(AA,_B)and O:P,K,Q,R=recortar_colision(P,K,Q,R,O,A2)
		tope=int(A.get(_W,0))
		if tope and tope<len(K):P,K,Q,R=decimar_colision(P,K,Q,R,tope)
		if A1 and A.get('colision_estaticos',_B):
			i=colision_estatica(C,A1,int(A.get('caras_estaticos',CARAS_ESTATICO)),O if A.get(AA,_B)else _A,A2)
			if i[1]:z=len(i[1]);P,K,Q,R=unir_colision((P,K,Q,R),i)
		G=sembrar_colision(G,P,K,Q,R,lado=int(A.get('lado',LADO_REJILLA)));h=len(K)
	else:G=_compactar(G)
	if A.get('lluvia')and _banco(B,ENTRADA_TORMENTA):E(_tr('añadiendo la lluvia'),90);G,AU=anadir_lluvia(G)
	if A.get('limites',_B):G=portar_limites(G,C)
	I=md_destino;extra={}
	if A.get('mapd',_B)and I is not _A and B is not _A:E(_tr('portando los ajustes del mapa'),92);I=portar_mapd(I,B.entries[1].data,_G,spawns=A.get('spawns',_B),omitir=(16,)if A.get('agua_del_donante')else())
	if A.get(_AA,_B)and B is not _A:E(_tr('portando los efectos'),95);extra,I,AO=portar_particulas(B,I,A,B.entries[1].data);N=list(N)+list(AO)
	if I is not _A:from.import mapd as AP;I=AP.set_agua_activa(I,c is not _A or bool(extra.get(ENTRADA_SALPICADURA)))
	A3=0
	if A.get(_x,_B)and B is not _A:
		j=portar_camaras(B)
		if j:E(_tr('portando las cámaras'),96);extra.update(j);A3=len(j)
	A4=0;A5=0
	if A.get(_c)and I is not _A and Z:
		E(_tr(_AO),97);T={}
		if A.get(_AP,_B):
			T,AQ=colision_destructibles(C,B.entries[1].data,_G,int(A.get(_AB,CARAS_DESTRUCT)));W=A.get(_Z)
			if W is not _A:T={A:B for(A,B)in T.items()if A in set(W)}
			A5=sum(len(B[_C])for A in T.values()for B in A)
			if T and not AQ[_AC]:N.append(_tr('el mapa de origen no dice a qué objeto pertenece cada colisión: se repartió por posición'))
		A6=estados_origen(C,mapa_tex,A.get(_Z))
		if A.get(_p,_B):marcar_hueco(A6,piezas,hueco)
		reales=_A
		if A.get('trozos_reales'):reales=trozos_origen(C,mapa_tex,A.get(_Z))
		G,I,A4=portar_destructibles(G,I,Z,A.get(_Z),int(A.get('trozos_destruct',TROZOS_DESTRUCT)),colisiones=T,reducir=float(A.get('reducir_trozos',REDUCIR_TROZOS))/1e2,reales=reales,estados=A6,cadena=cadena_destructibles(B.entries[1].data))
	if A.get('barrera',_B):
		A7=portar_barrera(B,pck_destino,_G)
		if A7:extra[ENTRADA_BARRERA]=A7
	A8=bma7.parse(G);AR={'entradas':extra,_T:len(G),_Y:len(A8.parts),_k:len(A8.textures),_W:h,_AQ:len(D),'avisos':N,_e:w,'podadas':x,_c:A4,_AB:A5,_AR:z,_x:A3,'calcos':b,_AS:AM[_T],'pasos':m};return G,I,AR
def porte_grupos(m):return leer(m,_I)
ENTRADAS_SIN_TTT={_A9:(5,6),_e:(8,9),_AA:(10,),_w:(12,),_AD:(13,),_AE:(17,)}
VACIAR_BT3=_A9,_e,_AA,_w,_AD,_AE
def vaciar_receptor_bt3(pck,quitar=VACIAR_BT3):
	A=pck;B={}
	if A is _A:return B
	for clave in quitar:
		for C in ENTRADAS_SIN_TTT.get(clave,()):
			if C<len(A.entries)and A.entries[C].size:B[C]=b''
	return B
MEDIDAS_BT3={(32,32,16),(64,64,16),(64,64,256),(128,128,16),(128,128,256),(256,128,16),(256,128,256),(256,256,16),(256,256,256),(512,128,256),(512,256,256),(1024,256,256)}
LADO_MIN_BT3=32
def _ajustar_bt3(img,w,h,col):
	lado=max(LADO_MIN_BT3,w,h)
	if(w,h,col)in MEDIDAS_BT3 and w>=LADO_MIN_BT3 and h>=LADO_MIN_BT3:return img,w,h
	return img.resize((lado,lado)),lado,lado
def texturas_bt3(m_origen):
	from.BT3 import ctex_BT3 as E;J,mapa=catalogo(m_origen,_G);B,F,G=[],0,0
	for A in J:
		H=int(A[_U]);I,C,D=_ajustar_bt3(A[_V],A[_N],A[_O],H)
		if(C,D)!=(A[_N],A[_O]):F+=1
		try:B.append(E.nueva(C,D,H,I))
		except Exception:B.append(E.nueva(C,D,256,I));G+=1
	return B,mapa,G,F
def ejecutar_inverso(m_origen,pck_origen,m_destino,md_destino,ajustes,avisar=_A,pck_destino=_A):
	f='vaciar_bt3';S=avisar;R=m_destino;J=pck_origen;B=m_origen;from.import mapd as K;from.BT3 import bma3_BT3 as M,compactor3_BT3 as g;A=dict(ajustes or{});T=[]
	def G(txt,n):
		T.append(txt)
		if S:S(txt,n)
	L=[];N,mapa_tex=_A,_A
	if A.get('texturas_origen',_B):
		G(_tr(_AK),8);N,mapa_tex,U,V=texturas_bt3(B)
		if V:L.append(_tr('{0} texturas se estiraron a cuadradas porque su medida no aparece en ningún mapa de BT3').format(V))
		if U:L.append(_tr('{0} texturas pasaron a 256 colores porque su medida no admite 16 en la PS2').format(U))
	else:h=max(1,len(R.textures));mapa_tex={A:A%h for A in range(len(B.textures))}
	G(_tr(_AH),20);tope=int(A.get(_A8)or TOPE_PARTE_BT3);piezas,i=convertir(B,_G,_I,grupos_incluidos=tuple(A.get('grupos_ttt')or GRUPOS_TTT),mapa_grupos=MAPA_GRUPOS_BT3,mapa_tex=mapa_tex,fondo=_A,tope=tope);L+=list(i)
	if A.get(_c)and B.ex:
		j=claves_destructibles(B,A.get(_Z))
		for W in list(piezas):piezas[W]=[p for p in piezas[W]if not set(map(tuple,p.get(_S)or()))&j]
	limpiar(piezas)
	if A.get(_A7,_B):piezas=fusionar(piezas,tope,11e2)
	X=0
	if A.get(_p,_B):G(_tr(_AI),45);piezas,X=despegar_calcos(piezas,hueco=float(A.get('hueco_calcos_bt3',HUECO_BT3)),por_grupo=_B)
	G(_tr(_AL),55);D=sembrar_bt3(R,piezas,prof_octree=A.get('prof_octree'),centrar_octree=bool(A.get('centrar_octree',_B)),cenir_octree=bool(A.get('cenir_octree',_E)));Y=0
	if A.get(_u,_S)!='ninguna':
		from.import collision as k;G(_tr(_AM),70);radio=_A
		if B.limits and len(B.limits)>=1:radio=float(B.limits[0])or _A
		F,E,H,I=colision_origen(B,_G,destino=_I)
		if A.get('recortar_colision_bt3',_E)and radio:F,E,H,I=recortar_colision(F,E,H,I,radio,float(A.get(_AN,MARGEN_RECORTE)))
		if k.mesh_reach(F,E)>ALCANCE_COLISION_BT3:F,E,H,I=recortar_colision(F,E,H,I,ALCANCE_COLISION_BT3,_D)
		tope=int(A.get(_W)or 0)
		if tope and tope<len(E):F,E,H,I=decimar_colision(F,E,H,I,tope)
		D=sembrar_colision_bt3(D,F,E,H,I);Y=len(E)
	if A.get('limites',_B)and B.limits:D=M.set_limits(D,B.limits[:3])
	G(_tr('compactando el mapa'),85);D=g.compact(M.parse(D),tex=N);C=md_destino;O=vaciar_receptor_bt3(pck_destino,A.get(f,VACIAR_BT3))
	if A.get('barrera',_B):
		Z=portar_barrera(J,pck_destino,_I)
		if Z:O[ENTRADA_BARRERA]=Z
	a=0
	if A.get(_x,_B):
		P=portar_camaras(J)
		if P:O.update(P);a=len(P)
	b=0;c=_A
	if C is not _A and K.valid(C):
		Q=K.objects(C)
		if Q:c=list(Q[0]['head'])
		for l in reversed(Q):C=K.remove_object(C,l[_n])
		if A.get('mapd',_B):C,b=portar_mapd_bt3(C,pck_origen_mapd(J),spawns=bool(A.get('spawns',_B)))
		if _w in(A.get(f)or VACIAR_BT3):C=K.set_agua_activa(C,_E)
	d=0
	if A.get(_c)and B.ex:G(_tr(_AO),97);D,C,d=portar_destructibles_bt3(D,C,B,A.get(_Z),mapa_tex,bool(A.get(_AP,_B)),c,pck_origen_mapd(J),A.get('claves_trozo',CLAVES_TROZO_BT3),A.get('duracion_trozos',DURACION_TROZO_BT3))
	e=M.parse(D);m={'entradas':O,_T:len(D),_Y:len(e.parts),_k:len(e.textures),_W:Y,_AQ:0,'avisos':L,_e:0,'podadas':0,_c:d,_AB:0,_AR:0,_x:a,'mapd':b,'calcos':X,_AS:sum(len(A['pix'])+len(A['clut'])for A in N or()),'pasos':T};return D,C,m
def resumen(m_origen,pck_origen,m_destino,md_destino,ajustes,tope):A=pck_origen;B,F,C=ejecutar(m_origen,A,m_destino,md_destino,ajustes);D=sum(A.size for A in(A.entries if A else[])if _E);E=len(B)+int(D);C['porcentaje']=1e2*E/float(tope);return B,C
ENTRADA_PART=10
ENTRADA_TORMENTA=13
ENTRADA_SALPICADURA=17
MEDIDA_RAYOS=32,32
VEL_RAYOS=1.11,.1,.4
TAM_RAYOS=2e1
MEDIDA_SALPICADURA=16,16
FLAG_RAYOS=1
def _banco(pck,indice):
	C=indice;A=pck
	if A is _A or len(A.entries)<=C:return
	B=A.entries[C]
	if not B.size:return
	from.BT3 import ctex_BT3 as D
	try:G=D.parse(B.data,0)
	except Exception:return
	E=[]
	for H in G:
		F,I=D.decode(B.data,H,sangrar=_E)
		if F is not _A:E.append(F.convert(_M))
	return E or _A
PRESET_TORMENTA='Rayos'
PRESET_SALPICADURA='Salpicadura'
PRESET_LLUVIA='Lluvia'
def _aplicar_preset(nombre,variante=0):
	E=variante;A=nombre;from.import atex as F,partpreset as B;p=B.preset(A);D=B.imagen(A,E)
	if p is _A or D is _A:return
	G=B.colores(A,E);H={ENTRADA_PART:F.build(D.size[0],D.size[1],G,D,0)};C=B.sistema(A)
	if C:H[C['entrada']]=F.blank(*C['medida'],G,0,C.get(_i,0))
	return H,C,B.valores(A,E,_G)
def portar_particulas(pck_origen,md,ajustes=_A,md_origen=_A):
	N='count';M='vel';K=md_origen;I=pck_origen;A=md;from.import atex,mapd as B;D=dict(ajustes or{});F={};L=[];ambiente=_banco(I,ENTRADA_PART);O=_banco(I,ENTRADA_TORMENTA);P=_banco(I,ENTRADA_SALPICADURA);G=_A
	if O and D.get(_AD,_B):
		E=_aplicar_preset(PRESET_TORMENTA,int(D.get('variante_rayos',0)))
		if E:
			H,Q,C=E;F.update(H);G=PRESET_TORMENTA
			if A is not _A:A=B.set_particles(A,C[M],C[_R],_B,C[N])
	elif ambiente:J=ambiente[0];F[ENTRADA_PART]=atex.build(J.size[0],J.size[1],int(D.get('colores_particula',16)),J,0);G='ambiente'
	R=K is _A or bool(B.ambient_flags(K)&B.SPLASH_BIT)
	if P and R and D.get(_AE,_B):
		E=_aplicar_preset(PRESET_SALPICADURA,int(D.get('variante_salpicadura',0)))
		if E:
			H,Q,C=E
			if G:H.pop(ENTRADA_PART,_A);L.append(_tr('la salpicadura comparte la entrada 10 con otro efecto y no se pudo poner su textura'))
			F.update(H)
			if A is not _A:
				A=B.set_ambient_bit(A,B.SPLASH_VETO,_E);A=B.set_ambient_bit(A,B.SPLASH_BIT,_B)
				if not G:A=B.set_particles(A,C[M],C[_R],_B,C[N])
	return F,A,L
ENTRADA_NUBES_TEX=5
ENTRADA_NUBES=6
VEL_NUBES_TTT=10
MARGEN_NUBES=.8
TOPE_TEX_ANIM=128
REP_NUBES=4.
def capas_nubes(pck_origen,escala=_A,velocidad=_A,repeticiones=_A,margen=MARGEN_NUBES):
	E=pck_origen;B=escala;import numpy as F;from.BT3 import ctex_BT3 as J,dbes_BT3 as C
	if E is _A or len(E.entries)<=ENTRADA_NUBES:return
	G=E.entries[ENTRADA_NUBES];tex=E.entries[ENTRADA_NUBES_TEX]
	if not G.size or not tex.size or not C.valid(G.data):return
	D=C.parse(G.data)
	if not len(D.faces)or not len(D.verts):return
	H=F.asarray(D.verts,dtype=F.float64)
	if B is _A:N=[max(abs(H[:,A].min()),abs(H[:,A].max()))for A in range(3)];B=min(_H,min(RANGO_TTT[A]*MARGEN*float(margen)/max(N[A],1e-06)for A in range(3)))
	K=float(repeticiones or _H);tris=[]
	for O in F.asarray(D.faces)[:,:3]:
		I=[]
		for P in O:A=H[P];I.append((A[0]*B,A[1]*B,A[2]*B,(float(A[8])-.5)*K+.5,(float(A[9])-.5)*K+.5,color_a_ttt((A[4],A[5],A[6],A[7]))))
		if len({p[:3]for p in I})==3:tris.append(tuple(I))
	if not tris:return
	if velocidad is _A:velocidad=VEL_NUBES_TTT
	Q=C.grados(C.preambulo(D,C.DIRECCION));R=max(-128,min(127,int(velocidad or 0)));S=bma7.anim_word(R,0);L=[]
	for T in J.parse(tex.data,0):
		M,U=J.decode(tex.data,T,sangrar=_E)
		if M is not _A:L.append(M.convert(_M))
	return{_C:tris,_L:S,'escala':B,_j:L,'velocidad':int(velocidad),'grados':Q}
def anadir_nubes(piezas,nube,tex_index,tope=_A):
	if tope is _A:tope=malla.TOPE_VERTICES[_G]
	A=piezas.setdefault(GRUPO_ANIM,[])
	for B in malla.partir(nube[_C],tope):A.append({_C:B,_F:int(tex_index),_L:nube[_L]})
	return piezas
ENTRADA_OBJETOS=8
GRUPO_OBJETOS=2
FRAME_OBJETOS=0
def _instancias_objetos(md_origen):
	A=md_origen;from.import mapd as B
	if A is _A or not B.valid(A):return[]
	return[A for A in B.objects(A)if A.get(_y,0)>=1]
def _plantilla(obj):
	A=obj;from.BT3 import epck_BT3 as B
	try:return{_q:B.capas_esqueleto(A),'huesos':B.esqueleto(A),'canales':B.animacion(A),_j:B.imagenes(A)}
	except Exception:return
def capas_objetos(pck_origen,md_origen,frame=FRAME_OBJETOS,escalonar=_B):
	S='datos';K=pck_origen;import numpy as T;from.BT3 import epck_BT3 as F
	if K is _A or len(K.entries)<=ENTRADA_OBJETOS:return
	L=K.entries[ENTRADA_OBJETOS]
	if not L.size or not F.valido(L.data):return
	M=F.objetos(L.data);H=_instancias_objetos(md_origen)
	if not M or not H:return
	U=[_plantilla(A)for A in M];I,V={},{}
	for B in H:I[int(B[_y])]=I.get(int(B[_y]),0)+1
	N,W,O=[],{},[]
	for B in H:
		C=int(B[_y])-1;base=U[C]if 0<=C<len(U)else _A
		if base is _A or not base[_q]:continue
		P=base['huesos'];X=V.get(C,0);V[C]=X+1;Q=int(frame)
		if escalonar and I.get(C+1,1)>1:Y=max(1,int(F.duracion(M[C])));Q=(Q+X*Y//I[C+1])%Y
		Z,f=F.pose(_A,Q,base['canales'],P)if P else(_A,_A);g,h,i=B[_Q];j,k,l=float(g),-float(h),float(i);a=-math.radians(float(B.get('giro',_D)or _D));b,c=math.cos(a),math.sin(a)
		for G in base[_q]:
			d=G.get(_V)
			if d is _A or not len(G[S]):continue
			R=d.convert(_M);clave=R.size,R.tobytes();J=W.get(clave)
			if J is _A:J=len(N);W[clave]=J;N.append(R)
			D=F.deformar(G,P,Z,f)if Z is not _A else G[S][:,0:3];D=T.asarray(D,dtype=T.float64);m=D[:,0]*b-D[:,2]*c+j;n=D[:,1]+k;o=D[:,0]*c+D[:,2]*b+l;E=G[S];tris=[]
			for A in range(0,len(E)-2,3):
				e=tuple((float(m[A+B]),float(n[A+B]),float(o[A+B]),float(E[A+B][3]),float(E[A+B][4]),color_a_ttt((float(E[A+B][5])*OPACO_BT3,float(E[A+B][6])*OPACO_BT3,float(E[A+B][7])*OPACO_BT3,float(E[A+B][8])*OPACO_BT3)))for B in range(3))
				if len({p[:3]for p in e})==3:tris.append(e)
			if tris:O.append({_C:tris,_F:J,_K:int(B.get(_K,-1))})
	if not O:return
	return{_q:O,_j:N,_AJ:len(H)}
def anadir_objetos(piezas,objetos,base_tex,grupo=GRUPO_OBJETOS,tope=_A,destructibles=_A):
	if tope is _A:tope=malla.TOPE_VERTICES[_G]
	C=_A if destructibles is _A else set(destructibles);E=piezas.setdefault(int(grupo),[])
	for A in objetos[_q]:
		B=int(A.get(_K,-1));D=B if B>=0 and(C is _A or B in C)else _A
		for F in malla.partir(A[_C],tope):
			p={_C:F,_F:base_tex+int(A[_F]),_L:0,_P:_B}
			if D is not _A:p[_h]=D
			E.append(p)
	return piezas
PASO_Y=_H/displaylist.POS_DIV[1]
HUECO_CALCO=2.*PASO_Y
CELDA_CALCO=24.
TOPE_CALCO=6.
HORIZ_CALCO=.7
FRACCION_CALCO=.6
FRACCION_COSTURA=.5
GRUPOS_CALCO=1,2,3,4,5
def _horizontal(t):A,B,C=t[0][:3];D,E,F=t[1][0]-A,t[1][1]-B,t[1][2]-C;G,H,I=t[2][0]-A,t[2][1]-B,t[2][2]-C;J=F*G-D*I;K=math.sqrt((E*I-F*H)**2+J**2+(D*H-E*G)**2);return _D if K<1e-09 else abs(J)/K
def _altura_en(t,px,pz):
	F,K,G=t[0][:3];H,L,I=t[1][:3];A,M,B=t[2][:3];C=(I-B)*(F-A)+(A-H)*(G-B)
	if abs(C)<1e-09:return
	D=((I-B)*(px-A)+(A-H)*(pz-B))/C;E=((B-G)*(px-A)+(F-A)*(pz-B))/C;J=_H-D-E
	if min(D,E,J)<-.002:return
	return D*K+E*L+J*M
def despegar_calcos(piezas,hueco=HUECO_CALCO,celda=CELDA_CALCO,tope=TOPE_CALCO,grupos=GRUPOS_CALCO,vueltas=3,por_grupo=_E):
	A=0
	for C in range(max(1,int(vueltas))):
		piezas,B=_despegar_una(piezas,hueco,celda,tope,grupos,por_grupo);A+=B
		if not B:break
	return piezas,A
def _componentes(tris):
	A={}
	def D(x):
		while A[x]!=x:A[x]=A[A[x]];x=A[x]
		return x
	E=[]
	for I in tris:
		B=[(round(A[0],3),round(A[1],3),round(A[2],3))for A in I];E.append(B)
		for C in B:A.setdefault(C,C)
		for C in B[1:]:
			F,G=D(B[0]),D(C)
			if F!=G:A[G]=F
	H={}
	for(J,B)in enumerate(E):H.setdefault(D(B[0]),[]).append(J)
	return list(H.values())
def _despegar_una(piezas,hueco,celda,tope,grupos,por_grupo=_E):
	X=grupos;G=celda;P,K,Y={},{},0
	for D in sorted(A for A in piezas if X is _A or A in X):
		for(E,p)in enumerate(piezas[D]):
			for(L,I)in enumerate(_componentes(p[_C])):P[D,E,L]=Y;Y+=1;K[D,E,L]=I
	Z,Q={},[]
	for(clave,I)in K.items():
		tris=piezas[clave[0]][clave[1]][_C]
		for H in I:
			A=tris[H]
			if _horizontal(A)<HORIZ_CALCO:continue
			Q.append((clave,A));M=A[0][0],A[1][0],A[2][0];N=A[0][2],A[1][2],A[2][2]
			if max(M)-min(M)>tope*100 or max(N)-min(N)>tope*100:continue
			for k in range(int(min(M)//G),int(max(M)//G)+1):
				for l in range(int(min(N)//G),int(max(N)//G)+1):Z.setdefault((k,l),[]).append((clave,A))
	B,R,S={},{},{}
	for(C,q)in Q:S[C]=S.get(C,0)+1
	for(C,A)in Q:
		a=(A[0][0]+A[1][0]+A[2][0])/3.;b=(A[0][2]+A[1][2]+A[2][2])/3.;m=(A[0][1]+A[1][1]+A[2][1])/3.
		for(c,n)in Z.get((int(a//G),int(b//G)),()):
			if c==C:continue
			d=_altura_en(n,a,b)
			if d is _A:continue
			O=d-m
			if not-hueco<O<hueco:continue
			if abs(O)<.0001:
				if P[C]<P[c]:continue
			elif O<0:continue
			e=min(hueco-O,tope)
			if e>B.get(C,_D):B[C]=e
			R[C]=R.get(C,0)+1;break
	B={A:B for(A,B)in B.items()if R.get(A,0)>=max(1,int(S[A]*FRACCION_CALCO))};f,T={},{}
	for(clave,I)in K.items():
		tris=piezas[clave[0]][clave[1]][_C];g=set()
		for H in I:
			for U in tris[H]:pos=round(U[0],3),round(U[1],3),round(U[2],3);g.add(pos);f.setdefault((pos,clave[0]if por_grupo else 0),set()).add(clave)
		T[clave]=g
	V,h={},{}
	for(r,W)in f.items():
		if len(W)<2:continue
		i=[A for A in W if A in B];J=[A for A in W if A not in B]
		if not i or not J:continue
		for F in i:
			h.setdefault(F,set()).update(J)
			for j in J:V[F,j]=V.get((F,j),0)+1
	for(F,J)in h.items():
		if all(V[F,A]<FRACCION_COSTURA*min(len(T[F]),len(T[A]))for A in J):B.pop(F,_A)
	if not B:return piezas,0
	for((D,E,L),o)in B.items():
		tris=list(piezas[D][E][_C])
		for H in K[D,E,L]:tris[H]=tuple((A[0],A[1]-o,A[2],A[3],A[4],A[5])for A in tris[H])
		piezas[D][E]=dict(piezas[D][E],tris=tris)
	return piezas,len(B)
ENTRADAS_CAMARA=2,3,4
def portar_camaras(pck_origen,escala=_H,entradas=ENTRADAS_CAMARA):
	F=escala;E=pck_origen;from.import cman as G;A={}
	if E is _A:return A
	for B in entradas:
		if B>=len(E.entries):continue
		C=E.entries[B]
		if C.size<G.HEAD or bytes(C.data[:3])!=b'CMA':continue
		if abs(float(F)-_H)<1e-09:A[B]=bytes(C.data);continue
		D=G.parse(bytes(C.data),'')
		if D is _A:continue
		for H in range(3):
			D.default[H]*=float(F)
			for I in D.channels.get(H,()):I.value*=float(F)
		A[B]=G.build(D)
	return A
TROZOS_DESTRUCT=4
FRAGS_DESTRUCT=5
def destructibles_origen(m_origen,md_origen,fmt=_I):from.import destructibles;return destructibles.collect(m_origen,md_origen)
def claves_rotas(m_origen,md_origen=_A):
	A=set()
	for C in destructibles_origen(m_origen,md_origen):
		for B in C.states:
			if B.slot!=0:A.update(tuple(A)for A in B.keys)
	return A
def _claves_estado(d,papeles=()):
	B=papeles;claves=[]
	for A in d.states:
		if A.slot==0 or B and A.role in B:claves.extend(A.keys)
	if not claves and d.states:claves=list(d.states[0].keys)
	return claves
def _mapa_partes(piezas):
	A={}
	for B in sorted(piezas):
		for(C,p)in enumerate(piezas[B]):
			for D in p.get(_S)or():A.setdefault(tuple(D),set()).add((B,C))
	return A
def marcar_destructibles(piezas,m_origen,md_origen,elegidos=_A):
	C=elegidos;D=_A if C is _A else set(C);A={}
	for B in destructibles_origen(m_origen,md_origen):
		if D is not _A and B.index not in D:continue
		for F in _claves_estado(B):A[tuple(F)]=B.index
	for G in piezas:
		for p in piezas[G]:
			for E in p.get(_S)or():
				if tuple(E)in A:p[_h]=A[tuple(E)];break
	return piezas
def catalogo_destructibles(m_origen,md_origen,piezas):
	mapa=_mapa_partes(piezas);B={}
	for C in sorted(piezas):
		for(E,p)in enumerate(piezas[C]):
			if p.get(_h)is not _A:B.setdefault(int(p[_h]),set()).add((C,E))
	D=[]
	for A in destructibles_origen(m_origen,md_origen):
		destino=set(B.get(A.index,()))
		for F in _claves_estado(A):destino|=mapa.get(tuple(F),set())
		if not destino:continue
		tris=sum(len(piezas[A][B][_C])for(A,B)in destino);D.append({_K:A.index,'claves':sorted(destino),'centro':A.center,'radio':A.radius,_f:tris,_Y:len(destino),'fragmentos':len(A.fragments),'duracion':int(A.duration)})
	return D
CARAS_DESTRUCT=0
REDUCIR_TROZOS=40
MARGEN_SUBMALLA=4e1
LEJOS_SUBMALLA=3e2
def submallas_origen(m,destino=_G,mapear=_E):
	C=[]
	for D in m.sp2:
		for A in D.submeshes:
			if not A.mesh or not A.mesh.faces:continue
			tris,E=[],[]
			for B in A.mesh.faces:tris.append(tuple(tuple(float(A)for A in A.mesh.vertices[B][:3])for B in B.idx));E.append(mapear_bandera(B.flag,destino)if mapear else int(B.flag))
			C.append({'zona':D.index,_i:int(A.flag),_K:int(A.ex_ref),_C:tris,_a:E})
	return C
def _volumenes_ex(m,md_origen=_A):
	from.import destructibles;C={}
	for A in destructibles.collect(m,md_origen):
		tris=[]
		for(D,E)in A.state_keys:
			if 0<=D<len(m.groups)and 0<=E<len(m.groups[D].parts):tris.extend(malla.leer_parte(m,_I,m.groups[D].parts[E])or[])
		B=caja(tris)if tris else _A
		if B is not _A:C[A.index]=B[0][0],B[0][2],B[1][0],B[1][2]
		elif A.radius>0:F,H,G=A.center;C[A.index]=F-A.radius,G-A.radius,F+A.radius,G+A.radius
	return C
def _ex_por_posicion(bloque,volumenes):
	F=volumenes;A=caja(bloque[_C])
	if A is _A or not F:return
	G=(A[0][0]+A[1][0])*.5;H=(A[0][2]+A[1][2])*.5;D,E=[],[]
	for(B,(I,J,K,L))in F.items():
		M=max(I-G,_D,G-K);N=max(J-H,_D,H-L);C=math.hypot(M,N)
		if C<=MARGEN_SUBMALLA:D.append((max(_H,(K-I)*(L-J)),B))
		else:E.append((C,B))
	if D:return min(D)[1]
	if E:
		C,B=min(E)
		if C<=LEJOS_SUBMALLA:return B
def _asignar_submallas(bloques,volumenes,n_ex):
	B=bloques;refs={A[_K]for A in B};C=all(0<=A<n_ex for A in refs)and(len(refs)>1 or n_ex<=1);D={}
	for A in B:
		E=A[_K]if C else _ex_por_posicion(A,volumenes)
		if E is _A:continue
		D.setdefault(int(E),[]).append(A)
	return D,C
def _reducir_colision(tris,marcas,objetivo):
	from.import collision as C;B,A,origen=C.weld(tris,indices=_B);A,E,origen=C.filter_faces(B,A,_A,AREA_MIN_DESTRUCT,orient=_E,origen=origen);D=[marcas[A]for A in origen]
	if not A or len(A)<=objetivo:return[tuple(B[A]for A in A)for A in A],D
	F,G,I,H=decimar_colision(B,A,E,D,objetivo);return[tuple(F[A]for A in A)for A in G],H
AREA_MIN_DESTRUCT=.25
def colision_destructibles(m,md_origen=_A,destino=_G,caras=CARAS_DESTRUCT):
	J='caras_origen';G=caras;C=submallas_origen(m,destino);A={'submallas':len(C),_e:0,_W:0,J:0,_AC:_B}
	if not C:return{},A
	mapa,K=_asignar_submallas(C,_volumenes_ex(m,md_origen),len(m.ex));A[_AC]=K;D={}
	for(L,M)in mapa.items():
		H={}
		for E in M:I=H.setdefault(int(E[_i]),([],[]));I[0].extend(E[_C]);I[1].extend(E[_a])
		F=[]
		for(N,(tris,B))in sorted(H.items()):
			A[J]+=len(tris);tris,B=_reducir_colision(tris,B,G)if G else(tris,B)
			if not tris:continue
			A[_W]+=len(tris);F.append({_i:N,_C:tris,_a:B})
		if F:D[int(L)]=F
	A[_e]=len(D);return D,A
def trozos_origen(m_origen,mapa_tex,elegidos=_A):
	F=elegidos;A=m_origen;from.import destructibles as I;G={}
	for C in I.collect(A,_A):
		if F is not _A and C.index not in set(F):continue
		D=[]
		for B in C.fragments:
			tris=[]
			for(E,H)in B.keys:
				if not(0<=E<len(A.groups)and 0<=H<len(A.groups[E].parts)):continue
				p=A.groups[E].parts[H];tex=int(mapa_tex.get(p.tex_index,0))
				for J in malla.leer_parte(A,_I,p):tris.append((tex,tuple((A[0],A[1],A[2],A[3],A[4],_convertir_color(A[5],_G))for A in J)))
			pos=_D,_D,_D
			if B.rel is not _A and B.rel.keys:pos=tuple(float(A)for A in B.rel.keys[0].pos)
			if tris:D.append({_Q:pos,_C:tris})
		if D:G[C.index]=D
	return G
def estados_origen(m_origen,mapa_tex,elegidos=_A):
	F=elegidos;A=m_origen;from.import destructibles as I;G={}
	for C in I.collect(A,_A):
		if F is not _A and C.index not in set(F):continue
		D=[]
		for B in C.states:
			if B.slot==0:continue
			tris=[]
			for(E,H)in B.keys:
				if not(0<=E<len(A.groups)and 0<=H<len(A.groups[E].parts)):continue
				p=A.groups[E].parts[H];tex=int(mapa_tex.get(p.tex_index,0))
				for J in malla.leer_parte(A,_I,p):tris.append((tex,tuple((A[0],A[1],A[2],A[3],A[4],_convertir_color(A[5],_G))for A in J)))
			if tris:K=collections.Counter(A for(A,B)in B.keys);D.append({_o:int(B.slot),_t:int(B.kind),_d:K.most_common(1)[0][0],_C:tris})
		if D:G[C.index]=D
	return G
def _lote_partes(datos,bloques):
	from.import builder as D;E=bma7.parse(datos);A=D.plan_from(E)
	for B in bloques:
		F,G=B[_z];C=int(B.get(_d,2))
		if not 0<=C<len(A):C=2
		for p in B[_Y]:A[C].append({'src':_A,_g:p[_g],_F:p[_F],'node':F,_z:(F,G),_s:_A,'nuevo':_B})
	return D.build(E,A)
def _partes_de(tris,hueco=_D):
	B={}
	for(tex,A)in tris:
		if hueco:A=tuple((A[0],A[1]-hueco,A[2],A[3],A[4],A[5])for A in A)
		B.setdefault(tex,[]).append(A)
	return[{_g:malla.geometria(_G,A),_F:tex}for(tex,A)in sorted(B.items())]
def marcar_hueco(estados,piezas,hueco,grupos=_A,celda=_A):
	H=grupos;B=celda
	if H is _A:H=GRUPOS_CALCO
	if B is _A:B=CELDA_CALCO
	I,J={},[]
	for S in H:
		for p in piezas.get(S,()):
			for A in p[_C]:
				if _horizontal(A)<HORIZ_CALCO:continue
				C=A[0][0],A[1][0],A[2][0];D=A[0][2],A[1][2],A[2][2]
				if max(C)-min(C)>B*100 or max(D)-min(D)>B*100:J.append(A);continue
				for K in range(int(min(C)//B),int(max(C)//B)+1):
					for L in range(int(min(D)//B),int(max(D)//B)+1):I.setdefault((K,L),[]).append(A)
	T=2.*hueco;U=2*max(1,int(round(hueco/PASO_Y)))+2
	for V in(estados or{}).values():
		for M in V:
			O,P=[],[]
			for(W,A)in M[_C]:
				if _horizontal(A)<HORIZ_CALCO:continue
				Q=(A[0][0]+A[1][0]+A[2][0])/3.;R=(A[0][2]+A[1][2]+A[2][2])/3.;N=(A[0][1]+A[1][1]+A[2][1])/3.
				for X in list(I.get((int(Q//B),int(R//B)),()))+J:
					G=_altura_en(X,Q,R)
					if G is _A or abs(G-N)>=T:continue
					(O if G>=N else P).append((N,G))
			F=_D
			for Y in range(U):
				F=PASO_Y*Y
				if all(round((A-F)/PASO_Y)<round(B/PASO_Y)for(A,B)in O)and all(round((A-F)/PASO_Y)!=round(B/PASO_Y)for(A,B)in P):break
			M['hueco']=F
			for(W,A)in M[_C]:
				if _horizontal(A)<HORIZ_CALCO:continue
				E=tuple((A[0],A[1]-F,A[2])+tuple(A[3:])for A in A);C=E[0][0],E[1][0],E[2][0];D=E[0][2],E[1][2],E[2][2]
				if max(C)-min(C)>B*100 or max(D)-min(D)>B*100:J.append(E);continue
				for K in range(int(min(C)//B),int(max(C)//B)+1):
					for L in range(int(min(D)//B),int(max(D)//B)+1):I.setdefault((K,L),[]).append(E)
	return estados
def _meter_piezas(datos,trozos,estados,reducir=_D):
	A=datos;from.import destruct_build as C,builder as M;B=bma7.parse(A,load_vertices=_E);N=next((A for A in range(len(B.groups))if M.node_for(B,A)==C.NODO_FRAGMENTOS),6);E,H=[],[]
	for(F,J)in enumerate(trozos or()):
		destino,O=C._sub_de(B,frag=F)
		if destino is _A:continue
		tris=J[_C]
		if reducir>_D:tris=C._reducir_malla(tris,int(len(tris)*(_H-min(.9,reducir))))
		E.append({_z:destino,_d:N,_Y:_partes_de(tris)});H.append((F,J[_Q]))
	I=[A for(A,B)in enumerate(B.ex[-1].slots)if B>0 and A>0]
	for D in estados or():
		K=int(D[_o])if int(D[_o])in I else I.pop(0)if I else _A
		if K is _A:continue
		destino,O=C._sub_de(B,slot=K)
		if destino is _A:continue
		E.append({_z:destino,_d:int(D.get(_d,2)),_Y:_partes_de(D[_C],float(D.get('hueco',_D)))})
	if not E:return A
	A=_lote_partes(A,E)
	if not H:return A
	B=bma7.parse(A,load_vertices=_E);P={A.offset:A for A in B.rel}
	for(F,pos)in H:
		Q,L=C._sub_de(B,frag=F);G=P.get(L.rel_ptr)if L is not _A else _A
		if G is _A or G.n_keys!=1:continue
		A=destructibles.set_track(A,G,[(tuple(pos),G.keys[0].time)],0)
	return A
def _esferas_trozos(datos):
	B=datos;A=bma7.parse(B)
	if not A.ex:return B
	D=bytearray(B);E={p.record_off:p for p in A.parts};G={A.offset:A for B in A.sp1 for A in B.subs}
	for H in[B for A in A.ex for B in list(A.refs)+list(A.slots)]:
		C=G.get(H)
		if C is _A:continue
		F=geometry.sphere_of([E[A]for A in C.refs if A in E])
		if F:struct.pack_into('<4f',D,C.offset+12,*F)
	return bytes(D)
def portar_destructibles(datos,md,catalogo,elegidos=_A,trozos=TROZOS_DESTRUCT,avisar=_A,colisiones=_A,reducir=_D,reales=_A,estados=_A,cadena=_A):
	K=avisar;J=elegidos;B=md;A=datos;from.import destruct_build as L;M={};F=[A for A in catalogo if J is _A or A[_K]in set(J)]
	if not F:return A,B,0
	G=0
	for(O,C)in enumerate(F):
		D=bma7.parse(A);claves=[(A,B)for(A,B)in C['claves']if 0<=A<len(D.groups)and B<len(D.groups[A].parts)]
		if not claves:continue
		E=(reales or{}).get(C[_K]);H=(estados or{}).get(C[_K])
		try:
			N=tuple(sorted({0}|{int(A[_o])for A in H or()}))
			if E:A,I=L.create(D,_A,claves,B,trozos=0,colision=(colisiones or{}).get(C[_K]),reducir=reducir,frags=len(E),slots=N)
			else:A,I=L.create(D,_A,claves,B,trozos=trozos,colision=(colisiones or{}).get(C[_K]),reducir=reducir,slots=N)
			if E or H:A=_meter_piezas(A,E,H,reducir)
		except Exception:continue
		if I is not _A:B=I;P=bma7.parse(A,load_vertices=_E);M[C[_K]]=len(P.ex)-1
		G+=1
		if K:K((O+1)/float(len(F)))
	B=_escribir_cadena(B,cadena or{},M)
	if G:
		if reales or estados:A=_esferas_trozos(A)
		A=_compactar(A)
	return A,B,G
