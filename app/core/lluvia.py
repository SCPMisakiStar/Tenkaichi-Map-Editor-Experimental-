_A=None
import os,struct
from.import bma7,builder,displaylist,geometry,mpart,recursos
from.idioma import t as _tr
CARPETA=recursos.assets('lluvia')
ARCHIVO='lluvia.mpart'
GRUPO=7
VELOCIDAD=26
_cache=_A
def ruta():return os.path.join(CARPETA,ARCHIVO)
def disponible():return os.path.isfile(ruta())
def paquete():
	global _cache
	if not disponible():raise ValueError(_tr('falta {0} en app/assets/lluvia').format(ARCHIVO))
	if _cache is _A:_cache=mpart.load(ruta())
	return _cache
def indice_textura(m):
	try:C=paquete()
	except Exception:return
	for A in C.get('textures',[]):
		B=builder.same_texture(m,A,A['pix_bytes'],A['clut_bytes'])
		if B is not _A:return B
def partes(m):
	A=indice_textura(m)
	if A is _A or GRUPO>=len(m.groups):return[]
	return[p for p in m.groups[GRUPO].parts if p.tex_index==A]
def velocidad(m):
	A=partes(m)
	if not A:return VELOCIDAD
	B,C=bma7.anim_speeds(A[0].anim);return max(abs(B),abs(C))or VELOCIDAD
def set_velocidad(datos,ps,valor):
	A=datos;B=max(1,min(127,int(valor)))
	for p in ps:A=bma7.set_part_anim(A,p,B,B)
	return A
def fusionar(paq):
	O='f18';N='f10';M='f00';L='anim';K='tex';B=paq.get('parts',[])
	if not B:raise ValueError(_tr('el paquete no contiene partes'))
	H={p.get(K,0)for p in B}
	if len(H)>1:raise ValueError(_tr('las partes no comparten textura'))
	I={p.get(L,0)for p in B}
	if len(I)>1:raise ValueError(_tr('las partes no comparten animación'))
	F=[];C=[_A]*3;D=[_A]*3
	for p in B:
		crudo=p['dl_bytes'];G=displaylist.parse(crudo,0,len(crudo))
		if G.anomalies:raise ValueError(_tr('{0}: {1}').format(p.get('name','?'),G.anomalies[0]))
		for J in G.strips:
			F.append([(A.raw_uv[0],A.raw_uv[1],A.raw_color,*A.raw_pos)for A in J.vertices])
			for P in J.vertices:
				for A in range(3):E=P.raw_pos[A];C[A]=E if C[A]is _A else min(C[A],E);D[A]=E if D[A]is _A else max(D[A],E)
	if C[0]is _A:raise ValueError(_tr('las partes no tienen vértices'))
	Q=struct.unpack('<24f',geometry._box_bytes([(A-1.)/geometry.BOX_SCALE for A in C],[(A+1.)/geometry.BOX_SCALE for A in D]));base=B[0];return{'dl':displaylist.write_dl(F,list(Q)),K:H.pop(),M:base.get(M,0),N:base.get(N,0),O:base.get(O,0),L:I.pop(),'tiras':len(F)}
