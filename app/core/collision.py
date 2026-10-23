_P='mb,fbc->fmc'
_O='<2i'
_N='<4i'
_M='<4f'
_L='existing'
_K='faces'
_J='neighbors'
_I='half'
_H='center'
_G=b'\x00'
_F=False
_E=True
_D='<i'
_C=1.
_B=.0
_A=None
import heapq,math,struct,numpy as np
FLAG_DEFAULT=2
WALL_MODIFIER=301989888
SURFACES=(2,'Tierra/Roca'),(16,'Césped'),(8,'Arena/Nieve'),(1,'Construcción'),(4,'Superficie lisa'),(32,'Madera'),(64,'Bloqueo'),(128,'Ring'),(0,'Sin tipo')
GRID=8
STEP=3e2
MARGIN=55.
SIGNATURE=b'BMAC'
HEADSZ=16
HALF=15e1
ALIGN=16
def align_up(v,a=ALIGN):return(v+a-1)//a*a
def triangles_from_parts(parts):
	tris=[]
	for p in parts:
		for E in p.dl.strips:
			A=E.vertices
			for(B,C,D)in E.triangles():tris.append(((A[B].x,A[B].y,A[B].z),(A[C].x,A[C].y,A[C].z),(A[D].x,A[D].y,A[D].z)))
	return tris
def cylinder_mask(tris,center,radius):
	G=radius;D=np.asarray(tris,dtype=np.float64)
	if D.ndim!=3 or not len(D):return np.zeros(0,dtype=bool)
	p=D[:,:,0:2]-np.asarray(center[:2],dtype=np.float64);H=float(G)*float(G);E=((p**2).sum(axis=2)<=H).any(axis=1)
	for I in range(3):A=p[:,I];B=p[:,(I+1)%3];F=B-A;M=(F**2).sum(axis=1);N=np.clip(-(A*F).sum(axis=1)/np.maximum(M,1e-12),_B,_C);O=A+F*N[:,_A];E|=(O**2).sum(axis=1)<=H
	A,B,C=p[:,0],p[:,1],p[:,2];J=A[:,0]*B[:,1]-A[:,1]*B[:,0];K=B[:,0]*C[:,1]-B[:,1]*C[:,0];L=C[:,0]*A[:,1]-C[:,1]*A[:,0];E|=(J>=0)&(K>=0)&(L>=0)|(J<=0)&(K<=0)&(L<=0);return E
def _clip_half(poly,cx,cy,nx,ny,lim):
	D=poly;E=[];H=len(D)
	for I in range(H):
		A=D[I];B=D[(I+1)%H];C=nx*(A[0]-cx)+ny*(A[1]-cy)-lim;F=nx*(B[0]-cx)+ny*(B[1]-cy)-lim
		if C<=_B:E.append(A)
		if C<_B<F or F<_B<C:G=C/(C-F);E.append((A[0]+(B[0]-A[0])*G,A[1]+(B[1]-A[1])*G,A[2]+(B[2]-A[2])*G))
	return E
def clip_to_cylinder(tris,center,radius,segments=32,min_area=.0001):
	I=segments;H=center;E=radius;P=cylinder_mask(tris,H,E);J,K=float(H[0]),float(H[1]);Q=float(E)*float(E);R=[(math.cos(2*math.pi*(A+.5)/I),math.sin(2*math.pi*(A+.5)/I))for A in range(I)];out=[]
	for(S,T)in zip(tris,P):
		if not T:continue
		p=[(float(A[0]),float(A[1]),float(A[2]))for A in S]
		if all((A[0]-J)**2+(A[1]-K)**2<=Q for A in p):out.append(tuple(p));continue
		A=p
		for(U,V)in R:
			A=_clip_half(A,J,K,U,V,E)
			if len(A)<3:break
		if len(A)<3:continue
		for L in range(1,len(A)-1):
			B,F,G=A[0],A[L],A[L+1];C=F[0]-B[0],F[1]-B[1],F[2]-B[2];D=G[0]-B[0],G[1]-B[1],G[2]-B[2];M=C[1]*D[2]-C[2]*D[1];N=C[2]*D[0]-C[0]*D[2];O=C[0]*D[1]-C[1]*D[0]
			if M*M+N*N+O*O>min_area:out.append((B,F,G))
	return out
def drape(tris,center,radius,step=_A):
	d=radius;Q=center;B=step
	if not tris:return tris
	F=np.asarray(tris,dtype=np.float64);e,f=float(Q[0]),float(Q[1]);R=float(d)
	if B is _A:B=min(max(R/4e1,25.),12e1)
	C=int(math.ceil(2.*(R+B)/B))+1;K=e-B*(C-1)/2.;L=f-B*(C-1)/2.;H=np.full((C,C),-1e30);M,N,E=F[:,0,0:2],F[:,1,0:2],F[:,2,0:2];S=(N[:,1]-E[:,1])*(M[:,0]-E[:,0])+(E[:,0]-N[:,0])*(M[:,1]-E[:,1]);g=np.arange(C)
	for A in range(len(F)):
		if abs(S[A])<1e-09:continue
		q,r=F[A,:,0].min(),F[A,:,0].max();s,t=F[A,:,1].min(),F[A,:,1].max();T=max(0,int(math.ceil((q-K)/B)));U=min(C-1,int(math.floor((r-K)/B)));V=max(0,int(math.ceil((s-L)/B)));W=min(C-1,int(math.floor((t-L)/B)))
		if T>U or V>W:continue
		u=K+g[T:U+1]*B;v=L+g[V:W+1]*B;h,i=np.meshgrid(u,v,indexing='ij');X=((N[A,1]-E[A,1])*(h-E[A,0])+(E[A,0]-N[A,0])*(i-E[A,1]))/S[A];Y=((E[A,1]-M[A,1])*(h-E[A,0])+(M[A,0]-E[A,0])*(i-E[A,1]))/S[A];j=_C-X-Y;k=(X>=-1e-06)&(Y>=-1e-06)&(j>=-1e-06)
		if not k.any():continue
		w=X*F[A,0,2]+Y*F[A,1,2]+j*F[A,2,2];l=H[T:U+1,V:W+1];np.maximum(l,np.where(k,w,-1e30),out=l)
	G=H>-1e29
	for _ in range(2):
		if G.all():break
		m=np.zeros((C,C));Z=np.zeros((C,C))
		for a in(-1,0,1):
			for b in(-1,0,1):
				if not a and not b:continue
				x=np.roll(np.where(G,H,_B),(a,b),(0,1));n=np.roll(G,(a,b),(0,1));m+=np.where(n,x,_B);Z+=n
		O=~G&(Z>0);H[O]=m[O]/Z[O];G|=O
	out=[];y=(R+B*1.6)**2
	for I in range(C-1):
		for J in range(C-1):
			P=[(I,J),(I+1,J),(I+1,J+1),(I,J+1)];c=[G[A][B]for(A,B)in P]
			if sum(c)<3:continue
			o=[K+A*B for(A,C)in P];p=[L+A*B for(C,A)in P]
			if min((o[A]-e)**2+(p[A]-f)**2 for A in range(4))>y:continue
			z=[H[A][B]for(A,B)in P];D=[(o[A],p[A],z[A])for A in range(4)]
			if all(c):
				if(I+J)%2:out.append((D[0],D[1],D[2]));out.append((D[0],D[2],D[3]))
				else:out.append((D[0],D[1],D[3]));out.append((D[1],D[2],D[3]))
			else:A0=[D[A]for A in range(4)if c[A]];out.append(tuple(A0))
	return clip_to_cylinder(out,Q,d)
