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
		for s in A.subs:
			if record_off in s.refs:return A.index,s.index
def _mas_cercano(m,nodo,parte):
	A=geometry.sphere_of([parte])
	if A is _A or not m.sp1[nodo].subs:return 0
	D,E,F=A[1],A[2],A[3];B,dist=0,_A
	for s in m.sp1[nodo].subs:
		C=(s.sphere[1]-D)**2+(s.sphere[2]-E)**2+(s.sphere[3]-F)**2
		if dist is _A or C<dist:B,dist=s.index,C
	return B
def plano(m):return[[{_G:s.offset,_I:s.kind,_D:s.rel_ptr,_B:list(s.refs),'refs0':frozenset(s.refs),_Q:tuple(s.sphere)}for s in A.subs]for A in m.sp1]
def _posiciones(plan):return{s[_G]:(A,C)for(A,B)in enumerate(plan)for(C,s)in enumerate(B)if s[_G]is not _A}
def mover(m,plan,claves,nodo,sub_index):
	C=sub_index;B=nodo;A=plan;destino=set()
	for(g,i)in claves:p=m.groups[g].parts[i];destino.add(p.record_off)
	for E in A:
		for s in E:s[_B]=[r for r in s[_B]if r not in destino]
	for(g,i)in claves:
		p=m.groups[g].parts[i];n=B if B is not _A else nodo_escenario(g);D=C if B is not _A and C is not _A else _mas_cercano(m,n,p)
		if not A[n]:A[n].append({_G:_A,_I:1,_D:0,_B:[]});D=0
		A[n][min(D,len(A[n])-1)][_B].append(p.record_off)
	return A
PROF_OCTREE=5
def _ruta_octree(raiz,esf,prof_max=PROF_OCTREE,cenir=_R):
	B,F,G,sz=esf;C,D,E,H=raiz;I=[]
	for M in range(prof_max):
		A=H*.5;k=(1 if F>C else 0)|(2 if G<D else 0)|(4 if sz<E else 0);J=C+(A if k&1 else-A);K=D+(-A if k&2 else A);L=E+(-A if k&4 else A)
		if cenir:
			if abs(F-J)+B>A or abs(G-K)+B>A or abs(sz-L)+B>A:break
		elif B>A:break
		C,D,E,H=J,K,L,A;I.append(k)
	return tuple(I)
def construir_octree(datos,raiz,esferas,prof_max=PROF_OCTREE,cenir=_R):
	K='half';J=raiz;I='centro';H='hijos';E={():{H:{},_B:[],I:tuple(J[:3]),K:float(J[3])}}
	def L(ruta):
		B=ruta;n=E.get(B)
		if n is not _A:return n
		C=L(B[:-1]);A=C[K]*.5;k=B[-1];D,F,G=C[I];n={H:{},_B:[],I:(D+(A if k&1 else-A),F+(-A if k&2 else A),G+(-A if k&4 else A)),K:A};E[B]=n;C[H][k]=B;return n
	for(P,Q)in esferas:L(_ruta_octree(J,Q,prof_max,cenir))[_B].append(P)
	F=set()
	for(B,n)in E.items():
		if not n[_B]:continue
		for i in range(len(B)+1):F.add(B[:i])
	if not F:F.add(())
	G=sorted(F,key=lambda r:(len(r),r));A=bytearray(datos)
	while len(A)%ALIGN:A.append(0)
	base=len(A);pos={r:base+64*i for(i,r)in enumerate(G)};C=bytearray(64*len(G));M=bytearray();N=base+64*len(G)
	for(i,B)in enumerate(G):
		n=E[B];D=64*i;struct.pack_into(_E,C,D,pos[B[:-1]]>>2 if B else 0)
		for k in range(8):O=n[H].get(k);struct.pack_into(_E,C,D+4+4*k,pos[O]>>2 if O in pos else 0)
		struct.pack_into('<3f',C,D+40,*n[I]);struct.pack_into(_E,C,D+52,len(B));struct.pack_into(_L,C,D+56,len(n[_B]),N>>2 if n[_B]else 0)
		if n[_B]:M+=struct.pack('<%dI'%len(n[_B]),*[x>>2 for x in n[_B]]);N+=4*len(n[_B])
	A.extend(C);A.extend(M)
	while len(A)%ALIGN:A.append(0)
	struct.pack_into(_E,A,80,base>>2);return bytes(A)
