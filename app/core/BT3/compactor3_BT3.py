_A=None
import bisect,struct
from.import bma3_BT3 as bma3
HDR=bma3.HDR_SIZE
UMBRAL=256
ALIGN=64
TEX_HDR=32
LIMITS=16
def _colgantes(m):
	B={B.offset for A in m.sp1 for B in A.subs};rel={A.offset for A in m.rel};F={p.record_off for p in m.parts};A=0
	for E in m.ex:A+=sum(1 for A in E.slots if A>0 and A not in B);A+=sum(1 for A in E.refs if A>0 and A not in B)
	for C in m.sp3:A+=sum(1 for A in C.refs if A>0 and A not in B)
	for C in m.sp1:
		for D in C.subs:
			if D.rel_ptr and D.rel_ptr not in rel:A+=1
			A+=sum(1 for A in D.refs if A>0 and A not in F)
	A+=sum(1 for p in m.parts if p.rel_ptr and p.rel_ptr not in rel);return A
def verify(m,otro):
	A=otro;B=[]
	if _colgantes(A)>_colgantes(m):B.append('punteros colgantes')
	if len(A.parts)!=len(m.parts):B.append('partes')
	if[A.n_parts for A in A.groups]!=[A.n_parts for A in m.groups]:B.append('grupos')
	if[A.tex_index for A in A.subgroups]!=[A.tex_index for A in m.subgroups]:B.append('sub-grupos')
	if len(A.textures)!=len(m.textures):B.append('texturas')
	if len(A.sp3)!=len(m.sp3)or sum(A.n_refs for A in A.sp3)!=sum(A.n_refs for A in m.sp3):B.append('octree')
	if len(A.sp2)!=len(m.sp2)or len(A.rel)!=len(m.rel)or len(A.ex)!=len(m.ex)or len(A.sp1)!=len(m.sp1):B.append('bloques')
	if len(A.anomalies)>len(m.anomalies):B.append('anomalías')
	C=[(p.tex_index,p.dl_size,p.flags)for p in m.parts];D=[(p.tex_index,p.dl_size,p.flags)for p in A.parts]
	if C!=D:B.append('registros de parte')
	for(E,F)in zip(m.parts,A.parts):
		if E.dl is _A or F.dl is _A:continue
		C=[B.raw_pos for A in E.dl.strips for B in A.vertices];D=[B.raw_pos for A in F.dl.strips for B in A.vertices]
		if len(C)!=len(D)or any(abs(p-C)>.001 for(A,B)in zip(C,D)for(p,C)in zip(A,B)):B.append('geometría');break
	G=[C.idx for A in m.sp2 for B in[A.mesh]+[A.mesh for A in A.submeshes]if B for C in B.faces];H=[C.idx for A in A.sp2 for B in[A.mesh]+[A.mesh for A in A.submeshes]if B for C in B.faces]
	if G!=H:B.append('colisión')
	if[A.pix_size for A in m.textures]!=[A.pix_size for A in A.textures]:B.append('bloques de textura')
	return B
def _malla_bloques(add,ms):
	B=add;A=ms
	if A is _A:return
	B(A.offset,48);B(A.p1,32*A.n_sub);B(A.p2,32*A.n_faces);B(A.p3,16*len(A.vertices))
