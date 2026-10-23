_a='no hay partes seleccionadas'
_Z='esf_fija'
_Y='nuevo_off'
_X='destino'
_W='size'
_V='flags'
_U='<4f'
_T='geo'
_S='crudo'
_R=True
_Q='esf'
_P='offset'
_O='paquete'
_N='tex'
_M='slots'
_L='<2I'
_K='<2i'
_J=b'\x00'
_I='kind'
_H='partes'
_G='off'
_F=False
_E='<I'
_D='rel'
_C=.0
_B='refs'
_A=None
import struct
from..import geometry,destructibles,mapd
from.import collision_BT3 as colision3
from..idioma import t as _tr
from.import bma3_BT3 as bma3
from.bma3_BT3 import FLAG_REL
NODO_DE_GRUPO={0:0,1:1,2:2,4:5,5:6,6:8}
NODO_ESTADOS=7
NODO_FRAGMENTOS=8
ALIGN=32
def nodo_escenario(grupo):return NODO_DE_GRUPO.get(grupo,2)
def _sub_de_parte(m,record_off):
	for A in m.sp1:
		for B in A.subs:
			if record_off in B.refs:return A.index,B.index
def _mas_cercano(m,nodo,parte):
	A=geometry.sphere_of([parte])
	if A is _A or not m.sp1[nodo].subs:return 0
	E,F,G=A[1],A[2],A[3];C,dist=0,_A
	for B in m.sp1[nodo].subs:
		D=(B.sphere[1]-E)**2+(B.sphere[2]-F)**2+(B.sphere[3]-G)**2
		if dist is _A or D<dist:C,dist=B.index,D
	return C
def plano(m):return[[{_G:A.offset,_I:A.kind,_D:A.rel_ptr,_B:list(A.refs),'refs0':frozenset(A.refs),_Q:tuple(A.sphere)}for A in A.subs]for A in m.sp1]
def _posiciones(plan):return{A[_G]:(B,D)for(B,C)in enumerate(plan)for(D,A)in enumerate(C)if A[_G]is not _A}
def mover(m,plan,claves,nodo,sub_index):
	F=sub_index;D=nodo;A=plan;destino=set()
	for(C,E)in claves:p=m.groups[C].parts[E];destino.add(p.record_off)
	for I in A:
		for G in I:G[_B]=[A for A in G[_B]if A not in destino]
	for(C,E)in claves:
		p=m.groups[C].parts[E];B=D if D is not _A else nodo_escenario(C);H=F if D is not _A and F is not _A else _mas_cercano(m,B,p)
		if not A[B]:A[B].append({_G:_A,_I:1,_D:0,_B:[]});H=0
		A[B][min(H,len(A[B])-1)][_B].append(p.record_off)
	return A
PROF_OCTREE=5
def _ruta_octree(raiz,esf,prof_max=PROF_OCTREE,cenir=_R):
	B,G,H,I=esf;D,E,F,J=raiz;K=[]
	for O in range(prof_max):
		A=J*.5;C=(1 if G>D else 0)|(2 if H<E else 0)|(4 if I<F else 0);L=D+(A if C&1 else-A);M=E+(-A if C&2 else A);N=F+(-A if C&4 else A)
		if cenir:
			if abs(G-L)+B>A or abs(H-M)+B>A or abs(I-N)+B>A:break
		elif B>A:break
		D,E,F,J=L,M,N,A;K.append(C)
	return tuple(K)