def escribir(m,plan,ex_plan=_A,octree=_F,prof_octree=PROF_OCTREE,centrar=_F,cenir=_R):
	G=plan;A=bytearray(m.data);H={p.record_off:p for p in m.parts};base=(len(A)+ALIGN-1)//ALIGN*ALIGN;A.extend(_J*(base-len(A)));total=sum(len(x)for x in G);D=base;O=D+8*len(G);Q=O+32*total;R=Q;N={};E=bytearray(Q-D);S=bytearray();k=0
	for(I,F)in enumerate(G):
		struct.pack_into(_L,E,8*I,len(F),O+32*k>>2 if F else 0)
		for(K,s)in enumerate(F):
			J=O+32*k;N[I,K]=J;refs=s[_B];struct.pack_into('<2H',E,J-D,len(refs),s[_I]);struct.pack_into(_E,E,J-D+4,R>>2 if refs else 0);struct.pack_into(_E,E,J-D+8,s[_D]>>2);B=s.get(_Z)
			if B is _A and frozenset(refs)==s.get('refs0'):B=s.get(_Q)
			if B is _A:B=geometry.sphere_of([H[r]for r in refs if r in H])
			if B is _A:B=s.get(_Q)
			struct.pack_into(_U,E,J-D+12,*(B if B else(_C,_C,_C,_C)));struct.pack_into('<f',E,J-D+28,1.)
			if refs:S+=struct.pack(f"<{len(refs)}I",*[r>>2 for r in refs]);R+=4*len(refs)
			k+=1
	A.extend(E);A.extend(S)
	while len(A)%ALIGN:A+=_J
	L={}
	for(I,F)in enumerate(G):
		for(K,s)in enumerate(F):
			if s.get(_G)is not _A:L[s[_G]]=N.get((I,K),0)
	struct.pack_into(_E,A,36,D>>2)
	if ex_plan is _A:
		for x in m.ex:
			for(M,v)in enumerate(x.slots):
				if v>0:struct.pack_into(_E,A,x.offset+12+4*M,L.get(v,0)>>2)
			for(M,v)in enumerate(x.refs):
				if v>0:struct.pack_into(_E,A,x.off_refs+4*M,L.get(v,0)>>2)
	else:A=bytearray(_tabla_ex(A,ex_plan,N))
	if octree:
		P=m.sp3[0].floats if m.sp3 else(_C,_C,_C,m.header.global_float*.5)
		if centrar:
			C=[geometry.sphere_of([H[r]for r in s[_B]if r in H])for A in G for s in A if s[_B]];C=[e for e in C if e]
			if C:V=(min(e[1]-e[0]for e in C)+max(e[1]+e[0]for e in C))*.5;W=(min(e[2]-e[0]for e in C)+max(e[2]+e[0]for e in C))*.5;X=(min(e[3]-e[0]for e in C)+max(e[3]+e[0]for e in C))*.5;P=V,W,X,P[3]
		T=[]
		for(I,F)in enumerate(G):
			for(K,s)in enumerate(F):
				if not s[_B]:continue
				B=geometry.sphere_of([H[r]for r in s[_B]if r in H])
				if B is _A:B=s.get(_Q)or(_C,_C,_C,_C)
				T.append((N[I,K],B))
		return construir_octree(bytes(A),P,T,prof_octree,cenir)
	for U in m.sp3:
		for(M,v)in enumerate(U.refs):
			if v>0 and v in L:struct.pack_into(_E,A,U.off_refs+4*M,L[v]>>2)
	return bytes(A)
