_F='BT3'
_E='fmt'
_D='TTT'
_C=1.
_B=.0
_A=None
import math,numpy as np
from..core import bma7,clouds,textures
from..core.idioma import t as _tr
STRIDE=9
def conv(x,y,z):return x,z,-y
def conv_array(arr):out=np.empty_like(arr);out[:,0]=arr[:,0];out[:,1]=arr[:,2];out[:,2]=-arr[:,1];return out
class PartDraw:
	__slots__='part','start','count','tex','alpha','center','radius','extent','vert_start','vert_count'
	def __init__(self,part,start,count,tex,alpha,center,radius,extent=(0,0,0),vert_start=0,vert_count=0):self.part=part;self.start=start;self.count=count;self.tex=tex;self.alpha=alpha;self.center=center;self.radius=radius;self.extent=extent;self.vert_start=vert_start;self.vert_count=vert_count
class Scene:
	def __init__(self):self.vertices=_A;self.indices=_A;self.draws=[];self.by_part={};self.images=[];self.tex_alpha=[];self.tex_rota={};self.vert_offsets=_A;self.coll_lines=_A;self.coll_faces=_A;self.limit_lines=_A;self.sphere_lines=_A;self.trigger_lines=_A;self.dsub_lines=_A;self.grid_lines=_A;self.grid_step=_C;self.part_names={};self.cloud_parts=set();self.center=_B,_B,_B;self.radius=_C;self.focus_center=_B,_B,_B;self.focus_radius=_C;self.bbox=_A;self.ganancia=1.5;self.fmt=_D;self.errors=[]
def _texture_has_alpha(img):
	A=img
	if A is _A or A.mode!='RGBA':return False
	return min(A.getchannel('A').getdata())<250
def texturas_rotas(m):
	out={}
	if getattr(m,_E,_D)!=_D:return out
	B={p.tex_index for p in m.parts if p.group==bma7.ANIM_GROUP}
	for i in sorted(B):
		if not 0<=i<len(m.textures):continue
		t=m.textures[i]
		if t.n_colors<=16:continue
		A,C=textures.decode_4bpp(m.data,t)
		if A is not _A:out[i]=A
	return out
def _decodificador(m):
	if getattr(m,_E,_D)==_F:from..core.BT3 import ctex_BT3 as A;return A.decode
	return textures.decode
GANANCIA={_D:1.5,_F:1.12}
LIMITE_MUNDO=1e6
_IMG_CACHE={}
_IMG_CACHE_MAX=128
def _decode_cache(decode,data,t,fmt):
	import hashlib as I;E=getattr(t,'pix_off',0);B=getattr(t,'pix_bytes',getattr(t,'pix_size',0));F=getattr(t,'clut_off',0);C=getattr(t,'clut_bytes',getattr(t,'clut_size',0));D=I.blake2b(digest_size=16);G=memoryview(data)
	if B:D.update(G[E:E+B])
	if C:D.update(G[F:F+C])
	key=fmt,int(getattr(t,'width',0)),int(getattr(t,'height',0)),int(getattr(t,'n_colors',0)),B,C,D.digest();H=_IMG_CACHE.get(key)
	if H is not _A:A,err=H;return A.copy()if A is not _A else _A,err
	A,err=decode(data,t)
	if len(_IMG_CACHE)>=_IMG_CACHE_MAX:_IMG_CACHE.pop(next(iter(_IMG_CACHE)))
	_IMG_CACHE[key]=A,err;return A.copy()if A is not _A else _A,err
