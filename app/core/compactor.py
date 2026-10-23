import bisect,struct
from.import destructibles
from.builder import _pad,_strip_tag
HDR=100
UMBRAL=256
TEX_HDR=32
LIMITS=16
def _colgantes(mp):
	A=mp;C={B.offset for A in A.sp1 for B in A.subs};rel={A.offset for A in A.rel};B=0
	for E in A.ex:B+=sum(1 for A in E.slots if A and A not in C);B+=sum(1 for A in E.refs if A and A not in C)
	for D in A.sp3:B+=sum(1 for A in D.refs if A not in C)
	for D in A.sp1:B+=sum(1 for A in D.subs if A.rel_ptr and A.rel_ptr not in rel)
	return B
def dead_refs(m):A={B.offset for A in m.sp1 for B in A.subs};return sum(1 for B in m.sp3 for C in B.refs if C not in A)
def repair_octree(m):
	E={B.offset for A in m.sp1 for B in A.subs};out=bytearray(m.data);D=0
	for A in m.sp3:
		if not A.n_refs:continue
		B=[A for A in A.refs if A in E]
		if len(B)==A.n_refs:continue
		D+=A.n_refs-len(B)
		for C in range(A.n_refs):F=B[C]if C<len(B)else 0;struct.pack_into('<i',out,A.off_refs+4*C,F)
		struct.pack_into('<i',out,A.offset+56,len(B))
	return bytes(out),D
def verify(m,otro):
	A=otro;B=[]
	if _colgantes(A)>_colgantes(m):B.append('punteros colgantes')
	if len(A.sp3)!=len(m.sp3)or sum(A.n_refs for A in A.sp3)!=sum(A.n_refs for A in m.sp3):B.append('octree')
	if len(A.parts)!=len(m.parts):B.append('partes')
	if len(A.textures)!=len(m.textures):B.append('texturas')
	if[A.n_parts for A in A.groups]!=[A.n_parts for A in m.groups]:B.append('grupos')
	if len(A.sp2)!=len(m.sp2)or len(A.rel)!=len(m.rel)or len(A.ex)!=len(m.ex):B.append('bloques')
	if len(A.anomalies)>len(m.anomalies):B.append('anomalías')
	if len(destructibles.check(A))>len(destructibles.check(m)):B.append('destructibles')
	C=[(p.tex_index,p.dl_size)for p in m.parts];D=[(p.tex_index,p.dl_size)for p in A.parts]
	if C!=D:B.append('registros de parte')
	for(E,F)in zip(m.parts,A.parts):
		if[B.raw_pos for A in E.dl.strips for B in A.vertices]!=[B.raw_pos for A in F.dl.strips for B in A.vertices]:B.append('geometría');break
	return B
def _malla_bloques(add,ms):
	B=add;A=ms
	if A is None:return
	B(A.offset,48);B(A.p1,32*A.n_sub);B(A.p2,32*A.n_faces);B(A.p3,16*len(A.vertices))
def _tramos(m,d):
	B=m.header;G=[]
	def A(off,size):
		A=off
		if A>0 and size>0 and A+size<=len(d):G.append((A,A+size))
	A(B.off_tex,TEX_HDR);A(m.tex_header[1],96*len(m.textures))
	for F in m.textures:A(F.pix_off,F.pix_size);A(F.clut_off,F.clut_size)
	A(B.off_tex_aux,16*len(m.textures));A(B.off_groups,8*B.n_groups)
	for H in m.groups:A(H.ptr_list,4*H.n_parts)
	for p in m.parts:A(p.record_off,32);A(p.dl_off,p.dl_size)
	A(B.off_sp1,20*B.n_sp1)
	for C in m.sp1:
		A(C.off_sub,32*C.n_sub);A(C.off_sec,4*C.sec_count)
		for I in C.subs:A(I.off_refs,4*I.n_refs)
	for C in m.sp3:A(C.offset,64);A(C.off_refs,4*C.n_refs)
	A(B.off_sp2,64*B.n_sp2)
	for E in m.sp2:
		A(E.off_neigh,4*E.n_neigh);A(E.off_sub,16*E.n_sub);_malla_bloques(A,E.mesh)
		for N in E.submeshes:_malla_bloques(A,N.mesh)
	A(B.off_rel,80*B.n_rel)
	for J in m.rel:A(J.off_keys,32*J.n_keys)
	A(B.off_ex,80*B.n_ex)
	for K in m.ex:A(K.off_refs,4*K.n_refs)
	A(B.off_limits,LIMITS);G.sort();D=[]
	for(L,M)in G:
		if D and L<=D[-1][1]+UMBRAL:D[-1][1]=max(D[-1][1],M)
		else:D.append([L,M])
	if D and len(d)-D[-1][1]<UMBRAL:D[-1][1]=len(d)
	return D
