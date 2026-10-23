_Y='offset'
_X='pivote'
_W='derecha'
_V='izquierda'
_U='arriba'
_T='datos'
_S='tex'
_R='tipo'
_Q='abajo'
_P='<3f'
_O='bind'
_N='tiras'
_M='<4I'
_L=True
_K='padre'
_J='index'
_I='ultimo'
_H='<4f'
_G=1.
_F='<I'
_E='frames'
_D='giro'
_C='tras'
_B=None
_A=.0
import math,struct,numpy as np
from.import ctex_BT3 as ctex,vif_BT3 as vif
ENTRADA=8
MAGIA=b'EPCK'
PIEZAS=3
VERTICE=48
COLOR_OFF=16
TOPE=128.
def valido(datos):A=datos;return len(A)>=16 and A[:4]==MAGIA
def _trozos(datos):
	A=datos;B=struct.unpack_from(_F,A,8)[0]
	if not B or 16+4*B>len(A):return[]
	C=list(struct.unpack_from(f"<{B}I",A,16))+[len(A)];return[A[C[B]:C[B+1]]for B in range(B)]
def objetos(datos):
	A=datos
	if not valido(A):return[]
	B=_trozos(A);return[B[A:A+PIEZAS]for A in range(0,len(B)-PIEZAS+1,PIEZAS)]
def construir(objs):
	piezas=[p for A in objs for p in A];A=len(piezas);base=(16+4*A+63)//64*64;out=bytearray(base);struct.pack_into('<4sIII',out,0,MAGIA,1,A,0);B=base
	for(D,p)in enumerate(piezas):struct.pack_into(_F,out,16+4*D,B);out.extend(p);C=-len(p)%64;out.extend(b'\x00'*C);B+=len(p)+C
	return bytes(out)
def agregar(datos,piezas):A=datos;B=objetos(A)if valido(A)else[];B.append(list(piezas)[:PIEZAS]);return construir(B)
def quitar(datos,indice):
	B=indice;A=objetos(datos)
	if not 0<=B<len(A):raise ValueError('objeto inexistente')
	A.pop(B);return construir(A)if A else b''
def _parche_tira(datos,base,gs_word,tbp,cbp):A=datos;struct.pack_into(_F,A,base+12,6);struct.pack_into(_F,A,base+20,int(gs_word)<<8&4294950912|int(tbp)&16383);struct.pack_into(_F,A,base+24,536870917|(int(cbp)&16383)<<5)
def _paquete_nodo(pk,delta):
	C=delta;D=[]
	for F in pk.strips:
		A=[]
		for G in F.vertices:B=list(G.raw());B[0]-=float(C[0]);B[1]-=float(C[1]);B[2]-=float(C[2]);A.append(tuple(B))
		D.append(A)
	crudo=bytearray(vif.write_packet(D,False));E,base=[],8
	for A in D:E.append(base);base+=vif.STRIP_HDR+vif.VSIZE*len(A)+4
	return crudo,E
ORDENES=_Q,_U,_V,_W
def _ordenar(mapa,partes,orden):
	def A(p):B=vif.parse(mapa.data,p.dl_off,p.dl_size);A=np.array([[A.x,A.y,A.z]for B in B.strips for A in B.vertices]);return A.mean(axis=0)if len(A)else np.zeros(3)
	claves={_Q:lambda c:-c[1],_U:lambda c:c[1],_V:lambda c:c[0],_W:lambda c:-c[0]};B=claves.get(orden,claves[_Q]);return sorted(partes,key=lambda p:B(A(p)))
