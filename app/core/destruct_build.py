_Q='duration'
_P='tex'
_O='dl_bytes'
_N='radius'
_M='<3i'
_L='time'
_K='keys'
_J='pos'
_I=1.
_H='offset'
_G=b'\x00'
_F=True
_E='<2i'
_D=False
_C='<i'
_B=.0
_A=None
import math,struct,numpy as np
from.import bma7,builder,collision,destructibles,displaylist,geometry,mapd
from.builder import _pad,_strip_tag
from.idioma import t as _tr
SUB=32
REL=80
EX=80
CLAVES_REL=16
DURACION_REL=60
CONST_EX=10
NODO_ESTADOS=7
NODO_FRAGMENTOS=8
ALTURA_DISPARO=3e1
AREA_MINIMA=.25
def _copia_subs(buf,m,nodo,extras):
	C=extras;A=buf;origen=m.sp1[nodo];_pad(A);base=len(A);mapa={}
	for B in origen.subs:mapa[B.offset]=len(A);A.extend(m.data[B.offset:B.offset+SUB])
	D=[]
	for B in C:D.append(len(A));A.extend(m.data[B.offset:B.offset+SUB])
	struct.pack_into(_E,A,m.header.off_sp1+20*nodo+4,len(origen.subs)+len(C),base);return mapa,D
def _copia_rel(buf,m,fuentes):
	C=fuentes;B=buf;_pad(B);base=len(B);mapa={}
	for A in m.rel:mapa[A.offset]=len(B);B.extend(m.data[A.offset:A.offset+REL])
	D=[]
	for A in C:D.append(len(B));B.extend(m.data[A.offset:A.offset+REL])
	for(A,E)in zip(m.rel,[mapa[A.offset]for A in m.rel]):
		if A.n_keys:struct.pack_into(_C,B,E+68,A.off_keys)
	for(A,F)in zip(C,D):
		if A.n_keys:_pad(B);G=len(B);B.extend(m.data[A.off_keys:A.off_keys+32*A.n_keys]);struct.pack_into(_C,B,F+68,G)
	struct.pack_into(_E,B,68,len(m.rel)+len(C),base);return mapa,D
def _repunta(buf,m,subs,rel):
	B=subs
	for C in m.sp3:
		for(E,D)in enumerate(C.refs):
			if D in B:struct.pack_into(_C,buf,C.off_refs+4*E,B[D])
	for F in m.sp1:
		for A in F.subs:
			destino=B.get(A.offset,A.offset)
			if A.rel_ptr:struct.pack_into(_C,buf,destino+28,rel.get(A.rel_ptr,A.rel_ptr))
