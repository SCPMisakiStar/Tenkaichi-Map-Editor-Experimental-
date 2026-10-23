_D=True
_C=False
_B=None
_A=.0
import math,numpy as np
BOX='cubo'
PLANE='plano'
SPHERE='esfera'
CAPSULE='capsula'
CYLINDER='cilindro'
DOME='domo'
DISC='circulo'
RAMP='rampa'
MESH='malla'
CLIP='recorte'
LABELS={BOX:'Cubo',PLANE:'Plano',SPHERE:'Esfera',CAPSULE:'Cápsula',CYLINDER:'Cilindro',DOME:'Domo',DISC:'Plano circular',RAMP:'Rampa',MESH:'Malla',CLIP:'Recorte'}
REDONDOS=SPHERE,CAPSULE,CYLINDER,DOME
CLIP_SEGMENTS=32
SEGMENTS=8
RINGS=3
DOME_SEGMENTS=8
DOME_RINGS=2
DISC_SEGMENTS=16
def _box():A=[(-.5,-.5,-.5),(.5,-.5,-.5),(.5,.5,-.5),(-.5,.5,-.5),(-.5,-.5,.5),(.5,-.5,.5),(.5,.5,.5),(-.5,.5,.5)];B=[(0,2,1),(0,3,2),(4,5,6),(4,6,7),(0,1,5),(0,5,4),(1,2,6),(1,6,5),(2,3,7),(2,7,6),(3,0,4),(3,4,7)];return A,B
def _plane():A=[(-.5,-.5,_A),(.5,-.5,_A),(.5,.5,_A),(-.5,.5,_A)];return A,[(0,1,2),(0,2,3)]
def _sphere(stretch=_A):
	D=stretch;E=[(_A,_A,.5+D)]
	for F in range(1,RINGS+1):
		H=math.pi*F/(RINGS+1);G=math.cos(H)*.5;I=math.sin(H)*.5;G+=D if G>0 else-D
		for A in range(SEGMENTS):B=2*math.pi*A/SEGMENTS;E.append((math.cos(B)*I,math.sin(B)*I,G))
	E.append((_A,_A,-.5-D));L=len(E)-1;C=[]
	for A in range(SEGMENTS):C.append((0,1+A,1+(A+1)%SEGMENTS))
	for F in range(RINGS-1):
		base=1+F*SEGMENTS;J=base+SEGMENTS
		for A in range(SEGMENTS):B=base+A;M=base+(A+1)%SEGMENTS;N=J+A;K=J+(A+1)%SEGMENTS;C.append((B,N,K));C.append((B,K,M))
	last=1+(RINGS-1)*SEGMENTS
	for A in range(SEGMENTS):C.append((L,last+(A+1)%SEGMENTS,last+A))
	return E,C
def _capsule():
	F=.25;C=[];B=[]
	def G(rad,z):
		base=len(C)
		for B in range(SEGMENTS):A=2*math.pi*B/SEGMENTS;C.append((math.cos(A)*rad,math.sin(A)*rad,z))
		return base
	C.append((_A,_A,.5))
	for H in range(1,RINGS+1):D=math.pi/2*H/RINGS;B.append(G(math.sin(D)*.25,F+math.cos(D)*.25))
	B.append(G(.25,-F))
	for H in range(RINGS-1,0,-1):D=math.pi/2*H/RINGS;B.append(G(math.sin(D)*.25,-F-math.cos(D)*.25))
	C.append((_A,_A,-.5));fondo=len(C)-1;E=[]
	for A in range(SEGMENTS):E.append((0,B[0]+A,B[0]+(A+1)%SEGMENTS))
	for I in range(len(B)-1):
		J,K=B[I],B[I+1]
		for A in range(SEGMENTS):L=J+A;O=J+(A+1)%SEGMENTS;P=K+A;M=K+(A+1)%SEGMENTS;E.append((L,P,M));E.append((L,M,O))
	N=B[-1]
	for A in range(SEGMENTS):E.append((fondo,N+(A+1)%SEGMENTS,N+A))
	return C,E
def _cylinder(segments=SEGMENTS):
	A=segments;C=[]
	for B in range(A):D=2*math.pi*B/A;C.append((math.cos(D)*.5,math.sin(D)*.5,.5))
	for B in range(A):D=2*math.pi*B/A;C.append((math.cos(D)*.5,math.sin(D)*.5,-.5))
	G=len(C);C.append((_A,_A,.5));H=len(C);C.append((_A,_A,-.5));E=[]
	for B in range(A):F=(B+1)%A;E.append((G,B,F));E.append((H,A+F,A+B));E.append((B,A+B,A+F));E.append((B,A+F,F))
	return C,E
