_E='ignore'
_D='tris'
_C=None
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
def _indice(texto,total):A=int(texto);return A-1 if A>0 else total+A
def _a_visor(p,eje):
	if eje=='Z':return p[0],p[1],p[2]
	return p[0],-p[2],p[1]
def _resta(a,b):return a[0]-b[0],a[1]-b[1],a[2]-b[2]
def _cruz(a,b):return a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]
def _punto(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def _largo(a):return _punto(a,a)**.5
def _newell(cara):
	D=cara;C=[_A,_A,_A]
	for(E,A)in enumerate(D):B=D[(E+1)%len(D)];C[0]+=(A[1]-B[1])*(A[2]+B[2]);C[1]+=(A[2]-B[2])*(A[0]+B[0]);C[2]+=(A[0]-B[0])*(A[1]+B[1])
	return tuple(C)
def _plano(cara):
	B=_newell(cara)
	if _largo(B)<1e-12:B=_A,_A,_B
	F=min(range(3),key=lambda i:abs(B[i]));E=[_A,_A,_A];E[F]=_B;A=_cruz(B,tuple(E));D=_largo(A)
	if D<1e-12:A=_B,_A,_A;D=_B
	A=tuple(A/D for A in A);C=_cruz(B,A);G=_largo(C)or _B;C=tuple(A/G for A in C);return[(_punto(p[:3],A),_punto(p[:3],C))for p in cara]
def _area2(a,b,c):return(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def _dentro(a,b,c,p):A=_area2(a,b,p);B=_area2(b,c,p);C=_area2(c,a,p);return not((A<0 or B<0 or C<0)and(A>0 or B>0 or C>0))
def _calidad(a,b,c):B=_largo(_resta(b,a))**2,_largo(_resta(c,b))**2,_largo(_resta(a,c))**2;C=_largo(_cruz(_resta(b,a),_resta(c,a)))/2.;A=sum(B);return _A if A<1e-12 else 4.*3**.5*C/A
def _cuadrilatero(cara):
	B=cara;A=_plano(B);D=[]
	for F in(0,1):
		if F==0:C=(0,1,2),(0,2,3);E=_area2(A[0],A[2],A[1])*_area2(A[0],A[2],A[3])<0
		else:C=(0,1,3),(1,2,3);E=_area2(A[1],A[3],A[2])*_area2(A[1],A[3],A[0])<0
		G=min(_calidad(B[A][:3],B[C][:3],B[D][:3])for(A,C,D)in C);D.append((E,G,C))
	D.sort(key=lambda o:(o[0],o[1]),reverse=True);C=D[0][2];return[(B[A],B[C],B[D])for(A,C,D)in C]
def _orejas(cara):
	B=cara;C=_plano(B);A=list(range(len(B)));J=sum(_area2(C[0],C[A[B]],C[A[B+1]])for B in range(1,len(A)-1))
	if J<0:A.reverse()
	H=[];I=0
	while len(A)>3 and I<len(B)*len(B):
		I+=1
		for D in range(len(A)):
			F,E,G=A[D-1],A[D],A[(D+1)%len(A)]
			if _area2(C[F],C[E],C[G])<=0:continue
			K=[A for A in A if A not in(F,E,G)]
			if any(_dentro(C[F],C[E],C[G],C[A])for A in K):continue
			H.append((B[F],B[E],B[G]));A.remove(E);break
		else:break
	for D in range(1,len(A)-1):H.append((B[A[0]],B[A[D]],B[A[D+1]]))
	return H
def _degenerado(tri):
	A,B,C=[A[:3]for A in tri]
	if A==B or B==C or A==C:return True
	return _largo(_cruz(_resta(B,A),_resta(C,A)))<1e-09
def triangular(cara):
	A=cara
	if len(A)<3:return[]
	if len(A)==3:tris=[tuple(A)]
	elif len(A)==4:tris=_cuadrilatero(A)
	else:tris=_orejas(A)
	return[A for A in tris if not _degenerado(A)]
def _mtl(ruta,base):
	D='imagen';A={};B=_C
	try:E=open(ruta,encoding='utf-8',errors=_E)
	except OSError:return A
	with E:
		for G in E:
			C=G.split()
			if not C:continue
			clave=C[0].lower()
			if clave=='newmtl':B=' '.join(C[1:]);A[B]={D:_C}
			elif clave in('map_kd','map_ka')and B and len(C)>1:
				archivo=C[-1].replace('\\','/');F=archivo if os.path.isabs(archivo)else os.path.join(base,archivo)
				if os.path.isfile(F)and not A[B][D]:A[B][D]=F
	return A
def leer(ruta,escala=_B,eje='Y',voltear_v=True):
	E=ruta;base=os.path.dirname(os.path.abspath(E));pos,C,F=[],[],[];I={};piezas={};J=''
	with open(E,encoding='utf-8',errors=_E)as L:
		for M in L:
			B=M.split()
			if not B:continue
			clave=B[0].lower()
			if clave=='v':
				A=_flotantes(B[1:4])
				while len(A)<3:A.append(_A)
				pos.append(tuple(A*escala for A in _a_visor(A,eje)));extra=_flotantes(B[4:7]);F.append(tuple(extra)if len(extra)==3 else _C)
			elif clave=='vt':
				A=_flotantes(B[1:3])
				while len(A)<2:A.append(_A)
				C.append((A[0],_B-A[1]if voltear_v else A[1]))
			elif clave=='mtllib':I.update(_mtl(os.path.join(base,' '.join(B[1:])),base))
			elif clave=='usemtl':J=' '.join(B[1:])
			elif clave=='f':
				G=[]
				for N in B[1:]:
					D=N.split('/');H=_indice(D[0],len(pos));K=_indice(D[1],len(C))if len(D)>1 and D[1]else-1
					if not 0<=H<len(pos):G=[];break
					O=C[K]if 0<=K<len(C)else(_A,_A);G.append(pos[H]+O+(F[H],))
				piezas.setdefault(J,[]).extend(triangular(G))
	if not piezas:raise ValueError(_tr('el archivo no contiene caras'))
	return{'nombre':os.path.splitext(os.path.basename(E))[0],'materiales':I,'color':any(A is not _C for A in F),'piezas':[{'material':A,_D:B}for(A,B)in piezas.items()]}
def caja(piezas):A=[B for p in piezas for A in p[_D]for B in A];B=[min(A[B]for A in A)for B in range(3)];C=[max(A[B]for A in A)for B in range(3)];return B,C
def medida(piezas):B,C=caja(piezas);return[C[A]-B[A]for A in range(3)]
def apoyar(piezas,destino):
	A,B=caja(piezas);C=destino[0]-(A[0]+B[0])/2.;D=destino[1]-(A[1]+B[1])/2.;E=destino[2]-A[2]
	for p in piezas:p[_D]=[tuple((A[0]+C,A[1]+D,A[2]+E)+tuple(A[3:])for A in A)for A in p[_D]]
	return piezas
