_G='la malla no tiene triángulos'
_F='TTT'
_E=False
_D=1.
_C='BT3'
_B=True
_A=None
import math,struct
from.import brushes,displaylist,geometry
from.BT3 import vif_BT3 as vif
from.idioma import t as _tr
MAX_TIRA={_C:64,_F:120}
TIRA_POR_DEFECTO=30
RAW_MIN,RAW_MAX=-32768,32767
TOPE_VERTICES={_C:1024,_F:4096}
COLOR_TTT=63624
COLOR_BT3=128.,128.,128.,128.
def tiras(tris,maximo=TIRA_POR_DEFECTO):
	I=maximo;E,F=[],{}
	def M(v):
		if v not in F:F[v]=len(E);E.append(v)
		return F[v]
	A=[tuple(M(p)for p in A)for A in tris];G={}
	for(i,(a,b,B))in enumerate(A):
		for e in((a,b),(b,B),(B,a)):G.setdefault(frozenset(e),[]).append(i)
	C=[_E]*len(A)
	def N(t):return t,(t[1],t[2],t[0]),(t[2],t[0],t[1])
	def O(p,q,par):
		for i in G.get(frozenset((p,q)),()):
			if C[i]:continue
			w=next((x for x in A[i]if x!=p and x!=q),_A)
			if w is _A:continue
			if((p,w,q)if par else(p,q,w))in N(A[i]):return i,w
		return _A,_A
	J=[0]*len(A)
	for(i,(a,b,B))in enumerate(A):
		for e in((a,b),(b,B),(B,a)):J[i]+=len(G[frozenset(e)])-1
	P=sorted(range(len(A)),key=lambda i:J[i])
	def K(tira):
		A=tira
		while len(A)<I:
			B,w=O(A[-2],A[-1],(len(A)-2)%2==0)
			if B is _A:break
			C[B]=_B;A.append(w)
		return A
	def invertir(tira):
		r=tira[::-1]
		if len(r)%2:r.insert(0,r[0])
		return r
	L=[]
	for H in P:
		if C[H]:continue
		C[H]=_B;a,b,B=A[H];D=K([a,B,b])
		if len(D)<I:D=K(invertir(D))
		L.append(D)
	return E,L
def voltear(tris):return[(t[0],t[2],t[1])for t in tris]
def _vertice(x,y,z,u,v,color):return float(x),float(y),float(z),float(u),float(v),color
def _normal(tri):a,b,B=tri;A=[b[i]-a[i]for i in range(3)];w=[B[i]-a[i]for i in range(3)];return A[1]*w[2]-A[2]*w[1],A[2]*w[0]-A[0]*w[2],A[0]*w[1]-A[1]*w[0]
def _uv_plana(v,eje):
	if eje==0:return v[1]+.5,v[2]+.5
	if eje==1:return v[0]+.5,v[2]+.5
	return v[0]+.5,v[1]+.5
def _uv_cilindrica(v):return math.atan2(v[1],v[0])/(2.*math.pi)+.5,v[2]+.5
def _uvs(kind,tri):
	B=tri;n=_normal(B);C=max(range(3),key=lambda i:abs(n[i]))
	if kind in brushes.REDONDOS and C!=2:
		A=[_uv_cilindrica(v)for v in B];D=[A for(A,B)in A]
		if max(D)-min(D)>.5:A=[(A+_D if A<.5 else A,w)for(A,w)in A]
		return A
	return[_uv_plana(v,C)for v in B]
def desde_pieza(pieza,color,repite=_D):
	D=repite;A=pieza;E=A.triangles();B,F=brushes.unit_mesh(A.kind)
	if F:C=[(B[a],B[b],B[A])for(a,b,A)in F]
	elif A.tris is not _A and len(A.tris):C=[tuple(tuple(v)for v in t)for t in A.tris]
	else:C=E
	tris=[]
	for(loc,G)in zip(C,E):H=_uvs(A.kind,loc);tris.append(tuple(_vertice(*geometry.to_game(p),A*D,w*D,color)for(p,(A,w))in zip(G,H)))
	return tris
def _nib(c):return max(0,min(15,int(round(c*8.))))
def color_de(rgb,base):
	A=rgb
	if isinstance(base,tuple):return tuple(max(.0,min(255.,A*128.))for A in A)+(base[3],)
	return 61440|_nib(A[2])<<8|_nib(A[1])<<4|_nib(A[0])
def desde_triangulos(tris,color,usar_color=_E):
	A=[]
	for D in tris:
		B=[]
		for v in D:C=v[5]if usar_color and len(v)>5 else _A;B.append(_vertice(*geometry.to_game(v[:3]),v[3],v[4],color_de(C,color)if C else color))
		A.append(tuple(B))
	return A
def ordenar_por_localidad(tris,div=48):
	if len(tris)<2:return list(tris)
	A=[v[:3]for t in tris for v in t];B=[min(p[i]for p in A)for i in range(3)];C=[max(p[i]for p in A)for i in range(3)];ext=[C[i]-B[i]or _D for i in range(3)];D=sorted(range(3),key=lambda i:ext[i],reverse=_B)
	def E(t):A=[sum(v[A]for v in t)/3 for A in range(3)];return tuple(int((A[i]-B[i])/ext[i]*div)for i in D)
	return sorted(tris,key=E)
