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
	A=datos;n=struct.unpack_from(_F,A,8)[0]
	if not n or 16+4*n>len(A):return[]
	B=list(struct.unpack_from(f"<{n}I",A,16))+[len(A)];return[A[B[i]:B[i+1]]for i in range(n)]
def objetos(datos):
	A=datos
	if not valido(A):return[]
	t=_trozos(A);return[t[i:i+PIEZAS]for i in range(0,len(t)-PIEZAS+1,PIEZAS)]
def construir(objs):
	piezas=[p for A in objs for p in A];n=len(piezas);base=(16+4*n+63)//64*64;out=bytearray(base);struct.pack_into('<4sIII',out,0,MAGIA,1,n,0);A=base
	for(i,p)in enumerate(piezas):struct.pack_into(_F,out,16+4*i,A);out.extend(p);B=-len(p)%64;out.extend(b'\x00'*B);A+=len(p)+B
	return bytes(out)
def agregar(datos,piezas):A=datos;B=objetos(A)if valido(A)else[];B.append(list(piezas)[:PIEZAS]);return construir(B)
def quitar(datos,indice):
	B=indice;A=objetos(datos)
	if not 0<=B<len(A):raise ValueError('objeto inexistente')
	A.pop(B);return construir(A)if A else b''
def _parche_tira(datos,base,gs_word,tbp,cbp):A=datos;struct.pack_into(_F,A,base+12,6);struct.pack_into(_F,A,base+20,int(gs_word)<<8&4294950912|int(tbp)&16383);struct.pack_into(_F,A,base+24,536870917|(int(cbp)&16383)<<5)
def _paquete_nodo(pk,delta):
	B=[]
	for C in pk.strips:
		A=[]
		for v in C.vertices:r=list(v.raw());r[0]-=float(delta[0]);r[1]-=float(delta[1]);r[2]-=float(delta[2]);A.append(tuple(r))
		B.append(A)
	crudo=bytearray(vif.write_packet(B,False));bases,base=[],8
	for A in B:bases.append(base);base+=vif.STRIP_HDR+vif.VSIZE*len(A)+4
	return crudo,bases
ORDENES=_Q,_U,_V,_W
def _ordenar(mapa,partes,orden):
	def A(p):B=vif.parse(mapa.data,p.dl_off,p.dl_size);A=np.array([[v.x,v.y,v.z]for A in B.strips for v in A.vertices]);return A.mean(axis=0)if len(A)else np.zeros(3)
	claves={_Q:lambda c:-c[1],_U:lambda c:c[1],_V:lambda c:c[0],_W:lambda c:-c[0]};f=claves.get(orden,claves[_Q]);return sorted(partes,key=lambda p:f(A(p)))
