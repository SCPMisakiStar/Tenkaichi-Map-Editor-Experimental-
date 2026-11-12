_E='ignore'
_D=None
_C='tris'
_B=1.
_A=.0
import os
from.idioma import t as _tr
EXT='.obj'
EJES='Y','Z'
def _flotantes(partes):
	out=[]
	for p in partes:
		try:out.append(float(p))
		except ValueError:out.append(_A)
	return out
def _indice(texto,total):n=int(texto);return n-1 if n>0 else total+n
def _a_visor(p,eje):
	if eje=='Z':return p[0],p[1],p[2]
	return p[0],-p[2],p[1]
def _resta(a,b):return a[0]-b[0],a[1]-b[1],a[2]-b[2]
def _cruz(a,b):return a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]
def _punto(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def _largo(a):return _punto(a,a)**.5
def _newell(cara):
	A=cara;n=[_A,_A,_A]
	for(i,a)in enumerate(A):b=A[(i+1)%len(A)];n[0]+=(a[1]-b[1])*(a[2]+b[2]);n[1]+=(a[2]-b[2])*(a[0]+b[0]);n[2]+=(a[0]-b[0])*(a[1]+b[1])
	return tuple(n)
def _plano(cara):
	n=_newell(cara)
	if _largo(n)<1e-12:n=_A,_A,_B
	k=min(range(3),key=lambda i:abs(n[i]));C=[_A,_A,_A];C[k]=_B;A=_cruz(n,tuple(C));B=_largo(A)
	if B<1e-12:A=_B,_A,_A;B=_B
	A=tuple(A/B for A in A);v=_cruz(n,A);D=_largo(v)or _B;v=tuple(A/D for A in v);return[(_punto(p[:3],A),_punto(p[:3],v))for p in cara]
def _area2(a,b,c):return(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def _dentro(a,b,c,p):A=_area2(a,b,p);B=_area2(b,c,p);C=_area2(c,a,p);return not((A<0 or B<0 or C<0)and(A>0 or B>0 or C>0))
def _calidad(a,b,c):A=_largo(_resta(b,a))**2,_largo(_resta(c,b))**2,_largo(_resta(a,c))**2;B=_largo(_cruz(_resta(b,a),_resta(c,a)))/2.;total=sum(A);return _A if total<1e-12 else 4.*3**.5*B/total
def _cuadrilatero(cara):
	B=cara;A=_plano(B);D=[]
	for F in(0,1):
		if F==0:C=(0,1,2),(0,2,3);E=_area2(A[0],A[2],A[1])*_area2(A[0],A[2],A[3])<0
		else:C=(0,1,3),(1,2,3);E=_area2(A[1],A[3],A[2])*_area2(A[1],A[3],A[0])<0
		G=min(_calidad(B[i][:3],B[A][:3],B[k][:3])for(i,A,k)in C);D.append((E,G,C))
	D.sort(key=lambda o:(o[0],o[1]),reverse=True);C=D[0][2];return[(B[i],B[A],B[k])for(i,A,k)in C]
def _orejas(cara):
	B=cara;C=_plano(B);A=list(range(len(B)));G=sum(_area2(C[0],C[A[i]],C[A[i+1]])for i in range(1,len(A)-1))
	if G<0:A.reverse()
	E=[];F=0
	while len(A)>3 and F<len(B)*len(B):
		F+=1
		for k in range(len(A)):
			a,b,D=A[k-1],A[k],A[(k+1)%len(A)]
			if _area2(C[a],C[b],C[D])<=0:continue
			H=[i for i in A if i not in(a,b,D)]
			if any(_dentro(C[a],C[b],C[D],C[i])for i in H):continue
			E.append((B[a],B[b],B[D]));A.remove(b);break
		else:break
	for k in range(1,len(A)-1):E.append((B[A[0]],B[A[k]],B[A[k+1]]))
	return E
def _degenerado(tri):
	a,b,A=[t[:3]for t in tri]
	if a==b or b==A or a==A:return True
	return _largo(_cruz(_resta(b,a),_resta(A,a)))<1e-09
def triangular(cara):
	A=cara
	if len(A)<3:return[]
	if len(A)==3:tris=[tuple(A)]
	elif len(A)==4:tris=_cuadrilatero(A)
	else:tris=_orejas(A)
	return[t for t in tris if not _degenerado(t)]
def _mtl(ruta,base):
	C='imagen';A={};actual=_D
	try:D=open(ruta,encoding='utf-8',errors=_E)
	except OSError:return A
	with D:
		for F in D:
			B=F.split()
			if not B:continue
			clave=B[0].lower()
			if clave=='newmtl':actual=' '.join(B[1:]);A[actual]={C:_D}
			elif clave in('map_kd','map_ka')and actual and len(B)>1:
				archivo=B[-1].replace('\\','/');E=archivo if os.path.isabs(archivo)else os.path.join(base,archivo)
				if os.path.isfile(E)and not A[actual][C]:A[actual][C]=E
	return A
def leer(ruta,escala=_B,eje='Y',voltear_v=True):
	D=ruta;base=os.path.dirname(os.path.abspath(D));pos,B,E=[],[],[];H={};piezas={};actual=''
	with open(D,encoding='utf-8',errors=_E)as J:
		for K in J:
			A=K.split()
			if not A:continue
			clave=A[0].lower()
			if clave=='v':
				v=_flotantes(A[1:4])
				while len(v)<3:v.append(_A)
				pos.append(tuple(A*escala for A in _a_visor(v,eje)));extra=_flotantes(A[4:7]);E.append(tuple(extra)if len(extra)==3 else _D)
			elif clave=='vt':
				v=_flotantes(A[1:3])
				while len(v)<2:v.append(_A)
				B.append((v[0],_B-v[1]if voltear_v else v[1]))
			elif clave=='mtllib':H.update(_mtl(os.path.join(base,' '.join(A[1:])),base))
			elif clave=='usemtl':actual=' '.join(A[1:])
			elif clave=='f':
				F=[]
				for L in A[1:]:
					C=L.split('/');G=_indice(C[0],len(pos));I=_indice(C[1],len(B))if len(C)>1 and C[1]else-1
					if not 0<=G<len(pos):F=[];break
					M=B[I]if 0<=I<len(B)else(_A,_A);F.append(pos[G]+M+(E[G],))
				piezas.setdefault(actual,[]).extend(triangular(F))
	if not piezas:raise ValueError(_tr('el archivo no contiene caras'))
	return{'nombre':os.path.splitext(os.path.basename(D))[0],'materiales':H,'color':any(A is not _D for A in E),'piezas':[{'material':k,_C:v}for(k,v)in piezas.items()]}
def caja(piezas):A=[v for p in piezas for A in p[_C]for v in A];B=[min(v[i]for v in A)for i in range(3)];C=[max(v[i]for v in A)for i in range(3)];return B,C
def medida(piezas):A,B=caja(piezas);return[B[i]-A[i]for i in range(3)]
def apoyar(piezas,destino):
	A,B=caja(piezas);dx=destino[0]-(A[0]+B[0])/2.;C=destino[1]-(A[1]+B[1])/2.;D=destino[2]-A[2]
	for p in piezas:p[_C]=[tuple((v[0]+dx,v[1]+C,v[2]+D)+tuple(v[3:])for v in A)for A in p[_C]]
	return piezas
def colocar(piezas,destino):
	dx,A,B=destino[0],destino[1],destino[2]
	if not(dx or A or B):return piezas
	for p in piezas:p[_C]=[tuple((v[0]+dx,v[1]+A,v[2]+B)+tuple(v[3:])for v in C)for C in p[_C]]
	return piezas
