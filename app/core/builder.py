_d='campos'
_c='anim'
_b='nuevo'
_a='b2c'
_Z='b2b'
_Y='b2a'
_X='aux'
_W='orden'
_V=b'\x00'
_U='colors'
_T='height'
_S='width'
_R=True
_Q='<%di'
_P='sub'
_O='<8i'
_N='prof'
_M='hijos'
_L='<4i'
_K='<4f'
_J='tex'
_I=.0
_H='dl'
_G='c'
_F='node'
_E='<2i'
_D='src'
_C='refs'
_B='<i'
_A=None
import struct,numpy as np
from.import geometry
ALIGN=16
TAG=b'BMA7EDIT'
NODE_SIZE=64
SUB_SIZE=32
REC_SIZE=32
MAX_DEPTH=5
def _pad(buf):
	A=buf;B=len(A)%ALIGN
	if B:A.extend(_V*(ALIGN-B))
	return len(A)
def _dl_bytes(m,part):A=part;return bytes(m.data[A.dl_off:A.dl_off+A.dl_size])
def node_map(m):
	A={}
	for B in m.sp1:
		for C in B.subs:
			for D in C.refs:A[D]=B.index
	return A
def sub_map(m):
	A={}
	for B in m.sp1:
		for(C,D)in enumerate(B.subs):
			for(E,F)in enumerate(D.refs):A[F]=B.index,C,E
	return A
def group_nodes(m):
	A={};C=node_map(m)
	for p in m.parts:
		B=C.get(p.record_off)
		if B is not _A:A.setdefault(p.group,B)
	return A
RESERVADOS=4,7
def node_for(m,group):
	A=group;B=[A for A in range(len(m.sp1))if A not in RESERVADOS]
	if 0<=A<len(B):return B[A]
	C=group_nodes(m);return C.get(A,A)
def reparent(m,keys,destino):
	F=set(keys);A=plan_from(m);G=node_for(m,destino);D=[]
	for(B,H)in enumerate(A):
		I=node_for(m,B);E=[]
		for(J,C)in enumerate(H):
			if(B,J)in F and B!=destino:
				if C.get(_F)==I:C[_F]=G
				D.append(C)
			else:E.append(C)
		A[B]=E
	A[destino].extend(D);return build(m,A),len(D)
def plan_from(m):
	D=node_map(m);E=sub_map(m);B=[]
	for F in m.groups:
		C=[]
		for p in F.parts:A=E.get(p.record_off);C.append({_D:p,_H:_A,_J:p.tex_index,_F:D.get(p.record_off),_P:(A[0],A[1])if A else _A,_W:A[2]if A else _A})
		B.append(C)
	return B
def assign_sub(m,keys,node,sub_index):
	B=sub_index;destino=set(keys);C=plan_from(m);D=0
	for(E,F)in enumerate(C):
		for(G,A)in enumerate(F):
			if(E,G)in destino:A[_F]=node;A[_P]=_A if B is _A else(node,B);A[_W]=_A;D+=1
	return build(m,C),D
def _sphere_bytes(parts,previa=_A):
	B=previa;A=geometry.sphere_of(parts)
	if A is _A:A=tuple(B)if B else(_I,_I,_I,_I)
	return struct.pack(_K,*A)
def _octree(entradas,centro,lado):
	G={_G:np.asarray(centro,dtype=np.float64),'s':float(lado),_M:[_A]*8,_C:[],_N:0}
	for(C,J,K)in entradas:
		A=G;C=np.asarray(C,dtype=np.float64)
		while A[_N]<MAX_DEPTH:
			H=A['s']*.25;F=0;D=np.empty(3)
			for B in range(3):
				if C[B]>A[_G][B]:D[B]=A[_G][B]+H;F|=1<<B
				else:D[B]=A[_G][B]-H
			I=A['s']*.5
			if not np.all(np.abs(C-D)+J<=I*.5):break
			E=A[_M][F]
			if E is _A:E={_G:D,'s':I,_M:[_A]*8,_C:[],_N:A[_N]+1};A[_M][F]=E
			A=E
		A[_C].append(K)
	return G
