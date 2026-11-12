import bisect,struct
from.import destructibles
from.builder import _pad,_strip_tag
HDR=100
UMBRAL=256
TEX_HDR=32
LIMITS=16
def _colgantes(mp):
	A=mp;B={s.offset for n in A.sp1 for s in n.subs};rel={t.offset for t in A.rel};n=0
	for x in A.ex:n+=sum(1 for s in x.slots if s and s not in B);n+=sum(1 for r in x.refs if r and r not in B)
	for C in A.sp3:n+=sum(1 for r in C.refs if r not in B)
	for C in A.sp1:n+=sum(1 for s in C.subs if s.rel_ptr and s.rel_ptr not in rel)
	return n
def dead_refs(m):A={s.offset for n in m.sp1 for s in n.subs};return sum(1 for B in m.sp3 for r in B.refs if r not in A)
def repair_octree(m):
	D={s.offset for n in m.sp1 for s in n.subs};out=bytearray(m.data);C=0
	for A in m.sp3:
		if not A.n_refs:continue
		B=[r for r in A.refs if r in D]
		if len(B)==A.n_refs:continue
		C+=A.n_refs-len(B)
		for i in range(A.n_refs):E=B[i]if i<len(B)else 0;struct.pack_into('<i',out,A.off_refs+4*i,E)
		struct.pack_into('<i',out,A.offset+56,len(B))
	return bytes(out),C
def verify(m,otro):
	A=otro;B=[]
	if _colgantes(A)>_colgantes(m):B.append('punteros colgantes')
	if len(A.sp3)!=len(m.sp3)or sum(n.n_refs for n in A.sp3)!=sum(n.n_refs for n in m.sp3):B.append('octree')
	if len(A.parts)!=len(m.parts):B.append('partes')
	if len(A.textures)!=len(m.textures):B.append('texturas')
	if[g.n_parts for g in A.groups]!=[g.n_parts for g in m.groups]:B.append('grupos')
	if len(A.sp2)!=len(m.sp2)or len(A.rel)!=len(m.rel)or len(A.ex)!=len(m.ex):B.append('bloques')
	if len(A.anomalies)>len(m.anomalies):B.append('anomalías')
	if len(destructibles.check(A))>len(destructibles.check(m)):B.append('destructibles')
	a=[(p.tex_index,p.dl_size)for p in m.parts];b=[(p.tex_index,p.dl_size)for p in A.parts]
	if a!=b:B.append('registros de parte')
	for(x,y)in zip(m.parts,A.parts):
		if[v.raw_pos for s in x.dl.strips for v in s.vertices]!=[v.raw_pos for s in y.dl.strips for v in s.vertices]:B.append('geometría');break
	return B
def _malla_bloques(add,ms):
	B=add;A=ms
	if A is None:return
	B(A.offset,48);B(A.p1,32*A.n_sub);B(A.p2,32*A.n_faces);B(A.p3,16*len(A.vertices))
def _tramos(m,d):
	B=m.header;v=[]
	def A(off,size):
		A=off
		if A>0 and size>0 and A+size<=len(d):v.append((A,A+size))
	A(B.off_tex,TEX_HDR);A(m.tex_header[1],96*len(m.textures))
	for t in m.textures:A(t.pix_off,t.pix_size);A(t.clut_off,t.clut_size)
	A(B.off_tex_aux,16*len(m.textures));A(B.off_groups,8*B.n_groups)
	for g in m.groups:A(g.ptr_list,4*g.n_parts)
	for p in m.parts:A(p.record_off,32);A(p.dl_off,p.dl_size)
	A(B.off_sp1,20*B.n_sp1)
	for C in m.sp1:
		A(C.off_sub,32*C.n_sub);A(C.off_sec,4*C.sec_count)
		for s in C.subs:A(s.off_refs,4*s.n_refs)
	for C in m.sp3:A(C.offset,64);A(C.off_refs,4*C.n_refs)
	A(B.off_sp2,64*B.n_sp2)
	for z in m.sp2:
		A(z.off_neigh,4*z.n_neigh);A(z.off_sub,16*z.n_sub);_malla_bloques(A,z.mesh)
		for E in z.submeshes:_malla_bloques(A,E.mesh)
	A(B.off_rel,80*B.n_rel)
	for r in m.rel:A(r.off_keys,32*r.n_keys)
	A(B.off_ex,80*B.n_ex)
	for x in m.ex:A(x.off_refs,4*x.n_refs)
	A(B.off_limits,LIMITS);v.sort();D=[]
	for(a,b)in v:
		if D and a<=D[-1][1]+UMBRAL:D[-1][1]=max(D[-1][1],b)
		else:D.append([a,b])
	if D and len(d)-D[-1][1]<UMBRAL:D[-1][1]=len(d)
	return D