def _tramos(m,d,excluir=(),sin_tex=False):
	B=m.header;H=[]
	def A(off,size):
		A=off
		if A>0 and size>0 and A+size<=len(d):H.append((A,A+size))
	A(B.off_utx,16*B.n_utx)
	for I in m.utx:A(I.off_refs,4*I.n_refs)
	A(B.off_groups,8*B.n_groups)
	for J in m.groups:A(J.ptr_list,16*J.n_sub)
	for F in m.subgroups:A(F.ptr_list,16*F.n_parts)
	for p in m.parts:
		if p.record_off not in excluir:A(p.dl_off,p.dl_size)
	A(B.off_pbytes,(B.n_parts+15)//16*16);A(B.off_sp1,8*B.n_sp1)
	for D in m.sp1:
		A(D.off_sub,32*D.n_sub)
		for F in D.subs:A(F.off_refs,4*F.n_refs)
	for D in m.sp3:A(D.offset,64);A(D.off_refs,4*D.n_refs)
	A(B.off_sp2,64*B.n_sp2)
	for E in m.sp2:
		A(E.off_neigh,4*E.n_neigh);A(E.off_sub,16*E.n_sub);_malla_bloques(A,E.mesh)
		for O in E.submeshes:_malla_bloques(A,O.mesh)
	A(B.off_rel,80*B.n_rel)
	for K in m.rel:A(K.off_keys,32*K.n_keys)
	A(B.off_ex,80*B.n_ex)
	for L in m.ex:A(L.off_refs,4*L.n_refs)
	A(B.off_limits,LIMITS)
	if not sin_tex:
		A(B.off_tex,TEX_HDR)
		if m.textures:A(m.textures[0].entry_off,64*len(m.textures))
		for G in m.textures:A(G.pix_blk,G.pix_size);A(G.clut_blk,G.clut_size)
	H.sort();C=[]
	for(M,N)in H:
		if C and M<=C[-1][1]+UMBRAL:C[-1][1]=max(C[-1][1],N)
		else:C.append([M,N])
	if C and len(d)-C[-1][1]<UMBRAL:C[-1][1]=len(d)
	return C
def compact(m,geo=_A,tex=_A):
	e='pix';S='<I';R='clut';O=geo;L=b'\x00';O=dict(O or{});P=bytes(m.data);C=m.header;T=_tramos(m,P,set(O),tex is not _A);out=bytearray(P[:T[0][0]]if T else P[:HDR]);U,f,g=[],[],[]
	for(V,h)in T:pos=len(out)+(V-len(out))%ALIGN;out.extend(L*(pos-len(out)));U.append(V);f.append(h);g.append(pos);out.extend(P[V:h])
	Q=0
	if tex is not _A:
		from.import ctex_BT3 as G
		while len(out)%ALIGN:out+=L
		Q=len(out);W=Q+G.HEAD;out.extend(L*(G.HEAD+G.ENTRY*len(tex)));i=[];X=Y=0
		for B in tex:
			while len(out)%32:out+=L
			Z=len(out);out.extend(B[e]);a=len(out)if B[R]else 0;out.extend(B[R]);i.append((Z,a,len(B[e]),len(B[R]),X,Y,B));X+=len(B[e])>>8;Y+=G.bloques_clut(len(B[R]))
		struct.pack_into('<4i',out,Q,len(tex),W>>2,X,Y)
		for(j,(Z,a,r,s,t,u,B))in enumerate(i):F=bytearray(G.entrada(B['w'],B['h'],B['colores'],r,s,t,u));struct.pack_into('<2I',F,0,Z>>2,a>>2);out[W+G.ENTRY*j:W+G.ENTRY*(j+1)]=F
	b={}
	for(v,w)in O.items():
		while len(out)%ALIGN:out+=L
		b[v]=len(out);out.extend(w)
	def rel(v):
		if v<=0:return 0
		A=bisect.bisect_right(U,v)-1
		if A<0 or v>=f[A]:return 0
		return g[A]+(v-U[A])
	def c(dst,valor):struct.pack_into(S,out,dst,valor)
	def A(dst,valor):
		A=valor
		if A is not _A and A<0:struct.pack_into(S,out,dst,4294967295);return
		struct.pack_into(S,out,dst,rel(A)>>2)
	for k in m.utx:A(rel(k.offset)+4,k.off_refs)
	for l in m.groups:A(rel(C.off_groups+8*l.index)+4,l.ptr_list)
	for D in m.subgroups:
		A(rel(D.offset)+4,D.ptr_list)
		if D.utx_off:A(rel(D.offset)+8,D.utx_off)
	for p in m.parts:
		J=rel(p.record_off)
		if p.record_off in b:struct.pack_into(S,out,J+8,b[p.record_off]>>2)
		else:A(J+8,p.dl_off)
		A(J+12,p.rel_ptr)
	for E in m.sp1:
		A(rel(C.off_sp1+8*E.index)+4,E.off_sub)
		for D in E.subs:
			n=rel(D.offset);A(n+4,D.off_refs);A(n+8,D.rel_ptr)
			for(H,M)in enumerate(D.refs):A(rel(D.off_refs+4*H),M)
	for E in m.sp3:
		K=rel(E.offset);A(K,getattr(E,'parent',0))
		for(H,x)in enumerate(E.children):A(K+4+4*H,x)
		A(K+60,E.off_refs)
		for(H,M)in enumerate(E.refs):A(rel(E.off_refs+4*H),M)
	def o(ms):
		B=ms
		if B is _A:return
		C=rel(B.offset)
		for(D,E)in enumerate((B.p0,B.p1,B.p2,B.p3)):A(C+8+4*D,E)
	for I in m.sp2:
		F=rel(I.offset);A(F+4,I.off_mesh);o(I.mesh);A(F+12,I.off_neigh);A(F+24,I.off_sub)
		for(d,q)in enumerate(I.submeshes):A(rel(I.off_sub+16*d)+8,q.off_mesh);o(q.mesh)
	for J in m.rel:A(rel(J.offset)+68,J.off_keys)
	for N in m.ex:
		K=rel(N.offset)
		for(d,D)in enumerate(N.slots):A(K+12+4*d,D)
		A(K+40,N.off_refs)
		for(H,M)in enumerate(N.refs):A(rel(N.off_refs+4*H),M)
	if tex is _A and m.textures:
		A(rel(C.off_tex)+4,m.textures[0].entry_off)
		for B in m.textures:
			F=rel(B.entry_off);A(F,B.pix_blk)
			if B.clut_size:A(F+4,B.clut_blk)
	for(y,z)in((20,C.off_utx),(28,C.off_groups),(36,C.off_sp1),(44,C.off_pbytes),(52,C.off_rel),(60,C.off_sp2),(64,C.off_limits),(72,C.off_ex),(80,C.off_sp3),(84,C.off_tex)):c(y,rel(z)>>2)
	if tex is not _A:c(84,Q>>2)
	if m.subgroups:
		base=rel(m.subgroups[-1].ptr_list)>>2;A0=base&4294967040|128
		for p in m.parts:c(rel(p.record_off)+4,A0)
	while len(out)%ALIGN:out+=L
	return bytes(out)
def cobertura(m):
	E=b'\x01';A=m.data;B=bytearray(len(A))
	for(C,D)in _tramos(m,A):B[C:D]=E*(D-C)
	B[0:HDR]=E*HDR;F=[C for C in range(len(A))if not B[C]and A[C]];return sum(B)/max(1,len(A)),len(F)
