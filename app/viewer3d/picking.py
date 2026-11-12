_B=None
_A=1.
import numpy as np
EPS=1e-07
def ray_from_screen(mvp,x,y,width,height):
	try:C=np.linalg.inv(np.asarray(mvp,dtype=np.float64).T)
	except np.linalg.LinAlgError:return
	D=x/max(1,width)*2.-_A;E=_A-y/max(1,height)*2.;A=[]
	for z in(-_A,_A):
		p=C@np.array([D,E,z,_A],dtype=np.float64)
		if abs(p[3])<1e-12:return
		A.append(p[:3]/p[3])
	B=A[1]-A[0];n=np.linalg.norm(B)
	if n<1e-12:return
	return A[0],B/n
def triangle_soup(scene):B=scene;v=B.vertices[:,0:3].astype(np.float64);A=B.indices.reshape(-1,3);return v[A[:,0]],v[A[:,1]],v[A[:,2]]
def visible_mask(scene,draws):
	mask=np.zeros(len(scene.indices)//3,dtype=bool)
	for A in draws:mask[A.start//3:(A.start+A.count)//3]=True
	return mask
def intersect(scene,soup,mask,origin,direction,cull=False):
	H='ij,ij->i';F,N,O=soup;I=N-F;J=O-F;K=np.cross(direction,J);D=np.einsum(H,I,K);A=mask&(np.abs(D)>EPS if not cull else D>EPS)
	if not A.any():return
	E=np.zeros_like(D);E[A]=_A/D[A];L=origin-F;G=np.einsum(H,L,K)*E;A&=(G>=-EPS)&(G<=_A+EPS)
	if not A.any():return
	M=np.cross(L,I);v=np.einsum('j,ij->i',direction,M)*E;A&=(v>=-EPS)&(G+v<=_A+EPS)
	if not A.any():return
	t=np.einsum(H,J,M)*E;A&=t>1e-05
	if not A.any():return
	B=np.where(A,t,np.inf);C=int(np.argmin(B));P=np.nonzero(B<=B[C]+max(B[C]*.0001,.001))[0];return C,float(B[C]),origin+direction*B[C],P,B
def candidates(scene,draws,mvp,x,y,width,height,soup=_B):
	G=draws;C=soup;B=scene;D=ray_from_screen(mvp,x,y,width,height)
	if D is _B or B is _B or B.indices is _B:return[]
	C=C if C is not _B else triangle_soup(B);H=intersect(B,C,visible_mask(B,G),D[0],D[1])
	if H is _B:return[]
	K,L,M,N,J=H;F=[];I=set()
	for A in G:
		a,b=A.start//3,(A.start+A.count)//3
		if b<=a:continue
		E=J[a:b];k=int(np.argmin(E))
		if not np.isfinite(E[k]):continue
		clave=A.part.group,A.part.index
		if clave in I:continue
		I.add(clave);F.append((A,float(E[k]),origin_point(D,E[k])))
	F.sort(key=lambda o:o[1]);return F
def origin_point(ray,t):return ray[0]+ray[1]*t
def pick(scene,draws,mvp,x,y,width,height,soup=_B):A=candidates(scene,draws,mvp,x,y,width,height,soup);return A[0]if A else _B
