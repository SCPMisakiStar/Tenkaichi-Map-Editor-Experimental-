_Q='duration'
_P='tex'
_O='dl_bytes'
_N='radius'
_M='<3i'
_L='time'
_K='keys'
_J='pos'
_I=1.
_H='offset'
_G=b'\x00'
_F=True
_E='<2i'
_D=False
_C='<i'
_B=.0
_A=None
import math,struct,numpy as np
from.import bma7,builder,collision,destructibles,displaylist,geometry,mapd
from.builder import _pad,_strip_tag
from.idioma import t as _tr
SUB=32
REL=80
EX=80
CLAVES_REL=16
DURACION_REL=60
CONST_EX=10
NODO_ESTADOS=7
NODO_FRAGMENTOS=8
ALTURA_DISPARO=3e1
AREA_MINIMA=.25
def _copia_subs(buf,m,nodo,extras):
	origen=m.sp1[nodo];_pad(buf);base=len(buf);mapa={}
	for s in origen.subs:mapa[s.offset]=len(buf);buf.extend(m.data[s.offset:s.offset+SUB])
	A=[]
	for s in extras:A.append(len(buf));buf.extend(m.data[s.offset:s.offset+SUB])
	struct.pack_into(_E,buf,m.header.off_sp1+20*nodo+4,len(origen.subs)+len(extras),base);return mapa,A
def _copia_rel(buf,m,fuentes):
	A=fuentes;_pad(buf);base=len(buf);mapa={}
	for t in m.rel:mapa[t.offset]=len(buf);buf.extend(m.data[t.offset:t.offset+REL])
	B=[]
	for t in A:B.append(len(buf));buf.extend(m.data[t.offset:t.offset+REL])
	for(t,C)in zip(m.rel,[mapa[t.offset]for t in m.rel]):
		if t.n_keys:struct.pack_into(_C,buf,C+68,t.off_keys)
	for(t,D)in zip(A,B):
		if t.n_keys:_pad(buf);E=len(buf);buf.extend(m.data[t.off_keys:t.off_keys+32*t.n_keys]);struct.pack_into(_C,buf,D+68,E)
	struct.pack_into(_E,buf,68,len(m.rel)+len(A),base);return mapa,B
def _repunta(buf,m,subs,rel):
	A=subs
	for B in m.sp3:
		for(k,r)in enumerate(B.refs):
			if r in A:struct.pack_into(_C,buf,B.off_refs+4*k,A[r])
	for C in m.sp1:
		for s in C.subs:
			destino=A.get(s.offset,s.offset)
			if s.rel_ptr:struct.pack_into(_C,buf,destino+28,rel.get(s.rel_ptr,s.rel_ptr))
