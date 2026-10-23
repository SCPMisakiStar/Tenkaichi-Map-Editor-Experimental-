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
def conv_array(arr):A=arr;out=np.empty_like(A);out[:,0]=A[:,0];out[:,1]=A[:,2];out[:,2]=-A[:,1];return out
class PartDraw:
	__slots__='part','start','count','tex','alpha','center','radius','extent','vert_start','vert_count'
	def __init__(A,part,start,count,tex,alpha,center,radius,extent=(0,0,0),vert_start=0,vert_count=0):A.part=part;A.start=start;A.count=count;A.tex=tex;A.alpha=alpha;A.center=center;A.radius=radius;A.extent=extent;A.vert_start=vert_start;A.vert_count=vert_count
class Scene:
	def __init__(A):A.vertices=_A;A.indices=_A;A.draws=[];A.by_part={};A.images=[];A.tex_alpha=[];A.tex_rota={};A.vert_offsets=_A;A.coll_lines=_A;A.coll_faces=_A;A.limit_lines=_A;A.sphere_lines=_A;A.trigger_lines=_A;A.dsub_lines=_A;A.grid_lines=_A;A.grid_step=_C;A.part_names={};A.cloud_parts=set();A.center=_B,_B,_B;A.radius=_C;A.focus_center=_B,_B,_B;A.focus_radius=_C;A.bbox=_A;A.ganancia=1.5;A.fmt=_D;A.errors=[]
def _texture_has_alpha(img):
	A=img
	if A is _A or A.mode!='RGBA':return False
	return min(A.getchannel('A').getdata())<250
def texturas_rotas(m):
	out={}
	if getattr(m,_E,_D)!=_D:return out
	D={p.tex_index for p in m.parts if p.group==bma7.ANIM_GROUP}
	for A in sorted(D):
		if not 0<=A<len(m.textures):continue
		B=m.textures[A]
		if B.n_colors<=16:continue
		C,E=textures.decode_4bpp(m.data,B)
		if C is not _A:out[A]=C
	return out
def _decodificador(m):
	if getattr(m,_E,_D)==_F:from..core.BT3 import ctex_BT3 as A;return A.decode
	return textures.decode
GANANCIA={_D:1.5,_F:1.12}
LIMITE_MUNDO=1e6
def build(m):
	A=Scene();A.fmt=getattr(m,_E,_D);A.ganancia=GANANCIA.get(A.fmt,1.5);W=_decodificador(m)
	for M in m.textures:
		N,O=W(m.data,M)
		if O:A.errors.append(f"tex {M.index}: {O}")
		A.images.append(N);A.tex_alpha.append(_texture_has_alpha(N))
	A.tex_rota=texturas_rotas(m);D=[];P=[];G=[]
	for p in m.parts:
		base=len(D);tris=[]
		for Q in p.dl.strips:
			I=len(D)-base
			for B in Q.vertices:X,Y,Z=conv(B.x,B.y,B.z);D.append((X,Y,Z,B.u,B.v,B.r/255.,B.g/255.,B.b/255.,B.a/255.));P.append(B.offset)
			for(a,b,c)in Q.triangles():tris.append((I+a,I+b,I+c))
		if not tris:continue
		d=any(D[base+B][8]<.98 for A in tris for B in A);tex=p.tex_index if 0<=p.tex_index<len(A.images)else-1;J=d or tex>=0 and A.tex_alpha[tex];G.append((p,base,tris,tex,J))
	if not D:return A
	K=np.asarray(D,dtype=np.float32);A.vertices=K
	if getattr(m,_E,_D)==_F:G.sort(key=lambda e:(e[4],e[0].group,e[0].index))
	else:G.sort(key=lambda e:(e[4],e[3]))
	H=[]
	for(p,base,tris,tex,J)in G:
		R=len(H);E=C=_A
		for e in tris:
			for L in e:H.append(base+L)
		S=K[base:base+max(B for A in tris for B in A)+1,0:3];E,C=S.min(axis=0),S.max(axis=0);F=(E+C)*.5;f=float(np.linalg.norm(C-F));g=max(B for A in tris for B in A)+1;T=PartDraw(p,R,len(H)-R,tex,J,tuple(F.tolist()),f,tuple((C-E).tolist()),base,g);A.draws.append(T);A.by_part[p.group,p.index]=T
	A.indices=np.asarray(H,dtype=np.uint32);A.vert_offsets=np.asarray(P,dtype=np.int64);pos=K[:,0:3];U=np.isfinite(pos).all(axis=1)&(np.abs(pos).max(axis=1)<=LIMITE_MUNDO);V=pos[U]if U.any()else pos;E=V.min(axis=0);C=V.max(axis=0);A.bbox=tuple(E.tolist()),tuple(C.tolist());F=(E+C)*.5;A.center=tuple(F.tolist());A.radius=max(_C,float(np.linalg.norm(C-F)));A.coll_lines=_collision_lines(m);A.coll_faces=_collision_faces(m);A.limit_lines=_limit_lines(m);A.sphere_lines=_sphere_lines(m);A.grid_lines,A.grid_step=_grid_lines(A.radius);A.focus_center,A.focus_radius=_play_area(m,A);A.part_names={(p.group,p.index):part_name(p.group,p.index)for p in m.parts}
	if A.fmt!=_F:
		for(L,h)in clouds.marcar(m):
			clave=clouds.GRUPO_ANIM,L
			if clave in A.part_names:A.part_names[clave]+=f"  ({_tr("nubes")})";A.cloud_parts.add(clave)
	return A
