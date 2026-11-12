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
	A=np.asarray(luz['mira'],dtype=np.float64)-np.asarray(luz[_F],dtype=np.float64);n=float(np.linalg.norm(A))
	if n<1e-06:return np.array([_C,_C,-_B])
	return A/n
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
	for e in elevaciones:
		B,C=math.cos(math.radians(e)),math.sin(math.radians(e))
		for k in range(n_az):a=2.*math.pi*k/n_az;A.append((B*math.cos(a),B*math.sin(a),C))
	A.append((_C,_C,_B));return np.asarray(A,dtype=np.float64)
def _nnls(A,b,pasos=300):
	B=A.T@A;D=A.T@b;x=np.full(A.shape[1],max(float(b.mean()),1e-06)/A.shape[1]);C=float(np.linalg.eigvalsh(B).max())
	if C<=0:return x
	for E in range(pasos):x=np.maximum(x-(B@x-D)/C,_C)
	return x
def ajustar_original(motor,original,parar=_A):
	A=motor;A.preparar()
	while A.ao_n<6:
		if not A.muestra_ao(parar):return _A,_A
	C=np.clip(_B-A.ao_suma/A.ao_n,_C,_B)[A.mask];J=A.nrm[A.mask];E=_direcciones();lam=np.clip(J@E.T,_C,_A)*C[:,_A];K=np.concatenate([np.ones((len(C),1)),C[:,_A],lam],axis=1);obj=np.asarray(original,dtype=np.float64)[A.mask]/NEUTRO_F;D=np.stack([_nnls(K,obj[:,k])for k in range(3)],axis=1);F=np.clip(D[0]+D[1],_C,4.);G=float(max(F.max(),1e-06));L={_O:[int(round(255.*A/G))for A in F],_P:round(min(G,3.),3),_N:_B,_Q:.5,_H:_D,_I:_D};H=D[2:];fuerza=H.mean(axis=1);total=float(fuerza.sum());I=[]
	if total>1e-06:
		B=(E*fuerza[:,_A]).sum(axis=0);n=float(np.linalg.norm(B))
		if n>1e-06:B=B/n;col=(H*fuerza[:,_A]).sum(axis=0)/total;M=float(max(col.max(),1e-06));I.append((B,[int(round(255.*A/M))for A in col],round(float(np.clip(total*.55,.05,6.)),3)))
	return L,I