def construir_octree(datos,raiz,esferas,prof_max=PROF_OCTREE,cenir=_R):
	M='half';K=raiz;J='centro';I='hijos';F={():{I:{},_B:[],J:tuple(K[:3]),M:float(K[3])}}
	def N(ruta):
		B=ruta;C=F.get(B)
		if C is not _A:return C
		E=N(B[:-1]);A=E[M]*.5;D=B[-1];G,H,K=E[J];C={I:{},_B:[],J:(G+(A if D&1 else-A),H+(-A if D&2 else A),K+(-A if D&4 else A)),M:A};F[B]=C;E[I][D]=B;return C
	for(S,T)in esferas:N(_ruta_octree(K,T,prof_max,cenir))[_B].append(S)
	G=set()
	for(C,A)in F.items():
		if not A[_B]:continue
		for L in range(len(C)+1):G.add(C[:L])
	if not G:G.add(())
	H=sorted(G,key=lambda r:(len(r),r));B=bytearray(datos)
	while len(B)%ALIGN:B.append(0)
	base=len(B);pos={B:base+64*A for(A,B)in enumerate(H)};D=bytearray(64*len(H));O=bytearray();P=base+64*len(H)
	for(L,C)in enumerate(H):
		A=F[C];E=64*L;struct.pack_into(_E,D,E,pos[C[:-1]]>>2 if C else 0)
		for Q in range(8):R=A[I].get(Q);struct.pack_into(_E,D,E+4+4*Q,pos[R]>>2 if R in pos else 0)
		struct.pack_into('<3f',D,E+40,*A[J]);struct.pack_into(_E,D,E+52,len(C));struct.pack_into(_L,D,E+56,len(A[_B]),P>>2 if A[_B]else 0)
		if A[_B]:O+=struct.pack('<%dI'%len(A[_B]),*[A>>2 for A in A[_B]]);P+=4*len(A[_B])
	B.extend(D);B.extend(O)
	while len(B)%ALIGN:B.append(0)
	struct.pack_into(_E,B,80,base>>2);return bytes(B)
def escribir(m,plan,ex_plan=_A,octree=_F,prof_octree=PROF_OCTREE,centrar=_F,cenir=_R):
	I=plan;A=bytearray(m.data);J={p.record_off:p for p in m.parts};base=(len(A)+ALIGN-1)//ALIGN*ALIGN;A.extend(_J*(base-len(A)));Z=sum(len(A)for A in I);F=base;R=F+8*len(I);U=R+32*Z;V=U;P={};G=bytearray(U-F);W=bytearray();S=0
	for(K,H)in enumerate(I):
		struct.pack_into(_L,G,8*K,len(H),R+32*S>>2 if H else 0)
		for(M,B)in enumerate(H):
			L=R+32*S;P[K,M]=L;refs=B[_B];struct.pack_into('<2H',G,L-F,len(refs),B[_I]);struct.pack_into(_E,G,L-F+4,V>>2 if refs else 0);struct.pack_into(_E,G,L-F+8,B[_D]>>2);C=B.get(_Z)
			if C is _A and frozenset(refs)==B.get('refs0'):C=B.get(_Q)
			if C is _A:C=geometry.sphere_of([J[A]for A in refs if A in J])
			if C is _A:C=B.get(_Q)
			struct.pack_into(_U,G,L-F+12,*(C if C else(_C,_C,_C,_C)));struct.pack_into('<f',G,L-F+28,1.)
			if refs:W+=struct.pack(f"<{len(refs)}I",*[A>>2 for A in refs]);V+=4*len(refs)
			S+=1
	A.extend(G);A.extend(W)
	while len(A)%ALIGN:A+=_J
	N={}
	for(K,H)in enumerate(I):
		for(M,B)in enumerate(H):
			if B.get(_G)is not _A:N[B[_G]]=P.get((K,M),0)
	struct.pack_into(_E,A,36,F>>2)
	if ex_plan is _A:
		for Q in m.ex:
			for(O,D)in enumerate(Q.slots):
				if D>0:struct.pack_into(_E,A,Q.offset+12+4*O,N.get(D,0)>>2)
			for(O,D)in enumerate(Q.refs):
				if D>0:struct.pack_into(_E,A,Q.off_refs+4*O,N.get(D,0)>>2)
	else:A=bytearray(_tabla_ex(A,ex_plan,P))
	if octree:
		T=m.sp3[0].floats if m.sp3 else(_C,_C,_C,m.header.global_float*.5)
		if centrar:
			E=[geometry.sphere_of([J[A]for A in A[_B]if A in J])for B in I for A in B if A[_B]];E=[A for A in E if A]
			if E:a=(min(A[1]-A[0]for A in E)+max(A[1]+A[0]for A in E))*.5;b=(min(A[2]-A[0]for A in E)+max(A[2]+A[0]for A in E))*.5;c=(min(A[3]-A[0]for A in E)+max(A[3]+A[0]for A in E))*.5;T=a,b,c,T[3]
		X=[]
		for(K,H)in enumerate(I):
			for(M,B)in enumerate(H):
				if not B[_B]:continue
				C=geometry.sphere_of([J[A]for A in B[_B]if A in J])
				if C is _A:C=B.get(_Q)or(_C,_C,_C,_C)
				X.append((P[K,M],C))
		return construir_octree(bytes(A),T,X,prof_octree,cenir)
	for Y in m.sp3:
		for(O,D)in enumerate(Y.refs):
			if D>0 and D in N:struct.pack_into(_E,A,Y.off_refs+4*O,N[D]>>2)
	return bytes(A)
