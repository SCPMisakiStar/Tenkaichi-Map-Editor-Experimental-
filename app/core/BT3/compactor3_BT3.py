_A=None
import bisect,struct
from.import bma3_BT3 as bma3
HDR=bma3.HDR_SIZE
UMBRAL=256
ALIGN=64
TEX_HDR=32
LIMITS=16
def _colgantes(m):
	A={s.offset for n in m.sp1 for s in n.subs};rel={t.offset for t in m.rel};C={p.record_off for p in m.parts};n=0
	for x in m.ex:n+=sum(1 for s in x.slots if s>0 and s not in A);n+=sum(1 for r in x.refs if r>0 and r not in A)
	for B in m.sp3:n+=sum(1 for r in B.refs if r>0 and r not in A)
	for B in m.sp1:
		for s in B.subs:
			if s.rel_ptr and s.rel_ptr not in rel:n+=1
			n+=sum(1 for r in s.refs if r>0 and r not in C)
	n+=sum(1 for p in m.parts if p.rel_ptr and p.rel_ptr not in rel);return n
def verify(m,otro):
	A=otro;B=[]
	if _colgantes(A)>_colgantes(m):B.append('punteros colgantes')
	if len(A.parts)!=len(m.parts):B.append('partes')
	if[g.n_parts for g in A.groups]!=[g.n_parts for g in m.groups]:B.append('grupos')
	if[s.tex_index for s in A.subgroups]!=[s.tex_index for s in m.subgroups]:B.append('sub-grupos')
	if len(A.textures)!=len(m.textures):B.append('texturas')
	if len(A.sp3)!=len(m.sp3)or sum(n.n_refs for n in A.sp3)!=sum(n.n_refs for n in m.sp3):B.append('octree')
	if len(A.sp2)!=len(m.sp2)or len(A.rel)!=len(m.rel)or len(A.ex)!=len(m.ex)or len(A.sp1)!=len(m.sp1):B.append('bloques')
	if len(A.anomalies)>len(m.anomalies):B.append('anomalías')
	a=[(p.tex_index,p.dl_size,p.flags)for p in m.parts];b=[(p.tex_index,p.dl_size,p.flags)for p in A.parts]
	if a!=b:B.append('registros de parte')
	for(x,y)in zip(m.parts,A.parts):
		if x.dl is _A or y.dl is _A:continue
		a=[v.raw_pos for s in x.dl.strips for v in s.vertices];b=[v.raw_pos for s in y.dl.strips for v in s.vertices]
		if len(a)!=len(b)or any(abs(p-q)>.001 for(A,B)in zip(a,b)for(p,q)in zip(A,B)):B.append('geometría');break
	C=[f.idx for z in m.sp2 for A in[z.mesh]+[s.mesh for s in z.submeshes]if A for f in A.faces];D=[f.idx for z in A.sp2 for A in[z.mesh]+[s.mesh for s in z.submeshes]if A for f in A.faces]
	if C!=D:B.append('colisión')
	if[t.pix_size for t in m.textures]!=[t.pix_size for t in A.textures]:B.append('bloques de textura')
	return B
def _malla_bloques(add,ms):
	B=add;A=ms
	if A is _A:return
	B(A.offset,48);B(A.p1,32*A.n_sub);B(A.p2,32*A.n_faces);B(A.p3,16*len(A.vertices))