def _tabla_ex(d,ex_plan,nuevos):
	B=nuevos;d=bytearray(d)
	while len(d)%ALIGN:d.append(0)
	C=[]
	for x in ex_plan:
		C.append(len(d))
		for ref in x[_B]:d.extend(struct.pack(_E,B.get(ref,0)>>2))
	while len(d)%ALIGN:d.append(0)
	E=len(d)
	for(i,x)in enumerate(ex_plan):
		e=bytearray(x[_S][:80].ljust(80,_J))
		for A in range(6):D=x[_M][A]if A<len(x[_M])else _A;struct.pack_into(_E,e,12+4*A,B.get(D,0)>>2 if D else 0)
		struct.pack_into(_L,e,36,len(x[_B]),C[i]>>2 if x[_B]else 0);d.extend(e)
	while len(d)%ALIGN:d.append(0)
	struct.pack_into(_K,d,68,len(ex_plan),E>>2 if ex_plan else 0);return bytes(d)
def set_membership(m,claves,nodo,sub_index):
	if not claves:raise ValueError(_tr(_a))
	A=mover(m,plano(m),claves,nodo,sub_index)
	if any(not x[_B]for A in A for x in A if x[_I]==0):0
	return escribir(m,A),len(claves)
def _ex_plan(m,plan,saltar=_A,extra=_A):
	pos=_posiciones(plan);A=[]
	for x in m.ex:
		if saltar is not _A and x.index==saltar:continue
		A.append({_S:m.data[x.offset:x.offset+80],_M:[pos.get(v)if v>0 else _A for v in x.slots],_B:[pos[v]for v in x.refs if v in pos]})
	if extra is not _A:A.append(extra)
	return A
def remove(m,index,mapd_data=_A):
	if not 0<=index<len(m.ex):raise ValueError(_tr('destructible inexistente'))
	x=m.ex[index];D={s.offset:s for A in m.sp1 for s in A.subs};estados=[v for v in x.slots if v>0 and v in D];frags=[v for v in x.refs if v in D];I=estados[0]if estados else _A;E,F=set(),[]
	for B in estados:
		if B==I:F+=list(D[B].refs)
		else:E|=set(D[B].refs)
	for B in frags:E|=set(D[B].refs)
	G=plan_grupos(m)
	for J in G:
		for H in J:H[_H]=[p for p in H[_H]if p[_G]not in E]
	A,mapa=escribir_grupos(m,G);C=plano(m)
	for K in C:
		for s in K:s[_B]=[mapa[r]for r in s[_B]if r in mapa]
	for B in F:
		p=m.part_by_offset(B)
		if p is _A or mapa.get(B)is _A:continue
		n=nodo_escenario(p.group)
		if C[n]:C[n][_mas_cercano(m,n,p)][_B].append(mapa[B])
	for B in frags:
		pos=_posiciones(C).get(B)
		if pos:C[pos[0]][pos[1]][_B]=[]
	L=set(estados);C=[[s for s in A if s[_G]not in L]for A in C];ex_plan=_ex_plan(m,C,saltar=index);M=bma3.parse(A,load_vertices=_F);A=escribir(M,C,ex_plan);b=bma3.parse(A,load_vertices=_F);A,N=colision3.promote_submeshes(A,b,index);b=bma3.parse(A,load_vertices=_F);A,O=colision3.remove_submeshes(A,b,index);A=colision3.renumber_submeshes(A,bma3.parse(A,load_vertices=_F),index);return A,_mapd_sin(mapd_data,index)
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
def plan_grupos(m):return[[{_N:s.tex_index,_H:[{_G:p.record_off,_V:p.flags,_T:p.dl_off,_W:p.dl_size,_D:p.rel_ptr,_O:_A}for p in s.parts]}for s in g.subgroups]for g in m.groups]
def anadir(plan,grupo,tex,paquete,rel=0,flags=FLAG_REL,destino=_A):
	A=grupo;B={_G:_A,_V:flags,_T:0,_W:0,_D:rel,_O:paquete,_X:destino}
	for s in plan[A]:
		if s[_N]==tex:s[_H].append(B);return
	plan[A].append({_N:tex,_H:[B]})
