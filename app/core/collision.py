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
		for s in p.dl.strips:
			A=s.vertices
			for(a,b,B)in s.triangles():tris.append(((A[a].x,A[a].y,A[a].z),(A[b].x,A[b].y,A[b].z),(A[B].x,A[B].y,A[B].z)))
	return tris
def cylinder_mask(tris,center,radius):
	D=radius;arr=np.asarray(tris,dtype=np.float64)
	if arr.ndim!=3 or not len(arr):return np.zeros(0,dtype=bool)
	p=arr[:,:,0:2]-np.asarray(center[:2],dtype=np.float64);E=float(D)*float(D);B=((p**2).sum(axis=2)<=E).any(axis=1)
	for i in range(3):a=p[:,i];b=p[:,(i+1)%3];C=b-a;I=(C**2).sum(axis=1);t=np.clip(-(a*C).sum(axis=1)/np.maximum(I,1e-12),_B,_C);q=a+C*t[:,_A];B|=(q**2).sum(axis=1)<=E
	a,b,A=p[:,0],p[:,1],p[:,2];F=a[:,0]*b[:,1]-a[:,1]*b[:,0];G=b[:,0]*A[:,1]-b[:,1]*A[:,0];H=A[:,0]*a[:,1]-A[:,1]*a[:,0];B|=(F>=0)&(G>=0)&(H>=0)|(F<=0)&(G<=0)&(H<=0);return B
def _clip_half(poly,cx,cy,nx,ny,lim):
	B=poly;C=[];n=len(B)
	for i in range(n):
		a=B[i];b=B[(i+1)%n];A=nx*(a[0]-cx)+ny*(a[1]-cy)-lim;D=nx*(b[0]-cx)+ny*(b[1]-cy)-lim
		if A<=_B:C.append(a)
		if A<_B<D or D<_B<A:t=A/(A-D);C.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t))
	return C
def clip_to_cylinder(tris,center,radius,segments=32,min_area=.0001):
	G=segments;F=center;D=radius;mask=cylinder_mask(tris,F,D);H,I=float(F[0]),float(F[1]);M=float(D)*float(D);N=[(math.cos(2*math.pi*(i+.5)/G),math.sin(2*math.pi*(i+.5)/G))for i in range(G)];out=[]
	for(O,P)in zip(tris,mask):
		if not P:continue
		p=[(float(v[0]),float(v[1]),float(v[2]))for v in O]
		if all((v[0]-H)**2+(v[1]-I)**2<=M for v in p):out.append(tuple(p));continue
		A=p
		for(Q,R)in N:
			A=_clip_half(A,H,I,Q,R,D)
			if len(A)<3:break
		if len(A)<3:continue
		for k in range(1,len(A)-1):
			a,b,E=A[0],A[k],A[k+1];B=b[0]-a[0],b[1]-a[1],b[2]-a[2];C=E[0]-a[0],E[1]-a[1],E[2]-a[2];J=B[1]*C[2]-B[2]*C[1];K=B[2]*C[0]-B[0]*C[2];L=B[0]*C[1]-B[1]*C[0]
			if J*J+K*K+L*L>min_area:out.append((a,b,E))
	return out
def drape(tris,center,radius,step=_A):
	W=radius;L=center
	if not tris:return tris
	arr=np.asarray(tris,dtype=np.float64);X,Y=float(L[0]),float(L[1]);r=float(W)
	if step is _A:step=min(max(r/4e1,25.),12e1)
	n=int(math.ceil(2.*(r+step)/step))+1;F=X-step*(n-1)/2.;G=Y-step*(n-1)/2.;D=np.full((n,n),-1e30);H,I,B=arr[:,0,0:2],arr[:,1,0:2],arr[:,2,0:2];M=(I[:,1]-B[:,1])*(H[:,0]-B[:,0])+(B[:,0]-I[:,0])*(H[:,1]-B[:,1]);Z=np.arange(n)
	for t in range(len(arr)):
		if abs(M[t])<1e-09:continue
		k,l=arr[t,:,0].min(),arr[t,:,0].max();m,o=arr[t,:,1].min(),arr[t,:,1].max();N=max(0,int(math.ceil((k-F)/step)));O=min(n-1,int(math.floor((l-F)/step)));P=max(0,int(math.ceil((m-G)/step)));Q=min(n-1,int(math.floor((o-G)/step)))
		if N>O or P>Q:continue
		p=F+Z[N:O+1]*step;q=G+Z[P:Q+1]*step;a,b=np.meshgrid(p,q,indexing='ij');R=((I[t,1]-B[t,1])*(a-B[t,0])+(B[t,0]-I[t,0])*(b-B[t,1]))/M[t];S=((B[t,1]-H[t,1])*(a-B[t,0])+(H[t,0]-B[t,0])*(b-B[t,1]))/M[t];c=_C-R-S;d=(R>=-1e-06)&(S>=-1e-06)&(c>=-1e-06)
		if not d.any():continue
		z=R*arr[t,0,2]+S*arr[t,1,2]+c*arr[t,2,2];e=D[N:O+1,P:Q+1];np.maximum(e,np.where(d,z,-1e30),out=e)
	C=D>-1e29
	for x in range(2):
		if C.all():break
		f=np.zeros((n,n));T=np.zeros((n,n))
		for dx in(-1,0,1):
			for U in(-1,0,1):
				if not dx and not U:continue
				s=np.roll(np.where(C,D,_B),(dx,U),(0,1));g=np.roll(C,(dx,U),(0,1));f+=np.where(g,s,_B);T+=g
		J=~C&(T>0);D[J]=f[J]/T[J];C|=J
	out=[];u=(r+step*1.6)**2
	for i in range(n-1):
		for E in range(n-1):
			K=[(i,E),(i+1,E),(i+1,E+1),(i,E+1)];V=[C[a][b]for(a,b)in K]
			if sum(V)<3:continue
			h=[F+a*step for(a,b)in K];j=[G+b*step for(a,b)in K]
			if min((h[k]-X)**2+(j[k]-Y)**2 for k in range(4))>u:continue
			v=[D[a][b]for(a,b)in K];A=[(h[k],j[k],v[k])for k in range(4)]
			if all(V):
				if(i+E)%2:out.append((A[0],A[1],A[2]));out.append((A[0],A[2],A[3]))
				else:out.append((A[0],A[1],A[3]));out.append((A[1],A[2],A[3]))
			else:w=[A[k]for k in range(4)if V[k]];out.append(tuple(w))
	return clip_to_cylinder(out,L,W)