class Motor:
	def __init__(self,sc):
		A=sc;self.sc=A;self.pos=A.vertices[:,0:3].astype(np.float64)
		if hasattr(A,_R):del A._normales
		self.nrm=vpaint.normales(A).astype(np.float64);n=len(self.pos);self.mask=np.ones(n,dtype=bool);self.hoja=np.zeros(n,dtype=bool)
		for B in A.draws:
			if B.part.group==GRUPO_CIELO:self.mask[B.vert_start:B.vert_start+B.vert_count]=_E
			elif B.alpha:self.hoja[B.vert_start:B.vert_start+B.vert_count]=_D
		self.radio=max(_B,float(getattr(A,'focus_radius',_C)or _C))
		if self.radio<=_B:self.radio=float(A.radius)
		self.bias=self.radio*.002;self._espacio=_A;self._sesgo_usado=_A;self._lejos_usado=_E;C=getattr(A,'focus_center',_A);self.centro=np.asarray(C if C is not _A else A.center,dtype=np.float64);self.bvh=_A;self.caches=OrderedDict();self.ao_suma=np.zeros(n,dtype=np.float64);self.ao_n=0;self.rebote_arr=_A;self._reb_clave=_A;self._albedo=_A;self._suave=_A;self._suave_r=_C;self._rng=np.random.default_rng(12345)
	def espaciado(self):
		if self._espacio is not _A:return self._espacio
		I=max(self.radio*.0001,.0001);clave=np.round(self.pos/I).astype(np.int64);K,D,G=np.unique(clave,axis=0,return_inverse=_D,return_counts=_D);B=len(G);E=np.zeros((B,3))
		for k in range(3):E[:,k]=np.bincount(D,self.pos[:,k],B)/G
		F=D[self.sc.indices.reshape(-1,3)];A=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);A=A[A[:,0]!=A[:,1]];dist=np.linalg.norm(E[A[:,1]]-E[A[:,0]],axis=1);H=np.concatenate([A[:,0],A[:,1]]);J=np.concatenate([dist,dist]);n=np.maximum(np.bincount(H,_A,B),1);C=np.bincount(H,J,B)/n;C=np.where(C>1e-06,C,self.radio*.01);self._espacio=C[D];return self._espacio
	def sesgo(self,ajustes=_A):A=ajustes;k=_B if A is _A else float(A.get('sesgo',_B));return np.maximum(self.espaciado()*SESGO_ESPACIADO*k,self.radio*SESGO_MIN)
	def _grafo(self,radio):
		if self._suave is not _A and abs(self._suave_r-radio)<1e-06:return self._suave
		M=max(self.radio*.0001,.0001);clave=np.round(self.pos/M).astype(np.int64);R,E,F=np.unique(clave,axis=0,return_inverse=_D,return_counts=_D);B=len(F);G=np.zeros((B,3));C=np.zeros((B,3))
		for k in range(3):G[:,k]=np.bincount(E,self.pos[:,k],B)/F;C[:,k]=np.bincount(E,self.nrm[:,k],B)
		I=np.linalg.norm(C,axis=1);D=I>1e-09;C[D]/=I[D,_A];H=E[self.sc.indices.reshape(-1,3)];A=np.concatenate([H[:,[0,1]],H[:,[1,2]],H[:,[2,0]]]);A=A[A[:,0]!=A[:,1]];A=np.unique(np.sort(A,axis=1),axis=0);N=G[A[:,1]]-G[A[:,0]];dist=np.linalg.norm(N,axis=1);J=np.maximum(np.bincount(np.concatenate([A[:,0],A[:,1]]),np.concatenate([dist,dist]),B)/np.maximum(np.bincount(np.concatenate([A[:,0],A[:,1]]),_A,B),1),1e-06);O=np.maximum((J[A[:,0]]+J[A[:,1]])*.5*SUAVE_ESCALA,radio);P=np.clip(np.einsum(_G,C[A[:,0]],C[A[:,1]]),_C,_B);w=np.exp(-(dist/O)**2)*P**2;D=w>.0001;A,w=A[D],w[D];K=np.concatenate([A[:,0],A[:,1]]);Q=np.concatenate([A[:,1],A[:,0]]);L=np.concatenate([w,w]);total=np.bincount(K,L,B)+_B;self._suave=E,F,B,K,Q,L,total;self._suave_r=radio;return self._suave
	def suavizar(self,val,fuerza):
		B=val
		if fuerza<=_C:return B
		radio=self.radio*SUAVE_RADIO;F,J,D,K,L,M,total=self._grafo(radio);E=int(np.ceil(fuerza*SUAVE_PASOS));G=np.clip(fuerza*SUAVE_PASOS-(E-1),_C,_B);H=B.ndim==1;v=B[:,_A]if H else B;A=np.empty((D,v.shape[1]))
		for k in range(v.shape[1]):A[:,k]=np.bincount(F,v[:,k],D)/J
		I=A
		for N in range(E):
			C=np.empty_like(A)
			for k in range(A.shape[1]):C[:,k]=(np.bincount(K,M*A[L,k],D)+A[:,k])/total
			if N==E-1 and G<_B:C=A+(C-A)*G
			A=C;I=A
		out=I[F];return out[:,0]if H else out
	def _casters(self,lejos):
		B=self.sc;tope=self.radio*LEJOS_MARGEN;tris=[]
		for A in B.draws:
			if A.part.group in GRUPOS_SIN_SOMBRA:continue
			if A.alpha:continue
			v=self.pos[A.vert_start:A.vert_start+A.vert_count]
			if not len(v):continue
			if not lejos:
				dx=max(self.centro[0]-v[:,0].max(),v[:,0].min()-self.centro[0],_C);C=max(self.centro[1]-v[:,1].max(),v[:,1].min()-self.centro[1],_C)
				if(dx*dx+C*C)**.5>tope:continue
			D=B.indices[A.start:A.start+A.count];tris.append(self.pos[D].reshape(-1,3,3))
		if not tris:return np.zeros((0,3,3),dtype=np.float32)
		return np.concatenate(tris,axis=0).astype(np.float32)
	def preparar(self,ajustes=_A):
		A=bool((ajustes or{}).get(_S,_E))
		if self.bvh is _A or A!=self._lejos_usado:self.bvh=BVH(self._casters(A));self._lejos_usado=A
	def albedo(self):
		if self._albedo is not _A:return self._albedo
		B=self.sc;C=np.full((len(self.pos),3),.72,dtype=np.float64);D={}
		for A in B.draws:
			if A.tex<0 or A.tex>=len(B.images):continue
			E=B.images[A.tex]
			if E is _A:continue
			if A.tex not in D:D[A.tex]=np.asarray(E.convert('RGB'),dtype=np.float64)/255.
			arr=D[A.tex];F,w=arr.shape[0],arr.shape[1];G=B.vertices[A.vert_start:A.vert_start+A.vert_count,3:5];H=np.clip(G[:,0]%_B*w,0,w-1).astype(np.int64);I=np.clip(G[:,1]%_B*F,0,F-1).astype(np.int64);C[A.vert_start:A.vert_start+A.vert_count]=arr[I,H]
		self._albedo=C;return C
	def contribucion(self,luz):
		A=luz;I=float(A.get(_J,_B));col=np.asarray(A['color'],dtype=np.float64)/255.*I;E=A[_K]
		if E=='sol':D=_dir(A);lam=self._difusa(self.nrm@-D);B=lam;C=np.repeat(-D[_A,:],len(self.pos),axis=0);dist=np.full(len(self.pos),self.radio*4.);return col[_A,:]*B[:,_A],B,C,dist
		origen=np.asarray(A[_F],dtype=np.float64);J=max(_B,float(A.get(_T,4e2)));C=origen[_A,:]-self.pos;dist=np.maximum(np.linalg.norm(C,axis=1),1e-06);C=C/dist[:,_A];lam=self._difusa(np.einsum(_G,self.nrm,C));K=np.clip(_B-(dist/J)**2,_C,_A)**2;B=lam*K
		if E=='foco':D=_dir(A);F=max(5.,min(12e1,float(A.get(_U,45.))));G=math.cos(math.radians(F*.5));L=math.cos(math.radians(F*.5)*.7);H=np.clip((-C@D-G)/max(L-G,1e-06),_C,_B);B=B*H*H
		elif E=='area':D=_dir(A);B=B*np.clip(-C@D,_C,_A)
		return col[_A,:]*B[:,_A],B,C,dist
	def _difusa(self,cos):
		A=cos;lam=np.clip(A,_C,_A)
		if not self.hoja.any():return lam
		w=FOLLAJE_ENVOLVENTE;B=np.clip((A+w)/(_B+w),_C,_B);C=FOLLAJE_TRASLUZ*np.clip(-A,_C,_B);return np.where(self.hoja,np.minimum(B+C,_B),lam)
	@staticmethod
	def clave(luz):A=luz;return A[_K],tuple(round(float(v),2)for v in A[_F]),tuple(round(float(v),2)for v in A['mira']),round(float(A.get('radio',8.)),2),round(float(A.get(_T,4e2)),1),round(float(A.get(_U,45.)),1),round(float(A.get('ancho',12e1)),1),round(float(A.get('alto',12e1)),1)
	def vis_de(self,luz):
		if not luz.get(_L,_D):return
		A=self.caches.get(self.clave(luz))
		if A is _A or A[1]<=0:return
		return A[0]/A[1]
	def _objetivo(self,luz,rng):
		B=rng;A=luz;C=A[_K];origen=np.asarray(A[_F],dtype=np.float64)
		if C=='area':D=_dir(A);E,v=_base(D);return origen+E*((B.random()-.5)*float(A['ancho']))+v*((B.random()-.5)*float(A['alto']))
		r=float(A.get('radio',8.))
		if r<=0:return origen
		p=B.normal(size=3);p/=max(np.linalg.norm(p),1e-09);return origen+p*r*B.random()
	def muestra_sombra(self,luz,parar=_A,ajustes=_A):
		H=ajustes;B=luz;self.preparar(H);clave=self.clave(B);Q,M,R,dist=self.contribucion(B);A=np.nonzero(self.mask&(M>1e-06))[0];E=self.caches.get(clave);N=E[0]if E is not _A else np.zeros(len(self.pos));C=E[1]if E is not _A else 0
		if not len(A):self._guardar(clave,np.full(len(self.pos),float(C+1)),C+1);return _D
		b=self.sesgo(H)[A]
		if B[_K]=='sol':I=-_dir(B);O,v=_base(I);a=self._rng.normal(size=2)*SOL_SUAVE;G=I+O*a[0]+v*a[1];G/=np.linalg.norm(G);F=np.repeat(G[_A,:].astype(np.float32),len(A),axis=0);D=np.full(len(A),self.radio*4.,dtype=np.float32)
		else:destino=self._objetivo(B,self._rng);J=destino[_A,:]-self.pos[A];D=np.maximum(np.linalg.norm(J,axis=1),1e-06);F=(J/D[:,_A]).astype(np.float32)
		b=b*_rasante(self.nrm[A],F);P=self.pos[A]+self.nrm[A]*b[:,_A]+F*b[:,_A];D=np.maximum(D-b*2.,.001).astype(np.float32);K=self.bvh.ocluido(P,F,D,parar,b.astype(np.float32),self.nrm[A],(self.espaciado()[A]*PARALELO_DIST).astype(np.float32))
		if K is _A:return _E
		L=np.full(len(self.pos),float(C+1));L[A]=N[A]*(C>0)+(~K).astype(np.float64);self._guardar(clave,L,C+1);return _D
	def _guardar(self,clave,suma,n):
		self.caches[clave]=suma,n;self.caches.move_to_end(clave)
		while len(self.caches)>MAX_CACHES:self.caches.popitem(last=_E)
	def muestra_ao(self,parar=_A,ajustes=_A):
		F=ajustes;self.preparar(F);A=np.nonzero(self.mask)[0];b=self.sesgo(F)[A];D=self._rng.normal(size=(len(A),3));D/=np.linalg.norm(D,axis=1)[:,_A];B=self.nrm[A]+D*.999;E=np.linalg.norm(B,axis=1);C=E<1e-06
		if C.any():B[C]=self.nrm[A][C];E[C]=_B
		B=(B/E[:,_A]).astype(np.float32);b=b*_rasante(self.nrm[A],B);H=self.pos[A]+self.nrm[A]*b[:,_A]+B*b[:,_A];I=np.maximum(self.radio*AO_RADIO,b*3.).astype(np.float32);G=self.bvh.ocluido(H,B,I,parar,b.astype(np.float32),self.nrm[A],(self.espaciado()[A]*PARALELO_DIST).astype(np.float32))
		if G is _A:return _E
		self.ao_suma=self.ao_suma.copy();self.ao_suma[A]+=G.astype(np.float64);self.ao_n+=1;return _D
	def termino_ao(self,ajustes):
		if not ajustes.get(_H,_D)or self.ao_n<=0:return np.ones(len(self.pos))
		A=self.ao_suma/self.ao_n;fuerza=np.where(self.hoja,AO_FUERZA*FOLLAJE_AO,AO_FUERZA);return np.clip(_B-fuerza*A,_C,_B)
	def _directa_total(self,luces):
		out=np.zeros((len(self.pos),3),dtype=np.float64)
		for A in luces:
			if not A.get(_M,_D)or float(A.get(_J,1))<=0:continue
			B,D,E,F=self.contribucion(A);C=self.vis_de(A)
			if C is not _A:B=B*C[:,_A]
			out+=B
		return out
	def _clave_rebote(self,luces,ajustes):return tuple((self.clave(A),round(float(A.get(_J,_B)),3),tuple(int(A)for A in A['color']),bool(A.get(_M,_D)),bool(A.get(_L,_D)))for A in luces),self.ao_n,bool(ajustes.get(_H,_D))
	def calcular_rebote(self,luces,ajustes,parar=_A):
		G=parar;F=ajustes;E=luces;clave=self._clave_rebote(E,F)
		if self.rebote_arr is not _A and clave==self._reb_clave:return _D
		N=np.random.default_rng(abs(hash(clave))%2**32);B=self._directa_total(E);H=B.mean(axis=1)*self.mask;total=float(H.sum())
		if total<=1e-09:self.rebote_arr=np.zeros((len(self.pos),3),dtype=np.float64);self._reb_clave=clave;return _D
		p=H/total;A=N.choice(len(self.pos),size=min(VPL_N,int((p>0).sum())),replace=_E,p=p);O=self.albedo();P=self.pos[A]+self.nrm[A]*self.sesgo(F)[A][:,_A];Q=self.nrm[A];R=B[A]*O[A];S=(self.radio*REBOTE_ESCALA)**2;out=np.zeros((len(self.pos),3),dtype=np.float64);I=8192
		for C in range(0,len(self.pos),I):
			if G is not _A and G():return _E
			fin=min(len(self.pos),C+I);D=P[_A,:,:]-self.pos[C:fin,_A,:];J=np.einsum('ijk,ijk->ij',D,D);T=_B/np.sqrt(np.maximum(J,1e-06));K=D*T[:,:,_A];U=np.clip(np.einsum('ijk,ik->ij',K,self.nrm[C:fin]),_C,_A);V=np.clip(-np.einsum('ijk,jk->ij',K,Q),_C,_A);w=U*V/(J+S);out[C:fin]=w@R
		L=self.mask&(out.max(axis=1)>0);W=float(B[self.mask].mean())if self.mask.any()else _C;M=float(out[L].mean())if L.any()else _C;k=REBOTE_NIVEL*W/M if M>1e-12 else _C;tope=REBOTE_TOPE*float(np.percentile(B[self.mask],99))if self.mask.any()else _C;self.rebote_arr=np.minimum(out*k,max(tope,_C));self._reb_clave=clave;return _D
	def compuesto(self,luces,ajustes):
		A=ajustes;C=self.termino_ao(A);B=np.asarray(A.get(_O,(46,50,58)),dtype=np.float64)/255.;B=B*float(A.get(_P,_B));out=B[_A,:]*C[:,_A];out=out+self._directa_total(luces)
		if A.get(_I,_D)and self.rebote_arr is not _A:out=out+self.rebote_arr*C[:,_A]
		D=float(A.get(_Q,.5))
		if D>_C:out=self.suavizar(out,D)
		out*=float(A.get(_N,_B));return np.clip(out,_C,_A)
	def abertura(self,ajustes=_A,parar=_A):
		C=ajustes;self.preparar(C);B=np.nonzero(self.mask)[0];b=self.sesgo(C)[B];F=np.random.default_rng(777);D=np.zeros((len(B),2));G=np.full(len(B),self.radio*2.5,dtype=np.float32)
		for(lado,H)in((0,_B),(1,-_B)):
			n=self.nrm[B]*H
			for J in range(ORIENT_RAYOS):
				A=F.normal(size=(len(B),3));A/=np.linalg.norm(A,axis=1)[:,_A];firma=np.einsum(_G,A,n);A=np.where(firma[:,_A]<0,-A,A).astype(np.float32);I=self.pos[B]+n*b[:,_A]+A*b[:,_A];E=self.bvh.ocluido(I,A,G,parar,b.astype(np.float32))
				if E is _A:return _A,_A
				D[:,lado]+=~E
		return B,D
	def calibrar(self,original,luces,ajustes):
		base=dict(ajustes);base[_N]=_B;A=self.compuesto(luces,base)[self.mask]*NEUTRO_F;obj=np.asarray(original,dtype=np.float64)[self.mask];B=float((A*A).sum())
		if B<=1e-09:return
		return float(np.clip(float((A*obj).sum())/B,.2,4.))
	def pendientes(self,luces):
		B=0
		for A in luces:
			if not A.get(_M,_D)or not A.get(_L,_D):continue
			C=self.caches.get(self.clave(A));n=C[1]if C is not _A else 0;B+=max(0,SOMBRA_MUESTRAS-n)
		return B
	def trabajar(self,luces,ajustes,emitir,parar,sombras=_A,ao=_A):
		E=sombras;D=emitir;C=parar;B=luces;A=ajustes;E=SOMBRA_MUESTRAS if E is _A else int(E);F=AO_MUESTRAS if ao is _A else int(ao);G=round(float(A.get('sesgo',_B)),3);M=bool(A.get(_S,_E))
		if self._sesgo_usado is not _A and G!=self._sesgo_usado or M!=self._lejos_usado:self.caches.clear();self.ao_suma=np.zeros(len(self.pos));self.ao_n=0;self.rebote_arr=_A;self._reb_clave=_A;F=max(F,AO_MUESTRAS)
		self._sesgo_usado=G;self.preparar(A)
		if C():return
		H=[A for A in B if A.get(_M,_D)and A.get(_L,_D)and float(A.get(_J,1))>0]
		for I in range(E):
			J=_E
			for K in H:
				L=self.caches.get(self.clave(K));n=L[1]if L is not _A else 0
				if n>I:continue
				if not self.muestra_sombra(K,C,A):return
				J=_D
				if C():return
			if J:D(self.compuesto(B,A),f"Sombras · pasada {I+1} de {E}")
		if A.get(_I,_D)and H:
			if not self.calcular_rebote(B,A,C):return
			D(self.compuesto(B,A),'Rebote de color')
		if A.get(_H,_D):
			while self.ao_n<F:
				if not self.muestra_ao(C,A):return
				D(self.compuesto(B,A),f"Oclusión ambiental · {self.ao_n} de {F}")
				if C():return
		if A.get(_I,_D):
			if not self.calcular_rebote(B,A,C):return
			D(self.compuesto(B,A),'Rebote de color aplicado')
		D(self.compuesto(B,A),'Iluminación completa')