def build(m):
	A=Scene();A.fmt=getattr(m,_E,_D);A.ganancia=GANANCIA.get(A.fmt,1.5);decode=_decodificador(m)
	for t in m.textures:
		I,err=_decode_cache(decode,m.data,t,A.fmt)
		if err:A.errors.append(f"tex {t.index}: {err}")
		A.images.append(I);A.tex_alpha.append(_texture_has_alpha(I))
	A.tex_rota=texturas_rotas(m);C=[];J=[];entries=[]
	for p in m.parts:
		base=len(C);tris=[]
		for s in p.dl.strips:
			G=len(C)-base
			for v in s.vertices:O,P,Q=conv(v.x,v.y,v.z);C.append((O,P,Q,v.u,v.v,v.r/255.,v.g/255.,v.b/255.,v.a/255.));J.append(v.offset)
			for(a,b,R)in s.triangles():tris.append((G+a,G+b,G+R))
		if not tris:continue
		S=any(C[base+i][8]<.98 for A in tris for i in A);tex=p.tex_index if 0<=p.tex_index<len(A.images)else-1;alpha=S or tex>=0 and A.tex_alpha[tex];entries.append((p,base,tris,tex,alpha))
	if not C:return A
	H=np.asarray(C,dtype=np.float32);A.vertices=H
	if getattr(m,_E,_D)==_F:entries.sort(key=lambda e:(e[4],e[0].group,e[0].index))
	else:entries.sort(key=lambda e:(e[4],e[3]))
	F=[]
	for(p,base,tris,tex,alpha)in entries:
		start=len(F);D=B=_A
		for T in tris:
			for i in T:F.append(base+i)
		K=H[base:base+max(t for A in tris for t in A)+1,0:3];D,B=K.min(axis=0),K.max(axis=0);E=(D+B)*.5;U=float(np.linalg.norm(B-E));V=max(t for A in tris for t in A)+1;L=PartDraw(p,start,len(F)-start,tex,alpha,tuple(E.tolist()),U,tuple((B-D).tolist()),base,V);A.draws.append(L);A.by_part[p.group,p.index]=L
	A.indices=np.asarray(F,dtype=np.uint32);A.vert_offsets=np.asarray(J,dtype=np.int64);pos=H[:,0:3];M=np.isfinite(pos).all(axis=1)&(np.abs(pos).max(axis=1)<=LIMITE_MUNDO);N=pos[M]if M.any()else pos;D=N.min(axis=0);B=N.max(axis=0);A.bbox=tuple(D.tolist()),tuple(B.tolist());E=(D+B)*.5;A.center=tuple(E.tolist());A.radius=max(_C,float(np.linalg.norm(B-E)));A.coll_lines=_collision_lines(m);A.coll_faces=_collision_faces(m);A.limit_lines=_limit_lines(m);A.sphere_lines=_sphere_lines(m);A.grid_lines,A.grid_step=_grid_lines(A.radius);A.focus_center,A.focus_radius=_play_area(m,A);A.part_names={(p.group,p.index):part_name(p.group,p.index)for p in m.parts}
	if A.fmt!=_F:
		for(i,W)in clouds.marcar(m):
			clave=clouds.GRUPO_ANIM,i
			if clave in A.part_names:A.part_names[clave]+=f"  ({_tr("nubes")})";A.cloud_parts.add(clave)
	return A
def part_name(group,index):return f"{_tr("Parte")}_{group:02d}_{index:02d}"
def refresh_part(sc,part,draw):A=draw;C=sc.vertices[A.vert_start:A.vert_start+A.vert_count,0:3];D,B=C.min(axis=0),C.max(axis=0);E=(D+B)*.5;A.center=tuple(E.tolist());A.radius=float(np.linalg.norm(B-E));A.extent=tuple((B-D).tolist())
def refrescar_alpha(sc,draws=_A):
	B=draws
	for A in sc.draws if B is _A else B:col=sc.vertices[A.vert_start:A.vert_start+A.vert_count,8];C=bool(len(col))and float(col.min())<.98;tex=bool(0<=A.tex<len(sc.tex_alpha)and sc.tex_alpha[A.tex]);A.alpha=C or tex
def rebuild_limits(sc,m):sc.limit_lines=_limit_lines(m)
def rebuild_collision(sc,m):sc.coll_lines=_collision_lines(m);sc.coll_faces=_collision_faces(m)
def _play_area(m,sc):
	if len(m.limits)>=2 and m.limits[0]>_C:r=float(m.limits[0]);return conv(_B,m.limits[1],_B),r
	A=[v for z in m.sp2 if z.mesh for v in z.mesh.vertices]
	if A:a=np.asarray([conv(*p)for p in A],dtype=np.float32);D,B=a.min(axis=0),a.max(axis=0);C=(D+B)*.5;return tuple(C.tolist()),max(float(np.linalg.norm(B-C)),_C)
	return sc.center,sc.radius
def _grid_lines(radius):
	C=radius;step=1e1**round(math.log10(max(C,_C)/12.));A=math.ceil(C/step)*step;n=int(A/step)
	if n>80:step*=5;n=int(A/step)
	D=[]
	for i in range(-n,n+1):B=i*step;D+=[(B,-A,_B),(B,A,_B),(-A,B,_B),(A,B,_B)]
	return np.asarray(D,dtype=np.float32),step
def _collision_lines(m):
	out=[]
	for z in m.sp2:
		F=[z.mesh]+[s.mesh for s in z.submeshes]
		for A in F:
			if not A or not A.vertices:continue
			G=len(A.vertices)
			for f in A.faces:
				a,b,B=f.idx
				if max(a,b,B)>=G:continue
				C=conv(*A.vertices[a]);D=conv(*A.vertices[b]);E=conv(*A.vertices[B]);out+=[C,D,D,E,E,C]
	if not out:return
	return np.asarray(out,dtype=np.float32)
