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
def empaquetar(rgb,alfa):A,B,C=[a_nibble(A)for A in rgb];D=a_nibble(alfa);return B<<4|A|((D<<4|C)&255)<<8
def normales(sc):
	F=getattr(sc,'_normales',_A)
	if F is not _A:return F
	pos=sc.vertices[:,0:3];B=sc.indices.reshape(-1,3);E=np.cross(pos[B[:,1]]-pos[B[:,0]],pos[B[:,2]]-pos[B[:,0]]);C=np.linalg.norm(E,axis=1);A=C>1e-09;E[A]/=C[A,_A];E[~A]=_C;D=np.zeros_like(pos)
	for G in range(3):np.add.at(D,B[:,G],E)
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
		I=normales(sc)[A];F=pos[A]-np.asarray(ojo,dtype=np.float32);C=np.linalg.norm(F,axis=1);C[C<1e-09]=_B;G=np.einsum('ij,ij->i',I,F/C[:,_A])<.15;A,dist=A[G],dist[G]
		if not len(A):return _A,_A
	H=np.clip(dist/max(radio,1e-06),_C,_B);return A,(_B-H*H)**2
def aplicar(sc,idx,peso,color,modo,fuerza):
	C=modo;B=idx;A=sc.vertices[B,5:8].astype(np.float32);destino=np.asarray([A/255. for A in color],dtype=np.float32)
	if C==_E:objetivo=np.maximum(A,destino)
	elif C==_F:objetivo=np.minimum(A,destino)
	elif C==_G:objetivo=np.tile(A.mean(axis=0),(len(B),1))
	else:objetivo=np.tile(destino,(len(B),1))
	D=np.clip(peso*float(fuerza),_C,_B)[:,_A];return np.clip(A+(objetivo-A)*D,_C,_B)
def aplicar_alfa(sc,idx,peso,alfa,fuerza):A=sc.vertices[idx,8].astype(np.float32);objetivo=max(_C,min(_B,float(alfa)/255.));B=np.clip(peso*float(fuerza),_C,_B);return np.clip(A+(objetivo-A)*B,_C,_B)*255.
def alfa_en(sc,idx):
	if not len(idx):return
	A=np.rint(sc.vertices[idx,8]*255.).astype(int);return int(A[0])if int(A.min())==int(A.max())else _A
def opacidad(sc,idx,alfa):return escribir(sc,idx,sc.vertices[idx,5:8],alfa)
def escribir(sc,idx,rgb,alfa=_A):
	C=idx;A=sc
	if getattr(A,'fmt','TTT')=='BT3':return _escribir_bt3(A,C,rgb)
	F=np.clip(np.rint(rgb*255.),0,255).astype(int)
	if alfa is _A:D=np.rint(A.vertices[C,8]*255.)
	else:D=np.broadcast_to(np.asarray(alfa,dtype=np.float32),(len(C),))
	D=np.clip(np.rint(D),0,255).astype(int);H=[]
	for(E,B)in enumerate(C):I,J,K=int(F[E,0]),int(F[E,1]),int(F[E,2]);L=int(D[E]);M=empaquetar((I,J,K),L);G=cuantizar((I,J,K));A.vertices[B,5]=G[0]/255.;A.vertices[B,6]=G[1]/255.;A.vertices[B,7]=G[2]/255.;A.vertices[B,8]=de_nibble(a_nibble(L))/255.;H.append((int(A.vert_offsets[B]),M))
	return H
def _escribir_bt3(sc,idx,rgb):
	B=np.clip(np.asarray(rgb,dtype=np.float32),_C,_B);crudo=B*BT3_LLENO;C=[]
	for(A,D)in enumerate(idx):sc.vertices[D,5:8]=B[A];C.append((int(sc.vert_offsets[D]),(float(crudo[A,0]),float(crudo[A,1]),float(crudo[A,2]))))
	return C
def paleta(sc):
	if sc is _A or sc.vertices is _A or not len(sc.vertices):return[]
	A=np.clip(np.rint(sc.vertices[:,5:8]*255.),0,255).astype(np.int32);clave=A[:,0]<<16|A[:,1]<<8|A[:,2];B,C=np.unique(clave,return_counts=_D);D=np.argsort(-C);return[(int(A)>>16&255,int(A)>>8&255,int(A)&255)for A in B[D]]
def volcar(buf,cambios):
	for(offset,A)in cambios:
		if isinstance(A,tuple):struct.pack_into('<3f',buf,offset+16,*A)
		else:struct.pack_into('<H',buf,offset+4,A)
def color_en(sc,idx):A=sc.vertices[idx,5:8];return tuple(int(round(float(A)*255.))for A in A)
def vertices_de(sc,keys):
	m=np.zeros(len(sc.vertices),dtype=bool)
	for B in keys:
		A=sc.by_part.get(B)
		if A is not _A:m[A.vert_start:A.vert_start+A.vert_count]=_D
	return np.nonzero(m)[0]