PLANTILLA_EX=bytes.fromhex('01000000'+'00'*8)+_G*68
PLANTILLA_MAPD=bytes.fromhex('0a00000044010000ffffffffffffffff')+_G*48
def create_blank(m,mapd_data=_A,frags=5,slots=(0,1,2),claves=_A):
	F=mapd_data;buf,Z=_strip_tag(m.data);_pad(buf);N=len(buf);O=len(m.sp1[NODO_ESTADOS].subs);B={}
	for C in m.sp1[NODO_ESTADOS].subs:B[C.offset]=len(buf);buf.extend(m.data[C.offset:C.offset+SUB])
	estados=[]
	for P in range(len(slots)):estados.append(len(buf));buf.extend(struct.pack(_M,1,0,0)+_G*20)
	struct.pack_into(_E,buf,m.header.off_sp1+20*NODO_ESTADOS+4,O+len(slots),N);_pad(buf);Q=len(buf);R=len(m.sp1[NODO_FRAGMENTOS].subs)
	for C in m.sp1[NODO_FRAGMENTOS].subs:B[C.offset]=len(buf);buf.extend(m.data[C.offset:C.offset+SUB])
	J=[]
	for P in range(frags):J.append(len(buf));buf.extend(struct.pack(_M,1,0,0)+_G*20)
	struct.pack_into(_E,buf,m.header.off_sp1+20*NODO_FRAGMENTOS+4,R+frags,Q);_pad(buf);S=len(buf);K={}
	for t in m.rel:K[t.offset]=len(buf);buf.extend(m.data[t.offset:t.offset+REL])
	I=list(claves or[CLAVES_REL]*frags);I+=[CLAVES_REL]*(frags-len(I));L=[]
	for D in range(frags):L.append(len(buf));buf.extend(_G*64+struct.pack('<4i',max(1,I[D]),0,DURACION_REL,0))
	for t in m.rel:
		if t.n_keys:struct.pack_into(_C,buf,K[t.offset]+68,t.off_keys)
	for(D,G)in enumerate(L):
		_pad(buf);T=len(buf);n=max(1,I[D]);U=DURACION_REL//(n-1)if n>1 else 0
		for i in range(n):buf.extend(struct.pack('<3fi',_B,_B,_B,i*U)+_G*16)
		struct.pack_into(_C,buf,G+68,T)
	struct.pack_into(_E,buf,68,len(m.rel)+frags,S);_repunta(buf,m,B,K)
	for x in m.ex:
		for(k,r)in enumerate(x.refs):
			if r in B:struct.pack_into(_C,buf,x.off_refs+4*k,B[r])
	for(G,V)in zip(J,L):struct.pack_into(_C,buf,G+28,V)
	_pad(buf);W=len(buf);buf.extend(struct.pack('<%di'%frags,*J));_pad(buf);X=len(buf)
	for x in m.ex:
		A=bytearray(m.data[x.offset:x.offset+EX])
		for(D,M)in enumerate(x.slots):
			if M in B:struct.pack_into(_C,A,12+4*D,B[M])
		buf.extend(A)
	A=bytearray(PLANTILLA_EX[:EX].ljust(EX,_G));struct.pack_into(_C,A,8,CONST_EX);struct.pack_into(_C,A,44,DURACION_REL)
	for(D,G)in zip(slots,estados):struct.pack_into(_C,A,12+4*D,G)
	struct.pack_into(_E,A,36,frags,W);buf.extend(A);struct.pack_into(_E,buf,88,len(m.ex)+1,X);H=_A
	if F is not _A and mapd.valid(F):
		E=mapd.objects(F);Y=F[E[0][_H]:E[0][_H]+64]if E else PLANTILLA_MAPD;H=mapd.add_object(F,Y,len(m.ex));E=mapd.objects(H)
		if not E[-1][_N]:H=destructibles.set_trigger(H,E[-1][_H],(_B,3e1,_B),1e1)
	return bytes(buf),H
def clone(m,index,mapd_data=_A):
	B=mapd_data
	if index is _A or not 0<=index<len(m.ex):return create_blank(m,B)
	C=m.ex[index];buf,V=_strip_tag(m.data);D={s.offset:s for n in m.sp1 for s in n.subs};I={t.offset:t for t in m.rel};estados=[D[A]for A in C.slots if A and A in D];frags=[D[A]for A in C.refs if A in D];K=[I[s.rel_ptr]for s in frags if s.rel_ptr in I];L,M=_copia_subs(buf,m,NODO_ESTADOS,estados);N,F=_copia_subs(buf,m,NODO_FRAGMENTOS,frags);E=dict(L);E.update(N);O,P=_copia_rel(buf,m,K);_repunta(buf,m,E,O)
	for(Q,R)in zip(F,P):struct.pack_into(_C,buf,Q+28,R)
	_pad(buf);S=len(buf);buf.extend(struct.pack('<%di'%len(F),*F));_pad(buf);T=len(buf)
	for x in m.ex:
		A=bytearray(m.data[x.offset:x.offset+EX])
		for(G,s)in enumerate(x.slots):
			if s:struct.pack_into(_C,A,12+4*G,E.get(s,s))
		struct.pack_into(_C,A,40,x.off_refs);buf.extend(A)
	A=bytearray(m.data[C.offset:C.offset+EX]);k=0
	for(G,s)in enumerate(C.slots):
		if s and s in D:struct.pack_into(_C,A,12+4*G,M[k]);k+=1
		else:struct.pack_into(_C,A,12+4*G,0)
	struct.pack_into(_E,A,36,len(F),S);buf.extend(A);struct.pack_into(_E,buf,88,len(m.ex)+1,T)
	for x in m.ex:
		for(k,r)in enumerate(x.refs):
			if r in E:struct.pack_into(_C,buf,x.off_refs+4*k,E[r])
	J=_A
	if B is not _A and mapd.valid(B):
		U=mapd.objects(B);H=next((B[A[_H]:A[_H]+64]for A in U if A['ex']==index),_A)
		if H is _A:H=b'\n\x00\x00\x00'+_G*60
		J=mapd.add_object(B,H,len(m.ex))
	return bytes(buf),J
