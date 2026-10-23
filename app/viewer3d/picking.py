_B=None
_A=1.
import numpy as np
EPS=1e-07
def ray_from_screen(mvp,x,y,width,height):
	try:D=np.linalg.inv(np.asarray(mvp,dtype=np.float64).T)
	except np.linalg.LinAlgError:return
	E=x/max(1,width)*2.-_A;F=_A-y/max(1,height)*2.;A=[]
	for G in(-_A,_A):
		p=D@np.array([E,F,G,_A],dtype=np.float64)
		if abs(p[3])<1e-12:return
		A.append(p[:3]/p[3])
	B=A[1]-A[0];C=np.linalg.norm(B)
	if C<1e-12:return
	return A[0],B/C
def triangle_soup(scene):C=scene;A=C.vertices[:,0:3].astype(np.float64);B=C.indices.reshape(-1,3);return A[B[:,0]],A[B[:,1]],A[B[:,2]]
def visible_mask(scene,draws):
	B=np.zeros(len(scene.indices)//3,dtype=bool)
	for A in draws:B[A.start//3:(A.start+A.count)//3]=True
	return B
def intersect(scene,soup,mask,origin,direction,cull=False):
	J=origin;I='ij,ij->i';F=direction;G,R,S=soup;K=R-G;L=S-G;M=np.cross(F,L);D=np.einsum(I,K,M);A=mask&(np.abs(D)>EPS if not cull else D>EPS)
	if not A.any():return
	E=np.zeros_like(D);E[A]=_A/D[A];N=J-G;H=np.einsum(I,N,M)*E;A&=(H>=-EPS)&(H<=_A+EPS)
	if not A.any():return
	O=np.cross(N,K);P=np.einsum('j,ij->i',F,O)*E;A&=(P>=-EPS)&(H+P<=_A+EPS)
	if not A.any():return
	Q=np.einsum(I,L,O)*E;A&=Q>1e-05
	if not A.any():return
	B=np.where(A,Q,np.inf);C=int(np.argmin(B));T=np.nonzero(B<=B[C]+max(B[C]*.0001,.001))[0];return C,float(B[C]),J+F*B[C],T,B
def candidates(scene,draws,mvp,x,y,width,height,soup=_B):
	H=draws;C=soup;B=scene;D=ray_from_screen(mvp,x,y,width,height)
	if D is _B or B is _B or B.indices is _B:return[]
	C=C if C is not _B else triangle_soup(B);I=intersect(B,C,visible_mask(B,H),D[0],D[1])
	if I is _B:return[]
	N,O,P,Q,M=I;F=[];J=set()
	for A in H:
		K,L=A.start//3,(A.start+A.count)//3
		if L<=K:continue
		E=M[K:L];G=int(np.argmin(E))
		if not np.isfinite(E[G]):continue
		clave=A.part.group,A.part.index
		if clave in J:continue
		J.add(clave);F.append((A,float(E[G]),origin_point(D,E[G])))
	F.sort(key=lambda o:o[1]);return F
def origin_point(ray,t):return ray[0]+ray[1]*t
def pick(scene,draws,mvp,x,y,width,height,soup=_B):A=candidates(scene,draws,mvp,x,y,width,height,soup);return A[0]if A else _B
