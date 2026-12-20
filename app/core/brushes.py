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
def _box():v=[(-.5,-.5,-.5),(.5,-.5,-.5),(.5,.5,-.5),(-.5,.5,-.5),(-.5,-.5,.5),(.5,-.5,.5),(.5,.5,.5),(-.5,.5,.5)];f=[(0,2,1),(0,3,2),(4,5,6),(4,6,7),(0,1,5),(0,5,4),(1,2,6),(1,6,5),(2,3,7),(2,7,6),(3,0,4),(3,4,7)];return v,f
def _plane():v=[(-.5,-.5,_A),(.5,-.5,_A),(.5,.5,_A),(-.5,.5,_A)];return v,[(0,1,2),(0,2,3)]
def _sphere(stretch=_A):
	A=stretch;v=[(_A,_A,.5+A)]
	for r in range(1,RINGS+1):
		B=math.pi*r/(RINGS+1);z=math.cos(B)*.5;C=math.sin(B)*.5;z+=A if z>0 else-A
		for s in range(SEGMENTS):a=2*math.pi*s/SEGMENTS;v.append((math.cos(a)*C,math.sin(a)*C,z))
	v.append((_A,_A,-.5-A));F=len(v)-1;f=[]
	for s in range(SEGMENTS):f.append((0,1+s,1+(s+1)%SEGMENTS))
	for r in range(RINGS-1):
		base=1+r*SEGMENTS;D=base+SEGMENTS
		for s in range(SEGMENTS):a=base+s;b=base+(s+1)%SEGMENTS;G=D+s;E=D+(s+1)%SEGMENTS;f.append((a,G,E));f.append((a,E,b))
	last=1+(RINGS-1)*SEGMENTS
	for s in range(SEGMENTS):f.append((F,last+(s+1)%SEGMENTS,last+s))
	return v,f
def _capsule():
	C=.25;v=[];A=[]
	def D(rad,z):
		base=len(v)
		for s in range(SEGMENTS):a=2*math.pi*s/SEGMENTS;v.append((math.cos(a)*rad,math.sin(a)*rad,z))
		return base
	v.append((_A,_A,.5))
	for r in range(1,RINGS+1):B=math.pi/2*r/RINGS;A.append(D(math.sin(B)*.25,C+math.cos(B)*.25))
	A.append(D(.25,-C))
	for r in range(RINGS-1,0,-1):B=math.pi/2*r/RINGS;A.append(D(math.sin(B)*.25,-C-math.cos(B)*.25))
	v.append((_A,_A,-.5));fondo=len(v)-1;f=[]
	for s in range(SEGMENTS):f.append((0,A[0]+s,A[0]+(s+1)%SEGMENTS))
	for i in range(len(A)-1):
		E,F=A[i],A[i+1]
		for s in range(SEGMENTS):a=E+s;b=E+(s+1)%SEGMENTS;I=F+s;G=F+(s+1)%SEGMENTS;f.append((a,I,G));f.append((a,G,b))
	H=A[-1]
	for s in range(SEGMENTS):f.append((fondo,H+(s+1)%SEGMENTS,H+s))
	return v,f
def _cylinder(segments=SEGMENTS):
	A=segments;v=[]
	for s in range(A):a=2*math.pi*s/A;v.append((math.cos(a)*.5,math.sin(a)*.5,.5))
	for s in range(A):a=2*math.pi*s/A;v.append((math.cos(a)*.5,math.sin(a)*.5,-.5))
	B=len(v);v.append((_A,_A,.5));C=len(v);v.append((_A,_A,-.5));f=[]
	for s in range(A):n=(s+1)%A;f.append((B,s,n));f.append((C,A+n,A+s));f.append((s,A+s,A+n));f.append((s,A+n,n))
	return v,f