def tolerancia(tris,tope=.5):
	if not tris:return tope
	A=np.asarray([v for t in tris for v in t],dtype=np.float64);B=float(np.linalg.norm(A.max(axis=0)-A.min(axis=0)));return max(.001,min(tope,B*.0002))
def weld(tris,tol=.5,indices=_F):
	B=[];lookup={};D=[];origen=[];F=set();E=_C/max(tol,1e-06)
	for(k,G)in enumerate(tris):
		A=[]
		for v in G:
			key=round(v[0]*E),round(v[1]*E),round(v[2]*E);C=lookup.get(key)
			if C is _A:C=len(B);lookup[key]=C;B.append((float(v[0]),float(v[1]),float(v[2])))
			A.append(C)
		if len(set(A))!=3:continue
		base=A.index(min(A));clave=A[base],A[(base+1)%3],A[(base+2)%3]
		if clave in F:continue
		F.add(clave);D.append(tuple(A));origen.append(k)
	if indices:return B,D,origen
	return B,D
def plane_of(verts,face):
	B=face;A=verts;a=np.asarray(A[B[0]],dtype=np.float64);b=np.asarray(A[B[1]],dtype=np.float64);D=np.asarray(A[B[2]],dtype=np.float64);n=np.cross(b-a,D-a);C=np.linalg.norm(n)
	if C<1e-09:return
	n=n/C;return float(n[0]),float(n[1]),float(n[2]),float(np.dot(n,a))
def face_up(verts,face):
	B=verts;A=face;a=np.asarray(B[A[0]],dtype=np.float64);b=np.asarray(B[A[1]],dtype=np.float64);C=np.asarray(B[A[2]],dtype=np.float64)
	if np.cross(b-a,C-a)[1]>_B:return A[0],A[2],A[1]
	return tuple(A)
def slope_degrees(plane):return math.degrees(math.acos(min(_C,max(_B,-plane[1]))))
def filter_faces(verts,faces,max_slope=_A,min_area=_C,orient=_E,origen=_A):
	D=max_slope;A=verts;B=[];planes=[];E=[]
	for(k,f)in enumerate(faces):
		if orient:f=face_up(A,f)
		C=plane_of(A,f)
		if C is _A:continue
		a=np.asarray(A[f[0]]);b=np.asarray(A[f[1]]);F=np.asarray(A[f[2]])
		if .5*float(np.linalg.norm(np.cross(b-a,F-a)))<min_area:continue
		if D is not _A and slope_degrees(C)>D:continue
		B.append(f);planes.append(C)
		if origen is not _A:E.append(origen[k])
	if origen is not _A:return B,planes,E
	return B,planes
def grid_from_map(m):
	if not m.sp2:return
	A=[]
	for z in m.sp2:A.append({_H:(z.center[0],z.center[1],z.center[2]),_I:float(z.extent[0]),_J:list(z.neighbors),_L:_E})
	return A
def flatten(verts,faces,height=_A):
	B=verts
	if height is _A:
		A={}
		for f in faces:a=np.asarray(B[f[0]],dtype=np.float64);b=np.asarray(B[f[1]],dtype=np.float64);C=np.asarray(B[f[2]],dtype=np.float64);D=.5*float(np.linalg.norm(np.cross(b-a,C-a)));key=round((a[1]+b[1]+C[1])/3.,1);A[key]=A.get(key,_B)+D
		height=max(A,key=A.get)if A else _B
	return[(v[0],height,v[2])for v in B],height
def offset(verts,dy):return[(v[0],v[1]+dy,v[2])for v in verts]
def build_grid(verts,faces,step=STEP):
	A=np.asarray([verts[i]for f in faces for i in f],dtype=np.float64)
	if not len(A):return
	C=max(abs(A[:,0]).max(),abs(A[:,2]).max(),step);side=max(GRID,int(math.ceil(C/HALF)));D=HALF;B=[]
	for row in range(side):
		for col in range(side):x=-(side-1)*HALF+step*col;z=(side-1)*HALF-step*row;B.append({_H:(x,-_B,z),_I:D,_J:_neighbors(row,col,side),_L:_F})
	return B
def _neighbors(row,col,side=GRID):
	out=[]
	for A in(-1,0,1):
		for B in(-1,0,1):
			if A==0 and B==0:continue
			r,C=row+A,col+B
			if 0<=r<side and 0<=C<side:out.append(r*side+C)
	return sorted(out)
def _seg_hit(a,b,c,d):
	def A(o,p,q):return(p[0]-o[0])*(q[1]-o[1])-(p[1]-o[1])*(q[0]-o[0])
	def B(o,p,q):return min(o[0],p[0])-1e-06<=q[0]<=max(o[0],p[0])+1e-06 and min(o[1],p[1])-1e-06<=q[1]<=max(o[1],p[1])+1e-06
	C,D,E,F=A(a,b,c),A(a,b,d),A(c,d,a),A(c,d,b)
	if abs(C)>1e-06 and abs(D)>1e-06 and abs(E)>1e-06 and abs(F)>1e-06:return(C>0)!=(D>0)and(E>0)!=(F>0)
	return abs(C)<=1e-06 and B(a,b,c)or abs(D)<=1e-06 and B(a,b,d)or abs(E)<=1e-06 and B(c,d,a)or abs(F)<=1e-06 and B(c,d,b)