def _sub_de(b,slot=_A,frag=_A):
	x=b.ex[-1];A=x.slots[slot]if slot is not _A else x.refs[frag]if frag<len(x.refs)else 0
	if not A:return _A,_A
	for n in b.sp1:
		for s in n.subs:
			if s.offset==A:return(n.index,s.index),s
	return _A,_A
LEVANTE=2.
def _altura_suelo(m,x,z):
	B=_A
	for C in m.sp2:
		if not C.mesh:continue
		for f in C.mesh.faces:
			A=[C.mesh.vertices[i]for i in f.idx]
			if min(v[0]for v in A)-_I>x or max(v[0]for v in A)+_I<x:continue
			if min(v[2]for v in A)-_I>z or max(v[2]for v in A)+_I<z:continue
			y=sum(v[1]for v in A)/3.
			if B is _A or abs(y)<abs(B):B=y
	return B
def _despega(datos,spec):
	C=datos;b=bma7.parse(C)
	for p in spec.get('parts',[]):
		crudo=p.get(_O)
		if not crudo:continue
		E=displaylist.parse(crudo,0,len(crudo));A=[v for A in E.strips for v in A.vertices]
		if not A:continue
		B=[v.y for v in A];base=max(B);F=sum(1 for y in B if abs(y-base)<.2)/len(B)
		if F<.2:continue
		G=sum(v.x for v in A)/len(A);H=sum(v.z for v in A)/len(A);D=_altura_suelo(b,G,H)
		if D is _A or abs(D-base)>1.5:continue
		p[_O]=displaylist.shift_y(crudo,-LEVANTE)
	return C
def _mete_partes(datos,spec,tex_map,slot=_A,frag=_A):
	F='f18';E='f10';D='f00';A=datos;C=[{'dl':p[_O],_P:tex_map.get(p[_P],0),D:p.get(D,0),E:p.get(E,0),F:p.get(F,0)}for p in spec.get('parts',[])]
	if not C:return A
	B=int(spec.get('group',2));b=bma7.parse(A,load_vertices=_D)
	if not 0<=B<len(b.groups):B=2
	A,n=builder.add_parts(b,C,B);b=bma7.parse(A,load_vertices=_D);base=len(b.groups[B].parts)-n;claves=[(B,base+i)for i in range(n)];destino,G=_sub_de(b,slot,frag)
	if destino is _A:return A
	A,H=builder.assign_sub(b,claves,destino[0],destino[1]);return A
def _muestra(keys,t):
	if t<=int(keys[0][_L]):return tuple(float(v)for v in keys[0][_J])
	for(a,b)in zip(keys,keys[1:]):
		A,B=int(a[_L]),int(b[_L])
		if t<=B:f=_B if B<=A else(t-A)/float(B-A);return tuple(float(A)+(float(B)-float(A))*f for(A,B)in zip(a[_J],b[_J]))
	return tuple(float(v)for v in keys[-1][_J])
def _pon_pista(datos,frag,spec):
	C=datos;B=spec.get('track')
	if not B or not B.get(_K):return C
	b=bma7.parse(C,load_vertices=_D);H,D=_sub_de(b,frag=frag)
	if D is _A:return C
	G={t.offset:t for t in b.rel};A=G.get(D.rel_ptr)
	if A is _A or not A.n_keys:return C
	E=int(B.get(_Q)or 0)or A.duration or DURACION_REL
	if A.n_keys==len(B[_K]):claves=[(tuple(k[_J]),int(k[_L]))for k in B[_K]]
	else:F=E//(A.n_keys-1)if A.n_keys>1 else 0;claves=[(_muestra(B[_K],i*F),i*F)for i in range(A.n_keys)]
	return destructibles.set_track(C,A,claves,E)
def _mete_colision(datos,ex,bloques):
	B=datos;G={}
	for F in bloques:
		tris=[tuple(tuple(float(A)for A in v)for v in t)for t in F.get('tris',[])]
		if not tris:continue
		A=list(F.get('flags')or[]);A+=[collision.FLAG_DEFAULT]*(len(tris)-len(A));clave=int(F.get('flag',0));H=G.setdefault(clave,([],[]));H[0].extend(tris);H[1].extend(A[:len(tris)])
	for(M,(tris,A))in G.items():
		I=np.asarray([v for t in tris for v in t],dtype=np.float64);N=tuple(float(v)for v in I.min(axis=0));O=tuple(float(v)for v in I.max(axis=0));b=bma7.parse(B,load_vertices=_D)
		for P in collision.zones_for_box(b,N,O):
			b=bma7.parse(B,load_vertices=_D);z=b.sp2[P];J,V,K=z.center[:3];D=float(z.extent[0]);C=[]
			for(k,t)in enumerate(tris):
				Q=min(v[0]for v in t);R=max(v[0]for v in t);S=min(v[2]for v in t);T=max(v[2]for v in t)
				if R>=J-D and Q<=J+D and T>=K-D and S<=K+D:C.append(k)
			if not C:continue
			L,E,origen=collision.weld([tris[k]for k in C],indices=_F);E,planes,origen=collision.filter_faces(L,E,_A,AREA_MINIMA,orient=_D,origen=origen)
			if not E:continue
			U=[A[C[i]]if C[i]<len(A)else collision.FLAG_DEFAULT for i in origen];B=collision.write_submesh(B,z,ex,M,L,E,planes,U)
	return B