def _dome(segments=DOME_SEGMENTS,rings=DOME_RINGS):
	E=rings;A=segments;F=[(_A,_A,.5)]
	for G in range(1,E+1):
		H=math.pi*.5*G/E;M=math.cos(H)*.5;I=math.sin(H)*.5
		for B in range(A):C=2*math.pi*B/A;F.append((math.cos(C)*I,math.sin(C)*I,M))
	N=len(F);F.append((_A,_A,_A));D=[]
	for B in range(A):D.append((0,1+B,1+(B+1)%A))
	for G in range(E-1):
		base=1+G*A;J=base+A
		for B in range(A):C=base+B;O=base+(B+1)%A;P=J+B;K=J+(B+1)%A;D.append((C,P,K));D.append((C,K,O))
	L=1+(E-1)*A
	for B in range(A):D.append((N,L+(B+1)%A,L+B))
	return F,D
def _disc(segments=DISC_SEGMENTS):
	A=segments;B=[(_A,_A,_A)]
	for D in range(A):C=2*math.pi*D/A;B.append((math.cos(C)*.5,math.sin(C)*.5,_A))
	E=[(0,1+B,1+(B+1)%A)for B in range(A)];return B,E
def _ramp():A=[(-.5,-.5,-.5),(.5,-.5,-.5),(.5,.5,-.5),(-.5,.5,-.5),(.5,-.5,.5),(.5,.5,.5)];B=[(0,2,1),(0,3,2),(0,4,5),(0,5,3),(1,2,5),(1,5,4),(0,1,4),(3,5,2)];return A,B
def unit_mesh(kind):
	if kind==BOX:return _box()
	if kind==RAMP:return _ramp()
	if kind==PLANE:return _plane()
	if kind==SPHERE:return _sphere(_A)
	if kind==CAPSULE:return _capsule()
	if kind==CYLINDER:return _cylinder()
	if kind==DOME:return _dome()
	if kind==DISC:return _disc()
	if kind==CLIP:return _cylinder(CLIP_SEGMENTS)
	return[],[]
class Brush:
	__slots__='kind','name','pos','size','rot','visible','tris','surface','home','user','firma','pegada','crudo','_cache','_clave','_hilos','_hclave'
	def __init__(A,kind,name,pos,size,rot=_B,tris=_B,surface=2):A.kind=kind;A.name=name;A.pos=list(pos);A.size=list(size);A.rot=list(rot or(_A,_A,_A));A.visible=_D;A.tris=tris if tris is not _B else base_tris(kind);A.surface=int(surface);A.home=list(A.pos),list(A.size),list(A.rot);A.user=_D;A.firma=_B;A.pegada=_C;A.crudo=_C;A._cache=_B;A._clave=_B;A._hilos=_B;A._hclave=_B
	def reset(A,channel):
		B=channel
		if not A.home:return _C
		pos,size,C=A.home
		if B=='move':A.pos=list(pos)
		elif B=='scale':A.size=list(size)
		else:A.rot=list(C)
		return _D
	def matrix(J):A,B,C=[math.radians(A)for A in J.rot];D,E=math.cos(A),math.sin(A);F,G=math.cos(B),math.sin(B);H,I=math.cos(C),math.sin(C);K=np.array([[1,0,0],[0,D,-E],[0,E,D]],dtype=np.float64);L=np.array([[F,0,G],[0,1,0],[-G,0,F]],dtype=np.float64);M=np.array([[H,-I,0],[I,H,0],[0,0,1]],dtype=np.float64);return M@L@K
	def triangles(A):
		clave=tuple(A.pos),tuple(A.size),tuple(A.rot),id(A.tris)
		if A._clave==clave and A._cache is not _B:return A._cache
		out=A._triangulos();A._cache=out;A._clave=clave;return out
	def _triangulos(A):
		if A.tris is _B or not len(A.tris):
			if A.kind!=CLIP:return[]
			C,D=unit_mesh(A.kind);m=A.matrix();E=np.asarray(A.size,dtype=np.float64);p=np.asarray(A.pos,dtype=np.float64);B=[tuple(m@(np.asarray(A,dtype=np.float64)*E)+p)for A in C];return[(B[A],B[C],B[D])for(A,C,D)in D]
		F=np.asarray(A.tris,dtype=np.float64);B=F*np.asarray(A.size,dtype=np.float64);B=B@A.matrix().T+np.asarray(A.pos,dtype=np.float64);return[tuple(tuple(A)for A in A)for A in B]
	def local_to_world(A,puntos):B=np.asarray(puntos,dtype=np.float64);return B*np.asarray(A.size,dtype=np.float64)@A.matrix().T+np.asarray(A.pos,dtype=np.float64)
	def world_to_local(B,puntos):C=np.asarray(puntos,dtype=np.float64)-np.asarray(B.pos,dtype=np.float64);C=C@B.matrix();A=np.asarray(B.size,dtype=np.float64);A=np.where(np.abs(A)<1e-09,1e-09,A);return C/A
	def bounds(B):
		tris=B.triangles()
		if not tris:return np.zeros(3),np.zeros(3)
		A=np.asarray([B for A in tris for B in A],dtype=np.float64);return A.min(axis=0),A.max(axis=0)
	def center(A):return list(A.pos)