def _point_seg(p,a,b):dx,A=b[0]-a[0],b[1]-a[1];B=dx*dx+A*A;t=_B if B<1e-09 else max(_B,min(_C,((p[0]-a[0])*dx+(p[1]-a[1])*A)/B));return math.hypot(a[0]+t*dx-p[0],a[1]+t*A-p[1])
def _in_poly(p,poly):
	A=poly;B=[];n=len(A)
	for i in range(n):a,b=A[i],A[(i+1)%n];B.append((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]))
	return not(any(s<0 for s in B)and any(s>0 for s in B))
def _tri_rect_distance(tri,lo,hi):
	C=hi;B=lo;A=[(v[0],v[2])for v in tri];D=[(B[0],B[1]),(C[0],B[1]),(C[0],C[1]),(B[0],C[1])]
	for i in range(3):
		for E in range(4):
			if _seg_hit(A[i],A[(i+1)%3],D[E],D[(E+1)%4]):return _B
	if any(B[0]<=p[0]<=C[0]and B[1]<=p[1]<=C[1]for p in A):return _B
	if any(_in_poly(p,A)for p in D):return _B
	best=1e18
	for i in range(3):
		for E in range(4):best=min(best,_point_seg(A[i],D[E],D[(E+1)%4]),_point_seg(D[E],A[i],A[(i+1)%3]))
	return best
def assign(cells,verts,faces,rescate=_E):
	C=faces;B=verts;A=cells
	if C:L=np.asarray(B,dtype=np.float64);M=np.asarray(C,dtype=np.int64);N,O=L[M][:,:,0],L[M][:,:,2];H=np.stack([N.min(axis=1),O.min(axis=1)],axis=1);I=np.stack([N.max(axis=1),O.max(axis=1)],axis=1)
	for D in A:
		P,W,Q=D[_H];J=D[_I];E=P-J,Q-J;F=P+J,Q+J
		if not C:D[_K]=[];continue
		S=(H[:,0]>F[0]+MARGIN)|(I[:,0]<E[0]-MARGIN)|(H[:,1]>F[1]+MARGIN)|(I[:,1]<E[1]-MARGIN);R=(H[:,0]>=E[0])&(I[:,0]<=F[0])&(H[:,1]>=E[1])&(I[:,1]<=F[1]);K=np.nonzero(R)[0].tolist()
		for i in np.nonzero(~S&~R)[0].tolist():
			f=C[i];T=B[f[0]],B[f[1]],B[f[2]]
			if _tri_rect_distance(T,E,F)<=MARGIN:K.append(i)
		K.sort();D[_K]=K
	G=set(range(len(C)))
	for D in A:G.difference_update(D[_K])
	if not rescate or not G or not A:return A,len(G)
	U=np.asarray([(A[_H][0],A[_H][2])for A in A],dtype=np.float64)
	for i in sorted(G):f=C[i];p=np.asarray([B[f[0]],B[f[1]],B[f[2]]],dtype=np.float64).mean(axis=0);V=int(np.argmin(np.linalg.norm(U-(p[0],p[2]),axis=1)));A[V][_K].append(i)
	return A,len(G)
def build_bvh(boxes,order):
	B=boxes;A=[]
	def D(items):
		C=len(A);A.append(_A);E=np.minimum.reduce([B[i][0]for i in items]);F=np.maximum.reduce([B[i][1]for i in items])
		if len(items)==1:A[C]=E,F,items[0],-1;return C
		axis=int(np.argmax(F-E));items=sorted(items,key=lambda i:(B[i][0][axis]+B[i][1][axis])*.5);G=len(items)//2;left=D(items[:G]);right=D(items[G:]);A[C]=E,F,left,right;return C
	D(list(order));return A
def flag_for(surface,plane,mark_walls=_E):
	if mark_walls and abs(plane[1])<=.5:return int(surface)|WALL_MODIFIER
	return int(surface)
def pack_mesh(verts,faces,planes,indices,base,flags=_A):
	R='<6f';local={};C=[];D=[]
	for i in indices:
		f=faces[i];G=FLAG_DEFAULT if flags is _A else flags[i];A=[]
		for v in f:
			F=local.get(v)
			if F is _A:F=len(C);local[v]=F;C.append(verts[v])
			A.append(F)
		D.append((A,planes[i],G))
	O=[]
	for(A,T,U)in D:P=np.asarray([C[k]for k in A],dtype=np.float32);O.append((P.min(axis=0),P.max(axis=0)))
	H=build_bvh(O,range(len(D)));I=base;J=align_up(I+48);K=J+16*len(C);L=K+32*len(D);end=L+32*len(H);buf=bytearray(end-base)
	def B(off,fmt,*A):struct.pack_into(fmt,buf,off-base,*A)
	B(I,'<6i',len(H),len(D),0,L>>2,K>>2,J>>2);Q=np.asarray(C,dtype=np.float64)[:,:3];B(I+24,R,*Q.min(axis=0),*Q.max(axis=0))
	for(k,v)in enumerate(C):B(J+16*k,_M,v[0],v[1],v[2],_C)
	for(k,(A,S,G))in enumerate(D):E=K+32*k;B(E,_N,G,A[0],A[1],A[2]);B(E+16,_M,*S)
	for(k,(M,N,a,b))in enumerate(H):E=L+32*k;B(E,R,float(M[0]),float(M[1]),float(M[2]),float(N[0]),float(N[1]),float(N[2]));B(E+24,_O,a,b)
	return bytes(buf),end
def appended_start(map_data):
	A=map_data;count=struct.unpack_from(_D,A,76)[0];B=struct.unpack_from(_D,A,80)[0]
	if count<=0 or B<=0:return
	candidates=set()
	for i in range(count):
		e=B+64*i
		for field in(4,12):
			v=struct.unpack_from(_D,A,e+field)[0]
			if v>HEADSZ:candidates.add(v)
	for start in sorted(A-HEADSZ for A in candidates):
		if 0<=start and start+4<=len(A)and bytes(A[start:start+4])==SIGNATURE:return start