def _dome(segments=DOME_SEGMENTS,rings=DOME_RINGS):
	B=rings;A=segments;v=[(_A,_A,.5)]
	for r in range(1,B+1):
		C=math.pi*.5*r/B;z=math.cos(C)*.5;D=math.sin(C)*.5
		for s in range(A):a=2*math.pi*s/A;v.append((math.cos(a)*D,math.sin(a)*D,z))
	H=len(v);v.append((_A,_A,_A));f=[]
	for s in range(A):f.append((0,1+s,1+(s+1)%A))
	for r in range(B-1):
		base=1+r*A;E=base+A
		for s in range(A):a=base+s;b=base+(s+1)%A;I=E+s;F=E+(s+1)%A;f.append((a,I,F));f.append((a,F,b))
	G=1+(B-1)*A
	for s in range(A):f.append((H,G+(s+1)%A,G+s))
	return v,f
def _disc(segments=DISC_SEGMENTS):
	A=segments;v=[(_A,_A,_A)]
	for s in range(A):a=2*math.pi*s/A;v.append((math.cos(a)*.5,math.sin(a)*.5,_A))
	f=[(0,1+s,1+(s+1)%A)for s in range(A)];return v,f
def _ramp():v=[(-.5,-.5,-.5),(.5,-.5,-.5),(.5,.5,-.5),(-.5,.5,-.5),(.5,-.5,.5),(.5,.5,.5)];f=[(0,2,1),(0,3,2),(0,4,5),(0,5,3),(1,2,5),(1,5,4),(0,1,4),(3,5,2)];return v,f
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
	__slots__='kind','name','pos','size','rot','visible','tris','surface','home','user','dirty','firma','pegada','crudo','_cache','_clave','_hilos','_hclave'
	def __init__(self,kind,name,pos,size,rot=_B,tris=_B,surface=2):self.kind=kind;self.name=name;self.pos=list(pos);self.size=list(size);self.rot=list(rot or(_A,_A,_A));self.visible=_D;self.tris=tris if tris is not _B else base_tris(kind);self.surface=int(surface);self.home=list(self.pos),list(self.size),list(self.rot);self.user=_D;self.dirty=False;self.firma=_B;self.pegada=_C;self.crudo=_C;self._cache=_B;self._clave=_B;self._hilos=_B;self._hclave=_B
	def reset(self,channel):
		A=channel
		if not self.home:return _C
		pos,size,B=self.home
		if A=='move':self.pos=list(pos)
		elif A=='scale':self.size=list(size)
		else:self.rot=list(B)
		return _D
	def matrix(self):rx,A,B=[math.radians(a)for a in self.rot];C,D=math.cos(rx),math.sin(rx);E,F=math.cos(A),math.sin(A);G,sz=math.cos(B),math.sin(B);H=np.array([[1,0,0],[0,C,-D],[0,D,C]],dtype=np.float64);I=np.array([[E,0,F],[0,1,0],[-F,0,E]],dtype=np.float64);J=np.array([[G,-sz,0],[sz,G,0],[0,0,1]],dtype=np.float64);return J@I@H
	def triangles(self):
		clave=tuple(self.pos),tuple(self.size),tuple(self.rot),id(self.tris)
		if self._clave==clave and self._cache is not _B:return self._cache
		out=self._triangulos();self._cache=out;self._clave=clave;return out
	def _triangulos(self):
		if self.tris is _B or not len(self.tris):
			if self.kind!=CLIP:return[]
			B,C=unit_mesh(self.kind);m=self.matrix();s=np.asarray(self.size,dtype=np.float64);p=np.asarray(self.pos,dtype=np.float64);A=[tuple(m@(np.asarray(v,dtype=np.float64)*s)+p)for v in B];return[(A[a],A[b],A[B])for(a,b,B)in C]
		arr=np.asarray(self.tris,dtype=np.float64);A=arr*np.asarray(self.size,dtype=np.float64);A=A@self.matrix().T+np.asarray(self.pos,dtype=np.float64);return[tuple(tuple(v)for v in t)for t in A]
	def local_to_world(self,puntos):arr=np.asarray(puntos,dtype=np.float64);return arr*np.asarray(self.size,dtype=np.float64)@self.matrix().T+np.asarray(self.pos,dtype=np.float64)
	def world_to_local(self,puntos):arr=np.asarray(puntos,dtype=np.float64)-np.asarray(self.pos,dtype=np.float64);arr=arr@self.matrix();s=np.asarray(self.size,dtype=np.float64);s=np.where(np.abs(s)<1e-09,1e-09,s);return arr/s
	def bounds(self):
		tris=self.triangles()
		if not tris:return np.zeros(3),np.zeros(3)
		A=np.asarray([v for t in tris for v in t],dtype=np.float64);return A.min(axis=0),A.max(axis=0)
	def center(self):return list(self.pos)
