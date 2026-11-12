_E='duration'
_D='keys'
_C='flags'
_B=False
_A=None
import numpy as np
from.import bma3_BT3 as bma3,collision_BT3 as colision3,destruct_BT3 as destruct3,mpart_BT3 as mpart3
from..import collision as C,destructibles,mapd
def _sub_de(b,slot=_A,frag=_A):
	x=b.ex[-1]
	if slot is not _A:A=x.slots[slot]if 0<=slot<len(x.slots)else 0
	else:A=x.refs[frag]if frag<len(x.refs)else 0
	if not A:return _A,_A
	for n in b.sp1:
		for s in n.subs:
			if s.offset==A:return(n.index,s.index),s
	return _A,_A
def _mete_partes(datos,spec,tex_map,destino,rel=0):
	J='nuevo_off';I='dl_bytes';F=datos;E='tex';A='refs';G=bma3.FLAG_REL if rel else 0;H=[{'dl':p[I],E:tex_map.get(p[E],0),_C:int(p.get(_C,G))|G}for p in spec.get('parts',[])if p.get(I)]
	if not H or destino is _A:return F
	b=bma3.parse(F);B=int(spec.get('group',2))
	if not 0<=B<len(b.groups):B=2
	C=destruct3.plan_grupos(b)
	for e in H:destruct3.anadir(C,B,int(e[E]),e['dl'],rel=rel,flags=int(e[_C]))
	K,mapa=destruct3.escribir_grupos(b,C);L=[p[J]for g in C for s in g for p in s['partes']if p.get(J)is not _A];D=destruct3.plano(b)
	for M in D:
		for s in M:s[A]=[mapa[r]for r in s[A]if r in mapa];s['refs0']=frozenset(s[A])
	N=bma3.parse(K)
	for O in L:D[destino[0]][destino[1]][A].append(O)
	return destruct3.escribir(N,D)
def _pon_pista(datos,frag,spec):
	A=datos;B=spec.get('track')
	if not B or not B.get(_D):return A
	b=bma3.parse(A,load_vertices=_B);F,D=_sub_de(b,frag=frag)
	if D is _A:return A
	E={t.offset:t for t in b.rel};C=E.get(D.rel_ptr)
	if C is _A or C.n_keys!=len(B[_D]):return A
	claves=[(tuple(k['pos']),int(k['time']))for k in B[_D]];return destructibles.set_track(A,C,claves,int(B.get(_E,0)))
def _mete_colision(datos,ex,bloques):
	B=datos;H={}
	for G in bloques:
		tris=[tuple(tuple(float(A)for A in v)for v in t)for t in G.get('tris',[])]
		if not tris:continue
		A=list(G.get(_C)or[]);A+=[C.FLAG_DEFAULT]*(len(tris)-len(A));I=H.setdefault(int(G.get('flag',0)),([],[]));I[0].extend(tris);I[1].extend(A[:len(tris)])
	for(N,(tris,A))in H.items():
		J=np.asarray([v for t in tris for v in t],dtype=np.float64);O=tuple(float(v)for v in J.min(axis=0));P=tuple(float(v)for v in J.max(axis=0));b=bma3.parse(B,load_vertices=_B)
		for Q in C.zones_for_box(b,O,P):
			b=bma3.parse(B,load_vertices=_B);z=b.sp2[Q];K,W,L=z.center[:3];E=float(z.extent[0]);F=[]
			for(k,t)in enumerate(tris):
				R=min(v[0]for v in t);S=max(v[0]for v in t);T=min(v[2]for v in t);U=max(v[2]for v in t)
				if S>=K-E and R<=K+E and U>=L-E and T<=L+E:F.append(k)
			if not F:continue
			M,D=C.weld([tris[k]for k in F]);D,planes=C.filter_faces(M,D,_A,orient=_B)
			if not D:continue
			V=A[F[0]]if A else C.FLAG_DEFAULT;B=colision3.write_submesh(B,z,ex,N,M,D,planes,[V]*len(D))
	return B
def import_package(m,paq,mapd_data=_A,tex_map=_A,aviso=_A):
	M='offset';J='slot';D=tex_map;C=paq;estados=C.get('states')or[];E=C.get('fragments')or[];N=[int(s.get(J,i))for(i,s)in enumerate(estados)]or[0];O=[int(s.get('kind',1 if s.get(J)==0 else 0))for s in estados]or[1];claves=[len((f.get('track')or{}).get(_D,[])or[1])for f in E];A,B=destruct3.crear_vacio(m,mapd_data,frags=len(E),slots=N,kinds=O,claves=claves);D=D or{};total=max(1,len(estados)+len(E)+1);G=0
	def H():
		nonlocal G;G+=1
		if aviso:aviso(G/total)
	for spec in estados:b=bma3.parse(A,load_vertices=_B);destino,P=_sub_de(b,slot=int(spec.get(J,0)));A=_mete_partes(A,spec,D,destino);H()
	for(k,spec)in enumerate(E):b=bma3.parse(A,load_vertices=_B);destino,K=_sub_de(b,frag=k);A=_mete_partes(A,spec,D,destino,rel=K.rel_ptr if K is not _A else 0);A=_pon_pista(A,k,spec);H()
	b=bma3.parse(A,load_vertices=_B);L=len(b.ex)-1;A=destructibles.set_duration(A,b.ex[-1].offset,int(C.get(_E,0)));A=_mete_colision(A,L,C.get('collision')or[]);b=bma3.parse(A,load_vertices=_B);A=destruct3.registrar_octree(A,[v for v in b.ex[L].slots if v>0]);H();F=C.get('trigger')
	if B is not _A and F:
		I=mapd.objects(B)
		if I:B=mapd.set_head(B,I[-1][M],F.get('head'));B=destructibles.set_trigger(B,I[-1][M],tuple(F['pos']),float(F.get('radius',1e1)))
	return A,B
def merge_textures(m,texturas):return mpart3.merge_textures(m,texturas)