def write(map_data,cells,verts,faces,planes,flags=_A):
	C=cells;data=bytearray(map_data);K=bool(C)and C[0].get(_L);G=appended_start(bytes(data))
	if G is not _A:del data[G:]
	H=align_up(len(data));data.extend(_G*(H-len(data)));I=bytearray(HEADSZ);I[0:4]=SIGNATURE;data+=I;D=bytearray();B=H+HEADSZ;E=[]
	for A in C:
		if not A[_K]:E.append(0);continue
		L,end=pack_mesh(verts,faces,planes,A[_K],B,flags);D+=L;pad=align_up(end)-end;D+=_G*pad;E.append(B);B=end+pad
	if K:
		F=struct.unpack_from(_D,data,80)[0];data+=D
		for i in range(len(C)):struct.pack_into(_D,data,F+64*i+4,E[i])
		return bytes(data)
	J=[]
	for A in C:J.append(B);D+=struct.pack(f"<{len(A[_J])}i",*A[_J]);B+=4*len(A[_J])
	pad=align_up(B)-B;D+=_G*pad;B+=pad;F=B;entries=bytearray()
	for(i,A)in enumerate(C):e=bytearray(64);struct.pack_into('<8i',e,0,0,E[i],len(A[_J]),J[i],0,0,0,0);struct.pack_into('<f',e,28,A[_I]*math.sqrt(2.));M,N,O=A[_H];struct.pack_into(_M,e,32,M,N,O,_C);struct.pack_into(_M,e,48,A[_I],_B,A[_I],_C);entries+=e
	D+=entries;B+=len(entries);data+=D;struct.pack_into(_D,data,76,len(C));struct.pack_into(_D,data,80,F);return bytes(data)
def clear(map_data):
	data=bytearray(map_data);A=struct.unpack_from(_D,data,80)[0];count=struct.unpack_from(_D,data,76)[0]
	for i in range(count):struct.pack_into(_D,data,A+64*i+4,0);struct.pack_into(_O,data,A+64*i+20,0,0)
	return bytes(data)
def stats(m):
	A=[z for z in m.sp2 if z.mesh];C=sum(len(z.mesh.faces)for z in A);B=set()
	for z in A:
		for f in z.mesh.faces:B.add(tuple(sorted(tuple(round(A,2)for A in z.mesh.vertices[i])for i in f.idx)))
	return len(A),C,len(B)
LOOP_MAX=1500
MERGE_DEPTH=7
def _plane_key(pl):return round(pl[0],3),round(pl[1],3),round(pl[2],3),round(pl[3],1)
def _components(faces):
	B=faces;E={}
	for(i,f)in enumerate(B):
		for k in range(3):e=tuple(sorted((f[k],f[(k+1)%3])));E.setdefault(e,[]).append(i)
	A=set();out=[]
	for i in range(len(B)):
		if i in A:continue
		C=[i];A.add(i);group=[]
		while C:
			F=C.pop();group.append(F);f=B[F]
			for k in range(3):
				e=tuple(sorted((f[k],f[(k+1)%3])))
				for D in E[e]:
					if D not in A:A.add(D);C.append(D)
		out.append(group)
	return out
def _boundary_loops(faces,group):
	E=faces;count={}
	for i in group:
		f=E[i]
		for k in range(3):key=tuple(sorted((f[k],f[(k+1)%3])));count[key]=count.get(key,0)+1
	A={};total=0
	for i in group:
		f=E[i]
		for k in range(3):
			a,b=f[k],f[(k+1)%3]
			if count[tuple(sorted((a,b)))]==1:A.setdefault(a,[]).append(b);total+=1
	if not A:return
	F=[]
	while total:
		B=_A
		for(v,C)in A.items():
			if C:B=v;break
		if B is _A:break
		loop=[B];D=A[B].pop();total-=1
		while D!=B:
			C=A.get(D)
			if not C:loop=_A;break
			loop.append(D);D=C.pop();total-=1
		if loop and len(loop)>=3:F.append(loop)
	return F or _A
def _signed_area(loop,pts):
	total=_B;n=len(loop)
	for i in range(n):A,B=pts[loop[i]];C,D=pts[loop[(i+1)%n]];total+=A*D-C*B
	return total*.5
def _bridge(outer,holes,pts):
	C=holes;B=pts;result=list(outer);C=sorted(C,key=lambda h:-max(B[i][0]for i in h))
	for A in C:
		D=max(range(len(A)),key=lambda k:B[A[k]][0]);E=B[A[D]];best,F=_A,1e30
		for(k,I)in enumerate(result):
			p=B[I];G=(p[0]-E[0])**2+(p[1]-E[1])**2
			if G<F:best,F=k,G
		if best is _A:return
		H=A[D:]+A[:D];result=result[:best+1]+H+[H[0]]+result[best:]
	return result
def _basis(normal):n=np.asarray(normal,dtype=np.float64);ref=np.array([_B,_B,_C])if abs(n[1])>.9 else np.array([_B,_C,_B]);A=np.cross(n,ref);A/=max(np.linalg.norm(A),1e-09);return A,np.cross(n,A)
def _drop_collinear(loop,verts,tol=.001):
	A=verts;out=[];n=len(loop)
	for i in range(n):
		a=np.asarray(A[loop[i-1]],dtype=np.float64);b=np.asarray(A[loop[i]],dtype=np.float64);B=np.asarray(A[loop[(i+1)%n]],dtype=np.float64);C=np.linalg.norm(np.cross(b-a,B-b))
		if C>tol*max(_C,np.linalg.norm(b-a)*np.linalg.norm(B-b)):out.append(loop[i])
	return out