def _emit_octree(buf,raiz):
	B=buf
	def D(nodo):
		A=nodo;E=[]
		for F in A[_M]:E.append(D(F)if F is not _A else 0)
		G=0
		if A[_C]:_pad(B);G=len(B);B.extend(struct.pack(_Q%len(A[_C]),*A[_C]))
		_pad(B);H=len(B);C=bytearray(NODE_SIZE);struct.pack_into(_O,C,0,*E);struct.pack_into(_K,C,32,float(A[_G][0]),float(A[_G][1]),float(A[_G][2]),A['s']);struct.pack_into(_E,C,48,0,A[_N]);struct.pack_into(_E,C,56,len(A[_C]),G);B.extend(C);return H
	return D(raiz)
def _nodo_destino(por,raiz,cen,rad):
	B=raiz
	while _R:
		C=_A
		for D in B.children:
			A=por.get(D)if D else _A
			if A is _A:continue
			E=A.floats[3]*.5
			if all(abs(cen[B]-A.floats[B])+rad<=E for B in range(3)):C=A;break
		if C is _A:return B
		B=C
def _reemitir_octree(buf,m,sub_nueva,nuevos):
	F=sub_nueva;B=buf;G={A.offset:A for A in m.sp3};A=m.sp3[0];extra={}
	for(D,E,I)in nuevos:extra.setdefault(_nodo_destino(G,A,D,E).offset,[]).append(I)
	C={}
	def H(off):
		A=off
		if A in C:return C[A]
		D=G.get(A)
		if D is _A:return 0
		C[A]=0;J=[H(A)if A else 0 for A in D.children];refs=[F[A]for A in D.refs if A in F];refs.extend(extra.get(A,[]));I=0
		if refs:_pad(B);I=len(B);B.extend(struct.pack(_Q%len(refs),*refs))
		_pad(B);pos=len(B);E=bytearray(m.data[A:A+NODE_SIZE]);struct.pack_into(_O,E,0,*J);struct.pack_into(_E,E,56,len(refs),I);B.extend(E);C[A]=pos;return pos
	return H(A.offset)
