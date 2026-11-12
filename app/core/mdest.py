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
	D=texturas;A=guardar;E=[];B=_A;bt3=fmt=='BT3'
	if bt3:from.BT3 import ctex_BT3 as F
	for(g,i)in keys:
		if not(0<=g<len(m.groups)and 0<=i<len(m.groups[g].parts)):continue
		p=m.groups[g].parts[i]
		if p.tex_index not in indices:
			t=m.textures[p.tex_index]
			if bt3:info=_tex_info_bt3(m,p.tex_index);G,H=F.raw_buffers(m.data,t);info[_F]=A(G);info[_G]=A(H)
			else:info=_tex_info(m,p.tex_index);info[_F]=A(m.data[t.pix_off:t.pix_off+t.pix_size]);info[_G]=A(m.data[t.clut_off:t.clut_off+t.clut_size])
			indices[p.tex_index]=len(D);D.append(info)
		B=g if B is _A else B;C={'tex':indices[p.tex_index],_H:g,'dl':A(m.data[p.dl_off:p.dl_off+p.dl_size])}
		if bt3:C['flags']=p.flags
		else:C.update({'f00':p.f00,'f10':p.f10,'f18':p.f18})
		E.append(C)
	return E,2 if B is _A else B
def _collision_spec(m,ex):
	B=[]
	for z in m.sp2:
		for A in z.submeshes:
			if A.ex_ref!=ex or not A.mesh:continue
			tris,flags=[],[]
			for f in A.mesh.faces:tris.append([[float(A)for A in A.mesh.vertices[i][:3]]for i in f.idx]);flags.append(int(f.flag))
			if tris:B.append({'flag':int(A.flag),'tris':tris,'flags':flags})
	return B
def package(m,d,nombre='',fmt=_B):
	M='head';L='radius';K='duration';J='kind';E='pos';F=[];A=0
	def G(datos):B=datos;nonlocal A;F.append(bytes(B));pos=A;A+=len(B);return[pos,len(B)]
	indices,B={},[];estados=[]
	for s in d.states:C,D=_parts_spec(m,s.keys,G,indices,B,fmt);estados.append({'slot':s.slot,J:int(getattr(s,J,1)),_H:D,_C:C})
	H=[]
	for f in d.fragments:
		C,D=_parts_spec(m,f.keys,G,indices,B,fmt);I=_A
		if f.rel is not _A:I={K:int(f.rel.duration),'keys':[{E:[float(v)for v in k.pos],'time':int(k.time)}for k in f.rel.keys]}
		H.append({_H:D,_C:C,'track':I})
	N={'version':VERSION,'fmt':fmt,'name':nombre or f"destructible_{d.index}",K:int(d.duration),'trigger':_A if not d.trigger else{E:[float(v)for v in d.trigger[E]],L:float(d.trigger[L]),M:[int(v)for v in d.trigger.get(M)or[]]},_D:estados,_E:H,_I:_collision_spec(m,d.index),_J:B};return N,F
def _inflar(cab,cuerpo):
	C=cuerpo;A=cab
	def B(par):
		A,size=par
		if A+size>len(C):raise ValueError(_tr('paquete truncado'))
		return C[A:A+size]
	for t in A.get(_J,[]):t['pix_bytes']=B(t[_F]);t['clut_bytes']=B(t[_G])
	for D in A.get(_D,[])+A.get(_E,[]):
		for p in D.get(_C,[]):p['dl_bytes']=B(p['dl'])
	return A
def inline(m,d,nombre='',fmt=_B):A,B=package(m,d,nombre,fmt);return _inflar(A,b''.join(B))
def save(path,m,d,nombre='',fmt=_B):
	B,C=package(m,d,nombre,fmt);crudo=json.dumps(B,ensure_ascii=False).encode('utf-8')
	with open(path,'wb')as A:
		A.write(MAGIC);A.write(struct.pack('<I',len(crudo)));A.write(crudo)
		for b in C:A.write(b)
	return path
def load(path):
	with open(path,'rb')as C:B=C.read()
	if len(B)<12 or B[:8]!=MAGIC:raise ValueError(_tr('no es un archivo .mdest'))
	n=struct.unpack_from('<I',B,8)[0];A=json.loads(B[12:12+n].decode('utf-8'));A=_inflar(A,B[12+n:]);A.setdefault('fmt',_B);A['path']=path;A.setdefault('name',os.path.splitext(os.path.basename(path))[0]);return A
def resumen(cab):A=cab;B=sum(len(b.get(_C,[]))for b in A.get(_D,[])+A.get(_E,[]));C=sum(len(A.get('tris',[]))for A in A.get(_I,[]));return f"{len(A.get(_D,[]))} estados · {len(A.get(_E,[]))} trozos · {B} partes · {C} caras de colisión"