def _ear_clip(loop,pts2):
	H=pts2;A=list(range(len(loop)));M=_B
	for i in range(len(A)):S,T=H[i];U,V=H[(i+1)%len(A)];M+=S*V-U*T
	if M<0:A.reverse()
	tris=[];N=0;limit=6*len(loop)+32
	while len(A)>3 and N<limit:
		N+=1;O=_F;I=_A
		for k in range(len(A)):
			a,b,L=A[k-1],A[k],A[(k+1)%len(A)];B,C=H[a];D,E=H[b];F,G=H[L];P=(D-B)*(G-C)-(E-C)*(F-B)
			if P<=1e-09:continue
			Q=_F
			for other in A:
				if other in(a,b,L):continue
				J,K=H[other]
				if abs(J-B)<1e-06 and abs(K-C)<1e-06 or abs(J-D)<1e-06 and abs(K-E)<1e-06 or abs(J-F)<1e-06 and abs(K-G)<1e-06:continue
				W=(D-B)*(K-C)-(E-C)*(J-B);X=(F-D)*(K-E)-(G-E)*(J-D);Y=(B-F)*(K-G)-(C-G)*(J-F)
				if W>1e-09 and X>1e-09 and Y>1e-09:Q=_E;break
			if Q:continue
			Z=(D-B)**2+(E-C)**2;c=(F-D)**2+(G-E)**2;d=(B-F)**2+(C-G)**2;R=P/max(Z+c+d,1e-12)
			if I is _A or R>I[0]:I=R,k,(loop[a],loop[b],loop[L])
		if I is not _A:tris.append(I[2]);A.pop(I[1]);O=_E
		if not O:return
	if len(A)==3:tris.append((loop[A[0]],loop[A[1]],loop[A[2]]))
	return tris
def _global_boundary(faces):
	count={}
	for f in faces:
		for k in range(3):e=tuple(sorted((f[k],f[(k+1)%3])));count[e]=count.get(e,0)+1
	return{e for(e,n)in count.items()if n==1}
def _adjacency(faces):
	C=faces;D={}
	for(i,f)in enumerate(C):
		for k in range(3):e=tuple(sorted((f[k],f[(k+1)%3])));D.setdefault(e,[]).append(i)
	B=[[]for A in C]
	for(e,A)in D.items():
		if len(A)==2:B[A[0]].append(A[1]);B[A[1]].append(A[0])
	return B
def _regions(verts,faces,planes,angle_deg,dev):
	B=faces;E=_adjacency(B);limit=math.cos(math.radians(max(angle_deg,_B)));C=[_F]*len(B);out=[]
	for i in range(len(B)):
		if C[i]:continue
		C[i]=_E;seed=planes[i];n=np.asarray(seed[:3],dtype=np.float64);group=[i];D=[i]
		while D:
			F=D.pop()
			for A in E[F]:
				if C[A]:continue
				G=np.asarray(planes[A][:3],dtype=np.float64)
				if float(np.dot(n,G))<limit:continue
				if max(abs(float(np.dot(n,verts[v]))-seed[3])for v in B[A])>dev:continue
				C[A]=_E;group.append(A);D.append(A)
		out.append((group,seed))
	return out
def _merge_split(verts,sub,seed,depth=0):
	C=verts;A=sub
	if len(A)<2:return
	G=_merge_region(C,A,seed)
	if G is not _A:return G
	if depth>=MERGE_DEPTH or len(A)<8:return
	B=np.array([[sum(C[i][a]for i in f)/3. for a in range(3)]for f in A],dtype=np.float64);D=int(np.argmax(B.max(axis=0)-B.min(axis=0)));H=float(np.median(B[:,D]));E=[f for(f,A)in zip(A,B)if A[D]<=H];F=[f for(f,A)in zip(A,B)if A[D]>H]
	if not E or not F:return
	a=_merge_split(C,E,seed,depth+1);b=_merge_split(C,F,seed,depth+1)
	if a is _A and b is _A:return
	return(a if a is not _A else E)+(b if b is not _A else F)
def simplify(verts,faces,planes,angle_deg=_B,orient=_E):
	F=angle_deg;C=verts;A=faces
	if not A:return A,planes
	dev=max(F,_B)*.4+_C;D=[];E=[]
	for(group,seed)in _regions(C,A,planes,F,dev):
		G=[A[i]for i in group];H=_merge_split(C,G,seed)if len(G)>1 else _A
		if H:
			for B in H:
				B=face_up(C,B)if orient else B;I=plane_of(C,B)
				if I is not _A:D.append(B);E.append(I)
		else:
			for i in group:D.append(A[i]);E.append(planes[i])
	return D,E
def _merge_region(verts,sub,seed):
	F=verts;G=_boundary_loops(sub,range(len(sub)))
	if not G:return
	J,v=_basis(seed[:3]);B={}
	for A in G:
		for i in A:B[i]=float(np.dot(F[i],J)),float(np.dot(F[i],v))
	C=[]
	for A in G:
		A=_drop_collinear(A,F)
		if len(A)>=3:C.append(A)
	if not C:return
	K=[abs(_signed_area(A,B))for A in C];I=int(np.argmax(K));D=C[I]
	if _signed_area(D,B)<0:D=D[::-1]
	H=[]
	for(k,A)in enumerate(C):
		if k==I:continue
		H.append(A if _signed_area(A,B)>0 else A[::-1])
	E=_bridge(D,H,B)if H else D
	if not E or len(E)<3 or len(E)>LOOP_MAX:return
	return _ear_clip(E,[B[i]for i in E])
def scaled_grid(verts,faces,lado=GRID):
	B=mesh_reach(verts,faces)
	if B<=0:return _A,HALF
	A=max(HALF,math.ceil((B+_C)/lado));C=[]
	for row in range(lado):
		for col in range(lado):x=-(lado-1)*A+A*2.*col;z=(lado-1)*A-A*2.*row;C.append({_H:(x,-_B,z),_I:float(A),_J:_neighbors(row,col,lado),_L:_F})
	return C,float(A)
def mesh_reach(verts,faces):
	A=np.asarray([verts[i]for f in faces for i in f],dtype=np.float64)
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
	D=celda;G=np.asarray(ref_verts,dtype=np.float64);B=G[np.asarray(ref_faces,dtype=np.int64)];H=np.linalg.norm(B-B[:,[1,2,0],:],axis=2).max(axis=1);E=np.clip(np.ceil(H/(D*.4)).astype(np.int64),1,600);F=[]
	for n in np.unique(E).tolist():I=B[E==n];i,C=np.meshgrid(np.arange(n+1),np.arange(n+1),indexing='ij');A=i+C<=n;b=np.stack([i[A],C[A],n-i[A]-C[A]],axis=1)/float(n);F.append(np.einsum(_P,b,I).reshape(-1,3))
	J=np.concatenate(F,axis=0);return set(map(tuple,np.floor(J/D).astype(np.int64).tolist()))