PLANTILLA_EX=bytes.fromhex('01000000'+'00'*8)+_G*68
PLANTILLA_MAPD=bytes.fromhex('0a00000044010000ffffffffffffffff')+_G*48
def create_blank(m,mapd_data=_A,frags=5,slots=(0,1,2),claves=_A):
	I=mapd_data;A,g=_strip_tag(m.data);_pad(A);S=len(A);T=len(m.sp1[NODO_ESTADOS].subs);C={}
	for D in m.sp1[NODO_ESTADOS].subs:C[D.offset]=len(A);A.extend(m.data[D.offset:D.offset+SUB])
	estados=[]
	for U in range(len(slots)):estados.append(len(A));A.extend(struct.pack(_M,1,0,0)+_G*20)
	struct.pack_into(_E,A,m.header.off_sp1+20*NODO_ESTADOS+4,T+len(slots),S);_pad(A);V=len(A);W=len(m.sp1[NODO_FRAGMENTOS].subs)
	for D in m.sp1[NODO_FRAGMENTOS].subs:C[D.offset]=len(A);A.extend(m.data[D.offset:D.offset+SUB])
	M=[]
	for U in range(frags):M.append(len(A));A.extend(struct.pack(_M,1,0,0)+_G*20)
	struct.pack_into(_E,A,m.header.off_sp1+20*NODO_FRAGMENTOS+4,W+frags,V);_pad(A);X=len(A);N={}
	for E in m.rel:N[E.offset]=len(A);A.extend(m.data[E.offset:E.offset+REL])
	L=list(claves or[CLAVES_REL]*frags);L+=[CLAVES_REL]*(frags-len(L));O=[]
	for F in range(frags):O.append(len(A));A.extend(_G*64+struct.pack('<4i',max(1,L[F]),0,DURACION_REL,0))
	for E in m.rel:
		if E.n_keys:struct.pack_into(_C,A,N[E.offset]+68,E.off_keys)
	for(F,J)in enumerate(O):
		_pad(A);Y=len(A);P=max(1,L[F]);Z=DURACION_REL//(P-1)if P>1 else 0
		for a in range(P):A.extend(struct.pack('<3fi',_B,_B,_B,a*Z)+_G*16)
		struct.pack_into(_C,A,J+68,Y)
	struct.pack_into(_E,A,68,len(m.rel)+frags,X);_repunta(A,m,C,N)
	for G in m.ex:
		for(b,Q)in enumerate(G.refs):
			if Q in C:struct.pack_into(_C,A,G.off_refs+4*b,C[Q])
	for(J,c)in zip(M,O):struct.pack_into(_C,A,J+28,c)
	_pad(A);d=len(A);A.extend(struct.pack('<%di'%frags,*M));_pad(A);e=len(A)
	for G in m.ex:
		B=bytearray(m.data[G.offset:G.offset+EX])
		for(F,R)in enumerate(G.slots):
			if R in C:struct.pack_into(_C,B,12+4*F,C[R])
		A.extend(B)
	B=bytearray(PLANTILLA_EX[:EX].ljust(EX,_G));struct.pack_into(_C,B,8,CONST_EX);struct.pack_into(_C,B,44,DURACION_REL)
	for(F,J)in zip(slots,estados):struct.pack_into(_C,B,12+4*F,J)
	struct.pack_into(_E,B,36,frags,d);A.extend(B);struct.pack_into(_E,A,88,len(m.ex)+1,e);K=_A
	if I is not _A and mapd.valid(I):
		H=mapd.objects(I);f=I[H[0][_H]:H[0][_H]+64]if H else PLANTILLA_MAPD;K=mapd.add_object(I,f,len(m.ex));H=mapd.objects(K)
		if not H[-1][_N]:K=destructibles.set_trigger(K,H[-1][_H],(_B,3e1,_B),1e1)
	return bytes(A),K
def clone(m,index,mapd_data=_A):
	D=mapd_data
	if index is _A or not 0<=index<len(m.ex):return create_blank(m,D)
	F=m.ex[index];A,a=_strip_tag(m.data);G={A.offset:A for B in m.sp1 for A in B.subs};M={A.offset:A for A in m.rel};estados=[G[A]for A in F.slots if A and A in G];frags=[G[A]for A in F.refs if A in G];P=[M[A.rel_ptr]for A in frags if A.rel_ptr in M];Q,R=_copia_subs(A,m,NODO_ESTADOS,estados);S,I=_copia_subs(A,m,NODO_FRAGMENTOS,frags);H=dict(Q);H.update(S);T,U=_copia_rel(A,m,P);_repunta(A,m,H,T)
	for(V,W)in zip(I,U):struct.pack_into(_C,A,V+28,W)
	_pad(A);X=len(A);A.extend(struct.pack('<%di'%len(I),*I));_pad(A);Y=len(A)
	for C in m.ex:
		B=bytearray(m.data[C.offset:C.offset+EX])
		for(J,E)in enumerate(C.slots):
			if E:struct.pack_into(_C,B,12+4*J,H.get(E,E))
		struct.pack_into(_C,B,40,C.off_refs);A.extend(B)
	B=bytearray(m.data[F.offset:F.offset+EX]);K=0
	for(J,E)in enumerate(F.slots):
		if E and E in G:struct.pack_into(_C,B,12+4*J,R[K]);K+=1
		else:struct.pack_into(_C,B,12+4*J,0)
	struct.pack_into(_E,B,36,len(I),X);A.extend(B);struct.pack_into(_E,A,88,len(m.ex)+1,Y)
	for C in m.ex:
		for(K,N)in enumerate(C.refs):
			if N in H:struct.pack_into(_C,A,C.off_refs+4*K,H[N])
	O=_A
	if D is not _A and mapd.valid(D):
		Z=mapd.objects(D);L=next((D[A[_H]:A[_H]+64]for A in Z if A['ex']==index),_A)
		if L is _A:L=b'\n\x00\x00\x00'+_G*60
		O=mapd.add_object(D,L,len(m.ex))
	return bytes(A),O
def _sub_de(b,slot=_A,frag=_A):
	A=b.ex[-1];C=A.slots[slot]if slot is not _A else A.refs[frag]if frag<len(A.refs)else 0
	if not C:return _A,_A
	for D in b.sp1:
		for B in D.subs:
			if B.offset==C:return(D.index,B.index),B
	return _A,_A
