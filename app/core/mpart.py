_K='dl_bytes'
_J='clut_bytes'
_I='pix_bytes'
_H='colors'
_G='height'
_F='textures'
_E='parts'
_D='TTT'
_C='dl'
_B='clut'
_A='pix'
import json,os,struct
from.idioma import t as _tr
MAGIC=b'MPART1\x00\x00'
VERSION=1
EXT='.mpart'
def _tex_info(m,index):A=m.textures[index];return{'width':A.width,_G:A.height,_H:A.n_colors,'aux':list(A.aux),'b2a':A.b2a,'b2b':A.b2b,'b2c':A.b2c,'w_shift':A.w_shift}
def _tex_info_bt3(m,index):A=m.textures[index];return{'width':A.width,_G:A.height,_H:A.n_colors}
def package(m,keys,nombres=None,fmt=_D):
	I=[];E=[];indices={};J=[];F=0
	def C(datos):A=datos;nonlocal F;J.append(bytes(A));pos=F;F+=len(A);return[pos,len(A)]
	bt3=fmt=='BT3'
	if bt3:from.BT3 import ctex_BT3 as K
	for(D,G)in keys:
		p=m.groups[D].parts[G]
		if p.tex_index not in indices:
			A=m.textures[p.tex_index]
			if bt3:B=_tex_info_bt3(m,p.tex_index);L,M=K.raw_buffers(m.data,A);B[_A]=C(L);B[_B]=C(M)
			else:B=_tex_info(m,p.tex_index);B[_A]=C(m.data[A.pix_off:A.pix_off+A.pix_size]);B[_B]=C(m.data[A.clut_off:A.clut_off+A.clut_size])
			indices[p.tex_index]=len(E);E.append(B)
		H={'name':(nombres or{}).get((D,G),f"g{D}p{G}"),'tex':indices[p.tex_index],'group':D,_C:C(m.data[p.dl_off:p.dl_off+p.dl_size])}
		if bt3:H['flags']=p.flags
		else:H.update({'f00':p.f00,'f10':p.f10,'f18':p.f18,'anim':p.anim})
		I.append(H)
	return{'version':VERSION,'fmt':fmt,_E:I,_F:E},J
def inline(m,keys,nombres=None,fmt=_D):
	B,D=package(m,keys,nombres,fmt);C=b''.join(D)
	for A in B[_F]:A[_I]=C[A[_A][0]:A[_A][0]+A[_A][1]];A[_J]=C[A[_B][0]:A[_B][0]+A[_B][1]]
	for p in B[_E]:p[_K]=C[p[_C][0]:p[_C][0]+p[_C][1]]
	return B
def save(path,m,keys,nombres=None,fmt=_D):
	B,C=package(m,keys,nombres,fmt);crudo=json.dumps(B,ensure_ascii=False).encode('utf-8')
	with open(path,'wb')as A:
		A.write(MAGIC);A.write(struct.pack('<I',len(crudo)));A.write(crudo)
		for D in C:A.write(D)
	return path
def load(path):
	D=path
	with open(D,'rb')as H:B=H.read()
	if len(B)<12 or B[:8]!=MAGIC:raise ValueError(_tr('no es un archivo .mpart'))
	F=struct.unpack_from('<I',B,8)[0];A=json.loads(B[12:12+F].decode('utf-8'));base=12+F;G=B[base:]
	def E(par):
		A,size=par
		if A+size>len(G):raise ValueError(_tr('archivo .mpart truncado'))
		return G[A:A+size]
	for C in A.get(_F,[]):C[_I]=E(C[_A]);C[_J]=E(C[_B])
	for p in A.get(_E,[]):p[_K]=E(p[_C])
	A.setdefault('fmt',_D);A['path']=D;A['name']=os.path.splitext(os.path.basename(D))[0];return A
