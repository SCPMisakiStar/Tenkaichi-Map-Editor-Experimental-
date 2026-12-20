_B='move'
_A=False
import math,struct,numpy as np
from.displaylist import POS_DIV
RAW_MIN=-32768
RAW_MAX=32767
BOX_SCALE=32768.
def to_view(p):return p[0],p[2],-p[1]
def to_game(p):return p[0],-p[2],p[1]
def matrix(mode,value,pivot):
	m=np.eye(4,dtype=np.float64)
	if mode==_B:m[0:3,3]=np.asarray(value,dtype=np.float64);return m
	B=np.asarray(pivot,dtype=np.float64)
	if mode=='scale':A=np.diag(np.asarray(value,dtype=np.float64))
	else:C=math.radians(float(value[0]));axis=int(value[1]);D,s=math.cos(C),math.sin(C);A=np.eye(3,dtype=np.float64);a,b=[k for k in range(3)if k!=axis];A[a,a]=D;A[b,b]=D;A[a,b]=-s;A[b,a]=s
	m[0:3,0:3]=A;m[0:3,3]=B-A@B;return m
def apply_view(points,mat):p=np.asarray(points,dtype=np.float64);out=p@mat[0:3,0:3].T+mat[0:3,3];return out
def part_vertices(part):return[v for s in part.dl.strips for v in s.vertices]
def part_view_points(part):return np.array([to_view((v.x,v.y,v.z))for v in part_vertices(part)],dtype=np.float64)
def raw_from_game(p):return int(round(p[0]*POS_DIV[0])),int(round(p[1]*POS_DIV[1])),int(round(p[2]*POS_DIV[2]))
def es_flotante(part):return hasattr(part,'subgroup')
def out_of_range(part,mat):
	points=apply_view(part_view_points(part),mat)
	return points_out_of_range(points,es_flotante(part))