def import_package(m,paq,mapd_data=_A,tex_map=_A,aviso=_A):
	J='slot';D=tex_map;B=paq;estados=B.get('states')or[];E=B.get('fragments')or[];slots=[int(s.get(J,i))for(i,s)in enumerate(estados)]or[0];claves=[max(CLAVES_REL,len((f.get('track')or{}).get(_K)or[]))for f in E];A,C=create_blank(m,mapd_data,frags=max(1,len(E)),slots=slots,claves=claves);D=D or{};total=max(1,len(estados)+len(E)+1);F=0
	def G():
		nonlocal F;F+=1
		if aviso:aviso(F/total)
	for spec in estados:A=_despega(A,spec);A=_mete_partes(A,spec,D,slot=int(spec.get(J,0)));G()
	for(k,spec)in enumerate(E):A=_mete_partes(A,spec,D,frag=k);A=_pon_pista(A,k,spec);G()
	b=bma7.parse(A);K=len(b.ex)-1;A=destructibles.set_duration(A,b.ex[-1].offset,int(B.get(_Q)or DURACION_REL));A=_mete_colision(A,K,B.get('collision')or[]);G();A,L=purgar(bma7.parse(A,load_vertices=_D));A,M=_esferas(A);H=B.get('trigger')
	if C is not _A and H:
		I=mapd.objects(C)
		if I:C=destructibles.set_trigger(C,I[-1][_H],tuple(H[_J]),float(H.get(_N,1e1)))
	return A,C
def _huerfanos(m):
	A=set()
	for x in m.ex:A|={A for A in x.slots if A}|{A for A in x.refs if A}
	return{s.offset for B in(NODO_ESTADOS,NODO_FRAGMENTOS)for s in m.sp1[B].subs if s.offset not in A and not s.refs}
def sobrantes(m):
	if m is _A or len(m.sp1)<=NODO_FRAGMENTOS:return 0
	return len(_huerfanos(m))
def purgar(m):
	if m is _A or len(m.sp1)<=NODO_FRAGMENTOS:return m.data,0
	C=_huerfanos(m)
	if not C:return m.data,0
	buf,L=_strip_tag(m.data);B={}
	for E in(NODO_ESTADOS,NODO_FRAGMENTOS):
		_pad(buf);base=len(buf);n=0
		for A in m.sp1[E].subs:
			if A.offset in C:continue
			B[A.offset]=len(buf);buf.extend(m.data[A.offset:A.offset+SUB]);n+=1
		struct.pack_into(_E,buf,m.header.off_sp1+20*E+4,n,base)
	I={s.rel_ptr for A in m.sp1 for s in A.subs if s.rel_ptr and s.offset not in C};_pad(buf);J=len(buf);D={}
	for t in m.rel:
		if t.offset not in I:continue
		D[t.offset]=len(buf);buf.extend(m.data[t.offset:t.offset+REL])
	for t in m.rel:
		if t.offset in D and t.n_keys:struct.pack_into(_C,buf,D[t.offset]+68,t.off_keys)
	struct.pack_into(_E,buf,68,len(D),J)
	for E in m.sp1:
		for A in E.subs:
			if A.offset in C or not A.rel_ptr:continue
			struct.pack_into(_C,buf,B.get(A.offset,A.offset)+28,D.get(A.rel_ptr,0))
	for F in m.sp3:
		G=[B.get(r,r)for r in F.refs if r not in C]
		if G==F.refs:continue
		struct.pack_into(_C,buf,F.offset+56,len(G))
		for(k,r)in enumerate(G):struct.pack_into(_C,buf,F.off_refs+4*k,r)
	for x in m.ex:
		for(K,H)in enumerate(x.slots):
			if H in B:struct.pack_into(_C,buf,x.offset+12+4*K,B[H])
		for(k,r)in enumerate(x.refs):
			if r in B:struct.pack_into(_C,buf,x.off_refs+4*k,B[r])
	return bytes(buf),len(C)
