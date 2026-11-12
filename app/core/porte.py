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
def color_a_ttt(c):r,g,b,a=c;alfa=max(0,min(15,int(round(float(a)*15./OPACO_BT3))));return alfa<<12|_nib(b)<<8|_nib(g)<<4|_nib(r)
def color_a_bt3(word):w=int(word);return float(w&15)*16.,float(w>>4&15)*16.,float(w>>8&15)*16.,float(w>>12&15)*OPACO_BT3/15.
def _convertir_color(c,fmt_destino):
	if fmt_destino==_I:return color_a_bt3(c)if not isinstance(c,tuple)else tuple(c)
	return c if not isinstance(c,tuple)else color_a_ttt(c)
def caja(tris):
	A=[1e30]*3;B=[-1e30]*3
	for t in tris:
		for v in t:
			for i in range(3):
				if v[i]<A[i]:A[i]=v[i]
				if v[i]>B[i]:B[i]=v[i]
	if A[0]>B[0]:return
	return A,B
def factor_rango(tris,rango=RANGO_TTT):
	A=caja(tris)
	if A is _A:return _H
	C,D=A;f=_H
	for i in range(3):
		B=max(abs(C[i]),abs(D[i]))
		if B>1e-06:f=min(f,rango[i]*MARGEN/B)
	return min(_H,f)
def escalar(tris,f):
	if abs(f-_H)<1e-09:return tris
	return[tuple((v[0]*f,v[1]*f,v[2]*f,v[3],v[4],v[5])for v in t)for t in tris]
def opaca(tris):
	for t in tris:
		for v in t:
			A=v[5]
			if isinstance(A,tuple):
				if A[3]<OPACO_BT3-.5:return _E
			elif int(A)>>12&15<15:return _E
	return _B
def forzar_opaco(tris):
	def A(c):
		if isinstance(c,tuple):return c[0],c[1],c[2],OPACO_BT3
		return int(c)&4095|61440
	return[tuple(v[:5]+(A(v[5]),)for v in t)for t in tris]
def con_alfa(tris,fmt):
	for t in tris:
		for v in t:
			A=v[5]
			if isinstance(A,tuple):
				if A[3]<OPACO_BT3-.5:return _B
			elif int(A)>>12&15<15:return _B
	return _E
def leer(m,fmt):
	B={}
	for g in m.groups:
		A=[]
		for p in g.parts:
			tris=malla.leer_parte(m,fmt,p)
			if not tris:continue
			A.append({_C:tris,_F:p.tex_index,_a:getattr(p,_a,0),_L:getattr(p,_L,0)or 0,'clave':(g.index,len(A)),_d:g.index,_A0:p.index})
		if A:B[g.index]=A
	return B
def analisis(m,fmt,fmt_destino=_G):
	C=leer(m,fmt);F=RANGO_TTT;D=[]
	for E in sorted(C):piezas=C[E];A=[t for p in piezas for t in p[_C]];B=caja(A);G=sum(len(set(v[:3]for t in p[_C]for v in t))for p in piezas);f=factor_rango(A,F)if fmt_destino==_G else _H;D.append({_d:E,_Y:len(piezas),_f:len(A),_A1:G,'lo':B[0]if B else _A,'hi':B[1]if B else _A,_A2:f,'alfa':con_alfa(A,fmt),_k:sorted({p[_F]for p in piezas})})
	return D
def convertir(m,fmt,fmt_destino=_G,escalas=_A,grupos_incluidos=_A,mapa_grupos=_A,mapa_tex=_A,tope=_A,fondo=_A3,grupo_fondo=GRUPO_FONDO):
	B=fmt_destino
	if tope is _A:tope=malla.TOPE_VERTICES[B]
	origen=leer(m,fmt);C={};F=[];H=RANGO_TTT
	for A in sorted(origen):
		if grupos_incluidos is not _A and A not in grupos_incluidos:continue
		destino=A if mapa_grupos is _A else mapa_grupos.get(A,A);f=_H if escalas is _A else float(escalas.get(A,_H))
		for p in origen[A]:
			D=destino;tris=escalar(p[_C],f)if f!=_H else p[_C]
			if fondo and A==grupo_fondo and not opaca(tris):
				if fondo==_r:tris=forzar_opaco(tris)
				elif fondo==_A3:continue
				else:D=int(fondo)
			tris=[tuple((v[0],v[1],v[2],v[3],v[4],_convertir_color(v[5],B))for v in t)for t in tris]
			if B==_G:
				E=caja(tris)
				if E and any(max(abs(E[0][i]),abs(E[1][i]))>H[i]for i in range(3)):F.append(_tr('una parte del grupo {0} se sale del rango del juego y sus vértices quedarán recortados').format(A))
			tex=p[_F]if mapa_tex is _A else mapa_tex.get(p[_F],0)
			for I in malla.partir(tris,tope):C.setdefault(D,[]).append({_C:I,_F:int(tex),_L:0,_S:[(A,p.get(_A0,-1))],_s:0 if D!=destino else 1})
	for(A,G)in C.items():
		G.sort(key=lambda p:p[_s])
		for p in G:del p[_s]
	return C,sorted(set(F))
def fondo_informe(m,fmt,grupo=GRUPO_FONDO):
	C=grupo;A=[]
	if C>=len(m.groups):return A
	for(i,p)in enumerate(m.groups[C].parts):
		tris=malla.leer_parte(m,fmt,p)
		if not tris:continue
		D=len({v[:3]for t in tris for v in t});B=caja(tris);E=max(abs(B[0][1]),abs(B[1][1]))if B else _D;A.append({_A0:i,_F:p.tex_index,_A1:D,_f:len(tris),'opaca':opaca(tris),'alcance':E})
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
	P='refs0';O='rel';N='off';M='nuevo_off';I=vaciar;H='refs';from.BT3 import bma3_BT3 as Q,destruct_BT3 as A;J=A.PROF_OCTREE if prof_octree is _A else int(prof_octree);E=[[]for A in m.groups]if I else A.plan_grupos(m)
	for F in sorted(piezas):
		if not 0<=F<len(E):raise ValueError(_tr(_AF).format(F))
		for p in piezas[F]:R=malla.geometria(_I,p[_C],ext=ext,invertir=invertir);A.anadir(E,F,int(p[_F]),R,flags=0)
	S,U=A.escribir_grupos(m,E);K=[p[M]for g in E for s in g for p in s[_Y]if p.get(M)is not _A];b=Q.parse(S)
	if not I:
		C=A.plano(b)
		for B in K:
			p=b.part_by_offset(B)
			if p is _A:continue
			D=A.nodo_escenario(p.group)
			if not C[D]:C[D].append({N:_A,_t:1,O:0,H:[],P:frozenset()})
			C[D][A._mas_cercano(b,D,p)][H].append(B)
		return A.escribir(b,C,octree=_B,prof_octree=J,centrar=centrar_octree,cenir=cenir_octree)
	C=[[]for A in b.sp1];L={}
	for B in K:
		p=b.part_by_offset(B)
		if p is _A:continue
		L.setdefault(A.nodo_escenario(p.group),[]).append(B)
	k=max(1,int(por_sub))
	for(D,T)in L.items():
		G=[]
		for B in T:e=geometry.sphere_of([b.part_by_offset(B)]);G.append(((e[1],e[3])if e else(_D,_D),B))
		G.sort(key=lambda x:(round(x[0][0]/3e2),round(x[0][1]/3e2)))
		for i in range(0,len(G),k):C[D].append({N:_A,_t:1,O:0,H:[A for(B,A)in G[i:i+k]],P:frozenset()})
	return A.escribir(b,C,ex_plan=[],octree=_B,prof_octree=J,centrar=centrar_octree,cenir=cenir_octree)
def coste(piezas):
	A=tris=0
	for C in piezas.values():
		for p in C:tris+=len(p[_C]);A+=len(set(v[:3]+(v[3],v[4],v[5])for t in p[_C]for v in t))
	B=sum(len(f)for f in piezas.values());return{_Y:B,_f:tris,_A1:A,_T:A*12+B*112}
def imagen(m,fmt,tex):
	if fmt==_I:from.BT3 import ctex_BT3 as B;A,err=B.decode(m.data,tex)
	else:A,err=textures.decode(m.data,tex)
	if A is _A:raise ValueError(_tr('no se pudo leer la textura {0}: {1}').format(tex.index,err))
	return A.convert(_M)