def tolerancia(tris,tope=.5):
	if not tris:return tope
	A=np.asarray([B for A in tris for B in A],dtype=np.float64);B=float(np.linalg.norm(A.max(axis=0)-A.min(axis=0)));return max(.001,min(tope,B*.0002))
def weld(tris,tol=.5,indices=_F):
	C=[];G={};E=[];origen=[];H=set();F=_C/max(tol,1e-06)
	for(I,J)in enumerate(tris):
		A=[]
		for B in J:
			key=round(B[0]*F),round(B[1]*F),round(B[2]*F);D=G.get(key)
			if D is _A:D=len(C);G[key]=D;C.append((float(B[0]),float(B[1]),float(B[2])))
			A.append(D)
		if len(set(A))!=3:continue
		base=A.index(min(A));clave=A[base],A[(base+1)%3],A[(base+2)%3]
		if clave in H:continue
		H.add(clave);E.append(tuple(A));origen.append(I)
	if indices:return C,E,origen
	return C,E
def plane_of(verts,face):
	C=face;B=verts;D=np.asarray(B[C[0]],dtype=np.float64);F=np.asarray(B[C[1]],dtype=np.float64);G=np.asarray(B[C[2]],dtype=np.float64);A=np.cross(F-D,G-D);E=np.linalg.norm(A)
	if E<1e-09:return
	A=A/E;return float(A[0]),float(A[1]),float(A[2]),float(np.dot(A,D))
def face_up(verts,face):
	B=verts;A=face;C=np.asarray(B[A[0]],dtype=np.float64);D=np.asarray(B[A[1]],dtype=np.float64);E=np.asarray(B[A[2]],dtype=np.float64)
	if np.cross(D-C,E-C)[1]>_B:return A[0],A[2],A[1]
	return tuple(A)
def slope_degrees(plane):return math.degrees(math.acos(min(_C,max(_B,-plane[1]))))
def filter_faces(verts,faces,max_slope=_A,min_area=_C,orient=_E,origen=_A):
	F=max_slope;B=verts;C=[];D=[];G=[]
	for(I,A)in enumerate(faces):
		if orient:A=face_up(B,A)
		E=plane_of(B,A)
		if E is _A:continue
		H=np.asarray(B[A[0]]);J=np.asarray(B[A[1]]);K=np.asarray(B[A[2]])
		if .5*float(np.linalg.norm(np.cross(J-H,K-H)))<min_area:continue
		if F is not _A and slope_degrees(E)>F:continue
		C.append(A);D.append(E)
		if origen is not _A:G.append(origen[I])
	if origen is not _A:return C,D,G
	return C,D
def grid_from_map(m):
	if not m.sp2:return
	B=[]
	for A in m.sp2:B.append({_H:(A.center[0],A.center[1],A.center[2]),_I:float(A.extent[0]),_J:list(A.neighbors),_L:_E})
	return B
def flatten(verts,faces,height=_A):
	C=height;B=verts
	if C is _A:
		A={}
		for D in faces:E=np.asarray(B[D[0]],dtype=np.float64);F=np.asarray(B[D[1]],dtype=np.float64);G=np.asarray(B[D[2]],dtype=np.float64);H=.5*float(np.linalg.norm(np.cross(F-E,G-E)));key=round((E[1]+F[1]+G[1])/3.,1);A[key]=A.get(key,_B)+H
		C=max(A,key=A.get)if A else _B
	return[(A[0],C,A[2])for A in B],C
def offset(verts,dy):return[(A[0],A[1]+dy,A[2])for A in verts]
def build_grid(verts,faces,step=STEP):
	A=step;B=np.asarray([verts[B]for A in faces for B in A],dtype=np.float64)
	if not len(B):return
	F=max(abs(B[:,0]).max(),abs(B[:,2]).max(),A);side=max(GRID,int(math.ceil(F/HALF)));G=HALF;C=[]
	for D in range(side):
		for E in range(side):H=-(side-1)*HALF+A*E;I=(side-1)*HALF-A*D;C.append({_H:(H,-_B,I),_I:G,_J:_neighbors(D,E,side),_L:_F})
	return C
def _neighbors(row,col,side=GRID):
	out=[]
	for A in(-1,0,1):
		for B in(-1,0,1):
			if A==0 and B==0:continue
			C,D=row+A,col+B
			if 0<=C<side and 0<=D<side:out.append(C*side+D)
	return sorted(out)
def _seg_hit(a,b,c,d):
	def A(o,p,q):return(p[0]-o[0])*(q[1]-o[1])-(p[1]-o[1])*(q[0]-o[0])
	def B(o,p,q):return min(o[0],p[0])-1e-06<=q[0]<=max(o[0],p[0])+1e-06 and min(o[1],p[1])-1e-06<=q[1]<=max(o[1],p[1])+1e-06
	C,D,E,F=A(a,b,c),A(a,b,d),A(c,d,a),A(c,d,b)
	if abs(C)>1e-06 and abs(D)>1e-06 and abs(E)>1e-06 and abs(F)>1e-06:return(C>0)!=(D>0)and(E>0)!=(F>0)
	return abs(C)<=1e-06 and B(a,b,c)or abs(D)<=1e-06 and B(a,b,d)or abs(E)<=1e-06 and B(c,d,a)or abs(F)<=1e-06 and B(c,d,b)