def desde_partes(mapa,partes,tex_de,orden=_Q):
	Q=tex_de;G=partes;from.import ctex_BT3 as N;G=_ordenar(mapa,G,orden);H=[]
	for p in G:
		D=Q(p)
		if D not in H:H.append(D)
	a=N.tabla(mapa.data,[mapa.textures[A]for A in H]);b=N.banco(a,acumular=_L,base=(0,0));R,S,T={},0,0
	for(j,U)in enumerate(H):D=mapa.textures[U];R[U]=S,T;S+=max(0,D.pix_size-CAB_TEX)//BLOQUE_GS;T+=N.bloques_clut(D.clut_size)
	I=[]
	for p in G:crudo=bytearray(mapa.data[p.dl_off:p.dl_off+p.dl_size]);J=vif.parse(mapa.data,p.dl_off,p.dl_size);B=np.array([[A.x,A.y,A.z]for B in J.strips for A in B.vertices],dtype=np.float32);A=B.mean(axis=0)if len(B)else np.zeros(3,np.float32);I.append((p,crudo,J,B,A))
	origen=I[0][4].copy()if I else np.zeros(3,np.float32);E,F,V,K=[],[],[],[]
	for(p,k,J,B,c)in I:
		crudo,d=_paquete_nodo(J,origen);B=B-origen;A=c-origen;tex=Q(p);e=mapa.textures[tex].gs_word;f,g=R.get(tex,(0,0))
		for h in d:_parche_tira(crudo,h,e,f,g)
		W=not K;L=K[-1]if K else np.zeros(3,np.float32);C=bytearray(CAB_NODO);struct.pack_into(_M,C,0,CAB_NODO+len(crudo),0,0,len(B));M=A-L;struct.pack_into(_H,C,16,float(M[0]),float(M[1]),float(M[2]),_G);struct.pack_into(_H,C,32,_A,_A,_A,_G);struct.pack_into(_H,C,48,float(A[0]),float(A[1]),float(A[2]),_G);struct.pack_into(_H,C,64,float(L[0]),float(L[1]),float(L[2]),_A if W else _G);E.append(bytes(C)+bytes(crudo));rel=B-A if len(B)else np.zeros((1,3),np.float32);ext=np.abs(rel).max(axis=0);radio=float(np.linalg.norm(ext));O=bytearray(48);struct.pack_into('<3fI',O,0,float(A[0]),float(A[1]),float(A[2]),len(F));struct.pack_into(_H,O,16,float(ext[0]),float(ext[1]),float(ext[2]),radio);F.append(O);i=np.tile((origen if W else M).astype(np.float32),(2,1));V.append({_E:np.array([_A,99.],np.float32),_C:i,_D:np.zeros((2,3),np.float32),_I:99});K.append(A)
	if E:X=bytearray(E[-1]);struct.pack_into(_F,X,8,1);E[-1]=bytes(X)
	if F:struct.pack_into(_F,F[-1],44,1)
	Y=b''.join(E);Z=bytearray(struct.pack(_M,16,16+len(Y),0,0));Z+=Y+b''.join(bytes(A)for A in F);P=[b,bytes(Z),b''];P=escribir_animacion(P,V);return P,origen
def partes_mapa(obj,offset=(_A,_A,_A),giro=_A,frame=0):
	D=obj;T=animacion(D);E=esqueleto(D);K,L=pose(D,frame,T,E);M=-math.radians(float(giro or _A));N,O=math.cos(M),math.sin(M);P={}
	for Q in nodos(D):
		F=Q[_J]
		if F>=len(E):continue
		R=E[F];G=R[_K]
		for(U,V)in Q[_N]:
			J=[]
			for B in V.vertices:
				p=np.array([B.x,B.y,B.z],dtype=np.float32);C=(p-R[_O])@K[F].T+L[F]
				if G>=0:W=E[G];X=(p-W[_O])@K[G].T+L[G];S=float(B.w);C=C*S+X*(_G-S)
				H,Y,I=float(C[0]),float(C[1]),float(C[2]);H,I=H*N-I*O,H*O+I*N;A=list(B.raw());A[0]=H+float(offset[0]);A[1]=Y+float(offset[1]);A[2]=I+float(offset[2]);A[3]=_G;A[10]=_G;A[11]=0;J.append(tuple(A))
			if J:P.setdefault(U,[]).append(J)
	return P
def entradas_mapa(obj,mapa_tex,offset=(_A,_A,_A),giro=_A,frame=0):
	A=[]
	for(B,C)in sorted(partes_mapa(obj,offset,giro,frame).items()):A.append({_S:int(mapa_tex.get(B,0)),'dl':vif.write_packet(C,_L),'flags':0})
	return A
def texturas_crudas(obj):
	B=[]
	for A in texturas(obj):C,D=ctex.raw_buffers(obj[0],A);B.append({'width':A.width,'height':A.height,'colors':A.n_colors,'pix_bytes':C,'clut_bytes':D})
	return B
def texturas(obj):
	try:return ctex.parse(obj[0],0)
	except Exception:return[]
def imagenes(obj):
	A=[]
	for C in texturas(obj):
		try:B=ctex.decode(obj[0],C,sangrar=False);A.append(B[0]if isinstance(B,tuple)else B)
		except Exception:A.append(_B)
	return A