def _esferas(datos):
	B=datos;m=bma7.parse(B);buf=bytearray(B);E=_pistas_de(m);C={p.record_off:p for p in m.parts};n=geometry.refresh_spheres(buf,m,m.parts)
	for F in m.sp1:
		for A in F.subs:
			if not A.refs or A.rel_ptr not in E:continue
			D=[v for r in A.refs if r in C for v in geometry.part_vertices(C[r])]
			if not D:continue
			G=max(math.sqrt(v.x*v.x+v.y*v.y+v.z*v.z)for v in D);struct.pack_into('<4f',buf,A.offset+12,G,_B,_B,_B)
	return bytes(buf),n
def _planas(m):return sum(1 for A in m.sp1 for s in A.subs if s.refs and not s.sphere[0])
def _pistas_de(m):
	C={s.offset:s for A in m.sp1 for s in A.subs};B=set()
	for x in m.ex:
		for r in x.refs:
			A=C.get(r)
			if A is not _A and A.rel_ptr:B.add(A.rel_ptr)
	return B
def reparar_pistas(m):
	objetivo=_pistas_de(m);buf,D=_strip_tag(m.data);A=0;B=DURACION_REL//(CLAVES_REL-1)
	for t in m.rel:
		if t.offset not in objetivo:continue
		if t.n_keys>=CLAVES_REL:
			if not t.duration:struct.pack_into(_C,buf,t.offset+72,DURACION_REL);A+=1
			continue
		pos=t.keys[0].pos if t.keys else(_B,_B,_B);_pad(buf);C=len(buf)
		for i in range(CLAVES_REL):buf.extend(struct.pack('<3fi',float(pos[0]),float(pos[1]),float(pos[2]),i*B)+_G*16)
		struct.pack_into(_M,buf,t.offset+64,CLAVES_REL,C,DURACION_REL);A+=1
	for x in m.ex:
		struct.pack_into(_C,buf,x.offset+8,CONST_EX)
		if not x.duration:struct.pack_into(_C,buf,x.offset+44,DURACION_REL)
	return bytes(buf),A
def _flojas(m):
	n=0
	for t in m.rel:
		if t.offset not in _pistas_de(m):continue
		if t.n_keys<CLAVES_REL or not t.duration:n+=1
	return n
def pendientes(m):
	if m is _A or len(m.sp1)<=NODO_FRAGMENTOS:return 0,0,0
	if not m.ex:return 0,0,_planas(m)
	return len(_huerfanos(m)),_flojas(m),_planas(m)
def reparar(m):A,B=purgar(m);b=bma7.parse(A,load_vertices=_D)if B else m;A,C=reparar_pistas(b);A,D=_esferas(A);return A,B,C,D
def remove(m,index,mapd_data=_A):
	B=mapd_data
	if not 0<=index<len(m.ex):raise ValueError(_tr('destructible inexistente'))
	x=m.ex[index];D={s.offset:s for n in m.sp1 for s in n.subs};E=[A for(B,A)in enumerate(x.slots)if A and B%2==1 and A in D];E+=[A for A in x.refs if A in D];claves=[]
	for C in E:
		for r in D[C].refs:
			p=m.part_by_offset(r)
			if p is not _A:claves.append((p.group,p.index))
	A,J=collision.promote_submeshes(m.data,m,index);A=clear_refs(A,E);b=bma7.parse(A);A,K=collision.remove_submeshes(A,b,index);A=collision.renumber_submeshes(A,bma7.parse(A),index);b=bma7.parse(A);buf,L=_strip_tag(b.data);_pad(buf);H=len(buf)
	for(I,F)in enumerate(b.ex):
		if I==index:continue
		buf.extend(b.data[F.offset:F.offset+EX])
	struct.pack_into(_E,buf,88,len(b.ex)-1,H);A=bytes(buf)
	if claves:A=builder.delete(bma7.parse(A),claves)
	A,M=purgar(bma7.parse(A,load_vertices=_D));G=_A
	if B is not _A and mapd.valid(B):
		for C in mapd.objects(B):
			if C['ex']==index:G=mapd.remove_object(B,C['index']);break
	return A,G
def clear_refs(data,subs):
	A=bytearray(data)
	for B in subs:struct.pack_into(_E,A,B+4,0,0);struct.pack_into('<4f',A,B+12,_B,_B,_B,_B)
	return bytes(A)
