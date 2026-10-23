_U='angulo'
_T='alcance'
_S='sombra_lejana'
_R='_normales'
_Q='suavizado'
_P='intensidad_ambiente'
_O='ambiente'
_N='exposicion'
_M='activa'
_L='sombra'
_K='tipo'
_J='energia'
_I='rebote'
_H='oclusion'
_G='ij,ij->i'
_F='pos'
_E=False
_D=True
_C=.0
_B=1.
_A=None
import math
from collections import OrderedDict
import numpy as np
from.import vpaint,bma7,builder,compactor,displaylist
from.raytrace import BVH
NEUTRO_F=143./255.
GRUPO_CIELO=0
GRUPOS_SIN_SOMBRA=0,7
SOMBRA_MUESTRAS=16
AO_MUESTRAS=12
AO_RADIO=.1
AO_FUERZA=.72
SOL_SUAVE=.035
SESGO_ESPACIADO=.75
RASANTE_MAX=8.
PARALELO_DIST=3.
LEJOS_MARGEN=1.3
ORIENT_RAYOS=8
ORIENT_MARGEN=2.
SESGO_MIN=.0015
SUAVE_RADIO=.012
SUAVE_ESCALA=1.25
SUAVE_PASOS=14
VPL_N=110
REBOTE_ESCALA=.35
REBOTE_NIVEL=.22
REBOTE_TOPE=.55
MAX_CACHES=32
BLANCO=1.7
FOLLAJE_ENVOLVENTE=.7
FOLLAJE_TRASLUZ=.45
FOLLAJE_AO=.3
def _dir(luz):
	A=np.asarray(luz['mira'],dtype=np.float64)-np.asarray(luz[_F],dtype=np.float64);B=float(np.linalg.norm(A))
	if B<1e-06:return np.array([_C,_C,-_B])
	return A/B
def _rasante(nrm,dirn):A=np.abs(np.einsum(_G,nrm,dirn));return np.clip(_B/np.maximum(A,.001),_B,RASANTE_MAX)
def _base(d):B=np.array([_C,_C,_B])if abs(d[2])<.95 else np.array([_B,_C,_C]);A=np.cross(B,d);A/=max(np.linalg.norm(A),1e-09);return A,np.cross(d,A)
SOMBRA_FINAL=SOMBRA_MUESTRAS
AO_FINAL=AO_MUESTRAS
def _tono(val):A=val;return np.clip(A*(_B+A/(BLANCO*BLANCO))/(_B+A),_C,_B)
def _niveles(compuesto):B=_tono(np.asarray(compuesto,dtype=np.float64)*NEUTRO_F);A=np.clip(np.rint((B*255.-15.)/16.),_C,15.);A=np.where(B>.02,np.maximum(A,_B),_C);return A.astype(np.int32)
def a_colores(luz):A=_niveles(luz);return(np.where(A==0,0,A<<4|15)/255.).astype(np.float32)
def hornear(compuesto):A=_niveles(compuesto);return np.where(A==0,0,A<<4|15).astype(np.uint8)
def _direcciones(n_az=12,elevaciones=(15.,35.,55.,75.)):
	A=[]
	for B in elevaciones:
		C,E=math.cos(math.radians(B)),math.sin(math.radians(B))
		for F in range(n_az):D=2.*math.pi*F/n_az;A.append((C*math.cos(D),C*math.sin(D),E))
	A.append((_C,_C,_B));return np.asarray(A,dtype=np.float64)
def _nnls(A,b,pasos=300):
	C=A.T@A;E=A.T@b;B=np.full(A.shape[1],max(float(b.mean()),1e-06)/A.shape[1]);D=float(np.linalg.eigvalsh(C).max())
	if D<=0:return B
	for F in range(pasos):B=np.maximum(B-(C@B-E)/D,_C)
	return B
