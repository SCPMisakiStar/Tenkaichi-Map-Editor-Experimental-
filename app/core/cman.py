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
def tangente(canal,pendiente,fps):A=canal;D=1e2 if A<3 else _A;B=pendiente*SIGNO_TAN[A]*D*float(fps);C=math.hypot(_A,B);return[_A/C,B/C]
class Key:
	__slots__='frame','value','flags','tans'
	def __init__(A,frame,value,flags=LINEAR,tans=_C):A.frame=float(frame);A.value=float(value);A.flags=int(flags);A.tans=list(tans or[_B]*5)
	def copy(A):return Key(A.frame,A.value,A.flags,list(A.tans))
	@property
	def constant(self):return bool(self.flags&CONSTANT)
class Camera:
	def __init__(A,name=''):A.entry=-1;A.dirty=False;A.name=name;A.magic=b'CMAn';A.frame_end=_B;A.default=[_B]*6;A.signature=SIGNATURE;A.order=[];A.channels={A:[]for A in range(6)}
	def copy_channels(A):return{A:[A.copy()for A in B]for(A,B)in A.channels.items()}
	def restore(A,data):A.channels={A:[A.copy()for A in B]for(A,B)in data.items()}
	def keys(A,channel):return sorted(A.channels.get(channel,[]),key=lambda k:k.frame)
	def value_at(E,channel,frame):
		F=channel;C=frame;A=E.keys(F)
		if not A:return E.default[F]
		if C<=A[0].frame:return A[0].value
		if C>=A[-1].frame:return A[-1].value
		for(B,D)in zip(A,A[1:]):
			if B.frame<=C<=D.frame:
				if B.constant or D.frame-B.frame<1e-06:return B.value
				G=(C-B.frame)/(D.frame-B.frame);return B.value+(D.value-B.value)*G
		return A[-1].value
	def pose(B,frame):A=[B.value_at(A,frame)for A in range(6)];return A[:3],A[3:]
	def fps(H):
		B=[]
		for C in range(6):
			D=H.keys(C)
			for(A,E)in zip(D,D[1:]):
				F=E.frame-A.frame
				if F<=0 or abs(A.tans[2])<1e-12:continue
				G=(E.value-A.value)/F
				if abs(G)<1e-07:continue
				I=1e2 if C<3 else _A;B.append(round(A.tans[3]/A.tans[2]/(G*SIGNO_TAN[C]*I),2))
		return max(set(B),key=B.count)if B else FPS_POR_DEFECTO
	def _retangentar(I,channel,fps):
		E=channel;C=I.keys(E)
		def F(k,i,t):
			if abs(k.tans[i])>1e-12 and abs(t[0])>1e-12:
				A=k.tans[i+1]/k.tans[i];B=t[1]/t[0]
				if abs(B-A)<=max(.001,abs(A)*.0001):return
			k.tans[i],k.tans[i+1]=t
		for(D,A)in enumerate(C):
			if D+1<len(C):
				G=C[D+1];B=G.frame-A.frame
				if B>0:F(A,2,tangente(E,(G.value-A.value)/B,fps))
			if D:
				H=C[D-1];B=A.frame-H.frame
				if B>0:F(A,0,tangente(E,(A.value-H.value)/B,fps))
	def insert(F,channel,frame,value):
		G=channel;C=frame;A=value;D=F.channels.setdefault(G,[]);H=F.fps();A=float(A)
		if G>=3:
			E=[A for A in D if abs(A.frame-C)>=.5]
			if E:I=min(E,key=lambda x:abs(x.frame-C)).value;A=_desenrollar(A,I)
		for B in D:
			if abs(B.frame-C)<.5:B.value=float(A);F._retangentar(G,H);return B
		E=sorted(D,key=lambda x:abs(x.frame-C));B=Key(C,A,E[0].flags if E else LINEAR);D.append(B);D.sort(key=lambda x:x.frame);F._retangentar(G,H);return B
	def remove(A,pairs):
		C=pairs;D=A.fps()
		for(B,E)in C:F=A.channels.get(B,[]);A.channels[B]=[A for A in F if abs(A.frame-E)>.5]
		for B in{A for(A,B)in C}:A._retangentar(B,D)
	def frames(A):
		out=set()
		for B in A.channels.values():
			for C in B:out.add(round(C.frame))
		return sorted(out)