def _centro(m,claves):
	A,B,C=[],[],[]
	for(g,i)in claves:
		p=m.groups[g].parts[i]
		for D in p.dl.strips:
			for v in D.vertices:A.append(v.x);B.append(v.y);C.append(v.z)
	if not A:return(_B,_B,_B),_B,_A,_A
	E=(min(A)+max(A))/2.,(min(B)+max(B))/2.,(min(C)+max(C))/2.;return E,max(B),(min(A),min(B),min(C)),(max(A),max(B),max(C))
def create(m,plantilla,claves,mapd_data=_A,trozos=4,colision=_A,reducir=_B,frags=_A,slots=_A):
	H=mapd_data;E=plantilla
	if E is _A:E=-1
	if frags or slots:n=int(frags or 5);A,B=create_blank(m,H,frags=n,slots=tuple(slots or(0,1,2)),claves=[CLAVES_REL]*n)
	else:A,B=clone(m,E,H)
	b=bma7.parse(A);I=b.ex[-1];N=[s for s in I.slots if s]+list(I.refs);A=clear_refs(A,N);b=bma7.parse(A);O={s.offset:(n.index,s.index)for n in b.sp1 for s in n.subs};destino=O[[s for s in b.ex[-1].slots if s][0]];A,S=builder.assign_sub(b,claves,destino[0],destino[1]);b=bma7.parse(A);F,base,C,G=_centro(b,claves);P={t.offset:t for t in b.rel};Q={s.offset:s for n in b.sp1 for s in n.subs}
	for R in b.ex[-1].refs:
		J=Q.get(R);D=P.get(J.rel_ptr)if J is not _A else _A
		if D is _A:continue
		A=destructibles.set_track(A,D,[(F,k.time)for k in D.keys],D.duration)
	if B is not _A:K=mapd.objects(B);B=destructibles.set_trigger(B,K[-1][_H],(F[0],-base+ALTURA_DISPARO,F[2]),K[-1][_N])
	if colision:A=_mete_colision(A,len(m.ex),colision)
	elif C is not _A and G[0]-C[0]<=1500 and G[2]-C[2]<=1500:A=auto_collision(A,len(m.ex),C,G,base)
	if trozos>0:
		b=bma7.parse(A);L={s.offset:(n.index,s.index)for n in b.sp1 for s in n.subs};M=[L[r]for r in b.ex[-1].refs if r in L]
		if M:A=add_fragments(A,M,list(claves),trozos,reducir)
	A,T=purgar(bma7.parse(A,load_vertices=_D));A,U=_esferas(A);return A,B
