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
	try:A=paquete()
	except Exception:return
	for t in A.get('textures',[]):
		i=builder.same_texture(m,t,t['pix_bytes'],t['clut_bytes'])
		if i is not _A:return i
def partes(m):
	A=indice_textura(m)
	if A is _A or GRUPO>=len(m.groups):return[]
	return[p for p in m.groups[GRUPO].parts if p.tex_index==A]
def velocidad(m):
	A=partes(m)
	if not A:return VELOCIDAD
	B,v=bma7.anim_speeds(A[0].anim);return max(abs(B),abs(v))or VELOCIDAD
def set_velocidad(datos,ps,valor):
	A=datos;v=max(1,min(127,int(valor)))
	for p in ps:A=bma7.set_part_anim(A,p,v,v)
	return A
def fusionar(paq):
	M='f18';L='f10';K='f00';J='anim';I='tex';A=paq.get('parts',[])
	if not A:raise ValueError(_tr('el paquete no contiene partes'))
	F={p.get(I,0)for p in A}
	if len(F)>1:raise ValueError(_tr('las partes no comparten textura'))
	G={p.get(J,0)for p in A}
	if len(G)>1:raise ValueError(_tr('las partes no comparten animación'))
	D=[];B=[_A]*3;C=[_A]*3
	for p in A:
		crudo=p['dl_bytes'];E=displaylist.parse(crudo,0,len(crudo))
		if E.anomalies:raise ValueError(_tr('{0}: {1}').format(p.get('name','?'),E.anomalies[0]))
		for H in E.strips:
			D.append([(v.raw_uv[0],v.raw_uv[1],v.raw_color,*v.raw_pos)for v in H.vertices])
			for v in H.vertices:
				for a in range(3):x=v.raw_pos[a];B[a]=x if B[a]is _A else min(B[a],x);C[a]=x if C[a]is _A else max(C[a],x)
	if B[0]is _A:raise ValueError(_tr('las partes no tienen vértices'))
	N=struct.unpack('<24f',geometry._box_bytes([(v-1.)/geometry.BOX_SCALE for v in B],[(v+1.)/geometry.BOX_SCALE for v in C]));base=A[0];return{'dl':displaylist.write_dl(D,list(N)),I:F.pop(),K:base.get(K,0),L:base.get(L,0),M:base.get(M,0),J:G.pop(),'tiras':len(D)}