def desde_partes(mapa,partes,tex_de,orden=_Q):
	O=tex_de;F=partes;from.import ctex_BT3 as M;F=_ordenar(mapa,F,orden);G=[]
	for p in F:
		t=O(p)
		if t not in G:G.append(t)
	W=M.tabla(mapa.data,[mapa.textures[i]for i in G]);X=M.banco(W,acumular=_L,base=(0,0));bases,P,Q={},0,0
	for(k,i)in enumerate(G):t=mapa.textures[i];bases[i]=P,Q;P+=max(0,t.pix_size-CAB_TEX)//BLOQUE_GS;Q+=M.bloques_clut(t.clut_size)
	H=[]
	for p in F:crudo=bytearray(mapa.data[p.dl_off:p.dl_off+p.dl_size]);I=vif.parse(mapa.data,p.dl_off,p.dl_size);B=np.array([[v.x,v.y,v.z]for A in I.strips for v in A.vertices],dtype=np.float32);A=B.mean(axis=0)if len(B)else np.zeros(3,np.float32);H.append((p,crudo,I,B,A))
	origen=H[0][4].copy()if H else np.zeros(3,np.float32);D,E,R,J=[],[],[],[]
	for(p,f,I,B,Y)in H:
		crudo,Z=_paquete_nodo(I,origen);B=B-origen;A=Y-origen;tex=O(p);a=mapa.textures[tex].gs_word;b,c=bases.get(tex,(0,0))
		for d in Z:_parche_tira(crudo,d,a,b,c)
		S=not J;K=J[-1]if J else np.zeros(3,np.float32);C=bytearray(CAB_NODO);struct.pack_into(_M,C,0,CAB_NODO+len(crudo),0,0,len(B));L=A-K;struct.pack_into(_H,C,16,float(L[0]),float(L[1]),float(L[2]),_G);struct.pack_into(_H,C,32,_A,_A,_A,_G);struct.pack_into(_H,C,48,float(A[0]),float(A[1]),float(A[2]),_G);struct.pack_into(_H,C,64,float(K[0]),float(K[1]),float(K[2]),_A if S else _G);D.append(bytes(C)+bytes(crudo));rel=B-A if len(B)else np.zeros((1,3),np.float32);ext=np.abs(rel).max(axis=0);radio=float(np.linalg.norm(ext));N=bytearray(48);struct.pack_into('<3fI',N,0,float(A[0]),float(A[1]),float(A[2]),len(E));struct.pack_into(_H,N,16,float(ext[0]),float(ext[1]),float(ext[2]),radio);E.append(N);e=np.tile((origen if S else L).astype(np.float32),(2,1));R.append({_E:np.array([_A,99.],np.float32),_C:e,_D:np.zeros((2,3),np.float32),_I:99});J.append(A)
	if D:T=bytearray(D[-1]);struct.pack_into(_F,T,8,1);D[-1]=bytes(T)
	if E:struct.pack_into(_F,E[-1],44,1)
	U=b''.join(D);V=bytearray(struct.pack(_M,16,16+len(U),0,0));V+=U+b''.join(bytes(A)for A in E);obj=[X,bytes(V),b''];obj=escribir_animacion(obj,R);return obj,origen
def partes_mapa(obj,offset=(_A,_A,_A),giro=_A,frame=0):
	K=animacion(obj);A=esqueleto(obj);D,E=pose(obj,frame,K,A);F=-math.radians(float(giro or _A));G,H=math.cos(F),math.sin(F);I={}
	for n in nodos(obj):
		i=n[_J]
		if i>=len(A):continue
		J=A[i];B=J[_K]
		for(k,L)in n[_N]:
			C=[]
			for v in L.vertices:
				p=np.array([v.x,v.y,v.z],dtype=np.float32);q=(p-J[_O])@D[i].T+E[i]
				if B>=0:M=A[B];N=(p-M[_O])@D[B].T+E[B];w=float(v.w);q=q*w+N*(_G-w)
				x,y,z=float(q[0]),float(q[1]),float(q[2]);x,z=x*G-z*H,x*H+z*G;r=list(v.raw());r[0]=x+float(offset[0]);r[1]=y+float(offset[1]);r[2]=z+float(offset[2]);r[3]=_G;r[10]=_G;r[11]=0;C.append(tuple(r))
			if C:I.setdefault(k,[]).append(C)
	return I
def entradas_mapa(obj,mapa_tex,offset=(_A,_A,_A),giro=_A,frame=0):
	A=[]
	for(k,B)in sorted(partes_mapa(obj,offset,giro,frame).items()):A.append({_S:int(mapa_tex.get(k,0)),'dl':vif.write_packet(B,_L),'flags':0})
	return A
def texturas_crudas(obj):
	A=[]
	for t in texturas(obj):B,C=ctex.raw_buffers(obj[0],t);A.append({'width':t.width,'height':t.height,'colors':t.n_colors,'pix_bytes':B,'clut_bytes':C})
	return A
def texturas(obj):
	try:return ctex.parse(obj[0],0)
	except Exception:return[]
def imagenes(obj):
	A=[]
	for t in texturas(obj):
		try:im=ctex.decode(obj[0],t,sangrar=False);A.append(im[0]if isinstance(im,tuple)else im)
		except Exception:A.append(_B)
	return A
def reemplazar(obj,indice,img):
	A=indice;B=texturas(obj)
	if not 0<=A<len(B):raise ValueError('índice de textura fuera de rango')
	C=list(obj);C[0]=ctex.replace(obj[0],B[A],img);return C
CAB_NODO=240
CAB_TEX=128
BLOQUE_GS=256
ESCALA_COLOR=255.
def bases_vram(obj):
	bases,A=[],0
	for t in texturas(obj):bases.append(A);A+=max(0,t.pix_size-CAB_TEX)//BLOQUE_GS
	return bases