def _tabla_ex(d,ex_plan,nuevos):
	D=nuevos;d=bytearray(d)
	while len(d)%ALIGN:d.append(0)
	E=[]
	for A in ex_plan:
		E.append(len(d))
		for G in A[_B]:d.extend(struct.pack(_E,D.get(G,0)>>2))
	while len(d)%ALIGN:d.append(0)
	H=len(d)
	for(I,A)in enumerate(ex_plan):
		B=bytearray(A[_S][:80].ljust(80,_J))
		for C in range(6):F=A[_M][C]if C<len(A[_M])else _A;struct.pack_into(_E,B,12+4*C,D.get(F,0)>>2 if F else 0)
		struct.pack_into(_L,B,36,len(A[_B]),E[I]>>2 if A[_B]else 0);d.extend(B)
	while len(d)%ALIGN:d.append(0)
	struct.pack_into(_K,d,68,len(ex_plan),H>>2);return bytes(d)
def set_membership(m,claves,nodo,sub_index):
	if not claves:raise ValueError(_tr(_a))
	A=mover(m,plano(m),claves,nodo,sub_index)
	if any(not A[_B]for B in A for A in B if A[_I]==0):0
	return escribir(m,A),len(claves)
def _ex_plan(m,plan,saltar=_A,extra=_A):
	pos=_posiciones(plan);B=[]
	for A in m.ex:
		if saltar is not _A and A.index==saltar:continue
		B.append({_S:m.data[A.offset:A.offset+80],_M:[pos.get(A)if A>0 else _A for A in A.slots],_B:[pos[A]for A in A.refs if A in pos]})
	if extra is not _A:B.append(extra)
	return B
def remove(m,index,mapd_data=_A):
	if not 0<=index<len(m.ex):raise ValueError(_tr('destructible inexistente'))
	H=m.ex[index];D={A.offset:A for B in m.sp1 for A in B.subs};estados=[A for A in H.slots if A>0 and A in D];frags=[A for A in H.refs if A in D];M=estados[0]if estados else _A;E,I=set(),[]
	for B in estados:
		if B==M:I+=list(D[B].refs)
		else:E|=set(D[B].refs)
	for B in frags:E|=set(D[B].refs)
	J=plan_grupos(m)
	for N in J:
		for K in N:K[_H]=[p for p in K[_H]if p[_G]not in E]
	A,mapa=escribir_grupos(m,J);C=plano(m)
	for O in C:
		for L in O:L[_B]=[mapa[A]for A in L[_B]if A in mapa]
	for B in I:
		p=m.part_by_offset(B)
		if p is _A or mapa.get(B)is _A:continue
		F=nodo_escenario(p.group)
		if C[F]:C[F][_mas_cercano(m,F,p)][_B].append(mapa[B])
	for B in frags:
		pos=_posiciones(C).get(B)
		if pos:C[pos[0]][pos[1]][_B]=[]
	P=set(estados);C=[[A for A in A if A[_G]not in P]for A in C];ex_plan=_ex_plan(m,C,saltar=index);Q=bma3.parse(A,load_vertices=_F);A=escribir(Q,C,ex_plan);G=bma3.parse(A,load_vertices=_F);A,R=colision3.promote_submeshes(A,G,index);G=bma3.parse(A,load_vertices=_F);A,S=colision3.remove_submeshes(A,G,index);A=colision3.renumber_submeshes(A,bma3.parse(A,load_vertices=_F),index);return A,_mapd_sin(mapd_data,index)