def _point_seg(p,a,b):A,B=b[0]-a[0],b[1]-a[1];C=A*A+B*B;D=_B if C<1e-09 else max(_B,min(_C,((p[0]-a[0])*A+(p[1]-a[1])*B)/C));return math.hypot(a[0]+D*A-p[0],a[1]+D*B-p[1])
def _in_poly(p,poly):
	B=poly;C=[];D=len(B)
	for E in range(D):A,F=B[E],B[(E+1)%D];C.append((F[0]-A[0])*(p[1]-A[1])-(F[1]-A[1])*(p[0]-A[0]))
	return not(any(A<0 for A in C)and any(A>0 for A in C))
def _tri_rect_distance(tri,lo,hi):
	C=hi;B=lo;A=[(A[0],A[2])for A in tri];D=[(B[0],B[1]),(C[0],B[1]),(C[0],C[1]),(B[0],C[1])]
	for E in range(3):
		for F in range(4):
			if _seg_hit(A[E],A[(E+1)%3],D[F],D[(F+1)%4]):return _B
	if any(B[0]<=p[0]<=C[0]and B[1]<=p[1]<=C[1]for p in A):return _B
	if any(_in_poly(p,A)for p in D):return _B
	G=1e18
	for E in range(3):
		for F in range(4):G=min(G,_point_seg(A[E],D[F],D[(F+1)%4]),_point_seg(D[F],A[E],A[(E+1)%3]))
	return G
def assign(cells,verts,faces,rescate=_E):
	D=faces;B=verts;A=cells
	if D:N=np.asarray(B,dtype=np.float64);O=np.asarray(D,dtype=np.int64);P,Q=N[O][:,:,0],N[O][:,:,2];J=np.stack([P.min(axis=1),Q.min(axis=1)],axis=1);K=np.stack([P.max(axis=1),Q.max(axis=1)],axis=1)
	for E in A:
		R,Y,S=E[_H];L=E[_I];F=R-L,S-L;G=R+L,S+L
		if not D:E[_K]=[];continue
		U=(J[:,0]>G[0]+MARGIN)|(K[:,0]<F[0]-MARGIN)|(J[:,1]>G[1]+MARGIN)|(K[:,1]<F[1]-MARGIN);T=(J[:,0]>=F[0])&(K[:,0]<=G[0])&(J[:,1]>=F[1])&(K[:,1]<=G[1]);M=np.nonzero(T)[0].tolist()
		for H in np.nonzero(~U&~T)[0].tolist():
			C=D[H];V=B[C[0]],B[C[1]],B[C[2]]
			if _tri_rect_distance(V,F,G)<=MARGIN:M.append(H)
		M.sort();E[_K]=M
	I=set(range(len(D)))
	for E in A:I.difference_update(E[_K])
	if not rescate or not I or not A:return A,len(I)
	W=np.asarray([(A[_H][0],A[_H][2])for A in A],dtype=np.float64)
	for H in sorted(I):C=D[H];p=np.asarray([B[C[0]],B[C[1]],B[C[2]]],dtype=np.float64).mean(axis=0);X=int(np.argmin(np.linalg.norm(W-(p[0],p[2]),axis=1)));A[X][_K].append(H)
	return A,len(I)
def build_bvh(boxes,order):
	C=boxes;B=[]
	def E(items):
		A=items;D=len(B);B.append(_A);F=np.minimum.reduce([C[A][0]for A in A]);G=np.maximum.reduce([C[A][1]for A in A])
		if len(A)==1:B[D]=F,G,A[0],-1;return D
		axis=int(np.argmax(G-F));A=sorted(A,key=lambda i:(C[i][0][axis]+C[i][1][axis])*.5);H=len(A)//2;I=E(A[:H]);J=E(A[H:]);B[D]=F,G,I,J;return D
	E(list(order));return B
def flag_for(surface,plane,mark_walls=_E):
	if mark_walls and abs(plane[1])<=.5:return int(surface)|WALL_MODIFIER
	return int(surface)
def pack_mesh(verts,faces,planes,indices,base,flags=_A):
	X='<6f';R={};D=[];E=[]
	for I in indices:
		Y=faces[I];J=FLAG_DEFAULT if flags is _A else flags[I];A=[]
		for B in Y:
			H=R.get(B)
			if H is _A:H=len(D);R[B]=H;D.append(verts[B])
			A.append(H)
		E.append((A,planes[I],J))
	S=[]
	for(A,c,d)in E:T=np.asarray([D[A]for A in A],dtype=np.float32);S.append((T.min(axis=0),T.max(axis=0)))
	K=build_bvh(S,range(len(E)));L=base;M=align_up(L+48);N=M+16*len(D);O=N+32*len(E);U=O+32*len(K);V=bytearray(U-base)
	def C(off,fmt,*A):struct.pack_into(fmt,V,off-base,*A)
	C(L,'<6i',len(K),len(E),0,O>>2,N>>2,M>>2);W=np.asarray(D,dtype=np.float64)[:,:3];C(L+24,X,*W.min(axis=0),*W.max(axis=0))
	for(F,B)in enumerate(D):C(M+16*F,_M,B[0],B[1],B[2],_C)
	for(F,(A,Z,J))in enumerate(E):G=N+32*F;C(G,_N,J,A[0],A[1],A[2]);C(G+16,_M,*Z)
	for(F,(P,Q,a,b))in enumerate(K):G=O+32*F;C(G,X,float(P[0]),float(P[1]),float(P[2]),float(Q[0]),float(Q[1]),float(Q[2]));C(G+24,_O,a,b)
	return bytes(V),U
def appended_start(map_data):
	A=map_data;count=struct.unpack_from(_D,A,76)[0];C=struct.unpack_from(_D,A,80)[0]
	if count<=0 or C<=0:return
	D=set()
	for F in range(count):
		G=C+64*F
		for H in(4,12):
			E=struct.unpack_from(_D,A,G+H)[0]
			if E>HEADSZ:D.add(E)
	for B in sorted(A-HEADSZ for A in D):
		if 0<=B and B+4<=len(A)and bytes(A[B:B+4])==SIGNATURE:return B
