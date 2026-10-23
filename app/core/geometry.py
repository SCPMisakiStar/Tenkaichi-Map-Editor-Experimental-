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
	B=value;m=np.eye(4,dtype=np.float64)
	if mode==_B:m[0:3,3]=np.asarray(B,dtype=np.float64);return m
	E=np.asarray(pivot,dtype=np.float64)
	if mode=='scale':A=np.diag(np.asarray(B,dtype=np.float64))
	else:F=math.radians(float(B[0]));axis=int(B[1]);G,H=math.cos(F),math.sin(F);A=np.eye(3,dtype=np.float64);C,D=[A for A in range(3)if A!=axis];A[C,C]=G;A[D,D]=G;A[C,D]=-H;A[D,C]=H
	m[0:3,0:3]=A;m[0:3,3]=E-A@E;return m
def apply_view(points,mat):p=np.asarray(points,dtype=np.float64);out=p@mat[0:3,0:3].T+mat[0:3,3];return out
def part_vertices(part):return[B for A in part.dl.strips for B in A.vertices]
def part_view_points(part):return np.array([to_view((A.x,A.y,A.z))for A in part_vertices(part)],dtype=np.float64)
def raw_from_game(p):return int(round(p[0]*POS_DIV[0])),int(round(p[1]*POS_DIV[1])),int(round(p[2]*POS_DIV[2]))
def es_flotante(part):return hasattr(part,'subgroup')
def out_of_range(part,mat):
	if es_flotante(part):return _A
	A=part_view_points(part)
	if not len(A):return _A
	B=np.array([to_game(A)for A in apply_view(A,mat)]);crudo=B*np.asarray(POS_DIV);return bool(crudo.min()<RAW_MIN or crudo.max()>RAW_MAX)
def _box_bytes(lo,hi):
	A=[]
	for B in range(8):A.append(hi[0]if B%2==0 else lo[0]);A.append(hi[1]if B//2%2==0 else lo[1]);A.append(hi[2]if B<4 else lo[2])
	return struct.pack('<24f',*A)
def _escribir(data,v,juego,flotante):
	E='<3f';D=juego
	if flotante:struct.pack_into(E,data,v.offset,*[float(A)for A in D]);v.raw_pos=struct.unpack_from(E,data,v.offset);v.x,v.y,v.z=v.raw_pos;return
	A,B,C=raw_from_game(D);A=max(RAW_MIN,min(RAW_MAX,A));B=max(RAW_MIN,min(RAW_MAX,B));C=max(RAW_MIN,min(RAW_MAX,C));struct.pack_into('<3h',data,v.offset+6,A,B,C);v.raw_pos=A,B,C;v.x=A/POS_DIV[0];v.y=B/POS_DIV[1];v.z=C/POS_DIV[2]
def write_box(data,part):
	A=part
	if es_flotante(A):return
	crudo=np.array([A.raw_pos for A in part_vertices(A)],dtype=np.float64)
	if not len(crudo):return
	C=(crudo.min(axis=0)-1.)/BOX_SCALE;D=(crudo.max(axis=0)+1.)/BOX_SCALE;B=A.dl.offset+36+8*A.dl.n_strips;data[B:B+96]=_box_bytes(C,D)
def transform_part(data,part,mat):
	B=part;C=es_flotante(B)
	for A in part_vertices(B):D=apply_view([to_view((A.x,A.y,A.z))],mat)[0];_escribir(data,A,to_game(D),C)
	write_box(data,B)
def write_points(data,part,pts):
	A=part;B=es_flotante(A)
	for(C,D)in zip(part_vertices(A),pts):_escribir(data,C,to_game(D),B)
	write_box(data,A)
def points_out_of_range(pts,flotante=_A):
	if flotante:return _A
	A=np.array([to_game(A)for A in pts],dtype=np.float64)*np.asarray(POS_DIV);return bool(A.min()<RAW_MIN or A.max()>RAW_MAX)
def set_parts(data,m,items):
	B=items;A=bytearray(data)
	for(C,D)in B:write_points(A,C,D)
	E=refresh_spheres(A,m,[p for(p,A)in B]);return bytes(A),E
def decompose(mat):
	E=np.asarray(mat[0:3,0:3],dtype=np.float64);A,B,C=np.linalg.svd(E);D=A@C
	if np.linalg.det(D)<0:A=A.copy();A[:,-1]*=-1;B=B.copy();B[-1]*=-1;D=A@C
	F=C.T@np.diag(B)@C;return D,F
def reset_channel(mat,center,channel):
	D=channel;C=mat;E=np.asarray(C[0:3,0:3],dtype=np.float64);F=np.asarray(C[0:3,3],dtype=np.float64);B=np.asarray(center,dtype=np.float64);G,H=decompose(C)
	if D==_B:A=E
	elif D=='rotate':A=H
	else:A=G
	out=np.eye(4,dtype=np.float64);out[0:3,0:3]=A;out[0:3,3]=B-A@B if D==_B else E@B+F-A@B;return out
def sphere_of(parts):
	A=[]
	for p in parts:
		for B in part_vertices(p):A.append((B.x,B.y,B.z))
	if not A:return
	D=np.asarray(A,dtype=np.float64);E,F=D.min(axis=0),D.max(axis=0);C=(E+F)*.5;G=float(np.linalg.norm((F-E)*.5));return G,float(C[0]),float(C[1]),float(C[2])
def refresh_spheres(data,m,changed):
	E={p.record_off for p in changed};C={p.record_off:p for p in m.parts};D=0
	for F in m.sp1:
		for A in F.subs:
			if not A.refs or E.isdisjoint(A.refs):continue
			G=[C[A]for A in A.refs if A in C];B=sphere_of(G)
			if B is None:continue
			struct.pack_into('<4f',data,A.offset+12,*B);A.sphere=B;D+=1
	return D
def octree_escapes(m,changed):
	D=changed
	if getattr(m,'fmt','TTT')=='BT3':return _octree_escapes_bt3(m,D)
	G={p.record_off for p in D};K={p.record_off:p for p in m.parts};E={}
	for A in m.sp3:
		for H in A.refs:E[H]=A
	F=0
	for A in m.sp1:
		for B in A.subs:
			if not B.refs or G.isdisjoint(B.refs):continue
			C=E.get(B.offset)
			if C is None:continue
			I=np.asarray(B.sphere[1:],dtype=np.float64);J=np.asarray(C.floats[:3],dtype=np.float64)
			if np.any(np.abs(I-J)>C.floats[3]*.5+1.):F+=1
	return F
def _octree_escapes_bt3(m,changed):
	F={p.record_off for p in changed};D={}
	for A in m.sp3:
		for G in A.refs:D[G]=A
	E=0
	for A in m.sp1:
		for B in A.subs:
			if not B.refs or F.isdisjoint(B.refs):continue
			C=D.get(B.offset)
			if C is None:continue
			H=np.asarray(B.sphere[1:],dtype=np.float64);I=np.asarray(C.floats[:3],dtype=np.float64)
			if np.any(np.abs(H-I)>C.floats[3]+1.):E+=1
	return E
def transform_parts(data,m,parts,mat):
	B=parts;A=bytearray(data)
	for p in B:transform_part(A,p,mat)
	C=refresh_spheres(A,m,B);return bytes(A),C