def _mapd_sin(mapd_data,index):
	A=mapd_data
	if A is _A or not mapd.valid(A):return
	for B in mapd.objects(A):
		if B['ex']==index:return mapd.remove_object(A,B['index'])
def check(m):
	A=[]
	if len(m.sp1)!=len(m.groups)+2:A.append(_tr('el mapa tiene {0} nodos y {1} grupos').format(len(m.sp1),len(m.groups)))
	B=[p for p in m.parts if _sub_de_parte(m,p.record_off)is _A]
	if B:A.append(_tr('{0} partes no cuelgan de ningún sub-objeto').format(len(B)))
	return A
ALIGN_GEO=64
def plan_grupos(m):return[[{_N:A.tex_index,_H:[{_G:p.record_off,_V:p.flags,_T:p.dl_off,_W:p.dl_size,_D:p.rel_ptr,_O:_A}for p in A.parts]}for A in A.subgroups]for A in m.groups]
def anadir(plan,grupo,tex,paquete,rel=0,flags=FLAG_REL,destino=_A):
	A=grupo;B={_G:_A,_V:flags,_T:0,_W:0,_D:rel,_O:paquete,_X:destino}
	for C in plan[A]:
		if C[_N]==tex:C[_H].append(B);return
	plan[A].append({_N:tex,_H:[B]})