def ajustar_original(motor,original,parar=_A):
	A=motor;A.preparar()
	while A.ao_n<6:
		if not A.muestra_ao(parar):return _A,_A
	C=np.clip(_B-A.ao_suma/A.ao_n,_C,_B)[A.mask];M=A.nrm[A.mask];F=_direcciones();N=np.clip(M@F.T,_C,_A)*C[:,_A];O=np.concatenate([np.ones((len(C),1)),C[:,_A],N],axis=1);P=np.asarray(original,dtype=np.float64)[A.mask]/NEUTRO_F;D=np.stack([_nnls(O,P[:,A])for A in range(3)],axis=1);G=np.clip(D[0]+D[1],_C,4.);H=float(max(G.max(),1e-06));Q={_O:[int(round(255.*A/H))for A in G],_P:round(min(H,3.),3),_N:_B,_Q:.5,_H:_D,_I:_D};I=D[2:];fuerza=I.mean(axis=1);E=float(fuerza.sum());J=[]
	if E>1e-06:
		B=(F*fuerza[:,_A]).sum(axis=0);K=float(np.linalg.norm(B))
		if K>1e-06:B=B/K;L=(I*fuerza[:,_A]).sum(axis=0)/E;R=float(max(L.max(),1e-06));J.append((B,[int(round(255.*A/R))for A in L],round(float(np.clip(E*.55,.05,6.)),3)))
	return Q,J
