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
	def span(self):A=max([self.duration]+[f.duration for f in self.fragments]);return float(A)if A>0 else 6e1
	@property
	def keys(self):
		out=[]
		for s in self.states:out.extend(s.keys)
		for f in self.fragments:out.extend(f.keys)
		return out
	@property
	def state_keys(self):return[k for s in self.states for k in s.keys]
	def by_role(self,*A):return[k for s in self.states if s.role in A for k in s.keys]
	@property
	def fragment_keys(self):return[k for f in self.fragments for k in f.keys]
def _sub_index(m):return{s.offset:(n.index,s.index)for n in m.sp1 for s in n.subs}
def _sub_by_offset(m):return{s.offset:s for n in m.sp1 for s in n.subs}
def _keys_of(m,sub):
	out=[]
	for r in sub.refs:
		p=m.part_by_offset(r)
		if p is not _B:out.append((p.group,p.index))
	return out
def _measure(m,sub,scn):
	A=[];alfa=_C
	for r in sub.refs:
		p=m.part_by_offset(r)
		if p is _B:continue
		A+=[v.y for A in p.dl.strips for v in A.vertices]
		if scn is not _B:
			B=scn.by_part.get((p.group,p.index))
			if B is not _B and B.alpha:alfa=True
	C=max(A)-min(A)if A else _A;return C,alfa
def _roles(estados):
	C='volumen';B='base'
	if not estados:return
	A=max(s.height for s in estados)or 1.;D=[s for s in estados if s.kind==0 and s.keys]
	for s in estados:
		if not s.keys:s.role=''
		elif D:s.role=B if s.kind==0 else C
		elif s.alpha and s.height<=A*.02:s.role='sombra'
		elif s.height<=A*.15:s.role=B
		else:s.role=C
def collect(m,mapd_data=_B,scn=_B):
	D=mapd_data
	if not m.ex:return[]
	F=_sub_by_offset(m);G=_sub_index(m);rel={t.offset:t for t in m.rel};H={}
	if D is not _B and mapd.valid(D):
		for I in mapd.objects(D):H[I['ex']]=I
	J={}
	for z in m.sp2:
		for(i,C)in enumerate(z.submeshes):J.setdefault(C.ex_ref,[]).append(SubMesh(z.index,i,C.ex_ref,C.flag,len(C.mesh.faces)if C.mesh else 0))
	K=[]
	for x in m.ex:
		A=Destructible(index=x.index,duration=x.duration,trigger=H.get(x.index),submeshes=J.get(x.index,[]))
		for(L,B)in enumerate(x.slots):
			s=F.get(B)if B else _B
			if s is _B:continue
			n,i=G[B];r,M,N,O=s.sphere;P,alfa=_measure(m,s,scn);A.states.append(State(L,n,i,_keys_of(m,s),(M,N,O),r,P,alfa,kind=s.kind))
		_roles([s for s in A.states])
		for(k,B)in enumerate(x.refs):
			s=F.get(B)
			if s is _B:continue
			n,i=G[B];f=Fragment(k,n,i,keys=_keys_of(m,s));t=rel.get(s.rel_ptr)
			if t is not _B:
				Q={tuple(round(v,3)for v in A.pos)for A in t.keys};f.rel=t;f.track=t.index;f.n_keys=t.n_keys;f.duration=t.duration;f.moves=len(Q)>1
				if t.keys:f.pos=tuple(t.keys[0].pos)
			A.fragments.append(f)
		E=[s for s in A.states if s.radius>0]
		if E:A.center=E[0].center;A.radius=max(s.radius for s in E)
		K.append(A)
	return K
def sample(track,t):
	A=track
	if A is _B or not A.keys:return _A,_A,_A
	claves=A.keys
	if t<=claves[0].time:return tuple(claves[0].pos)
	for(a,b)in zip(claves,claves[1:]):
		if t<=b.time:span=b.time-a.time;f=_A if span<=0 else(t-a.time)/float(span);return tuple(A+(B-A)*f for(A,B)in zip(a.pos,b.pos))
	return tuple(claves[-1].pos)
def simulate(d,f,t,span):
	base=sample(f.rel,t)if f.rel is not _B and f.moves else f.pos
	if t<=_A or span<=_A:return base,True
	A=min(1.,t/float(span));r=max(d.radius,1.);dx=base[0]-d.center[0];B=base[2]-d.center[2];n=math.hypot(dx,B)or 1.;C=.7+.6*(f.order*7919%97/96.);D=r*.3*A*C;E=r*1.7*A*A*C;visible=E<r*1.5;return(base[0]+dx/n*D,base[1]+E,base[2]+B/n*D),visible
def track_of(m,node,index):
	A=m.sp1[node].subs[index]
	for t in m.rel:
		if t.offset==A.rel_ptr:return t
def set_duration(data,ex_off,valor):A=bytearray(data);struct.pack_into('<i',A,ex_off+44,int(valor));return bytes(A)
def set_track(data,track,claves,duracion):
	B=track
	if len(claves)!=B.n_keys:raise ValueError(_tr('el número de claves no puede cambiar aquí'))
	A=bytearray(data)
	for(i,(pos,t))in enumerate(claves):base=B.off_keys+32*i;struct.pack_into('<3f',A,base,*[float(v)for v in pos]);struct.pack_into('<i',A,base+12,int(t))
	struct.pack_into('<i',A,B.offset+72,int(duracion));return bytes(A)
def set_submesh(data,zona,indice,flag,ex_ref):A=bytearray(data);base=zona.off_sub+16*indice;struct.pack_into('<2i',A,base,int(flag),int(ex_ref));return bytes(A)
def set_trigger(data,offset,pos,radio):A=bytearray(data);struct.pack_into('<3f',A,offset+32,float(pos[0]),float(pos[1]),-float(pos[2]));struct.pack_into('<f',A,offset+44,float(radio));return bytes(A)
def check(m):
	A=[];B={s.offset for n in m.sp1 for s in n.subs};rel={t.offset for t in m.rel}
	for x in m.ex:
		for(F,s)in enumerate(x.slots):
			if s and s not in B:A.append(f"EX {x.index}: la ranura {F} apunta a un sub-objeto inexistente")
		if x.n_refs and not any(x.refs):A.append(f"EX {x.index}: lista de fragmentos vacía")
		for r in x.refs:
			if r and r not in B:A.append(f"EX {x.index}: fragmento inexistente")
		if not any(x.slots):A.append(f"EX {x.index}: sin ninguna ranura de estado")
	for C in m.sp1:
		for s in C.subs:
			if s.rel_ptr and s.rel_ptr not in rel:A.append(f"sub {C.index}.{s.index}: pista REL inexistente")
	for t in m.rel:
		if t.n_keys>1 and t.duration<=0:A.append(f"REL {t.index}: varias claves con duración 0")
		D=[k.time for k in t.keys]
		if D!=sorted(D):A.append(f"REL {t.index}: los tiempos no van en orden")
	for z in m.sp2:
		for E in z.submeshes:
			if E.ex_ref<0 or E.ex_ref>=len(m.ex):A.append(f"zona {z.index}: sub-malla con refEX fuera de rango")
	return A
def summary(lista):
	A=lista
	if not A:return'Este mapa no tiene objetos destructibles'
	D=sum(len(A.states)for A in A);frag=sum(len(A.fragments)for A in A);B=sum(1 for A in A for f in A.fragments if f.moves);C=f"{len(A)} destructibles · {D} estados · {frag} fragmentos"
	if B:C+=f" · {B} con movimiento en su pista"
	return C