def write(map_data,cells,verts,faces,planes,flags=_A):
	C=cells;data=bytearray(map_data);P=bool(C)and C[0].get(_L);L=appended_start(bytes(data))
	if L is not _A:del data[L:]
	M=align_up(len(data));data.extend(_G*(M-len(data)));N=bytearray(HEADSZ);N[0:4]=SIGNATURE;data+=N;D=bytearray();B=M+HEADSZ;H=[]
	for A in C:
		if not A[_K]:H.append(0);continue
		Q,I=pack_mesh(verts,faces,planes,A[_K],B,flags);D+=Q;E=align_up(I)-I;D+=_G*E;H.append(B);B=I+E
	if P:
		J=struct.unpack_from(_D,data,80)[0];data+=D
		for F in range(len(C)):struct.pack_into(_D,data,J+64*F+4,H[F])
		return bytes(data)
	O=[]
	for A in C:O.append(B);D+=struct.pack(f"<{len(A[_J])}i",*A[_J]);B+=4*len(A[_J])
	E=align_up(B)-B;D+=_G*E;B+=E;J=B;K=bytearray()
	for(F,A)in enumerate(C):G=bytearray(64);struct.pack_into('<8i',G,0,0,H[F],len(A[_J]),O[F],0,0,0,0);struct.pack_into('<f',G,28,A[_I]*math.sqrt(2.));R,S,T=A[_H];struct.pack_into(_M,G,32,R,S,T,_C);struct.pack_into(_M,G,48,A[_I],_B,A[_I],_C);K+=G
	D+=K;B+=len(K);data+=D;struct.pack_into(_D,data,76,len(C));struct.pack_into(_D,data,80,J);return bytes(data)
def clear(map_data):
	data=bytearray(map_data);A=struct.unpack_from(_D,data,80)[0];count=struct.unpack_from(_D,data,76)[0]
	for B in range(count):struct.pack_into(_D,data,A+64*B+4,0);struct.pack_into(_O,data,A+64*B+20,0,0)
	return bytes(data)
def stats(m):
	A=[A for A in m.sp2 if A.mesh];D=sum(len(A.mesh.faces)for A in A);B=set()
	for C in A:
		for E in C.mesh.faces:B.add(tuple(sorted(tuple(round(A,2)for A in C.mesh.vertices[A])for A in E.idx)))
	return len(A),D,len(B)
LOOP_MAX=1500
MERGE_DEPTH=7
def _plane_key(pl):return round(pl[0],3),round(pl[1],3),round(pl[2],3),round(pl[3],1)
def _components(faces):
	E=faces;I={}
	for(A,B)in enumerate(E):
		for C in range(3):F=tuple(sorted((B[C],B[(C+1)%3])));I.setdefault(F,[]).append(A)
	D=set();out=[]
	for A in range(len(E)):
		if A in D:continue
		G=[A];D.add(A);J=[]
		while G:
			K=G.pop();J.append(K);B=E[K]
			for C in range(3):
				F=tuple(sorted((B[C],B[(C+1)%3])))
				for H in I[F]:
					if H not in D:D.add(H);G.append(H)
		out.append(J)
	return out
def _boundary_loops(faces,group):
	K=group;J=faces;count={}
	for I in K:
		A=J[I]
		for B in range(3):key=tuple(sorted((A[B],A[(B+1)%3])));count[key]=count.get(key,0)+1
	C={};F=0
	for I in K:
		A=J[I]
		for B in range(3):
			L,M=A[B],A[(B+1)%3]
			if count[tuple(sorted((L,M)))]==1:C.setdefault(L,[]).append(M);F+=1
	if not C:return
	N=[]
	while F:
		D=_A
		for(O,G)in C.items():
			if G:D=O;break
		if D is _A:break
		E=[D];H=C[D].pop();F-=1
		while H!=D:
			G=C.get(H)
			if not G:E=_A;break
			E.append(H);H=G.pop();F-=1
		if E and len(E)>=3:N.append(E)
	return N or _A
def _signed_area(loop,pts):
	A=loop;B=_B;C=len(A)
	for D in range(C):E,F=pts[A[D]];G,H=pts[A[(D+1)%C]];B+=E*H-G*F
	return B*.5
def _bridge(outer,holes,pts):
	E=holes;C=pts;A=list(outer);E=sorted(E,key=lambda h:-max(C[A][0]for A in h))
	for B in E:
		F=max(range(len(B)),key=lambda k:C[B[k]][0]);G=C[B[F]];D,H=_A,1e30
		for(K,L)in enumerate(A):
			p=C[L];I=(p[0]-G[0])**2+(p[1]-G[1])**2
			if I<H:D,H=K,I
		if D is _A:return
		J=B[F:]+B[:F];A=A[:D+1]+J+[J[0]]+A[D:]
	return A
def _basis(normal):B=np.asarray(normal,dtype=np.float64);C=np.array([_B,_B,_C])if abs(B[1])>.9 else np.array([_B,_C,_B]);A=np.cross(B,C);A/=max(np.linalg.norm(A),1e-09);return A,np.cross(B,A)
def _drop_collinear(loop,verts,tol=.001):
	D=verts;A=loop;out=[];E=len(A)
	for B in range(E):
		F=np.asarray(D[A[B-1]],dtype=np.float64);C=np.asarray(D[A[B]],dtype=np.float64);G=np.asarray(D[A[(B+1)%E]],dtype=np.float64);H=np.linalg.norm(np.cross(C-F,G-C))
		if H>tol*max(_C,np.linalg.norm(C-F)*np.linalg.norm(G-C)):out.append(A[B])
	return out
