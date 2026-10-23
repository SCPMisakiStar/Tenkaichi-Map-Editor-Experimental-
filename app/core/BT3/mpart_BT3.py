_K='ese grupo guarda los trozos de los destructibles: elige otro grupo'
_J='ese grupo no existe en el mapa'
_I='refs0'
_H='colors'
_G='height'
_F='width'
_E=False
_D='tex'
_C='refs'
_B='partes'
_A=None
from.import bma3_BT3 as bma3,compactor3_BT3 as compactor3,ctex_BT3 as ctex,destruct_BT3 as destruct3,vif_BT3 as vif
from..import geometry
from..idioma import t as _tr
def _mejor_sub(m,nodo,parte):
	C=geometry.sphere_of([parte])
	if C is _A or not m.sp1[nodo].subs:return 0
	F,G,H,I=C;D,B=0,_A
	for A in m.sp1[nodo].subs:
		J=((A.sphere[1]-G)**2+(A.sphere[2]-H)**2+(A.sphere[3]-I)**2)**.5;E=max(.0,J+F-A.sphere[0])
		if B is _A or E<B:D,B=A.index,E
	return D
def info_textura(m,index):A=m.textures[index];return{_F:A.width,_G:A.height,_H:A.n_colors}
def buffers(m,index):return ctex.raw_buffers(m.data,m.textures[index])
def same_texture(m,info,pix,clut):
	B=info
	for A in m.textures:
		if(A.width,A.height,A.n_colors)!=(int(B[_F]),int(B[_G]),int(B[_H])):continue
		p,C=ctex.raw_buffers(m.data,A)
		if p==pix and C==clut:return A.index
def merge_textures(m,texturas):
	J='clut_bytes';I='pix_bytes';mapa={};B=[]
	for(C,A)in enumerate(texturas):
		E=same_texture(m,A,A[I],A[J])
		if E is _A:B.append((C,A))
		else:mapa[C]=E
	if not B:return m.data,mapa,0
	D=ctex.tabla(m.data,m.textures)
	for(C,A)in B:F,G,H=int(A[_F]),int(A[_G]),int(A[_H]);K,L=ctex.bloques_de(F,G,H,A[I],A[J]);mapa[C]=len(D);D.append({'w':F,'h':G,'colores':H,'pix':K,'clut':L})
	M=compactor3.compact(m,tex=D);return M,mapa,len(B)
def add_parts(m,entradas,destino):
	K='nuevo_off'
	if not 0<=destino<len(m.groups):raise ValueError(_tr(_J))
	if destruct3.nodo_escenario(destino)==destruct3.NODO_FRAGMENTOS:raise ValueError(_tr(_K))
	F=destruct3.plan_grupos(m)
	for G in entradas:destruct3.anadir(F,destino,int(G[_D]),G['dl'],flags=int(G.get('flags',0)))
	B,mapa=destruct3.escribir_grupos(m,F);J=[p[K]for A in F for B in A for p in B[_B]if p.get(K)is not _A];C=destruct3.plano(m)
	for A in C:
		for D in A:D[_C]=[mapa[A]for A in D[_C]if A in mapa];D[_I]=frozenset(D[_C])
	H=bma3.parse(B);A=destruct3.nodo_escenario(destino)
	for E in J:
		p=H.part_by_offset(E)
		if p is _A or not C[A]:continue
		C[A][_mejor_sub(H,A,p)][_C].append(E)
	B=destruct3.escribir(H,C);L=bma3.parse(B,load_vertices=_E);claves=[]
	for E in J:
		I=L.part_by_offset(E)
		if I is not _A:claves.append((I.group,I.index))
	return B,claves
def delete(m,claves):
	A=set()
	for(F,I)in claves:
		if 0<=F<len(m.groups)and 0<=I<len(m.groups[F].parts):A.add(m.groups[F].parts[I].record_off)
	if not A:return m.data,{}
	for J in m.sp1:
		if J.index not in(destruct3.NODO_ESTADOS,destruct3.NODO_FRAGMENTOS):continue
		for B in J.subs:
			if A&set(B.refs):raise ValueError(_tr('hay partes de un destructible en la selección: elimina antes el destructible'))
	C={A.record_off:(A.group,A.index)for A in m.parts};D=destruct3.plan_grupos(m)
	for O in D:
		for K in O:K[_B]=[p for p in K[_B]if p['off']not in A]
	D=[[A for A in A if A[_B]]for A in D];E,mapa=destruct3.escribir_grupos(m,D);L=destruct3.plano(m)
	for P in L:
		for B in P:base=[B for B in B[_C]if B in mapa or B in A];B[_I]=frozenset(mapa.get(A,A)for A in base);B[_C]=[mapa[A]for A in base if A in mapa]
	Q=bma3.parse(E);E=destruct3.escribir(Q,L);R=bma3.parse(E,load_vertices=_E);G={}
	for(M,S)in mapa.items():
		H=R.part_by_offset(S)
		if H is not _A and M in C:G[C[M]]=H.group,H.index
	for N in A:
		if N in C:G[C[N]]=_A
	return E,G
def reparent(m,claves,destino):
	if not 0<=destino<len(m.groups):raise ValueError(_tr(_J))
	if destruct3.nodo_escenario(destino)==destruct3.NODO_FRAGMENTOS:raise ValueError(_tr(_K))
	B=set()
	for(F,M)in claves:
		if not(0<=F<len(m.groups)and 0<=M<len(m.groups[F].parts)):continue
		if F!=destino:B.add(m.groups[F].parts[M].record_off)
	if not B:return m.data,[],{}
	for N in m.sp1:
		if N.index not in(destruct3.NODO_ESTADOS,destruct3.NODO_FRAGMENTOS):continue
		for A in N.subs:
			if B&set(A.refs):raise ValueError(_tr('hay partes de un destructible en la selección: sácalas del destructible antes de moverlas'))
	D={A.record_off:(A.group,A.index)for A in m.parts};C=destruct3.plan_grupos(m);O=[]
	for T in C:
		for J in T:
			P=[]
			for p in J[_B]:
				if p['off']in B:O.append((J[_D],p))
				else:P.append(p)
			J[_B]=P
	for(tex,p)in O:
		for A in C[destino]:
			if A[_D]==tex:A[_B].append(p);break
		else:C[destino].append({_D:tex,_B:[p]})
	C=[[A for A in A if A[_B]]for A in C];G,mapa=destruct3.escribir_grupos(m,C);Q={mapa[A]for A in B if A in mapa};H=destruct3.plano(m)
	for E in H:
		for A in E:base=[mapa[A]for A in A[_C]if A in mapa];A[_I]=frozenset(base);A[_C]=[A for A in base if A not in Q]
	K=bma3.parse(G);E=destruct3.nodo_escenario(destino)
	for R in sorted(Q):
		p=K.part_by_offset(R)
		if p is _A or not H[E]:continue
		H[E][_mejor_sub(K,E,p)][_C].append(R)
	G=destruct3.escribir(K,H);U=bma3.parse(G,load_vertices=_E);I={}
	for(S,V)in mapa.items():
		L=U.part_by_offset(V)
		if L is not _A and S in D:I[D[S]]=L.group,L.index
	W=[I[D[A]]for A in sorted(B)if A in D and D[A]in I];return G,W,I
def paquete_con_alfa(paquete):
	for p in paquete.get('parts',[]):
		crudo=p.get('dl_bytes')
		if not crudo:continue
		A=vif.parse(crudo,0,len(crudo),True)
		for B in A.strips:
			for C in B.vertices:
				if abs(C.raw_color[3]-vif.ALPHA_FULL)>.5:return True
	return _E