def escribir_grupos(m,plan):
	I='<2HI';E=plan;A=bytearray(m.data)
	def pad(a):
		while len(A)%a:A.append(0)
	for B in E:
		for C in B:
			for p in C[_H]:
				if p[_O]is _A:continue
				pad(ALIGN_GEO);p[_T]=len(A);p[_W]=len(p[_O]);A.extend(p[_O])
	total=sum(len(s[_H])for g in E for s in g);pad(ALIGN);F={};mapa={};n=0
	for(D,B)in enumerate(E):
		for(G,C)in enumerate(B):
			F[D,G]=len(A)
			for p in C[_H]:
				if p[_G]is not _A:mapa[p[_G]]=len(A)
				else:p[_Y]=len(A)
				A.extend(struct.pack(_E,n&16777215|p[_V]<<24));A.extend(struct.pack('<3I',0,p[_T]>>2,p[_D]>>2));n+=1
	pad(ALIGN);H={}
	for(D,B)in enumerate(E):
		H[D]=len(A)
		for(G,C)in enumerate(B):A.extend(struct.pack(I,C[_N],len(C[_H]),F[D,G]>>2));A.extend(struct.pack(_L,0,C[_N]))
	pad(ALIGN);J=len(A)
	for(D,B)in enumerate(E):A.extend(struct.pack(I,D,len(B),H[D]>>2))
	pad(ALIGN);K=len(A);A.extend(_J*((total+15)//16*16));pad(ALIGN);struct.pack_into(_K,A,24,len(E),J>>2);struct.pack_into(_K,A,40,total,K>>2);L=F[max(F)]>>2&4294967040|128
	for(D,B)in enumerate(E):
		for(G,C)in enumerate(B):
			for k in range(len(C[_H])):struct.pack_into(_E,A,F[D,G]+16*k+4,L)
	return bytes(A),mapa
def reenganchar(m,mapa,nuevas=_A):
	A=plano(m)
	for D in A:
		for s in D:s[_B]=[mapa.get(r,r)for r in s[_B]]
	for(E,(B,C))in(nuevas or{}).items():
		if 0<=B<len(A)and 0<=C<len(A[B]):A[B][C][_B].append(E)
	return A
REL=80
def escribir_rel(datos,m,extras):
	A=bytearray(datos)
	while len(A)%ALIGN:A.append(0)
	C=len(A);mapa,B={},[]
	for t in m.rel:mapa[t.offset]=len(A);A.extend(m.data[t.offset:t.offset+REL])
	for t in extras:B.append(len(A));A.extend(m.data[t.offset:t.offset+REL])
	for t in extras:
		if not t.n_keys:continue
		while len(A)%ALIGN:A.append(0)
		D=len(A);A.extend(m.data[t.off_keys:t.off_keys+32*t.n_keys]);struct.pack_into(_E,A,B[extras.index(t)]+68,D>>2)
	while len(A)%ALIGN:A.append(0)
	struct.pack_into(_K,A,48,len(m.rel)+len(extras),C>>2);return bytes(A),mapa,B
KEY_FIN=2010100851
def escribir_rel_vacias(datos,m,n,claves=_A):
	A=bytearray(datos)
	while len(A)%ALIGN:A.append(0)
	F=len(A);mapa,D={},[]
	for t in m.rel:mapa[t.offset]=len(A);A.extend(m.data[t.offset:t.offset+REL])
	base=len(A);A.extend(_J*(REL*n))
	while len(A)%ALIGN:A.append(0)
	B=[max(1,int(v))for v in claves or[]][:n];B+=[1]*(n-len(B))
	for C in range(n):
		E=base+REL*C;D.append(E);G=len(A)
		for H in range(B[C]):A.extend(struct.pack('<3fi',_C,_C,_C,0)+struct.pack('<3f',-_C,-_C,_C)+struct.pack(_E,KEY_FIN if H==B[C]-1 else 0))
		struct.pack_into('<4i',A,E+64,B[C],G>>2,0,0)
	while len(A)%ALIGN:A.append(0)
	struct.pack_into(_K,A,48,len(m.rel)+n,F>>2);return bytes(A),mapa,D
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
	n=max(0,int(frags));D=[int(v)for v in slots or[0,1]if 0<=int(v)<6]or[0,1];E=[int(v)for v in kinds or[]][:len(D)];E+=[1 if r==0 else 0 for r in D[len(E):]];B,F,I=escribir_rel_vacias(m.data,m,n,claves);G=plan_grupos(m)
	for J in G:
		for K in J:
			for p in K[_H]:p[_D]=F.get(p[_D],p[_D])if p[_D]else 0
	B,mapa=escribir_grupos(_con_datos(m,B),G);A=plano(m)
	for L in A:
		for s in L:s[_B]=[mapa[r]for r in s[_B]if r in mapa];s[_D]=F.get(s[_D],s[_D])if s[_D]else 0
	a=len(A[NODO_ESTADOS]);H=[_A]*6
	for(C,r)in enumerate(D):A[NODO_ESTADOS].append({_G:_A,_I:E[C],_D:0,_B:[]});H[r]=NODO_ESTADOS,a+C
	refs=[]
	for C in range(n):A[NODO_FRAGMENTOS].append({_G:_A,_I:1,_D:I[C],_B:[]});refs.append((NODO_FRAGMENTOS,len(A[NODO_FRAGMENTOS])-1))
	crudo=bytearray(80);struct.pack_into('<i',crudo,8,EX_CONST);extra={_S:bytes(crudo),_M:H,_B:refs};ex_plan=_ex_plan(m,A,extra=extra);M=bma3.parse(B,load_vertices=_F);B=escribir(M,A,ex_plan);return B,_mapd_nuevo(mapd_data,len(m.ex))
def clone(m,index,mapd_data=_A,limite=_A):
	E=mapd_data
	if index is _A or not 0<=index<len(m.ex):return crear_vacio(m,E,limite if limite is not _A else 4)
	B=m.ex[index];C={s.offset:s for A in m.sp1 for s in A.subs};F={t.offset:t for t in m.rel};estados=[C[A]for A in B.slots if A>0 and A in C];frags=[C[A]for A in B.refs if A in C]
	if limite is not _A:frags=frags[:max(0,int(limite))]
	M=[F[s.rel_ptr]for s in frags if s.rel_ptr in F];D,G,H=escribir_rel(m.data,m,M);I=plan_grupos(m)
	for N in I:
		for O in N:
			for p in O[_H]:p[_D]=G.get(p[_D],p[_D])if p[_D]else 0
	D,mapa=escribir_grupos(_con_datos(m,D),I);A=plano(m)
	for P in A:
		for s in P:s[_B]=[mapa[r]for r in s[_B]if r in mapa];s[_D]=G.get(s[_D],s[_D])if s[_D]else 0
	J=[]
	for s in estados:A[NODO_ESTADOS].append({_G:_A,_I:s.kind,_D:0,_B:[]});J.append((NODO_ESTADOS,len(A[NODO_ESTADOS])-1))
	refs=[]
	for(k,s)in enumerate(frags):A[NODO_FRAGMENTOS].append({_G:_A,_I:s.kind,_D:H[k]if k<len(H)else 0,_B:[]});refs.append((NODO_FRAGMENTOS,len(A[NODO_FRAGMENTOS])-1))
	Q=[A for A in B.slots];slots=[];K=0
	for L in Q:
		if L>0 and L in C:slots.append(J[K]);K+=1
		else:slots.append(_A)
	extra={_S:m.data[B.offset:B.offset+80],_M:slots,_B:refs};ex_plan=_ex_plan(m,A,extra=extra);R=bma3.parse(D,load_vertices=_F);D=escribir(R,A,ex_plan);return D,_mapd_copia(E,index,len(m.ex))
def _con_datos(m,datos):m.data=datos;return m
def _mapd_copia(mapd_data,fuente,nuevo_ex):
	A=mapd_data
	if A is _A or not mapd.valid(A):return
	B=mapd.objects(A);base=next((A for A in B if A['ex']==fuente),B[0]if B else _A)
	if base is _A:return
	C=A[base[_P]:base[_P]+64];return mapd.add_object(A,C,nuevo_ex)
ALTURA_DISPARO=3e1
def _centro(m,claves):
	A=[(v.x,v.y,v.z)for(g,i)in claves for A in m.groups[g].parts[i].dl.strips for v in A.vertices]
	if not A:return(_C,_C,_C),_C,_A,_A
	C=tuple(min(p[k]for p in A)for k in range(3));B=tuple(max(p[k]for p in A)for k in range(3));D=tuple((C[k]+B[k])/2. for k in range(3));return D,B[1],C,B
def _triangulos(m,claves):
	tris=[];C={}
	for(g,i)in claves:
		B=m.groups[g].parts[i];C.setdefault(B.tex_index,(g,i))
		for A in B.dl.strips:
			for(a,b,D)in A.triangles():E=tuple((v.x,v.y,v.z,v.raw_uv[0],v.raw_uv[1],tuple(v.raw_color)+(v.w,v.t))for v in(A.vertices[a],A.vertices[b],A.vertices[D]));tris.append((B.tex_index,E))
	return tris,C
def _lerp(a,b,t):return a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t,a[3]+(b[3]-a[3])*t,a[4]+(b[4]-a[4])*t,a[5]if t<.5 else b[5]
def _vertice(v,cen):A=cen;r,g,b,a,w,t=v[5];return v[0]-A[0],v[1]-A[1],v[2]-A[2],w,r,g,b,a,v[3],v[4],t,0
def add_fragments(m,ex_index,claves,trozos):
	from..import destruct_build as G;from.import vif_BT3 as O;H={s.offset:s for A in m.sp1 for s in A.subs};x=m.ex[ex_index];C=[H[A]for A in x.refs if A in H];tris,d=_triangulos(m,claves)
	if not tris or not C:return m.data,[]
	k=max(1,min(int(trozos),len(C),len(tris)));P=G._partir(tris,k,_lerp)[:len(C)];D=plan_grupos(m);A=plano(m);pos=_posiciones(A);I=[];J={}
	for(Q,B)in enumerate(P):
		K=[min(p[i]for(B,A)in B for p in A)for i in range(3)];L=[max(p[i]for(B,A)in B for p in A)for i in range(3)];M=tuple((K[i]+L[i])/2. for i in range(3));I.append(M);destino=C[Q];R=sum((L[i]-K[i])**2 for i in range(3))**.5/2.;J[pos[destino.offset]]=R,_C,_C,_C;N={}
		for(tex,S)in B:N.setdefault(tex,[]).append(S)
		for(tex,T)in sorted(N.items()):U,V=G._tiras(T);W=[_vertice(v,M)for v in U];X=[[W[i]for i in t]for t in V];anadir(D,GRUPO_FRAGMENTOS,tex,O.write_packet(X,ext=_F),rel=destino.rel_ptr,destino=pos[destino.offset])
	Y,mapa=escribir_grupos(m,D);Z=bma3.parse(Y,load_vertices=_F);A=plano(m)
	for a in A:
		for s in a:s[_B]=[mapa[r]for r in s[_B]if r in mapa]
	for B in D:
		for b in B:
			for p in b[_H]:
				if p.get(_X)is _A or p.get(_Y)is _A:continue
				E,F=p[_X];A[E][F][_B].append(p[_Y])
	for((E,F),c)in J.items():A[E][F][_Z]=c
	ex_plan=_ex_plan(m,A);return escribir(Z,A,ex_plan),I
GRUPO_FRAGMENTOS=6
def auto_collision(datos,ex,lo,hi,base):
	A=datos;from..import collision as B;from..destruct_build import _caja
	for(L,D,E)in((0,lo,hi),(1,(lo[0],base-8.,lo[2]),(hi[0],base,hi[2]))):
		b=bma3.parse(A,load_vertices=_F)
		for M in B.zones_for_box(b,lo,hi):
			b=bma3.parse(A,load_vertices=_F);z=b.sp2[M];I,N,J=z.center[:3];C=float(z.extent[0]);F=max(D[0],I-C),D[1],max(D[2],J-C);G=min(E[0],I+C),E[1],min(E[2],J+C)
			if G[0]-F[0]<1. or G[2]-F[2]<1.:continue
			K,H=B.weld(_caja(F,G));H,planes=B.filter_faces(K,H,_A,orient=_F);flags=[B.flag_for(2,A,_R)for A in planes];A=colision3.write_submesh(A,z,ex,L,K,H,planes,flags)
	return A
def _hoja_para(m,centro):
	F=centro;B,C=_A,_A
	for A in m.sp3:
		if any(A>0 for A in A.children):continue
		D=A.floats[3];E=A.floats[:3]
		if all(abs(F[k]-E[k])<=D+1. for k in range(3)):
			if C is _A or D<C:B,C=A,D
	if B is not _A:return B
	dist=_A
	for A in m.sp3:
		if any(A>0 for A in A.children):continue
		E=A.floats[:3];v=sum((F[k]-E[k])**2 for k in range(3))
		if dist is _A or v<dist:B,dist=A,v
	return B
def registrar_octree(datos,offsets):
	B=datos;b=bma3.parse(B,load_vertices=_F);G={r for A in b.sp3 for r in A.refs};H={s.offset:s for A in b.sp1 for s in A.subs};C={}
	for D in offsets:
		s=H.get(D)
		if s is _A or D in G or s.sphere[0]<=0:continue
		F=_hoja_para(b,s.sphere[1:])
		if F is not _A:C.setdefault(F.offset,[]).append(D)
	if not C:return B
	A=bytearray(B)
	for E in b.sp3:
		extra=C.get(E.offset)
		if not extra:continue
		refs=[r for r in E.refs if r>0]+extra
		while len(A)%ALIGN:A.append(0)
		base=len(A)
		for r in refs:A.extend(struct.pack(_E,r>>2))
		while len(A)%ALIGN:A.append(0)
		struct.pack_into(_L,A,E.offset+56,len(refs),base>>2)
	return bytes(A)
def create(m,plantilla,claves,mapd_data=_A,trozos=4):
	if not claves:raise ValueError(_tr(_a))
	trozos=max(0,int(trozos));A,B=clone(m,plantilla,mapd_data,limite=trozos);b=bma3.parse(A);C=len(b.ex)-1;N={s.offset:(A.index,s.index)for A in b.sp1 for s in A.subs};destino=N[[s for s in b.ex[C].slots if s>0][0]];A,Q=set_membership(b,claves,destino[0],destino[1]);b=bma3.parse(A);F,J,E,G=_centro(b,claves);H=[]
	if trozos>0:A,H=add_fragments(b,C,claves,trozos);b=bma3.parse(A,load_vertices=_F)
	D={s.offset:s for A in b.sp1 for s in A.subs};K={t.offset:t for t in b.rel}
	for(k,O)in enumerate(b.ex[C].refs):
		s=D.get(O);t=K.get(s.rel_ptr)if s is not _A else _A
		if t is _A:continue
		P=H[k]if k<len(H)else F;A=destructibles.set_track(A,t,[(P,A.time)for A in t.keys],t.duration);b=bma3.parse(A,load_vertices=_F);K={x.offset:x for x in b.rel};D={x.offset:x for A in b.sp1 for x in A.subs}
	if E is not _A and G[0]-E[0]<=1500 and G[2]-E[2]<=1500:A=auto_collision(A,C,E,G,J)
	b=bma3.parse(A,load_vertices=_F);x=b.ex[C];D={s.offset:s for A in b.sp1 for s in A.subs};I=D.get(x.slots[0])if x.slots[0]>0 else _A
	if I is not _A and I.sphere[0]>0:
		L=bytearray(A)
		for v in x.slots:
			s=D.get(v)if v>0 else _A
			if s is not _A and s.sphere[0]<=0:struct.pack_into(_U,L,s.offset+12,*I.sphere)
		A=bytes(L)
	A=registrar_octree(A,[v for v in x.slots if v>0])
	if B is not _A:M=mapd.objects(B);B=destructibles.set_trigger(B,M[-1][_P],(F[0],-J+ALTURA_DISPARO,F[2]),M[-1]['radius'])
	return A,B
