_G='suavizar'
_F='oscurecer'
_E='aclarar'
_D=True
_C=.0
_B=1.
_A=None
import struct,numpy as np
NEUTRO=143,143,143
BT3_LLENO=128.
MODOS='mezclar',_E,_F,_G
def a_nibble(c):c=int(max(0,min(255,c)));return 0 if c<16 else c>>4&15
def de_nibble(c):return 0 if c==0 else c<<4|15
def cuantizar(rgb):return tuple(de_nibble(a_nibble(A))for A in rgb)
def empaquetar(rgb,alfa):r,g,b=[a_nibble(A)for A in rgb];a=a_nibble(alfa);return g<<4|r|((a<<4|b)&255)<<8
def normales(sc):
	cache=getattr(sc,'_normales',_A)
	if cache is not _A:return cache
	pos=sc.vertices[:,0:3];B=sc.indices.reshape(-1,3);n=np.cross(pos[B[:,1]]-pos[B[:,0]],pos[B[:,2]]-pos[B[:,0]]);C=np.linalg.norm(n,axis=1);A=C>1e-09;n[A]/=C[A,_A];n[~A]=_C;D=np.zeros_like(pos)
	for k in range(3):np.add.at(D,B[:,k],n)
	C=np.linalg.norm(D,axis=1);A=C>1e-09;D[A]/=C[A,_A];sc._normales=D;return D
def mascara(sc,draws):
	m=np.zeros(len(sc.vertices),dtype=bool)
	for A in draws:m[A.vert_start:A.vert_start+A.vert_count]=_D
	return m
def pincel(sc,mask,punto,radio,ojo=_A,solo_visible=_D):
	B=punto;pos=sc.vertices[:,0:3];B=np.asarray(B,dtype=np.float32);D=np.all(np.abs(pos-B)<=radio,axis=1)&mask
	if not D.any():return _A,_A
	A=np.nonzero(D)[0];dist=np.linalg.norm(pos[A]-B,axis=1);E=dist<=radio;A,dist=A[E],dist[E]
	if not len(A):return _A,_A
	if solo_visible and ojo is not _A:
		n=normales(sc)[A];F=pos[A]-np.asarray(ojo,dtype=np.float32);C=np.linalg.norm(F,axis=1);C[C<1e-09]=_B;G=np.einsum('ij,ij->i',n,F/C[:,_A])<.15;A,dist=A[G],dist[G]
		if not len(A):return _A,_A
	t=np.clip(dist/max(radio,1e-06),_C,_B);return A,(_B-t*t)**2
def aplicar(sc,idx,peso,color,modo,fuerza):
	B=modo;A=idx;actual=sc.vertices[A,5:8].astype(np.float32);destino=np.asarray([A/255. for A in color],dtype=np.float32)
	if B==_E:objetivo=np.maximum(actual,destino)
	elif B==_F:objetivo=np.minimum(actual,destino)
	elif B==_G:objetivo=np.tile(actual.mean(axis=0),(len(A),1))
	else:objetivo=np.tile(destino,(len(A),1))
	k=np.clip(peso*float(fuerza),_C,_B)[:,_A];return np.clip(actual+(objetivo-actual)*k,_C,_B)
def aplicar_alfa(sc,idx,peso,alfa,fuerza):actual=sc.vertices[idx,8].astype(np.float32);objetivo=max(_C,min(_B,float(alfa)/255.));k=np.clip(peso*float(fuerza),_C,_B);return np.clip(actual+(objetivo-actual)*k,_C,_B)*255.
def alfa_en(sc,idx):
	if not len(idx):return
	A=np.rint(sc.vertices[idx,8]*255.).astype(int);return int(A[0])if int(A.min())==int(A.max())else _A
def opacidad(sc,idx,alfa):return escribir(sc,idx,sc.vertices[idx,5:8],alfa)
def escribir(sc,idx,rgb,alfa=_A):
	B=idx;A=sc
	if getattr(A,'fmt','TTT')=='BT3':return _escribir_bt3(A,B,rgb)
	E=np.clip(np.rint(rgb*255.),0,255).astype(int)
	if alfa is _A:C=np.rint(A.vertices[B,8]*255.)
	else:C=np.broadcast_to(np.asarray(alfa,dtype=np.float32),(len(B),))
	C=np.clip(np.rint(C),0,255).astype(int);G=[]
	for(D,i)in enumerate(B):r,g,b=int(E[D,0]),int(E[D,1]),int(E[D,2]);a=int(C[D]);H=empaquetar((r,g,b),a);F=cuantizar((r,g,b));A.vertices[i,5]=F[0]/255.;A.vertices[i,6]=F[1]/255.;A.vertices[i,7]=F[2]/255.;A.vertices[i,8]=de_nibble(a_nibble(a))/255.;G.append((int(A.vert_offsets[i]),H))
	return G
def _escribir_bt3(sc,idx,rgb):
	B=np.clip(np.asarray(rgb,dtype=np.float32),_C,_B);crudo=B*BT3_LLENO;C=[]
	for(A,i)in enumerate(idx):sc.vertices[i,5:8]=B[A];C.append((int(sc.vert_offsets[i]),(float(crudo[A,0]),float(crudo[A,1]),float(crudo[A,2]))))
	return C
def paleta(sc):
	if sc is _A or sc.vertices is _A or not len(sc.vertices):return[]
	A=np.clip(np.rint(sc.vertices[:,5:8]*255.),0,255).astype(np.int32);clave=A[:,0]<<16|A[:,1]<<8|A[:,2];B,C=np.unique(clave,return_counts=_D);D=np.argsort(-C);return[(int(v)>>16&255,int(v)>>8&255,int(v)&255)for v in B[D]]
def volcar(buf,cambios):
	for(offset,A)in cambios:
		if isinstance(A,tuple):struct.pack_into('<3f',buf,offset+16,*A)
		else:struct.pack_into('<H',buf,offset+4,A)
def color_en(sc,idx):A=sc.vertices[idx,5:8];return tuple(int(round(float(A)*255.))for A in A)
def vertices_de(sc,keys):
	m=np.zeros(len(sc.vertices),dtype=bool)
	for k in keys:
		A=sc.by_part.get(k)
		if A is not _A:m[A.vert_start:A.vert_start+A.vert_count]=_D
	return np.nonzero(m)[0]