def _ear_clip(loop,pts2):
	I=pts2;B=loop;A=list(range(len(B)));Q=_B
	for R in range(len(A)):Y,Z=I[R];a,b=I[(R+1)%len(A)];Q+=Y*b-a*Z
	if Q<0:A.reverse()
	tris=[];S=0;limit=6*len(B)+32
	while len(A)>3 and S<limit:
		S+=1;T=_F;J=_A
		for M in range(len(A)):
			N,O,P=A[M-1],A[M],A[(M+1)%len(A)];C,D=I[N];E,F=I[O];G,H=I[P];U=(E-C)*(H-D)-(F-D)*(G-C)
			if U<=1e-09:continue
			V=_F
			for W in A:
				if W in(N,O,P):continue
				K,L=I[W]
				if abs(K-C)<1e-06 and abs(L-D)<1e-06 or abs(K-E)<1e-06 and abs(L-F)<1e-06 or abs(K-G)<1e-06 and abs(L-H)<1e-06:continue
				c=(E-C)*(L-D)-(F-D)*(K-C);d=(G-E)*(L-F)-(H-F)*(K-E);e=(C-G)*(L-H)-(D-H)*(K-G)
				if c>1e-09 and d>1e-09 and e>1e-09:V=_E;break
			if V:continue
			f=(E-C)**2+(F-D)**2;g=(G-E)**2+(H-F)**2;h=(C-G)**2+(D-H)**2;X=U/max(f+g+h,1e-12)
			if J is _A or X>J[0]:J=X,M,(B[N],B[O],B[P])
		if J is not _A:tris.append(J[2]);A.pop(J[1]);T=_E
		if not T:return
	if len(A)==3:tris.append((B[A[0]],B[A[1]],B[A[2]]))
	return tris
def _global_boundary(faces):
	count={}
	for A in faces:
		for B in range(3):C=tuple(sorted((A[B],A[(B+1)%3])));count[C]=count.get(C,0)+1
	return{A for(A,B)in count.items()if B==1}
def _adjacency(faces):
	C=faces;D={}
	for(H,E)in enumerate(C):
		for F in range(3):G=tuple(sorted((E[F],E[(F+1)%3])));D.setdefault(G,[]).append(H)
	B=[[]for A in C]
	for(G,A)in D.items():
		if len(A)==2:B[A[0]].append(A[1]);B[A[1]].append(A[0])
	return B
def _regions(verts,faces,planes,angle_deg,dev):
	G=planes;C=faces;J=_adjacency(C);limit=math.cos(math.radians(max(angle_deg,_B)));D=[_F]*len(C);out=[]
	for B in range(len(C)):
		if D[B]:continue
		D[B]=_E;E=G[B];H=np.asarray(E[:3],dtype=np.float64);I=[B];F=[B]
		while F:
			K=F.pop()
			for A in J[K]:
				if D[A]:continue
				L=np.asarray(G[A][:3],dtype=np.float64)
				if float(np.dot(H,L))<limit:continue
				if max(abs(float(np.dot(H,verts[A]))-E[3])for A in C[A])>dev:continue
				D[A]=_E;I.append(A);F.append(A)
		out.append((I,E))
	return out
def _merge_split(verts,sub,seed,depth=0):
	E=depth;D=seed;C=verts;A=sub
	if len(A)<2:return
	K=_merge_region(C,A,D)
	if K is not _A:return K
	if E>=MERGE_DEPTH or len(A)<8:return
	B=np.array([[sum(C[A][B]for A in A)/3. for B in range(3)]for A in A],dtype=np.float64);F=int(np.argmax(B.max(axis=0)-B.min(axis=0)));L=float(np.median(B[:,F]));G=[A for(A,B)in zip(A,B)if B[F]<=L];H=[A for(A,B)in zip(A,B)if B[F]>L]
	if not G or not H:return
	I=_merge_split(C,G,D,E+1);J=_merge_split(C,H,D,E+1)
	if I is _A and J is _A:return
	return(I if I is not _A else G)+(J if J is not _A else H)
def simplify(verts,faces,planes,angle_deg=_B,orient=_E):
	G=angle_deg;D=planes;C=verts;A=faces
	if not A:return A,D
	M=max(G,_B)*.4+_C;E=[];F=[]
	for(H,N)in _regions(C,A,D,G,M):
		I=[A[B]for B in H];J=_merge_split(C,I,N)if len(I)>1 else _A
		if J:
			for B in J:
				B=face_up(C,B)if orient else B;K=plane_of(C,B)
				if K is not _A:E.append(B);F.append(K)
		else:
			for L in H:E.append(A[L]);F.append(D[L])
	return E,F
def _merge_region(verts,sub,seed):
	F=verts;G=_boundary_loops(sub,range(len(sub)))
	if not G:return
	K,L=_basis(seed[:3]);B={}
	for A in G:
		for H in A:B[H]=float(np.dot(F[H],K)),float(np.dot(F[H],L))
	C=[]
	for A in G:
		A=_drop_collinear(A,F)
		if len(A)>=3:C.append(A)
	if not C:return
	M=[abs(_signed_area(A,B))for A in C];J=int(np.argmax(M));D=C[J]
	if _signed_area(D,B)<0:D=D[::-1]
	I=[]
	for(N,A)in enumerate(C):
		if N==J:continue
		I.append(A if _signed_area(A,B)>0 else A[::-1])
	E=_bridge(D,I,B)if I else D
	if not E or len(E)<3 or len(E)>LOOP_MAX:return
	return _ear_clip(E,[B[A]for A in E])
def scaled_grid(verts,faces,lado=GRID):
	B=mesh_reach(verts,faces)
	if B<=0:return _A,HALF
	A=max(HALF,math.ceil((B+_C)/lado));C=[]
	for D in range(lado):
		for E in range(lado):F=-(lado-1)*A+A*2.*E;G=(lado-1)*A-A*2.*D;C.append({_H:(F,-_B,G),_I:float(A),_J:_neighbors(D,E,lado),_L:_F})
	return C,float(A)
def mesh_reach(verts,faces):
	A=np.asarray([verts[B]for A in faces for B in A],dtype=np.float64)
	if not len(A):return _B
	return float(max(abs(A[:,0]).max(),abs(A[:,2]).max()))
def grid_reach(cells):return max(abs(A[_H][0])+A[_I]for A in cells)
def faces_outside(cells,total):
	A=set()
	for B in cells:A.update(B.get(_K,[]))
	return total-len(A)
