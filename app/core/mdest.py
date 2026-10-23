_J='textures'
_I='collision'
_H='group'
_G='clut'
_F='pix'
_E='fragments'
_D='states'
_C='parts'
_B='TTT'
_A=None
import json,os,struct
from.mpart import _tex_info,_tex_info_bt3
from.idioma import t as _tr
MAGIC=b'MDEST1\x00\x00'
VERSION=1
EXT='.mdest'
def _parts_spec(m,keys,guardar,indices,texturas,fmt=_B):
	G=texturas;C=guardar;H=[];D=_A;bt3=fmt=='BT3'
	if bt3:from.BT3 import ctex_BT3 as J
	for(E,I)in keys:
		if not(0<=E<len(m.groups)and 0<=I<len(m.groups[E].parts)):continue
		p=m.groups[E].parts[I]
		if p.tex_index not in indices:
			A=m.textures[p.tex_index]
			if bt3:B=_tex_info_bt3(m,p.tex_index);K,L=J.raw_buffers(m.data,A);B[_F]=C(K);B[_G]=C(L)
			else:B=_tex_info(m,p.tex_index);B[_F]=C(m.data[A.pix_off:A.pix_off+A.pix_size]);B[_G]=C(m.data[A.clut_off:A.clut_off+A.clut_size])
			indices[p.tex_index]=len(G);G.append(B)
		D=E if D is _A else D;F={'tex':indices[p.tex_index],_H:E,'dl':C(m.data[p.dl_off:p.dl_off+p.dl_size])}
		if bt3:F['flags']=p.flags
		else:F.update({'f00':p.f00,'f10':p.f10,'f18':p.f18})
		H.append(F)
	return H,2 if D is _A else D
def _collision_spec(m,ex):
	B=[]
	for D in m.sp2:
		for A in D.submeshes:
			if A.ex_ref!=ex or not A.mesh:continue
			tris,flags=[],[]
			for C in A.mesh.faces:tris.append([[float(A)for A in A.mesh.vertices[B][:3]]for B in C.idx]);flags.append(int(C.flag))
			if tris:B.append({'flag':int(A.flag),'tris':tris,'flags':flags})
	return B
def package(m,d,nombre='',fmt=_B):
	O='head';N='radius';M='duration';L='kind';G='pos';H=[];B=0
	def I(datos):A=datos;nonlocal B;H.append(bytes(A));pos=B;B+=len(A);return[pos,len(A)]
	indices,C={},[];estados=[]
	for D in d.states:E,F=_parts_spec(m,D.keys,I,indices,C,fmt);estados.append({'slot':D.slot,L:int(getattr(D,L,1)),_H:F,_C:E})
	J=[]
	for A in d.fragments:
		E,F=_parts_spec(m,A.keys,I,indices,C,fmt);K=_A
		if A.rel is not _A:K={M:int(A.rel.duration),'keys':[{G:[float(A)for A in A.pos],'time':int(A.time)}for A in A.rel.keys]}
		J.append({_H:F,_C:E,'track':K})
	P={'version':VERSION,'fmt':fmt,'name':nombre or f"destructible_{d.index}",M:int(d.duration),'trigger':_A if not d.trigger else{G:[float(A)for A in d.trigger[G]],N:float(d.trigger[N]),O:[int(A)for A in d.trigger.get(O)or[]]},_D:estados,_E:J,_I:_collision_spec(m,d.index),_J:C};return P,H
def _inflar(cab,cuerpo):
	D=cuerpo;A=cab
	def C(par):
		A,size=par
		if A+size>len(D):raise ValueError(_tr('paquete truncado'))
		return D[A:A+size]
	for B in A.get(_J,[]):B['pix_bytes']=C(B[_F]);B['clut_bytes']=C(B[_G])
	for E in A.get(_D,[])+A.get(_E,[]):
		for p in E.get(_C,[]):p['dl_bytes']=C(p['dl'])
	return A
def inline(m,d,nombre='',fmt=_B):A,B=package(m,d,nombre,fmt);return _inflar(A,b''.join(B))
def save(path,m,d,nombre='',fmt=_B):
	B,C=package(m,d,nombre,fmt);crudo=json.dumps(B,ensure_ascii=False).encode('utf-8')
	with open(path,'wb')as A:
		A.write(MAGIC);A.write(struct.pack('<I',len(crudo)));A.write(crudo)
		for D in C:A.write(D)
	return path
def load(path):
	C=path
	with open(C,'rb')as E:B=E.read()
	if len(B)<12 or B[:8]!=MAGIC:raise ValueError(_tr('no es un archivo .mdest'))
	D=struct.unpack_from('<I',B,8)[0];A=json.loads(B[12:12+D].decode('utf-8'));A=_inflar(A,B[12+D:]);A.setdefault('fmt',_B);A['path']=C;A.setdefault('name',os.path.splitext(os.path.basename(C))[0]);return A
def resumen(cab):A=cab;B=sum(len(A.get(_C,[]))for A in A.get(_D,[])+A.get(_E,[]));C=sum(len(A.get('tris',[]))for A in A.get(_I,[]));return f"{len(A.get(_D,[]))} estados · {len(A.get(_E,[]))} trozos · {B} partes · {C} caras de colisión"