PALETAS=8,16,32,64,128,256
def pix_bytes(w,h,colores):return w*h//2 if colores<=16 else w*h
def _vram_blocks(w,h,colores):A=colores;return pix_bytes(w,h,A)>>8,max(1,A*4//64)
def replace_texture(m,index,img,width,height,colors):
	C=height;H,I=encode_texture(img,width,C,colors);A,N=_strip_tag(m.data);_pad(A);K=len(A);A.extend(H);_pad(A);L=len(A);A.extend(I);_pad(A);M=len(A);D=E=0
	for J in m.textures:
		B=bytearray(_tex_entry(m,J.index))
		if J.index==index:F,G=_vram_blocks(width,C,colors);struct.pack_into('<6i',B,0,K>>2,L>>2,len(H),len(I),F,G);struct.pack_into(_B,B,24,width>>7);B[40]=max(0,C.bit_length()-1);B[41]=max(0,width.bit_length()-1);B[43]=8 if colors<=16 else 9
		F=struct.unpack_from(_B,B,16)[0];G=struct.unpack_from(_B,B,20)[0];struct.pack_into(_E,B,32,D,E);D+=F;E+=G;A.extend(B)
	struct.pack_into(_L,A,m.header.off_tex,len(m.textures),M>>2,D,E);_write_tag(A,_A);return bytes(A)
def encode_texture(img,width,height,colors):
	C='RGBA';B=height;A=img;from..tools.tex_viewer import _encode as D;from..core.textures import PSP_ALPHA as E
	if A.size!=(width,B):A=A.convert(C).resize((width,B))
	F=4 if colors<=16 else 8;G,H=D(A.convert(C),colors,F,E);return G,H
def new_texture(m,width,height,colors,img):A=height;B,C=encode_texture(img,width,A,colors);D={_S:width,_T:A,_U:colors,_X:[0,128,0,128],_Y:0,_Z:8 if colors==16 else 9,_a:256};return add_texture(m,D,B,C)
def add_texture(m,info,pix,clut):
	C=info;A,U=_strip_tag(m.data);E,J,K=int(C[_S]),int(C[_T]),int(C[_U]);_pad(A);Q=len(A);A.extend(pix);_pad(A);R=len(A);A.extend(clut);_pad(A);L=m.tex_header[1];D=m.header.n_tex;M=len(A);A.extend(m.data[L:L+96*D]);F=G=0
	for S in range(D):N=M+96*S;F+=struct.unpack_from(_B,A,N+16)[0];G+=struct.unpack_from(_B,A,N+20)[0]
	O,P=_vram_blocks(E,J,K);B=bytearray(96);struct.pack_into(_O,B,0,Q>>2,R>>2,len(pix),len(clut),O,P,E>>7,0);struct.pack_into(_E,B,32,F,G);B[40]=max(0,J.bit_length()-1);B[41]=max(0,E.bit_length()-1);B[42]=int(C.get(_Y,0));B[43]=int(C.get(_Z,8 if K==16 else 9));struct.pack_into(_B,B,44,int(C.get(_a,256)));struct.pack_into('>2i',B,48,0,-1);B[56:64]=b'\xff'*8;A.extend(B);_pad(A);T=len(A);H=m.header.off_tex_aux
	if H>0:A.extend(m.data[H:H+16*D])
	else:A.extend(_V*16*D)
	I=list(C.get(_X)or[0,128,0,128])
	while len(I)<4:I.append(0)
	A.extend(struct.pack(_L,*I[:4]));struct.pack_into(_L,A,m.header.off_tex,D+1,M>>2,F+O,G+P);struct.pack_into(_B,A,24,D+1);struct.pack_into(_B,A,28,T);_write_tag(A,_A);return bytes(A),D
def set_textures(m,entradas):
	Q='clut';P='pix';D=entradas;A,T=_strip_tag(m.data);K=[]
	for B in D:_pad(A);E=len(A);A.extend(B[P]);_pad(A);F=len(A);A.extend(B[Q]);K.append((E,F))
	_pad(A);R=len(A);G=H=0
	for((E,F),B)in zip(K,D):I,L,M=int(B[_S]),int(B[_T]),int(B[_U]);N,O=_vram_blocks(I,L,M);C=bytearray(96);struct.pack_into(_O,C,0,E>>2,F>>2,len(B[P]),len(B[Q]),N,O,I>>7,0);struct.pack_into(_E,C,32,G,H);C[40]=max(0,L.bit_length()-1);C[41]=max(0,I.bit_length()-1);C[42]=int(B.get(_Y,0));C[43]=int(B.get(_Z,8 if M<=16 else 9));struct.pack_into(_B,C,44,int(B.get(_a,256)));struct.pack_into('>2i',C,48,0,-1);C[56:64]=b'\xff'*8;A.extend(C);G+=N;H+=O
	_pad(A);S=len(A)
	for B in D:
		J=list(B.get(_X)or[0,128,0,128])
		while len(J)<4:J.append(0)
		A.extend(struct.pack(_L,*J[:4]))
	struct.pack_into(_L,A,m.header.off_tex,len(D),R>>2,G,H);struct.pack_into(_B,A,24,len(D));struct.pack_into(_B,A,28,S);_write_tag(A,_A);return bytes(A)
def _tex_entry(m,idx):return m.data[m.tex_header[1]+96*idx:m.tex_header[1]+96*(idx+1)]
def set_texture_set(m,keep,remap):
	B=keep;A,P=_strip_tag(m.data);_pad(A);K=len(A);E=F=0
	for C in B:D=bytearray(_tex_entry(m,C));L=struct.unpack_from(_B,D,16)[0];M=struct.unpack_from(_B,D,20)[0];struct.pack_into(_E,D,32,E,F);E+=L;F+=M;A.extend(D)
	_pad(A);N=len(A);G=m.header.off_tex_aux
	for C in B:
		if G>0:A.extend(m.data[G+16*C:G+16*(C+1)])
		else:A.extend(_V*16)
	struct.pack_into(_L,A,m.header.off_tex,len(B),K>>2,E,F);struct.pack_into(_B,A,24,len(B));struct.pack_into(_B,A,28,N);_write_tag(A,_A);H=bma7_parse(bytes(A));I=plan_from(H)
	for O in I:
		for J in O:J[_J]=remap.get(J[_D].tex_index,0)
	return build(H,I)
def bma7_parse(data):from.import bma7;return bma7.parse(data)
def unused_textures(m):B={p.tex_index for p in m.parts};return[A.index for A in m.textures if A.index not in B]
def purge_textures(m):
	A=set(unused_textures(m))
	if not A:return _A,[]
	B=[B.index for B in m.textures if B.index not in A];C={B:A for(A,B)in enumerate(B)};return set_texture_set(m,B,C),sorted(A)
def drop_texture(m,index,sustituta):B=[A.index for A in m.textures if A.index!=index];A={B:A for(A,B)in enumerate(B)};A[index]=A.get(sustituta,0);return set_texture_set(m,B,A)
def same_texture(m,info,pix,clut):
	B=info
	for A in m.textures:
		if(A.width,A.height,A.n_colors)!=(int(B[_S]),int(B[_T]),int(B[_U])):continue
		if m.data[A.pix_off:A.pix_off+A.pix_size]==pix and m.data[A.clut_off:A.clut_off+A.clut_size]==clut:return A.index
def add_parts(m,entradas,destino):
	B=entradas;C=plan_from(m);D=node_for(m,destino)
	for A in B:C[destino].append({_D:_A,_H:A[_H],_J:A[_J],_F:D,_b:_R,_c:int(A.get(_c,0))&65535,_d:(A.get('f00',0),A.get('f10',0),A.get('f18',0))})
	return build(m,C),len(B)
def duplicate(m,keys):
	B=plan_from(m);E=node_map(m)
	for(C,D)in sorted(keys,reverse=_R):A=m.groups[C].parts[D];B[C].insert(D+1,{_D:A,_H:_dl_bytes(m,A),_J:A.tex_index,_F:E.get(A.record_off),_b:_R})
	return build(m,B)
def delete(m,keys):B=set(keys);A=plan_from(m);A=[[D for(C,D)in enumerate(C)if(A,C)not in B]for(A,C)in enumerate(A)];return build(m,A)
def _tag_base(data):
	if len(data)>=16 and data[-16:-8]==TAG:
		base=struct.unpack_from(_B,data,len(data)-8)[0]
		if 0<base<=len(data)-16:return base
def _trim(data):base=_tag_base(data);return bytearray(data[:base]if base is not _A else data)
def _strip_tag(data):
	base=_tag_base(data)
	if base is _A:return bytearray(data),_A
	return bytearray(data[:-16]),base
def _write_tag(buf,base):
	A=buf;_pad(A)
	if base is _A or base>len(A):base=len(A)
	A.extend(TAG);A.extend(struct.pack(_E,base,0))
def build(m,plan):
	c='_oref';b='rel';a='kind';Z='_dl';S=plan;H='_rec';A=_trim(m.data);_pad(A);I=[]
	for J in S:
		for B in J:
			if B.get(_H)is not _A:_pad(A);L=len(A);A.extend(B[_H]);B[Z]=L,len(B[_H])
			else:p=B[_D];B[Z]=p.dl_off,p.dl_size
			I.append(B)
	l=_pad(A);d=len(A)
	for(M,B)in enumerate(I):
		p=B[_D];n,o,q=B.get(_d)or((p.f00,p.f10,p.f18)if p else(0,0,0));L,size=B[Z];B[H]=d+REC_SIZE*M;T=B.get(_c)
		if T is _A:T=p.anim if p is not _A else 0
		A.extend(struct.pack(_O,n,size,L,int(B[_J]),o,L+size,q,T))
	e=[]
	for J in S:
		_pad(A);r=len(A)
		for B in J:A.extend(struct.pack(_B,B[H]))
		e.append(r)
	for(M,J)in enumerate(S):struct.pack_into(_E,A,m.header.off_groups+8*M,len(J),e[M])
	struct.pack_into(_B,A,8,len(I));struct.pack_into(_B,A,12,d);origen=node_map(m);U={};V={};extra={}
	for B in I:
		V[B[H]]=B;N=B[_D];destino=B.get(_P);C=B.get(_F)
		if destino is not _A and destino[0]==C:continue
		if B.get(_b)or N is not _A and C!=origen.get(N.record_off):extra.setdefault(C,[]).append(B[H])
		elif N is not _A:U[N.record_off]=B[H]
	f={}
	for B in I:
		destino=B.get(_P)
		if destino is _A or destino[0]!=B.get(_F):continue
		g=B.get(_W);f.setdefault(destino,[]).append((g if g is not _A else 1<<30,B[H]))
	for C in m.sp1:
		F=[]
		for(E,W)in enumerate(C.subs):
			X=f.get((C.index,E))
			if X is _A:refs=[U[A]for A in W.refs if A in U]
			else:X.sort(key=lambda t:t[0]);refs=[A for(B,A)in X]
			F.append({a:W.kind,b:W.rel_ptr,_C:refs})
		for s in extra.get(C.index,[]):F.append({a:1,b:0,_C:[s]})
		G=[]
		for D in F:
			if D[_C]:_pad(A);D[c]=len(A);A.extend(struct.pack(_Q%len(D[_C]),*D[_C]))
			else:D[c]=0
		_pad(A);h=len(A)
		for(E,D)in enumerate(F):t=[V[A][_D]for A in D[_C]if V[A][_D]is not _A];O=bytearray(SUB_SIZE);struct.pack_into('<3i',O,0,D[a],len(D[_C]),D[c]);O[12:28]=_sphere_bytes(t,C.subs[E].sphere if E<len(C.subs)else _A);struct.pack_into(_B,O,28,D[b]);G.append(len(A));A.extend(O)
		P=sorted({B for A in F for B in A[_C]});_pad(A);u=len(A)
		if P:A.extend(struct.pack(_Q%len(P),*P))
		struct.pack_into('<5i',A,m.header.off_sp1+20*C.index,C.node_id,len(F),h,len(P),u);C._nuevas=F,G,h
	Q={};Y=[];i=set();v={B for A in m.sp3 for B in A.refs}
	for C in m.sp1:
		F,G,z=C._nuevas
		for(E,D)in enumerate(F):
			if D[_C]:i.add(G[E])
			if E<len(C.subs):
				Q[C.subs[E].offset]=G[E]
				if D[_C]and C.index not in(0,8)and C.subs[E].offset not in v:K=struct.unpack_from(_K,A,G[E]+12);Y.append((K[1:],K[0],G[E]))
			elif D[_C]:K=struct.unpack_from(_K,A,G[E]+12);Y.append((K[1:],K[0],G[E]))
	for R in m.ex:
		for(E,D)in enumerate(R.slots):
			if D:struct.pack_into(_B,A,R.offset+12+4*E,Q.get(D,0))
		for(w,j)in enumerate(R.refs):
			if j:struct.pack_into(_B,A,R.off_refs+4*w,Q.get(j,0))
	if m.sp3:k=_reemitir_octree(A,m,Q,Y)
	else:x=[(struct.unpack_from(_K,A,B+12)[1:],struct.unpack_from(_K,A,B+12)[0],B)for B in sorted(i)];y=_octree(x,(_I,_I,_I),m.header.global_float);k=_emit_octree(A,y)
	struct.pack_into(_B,A,40,k);_write_tag(A,l);return bytes(A)