def _box_bytes(lo,hi):
	A=[]
	for i in range(8):A.append(hi[0]if i%2==0 else lo[0]);A.append(hi[1]if i//2%2==0 else lo[1]);A.append(hi[2]if i<4 else lo[2])
	return struct.pack('<24f',*A)
def _escribir(data,v,juego,flotante):
	values=np.asarray(juego,dtype=np.float64)
	if values.shape!=(3,) or not np.isfinite(values).all():raise ValueError('La transformación produjo coordenadas no finitas.')
	if flotante:
		if np.any(np.abs(values)>np.finfo(np.float32).max):raise ValueError('La coordenada supera el rango float32 del formato.')
		struct.pack_into('<3f',data,v.offset,*[float(x)for x in values]);v.raw_pos=struct.unpack_from('<3f',data,v.offset);v.x,v.y,v.z=v.raw_pos;return
	raw=np.rint(values*np.asarray(POS_DIV))
	if np.any(raw<RAW_MIN) or np.any(raw>RAW_MAX):raise ValueError('La coordenada supera el rango entero del formato.')
	rx,ry,rz=(int(x)for x in raw);struct.pack_into('<3h',data,v.offset+6,rx,ry,rz);v.raw_pos=rx,ry,rz;v.x=rx/POS_DIV[0];v.y=ry/POS_DIV[1];v.z=rz/POS_DIV[2]
def write_box(data,part):
	A=part
	if es_flotante(A):return
	crudo=np.array([v.raw_pos for v in part_vertices(A)],dtype=np.float64)
	if not len(crudo):return
	C=(crudo.min(axis=0)-1.)/BOX_SCALE;D=(crudo.max(axis=0)+1.)/BOX_SCALE;B=A.dl.offset+36+8*A.dl.n_strips;data[B:B+96]=_box_bytes(C,D)
def transform_part(data,part,mat):
	points=apply_view(part_view_points(part),mat)
	write_points(data,part,points)
def write_points(data,part,pts):
	vertices=part_vertices(part);points=np.asarray(pts,dtype=np.float64);floating=es_flotante(part)
	if points.ndim!=2 or points.shape!=(len(vertices),3):raise ValueError('La cantidad de coordenadas no coincide con los vértices de la parte.')
	if points_out_of_range(points,floating):raise ValueError('La transformación supera el rango de coordenadas del formato.')
	for vertex,point in zip(vertices,points):_escribir(data,vertex,to_game(point),floating)
	write_box(data,part)
def points_out_of_range(pts,flotante=_A):
	points=np.asarray(pts,dtype=np.float64)
	if points.size==0:return _A
	if points.ndim!=2 or points.shape[1]!=3 or not np.isfinite(points).all():return True
	game=np.asarray([to_game(point)for point in points],dtype=np.float64)
	if flotante:return bool(np.any(np.abs(game)>np.finfo(np.float32).max))
	raw=np.rint(game*np.asarray(POS_DIV))
	return bool(not np.isfinite(raw).all() or np.any(raw<RAW_MIN) or np.any(raw>RAW_MAX))
def set_parts(data,m,items):
	items=list(items)
	for part,points in items:
		vertices=part_vertices(part);array=np.asarray(points,dtype=np.float64)
		if array.ndim!=2 or array.shape!=(len(vertices),3):raise ValueError('La cantidad de coordenadas no coincide con los vértices de la parte.')
		if points_out_of_range(array,es_flotante(part)):raise ValueError('La transformación supera el rango de coordenadas del formato.')
	buf=bytearray(data)
	for part,points in items:write_points(buf,part,points)
	changed=[part for part,_ in items];count=refresh_spheres(buf,m,changed);return bytes(buf),count
def decompose(mat):
	E=np.asarray(mat[0:3,0:3],dtype=np.float64);A,B,C=np.linalg.svd(E);D=A@C
	if np.linalg.det(D)<0:A=A.copy();A[:,-1]*=-1;B=B.copy();B[-1]*=-1;D=A@C
	F=C.T@np.diag(B)@C;return D,F
def reset_channel(mat,center,channel):
	D=channel;C=mat;E=np.asarray(C[0:3,0:3],dtype=np.float64);b=np.asarray(C[0:3,3],dtype=np.float64);B=np.asarray(center,dtype=np.float64);F,G=decompose(C)
	if D==_B:A=E
	elif D=='rotate':A=G
	else:A=F
	out=np.eye(4,dtype=np.float64);out[0:3,0:3]=A;out[0:3,3]=B-A@B if D==_B else E@B+b-A@B;return out
def sphere_of(parts):
	A=[]
	for p in parts:
		for v in part_vertices(p):A.append((v.x,v.y,v.z))
	if not A:return
	arr=np.asarray(A,dtype=np.float64);C,D=arr.min(axis=0),arr.max(axis=0);B=(C+D)*.5;E=float(np.linalg.norm((D-C)*.5));return E,float(B[0]),float(B[1]),float(B[2])
def refresh_spheres(data,m,changed):
	D={p.record_off for p in changed};C={p.record_off:p for p in m.parts};n=0
	for node in m.sp1:
		for A in node.subs:
			if not A.refs or D.isdisjoint(A.refs):continue
			E=[C[r]for r in A.refs if r in C];B=sphere_of(E)
			if B is None:continue
			struct.pack_into('<4f',data,A.offset+12,*B);A.sphere=B;n+=1
	return n
def octree_escapes(m,changed):
	if getattr(m,'fmt','TTT')=='BT3':return _octree_escapes_bt3(m,changed)
	E={p.record_off for p in changed};H={p.record_off:p for p in m.parts};C={}
	for node in m.sp3:
		for r in node.refs:C[r]=node
	D=0
	for node in m.sp1:
		for A in node.subs:
			if not A.refs or E.isdisjoint(A.refs):continue
			B=C.get(A.offset)
			if B is None:continue
			F=np.asarray(A.sphere[1:],dtype=np.float64);G=np.asarray(B.floats[:3],dtype=np.float64)
			if np.any(np.abs(F-G)>B.floats[3]*.5+1.):D+=1
	return D
def _octree_escapes_bt3(m,changed):
	E={p.record_off for p in changed};C={}
	for node in m.sp3:
		for r in node.refs:C[r]=node
	D=0
	for node in m.sp1:
		for A in node.subs:
			if not A.refs or E.isdisjoint(A.refs):continue
			B=C.get(A.offset)
			if B is None:continue
			F=np.asarray(A.sphere[1:],dtype=np.float64);G=np.asarray(B.floats[:3],dtype=np.float64)
			if np.any(np.abs(F-G)>B.floats[3]+1.):D+=1
	return D
def transform_parts(data,m,parts,mat):
	parts=list(parts);transformed=[]
	for part in parts:
		points=apply_view(part_view_points(part),mat)
		if points_out_of_range(points,es_flotante(part)):raise ValueError('La transformación supera el rango de coordenadas del formato.')
		if len(points)!=len(part_vertices(part)):raise ValueError('La geometría de una parte está incompleta.')
		transformed.append((part,points))
	buf=bytearray(data)
	for part,points in transformed:write_points(buf,part,points)
	count=refresh_spheres(buf,m,parts);return bytes(buf),count