def peso_textura(w,h,colores):A=colores;return(w*h//2 if A<=16 else w*h)+A*4
def medida(w,h,colores,division,tope=_A):
	C=MIN_ANCHO.get(16 if colores<=16 else 256,16);A=max(C,1<<max(0,max(1,w//division).bit_length()-1));B=max(MIN_ALTO,1<<max(0,max(1,h//division).bit_length()-1));A,B=min(w,A),min(h,B)
	if tope:
		while max(A,B)>tope and A>C and B>MIN_ALTO:A,B=max(C,A//2),max(MIN_ALTO,B//2)
	return A,B
def colores_reales(m,fmt,tex):
	import numpy as np
	if fmt==_I:from.BT3 import ctex_BT3 as B;A,C=B.decode(m.data,tex,sangrar=_E)
	else:A,C=textures.decode(m.data,tex)
	if A is _A:return
	a=np.asarray(A.convert(_M)).reshape(-1,4);return len(np.unique(a,axis=0))
def paleta_para(n_reales,declarada):
	B=n_reales;A=declarada
	if B is _A:return A
	for C in PALETAS:
		if B<=C:return min(C,A)
	return A
def catalogo(m,fmt):
	C=[];D={};mapa={}
	for t in m.textures:
		A=imagen(m,fmt,t);clave=A.size,A.tobytes();B=D.get(clave)
		if B is _A:B=len(C);D[clave]=B;E=16 if t.n_colors<=16 else 256;C.append({_V:A,_N:A.size[0],_O:A.size[1],_U:paleta_para(colores_reales(m,fmt,t),E),_X:[]})
		C[B][_X].append(t.index);mapa[t.index]=B
	return C,mapa
def _coste_plan(cat,division,paleta):
	total=0
	for(i,t)in enumerate(cat):A=paleta[i];w,B=medida(t[_N],t[_O],A,division[i]);total+=peso_textura(w,B,A)
	return total
def _divisor(cat,i,div):return 1 if cat[i].get(_P)else div
def plan_texturas(cat,presupuesto=_A,division=DIVISION,division_max=DIVISION_MAX,bajar_paleta=_B):
	A=cat;B=[1 if t.get(_P)else division for t in A];C=[t[_U]for t in A];F=0
	if presupuesto is not _A:
		while _coste_plan(A,B,C)>presupuesto:
			G=sorted(range(len(A)),key=lambda i:-peso_textura(*medida(A[i][_N],A[i][_O],C[i],B[i]),C[i]));D=_E
			for i in G:
				if A[i].get(_P):continue
				w,E=medida(A[i][_N],A[i][_O],C[i],B[i])
				if B[i]<division_max and medida(A[i][_N],A[i][_O],C[i],B[i]*2)!=(w,E):B[i]*=2;D=_B;break
			if D:continue
			if bajar_paleta:
				for i in G:
					if C[i]>16:C[i]=16;F+=1;D=_B;break
			if not D:break
	H=[]
	for(i,t)in enumerate(A):w,E=medida(t[_N],t[_O],C[i],B[i],t.get('tope'));H.append({_N:w,_O:E,_U:C[i],'division':B[i],_S:(t[_N],t[_O]),_A4:t[_U],_V:t[_V],_b:t.get(_b,_E),_P:t.get(_P,_E),_X:t[_X]})
	return H,{_T:_coste_plan(A,B,C),'paletas':F,'divisiones':sorted(set(B))}
def _reducir(img,medida):import numpy as np;from PIL import Image as A;a=np.asarray(img.convert(_M),dtype=np.float32);B=a[:,:,3:4]/255.;pre=np.concatenate([a[:,:,:3]*B,a[:,:,3:4]],2);r=np.asarray(A.fromarray(pre.astype(_l),_M).resize(medida,A.LANCZOS),dtype=np.float32);C=np.clip(r[:,:,3:4]/255.,.001,_A);out=np.concatenate([np.clip(r[:,:,:3]/C,0,255),r[:,:,3:4]],2);return A.fromarray(out.astype(_l),_M)
def paleta_de_imagen(img,n):
	import numpy as np
	if img is _A:return
	a=np.asarray(img.convert(_M)).reshape(-1,4);A,B=np.unique(a,axis=0,return_counts=_B)
	if len(A)>n:return
	return A[np.argsort(-B)].astype(np.float32)
def paleta_nativa(m,fmt,index,n):
	if m is _A:return
	tex=m.textures[index]
	if fmt==_I:from.BT3 import ctex_BT3 as B;A,C=B.decode(m.data,tex,sangrar=_E)
	else:A,C=textures.decode(m.data,tex)
	return paleta_de_imagen(A,n)
def _con_paleta(img,pal,n,bpp,psp_alpha=_B,difuminar=_E):
	B=pal;import numpy as np;w,C=img.size;E=np.asarray(img.convert(_M),dtype=np.float32).reshape(-1,4);A=textures.asignar_difuso(E,B,w,C)if difuminar else textures._asignar(E,B);F=bytearray(n*4)
	for i in range(min(n,len(B))):
		r,g,b,a=(int(v)for v in B[i])
		if psp_alpha:a=min(128,(a*128+127)//255)
		F[i*4:i*4+4]=bytes((r,g,b,a))
	D=32 if bpp==4 else 16;A=A.reshape(C,w)
	if w%D or C%8:A=A.reshape(-1)
	else:A=A.reshape(C//8,8,w//D,D);A=A.transpose(0,2,1,3).reshape(-1)
	if bpp==4:A=A&15;G=(A[0::2]|A[1::2]<<4).astype(_l)
	else:G=(A%max(1,n)).astype(_l)
	return bytes(G.tobytes()),bytes(F)
def _error(img,pix,clut,w,h,bpp):
	import numpy as np;from..tools.tex_viewer import _render as C;A=C(pix,clut,w,h,_B,bpp)
	if A is _A:return float('inf')
	a=np.asarray(img,dtype=np.float32);b=np.asarray(A.convert(_M),dtype=np.float32);alfa=float(((a[:,:,3]-b[:,:,3])**2).mean());B=a[:,:,3]>=128
	if not B.any():return PESO_ALFA*alfa
	color=float(((a[:,:,:3]-b[:,:,:3])[B]**2).mean());return color+PESO_ALFA*alfa
def _paleta_de_clut(clut,n):import numpy as np;p=np.frombuffer(bytes(clut),dtype=np.uint8).reshape(-1,4)[:n];A=p.astype(np.float32).copy();A[:,3]=np.minimum(255.,A[:,3]*(255./128.));return A
def _degradado(img,n):
	import numpy as np;a=np.asarray(img.convert(_M)).reshape(-1,4)
	if len(a)>65536:a=a[::len(a)//65536+1]
	return len(np.unique(a,axis=0))>4*n
def _plano_sobre_gris(x):import numpy as np;from PIL import Image;a=np.asarray(x.convert(_M),dtype=np.float32);A=a[:,:,3:4]/255.;v=a[:,:,:3]*A+128.*(_H-A);return Image.fromarray(np.clip(v,0,255).astype(_l))
def _error_suave(img,pix,clut,w,h,bpp):
	import numpy as np;from PIL import ImageFilter as C;from..tools.tex_viewer import _render as D;A=D(pix,clut,w,h,_B,bpp)
	if A is _A:return float('inf')
	B=C.GaussianBlur(2.);a=np.asarray(_plano_sobre_gris(img).filter(B),dtype=np.float32);b=np.asarray(_plano_sobre_gris(A).filter(B),dtype=np.float32);return float(np.abs(a-b).mean())
def _vecino(img,medida):from PIL import Image;return img.convert(_M).resize(medida,Image.NEAREST)
def codificar(plan,m=_A,fmt=_A):
	G=[]
	for t in plan:
		w,C,A=t[_N],t[_O],t[_U];bpp=4 if A<=16 else 8;B=t[_V];H=paleta_de_imagen(B,A)if A>=t.get(_A4,A)else _A
		if B.size!=(w,C):N=t.get(_b)and H is not _A;B=_vecino(B,(w,C))if N else _reducir(B,(w,C))
		E,D=textures.encode(B,A,bpp,solo_visibles=_B);I=_B
		if A>=t.get(_A4,A):
			F=_A
			if m is not _A and t.get(_X):F=paleta_nativa(m,fmt,t[_X][0],A)
			if F is _A:F=H
			if F is not _A:
				J,K=_con_paleta(B,F,A,bpp)
				if _error(B,J,K,w,C,bpp)<_error(B,E,D,w,C,bpp):E,D=J,K;I=_E
		if not I and A<=16 and not t.get(_b)and _degradado(B,A):
			L,M=_con_paleta(B,_paleta_de_clut(D,A),A,bpp,difuminar=_B)
			if _error_suave(B,L,M,w,C,bpp)<_error_suave(B,E,D,w,C,bpp):E,D=L,M
		G.append({_N:w,_O:C,_U:A,'pix':E,'clut':D,'b2b':8 if A<=16 else 9,'b2c':256,'aux':[0,128,0,128]})
	return G
BYTES_VERTICE=13.2
BYTES_TIRA=3.6
BYTES_PARTE=264
def estimar(piezas):
	total=0
	for B in piezas.values():
		for p in B:C,A=malla.tiras(p[_C],malla.MAX_TIRA[_G]);n=sum(len(g)for g in A);total+=n*BYTES_VERTICE+len(A)*BYTES_TIRA+BYTES_PARTE
	return int(total)
def _diagonal(tris):
	A=caja(tris)
	if A is _A:return _D
	return math.sqrt(sum((A[1][i]-A[0][i])**2 for i in range(3)))
def _degenerada(tris):
	for t in tris:
		a,b,B=[v[:3]for v in t];A=[b[i]-a[i]for i in range(3)];w=[B[i]-a[i]for i in range(3)];n=A[1]*w[2]-A[2]*w[1],A[2]*w[0]-A[0]*w[2],A[0]*w[1]-A[1]*w[0]
		if sum(x*x for x in n)>1e-09:return _E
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
def _lejos(lo,hi,limite):dx=min(abs(lo[0]),abs(hi[0]))if lo[0]*hi[0]>0 else _D;A=min(abs(lo[2]),abs(hi[2]))if lo[2]*hi[2]>0 else _D;return math.hypot(dx,A)>limite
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
	for k in I:
		B=H[k]
		if any(_solapa_xz(B,v)for v in F):continue
		D.add(k)
	if not D:return piezas,0,0
	tris=0
	for A in list(piezas):
		K=[]
		for(C,p)in enumerate(piezas[A]):
			if(A,C)in D:tris+=len(p[_C]);continue
			K.append(p)
		piezas[A]=K
	return piezas,len(D),tris
def _pesos_centro(verts,radio):
	if not radio or radio<=_D:return
	r=float(radio);A=[]
	for v in verts:B=math.hypot(float(v[0]),float(v[2]))/r;A.append(_H+FUERZA_CENTRO*max(_D,_H-B)**2)
	return A
def _decimar_global(piezas,objetivo,fijos,radio=_A):
	from.import collision as N;J,C,B,origen,K={},[],[],[],[]
	for A in sorted(piezas):
		for(H,p)in enumerate(piezas[A]):
			if A in fijos or p.get(_P):continue
			for t in p[_C]:
				L=[]
				for v in t:
					clave=round(v[0],3),round(v[1],3),round(v[2],3);D=J.get(clave)
					if D is _A:D=len(C);J[clave]=D;C.append(clave)
					L.append(D)
				B.append(tuple(L));origen.append((A,H));K.append(t)
	if not B or objetivo>=len(B):return
	I={}
	for(a,b,E)in B:
		for e in((a,b),(b,E),(E,a)):k=min(e),max(e);I[k]=I.get(k,0)+1
	O={v for((i,A),n)in I.items()if n==1 for v in(i,A)};pos,P,Q=N.decimar(C,B,objetivo=objetivo,detalle=_B,fijos=O,pesos=_pesos_centro(C,radio));F={A:[p if A in fijos or p.get(_P)else dict(p,tris=[])for p in piezas[A]]for A in piezas}
	for(k,G)in P:
		if len(set(G))<3:continue
		t=K[k];M=tuple((pos[G[i]][0],pos[G[i]][1],pos[G[i]][2],t[i][3],t[i][4],t[i][5])for i in range(3));a,b,E=[v[:3]for v in M];n=_cruz([b[i]-a[i]for i in range(3)],[E[i]-a[i]for i in range(3)])
		if sum(x*x for x in n)<1e-12:continue
		A,H=origen[k];F[A][H][_C].append(M)
	for A in piezas:F[A]=[p for p in F[A]if p[_C]]
	return{B:A for(B,A)in F.items()if A}
def _cruz(a,b):return a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]
def _total_tris(piezas,fijos):return sum(len(p[_C])for(A,B)in piezas.items()if A not in fijos for p in B if not p.get(_P))
def decimar(piezas,objetivo_bytes,grupos_fijos=(GRUPO_FONDO,GRUPO_ANIM),radio=_A):
	J='antes';B=objetivo_bytes;fijos=set(grupos_fijos);actual=estimar(piezas)
	if B is _A or actual<=B:return piezas,{_A2:_D,_T:actual,J:actual,_f:_total_tris(piezas,fijos)}
	C=_total_tris(piezas,fijos);D,E=1,C;A,H=piezas,actual
	for K in range(8):
		F=(D+E)//2;G=_decimar_global(piezas,F,fijos,radio)
		if G is _A:break
		I=estimar(G)
		if I<=B:A,H=G,I;D=F
		else:E=F
		if E-D<=max(16,C//200):break
	return A,{_A2:_H-_total_tris(A,fijos)/max(1,C),_T:H,J:actual,_f:_total_tris(A,fijos)}
BYTES_CARA=116
RESERVA=14000
ORDEN_RECORTE=_u,_k,_A5
def reparto(tope,otras,malla_b,texturas_b,colision_b,estructura=RESERVA,minimos=_A,orden=ORDEN_RECORTE):
	F=estructura;E=otras;D=minimos;D=dict(D or{});A={_A5:int(malla_b),_k:int(texturas_b),_u:int(colision_b)};G=int(tope)-int(E)-int(F);B=sum(A.values())-G;H={}
	for k in orden:
		if B<=0:break
		margen=max(0,A[k]-int(D.get(k,0)));C=min(margen,B)
		if C:A[k]-=C;B-=C;H[k]=C
	return A,{'disponible':G,'falta':max(0,B),'recorte':H,'estructura':int(F),'otras':int(E)}
MASCARA_SUPERFICIE=255
def mapear_bandera(flag,destino=_G):return int(flag)
def portar_limites(datos,m_origen,escala=_H):
	A=datos;B=list(m_origen.limits or[])
	if len(B)<3:return A
	return bma7.set_limits(A,[v*float(escala)for v in B[:3]])
def colision_origen(m,fmt,destino=_G):from.import collision as A;B,C,D,flags=A.existing_mesh(m);return B,C,D,[mapear_bandera(f,destino)for f in flags]
def decimar_colision(verts,caras,planos,flags,objetivo):
	F=verts;A=caras;from.import collision as G
	if objetivo is _A or objetivo>=len(A):return F,A,planos,flags
	E={}
	for(a,b,H)in A:
		for e in((a,b),(b,H),(H,a)):k=min(e),max(e);E[k]=E.get(k,0)+1
	N={v for((i,A),n)in E.items()if n==1 for v in(i,A)};pos,O,Q=G.decimar(F,A,objetivo=objetivo,detalle=_B,fijos=N);B,I,J,K=[],[],[],[];L={}
	for(k,P)in O:
		C=[]
		for i in P:
			clave=round(pos[i][0],3),round(pos[i][1],3),round(pos[i][2],3);D=L.get(clave)
			if D is _A:D=len(B);L[clave]=D;B.append(clave)
			C.append(D)
		if len(set(C))!=3:continue
		M=G.plane_of(B,tuple(C))
		if M is _A:continue
		I.append(tuple(C));J.append(M);K.append(flags[k])
	return B,I,J,K
SEG_RECORTE=32
MARGEN_RECORTE=25e1
def _recortar_tri(tri,limites,radio):
	A=list(tri)
	for(E,F)in limites:
		C=[];n=len(A)
		for i in range(n):
			a,b=A[i],A[(i+1)%n];B=E*a[0]+F*a[2]-radio;D=E*b[0]+F*b[2]-radio
			if B<=_D:C.append(a)
			if B<_D<D or D<_D<B:t=B/(B-D);C.append(tuple(a[k]+(b[k]-a[k])*t for k in range(3)))
		A=C
		if len(A)<3:return[]
	return[(A[0],A[k],A[k+1])for k in range(1,len(A)-1)]
def recortar_colision(verts,caras,planos,flags,radio,margen=MARGEN_RECORTE,segmentos=SEG_RECORTE):
	H=planos;D=segmentos;C=caras;B=verts;from.import collision as M;r=float(radio)+float(margen)
	if r<=_D:return B,C,H,flags
	N=[(math.cos(2*math.pi*(i+.5)/D),math.sin(2*math.pi*(i+.5)/D))for i in range(D)];O=r*r;A,E,I,J=[],[],[],[];K={}
	def P(v):
		k=round(v[0],3),round(v[1],3),round(v[2],3);B=K.get(k)
		if B is _A:B=len(A);K[k]=B;A.append(k)
		return B
	for(k,f)in enumerate(C):
		F=tuple(B[i]for i in f)
		if all(v[0]*v[0]+v[2]*v[2]<=O for v in F):trozos=[F]
		else:trozos=_recortar_tri(F,N,r)
		for t in trozos:
			G=tuple(P(v)for v in t)
			if len(set(G))!=3:continue
			L=M.plane_of(A,G)
			if L is _A:continue
			E.append(G);I.append(L);J.append(flags[k])
	if not E:return B,C,H,flags
	return A,E,I,J
CARAS_ESTATICO=40
def colision_estatica(m,excluidos,tope=CARAS_ESTATICO,radio=_A,margen=MARGEN_RECORTE):
	from.import collision as D;H={}
	for b in submallas_origen(m):
		if b[_i]!=0 or int(b[_K])not in excluidos:continue
		L=H.setdefault(int(b[_K]),([],[]));L[0].extend(b[_C]);L[1].extend(b[_a])
	E,F,I,flags=[],[],[],[];M={}
	for P in sorted(H):
		tris,Q=H[P];v,C,J=D.weld(tris,indices=_B);C,R,J=D.filter_faces(v,C,_A,AREA_MIN_DESTRUCT,orient=_E,origen=J)
		if not C:continue
		f=[Q[i]for i in J]
		if tope and len(C)>tope:
			pos,S,V=D.decimar(v,C,objetivo=tope,detalle=_B);G,K,N,O=[],[],[],[];ind={}
			for(k,T)in S:
				A=[]
				for i in T:
					key=round(pos[i][0],3),round(pos[i][1],3),round(pos[i][2],3);B=ind.get(key)
					if B is _A:B=len(G);ind[key]=B;G.append(key)
					A.append(B)
				if len(set(A))!=3:continue
				p=D.plane_of(G,tuple(A))
				if p is _A:continue
				K.append(tuple(A));N.append(p);O.append(f[k])
			if K:v,C,R,f=G,K,N,O
		for(k,U)in enumerate(C):
			A=[]
			for i in U:
				key=round(v[i][0],3),round(v[i][1],3),round(v[i][2],3);B=M.get(key)
				if B is _A:B=len(E);M[key]=B;E.append(key)
				A.append(B)
			if len(set(A))!=3:continue
			p=D.plane_of(E,A)
			if p is _A:continue
			F.append(tuple(A));I.append(p);flags.append(D.flag_for(int(f[k])&MASCARA_SUPERFICIE,p))
	if radio and F:return recortar_colision(E,F,I,flags,radio,margen)
	return E,F,I,flags
def unir_colision(a,b):
	from.import collision as H;A=[tuple(round(A,3)for A in v)for v in a[0]];D,E,flags=list(a[1]),list(a[2]),list(a[3]);F={v:i for(i,v)in enumerate(A)}
	for(k,I)in enumerate(b[1]):
		B=[]
		for i in I:
			key=tuple(round(A,3)for A in b[0][i]);C=F.get(key)
			if C is _A:C=len(A);F[key]=C;A.append(key)
			B.append(C)
		if len(set(B))!=3:continue
		G=b[2][k]if k<len(b[2])else H.plane_of(A,B)
		if G is _A:continue
		D.append(tuple(B));E.append(G);flags.append(b[3][k])
	return A,D,E,flags
LADO_REJILLA=3
def rejilla(verts,caras,lado=LADO_REJILLA):
	C=caras;B=verts;from.import collision as D;A,E=D.scaled_grid(B,C,lado)
	if A:D.assign(A,B,C)
	return A
def coste_colision(verts,caras,lado=LADO_REJILLA):
	C='faces';A=caras
	if not A:return 0
	D=rejilla(verts,A,lado);total=0
	for B in D:
		n=len(B[C])
		if not n:continue
		E=len({i for k in B[C]for i in A[k]});total+=48+16*E+32*n+32*max(1,2*n-1)+64
	return total
def plan_colision(verts,caras,planos,flags,presupuesto,lados=(5,6,8,LADO_REJILLA)):
	F=lados;E=planos;D=verts;B=caras;A=_A
	for objetivo in(len(B),2600,2200,1800,1500,1300,1100,900,700):
		if objetivo>len(B):continue
		r=decimar_colision(D,B,E,flags,objetivo)
		for lado in F:
			C=coste_colision(r[0],r[1],lado)
			if C<=presupuesto:
				if A is _A or len(r[1])>A[1]:A=r,len(r[1]),lado,C
				break
		if A is not _A:break
	if A is _A:r=decimar_colision(D,B,E,flags,700);lado=min(F);return r,{_W:len(r[1]),'lado':lado,_T:coste_colision(r[0],r[1],lado),_m:_E}
	r,n,lado,C=A;return r,{_W:n,'lado':lado,_T:C,_m:_B}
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
def _mapd_medio(a,b):return tuple((x+y)*.5 for(x,y)in zip(a,b))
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
	from.import mapd as A
	for e in pck.entries if pck else():
		if A.valid(e.data):return e.data
def portar_mapd_bt3(md_destino,md_origen,spawns=_B):
	E=md_destino;C=md_origen;from.import mapd as A
	if C is _A or not(A.valid(E)and A.valid(C)):return E,0
	dst=bytearray(E);H={e[_n]:e for e in A.entries(C)};dest={e[_n]:e for e in A.entries(E)};n=0
	def F(i,desde=0,hasta=_A):
		F=hasta;D=desde;A,B=H.get(i),dest.get(i)
		if not A or not B or A[_J]<=0 or B[_J]<=0:return 0
		E=min(A[_R],B[_R])if F is _A else min(A[_R],B[_R],F)
		if E<=D:return 0
		dst[B[_J]+D:B[_J]+E]=C[A[_J]+D:A[_J]+E];return 1
	for i in MAPD_COPIA:n+=F(i)
	for i in MAPD_CABECERA_PROPIA:n+=F(i,4)
	n+=F(0,4,12);B=bytes(dst);B=A.set_destruction(B,0);G=A.ambient_sound(C)
	if G and G['on']:B=A.set_ambient_sound(B,_B,G['nivel'],bt3=_B)
	if spawns:
		D=spawns_bt3(C)
		if D:B=A.set_spawn(B,0,D[0],D[1]);B=A.set_spawn(B,1,D[1],D[0]);n+=1
	return B,n
GRUPO_ESTADOS_BT3=2
GRUPO_FRAGMENTOS_BT3=6
def _partes_destruct_bt3(m_origen,keys,mapa_tex,ext):
	A=m_origen;B=[]
	for(g,i)in keys:
		if not(0<=g<len(A.groups)and 0<=i<len(A.groups[g].parts)):continue
		p=A.groups[g].parts[i];tris=malla.leer_parte(A,_G,p)
		if not tris:continue
		tris=[tuple((v[0],v[1],v[2],v[3],v[4],_convertir_color(v[5],_I))for v in t)for t in tris]
		for C in malla.partir(tris,malla.TOPE_VERTICES[_I]):B.append({'dl_bytes':malla.geometria(_I,C,ext=ext),_F:int(mapa_tex.get(p.tex_index,0)),_a:0 if ext else 2})
	return B
def _colision_destruct_bt3(m_origen,ex):
	B=[]
	for z in m_origen.sp2:
		for A in z.submeshes:
			if A.ex_ref!=ex or not A.mesh or not A.mesh.faces:continue
			tris,C=[],[]
			for f in A.mesh.faces:tris.append([[float(A)for A in A.mesh.vertices[i][:3]]for i in f.idx]);C.append(int(f.flag))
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
	B=elegidos;from.import destructibles as C;A=set()
	for x in C.collect(m_origen,md_origen):
		if B is not _A and x.index not in set(B):continue
		for s in x.states:A.update(tuple(k)for k in s.keys)
		for f in x.fragments:A.update(tuple(k)for k in f.keys)
	return A
CLAVES_TROZO_BT3='una'
DURACION_TROZO_BT3=0
def paquete_destructible_bt3(m_origen,d,mapa_tex,colision=_B,claves_trozo=CLAVES_TROZO_BT3,duracion=_A):
	I='radius';H='duration';G='group';C=m_origen;A=duracion;estados=[]
	for s in d.states:
		B=_partes_destruct_bt3(C,s.keys,mapa_tex,_B)
		if not B:continue
		estados.append({_o:int(s.slot),_t:0 if int(s.slot)%2 else 1,G:GRUPO_ESTADOS_BT3,_v:B})
	if not estados:return
	D=[]
	for f in d.fragments:
		B=_partes_destruct_bt3(C,f.keys,mapa_tex,_E);E=_A
		if f.rel is not _A and f.rel.keys:
			claves=list(f.rel.keys)
			if claves_trozo=='una':claves=claves[:1]
			E={H:int(f.rel.duration if A is _A else A),'keys':[{_Q:[float(v)for v in k.pos],'time':int(k.time)}for k in claves]}
		D.append({G:GRUPO_FRAGMENTOS_BT3,_v:B,'track':E})
	F=_A
	if d.trigger:F={_Q:[float(v)for v in d.trigger[_Q]],I:float(d.trigger.get(I,1e1))}
	return{'version':1,'fmt':_I,H:int(d.duration if A is _A else A),'states':estados,_AG:D,'trigger':F,'collision':_colision_destruct_bt3(C,d.index)if colision else[]}
def portar_destructibles_bt3(datos,md,m_origen,elegidos=_A,mapa_tex=_A,colision=_B,cabecera=_A,md_origen=_A,claves_trozo=CLAVES_TROZO_BT3,duracion=_A,avisar=_A):
	I=avisar;H=cabecera;G=elegidos;F=m_origen;B=datos;A=md;from.import destructibles as O,mapd as J;from.BT3 import bma3_BT3 as K,compactor3_BT3 as P,mdest_BT3 as Q;D=[x for x in O.collect(F,md_origen)if G is _A or x.index in set(G)]
	if not D:return B,A,0
	mapa_tex=mapa_tex or{};L={};E=0
	for(n,R)in enumerate(D):
		C=paquete_destructible_bt3(F,R,mapa_tex,colision,claves_trozo,duracion)
		if C is _A:continue
		for e in C['states']+C[_AG]:
			for p in e[_v]:L[p[_F]]=p[_F]
		try:b=K.parse(B,load_vertices=_E);B,M=Q.import_package(b,C,A,L)
		except Exception:continue
		if M is not _A:
			A=M
			if H:
				N=J.objects(A)
				if N:A=J.set_head(A,N[-1][_J],H)
		E+=1
		if I:I((n+1)/float(len(D)))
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
	C=altura;D,E,F,flags=[],[],[],[];G=2.*radio/lado
	for r in range(lado+1):
		for A in range(lado+1):D.append((-radio+G*A,C,-radio+G*r))
	for r in range(lado):
		for A in range(lado):
			a=r*(lado+1)+A;b=a+1;B=a+lado+1;e=B+1
			for t in((a,B,b),(b,B,e)):E.append(t);F.append((_D,-_H,_D,-C));flags.append(flag)
	return D,E,F,flags
def solo_aereo(datos,radio=2e3,alto_combate=-14e2,holgura=4e1,mapd_datos=_A,techo=_A,profundidad=3e2):
	G=techo;F=mapd_datos;E=alto_combate;I=float(E)+float(holgura);v,J,p,f=suelo_falso(float(radio),I);A=sembrar_colision(datos,v,J,p,f)
	if G is not _A:C=list(bma7.parse(A).limits or[9e2,-3e2,1e3]);C[1]=float(G);C[2]=float(profundidad);A=bma7.set_limits(A,C)
	if F is not _A:
		from.import mapd as H;B=F
		for D in H.spawns(B):x,K,z=D[_Q];B=H.set_spawn(B,D[_A6],(x,float(E),z),D.get('mira'))
		return A,B
	return A
def ajustar_colision(verts,caras,planos,flags,objetivo_bytes,lado=LADO_REJILLA):
	F=objetivo_bytes;E=planos;C=verts;B=caras;entero=C,B,E,flags;J=coste_colision(C,B,lado)
	if F is _A or J<=F:return entero,{_W:len(B),_T:J,_m:_B}
	G,H=32,len(B);A,D=_A,_A
	for L in range(9):
		I=(G+H)//2;r=decimar_colision(C,B,E,flags,I);K=coste_colision(r[0],r[1],lado)
		if K<=F:A,D=r,K;G=I
		else:H=I
		if H-G<=16:break
	if A is _A:A=decimar_colision(C,B,E,flags,32);D=coste_colision(A[0],A[1],lado);return A,{_W:len(A[1]),_T:D,_m:_E}
	return A,{_W:len(A[1]),_T:D,_m:_B}
def fusionar(piezas,tope_verts=256,celda=6e2):
	E=celda;F={}
	for G in sorted(piezas):
		B={}
		for p in piezas[G]:
			A=caja(p[_C])
			if A is _A:continue
			H=int((A[0][0]+A[1][0])*.5//E);I=int((A[0][2]+A[1][2])*.5//E);B.setdefault((p[_F],p.get(_L,0),bool(p.get(_P)),p.get(_h,-1),H,I),[]).append(p)
		C=[]
		for clave in sorted(B):
			actual,D=_A,0
			for p in B[clave]:
				v=len({x[:3]for t in p[_C]for x in t})
				if actual is _A or D+v>tope_verts:actual=dict(p,tris=list(p[_C]),origen=list(p.get(_S)or()));C.append(actual);D=v
				else:actual[_C].extend(p[_C]);actual[_S].extend(p.get(_S)or());D+=v
		if C:F[G]=C
	return F
RANURAS_DIRECTAS=1,2,9,10,11,12,13,14,16,17,18
RANURAS_MARCADAS=6,7,8
MARCA_JUEGO={_G:2,_I:3}
SEPARACION=19.8
def _perpendicular(a,b):
	dx,A=b[0]-a[0],b[2]-a[2];n=math.hypot(dx,A)
	if n<1e-06:return _H,_D
	return-A/n,dx/n
def repartir_spawns(md_destino,md_origen):
	D=md_destino;from.import mapd as E;origen=E.spawns(md_origen);destino=E.spawns(D)
	if not origen or not destino:return D
	if len(origen)>=len(destino):
		C=[s[_Q]for s in origen];B=D
		for(i,s)in enumerate(destino):p=C[i]if i<len(C)else C[-1];K=C[1]if i<1 else C[0];B=E.set_spawn(B,s[_A6],p,K)
		return B
	a=origen[0][_Q];b=origen[1][_Q]if len(origen)>1 else[-a[0],a[1],-a[2]];sep=SEPARACION
	if len(destino)>=2:H,I=destino[0][_Q],destino[1][_Q];sep=math.hypot(H[0]-I[0],H[2]-I[2])or SEPARACION
	F,G=_perpendicular(a,b);A=sep*.5;J=[(a[0]+F*A,a[1],a[2]+G*A),(a[0]-F*A,a[1],a[2]-G*A),(b[0]+F*A,b[1],b[2]+G*A),(b[0]-F*A,b[1],b[2]-G*A),tuple(a),tuple(b)];L=[b,b,a,a,b,a];B=D
	for(i,s)in enumerate(destino):
		if i>=len(J):break
		B=E.set_spawn(B,s[_A6],J[i],L[i])
	return B
def portar_mapd(md_destino,md_origen,destino=_G,escenario=_A,spawns=_B,agua=_B,omitir=_A):
	F=escenario;D=md_destino;C=md_origen;from.import mapd as A
	if not(A.valid(D)and A.valid(C)):return D
	E=bytearray(D);G={e[_n]:e for e in A.entries(C)};H={e[_n]:e for e in A.entries(D)};I=[];saltar=set(omitir or())
	for i in RANURAS_DIRECTAS+RANURAS_MARCADAS:
		if i in saltar:continue
		a,b=G.get(i),H.get(i)
		if not a or not b or a[_J]<=0 or b[_J]<=0:continue
		if a[_R]!=b[_R]:continue
		E[b[_J]:b[_J]+b[_R]]=C[a[_J]:a[_J]+a[_R]]
		if i in RANURAS_MARCADAS:struct.pack_into('<i',E,b[_J],MARCA_JUEGO.get(destino,2))
		I.append(i)
	a,b=G.get(0),H.get(0)
	if a and b and a[_J]>0 and b[_J]>0 and a[_R]==b[_R]and a[_R]>4:E[b[_J]+4:b[_J]+b[_R]]=C[a[_J]+4:a[_J]+a[_R]];I.append(0)
	B=bytes(E)
	if agua:B=A.set_height(B,A.height(C))
	if F is not _A:B=A.set_scenario(B,int(F))
	if spawns:B=repartir_spawns(B,C)
	return B
VEL_TTT=96.00452/65536.*9.
VEL_MINIMA=10
def _paso_uv(v,escala):
	n=int(round(v*escala/VEL_TTT))
	if n and abs(n)<VEL_MINIMA:n=VEL_MINIMA if n>0 else-VEL_MINIMA
	return max(-128,min(127,n))
def _tira_a_tris(crudo,colores):
	A=[]
	for i in range(0,len(crudo)-2,3):
		B=tuple((float(crudo[k][0]),float(crudo[k][1]),float(crudo[k][2]),float(crudo[k][4]),float(crudo[k][5]),colores[k])for k in(i,i+1,i+2))
		if len({p[:3]for p in B})==3:A.append(B)
	return A
def orientar(tris):
	if not tris:return tris
	import collections as H;clave=[tuple(tuple(round(A,3)for A in v[:3])for v in t)for t in tris];E=H.defaultdict(list)
	for(i,t)in enumerate(clave):
		for k in range(3):a,b=t[k],t[(k+1)%3];E[frozenset((a,b))].append((i,a,b))
	giro=[_A]*len(tris);F=list(tris)
	for B in range(len(tris)):
		if giro[B]is not _A:continue
		giro[B]=_E;C=[B];D=[B]
		while C:
			i=C.pop();t=clave[i]
			for k in range(3):
				a,b=t[k],t[(k+1)%3]
				if giro[i]:a,b=b,a
				for(A,I,J)in E[frozenset((a,b))]:
					if A==i or giro[A]is not _A:continue
					giro[A]=(I,J)==(a,b);C.append(A);D.append(A)
		G=_D
		for i in D:
			a=[v[:3]for v in tris[i]]
			if giro[i]:a=[a[0],a[2],a[1]]
			n=(a[1][1]-a[0][1])*(a[2][2]-a[0][2])-(a[1][2]-a[0][2])*(a[2][1]-a[0][1]);K=(a[1][2]-a[0][2])*(a[2][0]-a[0][0])-(a[1][0]-a[0][0])*(a[2][2]-a[0][2]);G+=K
		if G>_D:
			for i in D:giro[i]=not giro[i]
	for(i,t)in enumerate(tris):
		if giro[i]:F[i]=t[0],t[2],t[1]
	return F
def capas_agua(m_origen,escala_vel=_H):
	E=escala_vel;from.BT3 import agua_BT3 as C;w=C.parse(m_origen);B={};F=[]
	for A in w.superficies:
		clave=A.tex,round(A.vel_u,6),round(A.vel_v,6),A.relieve
		if clave not in B:B[clave]=[];F.append(clave)
		crudo=C.vertices(w,A)
		if len(crudo)<3:continue
		D=[color_a_ttt((float(A[0]),float(A[1]),float(A[2]),float(A[3])))for A in crudo[:,8:12]]
		if clave[3]:D=[A&61440|2184 for A in D]
		B[clave].extend(orientar(_tira_a_tris(crudo,D)))
	G=[]
	for clave in F:
		tris=B.get(clave)
		if not tris:continue
		H=bma7.anim_word(_paso_uv(clave[1],E),_paso_uv(clave[2],E));G.append({_C:tris,_F:clave[0],_L:H})
	return G,C.imagenes(w)
def separar_capas(capas,paso=_H,quitar=_E):
	C={};D=[]
	for A in capas:
		B=caja(A[_C]);clave=_A if B is _A else tuple(round(v,0)for v in tuple(B[0])+tuple(B[1]));n=C.get(clave,0);C[clave]=n+1
		if n and quitar:continue
		if n and paso:E=-float(paso)*n;A=dict(A,tris=[tuple((v[0],v[1]+E,v[2],v[3],v[4],v[5])for v in t)for t in A[_C]])
		D.append(A)
	return D
def _rejilla_llana(tris,celda):
	A=celda;D=[]
	for t in tris:
		if _horizontal(t)<HORIZ_CALCO:continue
		B=t[0][0],t[1][0],t[2][0];C=t[0][2],t[1][2],t[2][2];y=round(sum(v[1]for v in t)/3./PASO_Y)*PASO_Y
		if max(B)-min(B)>A*100 or max(C)-min(C)>A*100:E=[(int(sum(B)/3.//A),int(sum(C)/3.//A))]
		else:E=[(B,D)for B in range(int(min(B)//A),int(max(B)//A)+1)for D in range(int(min(C)//A),int(max(C)//A)+1)]
		for(F,G)in E:D.append((F,G,y))
	return D
def _extension(c):
	total=_D
	for t in c[_C]:A,B=t[0][0],t[0][2];total+=abs((t[1][0]-A)*(t[2][2]-B)-(t[2][0]-A)*(t[1][2]-B))
	return total*.5
def despegar_agua(capas,paso=_A,celda=_A,piezas=_A,grupos=_A):
	F=grupos;E=celda;C=paso;B=capas
	if C is _A:C=HUECO_CALCO
	if E is _A:E=CELDA_CALCO
	if F is _A:F=GRUPOS_CALCO
	G={}
	if piezas:
		H=[v[1]for A in B for t in A[_C]for v in t]
		if H:
			K,L=min(H)-4.*C,max(H)+4.*C
			for M in F:
				for p in piezas.get(M,()):
					N=[t for t in p[_C]if K<=sum(v[1]for v in t)/3.<=L]
					for k in _rejilla_llana(N,E):G[k]=_D
	I=[_A]*len(B);A=_D
	for k in sorted(range(len(B)),key=lambda i:-_extension(B[i])):
		D=B[k];J=_rejilla_llana(D[_C],E)
		for Q in range(VUELTAS_AGUA):
			if not any((B,C,round((y-A)/PASO_Y)*PASO_Y)in G for(B,C,y)in J):break
			A+=C
		if A:D=dict(D,tris=[tuple((v[0],v[1]-A,v[2],v[3],v[4],v[5])for v in t)for t in D[_C]])
		for(O,P,y)in J:G[O,P,round((y-A)/PASO_Y)*PASO_Y]=A
		I[k]=D
	return I
def quitar_dobles(capas,criterio=_r,tol=2):
	D=capas;A={};H=[]
	for(k,B)in enumerate(D):
		for(C,t)in enumerate(B[_C]):
			clave=tuple(sorted(tuple(round(x,tol)for x in v[:3])for v in t));alfa=min(int(v[5])>>12&15 for v in t);E=A.get(clave)
			if E is _A:A[clave]=k,C,alfa;H.append(clave)
			elif criterio==_r and alfa>E[2]:A[clave]=k,C,alfa
	F={}
	for(k,C,I)in A.values():F.setdefault(k,set()).add(C)
	G=[]
	for(k,B)in enumerate(D):
		tris=[t for(A,t)in enumerate(B[_C])if A in F.get(k,())]
		if tris:G.append(dict(B,tris=tris))
	return G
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
	r=float(radio);A=float(repeticiones)*.5;B=(-r,-r,-A,-A),(r,-r,A,-A),(r,r,A,A),(-r,r,-A,A)
	def C(e):return e[0],float(altura),e[1],e[2],e[3],color
	tris=[tuple(C(e)for e in(B[0],B[1],B[2])),tuple(C(e)for e in(B[0],B[2],B[3]))];return[{_C:tris,_F:int(tex),_L:a}for a in ANIM_MAR]
def _escalar_alfa(word,f):w=int(word);a=max(0,min(15,int(round((w>>12&15)*f))));return w&4095|a<<12
def agua_es_plana(capas,tope=DISPERSION_PLANA):
	import numpy as np;A=np.array([v[1]for A in capas for t in A[_C]for v in t])
	if not len(A):return _B,_D
	B,C,D=np.percentile(A,[5,50,95]);return bool(D-B<=tope),float(C)
def agua_en_juego(capas,radio):
	if not radio or radio<=_D:return _B
	A=float(radio)*float(radio)
	for B in capas:
		for t in B[_C]:
			if any(v[0]*v[0]+v[2]*v[2]<=A for v in t):return _B
	return _E
def anadir_lluvia(datos):
	J='f18';I='f10';H='f00';G='clut_bytes';F='pix_bytes';A=datos;from.import lluvia as C
	if not C.disponible():return A,_E
	D=C.paquete()
	if not D or not D.get(_v):return A,_E
	B=C.fusionar(D);actual=bma7.parse(A);mapa={}
	for(i,t)in enumerate(D.get('textures',[])):
		E=builder.same_texture(actual,t,t[F],t[G])
		if E is _A:A,E=builder.add_texture(actual,t,t[F],t[G]);actual=bma7.parse(A)
		mapa[i]=E
	A,K=builder.add_parts(actual,[{_g:B[_g],_F:mapa.get(B[_F],0),H:B[H],I:B[I],J:B[J],_L:B[_L]}],C.GRUPO);return A,_B
GRUPOS_ORIGEN=0,1,2,4,5,6
ENTRADA_AGUA=12
def _kb(v):return int(v)*1024 if v else _A
def ejecutar(m_origen,pck_origen,m_destino,md_destino,ajustes,avisar=_A,pck_destino=_A):
	A7='recortar_colision';A6='malla_kb';j=avisar;i=m_destino;B=m_origen;A=pck_origen;a=dict(ajustes or{});l=[]
	def D(txt,n):
		l.append(txt)
		if j:j(txt,n)
	D(_tr(_AH),5);X=porte_grupos(B);escalas={}
	if a.get('escalar_cielo',_B)and GRUPO_FONDO in X:escalas[GRUPO_FONDO]=factor_rango([t for p in X[GRUPO_FONDO]for t in p[_C]])
	A8,mapa_tex=catalogo(B,_I);A9=tuple(g for g in GRUPOS_ORIGEN if g in X and g!=6);piezas,L=convertir(B,_I,_G,escalas=escalas,grupos_incluidos=A9,mapa_tex=mapa_tex,fondo=_A3 if a.get('fondo_opaco',_B)else _A)
	if A is not _A and B.ex:
		AA=claves_rotas(B,A.entries[1].data)
		for m in list(piezas):piezas[m]=[p for p in piezas[m]if not set(map(tuple,p.get(_S)or()))&AA]
	limpiar(piezas)
	if a.get(_c)and A is not _A:marcar_destructibles(piezas,B,A.entries[1].data,a.get(_Z))
	Y=0;hueco=PASO_Y*max(1,int(a.get('hueco_calcos',2)))
	if a.get(_p,_B):D(_tr(_AI),18);piezas,Y=despegar_calcos(piezas,hueco=hueco)
	if a.get(_A7,_B):piezas=fusionar(piezas,int(a.get(_A8,640)),11e2)
	F=[dict(t)for t in A8];Z=_A;R=_A
	if a.get(_A9,_B):
		R=capas_nubes(A,velocidad=a.get('velocidad_nubes',VEL_NUBES_TTT),repeticiones=a.get('repeticiones_nubes',REP_NUBES),margen=float(a.get('margen_nubes',MARGEN_NUBES)))
		if R and R[_j]:D(_tr('convirtiendo el domo de nubes'),20);im=R[_j][0];H=paleta_de_imagen(im,16)is not _A;F.append({_V:im,_N:im.size[0],_O:im.size[1],_U:16 if H else 256,_b:H,_P:_B,_X:[]});anadir_nubes(piezas,R,len(F)-1)
	AB=len(F);C=[]
	if a.get(_w,_B)and A is not _A:
		b=A.entries[ENTRADA_AGUA]if len(A.entries)>ENTRADA_AGUA else _A
		if b is not _A and b.size:
			D(_tr('convirtiendo el agua'),25);C,J=capas_agua(b.data,float(a.get('velocidad_agua',4e1)));c,U={},[]
			for(d,im)in enumerate(J):
				if im is not _A:c[d]=len(U);U.append(im)
			if len(U)!=len(J):
				C=[dict(A,tex=c[A[_F]])for A in C if A[_F]in c];J=U
				if not C:L.append(_tr('el agua del origen no trae texturas válidas: no viaja'))
			e=a.get('modo_agua',_A5);n=-1;H,o=agua_es_plana(C);AC=float(B.limits[0])if B.limits else _D;p=agua_en_juego(C,AC)
			if e=='auto'and H and not p:L.append(_tr('el agua del origen no llega a la zona de combate: se porta su malla en vez de cubrir el mapa de mar'))
			if e=='planos'or e=='auto'and H and p:
				Z=o;q=max(range(len(J)),key=lambda i:J[i].size[0]*J[i].size[1])if J else 0;n=q;limite=float(a.get('radio_orilla',12e2));r=[]
				for s in C:
					S=caja(s[_C])
					if S and max(abs(S[0][0]),abs(S[1][0]),abs(S[0][2]),abs(S[1][2]))<=limite:r.append(s)
				C=r+mar_plano(o,q,float(a.get('radio_mar',RADIO_MAR)));L.append(_tr('el agua es una lámina plana: el mar lejano se sustituye por dos planos con desplazamiento cruzado'))
			op=float(a.get('opacidad_agua',100))/1e2
			if op<.999:C=[dict(A,tris=[tuple(v[:5]+(_escalar_alfa(v[5],op),)for v in t)for t in A[_C]])for A in C]
			if a.get('quitar_dobles'):C=quitar_dobles(C,_r,int(a.get('tolerancia',2)))
			if a.get('separar_capas'):C=separar_capas(C,_H)
			if a.get(_p,_B):C=despegar_agua(C,hueco,piezas=piezas)
			for(d,im)in enumerate(J):t=im.convert(_M);H=paleta_de_imagen(t,16)is not _A;F.append({_V:t,_N:im.size[0],_O:im.size[1],_U:16 if H else 256,_b:H,_P:d==n,_X:[]})
			anadir_agua(piezas,C,AB)
	if C and Z is _A:0
	K=_A;u=0
	if a.get(_e)and A is not _A:
		V=capas_objetos(A,A.entries[1].data,int(a.get('frame_objetos',FRAME_OBJETOS)),bool(a.get('escalonar_objetos',_B)))
		if V:
			D(_tr('congelando los objetos animados'),30);K=min(int(a.get('grupo_objetos',GRUPO_OBJETOS)),len(i.groups)-1);AD=len(F)
			for im in V[_j]:H=paleta_de_imagen(im,16)is not _A;F.append({_V:im,_N:im.size[0],_O:im.size[1],_U:16 if H else 256,_b:H,_P:_E,_X:[]})
			anadir_objetos(piezas,V,AD,K,destructibles=a.get(_Z)if a.get(_c)else[]);u=V[_AJ]
			if a.get(_A7,_B)and piezas.get(K):AE=fusionar({K:piezas[K]},int(a.get(_A8,640)),11e2);piezas[K]=AE.get(K,piezas[K])
	AF=a.get('reducir_tex_anim',_B)
	for AG in piezas.get(GRUPO_ANIM,()):
		k=int(AG.get(_F,0))
		if not 0<=k<len(F):continue
		F[k][_P]=_B
		if AF:F[k][_U]=16;F[k][_b]=paleta_de_imagen(F[k][_V],16)is not _A;F[k]['tope']=TOPE_TEX_ANIM
	M=_A
	if B.limits:M=float(B.limits[0])or _A
	v=0
	if a.get('podar',_B)and M:D(_tr('quitando el decorado lejano'),38);piezas,v,AO=podar(piezas,M,float(a.get('poda_tam',PODA_TAM)))
	if a.get(A6):D(_tr('reduciendo la malla'),40);piezas,AP=decimar(piezas,_kb(a[A6]),radio=M if a.get('prioridad_centro',_B)else _A)
	if a.get(_p,_B):piezas,AH=despegar_calcos(piezas,hueco=hueco);Y+=AH
	D(_tr(_AK),55);AI,AJ=plan_texturas(F,presupuesto=_kb(a.get('tex_kb')),division=int(a.get('division',2)),bajar_paleta=a.get('bajar_paleta',_B));AK=codificar(AI,m=B,fmt=_I);D(_tr(_AL),70);E=sembrar(i,_G,piezas,texturas_nuevas=AK);w=a.get(_u,_S);f=0;x=0;W=[];y=set()
	if A is not _A and B.ex:
		W=catalogo_destructibles(B,A.entries[1].data,piezas)
		if a.get(_c):T=a.get(_Z);y={A[_K]for A in W if T is _A or A[_K]in set(T)}
	z=set(range(len(B.ex)))-y
	if w=='aereo':D(_tr('creando el suelo de rescate'),85);E=solo_aereo(E);f=32
	elif w==_S:
		D(_tr(_AM),85);N,I,O,P=colision_origen(B,_I);A0=float(a.get(_AN,MARGEN_RECORTE))
		if a.get(A7,_B)and M:N,I,O,P=recortar_colision(N,I,O,P,M,A0)
		tope=int(a.get(_W,0))
		if tope and tope<len(I):N,I,O,P=decimar_colision(N,I,O,P,tope)
		if z and a.get('colision_estaticos',_B):
			g=colision_estatica(B,z,int(a.get('caras_estaticos',CARAS_ESTATICO)),M if a.get(A7,_B)else _A,A0)
			if g[1]:x=len(g[1]);N,I,O,P=unir_colision((N,I,O,P),g)
		E=sembrar_colision(E,N,I,O,P,lado=int(a.get('lado',LADO_REJILLA)));f=len(I)
	else:E=_compactar(E)
	if a.get('lluvia')and _banco(A,ENTRADA_TORMENTA):D(_tr('añadiendo la lluvia'),90);E,AQ=anadir_lluvia(E)
	if a.get('limites',_B):E=portar_limites(E,B)
	G=md_destino;extra={}
	if a.get('mapd',_B)and G is not _A and A is not _A:D(_tr('portando los ajustes del mapa'),92);G=portar_mapd(G,A.entries[1].data,_G,spawns=a.get('spawns',_B),omitir=(16,)if a.get('agua_del_donante')else())
	if a.get(_AA,_B)and A is not _A:D(_tr('portando los efectos'),95);extra,G,AL=portar_particulas(A,G,a,A.entries[1].data);L=list(L)+list(AL)
	if G is not _A:from.import mapd as AM;G=AM.set_agua_activa(G,Z is not _A or bool(extra.get(ENTRADA_SALPICADURA)))
	A1=0
	if a.get(_x,_B)and A is not _A:
		h=portar_camaras(A)
		if h:D(_tr('portando las cámaras'),96);extra.update(h);A1=len(h)
	A2=0;A3=0
	if a.get(_c)and G is not _A and W:
		D(_tr(_AO),97);Q={}
		if a.get(_AP,_B):
			Q,AN=colision_destructibles(B,A.entries[1].data,_G,int(a.get(_AB,CARAS_DESTRUCT)));T=a.get(_Z)
			if T is not _A:Q={k:v for(k,v)in Q.items()if k in set(T)}
			A3=sum(len(b[_C])for v in Q.values()for b in v)
			if Q and not AN[_AC]:L.append(_tr('el mapa de origen no dice a qué objeto pertenece cada colisión: se repartió por posición'))
		A4=estados_origen(B,mapa_tex,a.get(_Z))
		if a.get(_p,_B):marcar_hueco(A4,piezas,hueco)
		reales=_A
		if a.get('trozos_reales'):reales=trozos_origen(B,mapa_tex,a.get(_Z))
		E,G,A2=portar_destructibles(E,G,W,a.get(_Z),int(a.get('trozos_destruct',TROZOS_DESTRUCT)),colisiones=Q,reducir=float(a.get('reducir_trozos',REDUCIR_TROZOS))/1e2,reales=reales,estados=A4,cadena=cadena_destructibles(A.entries[1].data))
	if a.get('barrera',_B):
		A5=portar_barrera(A,pck_destino,_G)
		if A5:extra[ENTRADA_BARRERA]=A5
	final=bma7.parse(E);info={'entradas':extra,_T:len(E),_Y:len(final.parts),_k:len(final.textures),_W:f,_AQ:len(C),'avisos':L,_e:u,'podadas':v,_c:A2,_AB:A3,_AR:x,_x:A1,'calcos':Y,_AS:AJ[_T],'pasos':l};return E,G,info
def porte_grupos(m):return leer(m,_I)
ENTRADAS_SIN_TTT={_A9:(5,6),_e:(8,9),_AA:(10,),_w:(12,),_AD:(13,),_AE:(17,)}
VACIAR_BT3=_A9,_e,_AA,_w,_AD,_AE
def vaciar_receptor_bt3(pck,quitar=VACIAR_BT3):
	A=pck;B={}
	if A is _A:return B
	for clave in quitar:
		for i in ENTRADAS_SIN_TTT.get(clave,()):
			if i<len(A.entries)and A.entries[i].size:B[i]=b''
	return B
MEDIDAS_BT3={(32,32,16),(64,64,16),(64,64,256),(128,128,16),(128,128,256),(256,128,16),(256,128,256),(256,256,16),(256,256,256),(512,128,256),(512,256,256),(1024,256,256)}
LADO_MIN_BT3=32
def _ajustar_bt3(img,w,h,col):
	lado=max(LADO_MIN_BT3,w,h)
	if(w,h,col)in MEDIDAS_BT3 and w>=LADO_MIN_BT3 and h>=LADO_MIN_BT3:return img,w,h
	return img.resize((lado,lado)),lado,lado
def texturas_bt3(m_origen):
	from.BT3 import ctex_BT3 as C;G,mapa=catalogo(m_origen,_G);A,D,E=[],0,0
	for t in G:
		col=int(t[_U]);F,w,B=_ajustar_bt3(t[_V],t[_N],t[_O],col)
		if(w,B)!=(t[_N],t[_O]):D+=1
		try:A.append(C.nueva(w,B,col,F))
		except Exception:A.append(C.nueva(w,B,256,F));E+=1
	return A,mapa,E,D
def ejecutar_inverso(m_origen,pck_origen,m_destino,md_destino,ajustes,avisar=_A,pck_destino=_A):
	e='vaciar_bt3';R=avisar;Q=m_destino;I=pck_origen;A=m_origen;from.import mapd as J;from.BT3 import bma3_BT3 as L,compactor3_BT3 as f;a=dict(ajustes or{});S=[]
	def F(txt,n):
		S.append(txt)
		if R:R(txt,n)
	K=[];M,mapa_tex=_A,_A
	if a.get('texturas_origen',_B):
		F(_tr(_AK),8);M,mapa_tex,T,U=texturas_bt3(A)
		if U:K.append(_tr('{0} texturas se estiraron a cuadradas porque su medida no aparece en ningún mapa de BT3').format(U))
		if T:K.append(_tr('{0} texturas pasaron a 256 colores porque su medida no admite 16 en la PS2').format(T))
	else:g=max(1,len(Q.textures));mapa_tex={i:i%g for i in range(len(A.textures))}
	F(_tr(_AH),20);tope=int(a.get(_A8)or TOPE_PARTE_BT3);piezas,h=convertir(A,_G,_I,grupos_incluidos=tuple(a.get('grupos_ttt')or GRUPOS_TTT),mapa_grupos=MAPA_GRUPOS_BT3,mapa_tex=mapa_tex,fondo=_A,tope=tope);K+=list(h)
	if a.get(_c)and A.ex:
		i=claves_destructibles(A,a.get(_Z))
		for V in list(piezas):piezas[V]=[p for p in piezas[V]if not set(map(tuple,p.get(_S)or()))&i]
	limpiar(piezas)
	if a.get(_A7,_B):piezas=fusionar(piezas,tope,11e2)
	W=0
	if a.get(_p,_B):F(_tr(_AI),45);piezas,W=despegar_calcos(piezas,hueco=float(a.get('hueco_calcos_bt3',HUECO_BT3)),por_grupo=_B)
	F(_tr(_AL),55);C=sembrar_bt3(Q,piezas,prof_octree=a.get('prof_octree'),centrar_octree=bool(a.get('centrar_octree',_B)),cenir_octree=bool(a.get('cenir_octree',_E)));X=0
	if a.get(_u,_S)!='ninguna':
		from.import collision as j;F(_tr(_AM),70);radio=_A
		if A.limits and len(A.limits)>=1:radio=float(A.limits[0])or _A
		E,D,G,H=colision_origen(A,_G,destino=_I)
		if a.get('recortar_colision_bt3',_E)and radio:E,D,G,H=recortar_colision(E,D,G,H,radio,float(a.get(_AN,MARGEN_RECORTE)))
		if j.mesh_reach(E,D)>ALCANCE_COLISION_BT3:E,D,G,H=recortar_colision(E,D,G,H,ALCANCE_COLISION_BT3,_D)
		tope=int(a.get(_W)or 0)
		if tope and tope<len(D):E,D,G,H=decimar_colision(E,D,G,H,tope)
		C=sembrar_colision_bt3(C,E,D,G,H);X=len(D)
	if a.get('limites',_B)and A.limits:C=L.set_limits(C,A.limits[:3])
	F(_tr('compactando el mapa'),85);C=f.compact(L.parse(C),tex=M);B=md_destino;N=vaciar_receptor_bt3(pck_destino,a.get(e,VACIAR_BT3))
	if a.get('barrera',_B):
		Y=portar_barrera(I,pck_destino,_I)
		if Y:N[ENTRADA_BARRERA]=Y
	Z=0
	if a.get(_x,_B):
		O=portar_camaras(I)
		if O:N.update(O);Z=len(O)
	b=0;c=_A
	if B is not _A and J.valid(B):
		P=J.objects(B)
		if P:c=list(P[0]['head'])
		for k in reversed(P):B=J.remove_object(B,k[_n])
		if a.get('mapd',_B):B,b=portar_mapd_bt3(B,pck_origen_mapd(I),spawns=bool(a.get('spawns',_B)))
		if _w in(a.get(e)or VACIAR_BT3):B=J.set_agua_activa(B,_E)
	d=0
	if a.get(_c)and A.ex:F(_tr(_AO),97);C,B,d=portar_destructibles_bt3(C,B,A,a.get(_Z),mapa_tex,bool(a.get(_AP,_B)),c,pck_origen_mapd(I),a.get('claves_trozo',CLAVES_TROZO_BT3),a.get('duracion_trozos',DURACION_TROZO_BT3))
	final=L.parse(C);info={'entradas':N,_T:len(C),_Y:len(final.parts),_k:len(final.textures),_W:X,_AQ:0,'avisos':K,_e:0,'podadas':0,_c:d,_AB:0,_AR:0,_x:Z,'mapd':b,'calcos':W,_AS:sum(len(t['pix'])+len(t['clut'])for t in M or()),'pasos':S};return C,B,info
def resumen(m_origen,pck_origen,m_destino,md_destino,ajustes,tope):A=pck_origen;B,D,info=ejecutar(m_origen,A,m_destino,md_destino,ajustes);C=sum(e.size for e in(A.entries if A else[])if _E);total=len(B)+int(C);info['porcentaje']=1e2*total/float(tope);return B,info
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
	for t in G:
		F,H=D.decode(B.data,t,sangrar=_E)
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
	L='count';K='vel';I=md_origen;G=pck_origen;A=md;from.import atex,mapd as B;a=dict(ajustes or{});D={};J=[];ambiente=_banco(G,ENTRADA_PART);M=_banco(G,ENTRADA_TORMENTA);N=_banco(G,ENTRADA_SALPICADURA);E=_A
	if M and a.get(_AD,_B):
		r=_aplicar_preset(PRESET_TORMENTA,int(a.get('variante_rayos',0)))
		if r:
			F,O,C=r;D.update(F);E=PRESET_TORMENTA
			if A is not _A:A=B.set_particles(A,C[K],C[_R],_B,C[L])
	elif ambiente:H=ambiente[0];D[ENTRADA_PART]=atex.build(H.size[0],H.size[1],int(a.get('colores_particula',16)),H,0);E='ambiente'
	P=I is _A or bool(B.ambient_flags(I)&B.SPLASH_BIT)
	if N and P and a.get(_AE,_B):
		r=_aplicar_preset(PRESET_SALPICADURA,int(a.get('variante_salpicadura',0)))
		if r:
			F,O,C=r
			if E:F.pop(ENTRADA_PART,_A);J.append(_tr('la salpicadura comparte la entrada 10 con otro efecto y no se pudo poner su textura'))
			D.update(F)
			if A is not _A:
				A=B.set_ambient_bit(A,B.SPLASH_VETO,_E);A=B.set_ambient_bit(A,B.SPLASH_BIT,_B)
				if not E:A=B.set_particles(A,C[K],C[_R],_B,C[L])
	return D,A,J
ENTRADA_NUBES_TEX=5
ENTRADA_NUBES=6
VEL_NUBES_TTT=10
MARGEN_NUBES=.8
TOPE_TEX_ANIM=128
REP_NUBES=4.
def capas_nubes(pck_origen,escala=_A,velocidad=_A,repeticiones=_A,margen=MARGEN_NUBES):
	D=pck_origen;A=escala;import numpy as np;from.BT3 import ctex_BT3 as G,dbes_BT3 as B
	if D is _A or len(D.entries)<=ENTRADA_NUBES:return
	E=D.entries[ENTRADA_NUBES];tex=D.entries[ENTRADA_NUBES_TEX]
	if not E.size or not tex.size or not B.valid(E.data):return
	C=B.parse(E.data)
	if not len(C.faces)or not len(C.verts):return
	v=np.asarray(C.verts,dtype=np.float64)
	if A is _A:K=[max(abs(v[:,i].min()),abs(v[:,i].max()))for i in range(3)];A=min(_H,min(RANGO_TTT[i]*MARGEN*float(margen)/max(K[i],1e-06)for i in range(3)))
	H=float(repeticiones or _H);tris=[]
	for L in np.asarray(C.faces)[:,:3]:
		F=[]
		for i in L:x=v[i];F.append((x[0]*A,x[1]*A,x[2]*A,(float(x[8])-.5)*H+.5,(float(x[9])-.5)*H+.5,color_a_ttt((x[4],x[5],x[6],x[7]))))
		if len({p[:3]for p in F})==3:tris.append(tuple(F))
	if not tris:return
	if velocidad is _A:velocidad=VEL_NUBES_TTT
	M=B.grados(B.preambulo(C,B.DIRECCION));N=max(-128,min(127,int(velocidad or 0)));O=bma7.anim_word(N,0);I=[]
	for t in G.parse(tex.data,0):
		J,P=G.decode(tex.data,t,sangrar=_E)
		if J is not _A:I.append(J.convert(_M))
	return{_C:tris,_L:O,'escala':A,_j:I,'velocidad':int(velocidad),'grados':M}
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
	from.BT3 import epck_BT3 as A
	try:return{_q:A.capas_esqueleto(obj),'huesos':A.esqueleto(obj),'canales':A.animacion(obj),_j:A.imagenes(obj)}
	except Exception:return
def capas_objetos(pck_origen,md_origen,frame=FRAME_OBJETOS,escalonar=_B):
	N='datos';G=pck_origen;import numpy as np;from.BT3 import epck_BT3 as B
	if G is _A or len(G.entries)<=ENTRADA_OBJETOS:return
	H=G.entries[ENTRADA_OBJETOS]
	if not H.size or not B.valido(H.data):return
	I=B.objetos(H.data);D=_instancias_objetos(md_origen)
	if not I or not D:return
	O=[_plantilla(A)for A in I];E,P={},{}
	for inst in D:E[int(inst[_y])]=E.get(int(inst[_y]),0)+1
	J,Q,K=[],{},[]
	for inst in D:
		k=int(inst[_y])-1;base=O[k]if 0<=k<len(O)else _A
		if base is _A or not base[_q]:continue
		L=base['huesos'];n=P.get(k,0);P[k]=n+1;f=int(frame)
		if escalonar and E.get(k+1,1)>1:R=max(1,int(B.duracion(I[k])));f=(f+n*R//E[k+1])%R
		S,Y=B.pose(_A,f,base['canales'],L)if L else(_A,_A);Z,a,b=inst[_Q];c,d,e=float(Z),-float(a),float(b);T=-math.radians(float(inst.get('giro',_D)or _D));U,V=math.cos(T),math.sin(T)
		for C in base[_q]:
			W=C.get(_V)
			if W is _A or not len(C[N]):continue
			M=W.convert(_M);clave=M.size,M.tobytes();F=Q.get(clave)
			if F is _A:F=len(J);Q[clave]=F;J.append(M)
			local=B.deformar(C,L,S,Y)if S is not _A else C[N][:,0:3];local=np.asarray(local,dtype=np.float64);x=local[:,0]*U-local[:,2]*V+c;y=local[:,1]+d;z=local[:,0]*V+local[:,2]*U+e;A=C[N];tris=[]
			for i in range(0,len(A)-2,3):
				X=tuple((float(x[i+n]),float(y[i+n]),float(z[i+n]),float(A[i+n][3]),float(A[i+n][4]),color_a_ttt((float(A[i+n][5])*OPACO_BT3,float(A[i+n][6])*OPACO_BT3,float(A[i+n][7])*OPACO_BT3,float(A[i+n][8])*OPACO_BT3)))for n in range(3))
				if len({p[:3]for p in X})==3:tris.append(X)
			if tris:K.append({_C:tris,_F:F,_K:int(inst.get(_K,-1))})
	if not K:return
	return{_q:K,_j:J,_AJ:len(D)}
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
	total=0
	for A in range(max(1,int(vueltas))):
		piezas,n=_despegar_una(piezas,hueco,celda,tope,grupos,por_grupo);total+=n
		if not n:break
	return piezas,total
def _componentes(tris):
	A={}
	def C(x):
		while A[x]!=x:A[x]=A[A[x]];x=A[x]
		return x
	D=[]
	for t in tris:
		B=[(round(v[0],3),round(v[1],3),round(v[2],3))for v in t];D.append(B)
		for k in B:A.setdefault(k,k)
		for k in B[1:]:
			E,F=C(B[0]),C(k)
			if E!=F:A[F]=E
	G={}
	for(i,B)in enumerate(D):G.setdefault(C(B[0]),[]).append(i)
	return list(G.values())
def _despegar_una(piezas,hueco,celda,tope,grupos,por_grupo=_E):
	S=grupos;D=celda;L,G,n={},{},0
	for B in sorted(g for g in piezas if S is _A or g in S):
		for(C,p)in enumerate(piezas[B]):
			for(H,E)in enumerate(_componentes(p[_C])):L[B,C,H]=n;n+=1;G[B,C,H]=E
	T,M={},[]
	for(clave,E)in G.items():
		tris=piezas[clave[0]][clave[1]][_C]
		for i in E:
			t=tris[i]
			if _horizontal(t)<HORIZ_CALCO:continue
			M.append((clave,t));I=t[0][0],t[1][0],t[2][0];J=t[0][2],t[1][2],t[2][2]
			if max(I)-min(I)>tope*100 or max(J)-min(J)>tope*100:continue
			for f in range(int(min(I)//D),int(max(I)//D)+1):
				for g in range(int(min(J)//D),int(max(J)//D)+1):T.setdefault((f,g),[]).append((clave,t))
	A,N,O={},{},{}
	for(k,l)in M:O[k]=O.get(k,0)+1
	for(k,t)in M:
		U=(t[0][0]+t[1][0]+t[2][0])/3.;V=(t[0][2]+t[1][2]+t[2][2])/3.;y=(t[0][1]+t[1][1]+t[2][1])/3.
		for(W,h)in T.get((int(U//D),int(V//D)),()):
			if W==k:continue
			X=_altura_en(h,U,V)
			if X is _A:continue
			K=X-y
			if not-hueco<K<hueco:continue
			if abs(K)<.0001:
				if L[k]<L[W]:continue
			elif K<0:continue
			Y=min(hueco-K,tope)
			if Y>A.get(k,_D):A[k]=Y
			N[k]=N.get(k,0)+1;break
	A={k:v for(k,v)in A.items()if N.get(k,0)>=max(1,int(O[k]*FRACCION_CALCO))};Z,P={},{}
	for(clave,E)in G.items():
		tris=piezas[clave[0]][clave[1]][_C];c=set()
		for i in E:
			for v in tris[i]:pos=round(v[0],3),round(v[1],3),round(v[2],3);c.add(pos);Z.setdefault((pos,clave[0]if por_grupo else 0),set()).add(clave)
		P[clave]=c
	Q,d={},{}
	for(m,R)in Z.items():
		if len(R)<2:continue
		e=[B for B in R if B in A];F=[B for B in R if B not in A]
		if not e or not F:continue
		for a in e:
			d.setdefault(a,set()).update(F)
			for b in F:Q[a,b]=Q.get((a,b),0)+1
	for(a,F)in d.items():
		if all(Q[a,b]<FRACCION_COSTURA*min(len(P[a]),len(P[b]))for b in F):A.pop(a,_A)
	if not A:return piezas,0
	for((B,C,H),j)in A.items():
		tris=list(piezas[B][C][_C])
		for i in G[B,C,H]:tris[i]=tuple((v[0],v[1]-j,v[2],v[3],v[4],v[5])for v in tris[i])
		piezas[B][C]=dict(piezas[B][C],tris=tris)
	return piezas,len(A)
ENTRADAS_CAMARA=2,3,4
def portar_camaras(pck_origen,escala=_H,entradas=ENTRADAS_CAMARA):
	D=escala;C=pck_origen;from.import cman as E;A={}
	if C is _A:return A
	for i in entradas:
		if i>=len(C.entries):continue
		e=C.entries[i]
		if e.size<E.HEAD or bytes(e.data[:3])!=b'CMA':continue
		if abs(float(D)-_H)<1e-09:A[i]=bytes(e.data);continue
		B=E.parse(bytes(e.data),'')
		if B is _A:continue
		for F in range(3):
			B.default[F]*=float(D)
			for k in B.channels.get(F,()):k.value*=float(D)
		A[i]=E.build(B)
	return A
TROZOS_DESTRUCT=4
FRAGS_DESTRUCT=5
def destructibles_origen(m_origen,md_origen,fmt=_I):from.import destructibles;return destructibles.collect(m_origen,md_origen)
def claves_rotas(m_origen,md_origen=_A):
	A=set()
	for B in destructibles_origen(m_origen,md_origen):
		for s in B.states:
			if s.slot!=0:A.update(tuple(k)for k in s.keys)
	return A
def _claves_estado(d,papeles=()):
	A=papeles;claves=[]
	for s in d.states:
		if s.slot==0 or A and s.role in A:claves.extend(s.keys)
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
		for k in _claves_estado(B):A[tuple(k)]=B.index
	for F in piezas:
		for p in piezas[F]:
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
		for k in _claves_estado(A):destino|=mapa.get(tuple(k),set())
		if not destino:continue
		tris=sum(len(piezas[g][i][_C])for(g,i)in destino);D.append({_K:A.index,'claves':sorted(destino),'centro':A.center,'radio':A.radius,_f:tris,_Y:len(destino),'fragmentos':len(A.fragments),'duracion':int(A.duration)})
	return D
CARAS_DESTRUCT=0
REDUCIR_TROZOS=40
MARGEN_SUBMALLA=4e1
LEJOS_SUBMALLA=3e2
def submallas_origen(m,destino=_G,mapear=_E):
	B=[]
	for z in m.sp2:
		for A in z.submeshes:
			if not A.mesh or not A.mesh.faces:continue
			tris,C=[],[]
			for f in A.mesh.faces:tris.append(tuple(tuple(float(A)for A in A.mesh.vertices[i][:3])for i in f.idx));C.append(mapear_bandera(f.flag,destino)if mapear else int(f.flag))
			B.append({'zona':z.index,_i:int(A.flag),_K:int(A.ex_ref),_C:tris,_a:C})
	return B
def _volumenes_ex(m,md_origen=_A):
	from.import destructibles;C={}
	for A in destructibles.collect(m,md_origen):
		tris=[]
		for(g,i)in A.state_keys:
			if 0<=g<len(m.groups)and 0<=i<len(m.groups[g].parts):tris.extend(malla.leer_parte(m,_I,m.groups[g].parts[i])or[])
		B=caja(tris)if tris else _A
		if B is not _A:C[A.index]=B[0][0],B[0][2],B[1][0],B[1][2]
		elif A.radius>0:D,F,E=A.center;C[A.index]=D-A.radius,E-A.radius,D+A.radius,E+A.radius
	return C
def _ex_por_posicion(bloque,volumenes):
	F=volumenes;A=caja(bloque[_C])
	if A is _A or not F:return
	G=(A[0][0]+A[1][0])*.5;H=(A[0][2]+A[1][2])*.5;D,E=[],[]
	for(B,(I,J,K,L))in F.items():
		dx=max(I-G,_D,G-K);M=max(J-H,_D,H-L);C=math.hypot(dx,M)
		if C<=MARGEN_SUBMALLA:D.append((max(_H,(K-I)*(L-J)),B))
		else:E.append((C,B))
	if D:return min(D)[1]
	if E:
		C,B=min(E)
		if C<=LEJOS_SUBMALLA:return B
def _asignar_submallas(bloques,volumenes,n_ex):
	A=bloques;refs={b[_K]for b in A};B=all(0<=r<n_ex for r in refs)and(len(refs)>1 or n_ex<=1);C={}
	for b in A:
		D=b[_K]if B else _ex_por_posicion(b,volumenes)
		if D is _A:continue
		C.setdefault(int(D),[]).append(b)
	return C,B
def _reducir_colision(tris,marcas,objetivo):
	from.import collision as C;B,A,origen=C.weld(tris,indices=_B);A,E,origen=C.filter_faces(B,A,_A,AREA_MIN_DESTRUCT,orient=_E,origen=origen);D=[marcas[i]for i in origen]
	if not A or len(A)<=objetivo:return[tuple(B[i]for i in f)for f in A],D
	F,G,I,H=decimar_colision(B,A,E,D,objetivo);return[tuple(F[i]for i in f)for f in G],H
AREA_MIN_DESTRUCT=.25
def colision_destructibles(m,md_origen=_A,destino=_G,caras=CARAS_DESTRUCT):
	H='caras_origen';E=caras;B=submallas_origen(m,destino);info={'submallas':len(B),_e:0,_W:0,H:0,_AC:_B}
	if not B:return{},info
	mapa,I=_asignar_submallas(B,_volumenes_ex(m,md_origen),len(m.ex));info[_AC]=I;C={}
	for(J,K)in mapa.items():
		F={}
		for b in K:G=F.setdefault(int(b[_i]),([],[]));G[0].extend(b[_C]);G[1].extend(b[_a])
		D=[]
		for(L,(tris,A))in sorted(F.items()):
			info[H]+=len(tris);tris,A=_reducir_colision(tris,A,E)if E else(tris,A)
			if not tris:continue
			info[_W]+=len(tris);D.append({_i:L,_C:tris,_a:A})
		if D:C[int(J)]=D
	info[_e]=len(C);return C,info
def trozos_origen(m_origen,mapa_tex,elegidos=_A):
	D=elegidos;A=m_origen;from.import destructibles as F;E={}
	for B in F.collect(A,_A):
		if D is not _A and B.index not in set(D):continue
		C=[]
		for f in B.fragments:
			tris=[]
			for(g,i)in f.keys:
				if not(0<=g<len(A.groups)and 0<=i<len(A.groups[g].parts)):continue
				p=A.groups[g].parts[i];tex=int(mapa_tex.get(p.tex_index,0))
				for t in malla.leer_parte(A,_I,p):tris.append((tex,tuple((v[0],v[1],v[2],v[3],v[4],_convertir_color(v[5],_G))for v in t)))
			pos=_D,_D,_D
			if f.rel is not _A and f.rel.keys:pos=tuple(float(x)for x in f.rel.keys[0].pos)
			if tris:C.append({_Q:pos,_C:tris})
		if C:E[B.index]=C
	return E
def estados_origen(m_origen,mapa_tex,elegidos=_A):
	D=elegidos;A=m_origen;from.import destructibles as F;E={}
	for B in F.collect(A,_A):
		if D is not _A and B.index not in set(D):continue
		C=[]
		for e in B.states:
			if e.slot==0:continue
			tris=[]
			for(g,i)in e.keys:
				if not(0<=g<len(A.groups)and 0<=i<len(A.groups[g].parts)):continue
				p=A.groups[g].parts[i];tex=int(mapa_tex.get(p.tex_index,0))
				for t in malla.leer_parte(A,_I,p):tris.append((tex,tuple((v[0],v[1],v[2],v[3],v[4],_convertir_color(v[5],_G))for v in t)))
			if tris:G=collections.Counter(g for(g,A)in e.keys);C.append({_o:int(e.slot),_t:int(e.kind),_d:G.most_common(1)[0][0],_C:tris})
		if C:E[B.index]=C
	return E
def _lote_partes(datos,bloques):
	from.import builder as D;b=bma7.parse(datos);A=D.plan_from(b)
	for B in bloques:
		E,F=B[_z];C=int(B.get(_d,2))
		if not 0<=C<len(A):C=2
		for p in B[_Y]:A[C].append({'src':_A,_g:p[_g],_F:p[_F],'node':E,_z:(E,F),_s:_A,'nuevo':_B})
	return D.build(b,A)
def _partes_de(tris,hueco=_D):
	B={}
	for(tex,A)in tris:
		if hueco:A=tuple((v[0],v[1]-hueco,v[2],v[3],v[4],v[5])for v in A)
		B.setdefault(tex,[]).append(A)
	return[{_g:malla.geometria(_G,A),_F:tex}for(tex,A)in sorted(B.items())]
def marcar_hueco(estados,piezas,hueco,grupos=_A,celda=_A):
	G=grupos;A=celda
	if G is _A:G=GRUPOS_CALCO
	if A is _A:A=CELDA_CALCO
	H,I={},[]
	for P in G:
		for p in piezas.get(P,()):
			for t in p[_C]:
				if _horizontal(t)<HORIZ_CALCO:continue
				B=t[0][0],t[1][0],t[2][0];C=t[0][2],t[1][2],t[2][2]
				if max(B)-min(B)>A*100 or max(C)-min(C)>A*100:I.append(t);continue
				for J in range(int(min(B)//A),int(max(B)//A)+1):
					for K in range(int(min(C)//A),int(max(C)//A)+1):H.setdefault((J,K),[]).append(t)
	Q=2.*hueco;R=2*max(1,int(round(hueco/PASO_Y)))+2
	for S in(estados or{}).values():
		for e in S:
			L,M=[],[]
			for(T,t)in e[_C]:
				if _horizontal(t)<HORIZ_CALCO:continue
				N=(t[0][0]+t[1][0]+t[2][0])/3.;O=(t[0][2]+t[1][2]+t[2][2])/3.;y=(t[0][1]+t[1][1]+t[2][1])/3.
				for U in list(H.get((int(N//A),int(O//A)),()))+I:
					F=_altura_en(U,N,O)
					if F is _A or abs(F-y)>=Q:continue
					(L if F>=y else M).append((y,F))
			E=_D
			for n in range(R):
				E=PASO_Y*n
				if all(round((y-E)/PASO_Y)<round(A/PASO_Y)for(y,A)in L)and all(round((y-E)/PASO_Y)!=round(A/PASO_Y)for(y,A)in M):break
			e['hueco']=E
			for(T,t)in e[_C]:
				if _horizontal(t)<HORIZ_CALCO:continue
				D=tuple((v[0],v[1]-E,v[2])+tuple(v[3:])for v in t);B=D[0][0],D[1][0],D[2][0];C=D[0][2],D[1][2],D[2][2]
				if max(B)-min(B)>A*100 or max(C)-min(C)>A*100:I.append(D);continue
				for J in range(int(min(B)//A),int(max(B)//A)+1):
					for K in range(int(min(C)//A),int(max(C)//A)+1):H.setdefault((J,K),[]).append(D)
	return estados
def _meter_piezas(datos,trozos,estados,reducir=_D):
	A=datos;from.import destruct_build as B,builder as J;b=bma7.parse(A,load_vertices=_E);K=next((g for g in range(len(b.groups))if J.node_for(b,g)==B.NODO_FRAGMENTOS),6);C,E=[],[]
	for(k,G)in enumerate(trozos or()):
		destino,L=B._sub_de(b,frag=k)
		if destino is _A:continue
		tris=G[_C]
		if reducir>_D:tris=B._reducir_malla(tris,int(len(tris)*(_H-min(.9,reducir))))
		C.append({_z:destino,_d:K,_Y:_partes_de(tris)});E.append((k,G[_Q]))
	F=[A for(A,B)in enumerate(b.ex[-1].slots)if B>0 and A>0]
	for e in estados or():
		H=int(e[_o])if int(e[_o])in F else F.pop(0)if F else _A
		if H is _A:continue
		destino,L=B._sub_de(b,slot=H)
		if destino is _A:continue
		C.append({_z:destino,_d:int(e.get(_d,2)),_Y:_partes_de(e[_C],float(e.get('hueco',_D)))})
	if not C:return A
	A=_lote_partes(A,C)
	if not E:return A
	b=bma7.parse(A,load_vertices=_E);M={t.offset:t for t in b.rel}
	for(k,pos)in E:
		N,I=B._sub_de(b,frag=k);D=M.get(I.rel_ptr)if I is not _A else _A
		if D is _A or D.n_keys!=1:continue
		A=destructibles.set_track(A,D,[(tuple(pos),D.keys[0].time)],0)
	return A
def _esferas_trozos(datos):
	A=datos;b=bma7.parse(A)
	if not b.ex:return A
	B=bytearray(A);C={p.record_off:p for p in b.parts};E={s.offset:s for n in b.sp1 for s in n.subs}
	for r in[A for x in b.ex for A in list(x.refs)+list(x.slots)]:
		s=E.get(r)
		if s is _A:continue
		D=geometry.sphere_of([C[x]for x in s.refs if x in C])
		if D:struct.pack_into('<4f',B,s.offset+12,*D)
	return bytes(B)
def portar_destructibles(datos,md,catalogo,elegidos=_A,trozos=TROZOS_DESTRUCT,avisar=_A,colisiones=_A,reducir=_D,reales=_A,estados=_A,cadena=_A):
	J=avisar;I=elegidos;B=md;A=datos;from.import destruct_build as K;L={};E=[A for A in catalogo if I is _A or A[_K]in set(I)]
	if not E:return A,B,0
	F=0
	for(n,C)in enumerate(E):
		b=bma7.parse(A);claves=[(g,i)for(g,i)in C['claves']if 0<=g<len(b.groups)and i<len(b.groups[g].parts)]
		if not claves:continue
		D=(reales or{}).get(C[_K]);G=(estados or{}).get(C[_K])
		try:
			M=tuple(sorted({0}|{int(e[_o])for e in G or()}))
			if D:A,H=K.create(b,_A,claves,B,trozos=0,colision=(colisiones or{}).get(C[_K]),reducir=reducir,frags=len(D),slots=M)
			else:A,H=K.create(b,_A,claves,B,trozos=trozos,colision=(colisiones or{}).get(C[_K]),reducir=reducir,slots=M)
			if D or G:A=_meter_piezas(A,D,G,reducir)
		except Exception:continue
		if H is not _A:B=H;N=bma7.parse(A,load_vertices=_E);L[C[_K]]=len(N.ex)-1
		F+=1
		if J:J((n+1)/float(len(E)))
	B=_escribir_cadena(B,cadena or{},L)
	if F:
		if reales or estados:A=_esferas_trozos(A)
		A=_compactar(A)
	return A,B,F
