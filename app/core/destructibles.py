_C=False
_B=None
_A=.0
import math,struct
from dataclasses import dataclass,field
from.import mapd
from.idioma import t as _tr
SLOTS=6
@dataclass
class State:slot:int;node:int;index:int;keys:list=field(default_factory=list);center:tuple=(_A,_A,_A);radius:float=_A;height:float=_A;alpha:bool=_C;role:str='';kind:int=1
@dataclass
class Fragment:order:int;node:int;index:int;track:int=-1;keys:list=field(default_factory=list);pos:tuple=(_A,_A,_A);n_keys:int=0;duration:int=0;moves:bool=_C;rel:object=_B
@dataclass
class SubMesh:zone:int;index:int;ex:int;flag:int;faces:int
@dataclass
class Destructible:
	index:int;duration:int;states:list=field(default_factory=list);fragments:list=field(default_factory=list);submeshes:list=field(default_factory=list);trigger:dict=_B;center:tuple=(_A,_A,_A);radius:float=_A
	@property
	def span(self):A=max([self.duration]+[A.duration for A in self.fragments]);return float(A)if A>0 else 6e1
	@property
	def keys(self):
		out=[]
		for A in self.states:out.extend(A.keys)
		for B in self.fragments:out.extend(B.keys)
		return out
	@property
	def state_keys(self):return[B for A in self.states for B in A.keys]
	def by_role(A,*B):return[C for A in A.states if A.role in B for C in A.keys]
	@property
	def fragment_keys(self):return[B for A in self.fragments for B in A.keys]
def _sub_index(m):return{B.offset:(A.index,B.index)for A in m.sp1 for B in A.subs}
def _sub_by_offset(m):return{A.offset:A for B in m.sp1 for A in B.subs}
def _keys_of(m,sub):
	out=[]
	for A in sub.refs:
		p=m.part_by_offset(A)
		if p is not _B:out.append((p.group,p.index))
	return out
def _measure(m,sub,scn):
	A=[];alfa=_C
	for C in sub.refs:
		p=m.part_by_offset(C)
		if p is _B:continue
		A+=[B.y for A in p.dl.strips for B in A.vertices]
		if scn is not _B:
			B=scn.by_part.get((p.group,p.index))
			if B is not _B and B.alpha:alfa=True
	D=max(A)-min(A)if A else _A;return D,alfa
def _roles(estados):
	D='volumen';C='base'
	if not estados:return
	B=max(A.height for A in estados)or 1.;E=[A for A in estados if A.kind==0 and A.keys]
	for A in estados:
		if not A.keys:A.role=''
		elif E:A.role=C if A.kind==0 else D
		elif A.alpha and A.height<=B*.02:A.role='sombra'
		elif A.height<=B*.15:A.role=C
		else:A.role=D
def collect(m,mapd_data=_B,scn=_B):
	I=mapd_data
	if not m.ex:return[]
	L=_sub_by_offset(m);M=_sub_index(m);rel={A.offset:A for A in m.rel};N={}
	if I is not _B and mapd.valid(I):
		for O in mapd.objects(I):N[O['ex']]=O
	P={}
	for Q in m.sp2:
		for(G,H)in enumerate(Q.submeshes):P.setdefault(H.ex_ref,[]).append(SubMesh(Q.index,G,H.ex_ref,H.flag,len(H.mesh.faces)if H.mesh else 0))
	R=[]
	for E in m.ex:
		C=Destructible(index=E.index,duration=E.duration,trigger=N.get(E.index),submeshes=P.get(E.index,[]))
		for(S,F)in enumerate(E.slots):
			A=L.get(F)if F else _B
			if A is _B:continue
			J,G=M[F];T,U,V,W=A.sphere;X,alfa=_measure(m,A,scn);C.states.append(State(S,J,G,_keys_of(m,A),(U,V,W),T,X,alfa,kind=A.kind))
		_roles([A for A in C.states])
		for(Y,F)in enumerate(E.refs):
			A=L.get(F)
			if A is _B:continue
			J,G=M[F];D=Fragment(Y,J,G,keys=_keys_of(m,A));B=rel.get(A.rel_ptr)
			if B is not _B:
				Z={tuple(round(A,3)for A in A.pos)for A in B.keys};D.rel=B;D.track=B.index;D.n_keys=B.n_keys;D.duration=B.duration;D.moves=len(Z)>1
				if B.keys:D.pos=tuple(B.keys[0].pos)
			C.fragments.append(D)
		K=[A for A in C.states if A.radius>0]
		if K:C.center=K[0].center;C.radius=max(A.radius for A in K)
		R.append(C)
	return R