def tiras_invertidas(m,sc,parar=_A):
	A=sc
	if hasattr(A,_R):del A._normales
	H=Motor(A);C,D=H.abertura(_A,parar)
	if C is _A:return _A,_A
	E=np.zeros(len(A.vertices));E[C]=D[:,1]-D[:,0];F=[];mask=np.zeros(len(A.vertices),dtype=bool)
	for p in m.parts:
		G=A.by_part.get((p.group,p.index))
		if G is _A:continue
		B=G.vert_start
		for(I,s)in enumerate(p.dl.strips):
			n=len(s.vertices)
			if n and p.group!=GRUPO_CIELO and E[B:B+n].mean()>ORIENT_MARGEN:F.append((p.group,p.index,I));mask[B:B+n]=_D
			B+=n
	return F,mask
def voltear_tiras(m,tiras):
	C={tuple(t)for t in tiras};D=builder.plan_from(m);E=0
	for(H,g)in enumerate(m.groups):
		for(I,p)in enumerate(g.parts):
			if not any((p.group,p.index,i)in C for i in range(len(p.dl.strips))):continue
			F=[]
			for(i,J)in enumerate(p.dl.strips):
				A=[(v.raw_uv[0],v.raw_uv[1],v.raw_color,v.raw_pos[0],v.raw_pos[1],v.raw_pos[2])for v in J.vertices]
				if(p.group,p.index,i)in C and len(A)>=3:
					A=list(reversed(A))
					if len(A)%2==0:A=[A[0]]+A
					E+=1
				F.append(A)
			D[H][I]['dl']=displaylist.write_dl(F,p.dl.bbox or _A)
	B=builder.build(m,D);G=compactor.compact(bma7.parse(B))
	if not compactor.verify(bma7.parse(B),bma7.parse(G)):B=G
	return B,E