def apoyadas(verts,faces,planes,flags,ref_verts,ref_faces,celda=24.,minimo=.5):
	E=celda;D=ref_faces;A=faces
	if not A or not D:return A,planes,flags,0
	H=ocupacion(ref_verts,D,E);I=np.asarray(verts,dtype=np.float64);J=I[np.asarray(A,dtype=np.int64)];F=np.asarray(_BARI,dtype=np.float64);K=np.einsum(_P,F,J);L=np.floor(K/E).astype(np.int64);B=[];tope=minimo*len(F)
	for(n,M)in enumerate(L.tolist()):
		G=0
		for C in M:
			if(C[0],C[1],C[2])in H:G+=1
		if G>=tope:B.append(n)
	N=len(A)-len(B);return[A[i]for i in B],[planes[i]for i in B],[flags[i]for i in B]if flags else flags,N
PESO_BORDE=4e1
def _cuadricas(verts,faces):
	A=np.asarray(verts,dtype=np.float64);q=[np.zeros((4,4))for A in range(len(A))];F=[_B]*len(A);E={}
	for f in faces:
		a,b,H=A[f[0]],A[f[1]],A[f[2]];n=np.cross(b-a,H-a);B=np.linalg.norm(n)
		if B<1e-12:continue
		n=n/B;p=np.array([n[0],n[1],n[2],-float(n.dot(a))]);k=np.outer(p,p)*B
		for i in f:q[i]+=k;F[i]+=B
		for e in((f[0],f[1]),(f[1],f[2]),(f[2],f[0])):clave=min(e),max(e);E[clave]=E.get(clave,0)+1
	for((i,G),I)in E.items():
		if I!=1:continue
		C=A[G]-A[i];D=np.linalg.norm(C)
		if D<1e-09:continue
		C=C/D
		for J in(np.array([_B,_C,_B]),np.array([_C,_B,_B])):
			n=np.cross(C,J)
			if np.linalg.norm(n)>1e-06:n=n/np.linalg.norm(n);p=np.array([n[0],n[1],n[2],-float(n.dot(A[i]))]);k=np.outer(p,p)*(D*D)*PESO_BORDE;q[i]+=k;q[G]+=k
	return A,q,F
def _normal3(a,b,c):A,B,C=b[0]-a[0],b[1]-a[1],b[2]-a[2];D,E,F=c[0]-a[0],c[1]-a[1],c[2]-a[2];return B*F-C*E,C*D-A*F,A*E-B*D
def _coste(q,a,b,av):
	A,B=_A,_A
	for p in(av[a],av[b],(av[a]+av[b])*.5):
		v=np.array([p[0],p[1],p[2],_C]);C=float(v.dot(q).dot(v))
		if A is _A or C<A:A,B=C,p
	return max(_B,A),B
def coser(verts,faces,tol=.05):
	A=np.asarray(verts,dtype=np.float64);C=[tuple(f)for f in faces]
	for X in range(4):
		E={}
		for f in C:
			for e in((f[0],f[1]),(f[1],f[2]),(f[2],f[0])):clave=min(e),max(e);E[clave]=E.get(clave,0)+1
		F=[e for(e,n)in E.items()if n==1]
		if not F:break
		O=sorted({i for e in F for i in e});S=A[O];G=64.;P={}
		for(k,i)in enumerate(O):P.setdefault(tuple(np.floor(S[k]/G).astype(np.int64)),[]).append(i)
		H={}
		for(a,b)in F:
			B,I=A[a],A[b];J=I-B;D=float(np.linalg.norm(J))
			if D<1e-09:continue
			K=np.floor(np.minimum(B,I)/G).astype(np.int64);L=np.floor(np.maximum(B,I)/G).astype(np.int64);Q=set()
			for T in range(K[0],L[0]+1):
				for U in range(K[1],L[1]+1):
					for V in range(K[2],L[2]+1):Q.update(P.get((T,U,V),()))
			M=[]
			for i in Q:
				if i in(a,b):continue
				t=float(np.dot(A[i]-B,J))/(D*D)
				if t<=1e-06 or t>=1-1e-06:continue
				if np.linalg.norm(A[i]-(B+J*t))<=max(tol,D*.002):M.append((t,i))
			if M:H[a,b]=[i for(A,i)in sorted(M)]
		if not H:break
		R=[]
		for f in C:
			trozos=[f]
			for k in range(3):
				a,b=f[k],f[(k+1)%3];W=f[(k+2)%3];clave=min(a,b),max(a,b);N=H.get(clave)
				if not N:continue
				cadena=[a]+(N if clave==(a,b)else N[::-1])+[b];trozos=[(cadena[i],cadena[i+1],W)for i in range(len(cadena)-1)];break
			R.extend(trozos)
		C=R
	return[tuple(f)for f in C]