def base_tris(kind):
	if kind in(MESH,CLIP):return
	C,B=unit_mesh(kind)
	if not B:return
	A=np.asarray(C,dtype=np.float64);return np.asarray([[A[B],A[C],A[D]]for(B,C,D)in B],dtype=np.float64)
def firma_de(tris):
	if tris is _B or not len(tris):return 0,_A
	A=np.asarray(tris,dtype=np.float64);return int(A.shape[0]),round(float(A.sum()),3)
def intacta(brush):
	A=brush
	if A.firma is _B:return _C
	pos,size,B=A.home
	if list(A.pos)!=list(pos)or list(A.size)!=list(size)or list(A.rot)!=list(B):return _C
	return A.firma==firma_de(A.tris)
def is_default(brush):
	A=brush;base=base_tris(A.kind)
	if base is _B or A.tris is _B:return base is _B and A.tris is _B
	B=np.asarray(A.tris,dtype=np.float64);return B.shape==base.shape and bool(np.allclose(B,base,atol=1e-09))
def centered(tris):A=np.asarray(tris,dtype=np.float64);B=A.reshape(-1,3);C=(B.min(axis=0)+B.max(axis=0))*.5;return A-C,C.tolist()
def wire_segments(brush):
	A=brush
	if A.kind==CLIP:return np.asarray(_clip_wire(A),dtype=np.float32)
	clave=tuple(A.pos),tuple(A.size),tuple(A.rot),id(A.tris)
	if A._hclave==clave and A._hilos is not _B:return A._hilos
	C=np.asarray(A.triangles(),dtype=np.float64)
	if not len(C):D=np.zeros((0,3),dtype=np.float32)
	else:
		G=np.stack([C,C[:,[1,2,0],:]],axis=2).reshape(-1,2,3);B=np.round(G,3);E=B[:,0,:]-B[:,1,:];F=np.zeros(len(E),dtype=np.int8)
		for H in(2,1,0):F=np.where(E[:,H]!=0,np.sign(E[:,H]).astype(np.int8),F)
		I=F>0;J=np.where(I[:,_B],B[:,1,:],B[:,0,:]);K=np.where(I[:,_B],B[:,0,:],B[:,1,:]);M,L=np.unique(np.concatenate([J,K],1),axis=0,return_index=_D);D=G[np.sort(L)].reshape(-1,3).astype(np.float32)
	A._hilos=D;A._hclave=clave;return D
def _clip_wire(brush):
	E=brush;A=abs(E.size[0])*.5;C=abs(E.size[2])*.5;F,G,B=E.pos;out=[]
	for H in(B-C,B+C,B):
		for D in range(CLIP_SEGMENTS):I=2*math.pi*D/CLIP_SEGMENTS;J=2*math.pi*(D+1)/CLIP_SEGMENTS;out.append((F+math.cos(I)*A,G+math.sin(I)*A,H));out.append((F+math.cos(J)*A,G+math.sin(J)*A,H))
	for D in range(0,CLIP_SEGMENTS,4):K=2*math.pi*D/CLIP_SEGMENTS;L,M=F+math.cos(K)*A,G+math.sin(K)*A;out.append((L,M,B-C));out.append((L,M,B+C))
	return out
def make(kind,center,scale,height=_B):
	A=scale
	if kind in(PLANE,DISC):size=A*4.,A*4.,1.
	elif kind==DOME:size=A*2.,A*2.,A
	elif kind==CAPSULE:size=A,A,A*2.
	elif kind==CLIP:size=A*2.,A*2.,float(height or A*4e1)
	else:size=A,A,A
	return Brush(kind,LABELS[kind],center,size)