def _walkable(verts,face):A=plane_of(verts,face);return A is not _A and A[1]<-.5
_BARI=(1/3,1/3,1/3),(.6,.2,.2),(.2,.6,.2),(.2,.2,.6),(.45,.45,.1),(.1,.45,.45),(.45,.1,.45)
def ocupacion(ref_verts,ref_faces,celda):
	F=celda;I=np.asarray(ref_verts,dtype=np.float64);C=I[np.asarray(ref_faces,dtype=np.int64)];J=np.linalg.norm(C-C[:,[1,2,0],:],axis=2).max(axis=1);G=np.clip(np.ceil(J/(F*.4)).astype(np.int64),1,600);H=[]
	for A in np.unique(G).tolist():K=C[G==A];D,E=np.meshgrid(np.arange(A+1),np.arange(A+1),indexing='ij');B=D+E<=A;L=np.stack([D[B],E[B],A-D[B]-E[B]],axis=1)/float(A);H.append(np.einsum(_P,L,K).reshape(-1,3))
	M=np.concatenate(H,axis=0);return set(map(tuple,np.floor(M/F).astype(np.int64).tolist()))
def apoyadas(verts,faces,planes,flags,ref_verts,ref_faces,celda=24.,minimo=.5):
	F=celda;E=ref_faces;D=planes;A=faces
	if not A or not E:return A,D,flags,0
	I=ocupacion(ref_verts,E,F);J=np.asarray(verts,dtype=np.float64);K=J[np.asarray(A,dtype=np.int64)];G=np.asarray(_BARI,dtype=np.float64);L=np.einsum(_P,G,K);M=np.floor(L/F).astype(np.int64);B=[];tope=minimo*len(G)
	for(N,O)in enumerate(M.tolist()):
		H=0
		for C in O:
			if(C[0],C[1],C[2])in I:H+=1
		if H>=tope:B.append(N)
	P=len(A)-len(B);return[A[B]for B in B],[D[A]for A in B],[flags[A]for A in B]if flags else flags,P
PESO_BORDE=4e1
def _cuadricas(verts,faces):
	C=np.asarray(verts,dtype=np.float64);E=[np.zeros((4,4))for A in range(len(C))];L=[_B]*len(C);J={}
	for B in faces:
		K,O,P=C[B[0]],C[B[1]],C[B[2]];A=np.cross(O-K,P-K);F=np.linalg.norm(A)
		if F<1e-12:continue
		A=A/F;p=np.array([A[0],A[1],A[2],-float(A.dot(K))]);G=np.outer(p,p)*F
		for D in B:E[D]+=G;L[D]+=F
		for M in((B[0],B[1]),(B[1],B[2]),(B[2],B[0])):clave=min(M),max(M);J[clave]=J.get(clave,0)+1
	for((D,N),Q)in J.items():
		if Q!=1:continue
		H=C[N]-C[D];I=np.linalg.norm(H)
		if I<1e-09:continue
		H=H/I
		for R in(np.array([_B,_C,_B]),np.array([_C,_B,_B])):
			A=np.cross(H,R)
			if np.linalg.norm(A)>1e-06:A=A/np.linalg.norm(A);p=np.array([A[0],A[1],A[2],-float(A.dot(C[D]))]);G=np.outer(p,p)*(I*I)*PESO_BORDE;E[D]+=G;E[N]+=G
	return C,E,L
def _normal3(a,b,c):A,B,C=b[0]-a[0],b[1]-a[1],b[2]-a[2];D,E,F=c[0]-a[0],c[1]-a[1],c[2]-a[2];return B*F-C*E,C*D-A*F,A*E-B*D
def _coste(q,a,b,av):
	A,B=_A,_A
	for p in(av[a],av[b],(av[a]+av[b])*.5):
		C=np.array([p[0],p[1],p[2],_C]);D=float(C.dot(q).dot(C))
		if A is _A or D<A:A,B=D,p
	return max(_B,A),B
def coser(verts,faces,tol=.05):
	E=np.asarray(verts,dtype=np.float64);H=[tuple(A)for A in faces]
	for e in range(4):
		K={}
		for A in H:
			for U in((A[0],A[1]),(A[1],A[2]),(A[2],A[0])):clave=min(U),max(U);K[clave]=K.get(clave,0)+1
		L=[A for(A,B)in K.items()if B==1]
		if not L:break
		V=sorted({B for A in L for B in A});Z=E[V];M=64.;W={}
		for(F,D)in enumerate(V):W.setdefault(tuple(np.floor(Z[F]/M).astype(np.int64)),[]).append(D)
		N={}
		for(B,C)in L:
			G,O=E[B],E[C];P=O-G;I=float(np.linalg.norm(P))
			if I<1e-09:continue
			Q=np.floor(np.minimum(G,O)/M).astype(np.int64);R=np.floor(np.maximum(G,O)/M).astype(np.int64);X=set()
			for a in range(Q[0],R[0]+1):
				for b in range(Q[1],R[1]+1):
					for c in range(Q[2],R[2]+1):X.update(W.get((a,b,c),()))
			S=[]
			for D in X:
				if D in(B,C):continue
				J=float(np.dot(E[D]-G,P))/(I*I)
				if J<=1e-06 or J>=1-1e-06:continue
				if np.linalg.norm(E[D]-(G+P*J))<=max(tol,I*.002):S.append((J,D))
			if S:N[B,C]=[A for(B,A)in sorted(S)]
		if not N:break
		Y=[]
		for A in H:
			trozos=[A]
			for F in range(3):
				B,C=A[F],A[(F+1)%3];d=A[(F+2)%3];clave=min(B,C),max(B,C);T=N.get(clave)
				if not T:continue
				cadena=[B]+(T if clave==(B,C)else T[::-1])+[C];trozos=[(cadena[A],cadena[A+1],d)for A in range(len(cadena)-1)];break
			Y.extend(trozos)
		H=Y
	return[tuple(A)for A in H]