def decimar(verts,faces,objetivo=_A,error_max=_A,detalle=_F,fijos=_A,pesos=_A):
	O=error_max;L=verts;B=faces
	if not B or objetivo is not _A and len(B)<=objetivo:
		if detalle:return list(L),[(k,tuple(f))for(k,f)in enumerate(B)],_B
		return list(L),list(B),_B
	B=coser(L,B)if not detalle else[tuple(f)for f in B];d,J,H=_cuadricas(L,B);pos=[np.array(p,dtype=np.float64)for p in d];C=[list(f)for f in B];K=[_E]*len(C);D={}
	for(k,f)in enumerate(C):
		for i in f:D.setdefault(i,set()).add(k)
	I=list(range(len(pos)))
	def E(i):
		while I[i]!=i:I[i]=I[I[i]];i=I[i]
		return i
	P=[];version={};W={};A=[_F]*len(pos);G=[float(x)for x in pesos]if pesos is not _A else[_C]*len(pos)
	if len(G)<len(pos):G+=[_C]*(len(pos)-len(G))
	for i in fijos or():
		if 0<=i<len(A):A[i]=_E
	def Q(a,b,penal=_B):
		a,b=E(a),E(b)
		if a==b or A[a]and A[b]:return
		clave=min(a,b),max(a,b);q=J[a]+J[b]
		if A[a]or A[b]:p=pos[a]if A[a]else pos[b];v=np.array([p[0],p[1],p[2],_C]);B=max(_B,float(v.dot(q).dot(v)))
		else:B,p=_coste(q,a,b,pos)
		version[clave]=version.get(clave,0)+1;heapq.heappush(P,((B+penal)*max(G[a],G[b]),clave,version[clave],B,p))
	for f in C:
		for e in((f[0],f[1]),(f[1],f[2]),(f[2],f[0])):Q(*e)
	X=len(C);tope=objetivo if objetivo is not _A else 0;M=_B;limite=_A if O is _A else O*O
	while P and X>tope:
		o,(a,b),h,R,p=heapq.heappop(P)
		if version.get((a,b))!=h or E(a)!=a or E(b)!=b:continue
		if limite is not _A and R>limite*(H[a]+H[b]):break
		j=D.get(a,set())|D.get(b,set());l=[];Y=_F
		for k in j:
			if not K[k]:continue
			f=[E(i)for i in C[k]]
			if a in f and b in f:continue
			g=[p if i==a or i==b else pos[i]for i in f];F=_normal3(g[0],g[1],g[2]);S=[pos[i]for i in f];T=_normal3(S[0],S[1],S[2])
			if F[0]*F[0]+F[1]*F[1]+F[2]*F[2]<1e-18 or F[0]*T[0]+F[1]*T[1]+F[2]*T[2]<=_B:Y=_E;break
			l.append(k)
		if Y:
			n=W.get((a,b),0)
			if n<3:W[a,b]=n+1;Q(a,b,penal=(R+_C)*8.*(n+1))
			continue
		M=max(M,R/max(H[a]+H[b],1e-09));pos[a]=p;G[a]=max(G[a],G[b]);A[a]=A[a]or A[b];J[a]=J[a]+J[b];H[a]+=H[b];I[b]=a
		for k in D.pop(b,set()):D.setdefault(a,set()).add(k)
		for k in list(D.get(a,set())):
			if not K[k]:D[a].discard(k);continue
			f=[E(i)for i in C[k]]
			if len(set(f))<3:K[k]=_F;X-=1;D[a].discard(k)
		for k in D.get(a,set()):
			for i in C[k]:Q(a,E(i))
	if detalle:m=[(k,tuple(E(i)for i in f))for(k,f)in enumerate(C)if K[k]];return[tuple(float(x)for x in p)for p in pos],m,math.sqrt(M)
	Z=[];c={};U=[]
	for(k,f)in enumerate(C):
		if not K[k]:continue
		V=[]
		for i in f:
			r=E(i);N=c.get(r)
			if N is _A:N=len(U);c[r]=N;U.append(tuple(float(x)for x in pos[r]))
			V.append(N)
		if len(set(V))==3:Z.append(tuple(V))
	return U,Z,math.sqrt(M)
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
	if N<=0 and E-A>=0 and I-B>=0:w=(E-A)/(E-A+(I-B));return float(np.linalg.norm(p-(b+(c-b)*w)))
	O=_C/(N+M+L);return float(np.linalg.norm(p-(a+F*(M*O)+G*(L*O))))