def nodos(obj):
	b=obj[1]
	if len(b)<16:return[]
	fin=min(struct.unpack_from(_F,b,4)[0],len(b));bases=bases_vram(obj);A=[];p=16
	while p+CAB_NODO<=fin:
		B,G,M,H=struct.unpack_from(_M,b,p)
		if B<CAB_NODO or p+B>fin+CAB_NODO:break
		I=struct.unpack_from(_P,b,p+16);D=[]
		if H:
			C=p+CAB_NODO;J=vif.u24(b,C);K=vif.parse(b,C,(J<<4)+32)
			for E in K.strips:L=struct.unpack_from(_F,b,C+E.vaddr-vif.STRIP_HDR+20)[0];F=L&16383;k=bases.index(F)if F in bases else 0;D.append((k,E))
		A.append({_J:len(A),_R:G,_X:I,_N:D,_Y:p});p+=B
	return A
def capas(obj,conv=_B):
	C=imagenes(obj);A={};giro=[_A,_A,_A]
	for n in nodos(obj):
		if n[_R]and not n[_N]:giro=[giro[i]+n[_X][i]for i in range(3)];continue
		dx,F,G=giro if n[_R]==0 else(_A,_A,_A)
		for(k,D)in n[_N]:
			H=D.vertices
			for(a,I,J)in D.triangles():
				for i in(a,I,J):v=H[i];A.setdefault(k,[]).append((v.x+dx,v.y+F,v.z+G,v.u,v.v,v.r/ESCALA_COLOR,v.g/ESCALA_COLOR,v.b/ESCALA_COLOR,v.a/ESCALA_COLOR))
	E=[]
	for k in sorted(A):
		B=np.array(A[k],dtype=np.float32)
		if conv is not _B:B[:,0:3]=conv(B[:,0:3])
		E.append({_S:k,'img':C[k]if k<len(C)else _B,_T:B})
	return E
def animacion(obj):
	b=obj[2];A=[];p=0
	while p+16<=len(b):
		C,L,D,E=struct.unpack_from(_M,b,p);n=D>>16
		if C!=4 or n==0 or p+16+32*n>len(b):break
		frames=np.empty(n,dtype=np.float32);tras=np.empty((n,3),dtype=np.float32);giro=np.empty((n,3),dtype=np.float32)
		for k in range(n):B=p+16+32*k;F,G,H,I=struct.unpack_from('<3fi',b,B);rx,J,K=struct.unpack_from(_P,b,B+16);frames[k]=I;tras[k]=F,G,H;giro[k]=rx,J,K
		A.append({_E:frames,_C:tras,_D:giro,_I:int(E)});p+=16+32*n
	return A
class Clave:
	__slots__='frame','tras','giro'
	def __init__(self,frame,tras,giro):self.frame=float(frame);self.tras=tras;self.giro=giro
	def copy(self):return Clave(self.frame,self.tras,self.giro)
class CanalVista:
	def __init__(self,canales,nodo,total):
		C=canales;self.frame_end=float(total);self.channels={};A=C[nodo]if 0<=nodo<len(C)else _B
		for B in range(6):self.channels[B]=[]
		if A is _B:return
		for k in range(len(A[_E])):
			clave=Clave(A[_E][k],A[_C][k],A[_D][k])
			for B in range(6):self.channels[B].append(clave)
	def keys(self,ch):return self.channels.get(ch,[])
	def remove(self,seleccion):
		frames={round(f)for(A,f)in seleccion}
		for A in self.channels:self.channels[A]=[k for k in self.channels[A]if round(k.frame)not in frames]
def escribir_animacion(obj,canales):
	B=canales;out=bytearray()
	for(i,A)in enumerate(B):
		C=np.argsort(A[_E],kind='stable');n=len(C);out+=struct.pack(_M,4,1 if i==len(B)-1 else 0,n<<16,int(A.get(_I,0)))
		for k in C:E,F,G=(float(v)for v in A[_C][k]);rx,H,I=(float(v)for v in A[_D][k]);out+=struct.pack('<3fi',E,F,G,int(round(float(A[_E][k]))));out+=struct.pack(_H,rx,H,I,_A)
	if len(obj)>2 and len(obj[2])>len(out)and not any(obj[2][len(out):]):out+=b'\x00'*(len(obj[2])-len(out))
	D=list(obj);D[2]=bytes(out);return D