def base_tris(kind):
	if kind in(MESH,CLIP):return
	B,A=unit_mesh(kind)
	if not A:return
	v=np.asarray(B,dtype=np.float64);return np.asarray([[v[a],v[b],v[A]]for(a,b,A)in A],dtype=np.float64)
def firma_de(tris):
	if tris is _B or not len(tris):return 0,_A
	arr=np.asarray(tris,dtype=np.float64);return int(arr.shape[0]),round(float(arr.sum()),3)
def intacta(brush):
	A=brush
	if A.firma is _B:return _C
	pos,size,B=A.home
	if list(A.pos)!=list(pos)or list(A.size)!=list(size)or list(A.rot)!=list(B):return _C
	return A.firma==firma_de(A.tris)
def is_default(brush):
	A=brush;base=base_tris(A.kind)
	if base is _B or A.tris is _B:return base is _B and A.tris is _B
	arr=np.asarray(A.tris,dtype=np.float64);return arr.shape==base.shape and bool(np.allclose(arr,base,atol=1e-09))
def centered(tris):arr=np.asarray(tris,dtype=np.float64);A=arr.reshape(-1,3);origin=(A.min(axis=0)+A.max(axis=0))*.5;return arr-origin,origin.tolist()
def wire_segments(brush):
	A=brush
	if A.kind==CLIP:return np.asarray(_clip_wire(A),dtype=np.float32)
	clave=tuple(A.pos),tuple(A.size),tuple(A.rot),id(A.tris)
	if A._hclave==clave and A._hilos is not _B:return A._hilos
	arr=np.asarray(A.triangles(),dtype=np.float64)
	if not len(arr):B=np.zeros((0,3),dtype=np.float32)
	else:
		E=np.stack([arr,arr[:,[1,2,0],:]],axis=2).reshape(-1,2,3);q=np.round(E,3);C=q[:,0,:]-q[:,1,:];D=np.zeros(len(C),dtype=np.int8)
		for k in(2,1,0):D=np.where(C[:,k]!=0,np.sign(C[:,k]).astype(np.int8),D)
		F=D>0;G=np.where(F[:,_B],q[:,1,:],q[:,0,:]);H=np.where(F[:,_B],q[:,0,:],q[:,1,:]);J,I=np.unique(np.concatenate([G,H],1),axis=0,return_index=_D);B=E[np.sort(I)].reshape(-1,3).astype(np.float32)
	A._hilos=B;A._hclave=clave;return B
def _clip_wire(brush):
	C=brush;r=abs(C.size[0])*.5;B=abs(C.size[2])*.5;D,E,A=C.pos;out=[]
	for F in(A-B,A+B,A):
		for s in range(CLIP_SEGMENTS):G=2*math.pi*s/CLIP_SEGMENTS;H=2*math.pi*(s+1)/CLIP_SEGMENTS;out.append((D+math.cos(G)*r,E+math.sin(G)*r,F));out.append((D+math.cos(H)*r,E+math.sin(H)*r,F))
	for s in range(0,CLIP_SEGMENTS,4):a=2*math.pi*s/CLIP_SEGMENTS;x,y=D+math.cos(a)*r,E+math.sin(a)*r;out.append((x,y,A-B));out.append((x,y,A+B))
	return out
def make(kind,center,scale,height=_B):
	if kind in(PLANE,DISC):size=scale*4.,scale*4.,1.
	elif kind==DOME:size=scale*2.,scale*2.,scale
	elif kind==CAPSULE:size=scale,scale,scale*2.
	elif kind==CLIP:size=scale*2.,scale*2.,float(height or scale*4e1)
	else:size=scale,scale,scale
	return Brush(kind,LABELS[kind],center,size)