def partir(tris,tope):
	B,actual,A=[],[],set()
	for C in tris:
		D={v for v in C if v not in A}
		if actual and len(A)+len(D)>tope:B.append(actual);actual,A=[],set();D=set(C)
		actual.append(C);A|=D
	if actual:B.append(actual)
	return B
def reducir(tris,objetivo):
	if not tris or objetivo>=len(tris):return list(tris)
	C,B,D={},[],[]
	for I in tris:
		E=[]
		for v in I:
			clave=round(v[0],3),round(v[1],3),round(v[2],3);A=C.get(clave)
			if A is _A:A=len(B);C[clave]=A;B.append(clave)
			E.append(A)
		D.append(tuple(E))
	from.import collision as J;pos,K,M=J.decimar(B,D,objetivo=objetivo,detalle=_B);F=[]
	for(k,G)in K:
		if len(set(G))<3:continue
		H=tuple(_vertice(*pos[G[i]],tris[k][i][3],tris[k][i][4],tris[k][i][5])for i in range(3));a,b,L=[v[:3]for v in H];n=_cruz([b[i]-a[i]for i in range(3)],[L[i]-a[i]for i in range(3)])
		if sum(x*x for x in n)<1e-12:continue
		F.append(H)
	return F
def _cruz(a,b):return a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]
def _limita(v):return max(RAW_MIN,min(RAW_MAX,int(round(v))))
def _crudo_ttt(v):return displaylist.unit_to_raw(v[3]),displaylist.unit_to_raw(v[4]),v[5],_limita(v[0]*displaylist.POS_DIV[0]),_limita(v[1]*displaylist.POS_DIV[1]),_limita(v[2]*displaylist.POS_DIV[2])
def _crudo_bt3(v):r,g,b,a=v[5];return v[0],v[1],v[2],_D,r,g,b,a,v[3],v[4],_D,0
def _envolvente(crudos):A=crudos;B=[min(A[3+i]for A in A)for i in range(3)];C=[max(A[3+i]for A in A)for i in range(3)];return struct.unpack('<24f',geometry._box_bytes([(v-_D)/geometry.BOX_SCALE for v in B],[(v+_D)/geometry.BOX_SCALE for v in C]))
def dl_ttt(tris,envolvente=_B,invertir=_E):
	if not tris:raise ValueError(_tr(_G))
	B,C=tiras(tris,MAX_TIRA[_F]);A=[_crudo_ttt(v)for v in B];D=[[A[i]for i in(t[::-1]if invertir else t)]for t in C];E=list(_envolvente(A))if envolvente else _A;return displaylist.write_dl(D,E)
def paquete_bt3(tris,ext=_B,invertir=_E):
	if not tris:raise ValueError(_tr(_G))
	A,B=tiras(tris,MAX_TIRA[_C]-1);C=[_crudo_bt3(v)for v in A];D=[[C[i]for i in([t[0]]+list(t)if invertir else t)]for t in B];return vif.write_packet(D,ext)
def geometria(fmt,tris,ext=_B,envolvente=_B,invertir=_A):
	if invertir is _A:invertir=fmt==_C
	if fmt==_C:return paquete_bt3(tris,ext=ext,invertir=invertir)
	return dl_ttt(tris,envolvente=envolvente,invertir=invertir)
def insertar_varias(m,fmt,piezas,grupo,ext=_A,envolvente=_B,invertir=_A,flags=0):
	D='tex';B=grupo
	if ext is _A:ext=int(flags)==0
	A=[]
	for(tris,tex)in piezas:
		C=geometria(fmt,tris,ext=ext,envolvente=envolvente,invertir=invertir)
		if fmt==_C:A.append({'dl':C,D:int(tex),'flags':int(flags)})
		else:A.append({'dl':C,D:int(tex),'f00':0,'f10':0,'f18':0,'anim':0})
	if not A:raise ValueError(_tr(_G))
	if fmt==_C:from.BT3 import mpart_BT3 as E;return E.add_parts(m,A,B)
	from.import builder as F;base=len(m.groups[B].parts);G,n=F.add_parts(m,A,B);return G,[(B,base+i)for i in range(n)]
def insertar(m,fmt,tris,tex,grupo,**kw):return insertar_varias(m,fmt,[(tris,tex)],grupo,**kw)
def leer_parte(m,fmt,parte):
	E=parte
	if fmt==_C:
		A=[]
		for B in E.dl.strips:
			C=[(v.raw_pos[0],v.raw_pos[1],v.raw_pos[2],v.raw_uv[0],v.raw_uv[1],tuple(v.raw_color))for v in B.vertices]
			for D in B.triangles():
				if len(set(C[i][:3]for i in D))==3:A.append(tuple(C[i]for i in D))
		return A
	F=displaylist.parse(m.data,E.dl_off,E.dl_size);A=[]
	for B in F.strips:
		C=[(v.raw_pos[0]/displaylist.POS_DIV[0],v.raw_pos[1]/displaylist.POS_DIV[1],v.raw_pos[2]/displaylist.POS_DIV[2],v.u,v.v,v.raw_color)for v in B.vertices]
		for D in B.triangles():
			if len(set(C[i][:3]for i in D))==3:A.append(tuple(C[i]for i in D))
	return A