LEVANTE=2.
def _altura_suelo(m,x,z):
	B=_A
	for C in m.sp2:
		if not C.mesh:continue
		for E in C.mesh.faces:
			A=[C.mesh.vertices[A]for A in E.idx]
			if min(A[0]for A in A)-_I>x or max(A[0]for A in A)+_I<x:continue
			if min(A[2]for A in A)-_I>z or max(A[2]for A in A)+_I<z:continue
			D=sum(A[1]for A in A)/3.
			if B is _A or abs(D)<abs(B):B=D
	return B
def _despega(datos,spec):
	C=datos;E=bma7.parse(C)
	for p in spec.get('parts',[]):
		crudo=p.get(_O)
		if not crudo:continue
		F=displaylist.parse(crudo,0,len(crudo));A=[B for A in F.strips for B in A.vertices]
		if not A:continue
		B=[A.y for A in A];base=max(B);G=sum(1 for A in B if abs(A-base)<.2)/len(B)
		if G<.2:continue
		H=sum(A.x for A in A)/len(A);I=sum(A.z for A in A)/len(A);D=_altura_suelo(E,H,I)
		if D is _A or abs(D-base)>1.5:continue
		p[_O]=displaylist.shift_y(crudo,-LEVANTE)
	return C
def _mete_partes(datos,spec,tex_map,slot=_A,frag=_A):
	H='f18';G='f10';F='f00';A=datos;D=[{'dl':p[_O],_P:tex_map.get(p[_P],0),F:p.get(F,0),G:p.get(G,0),H:p.get(H,0)}for p in spec.get('parts',[])]
	if not D:return A
	C=int(spec.get('group',2));B=bma7.parse(A,load_vertices=_D)
	if not 0<=C<len(B.groups):C=2
	A,E=builder.add_parts(B,D,C);B=bma7.parse(A,load_vertices=_D);base=len(B.groups[C].parts)-E;claves=[(C,base+A)for A in range(E)];destino,I=_sub_de(B,slot,frag)
	if destino is _A:return A
	A,J=builder.assign_sub(B,claves,destino[0],destino[1]);return A
def _muestra(keys,t):
	if t<=int(keys[0][_L]):return tuple(float(A)for A in keys[0][_J])
	for(C,D)in zip(keys,keys[1:]):
		A,B=int(C[_L]),int(D[_L])
		if t<=B:E=_B if B<=A else(t-A)/float(B-A);return tuple(float(A)+(float(B)-float(A))*E for(A,B)in zip(C[_J],D[_J]))
	return tuple(float(A)for A in keys[-1][_J])
def _pon_pista(datos,frag,spec):
	C=datos;B=spec.get('track')
	if not B or not B.get(_K):return C
	D=bma7.parse(C,load_vertices=_D);I,E=_sub_de(D,frag=frag)
	if E is _A:return C
	H={A.offset:A for A in D.rel};A=H.get(E.rel_ptr)
	if A is _A or not A.n_keys:return C
	F=int(B.get(_Q)or 0)or A.duration or DURACION_REL
	if A.n_keys==len(B[_K]):claves=[(tuple(A[_J]),int(A[_L]))for A in B[_K]]
	else:G=F//(A.n_keys-1)if A.n_keys>1 else 0;claves=[(_muestra(B[_K],A*G),A*G)for A in range(A.n_keys)]
	return destructibles.set_track(C,A,claves,F)
def _mete_colision(datos,ex,bloques):
	B=datos;J={}
	for G in bloques:
		tris=[tuple(tuple(float(A)for A in A)for A in A)for A in G.get('tris',[])]
		if not tris:continue
		A=list(G.get('flags')or[]);A+=[collision.FLAG_DEFAULT]*(len(tris)-len(A));clave=int(G.get('flag',0));K=J.setdefault(clave,([],[]));K[0].extend(tris);K[1].extend(A[:len(tris)])
	for(P,(tris,A))in J.items():
		L=np.asarray([B for A in tris for B in A],dtype=np.float64);Q=tuple(float(A)for A in L.min(axis=0));R=tuple(float(A)for A in L.max(axis=0));H=bma7.parse(B,load_vertices=_D)
		for S in collision.zones_for_box(H,Q,R):
			H=bma7.parse(B,load_vertices=_D);I=H.sp2[S];M,a,N=I.center[:3];D=float(I.extent[0]);C=[]
			for(T,E)in enumerate(tris):
				U=min(A[0]for A in E);V=max(A[0]for A in E);W=min(A[2]for A in E);X=max(A[2]for A in E)
				if V>=M-D and U<=M+D and X>=N-D and W<=N+D:C.append(T)
			if not C:continue
			O,F,origen=collision.weld([tris[A]for A in C],indices=_F);F,Y,origen=collision.filter_faces(O,F,_A,AREA_MINIMA,orient=_D,origen=origen)
			if not F:continue
			Z=[A[C[B]]if C[B]<len(A)else collision.FLAG_DEFAULT for B in origen];B=collision.write_submesh(B,I,ex,P,O,F,Y,Z)
	return B