def decimar(verts,faces,objetivo=_A,error_max=_A,detalle=_F,fijos=_A,pesos=_A):
	U=error_max;Q=verts;F=faces
	if not F or objetivo is not _A and len(F)<=objetivo:
		if detalle:return list(Q),[(A,tuple(B))for(A,B)in enumerate(F)],_B
		return list(Q),list(F),_B
	F=coser(Q,F)if not detalle else[tuple(A)for A in F];k,O,M=_cuadricas(Q,F);pos=[np.array(p,dtype=np.float64)for p in k];G=[list(A)for A in F];P=[_E]*len(G);H={}
	for(B,C)in enumerate(G):
		for K in C:H.setdefault(K,set()).add(B)
	N=list(range(len(pos)))
	def I(i):
		while N[i]!=i:N[i]=N[N[i]];i=N[i]
		return i
	V=[];R={};f={};E=[_F]*len(pos);L=[float(A)for A in pesos]if pesos is not _A else[_C]*len(pos)
	if len(L)<len(pos):L+=[_C]*(len(pos)-len(L))
	for K in fijos or():
		if 0<=K<len(E):E[K]=_E
	def W(a,b,penal=_B):
		a,b=I(a),I(b)
		if a==b or E[a]and E[b]:return
		clave=min(a,b),max(a,b);B=O[a]+O[b]
		if E[a]or E[b]:p=pos[a]if E[a]else pos[b];C=np.array([p[0],p[1],p[2],_C]);A=max(_B,float(C.dot(B).dot(C)))
		else:A,p=_coste(B,a,b,pos)
		R[clave]=R.get(clave,0)+1;heapq.heappush(V,((A+penal)*max(L[a],L[b]),clave,R[clave],A,p))
	for C in G:
		for l in((C[0],C[1]),(C[1],C[2]),(C[2],C[0])):W(*l)
	g=len(G);tope=objetivo if objetivo is not _A else 0;S=_B;limite=_A if U is _A else U*U
	while V and g>tope:
		r,(A,D),m,X,p=heapq.heappop(V)
		if R.get((A,D))!=m or I(A)!=A or I(D)!=D:continue
		if limite is not _A and X>limite*(M[A]+M[D]):break
		n=H.get(A,set())|H.get(D,set());o=[];h=_F
		for B in n:
			if not P[B]:continue
			C=[I(A)for A in G[B]]
			if A in C and D in C:continue
			Y=[p if B==A or B==D else pos[B]for B in C];J=_normal3(Y[0],Y[1],Y[2]);Z=[pos[A]for A in C];a=_normal3(Z[0],Z[1],Z[2])
			if J[0]*J[0]+J[1]*J[1]+J[2]*J[2]<1e-18 or J[0]*a[0]+J[1]*a[1]+J[2]*a[2]<=_B:h=_E;break
			o.append(B)
		if h:
			b=f.get((A,D),0)
			if b<3:f[A,D]=b+1;W(A,D,penal=(X+_C)*8.*(b+1))
			continue
		S=max(S,X/max(M[A]+M[D],1e-09));pos[A]=p;L[A]=max(L[A],L[D]);E[A]=E[A]or E[D];O[A]=O[A]+O[D];M[A]+=M[D];N[D]=A
		for B in H.pop(D,set()):H.setdefault(A,set()).add(B)
		for B in list(H.get(A,set())):
			if not P[B]:H[A].discard(B);continue
			C=[I(A)for A in G[B]]
			if len(set(C))<3:P[B]=_F;g-=1;H[A].discard(B)
		for B in H.get(A,set()):
			for K in G[B]:W(A,I(K))
	if detalle:q=[(A,tuple(I(A)for A in B))for(A,B)in enumerate(G)if P[A]];return[tuple(float(A)for A in p)for p in pos],q,math.sqrt(S)
	i=[];j={};c=[]
	for(B,C)in enumerate(G):
		if not P[B]:continue
		d=[]
		for K in C:
			e=I(K);T=j.get(e)
			if T is _A:T=len(c);j[e]=T;c.append(tuple(float(A)for A in pos[e]))
			d.append(T)
		if len(set(d))==3:i.append(tuple(d))
	return c,i,math.sqrt(S)
def _dist_punto_tri(p,a,b,c):
	F,G,H=b-a,c-a,p-a;C,D=float(F.dot(H)),float(G.dot(H))
	if C<=0 and D<=0:return float(np.linalg.norm(H))
	J=p-b;A,E=float(F.dot(J)),float(G.dot(J))
	if A>=0 and E<=A:return float(np.linalg.norm(J))
	K=p-c;I,B=float(F.dot(K)),float(G.dot(K))
	if B>=0 and I<=B:return float(np.linalg.norm(K))
	L=C*E-A*D
	if L<=0<=C and A<=0:return float(np.linalg.norm(H-F*(C/(C-A))))
	M=I*D-C*B
	if M<=0<=D and B<=0:return float(np.linalg.norm(H-G*(D/(D-B))))
	N=A*B-I*E
	if N<=0 and E-A>=0 and I-B>=0:P=(E-A)/(E-A+(I-B));return float(np.linalg.norm(p-(b+(c-b)*P)))
	O=_C/(N+M+L);return float(np.linalg.norm(p-(a+F*(M*O)+G*(L*O))))
