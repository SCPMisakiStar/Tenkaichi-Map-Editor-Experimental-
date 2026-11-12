_A=None
import sys,numpy as np
HOJA=12
PARALELO=.94
BLOQUE=49152
class BVH:
	def __init__(self,tri):A=tri;A=np.asarray(A,dtype=np.float32).reshape(-1,3,3);self.tri=A;self.v0=A[:,0];self.e1=A[:,1]-A[:,0];self.e2=A[:,2]-A[:,0];n=np.cross(self.e1,self.e2);B=np.linalg.norm(n,axis=1);self.nrm=n/np.maximum(B,1e-09)[:,_A];self._construir()
	def _construir(self):
		n=len(self.tri);L=self.tri.mean(axis=1);C=np.arange(n);A=[];limite=sys.getrecursionlimit();sys.setrecursionlimit(max(limite,12000))
		def E(ini,fin,prof=0):
			F=prof;B=ini;G=C[B:fin];H=self.tri[G].reshape(-1,3);I,J=H.min(axis=0),H.max(axis=0);D=len(A);A.append([I,J,-1,-1,B,fin-B])
			if fin-B<=HOJA or F>48:return D
			M=int(np.argmax(J-I));N=np.argsort(L[G][:,M],kind='stable');C[B:fin]=G[N];K=(B+fin)//2;a=E(B,K,F+1);b=E(K,fin,F+1);A[D][2],A[D][3],A[D][5]=a,b,0;return D
		if n:E(0,n)
		else:A.append([np.zeros(3,np.float32),np.zeros(3,np.float32),-1,-1,0,0])
		sys.setrecursionlimit(limite);self.nmin=np.asarray([x[0]for x in A],dtype=np.float32);self.nmax=np.asarray([x[1]for x in A],dtype=np.float32);self.izq=np.asarray([x[2]for x in A],dtype=np.int32);self.der=np.asarray([x[3]for x in A],dtype=np.int32);self.ini=np.asarray([x[4]for x in A],dtype=np.int32);self.cnt=np.asarray([x[5]for x in A],dtype=np.int32);self.orden=C;self.nrm=self.nrm[C][np.argsort(C)]if False else self.nrm
	def _bloque(self,org,dirn,tmax,tmin,nrec=_A,tpar=_A):
		P=1.;J=org;I='ijk,ijk->ij';F=dirn;n=len(J);G=np.zeros(n,dtype=bool)
		if not len(self.tri):return G
		Z=P/np.where(np.abs(F)<1e-09,1e-09,F);K=np.zeros((n,64),dtype=np.int32);tope=np.ones(n,dtype=np.int32);A=np.arange(n);col=np.arange(HOJA)
		while len(A):
			tope[A]-=1;C=K[A,tope[A]];a=self.nmin[C];b=self.nmax[C];Q=J[A];R=Z[A];t1=(a-Q)*R;S=(b-Q)*R;c=np.maximum(np.minimum(t1,S).max(axis=1),.0);d=np.minimum(np.maximum(t1,S).min(axis=1),tmax[A]);T=c<=d;L=A[T];C=C[T]
			if len(L):
				H=self.cnt[C]>0;B=L[H]
				if len(B):
					U=C[H];base=self.ini[U];num=self.cnt[U];e=np.minimum(base[:,_A]+col[_A,:],base[:,_A]+num[:,_A]-1);E=self.orden[e];p=np.cross(F[B][:,_A,:],self.e2[E]);V=np.einsum(I,self.e1[E],p);M=np.abs(V)>1e-12;N=np.where(M,P/np.where(M,V,P),.0);W=J[B][:,_A,:]-self.v0[E];X=np.einsum(I,W,p)*N;q=np.cross(W,self.e1[E]);v=np.einsum(I,F[B][:,_A,:],q)*N;t=np.einsum(I,self.e2[E],q)*N;O=M&(X>=-1e-06)&(v>=-1e-06)&(X+v<=1+1e-06);O&=(t>tmin[B][:,_A])&(t<tmax[B][:,_A])
					if nrec is not _A:f=np.abs(np.einsum('ijk,ik->ij',self.nrm[E],nrec[B]))>PARALELO;O&=~(f&(t<tpar[B][:,_A]))
					g=O.any(axis=1);G[B[g]]=True
				D=L[~H]
				if len(D):Y=C[~H];K[D,tope[D]]=self.izq[Y];tope[D]+=1;K[D,tope[D]]=self.der[Y];tope[D]+=1
			A=A[(tope[A]>0)&~G[A]]
		return G
	def ocluido(self,org,dirn,tmax,parar=_A,tmin=_A,nrec=_A,tpar=_A):
		H=parar;G=tmax;F=dirn;E=tpar;D=org;C=nrec;B=tmin;D=np.ascontiguousarray(D,dtype=np.float32);F=np.ascontiguousarray(F,dtype=np.float32);G=np.ascontiguousarray(G,dtype=np.float32);n=len(D)
		if B is _A:B=np.full(n,.001,dtype=np.float32)
		else:B=np.ascontiguousarray(B,dtype=np.float32)
		if C is not _A:C=np.ascontiguousarray(C,dtype=np.float32);E=np.ascontiguousarray(E,dtype=np.float32)
		I=np.zeros(n,dtype=bool)
		for A in range(0,n,BLOQUE):
			if H is not _A and H():return
			fin=min(n,A+BLOQUE);I[A:fin]=self._bloque(D[A:fin],F[A:fin],G[A:fin],B[A:fin],_A if C is _A else C[A:fin],_A if E is _A else E[A:fin])
		return I
