_M='submallas'
_L='keep_table'
_K='planes'
_J='existing'
_I='<I'
_H='<2I'
_G='<4I'
_F='faces'
_E='neighbors'
_D='half'
_C='center'
_B=b'\x00'
_A=None
import math,struct
from..import collision as C
from..collision import align_up,assign,build_bvh,clip_to_cylinder,drape,existing_by_flag,existing_triangles,filter_faces,flag_for,flatten,grid_reach,mesh_reach,offset,pack_mesh,plane_of,sag,simplify,slope_degrees,triangles_from_parts,weld,zone_for_point,zones_for_box
GRID=10
STEP=C.STEP
HALF=C.HALF
SURFACES=(2,'Tierra/Roca'),(16,'Césped'),(8,'Arena/Nieve'),(1,'Construcción'),(4,'Superficie lisa'),(32,'Madera'),(64,'Bloqueo'),(128,'Ring'),(0,'Sin tipo')
def build_grid(verts,faces,step=STEP):A,B=scaled_grid(verts,faces);return A
def scaled_grid(verts,faces,lado=GRID):return C.scaled_grid(verts,faces,lado)
def grid_from_map(m):
	if not m.sp2:return
	return[{_C:tuple(A.center[:3]),_D:float(A.extent[0]),_E:list(A.neighbors),_J:True}for A in m.sp2]
def stats(m):return C.stats(m)
def submallas_de(m):
	out=[]
	for C in m.sp2:
		for A in C.submeshes:
			if not A.mesh:continue
			B=getattr(A.mesh,'aabb',_A)
			if B is _A:continue
			D=(B[0]+B[3])*.5,(B[2]+B[5])*.5;out.append((A.flag,A.ex_ref,A.off_mesh,D))
	return out
def _reparto(cells,submallas):
	A=cells;B=[[]for A in A]
	for(F,G,H,(I,J))in submallas:
		C,dist=0,_A
		for(K,D)in enumerate(A):
			E=max(abs(I-D[_C][0]),abs(J-D[_C][2]))
			if dist is _A or E<dist:C,dist=K,E
		B[C].append((F,G,H))
	return B
def bloque(base,col):
	N='<4f';D=col;H=D['cells'];O,P,Q=D['verts'],D[_F],D[_K];flags=D.get('flags');A=base;trozos=bytearray();G=[]
	for B in H:
		if not B.get(_F):G.append(0);continue
		R,I=pack_mesh(O,P,Q,B[_F],A,flags);trozos+=R;C=align_up(I)-I;trozos+=_B*C;G.append(A);A=I+C
	if D.get(_L):return bytes(trozos),0,G
	J=_reparto(H,D.get(_M)or[]);L=[]
	for(E,S)in enumerate(J):
		L.append(A)
		for(T,U,V)in S:trozos+=struct.pack(_G,T,U,V>>2,0);A+=16
	C=align_up(A)-A;trozos+=_B*C;A+=C;M=[]
	for B in H:M.append(A);K=len(B[_E]);trozos+=struct.pack(f"<{K}i",*B[_E])if K else b'';A+=4*K
	C=align_up(A)-A;trozos+=_B*C;A+=C;W=A
	for(E,B)in enumerate(H):F=bytearray(64);struct.pack_into(_G,F,0,0,G[E]>>2,len(B[_E]),M[E]>>2);struct.pack_into(_H,F,20,len(J[E]),L[E]>>2 if J[E]else 0);struct.pack_into('<f',F,28,B[_D]*math.sqrt(2.));X,Y,Z=B[_C];struct.pack_into(N,F,32,X,Y,Z,1.);struct.pack_into(N,F,48,B[_D],.0,B[_D],1.);trozos+=F
	return bytes(trozos),W,G
def renumber_submeshes(map_data,m,borrado):return C.renumber_submeshes(map_data,m,borrado)
def write_submesh(map_data,zone,ex,flag,verts,faces,planes,flags=_A):
	F=faces;E=map_data;data=bytearray(E);B=align_up(len(data));data.extend(_B*(B-len(data)));I,G=pack_mesh(verts,F,planes,list(range(len(F))),B,flags);data+=I;data+=_B*(align_up(G)-G);A=[A for A in C._sub_entries(E,zone)if not(A[0]==flag and A[1]==ex)];A.append([flag,ex,B>>2,0]);A.sort(key=lambda e:(e[1],e[0]));H=align_up(len(data),32);data.extend(_B*(H-len(data)))
	for D in A:data+=struct.pack(_G,D[0]&4294967295,D[1]&4294967295,D[2]&4294967295,0)
	struct.pack_into(_H,data,zone.offset+20,len(A),H>>2);return bytes(data)
def promote_submeshes(map_data,m,ex,flag=0):
	data=bytearray(map_data);E=0
	for A in m.sp2:
		extra=[A for A in A.submeshes if A.ex_ref==ex and A.flag==flag and A.mesh]
		if not extra:continue
		C,B,flags=[],[],[];F={}
		def G(malla):
			G=malla
			for H in G.faces:
				E=[]
				for I in H.idx:
					A=G.vertices[I];clave=round(A[0],3),round(A[1],3),round(A[2],3);D=F.get(clave)
					if D is _A:D=len(C);F[clave]=D;C.append((float(A[0]),float(A[1]),float(A[2])))
					E.append(D)
				if len(set(E))==3:B.append(tuple(E));flags.append(int(H.flag))
		if A.mesh:G(A.mesh)
		for I in extra:G(I.mesh)
		if not B:continue
		J=[plane_of(C,A)for A in B];D=align_up(len(data));data.extend(_B*(D-len(data)));K,H=pack_mesh(C,B,J,list(range(len(B))),D,flags);data+=K;data+=_B*(align_up(H)-H);struct.pack_into(_I,data,A.offset+4,D>>2);E+=len(extra)
	return bytes(data),E
def remove_submeshes(map_data,m,ex,flag=_A):
	E=map_data;data=bytearray(E);F=0
	for A in m.sp2:
		if not A.n_sub:continue
		B=[A for A in C._sub_entries(E,A)if not(A[1]==ex and(flag is _A or A[0]==flag))]
		if len(B)==A.n_sub:continue
		F+=A.n_sub-len(B);G=align_up(len(data),32);data.extend(_B*(G-len(data)))
		for D in B:data+=struct.pack(_G,D[0]&4294967295,D[1]&4294967295,D[2]&4294967295,0)
		struct.pack_into(_H,data,A.offset+20,len(B),G>>2 if B else 0)
	return bytes(data),F
def write(m,cells,verts,faces,planes,flags=_A,submallas=_A):
	A=cells;data=bytearray(m.data);mantener=bool(A)and A[0].get(_J);base=align_up(len(data),64);data.extend(_B*(base-len(data)));C,D,E=bloque(base,{'cells':A,'verts':verts,_F:faces,_K:planes,'flags':flags,_L:mantener,_M:submallas_de(m)if submallas is _A else submallas});data.extend(C)
	if mantener:
		for(B,F)in enumerate(E):
			if B<len(m.sp2):struct.pack_into(_I,data,m.sp2[B].offset+4,F>>2)
	else:struct.pack_into('<i',data,56,len(A));struct.pack_into(_I,data,60,D>>2)
	while len(data)%64:data+=_B
	return bytes(data)
def clear(m):
	data=bytearray(m.data)
	for A in m.sp2:struct.pack_into(_I,data,A.offset+4,0);struct.pack_into(_H,data,A.offset+20,0,0)
	return bytes(data)
