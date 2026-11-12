_C=None
_B=.0
_A=1.
import math,struct,numpy as np
KF_SIZE=32
CH_SIZE=16
HEAD=80
DEFAULT_OFF=48
SIGNATURE=bytes.fromhex('20202020204a55453330532020202020')
CONSTANT=16
LINEAR=32
CHANNELS='Posición X','Posición Y','Posición Z','Rotación X','Rotación Y','Rotación Z'
SIGNO_TAN={0:_A,1:-_A,2:-_A,3:_A,4:-_A,5:-_A}
FPS_POR_DEFECTO=24.
def tangente(canal,pendiente,fps):A=canal;C=1e2 if A<3 else _A;B=pendiente*SIGNO_TAN[A]*C*float(fps);n=math.hypot(_A,B);return[_A/n,B/n]
class Key:
	__slots__='frame','value','flags','tans'
	def __init__(self,frame,value,flags=LINEAR,tans=_C):self.frame=float(frame);self.value=float(value);self.flags=int(flags);self.tans=list(tans or[_B]*5)
	def copy(self):return Key(self.frame,self.value,self.flags,list(self.tans))
	@property
	def constant(self):return bool(self.flags&CONSTANT)
class Camera:
	def __init__(self,name=''):self.entry=-1;self.dirty=False;self.name=name;self.magic=b'CMAn';self.frame_end=_B;self.default=[_B]*6;self.signature=SIGNATURE;self.order=[];self.channels={i:[]for i in range(6)}
	def copy_channels(self):return{i:[k.copy()for k in A]for(i,A)in self.channels.items()}
	def restore(self,data):self.channels={i:[k.copy()for k in A]for(i,A)in data.items()}
	def keys(self,channel):return sorted(self.channels.get(channel,[]),key=lambda k:k.frame)
	def value_at(self,channel,frame):
		C=channel;B=frame;A=self.keys(C)
		if not A:return self.default[C]
		if B<=A[0].frame:return A[0].value
		if B>=A[-1].frame:return A[-1].value
		for(a,b)in zip(A,A[1:]):
			if a.frame<=B<=b.frame:
				if a.constant or b.frame-a.frame<1e-06:return a.value
				t=(B-a.frame)/(b.frame-a.frame);return a.value+(b.value-a.value)*t
		return A[-1].value
	def pose(self,frame):A=[self.value_at(i,frame)for i in range(6)];return A[:3],A[3:]
	def fps(self):
		A=[]
		for i in range(6):
			B=self.keys(i)
			for(a,b)in zip(B,B[1:]):
				df=b.frame-a.frame
				if df<=0 or abs(a.tans[2])<1e-12:continue
				C=(b.value-a.value)/df
				if abs(C)<1e-07:continue
				D=1e2 if i<3 else _A;A.append(round(a.tans[3]/a.tans[2]/(C*SIGNO_TAN[i]*D),2))
		return max(set(A),key=A.count)if A else FPS_POR_DEFECTO
	def _retangentar(self,channel,fps):
		C=channel;A=self.keys(C)
		def D(k,i,t):
			if abs(k.tans[i])>1e-12 and abs(t[0])>1e-12:
				A=k.tans[i+1]/k.tans[i];B=t[1]/t[0]
				if abs(B-A)<=max(.001,abs(A)*.0001):return
			k.tans[i],k.tans[i+1]=t
		for(B,k)in enumerate(A):
			if B+1<len(A):
				sig=A[B+1];df=sig.frame-k.frame
				if df>0:D(k,2,tangente(C,(sig.value-k.value)/df,fps))
			if B:
				E=A[B-1];df=k.frame-E.frame
				if df>0:D(k,0,tangente(C,(k.value-E.value)/df,fps))
	def insert(self,channel,frame,value):
		D=channel;A=frame;B=self.channels.setdefault(D,[]);E=self.fps();value=float(value)
		if D>=3:
			C=[k for k in B if abs(k.frame-A)>=.5]
			if C:ref=min(C,key=lambda x:abs(x.frame-A)).value;value=_desenrollar(value,ref)
		for k in B:
			if abs(k.frame-A)<.5:k.value=float(value);self._retangentar(D,E);return k
		C=sorted(B,key=lambda x:abs(x.frame-A));k=Key(A,value,C[0].flags if C else LINEAR);B.append(k);B.sort(key=lambda x:x.frame);self._retangentar(D,E);return k
	def remove(self,pairs):
		B=pairs;C=self.fps()
		for(A,D)in B:E=self.channels.get(A,[]);self.channels[A]=[k for k in E if abs(k.frame-D)>.5]
		for A in{A for(A,B)in B}:self._retangentar(A,C)
	def frames(self):
		out=set()
		for A in self.channels.values():
			for k in A:out.add(round(k.frame))
		return sorted(out)