def desvio(verts,faces,ref_verts,ref_faces,celda=3e2):
	E=ref_faces;D=faces;A=celda
	if not D or not E:return _B
	J=np.asarray(ref_verts,dtype=np.float64);B=J[np.asarray(E,dtype=np.int64)];F,G=B.min(axis=1),B.max(axis=1);H={}
	for k in range(len(B)):
		for K in range(int(F[k][0]//A),int(G[k][0]//A)+1):
			for L in range(int(F[k][2]//A),int(G[k][2]//A)+1):H.setdefault((K,L),[]).append(k)
	M=np.asarray(verts,dtype=np.float64);N=np.asarray(_BARI,dtype=np.float64);C=_B
	for f in D:
		O=M[list(f)]
		for p in N@O:
			I=H.get((int(p[0]//A),int(p[2]//A)))
			if not I:continue
			P=min(_dist_punto_tri(p,*B[k])for k in I);C=max(C,P)
	return C
def sag(verts,faces,ref_verts,ref_faces,limit=_A):
	G=ref_faces;F=ref_verts;E=faces;D=verts
	if not E or not G:return _B
	H={}
	for f in E:
		if not _walkable(D,f):continue
		a,b,A=(D[i]for i in f);J=min(a[0],b[0],A[0]);K=max(a[0],b[0],A[0]);L=min(a[2],b[2],A[2]);M=max(a[2],b[2],A[2])
		for N in range(int(J//300),int(K//300)+1):
			for O in range(int(L//300),int(M//300)+1):H.setdefault((N,O),[]).append((a,b,A))
	B=_B;I=set()
	for f in G:
		if not _walkable(F,f):continue
		for i in f:
			if i in I:continue
			I.add(i);p=F[i]
			for P in H.get((int(p[0]//300),int(p[2]//300)),()):
				y=_height_at(P,p[0],p[2])
				if y is _A:continue
				C=y-p[1]
				if C>B and(limit is _A or C<=limit):B=C
	return B
def _height_at(tri,x,z):
	B=tri;A=[(v[0],v[2])for v in B];C=(x-A[1][0])*(A[0][1]-A[1][1])-(A[0][0]-A[1][0])*(z-A[1][1]);D=(x-A[2][0])*(A[1][1]-A[2][1])-(A[1][0]-A[2][0])*(z-A[2][1]);E=(x-A[0][0])*(A[2][1]-A[0][1])-(A[2][0]-A[0][0])*(z-A[0][1])
	if(C<0 or D<0 or E<0)and(C>0 or D>0 or E>0):return
	a=np.asarray(B[0],dtype=np.float64);b=np.asarray(B[1],dtype=np.float64);F=np.asarray(B[2],dtype=np.float64);n=np.cross(b-a,F-a)
	if abs(n[1])<1e-09:return
	return float((np.dot(n,a)-n[0]*x-n[2]*z)/n[1])
def existing_triangles(m):
	out=[]
	for(A,tris)in sorted(existing_by_flag(m).items()):out.extend(tris)
	return out
def existing_mesh(m):
	A,D,planes,flags=[],[],[],[];lookup={};E=set()
	for z in m.sp2:
		if not z.mesh:continue
		for f in z.mesh.faces:
			F=tuple(tuple(round(A,3)for A in z.mesh.vertices[i])for i in f.idx);clave=tuple(sorted(F))
			if clave in E:continue
			E.add(clave);B=[]
			for v in F:
				C=lookup.get(v)
				if C is _A:C=len(A);lookup[v]=C;A.append(v)
				B.append(C)
			if len(set(B))!=3:continue
			G=tuple(f.plane[:4])if f.plane else plane_of(A,B)
			if G is _A:continue
			D.append(tuple(B));planes.append(G);flags.append(int(f.flag))
	return A,D,planes,flags
def existing_by_flag(m):
	A=set();B={}
	for z in m.sp2:
		if not z.mesh:continue
		for f in z.mesh.faces:
			C=tuple(tuple(round(A,3)for A in z.mesh.vertices[i])for i in f.idx);key=tuple(sorted(C))
			if key in A:continue
			A.add(key);B.setdefault(int(f.flag)&255,[]).append(C)
	return B
def zone_for_point(m,x,z):
	A,dist=_A,_A
	for B in m.sp2:
		D,F,E=B.center[:3];C=max(abs(x-D),abs(z-E))
		if dist is _A or C<dist:A,dist=B.index,C
	return A
def zones_for_box(m,lo,hi,margen=4.):
	out=[]
	for A in m.sp2:
		C,E,D=A.center[:3];B=float(A.extent[0])if A.extent and A.extent[0]>0 else _B
		if not B:continue
		if lo[0]-margen<=C+B and hi[0]+margen>=C-B and lo[2]-margen<=D+B and hi[2]+margen>=D-B:out.append(A.index)
	if not out:
		z=zone_for_point(m,(lo[0]+hi[0])/2.,(lo[2]+hi[2])/2.)
		if z is not _A:out.append(z)
	return out
def _disarm_appended(data):
	start=appended_start(bytes(data))
	if start is not _A:data[start:start+4]=b'\x00\x00\x00\x00'
def _sub_entries(map_data,zone):
	out=[]
	for i in range(zone.n_sub):out.append(list(struct.unpack_from(_N,map_data,zone.off_sub+16*i)))
	return out
def write_submesh(map_data,zone,ex,flag,verts,faces,planes,flags=_A):
	D=faces;C=map_data;data=bytearray(C);_disarm_appended(data);B=align_up(len(data));data.extend(_G*(B-len(data)));F,end=pack_mesh(verts,D,planes,list(range(len(D))),B,flags);data+=F;data+=_G*(align_up(end)-end);A=[e for e in _sub_entries(C,zone)if not(e[0]==flag and e[1]==ex)];A.append([flag,ex,B,0]);A.sort(key=lambda e:(e[1],e[0]));E=align_up(len(data));data.extend(_G*(E-len(data)))
	for e in A:data+=struct.pack(_N,*e)
	struct.pack_into(_O,data,zone.offset+20,len(A),E);return bytes(data)
def promote_submeshes(map_data,m,ex,flag=0):
	data=bytearray(map_data);E=struct.unpack_from(_D,data,80)[0]
	if E<=0:return bytes(data),0
	F=0
	for(H,C)in enumerate(m.sp2):
		extra=[A for A in C.submeshes if A.ex_ref==ex and A.flag==flag and A.mesh]
		if not extra:continue
		B,A,flags=[],[],[];lookup={}
		def G(malla):
			E=malla
			for f in E.faces:
				D=[]
				for i in f.idx:
					v=E.vertices[i];clave=round(v[0],3),round(v[1],3),round(v[2],3);C=lookup.get(clave)
					if C is _A:C=len(B);lookup[clave]=C;B.append((float(v[0]),float(v[1]),float(v[2])))
					D.append(C)
				if len(set(D))==3:A.append(tuple(D));flags.append(int(f.flag))
		if C.mesh:G(C.mesh)
		for I in extra:G(I.mesh)
		if not A:continue
		planes=[plane_of(B,f)for f in A];D=align_up(len(data));data.extend(_G*(D-len(data)));J,end=pack_mesh(B,A,planes,list(range(len(A))),D,flags);data+=J;data+=_G*(align_up(end)-end);struct.pack_into(_D,data,E+64*H+4,D);F+=len(extra)
	return bytes(data),F
def renumber_submeshes(map_data,m,borrado):
	data=bytearray(map_data)
	for A in m.sp2:
		for i in range(A.n_sub):
			base=A.off_sub+16*i;B=struct.unpack_from(_D,data,base+4)[0]
			if B>borrado:struct.pack_into(_D,data,base+4,B-1)
	return bytes(data)
def remove_submeshes(map_data,m,ex,flag=_A):
	C=map_data;data=bytearray(C);n=0
	for A in m.sp2:
		if not A.n_sub:continue
		B=[e for e in _sub_entries(C,A)if not(e[1]==ex and(flag is _A or e[0]==flag))]
		if len(B)==A.n_sub:continue
		n+=A.n_sub-len(B);D=align_up(len(data));data.extend(_G*(D-len(data)))
		for e in B:data+=struct.pack(_N,*e)
		struct.pack_into(_O,data,A.offset+20,len(B),D if B else 0)
	return bytes(data),n