def part_name(group,index):return f"{_tr("Parte")}_{group:02d}_{index:02d}"
def refresh_part(sc,part,draw):A=draw;C=sc.vertices[A.vert_start:A.vert_start+A.vert_count,0:3];D,B=C.min(axis=0),C.max(axis=0);E=(D+B)*.5;A.center=tuple(E.tolist());A.radius=float(np.linalg.norm(B-E));A.extent=tuple((B-D).tolist())
def refrescar_alpha(sc,draws=_A):
	B=draws
	for A in sc.draws if B is _A else B:C=sc.vertices[A.vert_start:A.vert_start+A.vert_count,8];D=bool(len(C))and float(C.min())<.98;tex=bool(0<=A.tex<len(sc.tex_alpha)and sc.tex_alpha[A.tex]);A.alpha=D or tex
def rebuild_limits(sc,m):sc.limit_lines=_limit_lines(m)
def rebuild_collision(sc,m):sc.coll_lines=_collision_lines(m);sc.coll_faces=_collision_faces(m)
def _play_area(m,sc):
	if len(m.limits)>=2 and m.limits[0]>_C:E=float(m.limits[0]);return conv(_B,m.limits[1],_B),E
	A=[B for A in m.sp2 if A.mesh for B in A.mesh.vertices]
	if A:B=np.asarray([conv(*p)for p in A],dtype=np.float32);F,C=B.min(axis=0),B.max(axis=0);D=(F+C)*.5;return tuple(D.tolist()),max(float(np.linalg.norm(C-D)),_C)
	return sc.center,sc.radius
def _grid_lines(radius):
	E=radius;A=1e1**round(math.log10(max(E,_C)/12.));B=math.ceil(E/A)*A;C=int(B/A)
	if C>80:A*=5;C=int(B/A)
	F=[]
	for G in range(-C,C+1):D=G*A;F+=[(D,-B,_B),(D,B,_B),(-B,D,_B),(B,D,_B)]
	return np.asarray(F,dtype=np.float32),A
def _collision_lines(m):
	out=[]
	for B in m.sp2:
		I=[B.mesh]+[A.mesh for A in B.submeshes]
		for A in I:
			if not A or not A.vertices:continue
			J=len(A.vertices)
			for K in A.faces:
				C,D,E=K.idx
				if max(C,D,E)>=J:continue
				F=conv(*A.vertices[C]);G=conv(*A.vertices[D]);H=conv(*A.vertices[E]);out+=[F,G,G,H,H,F]
	if not out:return
	return np.asarray(out,dtype=np.float32)
def _collision_faces(m):
	out=[]
	for B in m.sp2:
		for A in[B.mesh]+[A.mesh for A in B.submeshes]:
			if not A or not A.vertices:continue
			F=len(A.vertices)
			for G in A.faces:
				C,D,E=G.idx
				if max(C,D,E)>=F:continue
				out+=[conv(*A.vertices[C]),conv(*A.vertices[D]),conv(*A.vertices[E])]
	if not out:return
	return np.asarray(out,dtype=np.float32)