def canales_de_vista(canales,nodo,vista,ultimo):
	A=[dict(A,frames=A[_E].copy(),tras=A[_C].copy(),giro=A[_D].copy())for A in canales];claves=sorted(vista.keys(0),key=lambda k:k.frame)
	if 0<=nodo<len(A)and claves:A[nodo]={_E:np.array([k.frame for k in claves],np.float32),_C:np.array([k.tras for k in claves],np.float32),_D:np.array([k.giro for k in claves],np.float32),_I:int(ultimo)}
	return A
def insertar_clave(canales,nodo,frame,con_tras=_L,con_giro=_L):
	B=frame;A=canales[nodo];tras,giro=_clave(A,B);frames=list(A[_E])
	if B in frames:
		k=frames.index(B)
		if con_tras:A[_C][k]=tras
		if con_giro:A[_D][k]=giro
		return
	pos=int(np.searchsorted(A[_E],B));A[_E]=np.insert(A[_E],pos,B).astype(np.float32);A[_C]=np.insert(A[_C],pos,tras,axis=0).astype(np.float32);A[_D]=np.insert(A[_D],pos,giro,axis=0).astype(np.float32)
def simplificar(canal,tol_pos=.05,tol_giro=.002):
	A=canal;frames=A[_E]
	if len(frames)<3:return 0
	F=[0,len(frames)-1];D=[(0,len(frames)-1)]
	while D:
		a,b=D.pop()
		if b-a<2:continue
		B,E=_B,_A
		for k in range(a+1,b):
			t=_A if frames[b]==frames[a]else(frames[k]-frames[a])/(frames[b]-frames[a]);G=A[_C][a]*(1-t)+A[_C][b]*t;H=A[_D][a]*(1-t)+A[_D][b]*t;e=max(float(np.abs(A[_C][k]-G).max())/max(tol_pos,1e-06),float(np.abs(A[_D][k]-H).max())/max(tol_giro,1e-06))
			if e>E:B,E=k,e
		if B is not _B and E>_G:F.append(B);D+=[(a,B),(B,b)]
	C=sorted(set(F));I=len(frames)-len(C);A[_E]=frames[C].copy();A[_C]=A[_C][C].copy();A[_D]=A[_D][C].copy();return I
def minima_duracion(canales):A=canales;return int(max(max(A[_E])if len(A[_E])else 0 for A in A))+1 if A else 2
def set_duracion(canales,total):
	A=canales;total=max(minima_duracion(A),int(total))
	for B in A:B[_I]=total-1
	return A
def mover_clave(canal,frame,delta_tras=_B,delta_giro=_B):
	D=delta_giro;C=delta_tras;A=canal;B=int(np.argmin(np.abs(A[_E]-frame)))
	if C is not _B:A[_C][B]=A[_C][B]+np.asarray(C,np.float32)
	if D is not _B:A[_D][B]=A[_D][B]+np.asarray(D,np.float32)
	return int(round(float(A[_E][B])))
def duracion(obj):A=animacion(obj);return max((A[_I]for A in A),default=0)+1
def _clave(canal,frame):
	C=frame;A=canal;B=A[_E]
	if len(B)==1 or C<=B[0]:return A[_C][0],A[_D][0]
	if C>=B[-1]:return A[_C][-1],A[_D][-1]
	k=int(np.searchsorted(B,C,side='right'))-1;a,b=B[k],B[k+1];t=_A if b<=a else(C-a)/(b-a);return A[_C][k]*(1-t)+A[_C][k+1]*t,A[_D][k]*(1-t)+A[_D][k+1]*t