def import_package(m,paq,mapd_data=_A,tex_map=_A,aviso=_A):
	M='slot';E=tex_map;C=paq;estados=C.get('states')or[];F=C.get('fragments')or[];slots=[int(B.get(M,A))for(A,B)in enumerate(estados)]or[0];claves=[max(CLAVES_REL,len((A.get('track')or{}).get(_K)or[]))for A in F];A,D=create_blank(m,mapd_data,frags=max(1,len(F)),slots=slots,claves=claves);E=E or{};N=max(1,len(estados)+len(F)+1);G=0
	def H():
		nonlocal G;G+=1
		if aviso:aviso(G/N)
	for B in estados:A=_despega(A,B);A=_mete_partes(A,B,E,slot=int(B.get(M,0)));H()
	for(J,B)in enumerate(F):A=_mete_partes(A,B,E,frag=J);A=_pon_pista(A,J,B);H()
	K=bma7.parse(A);O=len(K.ex)-1;A=destructibles.set_duration(A,K.ex[-1].offset,int(C.get(_Q)or DURACION_REL));A=_mete_colision(A,O,C.get('collision')or[]);H();A,P=purgar(bma7.parse(A,load_vertices=_D));A,Q=_esferas(A);I=C.get('trigger')
	if D is not _A and I:
		L=mapd.objects(D)
		if L:D=destructibles.set_trigger(D,L[-1][_H],tuple(I[_J]),float(I.get(_N,1e1)))
	return A,D
def _huerfanos(m):
	B=set()
	for A in m.ex:B|={A for A in A.slots if A}|{A for A in A.refs if A}
	return{A.offset for C in(NODO_ESTADOS,NODO_FRAGMENTOS)for A in m.sp1[C].subs if A.offset not in B and not A.refs}
def sobrantes(m):
	if m is _A or len(m.sp1)<=NODO_FRAGMENTOS:return 0
	return len(_huerfanos(m))
def purgar(m):
	if m is _A or len(m.sp1)<=NODO_FRAGMENTOS:return m.data,0
	E=_huerfanos(m)
	if not E:return m.data,0
	A,R=_strip_tag(m.data);D={}
	for G in(NODO_ESTADOS,NODO_FRAGMENTOS):
		_pad(A);base=len(A);M=0
		for B in m.sp1[G].subs:
			if B.offset in E:continue
			D[B.offset]=len(A);A.extend(m.data[B.offset:B.offset+SUB]);M+=1
		struct.pack_into(_E,A,m.header.off_sp1+20*G+4,M,base)
	O={A.rel_ptr for B in m.sp1 for A in B.subs if A.rel_ptr and A.offset not in E};_pad(A);P=len(A);F={}
	for C in m.rel:
		if C.offset not in O:continue
		F[C.offset]=len(A);A.extend(m.data[C.offset:C.offset+REL])
	for C in m.rel:
		if C.offset in F and C.n_keys:struct.pack_into(_C,A,F[C.offset]+68,C.off_keys)
	struct.pack_into(_E,A,68,len(F),P)
	for G in m.sp1:
		for B in G.subs:
			if B.offset in E or not B.rel_ptr:continue
			struct.pack_into(_C,A,D.get(B.offset,B.offset)+28,F.get(B.rel_ptr,0))
	for H in m.sp3:
		K=[D.get(A,A)for A in H.refs if A not in E]
		if K==H.refs:continue
		struct.pack_into(_C,A,H.offset+56,len(K))
		for(L,I)in enumerate(K):struct.pack_into(_C,A,H.off_refs+4*L,I)
	for J in m.ex:
		for(Q,N)in enumerate(J.slots):
			if N in D:struct.pack_into(_C,A,J.offset+12+4*Q,D[N])
		for(L,I)in enumerate(J.refs):
			if I in D:struct.pack_into(_C,A,J.off_refs+4*L,D[I])
	return bytes(A),len(E)
