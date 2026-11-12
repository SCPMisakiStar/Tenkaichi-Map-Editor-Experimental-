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
	B=geometry.sphere_of([parte])
	if B is _A or not m.sp1[nodo].subs:return 0
	r,E,F,G=B;C,A=0,_A
	for s in m.sp1[nodo].subs:
		H=((s.sphere[1]-E)**2+(s.sphere[2]-F)**2+(s.sphere[3]-G)**2)**.5;D=max(.0,H+r-s.sphere[0])
		if A is _A or D<A:C,A=s.index,D
	return C
def info_textura(m,index):t=m.textures[index];return{_F:t.width,_G:t.height,_H:t.n_colors}
def buffers(m,index):return ctex.raw_buffers(m.data,m.textures[index])
def same_texture(m,info,pix,clut):
	for t in m.textures:
		if(t.width,t.height,t.n_colors)!=(int(info[_F]),int(info[_G]),int(info[_H])):continue
		p,A=ctex.raw_buffers(m.data,t)
		if p==pix and A==clut:return t.index
def merge_textures(m,texturas):
	F='clut_bytes';E='pix_bytes';mapa={};A=[]
	for(i,t)in enumerate(texturas):
		C=same_texture(m,t,t[E],t[F])
		if C is _A:A.append((i,t))
		else:mapa[i]=C
	if not A:return m.data,mapa,0
	B=ctex.tabla(m.data,m.textures)
	for(i,t)in A:w,D,col=int(t[_F]),int(t[_G]),int(t[_H]);G,H=ctex.bloques_de(w,D,col,t[E],t[F]);mapa[i]=len(B);B.append({'w':w,'h':D,'colores':col,'pix':G,'clut':H})
	I=compactor3.compact(m,tex=B);return I,mapa,len(A)
def add_parts(m,entradas,destino):
	G='nuevo_off'
	if not 0<=destino<len(m.groups):raise ValueError(_tr(_J))
	if destruct3.nodo_escenario(destino)==destruct3.NODO_FRAGMENTOS:raise ValueError(_tr(_K))
	E=destruct3.plan_grupos(m)
	for e in entradas:destruct3.anadir(E,destino,int(e[_D]),e['dl'],flags=int(e.get('flags',0)))
	B,mapa=destruct3.escribir_grupos(m,E);F=[p[G]for g in E for s in g for p in s[_B]if p.get(G)is not _A];C=destruct3.plano(m)
	for A in C:
		for s in A:s[_C]=[mapa[r]for r in s[_C]if r in mapa];s[_I]=frozenset(s[_C])
	b=bma3.parse(B);A=destruct3.nodo_escenario(destino)
	for D in F:
		p=b.part_by_offset(D)
		if p is _A or not C[A]:continue
		C[A][_mejor_sub(b,A,p)][_C].append(D)
	B=destruct3.escribir(b,C);H=bma3.parse(B,load_vertices=_E);claves=[]
	for D in F:
		q=H.part_by_offset(D)
		if q is not _A:claves.append((q.group,q.index))
	return B,claves
def delete(m,claves):
	A=set()
	for(g,i)in claves:
		if 0<=g<len(m.groups)and 0<=i<len(m.groups[g].parts):A.add(m.groups[g].parts[i].record_off)
	if not A:return m.data,{}
	for F in m.sp1:
		if F.index not in(destruct3.NODO_ESTADOS,destruct3.NODO_FRAGMENTOS):continue
		for s in F.subs:
			if A&set(s.refs):raise ValueError(_tr('hay partes de un destructible en la selección: elimina antes el destructible'))
	B={A.record_off:(A.group,A.index)for A in m.parts};C=destruct3.plan_grupos(m)
	for K in C:
		for G in K:G[_B]=[p for p in G[_B]if p['off']not in A]
	C=[[s for s in g if s[_B]]for g in C];D,mapa=destruct3.escribir_grupos(m,C);H=destruct3.plano(m)
	for L in H:
		for s in L:base=[r for r in s[_C]if r in mapa or r in A];s[_I]=frozenset(mapa.get(r,r)for r in base);s[_C]=[mapa[r]for r in base if r in mapa]
	b=bma3.parse(D);D=destruct3.escribir(b,H);M=bma3.parse(D,load_vertices=_E);E={}
	for(I,N)in mapa.items():
		q=M.part_by_offset(N)
		if q is not _A and I in B:E[B[I]]=q.group,q.index
	for J in A:
		if J in B:E[B[J]]=_A
	return D,E
def reparent(m,claves,destino):
	if not 0<=destino<len(m.groups):raise ValueError(_tr(_J))
	if destruct3.nodo_escenario(destino)==destruct3.NODO_FRAGMENTOS:raise ValueError(_tr(_K))
	A=set()
	for(g,i)in claves:
		if not(0<=g<len(m.groups)and 0<=i<len(m.groups[g].parts)):continue
		if g!=destino:A.add(m.groups[g].parts[i].record_off)
	if not A:return m.data,[],{}
	for I in m.sp1:
		if I.index not in(destruct3.NODO_ESTADOS,destruct3.NODO_FRAGMENTOS):continue
		for s in I.subs:
			if A&set(s.refs):raise ValueError(_tr('hay partes de un destructible en la selección: sácalas del destructible antes de moverlas'))
	C={A.record_off:(A.group,A.index)for A in m.parts};B=destruct3.plan_grupos(m);J=[]
	for O in B:
		for H in O:
			K=[]
			for p in H[_B]:
				if p['off']in A:J.append((H[_D],p))
				else:K.append(p)
			H[_B]=K
	for(tex,p)in J:
		for s in B[destino]:
			if s[_D]==tex:s[_B].append(p);break
		else:B[destino].append({_D:tex,_B:[p]})
	B=[[s for s in g if s[_B]]for g in B];E,mapa=destruct3.escribir_grupos(m,B);L={mapa[A]for A in A if A in mapa};F=destruct3.plano(m)
	for D in F:
		for s in D:base=[mapa[r]for r in s[_C]if r in mapa];s[_I]=frozenset(base);s[_C]=[r for r in base if r not in L]
	b=bma3.parse(E);D=destruct3.nodo_escenario(destino)
	for M in sorted(L):
		p=b.part_by_offset(M)
		if p is _A or not F[D]:continue
		F[D][_mejor_sub(b,D,p)][_C].append(M)
	E=destruct3.escribir(b,F);P=bma3.parse(E,load_vertices=_E);G={}
	for(N,Q)in mapa.items():
		q=P.part_by_offset(Q)
		if q is not _A and N in C:G[C[N]]=q.group,q.index
	R=[G[C[A]]for A in sorted(A)if A in C and C[A]in G];return E,R,G
def paquete_con_alfa(paquete):
	for p in paquete.get('parts',[]):
		crudo=p.get('dl_bytes')
		if not crudo:continue
		A=vif.parse(crudo,0,len(crudo),True)
		for B in A.strips:
			for v in B.vertices:
				if abs(v.raw_color[3]-vif.ALPHA_FULL)>.5:return True
	return _E
