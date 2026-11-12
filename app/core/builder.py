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
	A=len(buf)%ALIGN
	if A:buf.extend(_V*(ALIGN-A))
	return len(buf)
def _dl_bytes(m,part):A=part;return bytes(m.data[A.dl_off:A.dl_off+A.dl_size])
def node_map(m):
	A={}
	for B in m.sp1:
		for C in B.subs:
			for r in C.refs:A[r]=B.index
	return A
def sub_map(m):
	A={}
	for B in m.sp1:
		for(C,D)in enumerate(B.subs):
			for(k,r)in enumerate(D.refs):A[r]=B.index,C,k
	return A
def group_nodes(m):
	A={};B=node_map(m)
	for p in m.parts:
		n=B.get(p.record_off)
		if n is not _A:A.setdefault(p.group,n)
	return A
RESERVADOS=4,7
def node_for(m,group):
	A=[i for i in range(len(m.sp1))if i not in RESERVADOS]
	if 0<=group<len(A):return A[group]
	B=group_nodes(m);return B.get(group,group)
def reparent(m,keys,destino):
	E=set(keys);A=plan_from(m);F=node_for(m,destino);C=[]
	for(B,G)in enumerate(A):
		H=node_for(m,B);D=[]
		for(I,spec)in enumerate(G):
			if(B,I)in E and B!=destino:
				if spec.get(_F)==H:spec[_F]=F
				C.append(spec)
			else:D.append(spec)
		A[B]=D
	A[destino].extend(C);return build(m,A),len(C)
def plan_from(m):
	C=node_map(m);D=sub_map(m);A=[]
	for g in m.groups:
		B=[]
		for p in g.parts:s=D.get(p.record_off);B.append({_D:p,_H:_A,_J:p.tex_index,_F:C.get(p.record_off),_P:(s[0],s[1])if s else _A,_W:s[2]if s else _A})
		A.append(B)
	return A
def assign_sub(m,keys,node,sub_index):
	A=sub_index;destino=set(keys);B=plan_from(m);n=0
	for(C,D)in enumerate(B):
		for(E,spec)in enumerate(D):
			if(C,E)in destino:spec[_F]=node;spec[_P]=_A if A is _A else(node,A);spec[_W]=_A;n+=1
	return build(m,B),n
def _sphere_bytes(parts,previa=_A):
	B=previa;A=geometry.sphere_of(parts)
	if A is _A:A=tuple(B)if B else(_I,_I,_I,_I)
	return struct.pack(_K,*A)
def _octree(entradas,centro,lado):
	F={_G:np.asarray(centro,dtype=np.float64),'s':float(lado),_M:[_A]*8,_C:[],_N:0}
	for(B,I,ref)in entradas:
		A=F;B=np.asarray(B,dtype=np.float64)
		while A[_N]<MAX_DEPTH:
			G=A['s']*.25;E=0;C=np.empty(3)
			for a in range(3):
				if B[a]>A[_G][a]:C[a]=A[_G][a]+G;E|=1<<a
				else:C[a]=A[_G][a]-G
			H=A['s']*.5
			if not np.all(np.abs(B-C)+I<=H*.5):break
			D=A[_M][E]
			if D is _A:D={_G:C,'s':H,_M:[_A]*8,_C:[],_N:A[_N]+1};A[_M][E]=D
			A=D
		A[_C].append(ref)
	return F
def _emit_octree(buf,raiz):
	def C(nodo):
		A=nodo;D=[]
		for E in A[_M]:D.append(C(E)if E is not _A else 0)
		F=0
		if A[_C]:_pad(buf);F=len(buf);buf.extend(struct.pack(_Q%len(A[_C]),*A[_C]))
		_pad(buf);G=len(buf);B=bytearray(NODE_SIZE);struct.pack_into(_O,B,0,*D);struct.pack_into(_K,B,32,float(A[_G][0]),float(A[_G][1]),float(A[_G][2]),A['s']);struct.pack_into(_E,B,48,0,A[_N]);struct.pack_into(_E,B,56,len(A[_C]),F);buf.extend(B);return G
	return C(raiz)
def _nodo_destino(por,raiz,cen,rad):
	actual=raiz
	while _R:
		B=_A
		for C in actual.children:
			A=por.get(C)if C else _A
			if A is _A:continue
			D=A.floats[3]*.5
			if all(abs(cen[i]-A.floats[i])+rad<=D for i in range(3)):B=A;break
		if B is _A:return actual
		actual=B