def _esferas(datos):
	C=datos;m=bma7.parse(C);B=bytearray(C);F=_pistas_de(m);D={p.record_off:p for p in m.parts};G=geometry.refresh_spheres(B,m,m.parts)
	for H in m.sp1:
		for A in H.subs:
			if not A.refs or A.rel_ptr not in F:continue
			E=[B for A in A.refs if A in D for B in geometry.part_vertices(D[A])]
			if not E:continue
			I=max(math.sqrt(A.x*A.x+A.y*A.y+A.z*A.z)for A in E);struct.pack_into('<4f',B,A.offset+12,I,_B,_B,_B)
	return bytes(B),G
def _planas(m):return sum(1 for B in m.sp1 for A in B.subs if A.refs and not A.sphere[0])
def _pistas_de(m):
	C={A.offset:A for B in m.sp1 for A in B.subs};B=set()
	for D in m.ex:
		for E in D.refs:
			A=C.get(E)
			if A is not _A and A.rel_ptr:B.add(A.rel_ptr)
	return B
def reparar_pistas(m):
	objetivo=_pistas_de(m);A,H=_strip_tag(m.data);C=0;E=DURACION_REL//(CLAVES_REL-1)
	for B in m.rel:
		if B.offset not in objetivo:continue
		if B.n_keys>=CLAVES_REL:
			if not B.duration:struct.pack_into(_C,A,B.offset+72,DURACION_REL);C+=1
			continue
		pos=B.keys[0].pos if B.keys else(_B,_B,_B);_pad(A);F=len(A)
		for G in range(CLAVES_REL):A.extend(struct.pack('<3fi',float(pos[0]),float(pos[1]),float(pos[2]),G*E)+_G*16)
		struct.pack_into(_M,A,B.offset+64,CLAVES_REL,F,DURACION_REL);C+=1
	for D in m.ex:
		struct.pack_into(_C,A,D.offset+8,CONST_EX)
		if not D.duration:struct.pack_into(_C,A,D.offset+44,DURACION_REL)
	return bytes(A),C
def _flojas(m):
	B=0
	for A in m.rel:
		if A.offset not in _pistas_de(m):continue
		if A.n_keys<CLAVES_REL or not A.duration:B+=1
	return B
def pendientes(m):
	if m is _A or len(m.sp1)<=NODO_FRAGMENTOS:return 0,0,0
	if not m.ex:return 0,0,_planas(m)
	return len(_huerfanos(m)),_flojas(m),_planas(m)
def reparar(m):A,B=purgar(m);C=bma7.parse(A,load_vertices=_D)if B else m;A,D=reparar_pistas(C);A,E=_esferas(A);return A,B,D,E
def remove(m,index,mapd_data=_A):
	D=mapd_data
	if not 0<=index<len(m.ex):raise ValueError(_tr('destructible inexistente'))
	H=m.ex[index];F={A.offset:A for B in m.sp1 for A in B.subs};G=[A for(B,A)in enumerate(H.slots)if A and B%2==1 and A in F];G+=[A for A in H.refs if A in F];claves=[]
	for E in G:
		for K in F[E].refs:
			p=m.part_by_offset(K)
			if p is not _A:claves.append((p.group,p.index))
	A,N=collision.promote_submeshes(m.data,m,index);A=clear_refs(A,G);B=bma7.parse(A);A,O=collision.remove_submeshes(A,B,index);A=collision.renumber_submeshes(A,bma7.parse(A),index);B=bma7.parse(A);C,P=_strip_tag(B.data);_pad(C);L=len(C)
	for(M,I)in enumerate(B.ex):
		if M==index:continue
		C.extend(B.data[I.offset:I.offset+EX])
	struct.pack_into(_E,C,88,len(B.ex)-1,L);A=bytes(C)
	if claves:A=builder.delete(bma7.parse(A),claves)
	A,Q=purgar(bma7.parse(A,load_vertices=_D));J=_A
	if D is not _A and mapd.valid(D):
		for E in mapd.objects(D):
			if E['ex']==index:J=mapd.remove_object(D,E['index']);break
	return A,J
def clear_refs(data,subs):
	A=bytearray(data)
	for B in subs:struct.pack_into(_E,A,B+4,0,0);struct.pack_into('<4f',A,B+12,_B,_B,_B,_B)
	return bytes(A)