def _matrix(rx,ry,rz):A,B=math.cos(rx),math.sin(rx);C,D=math.cos(ry),math.sin(ry);E,F=math.cos(rz),math.sin(rz);G=np.array([[1,0,0],[0,A,-B],[0,B,A]],dtype=np.float64);H=np.array([[C,0,D],[0,1,0],[-D,0,C]],dtype=np.float64);I=np.array([[E,-F,0],[F,E,0],[0,0,1]],dtype=np.float64);return H@G@I
def _euler(m):
	A=math.asin(max(-_A,min(_A,-m[1][2])))
	if abs(math.cos(A))>1e-06:B=math.atan2(m[1][0],m[1][1]);C=math.atan2(m[0][2],m[2][2])
	else:B=_B;C=math.atan2(-m[2][0],m[0][0])
	return[A,C,B]
def _desenrollar(valor,ref):A=valor;return A+round((ref-A)/(2.*math.pi))*2.*math.pi
def euler_cercano(rot,ref):
	B=ref;A=rot
	if B is _C:return list(A)
	F=list(A),[math.pi-A[0],A[1]+math.pi,A[2]+math.pi];C,dist=_C,_C
	for G in F:
		D=[_desenrollar(A,B)for(A,B)in zip(G,B)];E=sum(abs(A-B)for(A,B)in zip(D,B))
		if dist is _C or E<dist:C,dist=D,E
	return C
def _to_view(v):return np.array([v[0],v[2],-v[1]])
def _to_game(v):return np.array([v[0],-v[2],v[1]])
def view_basis(pos,rot):A=rot;B=_matrix(A[0],A[1],A[2]);C=_to_view(B@np.array([_B,_B,_A]));D=_to_view(B@np.array([_B,-_A,_B]));return _to_view(pos),C,D
def from_view(eye,fwd,up):B=_to_game(np.asarray(fwd,dtype=np.float64));B/=max(np.linalg.norm(B),1e-09);A=_to_game(np.asarray(up,dtype=np.float64));A=A-B*float(np.dot(A,B));A/=max(np.linalg.norm(A),1e-09);C=B;D=-A;E=np.cross(D,C);m=np.column_stack((E,D,C));return list(_to_game(np.asarray(eye,dtype=np.float64))),_euler(m)
def gizmo_lines(pos,rot,size):
	H,I,A=view_basis(pos,rot);E=np.cross(I,A);B=size*.32;F=B*1.4;D=H+I*size;C=[D+E*F+A*B,D+E*F-A*B,D-E*F-A*B,D-E*F+A*B];G=[]
	for K in C:G+=[tuple(H),tuple(K)]
	for(L,M)in zip(C,C[1:]+C[:1]):G+=[tuple(L),tuple(M)]
	J=D+A*B*1.8;G+=[tuple(C[0]),tuple(J),tuple(C[3]),tuple(J)];return G
def parse(data,name=''):
	if len(data)<HEAD or data[:3]!=b'CMA':return
	B='<'if data[3:4]==b'n'else'>';A=Camera(name);A.magic=bytes(data[:4]);D,E=struct.unpack_from(f"{B}2I",data,4);A.frame_end=struct.unpack_from(f"{B}f",data,20)[0];F=struct.unpack_from(f"{B}I",data,24)[0];A.signature=bytes(data[32:48]);A.default=list(struct.unpack_from(f"{B}6f",data,F))
	for G in range(D):
		C,H,count,M=struct.unpack_from(f"{B}4I",data,E+CH_SIZE*G)
		if C>5:continue
		A.order.append(C)
		for I in range(count):flags,J,K,*L=struct.unpack_from(f"{B}I7f",data,H+KF_SIZE*I);A.channels[C].append(Key(J,K,flags,L))
	for C in A.channels:A.channels[C].sort(key=lambda x:x.frame)
	return A
def build(cam):
	A=cam;B='<'if A.magic[3:4]==b'n'else'>';F=[B for B in A.order if A.channels.get(B)];F+=[B for B in range(6)if A.channels.get(B)and B not in F];C=[(B,A.keys(B))for B in F];G=len(C);H=HEAD+G*CH_SIZE;I=H+sum(len(A)for(B,A)in C)*KF_SIZE;out=bytearray(HEAD);out[0:4]=A.magic;struct.pack_into(f"{B}3I",out,4,G,HEAD,G);struct.pack_into(f"{B}2f",out,16,_B,float(A.frame_end));struct.pack_into(f"{B}2I",out,24,DEFAULT_OFF,I);out[32:48]=A.signature;struct.pack_into(f"{B}6f",out,DEFAULT_OFF,*[float(A)for A in A.default]);J=H
	for(K,D)in C:out+=struct.pack(f"{B}4I",K,J,len(D),0);J+=len(D)*KF_SIZE
	for(L,D)in C:
		for E in D:out+=struct.pack(f"{B}I7f",E.flags,E.frame,E.value,*E.tans[:5])
	while len(out)%16 or len(out)==I:out+=b'\x00'
	return bytes(out)