class Motor:
	def __init__(A,sc):
		B=sc;A.sc=B;A.pos=B.vertices[:,0:3].astype(np.float64)
		if hasattr(B,_R):del B._normales
		A.nrm=vpaint.normales(B).astype(np.float64);D=len(A.pos);A.mask=np.ones(D,dtype=bool);A.hoja=np.zeros(D,dtype=bool)
		for C in B.draws:
			if C.part.group==GRUPO_CIELO:A.mask[C.vert_start:C.vert_start+C.vert_count]=_E
			elif C.alpha:A.hoja[C.vert_start:C.vert_start+C.vert_count]=_D
		A.radio=max(_B,float(getattr(B,'focus_radius',_C)or _C))
		if A.radio<=_B:A.radio=float(B.radius)
		A.bias=A.radio*.002;A._espacio=_A;A._sesgo_usado=_A;A._lejos_usado=_E;E=getattr(B,'focus_center',_A);A.centro=np.asarray(E if E is not _A else B.center,dtype=np.float64);A.bvh=_A;A.caches=OrderedDict();A.ao_suma=np.zeros(D,dtype=np.float64);A.ao_n=0;A.rebote_arr=_A;A._reb_clave=_A;A._albedo=_A;A._suave=_A;A._suave_r=_C;A._rng=np.random.default_rng(12345)
	def espaciado(A):
		if A._espacio is not _A:return A._espacio
		K=max(A.radio*.0001,.0001);clave=np.round(A.pos/K).astype(np.int64);N,E,H=np.unique(clave,axis=0,return_inverse=_D,return_counts=_D);C=len(H);F=np.zeros((C,3))
		for I in range(3):F[:,I]=np.bincount(E,A.pos[:,I],C)/H
		G=E[A.sc.indices.reshape(-1,3)];B=np.concatenate([G[:,[0,1]],G[:,[1,2]],G[:,[2,0]]]);B=B[B[:,0]!=B[:,1]];dist=np.linalg.norm(F[B[:,1]]-F[B[:,0]],axis=1);J=np.concatenate([B[:,0],B[:,1]]);L=np.concatenate([dist,dist]);M=np.maximum(np.bincount(J,_A,C),1);D=np.bincount(J,L,C)/M;D=np.where(D>1e-06,D,A.radio*.01);A._espacio=D[E];return A._espacio
	def sesgo(A,ajustes=_A):B=ajustes;C=_B if B is _A else float(B.get('sesgo',_B));return np.maximum(A.espaciado()*SESGO_ESPACIADO*C,A.radio*SESGO_MIN)
	def _grafo(B,radio):
		if B._suave is not _A and abs(B._suave_r-radio)<1e-06:return B._suave
		P=max(B.radio*.0001,.0001);clave=np.round(B.pos/P).astype(np.int64);V,G,I=np.unique(clave,axis=0,return_inverse=_D,return_counts=_D);C=len(I);J=np.zeros((C,3));D=np.zeros((C,3))
		for H in range(3):J[:,H]=np.bincount(G,B.pos[:,H],C)/I;D[:,H]=np.bincount(G,B.nrm[:,H],C)
		L=np.linalg.norm(D,axis=1);E=L>1e-09;D[E]/=L[E,_A];K=G[B.sc.indices.reshape(-1,3)];A=np.concatenate([K[:,[0,1]],K[:,[1,2]],K[:,[2,0]]]);A=A[A[:,0]!=A[:,1]];A=np.unique(np.sort(A,axis=1),axis=0);Q=J[A[:,1]]-J[A[:,0]];dist=np.linalg.norm(Q,axis=1);M=np.maximum(np.bincount(np.concatenate([A[:,0],A[:,1]]),np.concatenate([dist,dist]),C)/np.maximum(np.bincount(np.concatenate([A[:,0],A[:,1]]),_A,C),1),1e-06);R=np.maximum((M[A[:,0]]+M[A[:,1]])*.5*SUAVE_ESCALA,radio);S=np.clip(np.einsum(_G,D[A[:,0]],D[A[:,1]]),_C,_B);F=np.exp(-(dist/R)**2)*S**2;E=F>.0001;A,F=A[E],F[E];N=np.concatenate([A[:,0],A[:,1]]);T=np.concatenate([A[:,1],A[:,0]]);O=np.concatenate([F,F]);U=np.bincount(N,O,C)+_B;B._suave=G,I,C,N,T,O,U;B._suave_r=radio;return B._suave
	def suavizar(H,val,fuerza):
		C=val
		if fuerza<=_C:return C
		radio=H.radio*SUAVE_RADIO;I,M,E,N,O,P,Q=H._grafo(radio);F=int(np.ceil(fuerza*SUAVE_PASOS));J=np.clip(fuerza*SUAVE_PASOS-(F-1),_C,_B);K=C.ndim==1;G=C[:,_A]if K else C;A=np.empty((E,G.shape[1]))
		for B in range(G.shape[1]):A[:,B]=np.bincount(I,G[:,B],E)/M
		L=A
		for R in range(F):
			D=np.empty_like(A)
			for B in range(A.shape[1]):D[:,B]=(np.bincount(N,P*A[O,B],E)+A[:,B])/Q
			if R==F-1 and J<_B:D=A+(D-A)*J
			A=D;L=A
		out=L[I];return out[:,0]if K else out
	def _casters(A,lejos):
		D=A.sc;tope=A.radio*LEJOS_MARGEN;tris=[]
		for B in D.draws:
			if B.part.group in GRUPOS_SIN_SOMBRA:continue
			if B.alpha:continue
			C=A.pos[B.vert_start:B.vert_start+B.vert_count]
			if not len(C):continue
			if not lejos:
				E=max(A.centro[0]-C[:,0].max(),C[:,0].min()-A.centro[0],_C);F=max(A.centro[1]-C[:,1].max(),C[:,1].min()-A.centro[1],_C)
				if(E*E+F*F)**.5>tope:continue
			G=D.indices[B.start:B.start+B.count];tris.append(A.pos[G].reshape(-1,3,3))
		if not tris:return np.zeros((0,3,3),dtype=np.float32)
		return np.concatenate(tris,axis=0).astype(np.float32)
	def preparar(A,ajustes=_A):
		B=bool((ajustes or{}).get(_S,_E))
		if A.bvh is _A or B!=A._lejos_usado:A.bvh=BVH(A._casters(B));A._lejos_usado=B
	def albedo(B):
		if B._albedo is not _A:return B._albedo
		C=B.sc;D=np.full((len(B.pos),3),.72,dtype=np.float64);E={}
		for A in C.draws:
			if A.tex<0 or A.tex>=len(C.images):continue
			G=C.images[A.tex]
			if G is _A:continue
			if A.tex not in E:E[A.tex]=np.asarray(G.convert('RGB'),dtype=np.float64)/255.
			F=E[A.tex];H,I=F.shape[0],F.shape[1];J=C.vertices[A.vert_start:A.vert_start+A.vert_count,3:5];K=np.clip(J[:,0]%_B*I,0,I-1).astype(np.int64);L=np.clip(J[:,1]%_B*H,0,H-1).astype(np.int64);D[A.vert_start:A.vert_start+A.vert_count]=F[L,K]
		B._albedo=D;return D
	def contribucion(D,luz):
		A=luz;L=float(A.get(_J,_B));H=np.asarray(A['color'],dtype=np.float64)/255.*L;F=A[_K]
		if F=='sol':E=_dir(A);G=D._difusa(D.nrm@-E);B=G;C=np.repeat(-E[_A,:],len(D.pos),axis=0);dist=np.full(len(D.pos),D.radio*4.);return H[_A,:]*B[:,_A],B,C,dist
		origen=np.asarray(A[_F],dtype=np.float64);M=max(_B,float(A.get(_T,4e2)));C=origen[_A,:]-D.pos;dist=np.maximum(np.linalg.norm(C,axis=1),1e-06);C=C/dist[:,_A];G=D._difusa(np.einsum(_G,D.nrm,C));N=np.clip(_B-(dist/M)**2,_C,_A)**2;B=G*N
		if F=='foco':E=_dir(A);I=max(5.,min(12e1,float(A.get(_U,45.))));J=math.cos(math.radians(I*.5));O=math.cos(math.radians(I*.5)*.7);K=np.clip((-C@E-J)/max(O-J,1e-06),_C,_B);B=B*K*K
		elif F=='area':E=_dir(A);B=B*np.clip(-C@E,_C,_A)
		return H[_A,:]*B[:,_A],B,C,dist
	def _difusa(B,cos):
		A=cos;C=np.clip(A,_C,_A)
		if not B.hoja.any():return C
		D=FOLLAJE_ENVOLVENTE;E=np.clip((A+D)/(_B+D),_C,_B);F=FOLLAJE_TRASLUZ*np.clip(-A,_C,_B);return np.where(B.hoja,np.minimum(E+F,_B),C)
	@staticmethod
	def clave(luz):A=luz;return A[_K],tuple(round(float(A),2)for A in A[_F]),tuple(round(float(A),2)for A in A['mira']),round(float(A.get('radio',8.)),2),round(float(A.get(_T,4e2)),1),round(float(A.get(_U,45.)),1),round(float(A.get('ancho',12e1)),1),round(float(A.get('alto',12e1)),1)
	def vis_de(B,luz):
		if not luz.get(_L,_D):return
		A=B.caches.get(B.clave(luz))
		if A is _A or A[1]<=0:return
		return A[0]/A[1]
	def _objetivo(H,luz,rng):
		B=rng;A=luz;D=A[_K];origen=np.asarray(A[_F],dtype=np.float64)
		if D=='area':E=_dir(A);F,G=_base(E);return origen+F*((B.random()-.5)*float(A['ancho']))+G*((B.random()-.5)*float(A['alto']))
		C=float(A.get('radio',8.))
		if C<=0:return origen
		p=B.normal(size=3);p/=max(np.linalg.norm(p),1e-09);return origen+p*C*B.random()
	def muestra_sombra(A,luz,parar=_A,ajustes=_A):
		J=ajustes;D=luz;A.preparar(J);clave=A.clave(D);U,P,V,dist=A.contribucion(D);B=np.nonzero(A.mask&(P>1e-06))[0];G=A.caches.get(clave);Q=G[0]if G is not _A else np.zeros(len(A.pos));E=G[1]if G is not _A else 0
		if not len(B):A._guardar(clave,np.full(len(A.pos),float(E+1)),E+1);return _D
		C=A.sesgo(J)[B]
		if D[_K]=='sol':K=-_dir(D);R,S=_base(K);L=A._rng.normal(size=2)*SOL_SUAVE;I=K+R*L[0]+S*L[1];I/=np.linalg.norm(I);H=np.repeat(I[_A,:].astype(np.float32),len(B),axis=0);F=np.full(len(B),A.radio*4.,dtype=np.float32)
		else:destino=A._objetivo(D,A._rng);M=destino[_A,:]-A.pos[B];F=np.maximum(np.linalg.norm(M,axis=1),1e-06);H=(M/F[:,_A]).astype(np.float32)
		C=C*_rasante(A.nrm[B],H);T=A.pos[B]+A.nrm[B]*C[:,_A]+H*C[:,_A];F=np.maximum(F-C*2.,.001).astype(np.float32);N=A.bvh.ocluido(T,H,F,parar,C.astype(np.float32),A.nrm[B],(A.espaciado()[B]*PARALELO_DIST).astype(np.float32))
		if N is _A:return _E
		O=np.full(len(A.pos),float(E+1));O[B]=Q[B]*(E>0)+(~N).astype(np.float64);A._guardar(clave,O,E+1);return _D
	def _guardar(A,clave,suma,n):
		A.caches[clave]=suma,n;A.caches.move_to_end(clave)
		while len(A.caches)>MAX_CACHES:A.caches.popitem(last=_E)
	def muestra_ao(A,parar=_A,ajustes=_A):
		H=ajustes;A.preparar(H);B=np.nonzero(A.mask)[0];D=A.sesgo(H)[B];F=A._rng.normal(size=(len(B),3));F/=np.linalg.norm(F,axis=1)[:,_A];C=A.nrm[B]+F*.999;G=np.linalg.norm(C,axis=1);E=G<1e-06
		if E.any():C[E]=A.nrm[B][E];G[E]=_B
		C=(C/G[:,_A]).astype(np.float32);D=D*_rasante(A.nrm[B],C);J=A.pos[B]+A.nrm[B]*D[:,_A]+C*D[:,_A];K=np.maximum(A.radio*AO_RADIO,D*3.).astype(np.float32);I=A.bvh.ocluido(J,C,K,parar,D.astype(np.float32),A.nrm[B],(A.espaciado()[B]*PARALELO_DIST).astype(np.float32))
		if I is _A:return _E
		A.ao_suma=A.ao_suma.copy();A.ao_suma[B]+=I.astype(np.float64);A.ao_n+=1;return _D
	def termino_ao(A,ajustes):
		if not ajustes.get(_H,_D)or A.ao_n<=0:return np.ones(len(A.pos))
		B=A.ao_suma/A.ao_n;fuerza=np.where(A.hoja,AO_FUERZA*FOLLAJE_AO,AO_FUERZA);return np.clip(_B-fuerza*B,_C,_B)
	def _directa_total(B,luces):
		out=np.zeros((len(B.pos),3),dtype=np.float64)
		for A in luces:
			if not A.get(_M,_D)or float(A.get(_J,1))<=0:continue
			C,E,F,G=B.contribucion(A);D=B.vis_de(A)
			if D is not _A:C=C*D[:,_A]
			out+=C
		return out
	def _clave_rebote(B,luces,ajustes):return tuple((B.clave(A),round(float(A.get(_J,_B)),3),tuple(int(A)for A in A['color']),bool(A.get(_M,_D)),bool(A.get(_L,_D)))for A in luces),B.ao_n,bool(ajustes.get(_H,_D))
	def calcular_rebote(A,luces,ajustes,parar=_A):
		I=parar;H=ajustes;G=luces;clave=A._clave_rebote(G,H)
		if A.rebote_arr is not _A and clave==A._reb_clave:return _D
		Q=np.random.default_rng(abs(hash(clave))%2**32);C=A._directa_total(G);J=C.mean(axis=1)*A.mask;K=float(J.sum())
		if K<=1e-09:A.rebote_arr=np.zeros((len(A.pos),3),dtype=np.float64);A._reb_clave=clave;return _D
		p=J/K;B=Q.choice(len(A.pos),size=min(VPL_N,int((p>0).sum())),replace=_E,p=p);R=A.albedo();S=A.pos[B]+A.nrm[B]*A.sesgo(H)[B][:,_A];T=A.nrm[B];U=C[B]*R[B];V=(A.radio*REBOTE_ESCALA)**2;out=np.zeros((len(A.pos),3),dtype=np.float64);L=8192
		for D in range(0,len(A.pos),L):
			if I is not _A and I():return _E
			E=min(len(A.pos),D+L);F=S[_A,:,:]-A.pos[D:E,_A,:];M=np.einsum('ijk,ijk->ij',F,F);W=_B/np.sqrt(np.maximum(M,1e-06));N=F*W[:,:,_A];X=np.clip(np.einsum('ijk,ik->ij',N,A.nrm[D:E]),_C,_A);Y=np.clip(-np.einsum('ijk,jk->ij',N,T),_C,_A);Z=X*Y/(M+V);out[D:E]=Z@U
		O=A.mask&(out.max(axis=1)>0);a=float(C[A.mask].mean())if A.mask.any()else _C;P=float(out[O].mean())if O.any()else _C;b=REBOTE_NIVEL*a/P if P>1e-12 else _C;tope=REBOTE_TOPE*float(np.percentile(C[A.mask],99))if A.mask.any()else _C;A.rebote_arr=np.minimum(out*b,max(tope,_C));A._reb_clave=clave;return _D
	def compuesto(B,luces,ajustes):
		A=ajustes;D=B.termino_ao(A);C=np.asarray(A.get(_O,(46,50,58)),dtype=np.float64)/255.;C=C*float(A.get(_P,_B));out=C[_A,:]*D[:,_A];out=out+B._directa_total(luces)
		if A.get(_I,_D)and B.rebote_arr is not _A:out=out+B.rebote_arr*D[:,_A]
		E=float(A.get(_Q,.5))
		if E>_C:out=B.suavizar(out,E)
		out*=float(A.get(_N,_B));return np.clip(out,_C,_A)
	def abertura(B,ajustes=_A,parar=_A):
		E=ajustes;B.preparar(E);C=np.nonzero(B.mask)[0];D=B.sesgo(E)[C];I=np.random.default_rng(777);F=np.zeros((len(C),2));J=np.full(len(C),B.radio*2.5,dtype=np.float32)
		for(lado,K)in((0,_B),(1,-_B)):
			G=B.nrm[C]*K
			for M in range(ORIENT_RAYOS):
				A=I.normal(size=(len(C),3));A/=np.linalg.norm(A,axis=1)[:,_A];firma=np.einsum(_G,A,G);A=np.where(firma[:,_A]<0,-A,A).astype(np.float32);L=B.pos[C]+G*D[:,_A]+A*D[:,_A];H=B.bvh.ocluido(L,A,J,parar,D.astype(np.float32))
				if H is _A:return _A,_A
				F[:,lado]+=~H
		return C,F
	def calibrar(A,original,luces,ajustes):
		base=dict(ajustes);base[_N]=_B;B=A.compuesto(luces,base)[A.mask]*NEUTRO_F;D=np.asarray(original,dtype=np.float64)[A.mask];C=float((B*B).sum())
		if C<=1e-09:return
		return float(np.clip(float((B*D).sum())/C,.2,4.))
	def pendientes(B,luces):
		C=0
		for A in luces:
			if not A.get(_M,_D)or not A.get(_L,_D):continue
			D=B.caches.get(B.clave(A));E=D[1]if D is not _A else 0;C+=max(0,SOMBRA_MUESTRAS-E)
		return C
	def trabajar(A,luces,ajustes,emitir,parar,sombras=_A,ao=_A):
		F=sombras;E=emitir;D=parar;C=luces;B=ajustes;F=SOMBRA_MUESTRAS if F is _A else int(F);G=AO_MUESTRAS if ao is _A else int(ao);H=round(float(B.get('sesgo',_B)),3);N=bool(B.get(_S,_E))
		if A._sesgo_usado is not _A and H!=A._sesgo_usado or N!=A._lejos_usado:A.caches.clear();A.ao_suma=np.zeros(len(A.pos));A.ao_n=0;A.rebote_arr=_A;A._reb_clave=_A;G=max(G,AO_MUESTRAS)
		A._sesgo_usado=H;A.preparar(B)
		if D():return
		I=[A for A in C if A.get(_M,_D)and A.get(_L,_D)and float(A.get(_J,1))>0]
		for J in range(F):
			K=_E
			for L in I:
				M=A.caches.get(A.clave(L));O=M[1]if M is not _A else 0
				if O>J:continue
				if not A.muestra_sombra(L,D,B):return
				K=_D
				if D():return
			if K:E(A.compuesto(C,B),f"Sombras · pasada {J+1} de {F}")
		if B.get(_I,_D)and I:
			if not A.calcular_rebote(C,B,D):return
			E(A.compuesto(C,B),'Rebote de color')
		if B.get(_H,_D):
			while A.ao_n<G:
				if not A.muestra_ao(D,B):return
				E(A.compuesto(C,B),f"Oclusión ambiental · {A.ao_n} de {G}")
				if D():return
		if B.get(_I,_D):
			if not A.calcular_rebote(C,B,D):return
			E(A.compuesto(C,B),'Rebote de color aplicado')
		E(A.compuesto(C,B),'Iluminación completa')