def reemplazar(obj,indice,img):
	B=indice;A=obj;C=texturas(A)
	if not 0<=B<len(C):raise ValueError('índice de textura fuera de rango')
	D=list(A);D[0]=ctex.replace(A[0],C[B],img);return D
CAB_NODO=240
CAB_TEX=128
BLOQUE_GS=256
ESCALA_COLOR=255.
def bases_vram(obj):
	A,B=[],0
	for C in texturas(obj):A.append(B);B+=max(0,C.pix_size-CAB_TEX)//BLOQUE_GS
	return A
def nodos(obj):
	A=obj[1]
	if len(A)<16:return[]
	E=min(struct.unpack_from(_F,A,4)[0],len(A));F=bases_vram(obj);B=[];p=16
	while p+CAB_NODO<=E:
		C,J,Q,K=struct.unpack_from(_M,A,p)
		if C<CAB_NODO or p+C>E+CAB_NODO:break
		L=struct.unpack_from(_P,A,p+16);G=[]
		if K:
			D=p+CAB_NODO;M=vif.u24(A,D);N=vif.parse(A,D,(M<<4)+32)
			for H in N.strips:O=struct.unpack_from(_F,A,D+H.vaddr-vif.STRIP_HDR+20)[0];I=O&16383;P=F.index(I)if I in F else 0;G.append((P,H))
		B.append({_J:len(B),_R:J,_X:L,_N:G,_Y:p});p+=C
	return B
def capas(obj,conv=_B):
	F=imagenes(obj);D={};giro=[_A,_A,_A]
	for C in nodos(obj):
		if C[_R]and not C[_N]:giro=[giro[A]+C[_X][A]for A in range(3)];continue
		I,J,K=giro if C[_R]==0 else(_A,_A,_A)
		for(B,G)in C[_N]:
			L=G.vertices
			for(M,N,O)in G.triangles():
				for P in(M,N,O):A=L[P];D.setdefault(B,[]).append((A.x+I,A.y+J,A.z+K,A.u,A.v,A.r/ESCALA_COLOR,A.g/ESCALA_COLOR,A.b/ESCALA_COLOR,A.a/ESCALA_COLOR))
	H=[]
	for B in sorted(D):
		E=np.array(D[B],dtype=np.float32)
		if conv is not _B:E[:,0:3]=conv(E[:,0:3])
		H.append({_S:B,'img':F[B]if B<len(F)else _B,_T:E})
	return H
def animacion(obj):
	B=obj[2];D=[];p=0
	while p+16<=len(B):
		F,P,G,H=struct.unpack_from(_M,B,p);A=G>>16
		if F!=4 or A==0 or p+16+32*A>len(B):break
		frames=np.empty(A,dtype=np.float32);tras=np.empty((A,3),dtype=np.float32);giro=np.empty((A,3),dtype=np.float32)
		for C in range(A):E=p+16+32*C;I,J,K,L=struct.unpack_from('<3fi',B,E);M,N,O=struct.unpack_from(_P,B,E+16);frames[C]=L;tras[C]=I,J,K;giro[C]=M,N,O
		D.append({_E:frames,_C:tras,_D:giro,_I:int(H)});p+=16+32*A
	return D
class Clave:
	__slots__='frame','tras','giro'
	def __init__(A,frame,tras,giro):A.frame=float(frame);A.tras=tras;A.giro=giro
	def copy(A):return Clave(A.frame,A.tras,A.giro)
class CanalVista:
	def __init__(B,canales,nodo,total):
		E=canales;B.frame_end=float(total);B.channels={};A=E[nodo]if 0<=nodo<len(E)else _B
		for C in range(6):B.channels[C]=[]
		if A is _B:return
		for D in range(len(A[_E])):
			clave=Clave(A[_E][D],A[_C][D],A[_D][D])
			for C in range(6):B.channels[C].append(clave)
	def keys(A,ch):return A.channels.get(ch,[])
	def remove(A,seleccion):
		frames={round(A)for(B,A)in seleccion}
		for B in A.channels:A.channels[B]=[A for A in A.channels[B]if round(A.frame)not in frames]
