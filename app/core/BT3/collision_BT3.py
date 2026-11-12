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
	return[{_C:tuple(z.center[:3]),_D:float(z.extent[0]),_E:list(z.neighbors),_J:True}for z in m.sp2]
def stats(m):return C.stats(m)
def submallas_de(m):
	out=[]
	for z in m.sp2:
		for A in z.submeshes:
			if not A.mesh:continue
			B=getattr(A.mesh,'aabb',_A)
			if B is _A:continue
			C=(B[0]+B[3])*.5,(B[2]+B[5])*.5;out.append((A.flag,A.ex_ref,A.off_mesh,C))
	return out
def _reparto(cells,submallas):
	A=cells;B=[[]for A in A]
	for(F,G,H,(I,J))in submallas:
		C,dist=0,_A
		for(i,D)in enumerate(A):
			E=max(abs(I-D[_C][0]),abs(J-D[_C][2]))
			if dist is _A or E<dist:C,dist=i,E
		B[C].append((F,G,H))
	return B
def bloque(base,col):
	I='<4f';E=col['cells'];J,K,planes=col['verts'],col[_F],col[_K];flags=col.get('flags');A=base;trozos=bytearray();D=[]
	for B in E:
		if not B.get(_F):D.append(0);continue
		L,fin=pack_mesh(J,K,planes,B[_F],A,flags);trozos+=L;C=align_up(fin)-fin;trozos+=_B*C;D.append(A);A=fin+C
	if col.get(_L):return bytes(trozos),0,D
	F=_reparto(E,col.get(_M)or[]);G=[]
	for(i,M)in enumerate(F):
		G.append(A)
		for(N,O,P)in M:trozos+=struct.pack(_G,N,O,P>>2,0);A+=16
	C=align_up(A)-A;trozos+=_B*C;A+=C;H=[]
	for B in E:H.append(A);n=len(B[_E]);trozos+=struct.pack(f"<{n}i",*B[_E])if n else b'';A+=4*n
	C=align_up(A)-A;trozos+=_B*C;A+=C;Q=A
	for(i,B)in enumerate(E):e=bytearray(64);struct.pack_into(_G,e,0,0,D[i]>>2,len(B[_E]),H[i]>>2);struct.pack_into(_H,e,20,len(F[i]),G[i]>>2 if F[i]else 0);struct.pack_into('<f',e,28,B[_D]*math.sqrt(2.));R,S,T=B[_C];struct.pack_into(I,e,32,R,S,T,1.);struct.pack_into(I,e,48,B[_D],.0,B[_D],1.);trozos+=e
	return bytes(trozos),Q,D
def renumber_submeshes(map_data,m,borrado):return C.renumber_submeshes(map_data,m,borrado)
def write_submesh(map_data,zone,ex,flag,verts,faces,planes,flags=_A):
	E=faces;D=map_data;data=bytearray(D);B=align_up(len(data));data.extend(_B*(B-len(data)));G,end=pack_mesh(verts,E,planes,list(range(len(E))),B,flags);data+=G;data+=_B*(align_up(end)-end);A=[e for e in C._sub_entries(D,zone)if not(e[0]==flag and e[1]==ex)];A.append([flag,ex,B>>2,0]);A.sort(key=lambda e:(e[1],e[0]));F=align_up(len(data),32);data.extend(_B*(F-len(data)))
	for e in A:data+=struct.pack(_G,e[0]&4294967295,e[1]&4294967295,e[2]&4294967295,0)
	struct.pack_into(_H,data,zone.offset+20,len(A),F>>2);return bytes(data)
def promote_submeshes(map_data,m,ex,flag=0):
	data=bytearray(map_data);E=0
	for B in m.sp2:
		extra=[A for A in B.submeshes if A.ex_ref==ex and A.flag==flag and A.mesh]
		if not extra:continue
		C,A,flags=[],[],[];lookup={}
		def F(malla):
			E=malla
			for f in E.faces:
				D=[]
				for i in f.idx:
					v=E.vertices[i];clave=round(v[0],3),round(v[1],3),round(v[2],3);B=lookup.get(clave)
					if B is _A:B=len(C);lookup[clave]=B;C.append((float(v[0]),float(v[1]),float(v[2])))
					D.append(B)
				if len(set(D))==3:A.append(tuple(D));flags.append(int(f.flag))
		if B.mesh:F(B.mesh)
		for G in extra:F(G.mesh)
		if not A:continue
		planes=[plane_of(C,f)for f in A];D=align_up(len(data));data.extend(_B*(D-len(data)));H,end=pack_mesh(C,A,planes,list(range(len(A))),D,flags);data+=H;data+=_B*(align_up(end)-end);struct.pack_into(_I,data,B.offset+4,D>>2);E+=len(extra)
	return bytes(data),E
def remove_submeshes(map_data,m,ex,flag=_A):
	D=map_data;data=bytearray(D);n=0
	for A in m.sp2:
		if not A.n_sub:continue
		B=[e for e in C._sub_entries(D,A)if not(e[1]==ex and(flag is _A or e[0]==flag))]
		if len(B)==A.n_sub:continue
		n+=A.n_sub-len(B);E=align_up(len(data),32);data.extend(_B*(E-len(data)))
		for e in B:data+=struct.pack(_G,e[0]&4294967295,e[1]&4294967295,e[2]&4294967295,0)
		struct.pack_into(_H,data,A.offset+20,len(B),E>>2 if B else 0)
	return bytes(data),n
def write(m,cells,verts,faces,planes,flags=_A,submallas=_A):
	A=cells;data=bytearray(m.data);mantener=bool(A)and A[0].get(_J);base=align_up(len(data),64);data.extend(_B*(base-len(data)));B,C,D=bloque(base,{'cells':A,'verts':verts,_F:faces,_K:planes,'flags':flags,_L:mantener,_M:submallas_de(m)if submallas is _A else submallas});data.extend(B)
	if mantener:
		for(i,E)in enumerate(D):
			if i<len(m.sp2):struct.pack_into(_I,data,m.sp2[i].offset+4,E>>2)
	else:struct.pack_into('<i',data,56,len(A));struct.pack_into(_I,data,60,C>>2)
	while len(data)%64:data+=_B
	return bytes(data)
def clear(m):
	data=bytearray(m.data)
	for z in m.sp2:struct.pack_into(_I,data,z.offset+4,0);struct.pack_into(_H,data,z.offset+20,0,0)
	return bytes(data)