def _tramos(m,d,excluir=(),sin_tex=False):
	B=m.header;v=[]
	def A(off,size):
		A=off
		if A>0 and size>0 and A+size<=len(d):v.append((A,A+size))
	A(B.off_utx,16*B.n_utx)
	for E in m.utx:A(E.off_refs,4*E.n_refs)
	A(B.off_groups,8*B.n_groups)
	for g in m.groups:A(g.ptr_list,16*g.n_sub)
	for s in m.subgroups:A(s.ptr_list,16*s.n_parts)
	for p in m.parts:
		if p.record_off not in excluir:A(p.dl_off,p.dl_size)
	A(B.off_pbytes,(B.n_parts+15)//16*16);A(B.off_sp1,8*B.n_sp1)
	for D in m.sp1:
		A(D.off_sub,32*D.n_sub)
		for s in D.subs:A(s.off_refs,4*s.n_refs)
	for D in m.sp3:A(D.offset,64);A(D.off_refs,4*D.n_refs)
	A(B.off_sp2,64*B.n_sp2)
	for z in m.sp2:
		A(z.off_neigh,4*z.n_neigh);A(z.off_sub,16*z.n_sub);_malla_bloques(A,z.mesh)
		for F in z.submeshes:_malla_bloques(A,F.mesh)
	A(B.off_rel,80*B.n_rel)
	for r in m.rel:A(r.off_keys,32*r.n_keys)
	A(B.off_ex,80*B.n_ex)
	for x in m.ex:A(x.off_refs,4*x.n_refs)
	A(B.off_limits,LIMITS)
	if not sin_tex:
		A(B.off_tex,TEX_HDR)
		if m.textures:A(m.textures[0].entry_off,64*len(m.textures))
		for t in m.textures:A(t.pix_blk,t.pix_size);A(t.clut_blk,t.clut_size)
	v.sort();C=[]
	for(a,b)in v:
		if C and a<=C[-1][1]+UMBRAL:C[-1][1]=max(C[-1][1],b)
		else:C.append([a,b])
	if C and len(d)-C[-1][1]<UMBRAL:C[-1][1]=len(d)
	return C
def compact(m,geo=_A,tex=_A):
	V='pix';L='<I';K='clut';H=geo;F=b'\x00';H=dict(H or{});I=bytes(m.data);B=m.header;M=_tramos(m,I,set(H),tex is not _A);out=bytearray(I[:M[0][0]]if M else I[:HDR]);N,fin,W=[],[],[]
	for(a,b)in M:pos=len(out)+(a-len(out))%ALIGN;out.extend(F*(pos-len(out)));N.append(a);fin.append(b);W.append(pos);out.extend(I[a:b])
	J=0
	if tex is not _A:
		from.import ctex_BT3 as D
		while len(out)%ALIGN:out+=F
		J=len(out);O=J+D.HEAD;out.extend(F*(D.HEAD+D.ENTRY*len(tex)));X=[];P=Q=0
		for t in tex:
			while len(out)%32:out+=F
			R=len(out);out.extend(t[V]);S=len(out)if t[K]else 0;out.extend(t[K]);X.append((R,S,len(t[V]),len(t[K]),P,Q,t));P+=len(t[V])>>8;Q+=D.bloques_clut(len(t[K]))
		struct.pack_into('<4i',out,J,len(tex),O>>2,P,Q)
		for(i,(R,S,f,h,j,l,t))in enumerate(X):e=bytearray(D.entrada(t['w'],t['h'],t['colores'],f,h,j,l));struct.pack_into('<2I',e,0,R>>2,S>>2);out[O+D.ENTRY*i:O+D.ENTRY*(i+1)]=e
	T={}
	for(n,o)in H.items():
		while len(out)%ALIGN:out+=F
		T[n]=len(out);out.extend(o)
	def rel(v):
		if v<=0:return 0
		i=bisect.bisect_right(N,v)-1
		if i<0 or v>=fin[i]:return 0
		return W[i]+(v-N[i])
	def w(dst,valor):struct.pack_into(L,out,dst,valor)
	def A(dst,valor):
		A=valor
		if A is not _A and A<0:struct.pack_into(L,out,dst,4294967295);return
		struct.pack_into(L,out,dst,rel(A)>>2)
	for Y in m.utx:A(rel(Y.offset)+4,Y.off_refs)
	for g in m.groups:A(rel(B.off_groups+8*g.index)+4,g.ptr_list)
	for s in m.subgroups:
		A(rel(s.offset)+4,s.ptr_list)
		if s.utx_off:A(rel(s.offset)+8,s.utx_off)
	for p in m.parts:
		r=rel(p.record_off)
		if p.record_off in T:struct.pack_into(L,out,r+8,T[p.record_off]>>2)
		else:A(r+8,p.dl_off)
		A(r+12,p.rel_ptr)
	for C in m.sp1:
		A(rel(B.off_sp1+8*C.index)+4,C.off_sub)
		for s in C.subs:
			Z=rel(s.offset);A(Z+4,s.off_refs);A(Z+8,s.rel_ptr)
			for(k,G)in enumerate(s.refs):A(rel(s.off_refs+4*k),G)
	for C in m.sp3:
		E=rel(C.offset);A(E,getattr(C,'parent',0))
		for(k,q)in enumerate(C.children):A(E+4+4*k,q)
		A(E+60,C.off_refs)
		for(k,G)in enumerate(C.refs):A(rel(C.off_refs+4*k),G)
	def c(ms):
		B=ms
		if B is _A:return
		C=rel(B.offset)
		for(k,D)in enumerate((B.p0,B.p1,B.p2,B.p3)):A(C+8+4*k,D)
	for z in m.sp2:
		e=rel(z.offset);A(e+4,z.off_mesh);c(z.mesh);A(e+12,z.off_neigh);A(e+24,z.off_sub)
		for(U,d)in enumerate(z.submeshes):A(rel(z.off_sub+16*U)+8,d.off_mesh);c(d.mesh)
	for r in m.rel:A(rel(r.offset)+68,r.off_keys)
	for x in m.ex:
		E=rel(x.offset)
		for(U,s)in enumerate(x.slots):A(E+12+4*U,s)
		A(E+40,x.off_refs)
		for(k,G)in enumerate(x.refs):A(rel(x.off_refs+4*k),G)
	if tex is _A and m.textures:
		A(rel(B.off_tex)+4,m.textures[0].entry_off)
		for t in m.textures:
			e=rel(t.entry_off);A(e,t.pix_blk)
			if t.clut_size:A(e+4,t.clut_blk)
	for(u,v)in((20,B.off_utx),(28,B.off_groups),(36,B.off_sp1),(44,B.off_pbytes),(52,B.off_rel),(60,B.off_sp2),(64,B.off_limits),(72,B.off_ex),(80,B.off_sp3),(84,B.off_tex)):w(u,rel(v)>>2)
	if tex is not _A:w(84,J>>2)
	if m.subgroups:
		base=rel(m.subgroups[-1].ptr_list)>>2;y=base&4294967040|128
		for p in m.parts:w(rel(p.record_off)+4,y)
	while len(out)%ALIGN:out+=F
	return bytes(out)
def cobertura(m):
	C=b'\x01';A=m.data;B=bytearray(len(A))
	for(a,b)in _tramos(m,A):B[a:b]=C*(b-a)
	B[0:HDR]=C*HDR;D=[i for i in range(len(A))if not B[i]and A[i]];return sum(B)/max(1,len(A)),len(D)