def _matrix(rx,ry,rz):A,B=math.cos(rx),math.sin(rx);C,D=math.cos(ry),math.sin(ry);E,sz=math.cos(rz),math.sin(rz);F=np.array([[1,0,0],[0,A,-B],[0,B,A]],dtype=np.float64);G=np.array([[C,0,D],[0,1,0],[-D,0,C]],dtype=np.float64);H=np.array([[E,-sz,0],[sz,E,0],[0,0,1]],dtype=np.float64);return G@F@H
def _euler(m):
	a=math.asin(max(-_A,min(_A,-m[1][2])))
	if abs(math.cos(a))>1e-06:A=math.atan2(m[1][0],m[1][1]);b=math.atan2(m[0][2],m[2][2])
	else:A=_B;b=math.atan2(-m[2][0],m[0][0])
	return[a,b,A]
def _desenrollar(valor,ref):A=valor;return A+round((ref-A)/(2.*math.pi))*2.*math.pi
def euler_cercano(rot,ref):
	A=rot
	if ref is _C:return list(A)
	E=list(A),[math.pi-A[0],A[1]+math.pi,A[2]+math.pi];B,dist=_C,_C
	for op in E:
		C=[_desenrollar(v,r)for(v,r)in zip(op,ref)];D=sum(abs(v-r)for(v,r)in zip(C,ref))
		if dist is _C or D<dist:B,dist=C,D
	return B
def _to_view(v):return np.array([v[0],v[2],-v[1]])
def _to_game(v):return np.array([v[0],-v[2],v[1]])
def view_basis(pos,rot):A=rot;r=_matrix(A[0],A[1],A[2]);B=_to_view(r@np.array([_B,_B,_A]));C=_to_view(r@np.array([_B,-_A,_B]));return _to_view(pos),B,C
def from_view(eye,fwd,up):f=_to_game(np.asarray(fwd,dtype=np.float64));f/=max(np.linalg.norm(f),1e-09);A=_to_game(np.asarray(up,dtype=np.float64));A=A-f*float(np.dot(A,f));A/=max(np.linalg.norm(A),1e-09);B=f;C=-A;D=np.cross(C,B);m=np.column_stack((D,C,B));return list(_to_game(np.asarray(eye,dtype=np.float64))),_euler(m)
def gizmo_lines(pos,rot,size):
	F,G,A=view_basis(pos,rot);right=np.cross(G,A);B=size*.32;w=B*1.4;D=F+G*size;C=[D+right*w+A*B,D+right*w-A*B,D-right*w-A*B,D-right*w+A*B];E=[]
	for I in C:E+=[tuple(F),tuple(I)]
	for(a,b)in zip(C,C[1:]+C[:1]):E+=[tuple(a),tuple(b)]
	H=D+A*B*1.8;E+=[tuple(C[0]),tuple(H),tuple(C[3]),tuple(H)];return E
def parse(data,name=''):
	if len(data)<HEAD or data[:3]!=b'CMA':return
	B='<'if data[3:4]==b'n'else'>';A=Camera(name);A.magic=bytes(data[:4]);D,E=struct.unpack_from(f"{B}2I",data,4);A.frame_end=struct.unpack_from(f"{B}f",data,20)[0];F=struct.unpack_from(f"{B}I",data,24)[0];A.signature=bytes(data[32:48]);A.default=list(struct.unpack_from(f"{B}6f",data,F))
	for i in range(D):
		C,G,count,J=struct.unpack_from(f"{B}4I",data,E+CH_SIZE*i)
		if C>5:continue
		A.order.append(C)
		for k in range(count):flags,H,value,*I=struct.unpack_from(f"{B}I7f",data,G+KF_SIZE*k);A.channels[C].append(Key(H,value,flags,I))
	for C in A.channels:A.channels[C].sort(key=lambda x:x.frame)
	return A
def build(cam):
	A=cam;B='<'if A.magic[3:4]==b'n'else'>';E=[B for B in A.order if A.channels.get(B)];E+=[B for B in range(6)if A.channels.get(B)and B not in E];C=[(B,A.keys(B))for B in E];n=len(C);F=HEAD+n*CH_SIZE;total=F+sum(len(A)for(B,A)in C)*KF_SIZE;out=bytearray(HEAD);out[0:4]=A.magic;struct.pack_into(f"{B}3I",out,4,n,HEAD,n);struct.pack_into(f"{B}2f",out,16,_B,float(A.frame_end));struct.pack_into(f"{B}2I",out,24,DEFAULT_OFF,total);out[32:48]=A.signature;struct.pack_into(f"{B}6f",out,DEFAULT_OFF,*[float(v)for v in A.default]);G=F
	for(H,D)in C:out+=struct.pack(f"{B}4I",H,G,len(D),0);G+=len(D)*KF_SIZE
	for(I,D)in C:
		for k in D:out+=struct.pack(f"{B}I7f",k.flags,k.frame,k.value,*k.tans[:5])
	while len(out)%16 or len(out)==total:out+=b'\x00'
	return bytes(out)
