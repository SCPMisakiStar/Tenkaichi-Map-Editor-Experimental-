_F='la malla no tiene triángulos'
_E='TTT'
_D=False
_C=True
_B='BT3'
_A=None
import math,struct
from.import brushes,displaylist,geometry
from.BT3 import vif_BT3 as vif
from.idioma import t as _tr
MAX_TIRA={_B:64,_E:120}
TIRA_POR_DEFECTO=30
RAW_MIN,RAW_MAX=-32768,32767
TOPE_VERTICES={_B:1024,_E:4096}
COLOR_TTT=63624
COLOR_BT3=128.,128.,128.,128.
def tiras(tris,maximo=TIRA_POR_DEFECTO):
	M=maximo;G,H=[],{}
	def Q(v):
		if v not in H:H[v]=len(G);G.append(v)
		return H[v]
	A=[tuple(Q(p)for p in A)for A in tris];I={}
	for(J,(B,C,D))in enumerate(A):
		for K in((B,C),(C,D),(D,B)):I.setdefault(frozenset(K),[]).append(J)
	E=[_D]*len(A)
	def R(t):return t,(t[1],t[2],t[0]),(t[2],t[0],t[1])
	def S(p,q,par):
		for B in I.get(frozenset((p,q)),()):
			if E[B]:continue
			C=next((A for A in A[B]if A!=p and A!=q),_A)
			if C is _A:continue
			if((p,C,q)if par else(p,q,C))in R(A[B]):return B,C
		return _A,_A
	N=[0]*len(A)
	for(J,(B,C,D))in enumerate(A):
		for K in((B,C),(C,D),(D,B)):N[J]+=len(I[frozenset(K)])-1
	T=sorted(range(len(A)),key=lambda i:N[i])
	def O(tira):
		A=tira
		while len(A)<M:
			B,C=S(A[-2],A[-1],(len(A)-2)%2==0)
			if B is _A:break
			E[B]=_C;A.append(C)
		return A
	def invertir(tira):
		A=tira[::-1]
		if len(A)%2:A.insert(0,A[0])
		return A
	P=[]
	for L in T:
		if E[L]:continue
		E[L]=_C;B,C,D=A[L];F=O([B,D,C])
		if len(F)<M:F=O(invertir(F))
		P.append(F)
	return G,P
def voltear(tris):return[(A[0],A[2],A[1])for A in tris]
def _vertice(x,y,z,u,v,color):return float(x),float(y),float(z),float(u),float(v),color
def _normal(tri):C,D,E=tri;A=[D[A]-C[A]for A in range(3)];B=[E[A]-C[A]for A in range(3)];return A[1]*B[2]-A[2]*B[1],A[2]*B[0]-A[0]*B[2],A[0]*B[1]-A[1]*B[0]
def _uv_plana(v,eje):
	if eje==0:return v[1]+.5,v[2]+.5
	if eje==1:return v[0]+.5,v[2]+.5
	return v[0]+.5,v[1]+.5
def _uv_cilindrica(v):return math.atan2(v[1],v[0])/(2.*math.pi)+.5,v[2]+.5
def _uvs(kind,tri):
	B=tri;E=_normal(B);C=max(range(3),key=lambda i:abs(E[i]))
	if kind in brushes.REDONDOS and C!=2:
		A=[_uv_cilindrica(A)for A in B];D=[A for(A,B)in A]
		if max(D)-min(D)>.5:A=[(A+1. if A<.5 else A,B)for(A,B)in A]
		return A
	return[_uv_plana(A,C)for A in B]
def desde_pieza(pieza,color,repite=1.):
	D=repite;A=pieza;E=A.triangles();B,F=brushes.unit_mesh(A.kind)
	if F:C=[(B[A],B[C],B[D])for(A,C,D)in F]
	elif A.tris is not _A and len(A.tris):C=[tuple(tuple(A)for A in A)for A in A.tris]
	else:C=E
	tris=[]
	for(G,H)in zip(C,E):I=_uvs(A.kind,G);tris.append(tuple(_vertice(*geometry.to_game(p),A*D,B*D,color)for(p,(A,B))in zip(H,I)))
	return tris
def _nib(c):return max(0,min(15,int(round(c*8.))))
def color_de(rgb,base):
	A=rgb
	if isinstance(base,tuple):return tuple(max(.0,min(255.,A*128.))for A in A)+(base[3],)
	return 61440|_nib(A[2])<<8|_nib(A[1])<<4|_nib(A[0])
def desde_triangulos(tris,color,usar_color=_D):
	B=color;C=[]
	for F in tris:
		D=[]
		for A in F:E=A[5]if usar_color and len(A)>5 else _A;D.append(_vertice(*geometry.to_game(A[:3]),A[3],A[4],color_de(E,B)if E else B))
		C.append(tuple(D))
	return C
def partir(tris,tope):
	C,A,B=[],[],set()
	for D in tris:
		E={A for A in D if A not in B}
		if A and len(B)+len(E)>tope:C.append(A);A,B=[],set();E=set(D)
		A.append(D);B|=E
	if A:C.append(A)
	return C
