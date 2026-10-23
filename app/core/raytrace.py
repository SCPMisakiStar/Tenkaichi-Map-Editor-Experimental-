_A=None
import sys,numpy as np
HOJA=12
PARALELO=.94
BLOQUE=49152
class BVH:
	def __init__(A,tri):B=tri;B=np.asarray(B,dtype=np.float32).reshape(-1,3,3);A.tri=B;A.v0=B[:,0];A.e1=B[:,1]-B[:,0];A.e2=B[:,2]-B[:,0];C=np.cross(A.e1,A.e2);D=np.linalg.norm(C,axis=1);A.nrm=C/np.maximum(D,1e-09)[:,_A];A._construir()
	def _construir(A):
		C=len(A.tri);N=A.tri.mean(axis=1);E=np.arange(C);B=[];limite=sys.getrecursionlimit();sys.setrecursionlimit(max(limite,12000))
		def G(ini,fin,prof=0):
			H=prof;D=fin;C=ini;I=E[C:D];J=A.tri[I].reshape(-1,3);K,L=J.min(axis=0),J.max(axis=0);F=len(B);B.append([K,L,-1,-1,C,D-C])
			if D-C<=HOJA or H>48:return F
			O=int(np.argmax(L-K));P=np.argsort(N[I][:,O],kind='stable');E[C:D]=I[P];M=(C+D)//2;Q=G(C,M,H+1);R=G(M,D,H+1);B[F][2],B[F][3],B[F][5]=Q,R,0;return F
		if C:G(0,C)
		else:B.append([np.zeros(3,np.float32),np.zeros(3,np.float32),-1,-1,0,0])
		sys.setrecursionlimit(limite);A.nmin=np.asarray([A[0]for A in B],dtype=np.float32);A.nmax=np.asarray([A[1]for A in B],dtype=np.float32);A.izq=np.asarray([A[2]for A in B],dtype=np.int32);A.der=np.asarray([A[3]for A in B],dtype=np.int32);A.ini=np.asarray([A[4]for A in B],dtype=np.int32);A.cnt=np.asarray([A[5]for A in B],dtype=np.int32);A.orden=E;A.nrm=A.nrm[E][np.argsort(E)]if False else A.nrm
	def _bloque(A,org,dirn,tmax,tmin,nrec=_A,tpar=_A):
		S=1.;L=org;K='ijk,ijk->ij';G=dirn;H=len(L);I=np.zeros(H,dtype=bool)
		if not len(A.tri):return I
		f=S/np.where(np.abs(G)<1e-09,1e-09,G);M=np.zeros((H,64),dtype=np.int32);tope=np.ones(H,dtype=np.int32);B=np.arange(H);g=np.arange(HOJA)
		while len(B):
			tope[B]-=1;D=M[B,tope[B]];h=A.nmin[D];i=A.nmax[D];T=L[B];U=f[B];V=(h-T)*U;W=(i-T)*U;j=np.maximum(np.minimum(V,W).max(axis=1),.0);k=np.minimum(np.maximum(V,W).min(axis=1),tmax[B]);X=j<=k;N=B[X];D=D[X]
			if len(N):
				J=A.cnt[D]>0;C=N[J]
				if len(C):
					Y=D[J];base=A.ini[Y];l=A.cnt[Y];m=np.minimum(base[:,_A]+g[_A,:],base[:,_A]+l[:,_A]-1);F=A.orden[m];p=np.cross(G[C][:,_A,:],A.e2[F]);Z=np.einsum(K,A.e1[F],p);O=np.abs(Z)>1e-12;P=np.where(O,S/np.where(O,Z,S),.0);a=L[C][:,_A,:]-A.v0[F];b=np.einsum(K,a,p)*P;c=np.cross(a,A.e1[F]);d=np.einsum(K,G[C][:,_A,:],c)*P;Q=np.einsum(K,A.e2[F],c)*P;R=O&(b>=-1e-06)&(d>=-1e-06)&(b+d<=1+1e-06);R&=(Q>tmin[C][:,_A])&(Q<tmax[C][:,_A])
					if nrec is not _A:n=np.abs(np.einsum('ijk,ik->ij',A.nrm[F],nrec[C]))>PARALELO;R&=~(n&(Q<tpar[C][:,_A]))
					o=R.any(axis=1);I[C[o]]=True
				E=N[~J]
				if len(E):e=D[~J];M[E,tope[E]]=A.izq[e];tope[E]+=1;M[E,tope[E]]=A.der[e];tope[E]+=1
			B=B[(tope[B]>0)&~I[B]]
		return I
	def ocluido(L,org,dirn,tmax,parar=_A,tmin=_A,nrec=_A,tpar=_A):
		J=parar;I=tmax;H=dirn;F=tpar;E=org;D=nrec;C=tmin;E=np.ascontiguousarray(E,dtype=np.float32);H=np.ascontiguousarray(H,dtype=np.float32);I=np.ascontiguousarray(I,dtype=np.float32);G=len(E)
		if C is _A:C=np.full(G,.001,dtype=np.float32)
		else:C=np.ascontiguousarray(C,dtype=np.float32)
		if D is not _A:D=np.ascontiguousarray(D,dtype=np.float32);F=np.ascontiguousarray(F,dtype=np.float32)
		K=np.zeros(G,dtype=bool)
		for A in range(0,G,BLOQUE):
			if J is not _A and J():return
			B=min(G,A+BLOQUE);K[A:B]=L._bloque(E[A:B],H[A:B],I[A:B],C[A:B],_A if D is _A else D[A:B],_A if F is _A else F[A:B])
		return K