def _centro(m,claves):
	A,B,C=[],[],[]
	for(E,F)in claves:
		p=m.groups[E].parts[F]
		for G in p.dl.strips:
			for D in G.vertices:A.append(D.x);B.append(D.y);C.append(D.z)
	if not A:return(_B,_B,_B),_B,_A,_A
	H=(min(A)+max(A))/2.,(min(B)+max(B))/2.,(min(C)+max(C))/2.;return H,max(B),(min(A),min(B),min(C)),(max(A),max(B),max(C))
def create(m,plantilla,claves,mapd_data=_A,trozos=4,colision=_A,reducir=_B,frags=_A,slots=_A):
	I=mapd_data;F=plantilla
	if F is _A:F=-1
	if frags or slots:J=int(frags or 5);A,C=create_blank(m,I,frags=J,slots=tuple(slots or(0,1,2)),claves=[CLAVES_REL]*J)
	else:A,C=clone(m,F,I)
	B=bma7.parse(A);K=B.ex[-1];P=[A for A in K.slots if A]+list(K.refs);A=clear_refs(A,P);B=bma7.parse(A);Q={B.offset:(A.index,B.index)for A in B.sp1 for B in A.subs};destino=Q[[A for A in B.ex[-1].slots if A][0]];A,U=builder.assign_sub(B,claves,destino[0],destino[1]);B=bma7.parse(A);G,base,D,H=_centro(B,claves);R={A.offset:A for A in B.rel};S={A.offset:A for B in B.sp1 for A in B.subs}
	for T in B.ex[-1].refs:
		L=S.get(T);E=R.get(L.rel_ptr)if L is not _A else _A
		if E is _A:continue
		A=destructibles.set_track(A,E,[(G,A.time)for A in E.keys],E.duration)
	if C is not _A:M=mapd.objects(C);C=destructibles.set_trigger(C,M[-1][_H],(G[0],-base+ALTURA_DISPARO,G[2]),M[-1][_N])
	if colision:A=_mete_colision(A,len(m.ex),colision)
	elif D is not _A and H[0]-D[0]<=1500 and H[2]-D[2]<=1500:A=auto_collision(A,len(m.ex),D,H,base)
	if trozos>0:
		B=bma7.parse(A);N={B.offset:(A.index,B.index)for A in B.sp1 for B in A.subs};O=[N[A]for A in B.ex[-1].refs if A in N]
		if O:A=add_fragments(A,O,list(claves),trozos,reducir)
	A,V=purgar(bma7.parse(A,load_vertices=_D));A,W=_esferas(A);return A,C