def tiras_invertidas(m,sc,parar=_A):
	A=sc
	if hasattr(A,_R):del A._normales
	J=Motor(A);D,E=J.abertura(_A,parar)
	if D is _A:return _A,_A
	F=np.zeros(len(A.vertices));F[D]=E[:,1]-E[:,0];G=[];H=np.zeros(len(A.vertices),dtype=bool)
	for p in m.parts:
		I=A.by_part.get((p.group,p.index))
		if I is _A:continue
		B=I.vert_start
		for(K,L)in enumerate(p.dl.strips):
			C=len(L.vertices)
			if C and p.group!=GRUPO_CIELO and F[B:B+C].mean()>ORIENT_MARGEN:G.append((p.group,p.index,K));H[B:B+C]=_D
			B+=C
	return G,H
def voltear_tiras(m,tiras):
	C={tuple(A)for A in tiras};D=builder.plan_from(m);E=0
	for(H,I)in enumerate(m.groups):
		for(J,p)in enumerate(I.parts):
			if not any((p.group,p.index,A)in C for A in range(len(p.dl.strips))):continue
			F=[]
			for(K,L)in enumerate(p.dl.strips):
				A=[(A.raw_uv[0],A.raw_uv[1],A.raw_color,A.raw_pos[0],A.raw_pos[1],A.raw_pos[2])for A in L.vertices]
				if(p.group,p.index,K)in C and len(A)>=3:
					A=list(reversed(A))
					if len(A)%2==0:A=[A[0]]+A
					E+=1
				F.append(A)
			D[H][J]['dl']=displaylist.write_dl(F,p.dl.bbox or _A)
	B=builder.build(m,D);G=compactor.compact(bma7.parse(B))
	if not compactor.verify(bma7.parse(B),bma7.parse(G)):B=G
	return B,E