def _collision_faces(m):
	out=[]
	for z in m.sp2:
		for A in[z.mesh]+[s.mesh for s in z.submeshes]:
			if not A or not A.vertices:continue
			C=len(A.vertices)
			for f in A.faces:
				a,b,B=f.idx
				if max(a,b,B)>=C:continue
				out+=[conv(*A.vertices[a]),conv(*A.vertices[b]),conv(*A.vertices[B])]
	if not out:return
	return np.asarray(out,dtype=np.float32)
def _ring(radius,y,steps=64):
	A=radius;B=[]
	for i in range(steps):C=2*math.pi*i/steps;D=2*math.pi*(i+1)/steps;B.append(conv(math.cos(C)*A,y,math.sin(C)*A));B.append(conv(math.cos(D)*A,y,math.sin(D)*A))
	return B
RADIO_MARGEN=1e2
def limit_radius(m):return max(_C,float(m.limits[0])-RADIO_MARGEN)
def _flight_floor(m,techo):
	if len(m.limits)>=3 and m.limits[2]!=0:return float(m.limits[2])
	return _floor_level(m,techo)
def _limit_lines(m):
	if len(m.limits)<2 or m.limits[0]<=_C:return
	B,A=limit_radius(m),float(m.limits[1]);D=_flight_floor(m,A);C=[]
	for k in range(4):C+=_ring(B,A+(D-A)*k/3.)
	for i in range(0,64,2):a=2*math.pi*i/64;x,z=math.cos(a)*B,math.sin(a)*B;C+=[conv(x,A,z),conv(x,D,z)]
	return np.asarray(C,dtype=np.float32)
def barrier_mesh(m,segments=96,rep_u=_A,rep_v=_A):
	C=rep_v;B=rep_u;A=segments
	if len(m.limits)<2 or m.limits[0]<=_C:return
	r=limit_radius(m);D=float(m.limits[1]);F=_flight_floor(m,D);B=B or max(8.,round(2.*math.pi*r/16.));C=C or max(_C,round(abs(F-D)/16.));E=[]
	for s in range(A+1):a=2*math.pi*s/A;x,z=math.cos(a)*r,math.sin(a)*r;G=B*s/A;E.append(((conv(x,D,z),(G,_B)),(conv(x,F,z),(G,C))))
	out=[]
	for i in range(A):
		(L,M),(H,I)=E[i];(J,K),(N,O)=E[i+1]
		for(pos,P)in((L,M),(H,I),(J,K),(J,K),(H,I),(N,O)):out.append((*pos,*P))
	return np.asarray(out,dtype=np.float32)
def _floor_level(m,techo):
	A=techo;B=[v[1]for z in m.sp2 if z.mesh for v in z.mesh.vertices]
	if B:return max(B)
	return A+abs(A)*2.+3e2
def trigger_lines(objetos):
	A=[]
	for F in objetos:
		if F is _A:continue
		D,B,E=F['pos'];r=max(float(F.get('radius')or 1e1),4.);B=-B
		for axis in range(3):
			for i in range(24):
				for a in(2*math.pi*i/24,2*math.pi*(i+1)/24):
					G,s=math.cos(a)*r,math.sin(a)*r
					if axis==0:A.append(conv(D+G,B+s,E))
					elif axis==1:A.append(conv(D+G,B,E+s))
					else:A.append(conv(D,B+G,E+s))
		for C in((r*2.5,0,0),(0,r*2.5,0),(0,0,r*2.5)):A.append(conv(D-C[0],B-C[1],E-C[2]));A.append(conv(D+C[0],B+C[1],E+C[2]))
	return np.asarray(A,dtype=np.float32)if A else _A
def _sphere_lines(m):
	A=[]
	for node in m.sp1:
		for F in node.subs:
			r,B,C,D=F.sphere
			if r<=0:continue
			for axis in range(3):
				for i in range(0,24):
					G=2*math.pi*i/24;H=2*math.pi*(i+1)/24
					for a in(G,H):
						E,s=math.cos(a)*r,math.sin(a)*r
						if axis==0:A.append(conv(B+E,C+s,D))
						elif axis==1:A.append(conv(B+E,C,D+s))
						else:A.append(conv(B,C+E,D+s))
	if not A:return
	return np.asarray(A,dtype=np.float32)
def grupo_con_alfa(sc,grupo):
	if sc is _A or sc.vertices is _A:return
	C=B=0
	for(k,A)in sc.by_part.items():
		if k[0]!=grupo or not A.vert_count:continue
		D=sc.vertices[A.vert_start:A.vert_start+A.vert_count,8];B+=1;C+=1 if float(D.min())<.98 else 0
	if not B:return
	return C*2>=B