def escribir_animacion(obj,canales):
	D=canales;A=obj;out=bytearray()
	for(G,B)in enumerate(D):
		E=np.argsort(B[_E],kind='stable');H=len(E);out+=struct.pack(_M,4,1 if G==len(D)-1 else 0,H<<16,int(B.get(_I,0)))
		for C in E:I,J,K=(float(A)for A in B[_C][C]);L,M,N=(float(A)for A in B[_D][C]);out+=struct.pack('<3fi',I,J,K,int(round(float(B[_E][C]))));out+=struct.pack(_H,L,M,N,_A)
	if len(A)>2 and len(A[2])>len(out)and not any(A[2][len(out):]):out+=b'\x00'*(len(A[2])-len(out))
	F=list(A);F[2]=bytes(out);return F
def canales_de_vista(canales,nodo,vista,ultimo):
	A=[dict(A,frames=A[_E].copy(),tras=A[_C].copy(),giro=A[_D].copy())for A in canales];claves=sorted(vista.keys(0),key=lambda k:k.frame)
	if 0<=nodo<len(A)and claves:A[nodo]={_E:np.array([A.frame for A in claves],np.float32),_C:np.array([A.tras for A in claves],np.float32),_D:np.array([A.giro for A in claves],np.float32),_I:int(ultimo)}
	return A
def insertar_clave(canales,nodo,frame,con_tras=_L,con_giro=_L):
	B=frame;A=canales[nodo];tras,giro=_clave(A,B);frames=list(A[_E])
	if B in frames:
		C=frames.index(B)
		if con_tras:A[_C][C]=tras
		if con_giro:A[_D][C]=giro
		return
	pos=int(np.searchsorted(A[_E],B));A[_E]=np.insert(A[_E],pos,B).astype(np.float32);A[_C]=np.insert(A[_C],pos,tras,axis=0).astype(np.float32);A[_D]=np.insert(A[_D],pos,giro,axis=0).astype(np.float32)
def simplificar(canal,tol_pos=.05,tol_giro=.002):
	A=canal;frames=A[_E]
	if len(frames)<3:return 0
	J=[0,len(frames)-1];H=[(0,len(frames)-1)]
	while H:
		B,C=H.pop()
		if C-B<2:continue
		D,I=_B,_A
		for E in range(B+1,C):
			F=_A if frames[C]==frames[B]else(frames[E]-frames[B])/(frames[C]-frames[B]);L=A[_C][B]*(1-F)+A[_C][C]*F;M=A[_D][B]*(1-F)+A[_D][C]*F;K=max(float(np.abs(A[_C][E]-L).max())/max(tol_pos,1e-06),float(np.abs(A[_D][E]-M).max())/max(tol_giro,1e-06))
			if K>I:D,I=E,K
		if D is not _B and I>_G:J.append(D);H+=[(B,D),(D,C)]
	G=sorted(set(J));N=len(frames)-len(G);A[_E]=frames[G].copy();A[_C]=A[_C][G].copy();A[_D]=A[_D][G].copy();return N
def minima_duracion(canales):A=canales;return int(max(max(A[_E])if len(A[_E])else 0 for A in A))+1 if A else 2
def set_duracion(canales,total):
	B=total;A=canales;B=max(minima_duracion(A),int(B))
	for C in A:C[_I]=B-1
	return A
def mover_clave(canal,frame,delta_tras=_B,delta_giro=_B):
	D=delta_giro;C=delta_tras;A=canal;B=int(np.argmin(np.abs(A[_E]-frame)))
	if C is not _B:A[_C][B]=A[_C][B]+np.asarray(C,np.float32)
	if D is not _B:A[_D][B]=A[_D][B]+np.asarray(D,np.float32)
	return int(round(float(A[_E][B])))
def duracion(obj):A=animacion(obj);return max((A[_I]for A in A),default=0)+1
def _clave(canal,frame):
	D=frame;A=canal;B=A[_E]
	if len(B)==1 or D<=B[0]:return A[_C][0],A[_D][0]
	if D>=B[-1]:return A[_C][-1],A[_D][-1]
	C=int(np.searchsorted(B,D,side='right'))-1;F,G=B[C],B[C+1];E=_A if G<=F else(D-F)/(G-F);return A[_C][C]*(1-E)+A[_C][C+1]*E,A[_D][C]*(1-E)+A[_D][C+1]*E