def desvio(verts,faces,ref_verts,ref_faces,celda=3e2):
	F=ref_faces;E=faces;A=celda
	if not E or not F:return _B
	K=np.asarray(ref_verts,dtype=np.float64);C=K[np.asarray(F,dtype=np.int64)];G,H=C.min(axis=1),C.max(axis=1);I={}
	for B in range(len(C)):
		for L in range(int(G[B][0]//A),int(H[B][0]//A)+1):
			for M in range(int(G[B][2]//A),int(H[B][2]//A)+1):I.setdefault((L,M),[]).append(B)
	N=np.asarray(verts,dtype=np.float64);O=np.asarray(_BARI,dtype=np.float64);D=_B
	for P in E:
		Q=N[list(P)]
		for p in O@Q:
			J=I.get((int(p[0]//A),int(p[2]//A)))
			if not J:continue
			R=min(_dist_punto_tri(p,*C[A])for A in J);D=max(D,R)
	return D
def sag(verts,faces,ref_verts,ref_faces,limit=_A):
	K=ref_faces;J=ref_verts;I=faces;H=verts
	if not I or not K:return _B
	L={}
	for A in I:
		if not _walkable(H,A):continue
		B,C,D=(H[A]for A in A);O=min(B[0],C[0],D[0]);P=max(B[0],C[0],D[0]);Q=min(B[2],C[2],D[2]);R=max(B[2],C[2],D[2])
		for S in range(int(O//300),int(P//300)+1):
			for T in range(int(Q//300),int(R//300)+1):L.setdefault((S,T),[]).append((B,C,D))
	E=_B;M=set()
	for A in K:
		if not _walkable(J,A):continue
		for F in A:
			if F in M:continue
			M.add(F);p=J[F]
			for U in L.get((int(p[0]//300),int(p[2]//300)),()):
				N=_height_at(U,p[0],p[2])
				if N is _A:continue
				G=N-p[1]
				if G>E and(limit is _A or G<=limit):E=G
	return E
def _height_at(tri,x,z):
	C=tri;A=[(A[0],A[2])for A in C];E=(x-A[1][0])*(A[0][1]-A[1][1])-(A[0][0]-A[1][0])*(z-A[1][1]);F=(x-A[2][0])*(A[1][1]-A[2][1])-(A[1][0]-A[2][0])*(z-A[2][1]);G=(x-A[0][0])*(A[2][1]-A[0][1])-(A[2][0]-A[0][0])*(z-A[0][1])
	if(E<0 or F<0 or G<0)and(E>0 or F>0 or G>0):return
	D=np.asarray(C[0],dtype=np.float64);H=np.asarray(C[1],dtype=np.float64);I=np.asarray(C[2],dtype=np.float64);B=np.cross(H-D,I-D)
	if abs(B[1])<1e-09:return
	return float((np.dot(B,D)-B[0]*x-B[2]*z)/B[1])
def existing_triangles(m):
	out=[]
	for(A,tris)in sorted(existing_by_flag(m).items()):out.extend(tris)
	return out
def existing_mesh(m):
	A,G,H,flags=[],[],[],[];I={};J=set()
	for E in m.sp2:
		if not E.mesh:continue
		for B in E.mesh.faces:
			K=tuple(tuple(round(A,3)for A in E.mesh.vertices[A])for A in B.idx);clave=tuple(sorted(K))
			if clave in J:continue
			J.add(clave);C=[]
			for F in K:
				D=I.get(F)
				if D is _A:D=len(A);I[F]=D;A.append(F)
				C.append(D)
			if len(set(C))!=3:continue
			L=tuple(B.plane[:4])if B.plane else plane_of(A,C)
			if L is _A:continue
			G.append(tuple(C));H.append(L);flags.append(int(B.flag))
	return A,G,H,flags
def existing_by_flag(m):
	B=set();C={}
	for A in m.sp2:
		if not A.mesh:continue
		for D in A.mesh.faces:
			E=tuple(tuple(round(A,3)for A in A.mesh.vertices[B])for B in D.idx);key=tuple(sorted(E))
			if key in B:continue
			B.add(key);C.setdefault(int(D.flag)&255,[]).append(E)
	return C
def zone_for_point(m,x,z):
	A,dist=_A,_A
	for B in m.sp2:
		D,F,E=B.center[:3];C=max(abs(x-D),abs(z-E))
		if dist is _A or C<dist:A,dist=B.index,C
	return A
def zones_for_box(m,lo,hi,margen=4.):
	out=[]
	for A in m.sp2:
		C,F,D=A.center[:3];B=float(A.extent[0])if A.extent and A.extent[0]>0 else _B
		if not B:continue
		if lo[0]-margen<=C+B and hi[0]+margen>=C-B and lo[2]-margen<=D+B and hi[2]+margen>=D-B:out.append(A.index)
	if not out:
		E=zone_for_point(m,(lo[0]+hi[0])/2.,(lo[2]+hi[2])/2.)
		if E is not _A:out.append(E)
	return out
def _disarm_appended(data):
	A=appended_start(bytes(data))
	if A is not _A:data[A:A+4]=b'\x00\x00\x00\x00'
def _sub_entries(map_data,zone):
	out=[]
	for A in range(zone.n_sub):out.append(list(struct.unpack_from(_N,map_data,zone.off_sub+16*A)))
	return out
def write_submesh(map_data,zone,ex,flag,verts,faces,planes,flags=_A):
	D=faces;C=map_data;data=bytearray(C);_disarm_appended(data);B=align_up(len(data));data.extend(_G*(B-len(data)));G,E=pack_mesh(verts,D,planes,list(range(len(D))),B,flags);data+=G;data+=_G*(align_up(E)-E);A=[A for A in _sub_entries(C,zone)if not(A[0]==flag and A[1]==ex)];A.append([flag,ex,B,0]);A.sort(key=lambda e:(e[1],e[0]));F=align_up(len(data));data.extend(_G*(F-len(data)))
	for H in A:data+=struct.pack(_N,*H)
	struct.pack_into(_O,data,zone.offset+20,len(A),F);return bytes(data)
def promote_submeshes(map_data,m,ex,flag=0):
	data=bytearray(map_data);E=struct.unpack_from(_D,data,80)[0]
	if E<=0:return bytes(data),0
	F=0
	for(J,A)in enumerate(m.sp2):
		extra=[A for A in A.submeshes if A.ex_ref==ex and A.flag==flag and A.mesh]
		if not extra:continue
		C,B,flags=[],[],[];G={}
		def H(malla):
			F=malla
			for H in F.faces:
				E=[]
				for I in H.idx:
					A=F.vertices[I];clave=round(A[0],3),round(A[1],3),round(A[2],3);D=G.get(clave)
					if D is _A:D=len(C);G[clave]=D;C.append((float(A[0]),float(A[1]),float(A[2])))
					E.append(D)
				if len(set(E))==3:B.append(tuple(E));flags.append(int(H.flag))
		if A.mesh:H(A.mesh)
		for K in extra:H(K.mesh)
		if not B:continue
		L=[plane_of(C,A)for A in B];D=align_up(len(data));data.extend(_G*(D-len(data)));M,I=pack_mesh(C,B,L,list(range(len(B))),D,flags);data+=M;data+=_G*(align_up(I)-I);struct.pack_into(_D,data,E+64*J+4,D);F+=len(extra)
	return bytes(data),F
def renumber_submeshes(map_data,m,borrado):
	data=bytearray(map_data)
	for A in m.sp2:
		for C in range(A.n_sub):
			base=A.off_sub+16*C;B=struct.unpack_from(_D,data,base+4)[0]
			if B>borrado:struct.pack_into(_D,data,base+4,B-1)
	return bytes(data)
def remove_submeshes(map_data,m,ex,flag=_A):
	C=map_data;data=bytearray(C);D=0
	for A in m.sp2:
		if not A.n_sub:continue
		B=[A for A in _sub_entries(C,A)if not(A[1]==ex and(flag is _A or A[0]==flag))]
		if len(B)==A.n_sub:continue
		D+=A.n_sub-len(B);E=align_up(len(data));data.extend(_G*(E-len(data)))
		for F in B:data+=struct.pack(_N,*F)
		struct.pack_into(_O,data,A.offset+20,len(B),E if B else 0)
	return bytes(data),D