def escribir_grupos(m,plan):
	L='<2HI';E=plan;A=bytearray(m.data)
	def F(a):
		while len(A)%a:A.append(0)
	for B in E:
		for C in B:
			for p in C[_H]:
				if p[_O]is _A:continue
				F(ALIGN_GEO);p[_T]=len(A);p[_W]=len(p[_O]);A.extend(p[_O])
	I=sum(len(B[_H])for A in E for B in A);F(ALIGN);G={};mapa={};J=0
	for(D,B)in enumerate(E):
		for(H,C)in enumerate(B):
			G[D,H]=len(A)
			for p in C[_H]:
				if p[_G]is not _A:mapa[p[_G]]=len(A)
				else:p[_Y]=len(A)
				A.extend(struct.pack(_E,J&16777215|p[_V]<<24));A.extend(struct.pack('<3I',0,p[_T]>>2,p[_D]>>2));J+=1
	F(ALIGN);K={}
	for(D,B)in enumerate(E):
		K[D]=len(A)
		for(H,C)in enumerate(B):A.extend(struct.pack(L,C[_N],len(C[_H]),G[D,H]>>2));A.extend(struct.pack(_L,0,C[_N]))
	F(ALIGN);M=len(A)
	for(D,B)in enumerate(E):A.extend(struct.pack(L,D,len(B),K[D]>>2))
	F(ALIGN);N=len(A);A.extend(_J*((I+15)//16*16));F(ALIGN);struct.pack_into(_K,A,24,len(E),M>>2);struct.pack_into(_K,A,40,I,N>>2);O=G[max(G)]>>2&4294967040|128
	for(D,B)in enumerate(E):
		for(H,C)in enumerate(B):
			for P in range(len(C[_H])):struct.pack_into(_E,A,G[D,H]+16*P+4,O)
	return bytes(A),mapa
def reenganchar(m,mapa,nuevas=_A):
	A=plano(m)
	for E in A:
		for C in E:C[_B]=[mapa.get(A,A)for A in C[_B]]
	for(F,(B,D))in(nuevas or{}).items():
		if 0<=B<len(A)and 0<=D<len(A[B]):A[B][D][_B].append(F)
	return A
REL=80
def escribir_rel(datos,m,extras):
	C=extras;A=bytearray(datos)
	while len(A)%ALIGN:A.append(0)
	E=len(A);mapa,D={},[]
	for B in m.rel:mapa[B.offset]=len(A);A.extend(m.data[B.offset:B.offset+REL])
	for B in C:D.append(len(A));A.extend(m.data[B.offset:B.offset+REL])
	for B in C:
		if not B.n_keys:continue
		while len(A)%ALIGN:A.append(0)
		F=len(A);A.extend(m.data[B.off_keys:B.off_keys+32*B.n_keys]);struct.pack_into(_E,A,D[C.index(B)]+68,F>>2)
	while len(A)%ALIGN:A.append(0)
	struct.pack_into(_K,A,48,len(m.rel)+len(C),E>>2);return bytes(A),mapa,D
KEY_FIN=2010100851
def escribir_rel_vacias(datos,m,n,claves=_A):
	A=bytearray(datos)
	while len(A)%ALIGN:A.append(0)
	G=len(A);mapa,E={},[]
	for D in m.rel:mapa[D.offset]=len(A);A.extend(m.data[D.offset:D.offset+REL])
	base=len(A);A.extend(_J*(REL*n))
	while len(A)%ALIGN:A.append(0)
	B=[max(1,int(A))for A in claves or[]][:n];B+=[1]*(n-len(B))
	for C in range(n):
		F=base+REL*C;E.append(F);H=len(A)
		for I in range(B[C]):A.extend(struct.pack('<3fi',_C,_C,_C,0)+struct.pack('<3f',-_C,-_C,_C)+struct.pack(_E,KEY_FIN if I==B[C]-1 else 0))
		struct.pack_into('<4i',A,F+64,B[C],H>>2,0,0)
	while len(A)%ALIGN:A.append(0)
	struct.pack_into(_K,A,48,len(m.rel)+n,G>>2);return bytes(A),mapa,E
EX_CONST=10
BLOQUE_MAPD=struct.pack('<2I2i',10,536871236,-1,-1)+_J*16+struct.pack(_U,_C,_C,_C,1e1)+_J*16
def _mapd_nuevo(mapd_data,nuevo_ex):
	A=mapd_data
	if A is _A or not mapd.valid(A):return
	B=mapd.objects(A)
	if B:C=A[B[0][_P]:B[0][_P]+64]
	else:
		C=BLOQUE_MAPD
		if mapd.header(A)['objects_offset']<=0:D=bytearray(A);struct.pack_into(_K,D,8,0,176);A=bytes(D)
	return mapd.add_object(A,C,nuevo_ex)
def crear_vacio(m,mapd_data=_A,frags=4,slots=_A,kinds=_A,claves=_A):
	G=max(0,int(frags));E=[int(A)for A in slots or[0,1]if 0<=int(A)<6]or[0,1];F=[int(A)for A in kinds or[]][:len(E)];F+=[1 if A==0 else 0 for A in E[len(F):]];C,H,K=escribir_rel_vacias(m.data,m,G,claves);I=plan_grupos(m)
	for L in I:
		for M in L:
			for p in M[_H]:p[_D]=H.get(p[_D],p[_D])if p[_D]else 0
	C,mapa=escribir_grupos(_con_datos(m,C),I);A=plano(m)
	for N in A:
		for B in N:B[_B]=[mapa[A]for A in B[_B]if A in mapa];B[_D]=H.get(B[_D],B[_D])if B[_D]else 0
	O=len(A[NODO_ESTADOS]);J=[_A]*6
	for(D,P)in enumerate(E):A[NODO_ESTADOS].append({_G:_A,_I:F[D],_D:0,_B:[]});J[P]=NODO_ESTADOS,O+D
	refs=[]
	for D in range(G):A[NODO_FRAGMENTOS].append({_G:_A,_I:1,_D:K[D],_B:[]});refs.append((NODO_FRAGMENTOS,len(A[NODO_FRAGMENTOS])-1))
	crudo=bytearray(80);struct.pack_into('<i',crudo,8,EX_CONST);extra={_S:bytes(crudo),_M:J,_B:refs};ex_plan=_ex_plan(m,A,extra=extra);Q=bma3.parse(C,load_vertices=_F);C=escribir(Q,A,ex_plan);return C,_mapd_nuevo(mapd_data,len(m.ex))
def clone(m,index,mapd_data=_A,limite=_A):
	F=mapd_data
	if index is _A or not 0<=index<len(m.ex):return crear_vacio(m,F,limite if limite is not _A else 4)
	C=m.ex[index];D={A.offset:A for B in m.sp1 for A in B.subs};G={A.offset:A for A in m.rel};estados=[D[A]for A in C.slots if A>0 and A in D];frags=[D[A]for A in C.refs if A in D]
	if limite is not _A:frags=frags[:max(0,int(limite))]
	O=[G[A.rel_ptr]for A in frags if A.rel_ptr in G];E,H,I=escribir_rel(m.data,m,O);J=plan_grupos(m)
	for P in J:
		for Q in P:
			for p in Q[_H]:p[_D]=H.get(p[_D],p[_D])if p[_D]else 0
	E,mapa=escribir_grupos(_con_datos(m,E),J);B=plano(m)
	for R in B:
		for A in R:A[_B]=[mapa[A]for A in A[_B]if A in mapa];A[_D]=H.get(A[_D],A[_D])if A[_D]else 0
	K=[]
	for A in estados:B[NODO_ESTADOS].append({_G:_A,_I:A.kind,_D:0,_B:[]});K.append((NODO_ESTADOS,len(B[NODO_ESTADOS])-1))
	refs=[]
	for(L,A)in enumerate(frags):B[NODO_FRAGMENTOS].append({_G:_A,_I:A.kind,_D:I[L]if L<len(I)else 0,_B:[]});refs.append((NODO_FRAGMENTOS,len(B[NODO_FRAGMENTOS])-1))
	S=[A for A in C.slots];slots=[];M=0
	for N in S:
		if N>0 and N in D:slots.append(K[M]);M+=1
		else:slots.append(_A)
	extra={_S:m.data[C.offset:C.offset+80],_M:slots,_B:refs};ex_plan=_ex_plan(m,B,extra=extra);T=bma3.parse(E,load_vertices=_F);E=escribir(T,B,ex_plan);return E,_mapd_copia(F,index,len(m.ex))
def _con_datos(m,datos):m.data=datos;return m
def _mapd_copia(mapd_data,fuente,nuevo_ex):
	A=mapd_data
	if A is _A or not mapd.valid(A):return
	B=mapd.objects(A);base=next((A for A in B if A['ex']==fuente),B[0]if B else _A)
	if base is _A:return
	C=A[base[_P]:base[_P]+64];return mapd.add_object(A,C,nuevo_ex)
ALTURA_DISPARO=3e1
def _centro(m,claves):
	A=[(A.x,A.y,A.z)for(B,C)in claves for D in m.groups[B].parts[C].dl.strips for A in D.vertices]
	if not A:return(_C,_C,_C),_C,_A,_A
	C=tuple(min(p[B]for p in A)for B in range(3));B=tuple(max(p[B]for p in A)for B in range(3));D=tuple((C[A]+B[A])/2. for A in range(3));return D,B[1],C,B
def _triangulos(m,claves):
	tris=[];C={}
	for(D,E)in claves:
		B=m.groups[D].parts[E];C.setdefault(B.tex_index,(D,E))
		for A in B.dl.strips:
			for(F,G,H)in A.triangles():I=tuple((A.x,A.y,A.z,A.raw_uv[0],A.raw_uv[1],tuple(A.raw_color)+(A.w,A.t))for A in(A.vertices[F],A.vertices[G],A.vertices[H]));tris.append((B.tex_index,I))
	return tris,C
def _lerp(a,b,t):return a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t,a[3]+(b[3]-a[3])*t,a[4]+(b[4]-a[4])*t,a[5]if t<.5 else b[5]
def _vertice(v,cen):A=cen;B,C,D,E,F,G=v[5];return v[0]-A[0],v[1]-A[1],v[2]-A[2],F,B,C,D,E,v[3],v[4],G,0
def add_fragments(m,ex_index,claves,trozos):
	from..import destruct_build as G;from.import vif_BT3 as P;H={A.offset:A for B in m.sp1 for A in B.subs};Q=m.ex[ex_index];C=[H[A]for A in Q.refs if A in H];tris,g=_triangulos(m,claves)
	if not tris or not C:return m.data,[]
	R=max(1,min(int(trozos),len(C),len(tris)));S=G._partir(tris,R,_lerp)[:len(C)];D=plan_grupos(m);A=plano(m);pos=_posiciones(A);I=[];J={}
	for(T,B)in enumerate(S):
		K=[min(p[A]for(C,B)in B for p in B)for A in range(3)];L=[max(p[A]for(C,B)in B for p in B)for A in range(3)];M=tuple((K[A]+L[A])/2. for A in range(3));I.append(M);destino=C[T];U=sum((L[A]-K[A])**2 for A in range(3))**.5/2.;J[pos[destino.offset]]=U,_C,_C,_C;N={}
		for(tex,V)in B:N.setdefault(tex,[]).append(V)
		for(tex,W)in sorted(N.items()):X,Y=G._tiras(W);Z=[_vertice(A,M)for A in X];a=[[Z[A]for A in A]for A in Y];anadir(D,GRUPO_FRAGMENTOS,tex,P.write_packet(a,ext=_F),rel=destino.rel_ptr,destino=pos[destino.offset])
	b,mapa=escribir_grupos(m,D);c=bma3.parse(b,load_vertices=_F);A=plano(m)
	for d in A:
		for O in d:O[_B]=[mapa[A]for A in O[_B]if A in mapa]
	for B in D:
		for e in B:
			for p in e[_H]:
				if p.get(_X)is _A or p.get(_Y)is _A:continue
				E,F=p[_X];A[E][F][_B].append(p[_Y])
	for((E,F),f)in J.items():A[E][F][_Z]=f
	ex_plan=_ex_plan(m,A);return escribir(c,A,ex_plan),I
GRUPO_FRAGMENTOS=6
def auto_collision(datos,ex,lo,hi,base):
	A=datos;from..import collision as B;from..destruct_build import _caja
	for(O,D,E)in((0,lo,hi),(1,(lo[0],base-8.,lo[2]),(hi[0],base,hi[2]))):
		F=bma3.parse(A,load_vertices=_F)
		for P in B.zones_for_box(F,lo,hi):
			F=bma3.parse(A,load_vertices=_F);G=F.sp2[P];K,Q,L=G.center[:3];C=float(G.extent[0]);H=max(D[0],K-C),D[1],max(D[2],L-C);I=min(E[0],K+C),E[1],min(E[2],L+C)
			if I[0]-H[0]<1. or I[2]-H[2]<1.:continue
			M,J=B.weld(_caja(H,I));J,N=B.filter_faces(M,J,_A,orient=_F);flags=[B.flag_for(2,A,_R)for A in N];A=colision3.write_submesh(A,G,ex,O,M,J,N,flags)
	return A
def _hoja_para(m,centro):
	F=centro;B,C=_A,_A
	for A in m.sp3:
		if any(A>0 for A in A.children):continue
		D=A.floats[3];E=A.floats[:3]
		if all(abs(F[A]-E[A])<=D+1. for A in range(3)):
			if C is _A or D<C:B,C=A,D
	if B is not _A:return B
	dist=_A
	for A in m.sp3:
		if any(A>0 for A in A.children):continue
		E=A.floats[:3];G=sum((F[A]-E[A])**2 for A in range(3))
		if dist is _A or G<dist:B,dist=A,G
	return B
def registrar_octree(datos,offsets):
	C=datos;B=bma3.parse(C,load_vertices=_F);I={B for A in B.sp3 for B in A.refs};J={A.offset:A for B in B.sp1 for A in B.subs};D={}
	for E in offsets:
		F=J.get(E)
		if F is _A or E in I or F.sphere[0]<=0:continue
		H=_hoja_para(B,F.sphere[1:])
		if H is not _A:D.setdefault(H.offset,[]).append(E)
	if not D:return C
	A=bytearray(C)
	for G in B.sp3:
		extra=D.get(G.offset)
		if not extra:continue
		refs=[A for A in G.refs if A>0]+extra
		while len(A)%ALIGN:A.append(0)
		base=len(A)
		for K in refs:A.extend(struct.pack(_E,K>>2))
		while len(A)%ALIGN:A.append(0)
		struct.pack_into(_L,A,G.offset+56,len(refs),base>>2)
	return bytes(A)
def create(m,plantilla,claves,mapd_data=_A,trozos=4):
	if not claves:raise ValueError(_tr(_a))
	trozos=max(0,int(trozos));B,D=clone(m,plantilla,mapd_data,limite=trozos);A=bma3.parse(B);E=len(A.ex)-1;T={B.offset:(A.index,B.index)for A in A.sp1 for B in A.subs};destino=T[[A for A in A.ex[E].slots if A>0][0]];B,W=set_membership(A,claves,destino[0],destino[1]);A=bma3.parse(B);J,N,G,K=_centro(A,claves);L=[]
	if trozos>0:B,L=add_fragments(A,E,claves,trozos);A=bma3.parse(B,load_vertices=_F)
	F={A.offset:A for B in A.sp1 for A in B.subs};O={A.offset:A for A in A.rel}
	for(P,U)in enumerate(A.ex[E].refs):
		C=F.get(U);H=O.get(C.rel_ptr)if C is not _A else _A
		if H is _A:continue
		V=L[P]if P<len(L)else J;B=destructibles.set_track(B,H,[(V,A.time)for A in H.keys],H.duration);A=bma3.parse(B,load_vertices=_F);O={A.offset:A for A in A.rel};F={A.offset:A for B in A.sp1 for A in B.subs}
	if G is not _A and K[0]-G[0]<=1500 and K[2]-G[2]<=1500:B=auto_collision(B,E,G,K,N)
	A=bma3.parse(B,load_vertices=_F);I=A.ex[E];F={A.offset:A for B in A.sp1 for A in B.subs};M=F.get(I.slots[0])if I.slots[0]>0 else _A
	if M is not _A and M.sphere[0]>0:
		Q=bytearray(B)
		for R in I.slots:
			C=F.get(R)if R>0 else _A
			if C is not _A and C.sphere[0]<=0:struct.pack_into(_U,Q,C.offset+12,*M.sphere)
		B=bytes(Q)
	B=registrar_octree(B,[A for A in I.slots if A>0])
	if D is not _A:S=mapd.objects(D);D=destructibles.set_trigger(D,S[-1][_P],(J[0],-N+ALTURA_DISPARO,J[2]),S[-1]['radius'])
	return B,D