def _rotacion(rx,ry,rz):A,B=np.cos(-rx),np.sin(-rx);C,D=np.cos(ry),np.sin(ry);E,F=np.cos(-rz),np.sin(-rz);G=np.array([[1,0,0],[0,A,-B],[0,B,A]],dtype=np.float32);H=np.array([[C,0,D],[0,1,0],[-D,0,C]],dtype=np.float32);I=np.array([[E,-F,0],[F,E,0],[0,0,1]],dtype=np.float32);return I@H@G
def esqueleto(obj):
	B=nodos(obj);F=obj[1];C=[]
	for D in B:
		A=D[_J];E=-1
		if A>0:E=A-1 if B[A-1][_R]==0 else 0
		G=struct.unpack_from(_P,F,D[_Y]+48);C.append({_J:A,_K:E,_O:np.array(G,dtype=np.float32)})
	return C
def pose(obj,frame,canales=_B,huesos=_B):
	B=huesos;A=canales;A=animacion(obj)if A is _B else A;B=esqueleto(obj)if B is _B else B;C,D=[],[]
	for E in B:
		F=E[_J]
		if F<len(A):tras,giro=_clave(A[F],frame)
		else:tras,giro=np.zeros(3,np.float32),np.zeros(3,np.float32)
		G=_rotacion(*giro)
		if E[_K]<0:C.append(G);D.append(np.asarray(tras,dtype=np.float32))
		else:H,I=C[E[_K]],D[E[_K]];C.append(H@G);D.append(I+H@np.asarray(tras,dtype=np.float32))
	return C,D
def capas_esqueleto(obj):
	E=imagenes(obj);C={}
	for F in nodos(obj):
		for(B,G)in F[_N]:
			I=G.vertices
			for(J,K,L)in G.triangles():
				for M in(J,K,L):A=I[M];C.setdefault(B,[]).append((A.x,A.y,A.z,A.u,A.v,A.r/ESCALA_COLOR,A.g/ESCALA_COLOR,A.b/ESCALA_COLOR,A.a/ESCALA_COLOR,F[_J],A.w))
	H=[]
	for B in sorted(C):D=np.array(C[B],dtype=np.float32);H.append({_S:B,'img':E[B]if B<len(E)else _B,_T:D[:,:9].copy(),'nodo':D[:,9].astype(np.int32),'peso':D[:,10].copy()})
	return H
def deformar(capa,huesos,rots,poss,raiz_en_sitio=_L):
	F=poss;E=huesos;D=capa;base=D[_T][:,0:3];B=np.empty_like(base);L,M=D['nodo'],D['peso']
	for(G,H)in enumerate(E):
		A=L==G
		if not A.any():continue
		I=base[A];J=(I-H[_O])@rots[G].T+F[G];C=H[_K]
		if C>=0:N=E[C];O=(I-N[_O])@rots[C].T+F[C];K=M[A][:,_B];B[A]=J*K+O*(_G-K)
		else:B[A]=J
	if not raiz_en_sitio and E:B-=F[0]
	return B
def origen(obj):
	A=obj[2]
	if len(A)<48:return _A,_A,_A
	return struct.unpack_from(_P,A,16)
def _filas_color(pieza):
	C=pieza;D=[];B=_B
	for A in range(0,len(C)-16,4):
		E,F,G,H=struct.unpack_from(_H,C,A)
		if abs(H-TOPE)>.001:continue
		if not all(_A<=A<=255. for A in(E,F,G)):continue
		if B is _B:B=A%VERTICE
		if A%VERTICE==B:D.append(A)
	return D
def color(obj):
	A=_filas_color(obj[1])
	if not A:return
	B=[_A,_A,_A]
	for C in A:
		for(D,E)in enumerate(struct.unpack_from(_P,obj[1],C)):B[D]+=E
	F=len(A);return tuple(min(255,round(A/F*255./TOPE))for A in B)
def tenir(obj,rgb):
	G='<f';A=obj;E=_filas_color(A[1])
	if not E:return A
	F=color(A)
	if F is _B:return A
	C=bytearray(A[1])
	for B in range(3):
		destino=max(0,min(255,int(rgb[B])))
		if F[B]>0:
			I=destino/F[B]
			for D in E:J=struct.unpack_from(G,C,D+4*B)[0];struct.pack_into(G,C,D+4*B,max(_A,min(TOPE,J*I)))
		else:
			K=destino*TOPE/255.
			for D in E:struct.pack_into(G,C,D+4*B,K)
	H=list(A);H[1]=bytes(C);return H