def _rotacion(rx,ry,rz):A,B=np.cos(-rx),np.sin(-rx);C,D=np.cos(ry),np.sin(ry);E,sz=np.cos(-rz),np.sin(-rz);F=np.array([[1,0,0],[0,A,-B],[0,B,A]],dtype=np.float32);G=np.array([[C,0,D],[0,1,0],[-D,0,C]],dtype=np.float32);H=np.array([[E,-sz,0],[sz,E,0],[0,0,1]],dtype=np.float32);return H@G@F
def esqueleto(obj):
	ns=nodos(obj);b=obj[1];A=[]
	for n in ns:
		i=n[_J];B=-1
		if i>0:B=i-1 if ns[i-1][_R]==0 else 0
		C=struct.unpack_from(_P,b,n[_Y]+48);A.append({_J:i,_K:B,_O:np.array(C,dtype=np.float32)})
	return A
def pose(obj,frame,canales=_B,huesos=_B):
	B=huesos;A=canales;A=animacion(obj)if A is _B else A;B=esqueleto(obj)if B is _B else B;C,D=[],[]
	for E in B:
		i=E[_J]
		if i<len(A):tras,giro=_clave(A[i],frame)
		else:tras,giro=np.zeros(3,np.float32),np.zeros(3,np.float32)
		r=_rotacion(*giro)
		if E[_K]<0:C.append(r);D.append(np.asarray(tras,dtype=np.float32))
		else:F,G=C[E[_K]],D[E[_K]];C.append(F@r);D.append(G+F@np.asarray(tras,dtype=np.float32))
	return C,D
def capas_esqueleto(obj):
	C=imagenes(obj);A={}
	for n in nodos(obj):
		for(k,D)in n[_N]:
			F=D.vertices
			for(a,G,H)in D.triangles():
				for i in(a,G,H):v=F[i];A.setdefault(k,[]).append((v.x,v.y,v.z,v.u,v.v,v.r/ESCALA_COLOR,v.g/ESCALA_COLOR,v.b/ESCALA_COLOR,v.a/ESCALA_COLOR,n[_J],v.w))
	E=[]
	for k in sorted(A):B=np.array(A[k],dtype=np.float32);E.append({_S:k,'img':C[k]if k<len(C)else _B,_T:B[:,:9].copy(),'nodo':B[:,9].astype(np.int32),'peso':B[:,10].copy()})
	return E
def deformar(capa,huesos,rots,poss,raiz_en_sitio=_L):
	F=poss;E=huesos;D=capa;base=D[_T][:,0:3];B=np.empty_like(base);I,J=D['nodo'],D['peso']
	for(i,G)in enumerate(E):
		A=I==i
		if not A.any():continue
		v=base[A];H=(v-G[_O])@rots[i].T+F[i];C=G[_K]
		if C>=0:K=E[C];L=(v-K[_O])@rots[C].T+F[C];w=J[A][:,_B];B[A]=H*w+L*(_G-w)
		else:B[A]=H
	if not raiz_en_sitio and E:B-=F[0]
	return B
def origen(obj):
	b=obj[2]
	if len(b)<48:return _A,_A,_A
	return struct.unpack_from(_P,b,16)
def _filas_color(pieza):
	C=pieza;D=[];B=_B
	for A in range(0,len(C)-16,4):
		r,g,b,a=struct.unpack_from(_H,C,A)
		if abs(a-TOPE)>.001:continue
		if not all(_A<=v<=255. for v in(r,g,b)):continue
		if B is _B:B=A%VERTICE
		if A%VERTICE==B:D.append(A)
	return D
def color(obj):
	A=_filas_color(obj[1])
	if not A:return
	B=[_A,_A,_A]
	for C in A:
		for(i,v)in enumerate(struct.unpack_from(_P,obj[1],C)):B[i]+=v
	n=len(A);return tuple(min(255,round(s/n*255./TOPE))for s in B)
def tenir(obj,rgb):
	E='<f';D=_filas_color(obj[1])
	if not D:return obj
	actual=color(obj)
	if actual is _B:return obj
	B=bytearray(obj[1])
	for A in range(3):
		destino=max(0,min(255,int(rgb[A])))
		if actual[A]>0:
			G=destino/actual[A]
			for C in D:v=struct.unpack_from(E,B,C+4*A)[0];struct.pack_into(E,B,C+4*A,max(_A,min(TOPE,v*G)))
		else:
			H=destino*TOPE/255.
			for C in D:struct.pack_into(E,B,C+4*A,H)
	F=list(obj);F[1]=bytes(B);return F