def _reemitir_octree(buf,m,sub_nueva,nuevos):
	E=sub_nueva;F={n.offset:n for n in m.sp3};A=m.sp3[0];extra={}
	for(C,D,H)in nuevos:extra.setdefault(_nodo_destino(F,A,C,D).offset,[]).append(H)
	B={}
	def G(off):
		A=off
		if A in B:return B[A]
		C=F.get(A)
		if C is _A:return 0
		B[A]=0;I=[G(A)if A else 0 for A in C.children];refs=[E[r]for r in C.refs if r in E];refs.extend(extra.get(A,[]));H=0
		if refs:_pad(buf);H=len(buf);buf.extend(struct.pack(_Q%len(refs),*refs))
		_pad(buf);pos=len(buf);D=bytearray(m.data[A:A+NODE_SIZE]);struct.pack_into(_O,D,0,*I);struct.pack_into(_E,D,56,len(refs),H);buf.extend(D);B[A]=pos;return pos
	return G(A.offset)
PALETAS=8,16,32,64,128,256
def pix_bytes(w,h,colores):return w*h//2 if colores<=16 else w*h
def _vram_blocks(w,h,colores):A=colores;return pix_bytes(w,h,A)>>8,max(1,A*4//64)
def replace_texture(m,index,img,width,height,colors):
	F,G=encode_texture(img,width,height,colors);buf,K=_strip_tag(m.data);_pad(buf);H=len(buf);buf.extend(F);_pad(buf);I=len(buf);buf.extend(G);_pad(buf);J=len(buf);B=C=0
	for t in m.textures:
		A=bytearray(_tex_entry(m,t.index))
		if t.index==index:D,E=_vram_blocks(width,height,colors);struct.pack_into('<6i',A,0,H>>2,I>>2,len(F),len(G),D,E);struct.pack_into(_B,A,24,width>>7);A[40]=max(0,height.bit_length()-1);A[41]=max(0,width.bit_length()-1);A[43]=8 if colors<=16 else 9
		D=struct.unpack_from(_B,A,16)[0];E=struct.unpack_from(_B,A,20)[0];struct.pack_into(_E,A,32,B,C);B+=D;C+=E;buf.extend(A)
	struct.pack_into(_L,buf,m.header.off_tex,len(m.textures),J>>2,B,C);_write_tag(buf,_A);return bytes(buf)
def encode_texture(img,width,height,colors):
	B='RGBA';A=img;from..tools.tex_viewer import _encode as C;from..core.textures import PSP_ALPHA as D
	if A.size!=(width,height):A=A.convert(B).resize((width,height))
	bpp=4 if colors<=16 else 8;E,F=C(A.convert(B),colors,bpp,D);return E,F
def new_texture(m,width,height,colors,img):A,B=encode_texture(img,width,height,colors);info={_S:width,_T:height,_U:colors,_X:[0,128,0,128],_Y:0,_Z:8 if colors==16 else 9,_a:256};return add_texture(m,info,A,B)
def add_texture(m,info,pix,clut):
	buf,O=_strip_tag(m.data);w,F,G=int(info[_S]),int(info[_T]),int(info[_U]);_pad(buf);L=len(buf);buf.extend(pix);_pad(buf);M=len(buf);buf.extend(clut);_pad(buf);H=m.tex_header[1];total=m.header.n_tex;I=len(buf);buf.extend(m.data[H:H+96*total]);B=C=0
	for i in range(total):e=I+96*i;B+=struct.unpack_from(_B,buf,e+16)[0];C+=struct.unpack_from(_B,buf,e+20)[0]
	J,K=_vram_blocks(w,F,G);A=bytearray(96);struct.pack_into(_O,A,0,L>>2,M>>2,len(pix),len(clut),J,K,w>>7,0);struct.pack_into(_E,A,32,B,C);A[40]=max(0,F.bit_length()-1);A[41]=max(0,w.bit_length()-1);A[42]=int(info.get(_Y,0));A[43]=int(info.get(_Z,8 if G==16 else 9));struct.pack_into(_B,A,44,int(info.get(_a,256)));struct.pack_into('>2i',A,48,0,-1);A[56:64]=b'\xff'*8;buf.extend(A);_pad(buf);N=len(buf);D=m.header.off_tex_aux
	if D>0:buf.extend(m.data[D:D+16*total])
	else:buf.extend(_V*16*total)
	E=list(info.get(_X)or[0,128,0,128])
	while len(E)<4:E.append(0)
	buf.extend(struct.pack(_L,*E[:4]));struct.pack_into(_L,buf,m.header.off_tex,total+1,I>>2,B+J,C+K);struct.pack_into(_B,buf,24,total+1);struct.pack_into(_B,buf,28,N);_write_tag(buf,_A);return bytes(buf),total
def set_textures(m,entradas):
	N='clut';M='pix';B=entradas;buf,Q=_strip_tag(m.data);H=[]
	for e in B:_pad(buf);C=len(buf);buf.extend(e[M]);_pad(buf);D=len(buf);buf.extend(e[N]);H.append((C,D))
	_pad(buf);O=len(buf);E=F=0
	for((C,D),e)in zip(H,B):w,I,J=int(e[_S]),int(e[_T]),int(e[_U]);K,L=_vram_blocks(w,I,J);A=bytearray(96);struct.pack_into(_O,A,0,C>>2,D>>2,len(e[M]),len(e[N]),K,L,w>>7,0);struct.pack_into(_E,A,32,E,F);A[40]=max(0,I.bit_length()-1);A[41]=max(0,w.bit_length()-1);A[42]=int(e.get(_Y,0));A[43]=int(e.get(_Z,8 if J<=16 else 9));struct.pack_into(_B,A,44,int(e.get(_a,256)));struct.pack_into('>2i',A,48,0,-1);A[56:64]=b'\xff'*8;buf.extend(A);E+=K;F+=L
	_pad(buf);P=len(buf)
	for e in B:
		G=list(e.get(_X)or[0,128,0,128])
		while len(G)<4:G.append(0)
		buf.extend(struct.pack(_L,*G[:4]))
	struct.pack_into(_L,buf,m.header.off_tex,len(B),O>>2,E,F);struct.pack_into(_B,buf,24,len(B));struct.pack_into(_B,buf,28,P);_write_tag(buf,_A);return bytes(buf)
def _tex_entry(m,idx):return m.data[m.tex_header[1]+96*idx:m.tex_header[1]+96*(idx+1)]
def set_texture_set(m,keep,remap):
	A=keep;buf,N=_strip_tag(m.data);_pad(buf);I=len(buf);D=E=0
	for B in A:C=bytearray(_tex_entry(m,B));J=struct.unpack_from(_B,C,16)[0];K=struct.unpack_from(_B,C,20)[0];struct.pack_into(_E,C,32,D,E);D+=J;E+=K;buf.extend(C)
	_pad(buf);L=len(buf);F=m.header.off_tex_aux
	for B in A:
		if F>0:buf.extend(m.data[F+16*B:F+16*(B+1)])
		else:buf.extend(_V*16)
	struct.pack_into(_L,buf,m.header.off_tex,len(A),I>>2,D,E);struct.pack_into(_B,buf,24,len(A));struct.pack_into(_B,buf,28,L);_write_tag(buf,_A);G=bma7_parse(bytes(buf));H=plan_from(G)
	for M in H:
		for spec in M:spec[_J]=remap.get(spec[_D].tex_index,0)
	return build(G,H)
def bma7_parse(data):from.import bma7;return bma7.parse(data)
def unused_textures(m):A={p.tex_index for p in m.parts};return[t.index for t in m.textures if t.index not in A]
def purge_textures(m):
	A=set(unused_textures(m))
	if not A:return _A,[]
	B=[t.index for t in m.textures if t.index not in A];C={B:A for(A,B)in enumerate(B)};return set_texture_set(m,B,C),sorted(A)
def drop_texture(m,index,sustituta):B=[t.index for t in m.textures if t.index!=index];A={B:A for(A,B)in enumerate(B)};A[index]=A.get(sustituta,0);return set_texture_set(m,B,A)
def same_texture(m,info,pix,clut):
	for t in m.textures:
		if(t.width,t.height,t.n_colors)!=(int(info[_S]),int(info[_T]),int(info[_U])):continue
		if m.data[t.pix_off:t.pix_off+t.pix_size]==pix and m.data[t.clut_off:t.clut_off+t.clut_size]==clut:return t.index
def add_parts(m,entradas,destino):
	A=entradas;B=plan_from(m);C=node_for(m,destino)
	for e in A:B[destino].append({_D:_A,_H:e[_H],_J:e[_J],_F:C,_b:_R,_c:int(e.get(_c,0))&65535,_d:(e.get('f00',0),e.get('f10',0),e.get('f18',0))})
	return build(m,B),len(A)
def duplicate(m,keys):
	A=plan_from(m);B=node_map(m)
	for(g,i)in sorted(keys,reverse=_R):src=m.groups[g].parts[i];A[g].insert(i+1,{_D:src,_H:_dl_bytes(m,src),_J:src.tex_index,_F:B.get(src.record_off),_b:_R})
	return build(m,A)
def delete(m,keys):B=set(keys);A=plan_from(m);A=[[D for(C,D)in enumerate(g)if(A,C)not in B]for(A,g)in enumerate(A)];return build(m,A)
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
	_pad(buf)
	if base is _A or base>len(buf):base=len(buf)
	buf.extend(TAG);buf.extend(struct.pack(_E,base,0))
def build(m,plan):
	W='_oref';V='rel';U='kind';T='_dl';M=plan;E='_rec';buf=_trim(m.data);_pad(buf);F=[]
	for G in M:
		for spec in G:
			if spec.get(_H)is not _A:_pad(buf);I=len(buf);buf.extend(spec[_H]);spec[T]=I,len(spec[_H])
			else:p=spec[_D];spec[T]=p.dl_off,p.dl_size
			F.append(spec)
	e=_pad(buf);X=len(buf)
	for(i,spec)in enumerate(F):
		p=spec[_D];f,g,h=spec.get(_d)or((p.f00,p.f10,p.f18)if p else(0,0,0));I,size=spec[T];spec[E]=X+REC_SIZE*i;N=spec.get(_c)
		if N is _A:N=p.anim if p is not _A else 0
		buf.extend(struct.pack(_O,f,size,I,int(spec[_J]),g,I+size,h,N))
	Y=[]
	for G in M:
		_pad(buf);j=len(buf)
		for spec in G:buf.extend(struct.pack(_B,spec[E]))
		Y.append(j)
	for(i,G)in enumerate(M):struct.pack_into(_E,buf,m.header.off_groups+8*i,len(G),Y[i])
	struct.pack_into(_B,buf,8,len(F));struct.pack_into(_B,buf,12,X);origen=node_map(m);O={};P={};extra={}
	for spec in F:
		P[spec[E]]=spec;src=spec[_D];destino=spec.get(_P);A=spec.get(_F)
		if destino is not _A and destino[0]==A:continue
		if spec.get(_b)or src is not _A and A!=origen.get(src.record_off):extra.setdefault(A,[]).append(spec[E])
		elif src is not _A:O[src.record_off]=spec[E]
	Z={}
	for spec in F:
		destino=spec.get(_P)
		if destino is _A or destino[0]!=spec.get(_F):continue
		a=spec.get(_W);Z.setdefault(destino,[]).append((a if a is not _A else 1<<30,spec[E]))
	for A in m.sp1:
		C=[]
		for(B,Q)in enumerate(A.subs):
			R=Z.get((A.index,B))
			if R is _A:refs=[O[r]for r in Q.refs if r in O]
			else:R.sort(key=lambda t:t[0]);refs=[A for(B,A)in R]
			C.append({U:Q.kind,V:Q.rel_ptr,_C:refs})
		for l in extra.get(A.index,[]):C.append({U:1,V:0,_C:[l]})
		D=[]
		for s in C:
			if s[_C]:_pad(buf);s[W]=len(buf);buf.extend(struct.pack(_Q%len(s[_C]),*s[_C]))
			else:s[W]=0
		_pad(buf);b=len(buf)
		for(B,s)in enumerate(C):n=[P[r][_D]for r in s[_C]if P[r][_D]is not _A];J=bytearray(SUB_SIZE);struct.pack_into('<3i',J,0,s[U],len(s[_C]),s[W]);J[12:28]=_sphere_bytes(n,A.subs[B].sphere if B<len(A.subs)else _A);struct.pack_into(_B,J,28,s[V]);D.append(len(buf));buf.extend(J)
		K=sorted({r for s in C for r in s[_C]});_pad(buf);o=len(buf)
		if K:buf.extend(struct.pack(_Q%len(K),*K))
		struct.pack_into('<5i',buf,m.header.off_sp1+20*A.index,A.node_id,len(C),b,len(K),o);A._nuevas=C,D,b
	L={};S=[];c=set();q={r for A in m.sp3 for r in A.refs}
	for A in m.sp1:
		C,D,v=A._nuevas
		for(B,s)in enumerate(C):
			if s[_C]:c.add(D[B])
			if B<len(A.subs):
				L[A.subs[B].offset]=D[B]
				if s[_C]and A.index not in(0,8)and A.subs[B].offset not in q:H=struct.unpack_from(_K,buf,D[B]+12);S.append((H[1:],H[0],D[B]))
			elif s[_C]:H=struct.unpack_from(_K,buf,D[B]+12);S.append((H[1:],H[0],D[B]))
	for x in m.ex:
		for(B,s)in enumerate(x.slots):
			if s:struct.pack_into(_B,buf,x.offset+12+4*B,L.get(s,0))
		for(k,r)in enumerate(x.refs):
			if r:struct.pack_into(_B,buf,x.off_refs+4*k,L.get(r,0))
	if m.sp3:d=_reemitir_octree(buf,m,L,S)
	else:t=[(struct.unpack_from(_K,buf,A+12)[1:],struct.unpack_from(_K,buf,A+12)[0],A)for A in sorted(c)];u=_octree(t,(_I,_I,_I),m.header.global_float);d=_emit_octree(buf,u)
	struct.pack_into(_B,buf,40,d);_write_tag(buf,e);return bytes(buf)