def _ring(radius,y,steps=64):
	B=steps;A=radius;C=[]
	for D in range(B):E=2*math.pi*D/B;F=2*math.pi*(D+1)/B;C.append(conv(math.cos(E)*A,y,math.sin(E)*A));C.append(conv(math.cos(F)*A,y,math.sin(F)*A))
	return C
RADIO_MARGEN=1e2
def limit_radius(m):return max(_C,float(m.limits[0])-RADIO_MARGEN)
def _flight_floor(m,techo):
	if len(m.limits)>=3 and m.limits[2]!=0:return float(m.limits[2])
	return _floor_level(m,techo)
def _limit_lines(m):
	if len(m.limits)<2 or m.limits[0]<=_C:return
	B,A=limit_radius(m),float(m.limits[1]);D=_flight_floor(m,A);C=[]
	for H in range(4):C+=_ring(B,A+(D-A)*H/3.)
	for I in range(0,64,2):E=2*math.pi*I/64;F,G=math.cos(E)*B,math.sin(E)*B;C+=[conv(F,A,G),conv(F,D,G)]
	return np.asarray(C,dtype=np.float32)
def barrier_mesh(m,segments=96,rep_u=_A,rep_v=_A):
	C=rep_v;B=rep_u;A=segments
	if len(m.limits)<2 or m.limits[0]<=_C:return
	D=limit_radius(m);E=float(m.limits[1]);G=_flight_floor(m,E);B=B or max(8.,round(2.*math.pi*D/16.));C=C or max(_C,round(abs(G-E)/16.));F=[]
	for H in range(A+1):I=2*math.pi*H/A;J,K=math.cos(I)*D,math.sin(I)*D;L=B*H/A;F.append(((conv(J,E,K),(L,_B)),(conv(J,G,K),(L,C))))
	out=[]
	for M in range(A):
		(R,S),(N,O)=F[M];(P,Q),(T,U)=F[M+1]
		for(pos,V)in((R,S),(N,O),(P,Q),(P,Q),(N,O),(T,U)):out.append((*pos,*V))
	return np.asarray(out,dtype=np.float32)
def _floor_level(m,techo):
	A=techo;B=[B[1]for A in m.sp2 if A.mesh for B in A.mesh.vertices]
	if B:return max(B)
	return A+abs(A)*2.+3e2
def trigger_lines(objetos):
	A=[]
	for G in objetos:
		if G is _A:continue
		D,B,E=G['pos'];F=max(float(G.get('radius')or 1e1),4.);B=-B
		for axis in range(3):
			for J in range(24):
				for K in(2*math.pi*J/24,2*math.pi*(J+1)/24):
					H,I=math.cos(K)*F,math.sin(K)*F
					if axis==0:A.append(conv(D+H,B+I,E))
					elif axis==1:A.append(conv(D+H,B,E+I))
					else:A.append(conv(D,B+H,E+I))
		for C in((F*2.5,0,0),(0,F*2.5,0),(0,0,F*2.5)):A.append(conv(D-C[0],B-C[1],E-C[2]));A.append(conv(D+C[0],B+C[1],E+C[2]))
	return np.asarray(A,dtype=np.float32)if A else _A
def _sphere_lines(m):
	A=[]
	for J in m.sp1:
		for K in J.subs:
			B,C,D,E=K.sphere
			if B<=0:continue
			for axis in range(3):
				for H in range(0,24):
					L=2*math.pi*H/24;M=2*math.pi*(H+1)/24
					for I in(L,M):
						F,G=math.cos(I)*B,math.sin(I)*B
						if axis==0:A.append(conv(C+F,D+G,E))
						elif axis==1:A.append(conv(C+F,D,E+G))
						else:A.append(conv(C,D+F,E+G))
	if not A:return
	return np.asarray(A,dtype=np.float32)
def grupo_con_alfa(sc,grupo):
	if sc is _A or sc.vertices is _A:return
	C=B=0
	for(D,A)in sc.by_part.items():
		if D[0]!=grupo or not A.vert_count:continue
		E=sc.vertices[A.vert_start:A.vert_start+A.vert_count,8];B+=1;C+=1 if float(E.min())<.98 else 0
	if not B:return
	return C*2>=B