def compact(m):
	E,d=_strip_tag(m.data);E=bytes(E);C=m.header;O=_tramos(m,E);out=bytearray(E[:O[0][0]]if O else E[:HDR]);P,S,T=[],[],[]
	for(Q,U)in O:pos=len(out)+(Q-len(out))%16;out.extend(b'\x00'*(pos-len(out)));P.append(Q);S.append(U);T.append(pos);out.extend(E[Q:U])
	def rel(v):
		if v<=0:return 0
		A=bisect.bisect_right(P,v)-1
		if A<0 or v>=S[A]:return 0
		return T[A]+(v-P[A])
	def A(dst,valor):struct.pack_into('<i',out,dst,valor)
	A(rel(C.off_tex)+4,rel(m.tex_header[1])>>2);Y=m.tex_header[1]
	for(Z,R)in enumerate(m.textures):
		D=rel(Y+96*Z);A(D,rel(R.pix_off)>>2)
		if R.clut_size:A(D+4,rel(R.clut_off)>>2)
	for N in m.groups:
		A(rel(C.off_groups+8*N.index+4),rel(N.ptr_list))
		for(J,p)in enumerate(N.parts):A(rel(N.ptr_list+4*J),rel(p.record_off))
	for p in m.parts:K=rel(p.record_off);A(K+8,rel(p.dl_off));A(K+20,rel(p.dl_off)+p.dl_size)
	for B in m.sp1:
		D=rel(C.off_sp1+20*B.index);A(D+8,rel(B.off_sub));A(D+16,rel(B.off_sec))
		for F in B.subs:
			V=rel(F.offset);A(V+8,rel(F.off_refs));A(V+28,rel(F.rel_ptr))
			for(G,H)in enumerate(F.refs):A(rel(F.off_refs+4*G),rel(H))
		if B.sec_count:
			a=struct.unpack_from('<%di'%B.sec_count,E,B.off_sec)
			for(G,H)in enumerate(a):A(rel(B.off_sec+4*G),rel(H))
	for B in m.sp3:
		L=rel(B.offset);struct.pack_into('<8i',out,L,*[rel(A)for A in B.children]);A(L+60,rel(B.off_refs))
		for(G,H)in enumerate(B.refs):A(rel(B.off_refs+4*G),rel(H))
	def W(ms):
		A=ms
		if A is None:return
		B=rel(A.offset);struct.pack_into('<4i',out,B+8,rel(A.p0)>>2,rel(A.p1)>>2,rel(A.p2)>>2,rel(A.p3)>>2)
	for I in m.sp2:
		D=rel(I.offset);A(D+4,rel(I.off_mesh));A(D+12,rel(I.off_neigh));A(D+24,rel(I.off_sub));W(I.mesh)
		for(J,X)in enumerate(I.submeshes):A(rel(I.off_sub+16*J)+8,rel(X.off_mesh));W(X.mesh)
	for K in m.rel:A(rel(K.offset)+68,rel(K.off_keys))
	for M in m.ex:
		L=rel(M.offset)
		for(J,F)in enumerate(M.slots):A(L+12+4*J,rel(F))
		A(L+40,rel(M.off_refs))
		for(G,H)in enumerate(M.refs):A(rel(M.off_refs+4*G),rel(H))
	for(b,c)in((12,C.off_parts),(20,C.off_sp1),(28,C.off_tex_aux),(36,C.off_groups),(40,C.off_sp3),(44,C.off_tex),(72,C.off_rel),(80,C.off_sp2),(84,C.off_limits),(92,C.off_ex)):A(b,rel(c))
	struct.pack_into('<2i',out,60,0,0);_pad(out);return bytes(out)