def reducir(tris,objetivo):
	if not tris or objetivo>=len(tris):return list(tris)
	E,B,F={},[],[]
	for L in tris:
		G=[]
		for C in L:
			clave=round(C[0],3),round(C[1],3),round(C[2],3);A=E.get(clave)
			if A is _A:A=len(B);E[clave]=A;B.append(clave)
			G.append(A)
		F.append(tuple(G))
	from.import collision as M;pos,N,R=M.decimar(B,F,objetivo=objetivo,detalle=_C);H=[]
	for(D,I)in N:
		if len(set(I))<3:continue
		J=tuple(_vertice(*pos[I[A]],tris[D][A][3],tris[D][A][4],tris[D][A][5])for A in range(3));K,O,P=[A[:3]for A in J];Q=_cruz([O[A]-K[A]for A in range(3)],[P[A]-K[A]for A in range(3)])
		if sum(A*A for A in Q)<1e-12:continue
		H.append(J)
	return H
def _cruz(a,b):return a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]
def _limita(v):return max(RAW_MIN,min(RAW_MAX,int(round(v))))
def _crudo_ttt(v):return displaylist.unit_to_raw(v[3]),displaylist.unit_to_raw(v[4]),v[5],_limita(v[0]*displaylist.POS_DIV[0]),_limita(v[1]*displaylist.POS_DIV[1]),_limita(v[2]*displaylist.POS_DIV[2])
def _crudo_bt3(v):A,B,C,D=v[5];return v[0],v[1],v[2],1.,A,B,C,D,v[3],v[4],1.,0
def _envolvente(crudos):A=crudos;B=[min(A[3+B]for A in A)for B in range(3)];C=[max(A[3+B]for A in A)for B in range(3)];return struct.unpack('<24f',geometry._box_bytes([(A-1.)/geometry.BOX_SCALE for A in B],[(A+1.)/geometry.BOX_SCALE for A in C]))
def dl_ttt(tris,envolvente=_C,invertir=_D):
	if not tris:raise ValueError(_tr(_F))
	B,C=tiras(tris,MAX_TIRA[_E]);A=[_crudo_ttt(A)for A in B];D=[[A[B]for B in(B[::-1]if invertir else B)]for B in C];E=list(_envolvente(A))if envolvente else _A;return displaylist.write_dl(D,E)
def paquete_bt3(tris,ext=_C,invertir=_D):
	if not tris:raise ValueError(_tr(_F))
	A,B=tiras(tris,MAX_TIRA[_B]-1);C=[_crudo_bt3(A)for A in A];D=[[C[A]for A in([A[0]]+list(A)if invertir else A)]for A in B];return vif.write_packet(D,ext)
def geometria(fmt,tris,ext=_C,envolvente=_C,invertir=_A):
	if invertir is _A:invertir=fmt==_B
	if fmt==_B:return paquete_bt3(tris,ext=ext,invertir=invertir)
	return dl_ttt(tris,envolvente=envolvente,invertir=invertir)
def insertar_varias(m,fmt,piezas,grupo,ext=_A,envolvente=_C,invertir=_A,flags=0):
	D='tex';B=grupo
	if ext is _A:ext=int(flags)==0
	A=[]
	for(tris,tex)in piezas:
		C=geometria(fmt,tris,ext=ext,envolvente=envolvente,invertir=invertir)
		if fmt==_B:A.append({'dl':C,D:int(tex),'flags':int(flags)})
		else:A.append({'dl':C,D:int(tex),'f00':0,'f10':0,'f18':0,'anim':0})
	if not A:raise ValueError(_tr(_F))
	if fmt==_B:from.BT3 import mpart_BT3 as E;return E.add_parts(m,A,B)
	from.import builder as F;base=len(m.groups[B].parts);G,H=F.add_parts(m,A,B);return G,[(B,base+A)for A in range(H)]
def insertar(m,fmt,tris,tex,grupo,**A):return insertar_varias(m,fmt,[(tris,tex)],grupo,**A)
def leer_parte(m,fmt,parte):
	E=parte
	if fmt==_B:
		A=[]
		for B in E.dl.strips:
			C=[(A.raw_pos[0],A.raw_pos[1],A.raw_pos[2],A.raw_uv[0],A.raw_uv[1],tuple(A.raw_color))for A in B.vertices]
			for D in B.triangles():
				if len(set(C[A][:3]for A in D))==3:A.append(tuple(C[A]for A in D))
		return A
	F=displaylist.parse(m.data,E.dl_off,E.dl_size);A=[]
	for B in F.strips:
		C=[(A.raw_pos[0]/displaylist.POS_DIV[0],A.raw_pos[1]/displaylist.POS_DIV[1],A.raw_pos[2]/displaylist.POS_DIV[2],A.u,A.v,A.raw_color)for A in B.vertices]
		for D in B.triangles():
			if len(set(C[A][:3]for A in D))==3:A.append(tuple(C[A]for A in D))
	return A