def compact(m):
	C,Q=_strip_tag(m.data);C=bytes(C);B=m.header;G=_tramos(m,C);out=bytearray(C[:G[0][0]]if G else C[:HDR]);H,fin,I=[],[],[]
	for(a,b)in G:pos=len(out)+(a-len(out))%16;out.extend(b'\x00'*(pos-len(out)));H.append(a);fin.append(b);I.append(pos);out.extend(C[a:b])
	def rel(v):
		if v<=0:return 0
		i=bisect.bisect_right(H,v)-1
		if i<0 or v>=fin[i]:return 0
		return I[i]+(v-H[i])
	def w(dst,valor):struct.pack_into('<i',out,dst,valor)
	w(rel(B.off_tex)+4,rel(m.tex_header[1])>>2);M=m.tex_header[1]
	for(i,t)in enumerate(m.textures):
		e=rel(M+96*i);w(e,rel(t.pix_off)>>2)
		if t.clut_size:w(e+4,rel(t.clut_off)>>2)
	for g in m.groups:
		w(rel(B.off_groups+8*g.index+4),rel(g.ptr_list))
		for(E,p)in enumerate(g.parts):w(rel(g.ptr_list+4*E),rel(p.record_off))
	for p in m.parts:r=rel(p.record_off);w(r+8,rel(p.dl_off));w(r+20,rel(p.dl_off)+p.dl_size)
	for A in m.sp1:
		e=rel(B.off_sp1+20*A.index);w(e+8,rel(A.off_sub));w(e+16,rel(A.off_sec))
		for s in A.subs:
			J=rel(s.offset);w(J+8,rel(s.off_refs));w(J+28,rel(s.rel_ptr))
			for(k,D)in enumerate(s.refs):w(rel(s.off_refs+4*k),rel(D))
		if A.sec_count:
			N=struct.unpack_from('<%di'%A.sec_count,C,A.off_sec)
			for(k,D)in enumerate(N):w(rel(A.off_sec+4*k),rel(D))
	for A in m.sp3:
		F=rel(A.offset);struct.pack_into('<8i',out,F,*[rel(A)for A in A.children]);w(F+60,rel(A.off_refs))
		for(k,D)in enumerate(A.refs):w(rel(A.off_refs+4*k),rel(D))
	def K(ms):
		A=ms
		if A is None:return
		B=rel(A.offset);struct.pack_into('<4i',out,B+8,rel(A.p0)>>2,rel(A.p1)>>2,rel(A.p2)>>2,rel(A.p3)>>2)
	for z in m.sp2:
		e=rel(z.offset);w(e+4,rel(z.off_mesh));w(e+12,rel(z.off_neigh));w(e+24,rel(z.off_sub));K(z.mesh)
		for(E,L)in enumerate(z.submeshes):w(rel(z.off_sub+16*E)+8,rel(L.off_mesh));K(L.mesh)
	for r in m.rel:w(rel(r.offset)+68,rel(r.off_keys))
	for x in m.ex:
		F=rel(x.offset)
		for(E,s)in enumerate(x.slots):w(F+12+4*E,rel(s))
		w(F+40,rel(x.off_refs))
		for(k,D)in enumerate(x.refs):w(rel(x.off_refs+4*k),rel(D))
	for(O,P)in((12,B.off_parts),(20,B.off_sp1),(28,B.off_tex_aux),(36,B.off_groups),(40,B.off_sp3),(44,B.off_tex),(72,B.off_rel),(80,B.off_sp2),(84,B.off_limits),(92,B.off_ex)):w(O,rel(P))
	struct.pack_into('<2i',out,60,0,0);_pad(out);return bytes(out)