def sample(track,t):
	A=track
	if A is _B or not A.keys:return _A,_A,_A
	claves=A.keys
	if t<=claves[0].time:return tuple(claves[0].pos)
	for(B,C)in zip(claves,claves[1:]):
		if t<=C.time:D=C.time-B.time;E=_A if D<=0 else(t-B.time)/float(D);return tuple(A+(B-A)*E for(A,B)in zip(B.pos,C.pos))
	return tuple(claves[-1].pos)
def simulate(d,f,t,span):
	base=sample(f.rel,t)if f.rel is not _B and f.moves else f.pos
	if t<=_A or span<=_A:return base,True
	A=min(1.,t/float(span));B=max(d.radius,1.);C=base[0]-d.center[0];D=base[2]-d.center[2];E=math.hypot(C,D)or 1.;F=.7+.6*(f.order*7919%97/96.);G=B*.3*A*F;H=B*1.7*A*A*F;I=H<B*1.5;return(base[0]+C/E*G,base[1]+H,base[2]+D/E*G),I
def track_of(m,node,index):
	B=m.sp1[node].subs[index]
	for A in m.rel:
		if A.offset==B.rel_ptr:return A
def set_duration(data,ex_off,valor):A=bytearray(data);struct.pack_into('<i',A,ex_off+44,int(valor));return bytes(A)
def set_track(data,track,claves,duracion):
	B=track
	if len(claves)!=B.n_keys:raise ValueError(_tr('el número de claves no puede cambiar aquí'))
	A=bytearray(data)
	for(C,(pos,D))in enumerate(claves):base=B.off_keys+32*C;struct.pack_into('<3f',A,base,*[float(A)for A in pos]);struct.pack_into('<i',A,base+12,int(D))
	struct.pack_into('<i',A,B.offset+72,int(duracion));return bytes(A)
def set_submesh(data,zona,indice,flag,ex_ref):A=bytearray(data);base=zona.off_sub+16*indice;struct.pack_into('<2i',A,base,int(flag),int(ex_ref));return bytes(A)
def set_trigger(data,offset,pos,radio):A=bytearray(data);struct.pack_into('<3f',A,offset+32,float(pos[0]),float(pos[1]),-float(pos[2]));struct.pack_into('<f',A,offset+44,float(radio));return bytes(A)
def check(m):
	A=[];E={B.offset for A in m.sp1 for B in A.subs};rel={A.offset for A in m.rel}
	for B in m.ex:
		for(K,C)in enumerate(B.slots):
			if C and C not in E:A.append(f"EX {B.index}: la ranura {K} apunta a un sub-objeto inexistente")
		if B.n_refs and not any(B.refs):A.append(f"EX {B.index}: lista de fragmentos vacía")
		for F in B.refs:
			if F and F not in E:A.append(f"EX {B.index}: fragmento inexistente")
		if not any(B.slots):A.append(f"EX {B.index}: sin ninguna ranura de estado")
	for G in m.sp1:
		for C in G.subs:
			if C.rel_ptr and C.rel_ptr not in rel:A.append(f"sub {G.index}.{C.index}: pista REL inexistente")
	for D in m.rel:
		if D.n_keys>1 and D.duration<=0:A.append(f"REL {D.index}: varias claves con duración 0")
		H=[A.time for A in D.keys]
		if H!=sorted(H):A.append(f"REL {D.index}: los tiempos no van en orden")
	for I in m.sp2:
		for J in I.submeshes:
			if J.ex_ref<0 or J.ex_ref>=len(m.ex):A.append(f"zona {I.index}: sub-malla con refEX fuera de rango")
	return A
def summary(lista):
	A=lista
	if not A:return'Este mapa no tiene objetos destructibles'
	D=sum(len(A.states)for A in A);frag=sum(len(A.fragments)for A in A);B=sum(1 for A in A for B in A.fragments if B.moves);C=f"{len(A)} destructibles · {D} estados · {frag} fragmentos"
	if B:C+=f" · {B} con movimiento en su pista"
	return C