def _bbox_parte(m,key):A=[(A.x,A.y,A.z)for B in m.groups[key[0]].parts[key[1]].dl.strips for A in B.vertices];B=tuple(min(p[B]for p in A)for B in range(3));C=tuple(max(p[B]for p in A)for B in range(3));return B,C
RATIOS=.45,.58,.4,.62,.36,.55
MAX_TIRA=30
def _lerp(a,b,t):return a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t,int(round(a[3]+(b[3]-a[3])*t)),int(round(a[4]+(b[4]-a[4])*t)),a[5]if t<.5 else b[5]
def _densidad_uv(tris):
	escalas=[]
	for(G,C)in tris:
		for D in range(3):
			A,B=C[D],C[(D+1)%3];E=math.dist(A[:3],B[:3])
			if E<1e-06:continue
			F=math.hypot(B[3]-A[3],B[4]-A[4])
			if F>1e-09:escalas.append(F/E)
	if not escalas:return _B
	escalas.sort();return escalas[len(escalas)//2]
def _tapa(cortes,eje,corte,densidad=_B,entero=_F):
	M=cortes
	if not M:return[]
	B,C=[A for A in range(3)if A!=eje];D={}
	def clave(p):return round(p[B],2),round(p[C],2)
	for(E,F,tex)in M:D.setdefault(clave(E),(E,tex));D.setdefault(clave(F),(F,tex))
	G={}
	for(E,F,a)in M:
		N,O=clave(E),clave(F)
		if N==O:continue
		G.setdefault(N,set()).add(O);G.setdefault(O,set()).add(N)
	P=[];H=set()
	for I in G:
		if I in H:continue
		J=[I];H.add(I);K=I
		while _F:
			Q=[A for A in G.get(K,())if A not in H]
			if not Q:break
			K=Q[0];H.add(K);J.append(K)
		if len(J)<3:continue
		A=[D[A][0]for A in J];tex=D[J[0]][1]
		if densidad>_B:
			V=sum(p[B]for p in A)/len(A);W=sum(p[C]for p in A)/len(A);X=sum(p[3]for p in A)/len(A);Y=sum(p[4]for p in A)/len(A);R=[]
			for p in A:S=X+(p[B]-V)*densidad;T=Y+(p[C]-W)*densidad;R.append(p[:3]+((int(round(S)),int(round(T)))if entero else(S,T))+p[5:])
			A=R
		Z=sum(A[D][B]*A[(D+1)%len(A)][C]-A[(D+1)%len(A)][B]*A[D][C]for D in range(len(A)))
		for U in range(1,len(A)-1):L=A[0],A[U],A[U+1];P.append((tex,L if Z>=0 else(L[0],L[2],L[1])))
	return P
def _cortar(tris,eje,corte,lerp=_A,tapar=_F,densidad=_A,entero=_F):
	N=corte;J=lerp;J=J or _lerp
	if densidad is _A:densidad=_densidad_uv(tris)
	D,E=[],[];O=[]
	for(tex,A)in tris:
		F=[A[B][eje]-N for B in range(3)]
		if all(A<=_B for A in F):D.append((tex,A));continue
		if all(A>=_B for A in F):E.append((tex,A));continue
		K,pos,G=[],[],[]
		for C in range(3):
			P=(C+1)%3;B,L=F[C],F[P]
			if B<=_B:K.append(A[C])
			if B>=_B:pos.append(A[C])
			if B<_B<L or L<_B<B:M=J(A[C],A[P],B/(B-L));K.append(M);pos.append(M);G.append(M)
		if len(G)==2:O.append((G[0],G[1],tex))
		for(H,destino)in((K,D),(pos,E)):
			for Q in range(1,len(H)-1):destino.append((tex,(H[0],H[Q],H[Q+1])))
	if tapar:
		for(tex,I)in _tapa(O,eje,N,densidad,entero):D.append((tex,I));E.append((tex,(I[0],I[2],I[1])))
	return D,E
def _partir(tris,k,lerp=_A,entero=_F):
	densidad=_densidad_uv(tris);trozos=[list(tris)];G=0
	while len(trozos)<k:
		trozos.sort(key=len,reverse=_F);A=trozos[0]
		if len(A)<2:break
		D=[min(p[B]for(C,A)in A for p in A)for B in range(3)];H=[max(p[B]for(C,A)in A for p in A)for B in range(3)];B=max(range(3),key=lambda i:H[i]-D[i]);I=D[B]+(H[B]-D[B])*RATIOS[G%len(RATIOS)];G+=1;E,F=_cortar(A,B,I,lerp,densidad=densidad,entero=entero)
		if not E or not F:C=sorted(A,key=lambda t:sum(p[B]for p in t[1]));E,F=C[:len(C)//2],C[len(C)//2:]
		trozos[0:1]=[E,F]
	return[A for A in trozos if A]
def _tiras(tris):
	G,H=[],{}
	def M(v):
		if v not in H:H[v]=len(G);G.append(v)
		return H[v]
	B=[tuple(M(p)for p in A)for A in tris];I={}
	for(N,(C,D,E))in enumerate(B):
		for O in((C,D),(D,E),(E,C)):I.setdefault(frozenset(O),[]).append(N)
	F=[_D]*len(B)
	def P(t):return t,(t[1],t[2],t[0]),(t[2],t[0],t[1])
	def Q(p,q,par):
		for A in I.get(frozenset((p,q)),()):
			if F[A]:continue
			C=next((A for A in B[A]if A!=p and A!=q),_A)
			if C is _A:continue
			if((p,C,q)if par else(p,q,C))in P(B[A]):return A,C
		return _A,_A
	J=[]
	for(K,(C,D,E))in enumerate(B):
		if F[K]:continue
		F[K]=_F;A=[C,E,D]
		while len(A)<MAX_TIRA:
			R=len(A)-2;L,S=Q(A[-2],A[-1],R%2==0)
			if L is _A:break
			F[L]=_F;A.append(S)
		J.append(A)
	return G,J
def _crudo(v,cen):A=cen;B=max(-32768,min(32767,int(round((v[0]-A[0])*2.))));C=max(-32768,min(32767,int(round((v[1]-A[1])*4.))));D=max(-32768,min(32767,int(round((v[2]-A[2])*2.))));return v[3],v[4],v[5],B,C,D
def _reducir_malla(tris,objetivo):
	if objetivo>=len(tris)or objetivo<4:return tris
	G,D,H,I,J={},[],[],[],[]
	for(tex,K)in tris:
		L=[]
		for E in K:
			A=round(E[0],3),round(E[1],3),round(E[2],3);B=G.get(A)
			if B is _A:B=len(D);G[A]=B;D.append(A)
			L.append(B)
		H.append(tuple(L));I.append(K);J.append(tex)
	pos,N,O=collision.decimar(D,H,objetivo=objetivo,detalle=_F);M=[]
	for(A,C)in N:
		if len(set(C))<3:continue
		F=I[A];M.append((J[A],tuple((pos[C[A]][0],pos[C[A]][1],pos[C[A]][2],F[A][3],F[A][4],F[A][5])for A in range(3))))
	return M or tris
def add_fragments(datos,subs_frag,claves,trozos,reducir=_B):
	B=subs_frag;A=datos;m=bma7.parse(A);tris=[];G={}
	for key in claves:
		H=m.groups[key[0]].parts[key[1]];G.setdefault(H.tex_index,key)
		for C in H.dl.strips:
			for(O,P,Q)in C.triangles():I=tuple((A.x,A.y,A.z,A.raw_uv[0],A.raw_uv[1],A.raw_color)for A in(C.vertices[O],C.vertices[P],C.vertices[Q]));tris.append((H.tex_index,I))
	if not tris:return A
	if reducir>_B:tris=_reducir_malla(tris,int(len(tris)*(_I-min(.9,reducir))))
	R=max(1,min(int(trozos),len(B),len(tris)));S=_partir(tris,R)[:len(B)];T=next((A for A in range(len(m.groups))if builder.node_for(m,A)==NODO_FRAGMENTOS),claves[0][0]);K=builder.plan_from(m);L=[]
	for(D,J)in enumerate(S):
		U=[min(p[A]for(C,B)in J for p in B)for A in range(3)];V=[max(p[A]for(C,B)in J for p in B)for A in range(3)];E=tuple((U[A]+V[A])/2. for A in range(3));L.append(E);M={}
		for(tex,I)in J:M.setdefault(tex,[]).append(I)
		for(tex,W)in sorted(M.items()):X,Y=_tiras(W);Z=[_crudo(A,E)for A in X];a=[[Z[A]for A in A]for A in Y];b=m.groups[G[tex][0]].parts[G[tex][1]];K[T].append({'src':b,'dl':displaylist.write_dl(a),_P:tex,'node':B[D][0],'sub':B[D],'orden':_A,'nuevo':_F})
	A=builder.build(m,K);m=bma7.parse(A,load_vertices=_D);N={(A.index,B.index):B for A in m.sp1 for B in A.subs};rel={A.offset:A for A in m.rel}
	for(D,E)in enumerate(L):
		F=rel.get(N[B[D]].rel_ptr)
		if F is not _A:A=destructibles.set_track(A,F,[(E,A.time)for A in F.keys],F.duration);m=bma7.parse(A,load_vertices=_D);rel={A.offset:A for A in m.rel};N={(A.index,B.index):B for A in m.sp1 for B in A.subs}
	return A
def _caja(lo,hi):A,B,C=lo;D,E,F=hi;G=[(A,B,C),(D,B,C),(D,B,F),(A,B,F),(A,E,C),(D,E,C),(D,E,F),(A,E,F)];H=[(0,1,2),(0,2,3),(4,6,5),(4,7,6),(0,4,5),(0,5,1),(1,5,6),(1,6,2),(2,6,7),(2,7,3),(3,7,4),(3,4,0)];return[(G[A],G[B],G[C])for(A,B,C)in H]
def auto_collision(datos,ex,lo,hi,base):
	A=datos
	for(N,C,D)in((0,lo,hi),(1,(lo[0],base-8.,lo[2]),(hi[0],base,hi[2]))):
		E=bma7.parse(A,load_vertices=_D)
		for O in collision.zones_for_box(E,lo,hi):
			E=bma7.parse(A,load_vertices=_D);F=E.sp2[O];J,P,K=F.center[:3];B=float(F.extent[0]);G=max(C[0],J-B),C[1],max(C[2],K-B);H=min(D[0],J+B),D[1],min(D[2],K+B)
			if H[0]-G[0]<_I or H[2]-G[2]<_I:continue
			L,I=collision.weld(_caja(G,H));I,M=collision.filter_faces(L,I,_A,orient=_D);flags=[collision.flag_for(2,A,_F)for A in M];A=collision.write_submesh(A,F,ex,N,L,I,M,flags)
	return A