def _bbox_parte(m,key):A=[(v.x,v.y,v.z)for A in m.groups[key[0]].parts[key[1]].dl.strips for v in A.vertices];B=tuple(min(p[k]for p in A)for k in range(3));C=tuple(max(p[k]for p in A)for k in range(3));return B,C
RATIOS=.45,.58,.4,.62,.36,.55
MAX_TIRA=30
def _lerp(a,b,t):return a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t,int(round(a[3]+(b[3]-a[3])*t)),int(round(a[4]+(b[4]-a[4])*t)),a[5]if t<.5 else b[5]
def _densidad_uv(tris):
	escalas=[]
	for(D,A)in tris:
		for i in range(3):
			a,b=A[i],A[(i+1)%3];B=math.dist(a[:3],b[:3])
			if B<1e-06:continue
			C=math.hypot(b[3]-a[3],b[4]-a[4])
			if C>1e-09:escalas.append(C/B)
	if not escalas:return _B
	escalas.sort();return escalas[len(escalas)//2]
def _tapa(cortes,eje,corte,densidad=_B,entero=_F):
	I=cortes
	if not I:return[]
	B,v=[k for k in range(3)if k!=eje];C={}
	def clave(p):return round(p[B],2),round(p[v],2)
	for(a,b,tex)in I:C.setdefault(clave(a),(a,tex));C.setdefault(clave(b),(b,tex))
	D={}
	for(a,b,U)in I:
		J,K=clave(a),clave(b)
		if J==K:continue
		D.setdefault(J,set()).add(K);D.setdefault(K,set()).add(J)
	L=[];E=set()
	for F in D:
		if F in E:continue
		G=[F];E.add(F);actual=F
		while _F:
			sig=[k for k in D.get(actual,())if k not in E]
			if not sig:break
			actual=sig[0];E.add(actual);G.append(actual)
		if len(G)<3:continue
		A=[C[k][0]for k in G];tex=C[G[0]][1]
		if densidad>_B:
			P=sum(p[B]for p in A)/len(A);Q=sum(p[v]for p in A)/len(A);R=sum(p[3]for p in A)/len(A);S=sum(p[4]for p in A)/len(A);M=[]
			for p in A:N=R+(p[B]-P)*densidad;O=S+(p[v]-Q)*densidad;M.append(p[:3]+((int(round(N)),int(round(O)))if entero else(N,O))+p[5:])
			A=M
		T=sum(A[i][B]*A[(i+1)%len(A)][v]-A[(i+1)%len(A)][B]*A[i][v]for i in range(len(A)))
		for k in range(1,len(A)-1):H=A[0],A[k],A[k+1];L.append((tex,H if T>=0 else(H[0],H[2],H[1])))
	return L
def _cortar(tris,eje,corte,lerp=_A,tapar=_F,densidad=_A,entero=_F):
	L=corte;I=lerp;I=I or _lerp
	if densidad is _A:densidad=_densidad_uv(tris)
	C,D=[],[];M=[]
	for(tex,A)in tris:
		E=[A[i][eje]-L for i in range(3)]
		if all(v<=_B for v in E):C.append((tex,A));continue
		if all(v>=_B for v in E):D.append((tex,A));continue
		J,pos,F=[],[],[]
		for i in range(3):
			N=(i+1)%3;B,K=E[i],E[N]
			if B<=_B:J.append(A[i])
			if B>=_B:pos.append(A[i])
			if B<_B<K or K<_B<B:w=I(A[i],A[N],B/(B-K));J.append(w);pos.append(w);F.append(w)
		if len(F)==2:M.append((F[0],F[1],tex))
		for(G,destino)in((J,C),(pos,D)):
			for k in range(1,len(G)-1):destino.append((tex,(G[0],G[k],G[k+1])))
	if tapar:
		for(tex,H)in _tapa(M,eje,L,densidad,entero):C.append((tex,H));D.append((tex,(H[0],H[2],H[1])))
	return C,D
def _partir(tris,k,lerp=_A,entero=_F):
	densidad=_densidad_uv(tris);trozos=[list(tris)];E=0
	while len(trozos)<k:
		trozos.sort(key=len,reverse=_F);A=trozos[0]
		if len(A)<2:break
		D=[min(p[i]for(B,A)in A for p in A)for i in range(3)];F=[max(p[i]for(B,A)in A for p in A)for i in range(3)];B=max(range(3),key=lambda i:F[i]-D[i]);G=D[B]+(F[B]-D[B])*RATIOS[E%len(RATIOS)];E+=1;a,b=_cortar(A,B,G,lerp,densidad=densidad,entero=entero)
		if not a or not b:C=sorted(A,key=lambda t:sum(p[B]for p in t[1]));a,b=C[:len(C)//2],C[len(C)//2:]
		trozos[0:1]=[a,b]
	return[t for t in trozos if t]
def _tiras(tris):
	E,F=[],{}
	def K(v):
		if v not in F:F[v]=len(E);E.append(v)
		return F[v]
	B=[tuple(K(p)for p in A)for A in tris];G={}
	for(i,(a,b,C))in enumerate(B):
		for e in((a,b),(b,C),(C,a)):G.setdefault(frozenset(e),[]).append(i)
	D=[_D]*len(B)
	def L(t):return t,(t[1],t[2],t[0]),(t[2],t[0],t[1])
	def M(p,q,par):
		for i in G.get(frozenset((p,q)),()):
			if D[i]:continue
			w=next((x for x in B[i]if x!=p and x!=q),_A)
			if w is _A:continue
			if((p,w,q)if par else(p,q,w))in L(B[i]):return i,w
		return _A,_A
	H=[]
	for(I,(a,b,C))in enumerate(B):
		if D[I]:continue
		D[I]=_F;A=[a,C,b]
		while len(A)<MAX_TIRA:
			k=len(A)-2;J,w=M(A[-2],A[-1],k%2==0)
			if J is _A:break
			D[J]=_F;A.append(w)
		H.append(A)
	return E,H
def _crudo(v,cen):A=cen;rx=max(-32768,min(32767,int(round((v[0]-A[0])*2.))));B=max(-32768,min(32767,int(round((v[1]-A[1])*4.))));C=max(-32768,min(32767,int(round((v[2]-A[2])*2.))));return v[3],v[4],v[5],rx,B,C
def _reducir_malla(tris,objetivo):
	if objetivo>=len(tris)or objetivo<4:return tris
	D,C,E,F,G={},[],[],[],[]
	for(tex,H)in tris:
		I=[]
		for v in H:
			k=round(v[0],3),round(v[1],3),round(v[2],3);A=D.get(k)
			if A is _A:A=len(C);D[k]=A;C.append(k)
			I.append(A)
		E.append(tuple(I));F.append(H);G.append(tex)
	pos,K,L=collision.decimar(C,E,objetivo=objetivo,detalle=_F);J=[]
	for(k,B)in K:
		if len(set(B))<3:continue
		t=F[k];J.append((G[k],tuple((pos[B[i]][0],pos[B[i]][1],pos[B[i]][2],t[i][3],t[i][4],t[i][5])for i in range(3))))
	return J or tris
def add_fragments(datos,subs_frag,claves,trozos,reducir=_B):
	B=subs_frag;A=datos;m=bma7.parse(A);tris=[];G={}
	for key in claves:
		H=m.groups[key[0]].parts[key[1]];G.setdefault(H.tex_index,key)
		for C in H.dl.strips:
			for(O,P,Q)in C.triangles():I=tuple((v.x,v.y,v.z,v.raw_uv[0],v.raw_uv[1],v.raw_color)for v in(C.vertices[O],C.vertices[P],C.vertices[Q]));tris.append((H.tex_index,I))
	if not tris:return A
	if reducir>_B:tris=_reducir_malla(tris,int(len(tris)*(_I-min(.9,reducir))))
	k=max(1,min(int(trozos),len(B),len(tris)));R=_partir(tris,k)[:len(B)];S=next((g for g in range(len(m.groups))if builder.node_for(m,g)==NODO_FRAGMENTOS),claves[0][0]);K=builder.plan_from(m);L=[]
	for(D,J)in enumerate(R):
		T=[min(p[i]for(B,A)in J for p in A)for i in range(3)];U=[max(p[i]for(B,A)in J for p in A)for i in range(3)];E=tuple((T[i]+U[i])/2. for i in range(3));L.append(E);M={}
		for(tex,I)in J:M.setdefault(tex,[]).append(I)
		for(tex,V)in sorted(M.items()):W,X=_tiras(V);Y=[_crudo(v,E)for v in W];Z=[[Y[i]for i in t]for t in X];src=m.groups[G[tex][0]].parts[G[tex][1]];K[S].append({'src':src,'dl':displaylist.write_dl(Z),_P:tex,'node':B[D][0],'sub':B[D],'orden':_A,'nuevo':_F})
	A=builder.build(m,K);m=bma7.parse(A,load_vertices=_D);N={(n.index,s.index):s for n in m.sp1 for s in n.subs};rel={t.offset:t for t in m.rel}
	for(D,E)in enumerate(L):
		F=rel.get(N[B[D]].rel_ptr)
		if F is not _A:A=destructibles.set_track(A,F,[(E,A.time)for A in F.keys],F.duration);m=bma7.parse(A,load_vertices=_D);rel={t.offset:t for t in m.rel};N={(n.index,s.index):s for n in m.sp1 for s in n.subs}
	return A
def _caja(lo,hi):A,B,C=lo;D,E,F=hi;q=[(A,B,C),(D,B,C),(D,B,F),(A,B,F),(A,E,C),(D,E,C),(D,E,F),(A,E,F)];G=[(0,1,2),(0,2,3),(4,6,5),(4,7,6),(0,4,5),(0,5,1),(1,5,6),(1,6,2),(2,6,7),(2,7,3),(3,7,4),(3,4,0)];return[(q[a],q[b],q[A])for(a,b,A)in G]
def auto_collision(datos,ex,lo,hi,base):
	A=datos
	for(K,C,D)in((0,lo,hi),(1,(lo[0],base-8.,lo[2]),(hi[0],base,hi[2]))):
		b=bma7.parse(A,load_vertices=_D)
		for L in collision.zones_for_box(b,lo,hi):
			b=bma7.parse(A,load_vertices=_D);z=b.sp2[L];H,M,I=z.center[:3];B=float(z.extent[0]);E=max(C[0],H-B),C[1],max(C[2],I-B);F=min(D[0],H+B),D[1],min(D[2],I+B)
			if F[0]-E[0]<_I or F[2]-E[2]<_I:continue
			J,G=collision.weld(_caja(E,F));G,planes=collision.filter_faces(J,G,_A,orient=_D);flags=[collision.flag_for(2,A,_F)for A in planes];A=collision.write_submesh(A,z,ex,K,J,G,planes,flags)
	return A
