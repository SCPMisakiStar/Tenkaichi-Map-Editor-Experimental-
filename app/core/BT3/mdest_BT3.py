_E='duration'
_D='keys'
_C='flags'
_B=False
_A=None
import numpy as np
from.import bma3_BT3 as bma3,collision_BT3 as colision3,destruct_BT3 as destruct3,mpart_BT3 as mpart3
from..import collision as C,destructibles,mapd
def _sub_de(b,slot=_A,frag=_A):
	A=b.ex[-1]
	if slot is not _A:B=A.slots[slot]if 0<=slot<len(A.slots)else 0
	else:B=A.refs[frag]if frag<len(A.refs)else 0
	if not B:return _A,_A
	for D in b.sp1:
		for C in D.subs:
			if C.offset==B:return(D.index,C.index),C
	return _A,_A
def _mete_partes(datos,spec,tex_map,destino,rel=0):
	M='nuevo_off';L='dl_bytes';I=datos;H='tex';C='refs';J=bma3.FLAG_REL if rel else 0;K=[{'dl':p[L],H:tex_map.get(p[H],0),_C:int(p.get(_C,J))|J}for p in spec.get('parts',[])if p.get(L)]
	if not K or destino is _A:return I
	A=bma3.parse(I);D=int(spec.get('group',2))
	if not 0<=D<len(A.groups):D=2
	E=destruct3.plan_grupos(A)
	for F in K:destruct3.anadir(E,D,int(F[H]),F['dl'],rel=rel,flags=int(F[_C]))
	N,mapa=destruct3.escribir_grupos(A,E);O=[p[M]for A in E for B in A for p in B['partes']if p.get(M)is not _A];G=destruct3.plano(A)
	for P in G:
		for B in P:B[C]=[mapa[A]for A in B[C]if A in mapa];B['refs0']=frozenset(B[C])
	Q=bma3.parse(N)
	for R in O:G[destino[0]][destino[1]][C].append(R)
	return destruct3.escribir(Q,G)
def _pon_pista(datos,frag,spec):
	A=datos;B=spec.get('track')
	if not B or not B.get(_D):return A
	D=bma3.parse(A,load_vertices=_B);G,E=_sub_de(D,frag=frag)
	if E is _A:return A
	F={A.offset:A for A in D.rel};C=F.get(E.rel_ptr)
	if C is _A or C.n_keys!=len(B[_D]):return A
	claves=[(tuple(A['pos']),int(A['time']))for A in B[_D]];return destructibles.set_track(A,C,claves,int(B.get(_E,0)))
def _mete_colision(datos,ex,bloques):
	B=datos;K={}
	for H in bloques:
		tris=[tuple(tuple(float(A)for A in A)for A in A)for A in H.get('tris',[])]
		if not tris:continue
		A=list(H.get(_C)or[]);A+=[C.FLAG_DEFAULT]*(len(tris)-len(A));L=K.setdefault(int(H.get('flag',0)),([],[]));L[0].extend(tris);L[1].extend(A[:len(tris)])
	for(Q,(tris,A))in K.items():
		M=np.asarray([B for A in tris for B in A],dtype=np.float64);R=tuple(float(A)for A in M.min(axis=0));S=tuple(float(A)for A in M.max(axis=0));I=bma3.parse(B,load_vertices=_B)
		for T in C.zones_for_box(I,R,S):
			I=bma3.parse(B,load_vertices=_B);J=I.sp2[T];N,b,O=J.center[:3];E=float(J.extent[0]);F=[]
			for(U,G)in enumerate(tris):
				V=min(A[0]for A in G);W=max(A[0]for A in G);X=min(A[2]for A in G);Y=max(A[2]for A in G)
				if W>=N-E and V<=N+E and Y>=O-E and X<=O+E:F.append(U)
			if not F:continue
			P,D=C.weld([tris[A]for A in F]);D,Z=C.filter_faces(P,D,_A,orient=_B)
			if not D:continue
			a=A[F[0]]if A else C.FLAG_DEFAULT;B=colision3.write_submesh(B,J,ex,Q,P,D,Z,[a]*len(D))
	return B
def import_package(m,paq,mapd_data=_A,tex_map=_A,aviso=_A):
	P='offset';L='slot';F=tex_map;D=paq;estados=D.get('states')or[];G=D.get('fragments')or[];Q=[int(B.get(L,A))for(A,B)in enumerate(estados)]or[0];R=[int(A.get('kind',1 if A.get(L)==0 else 0))for A in estados]or[1];claves=[len((A.get('track')or{}).get(_D,[])or[1])for A in G];A,C=destruct3.crear_vacio(m,mapd_data,frags=len(G),slots=Q,kinds=R,claves=claves);F=F or{};S=max(1,len(estados)+len(G)+1);I=0
	def J():
		nonlocal I;I+=1
		if aviso:aviso(I/S)
	for E in estados:B=bma3.parse(A,load_vertices=_B);destino,T=_sub_de(B,slot=int(E.get(L,0)));A=_mete_partes(A,E,F,destino);J()
	for(M,E)in enumerate(G):B=bma3.parse(A,load_vertices=_B);destino,N=_sub_de(B,frag=M);A=_mete_partes(A,E,F,destino,rel=N.rel_ptr if N is not _A else 0);A=_pon_pista(A,M,E);J()
	B=bma3.parse(A,load_vertices=_B);O=len(B.ex)-1;A=destructibles.set_duration(A,B.ex[-1].offset,int(D.get(_E,0)));A=_mete_colision(A,O,D.get('collision')or[]);B=bma3.parse(A,load_vertices=_B);A=destruct3.registrar_octree(A,[A for A in B.ex[O].slots if A>0]);J();H=D.get('trigger')
	if C is not _A and H:
		K=mapd.objects(C)
		if K:C=mapd.set_head(C,K[-1][P],H.get('head'));C=destructibles.set_trigger(C,K[-1][P],tuple(H['pos']),float(H.get('radius',1e1)))
	return A,C
def merge_textures(m,texturas):return mpart3.merge_textures(m,texturas)
