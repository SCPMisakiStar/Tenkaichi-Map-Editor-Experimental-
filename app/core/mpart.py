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
def _tex_info(m,index):t=m.textures[index];return{'width':t.width,_G:t.height,_H:t.n_colors,'aux':list(t.aux),'b2a':t.b2a,'b2b':t.b2b,'b2c':t.b2c,'w_shift':t.w_shift}
def _tex_info_bt3(m,index):t=m.textures[index];return{'width':t.width,_G:t.height,_H:t.n_colors}
def package(m,keys,nombres=None,fmt=_D):
	E=[];B=[];indices={};F=[];C=0
	def A(datos):A=datos;nonlocal C;F.append(bytes(A));pos=C;C+=len(A);return[pos,len(A)]
	bt3=fmt=='BT3'
	if bt3:from.BT3 import ctex_BT3 as G
	for(g,i)in keys:
		p=m.groups[g].parts[i]
		if p.tex_index not in indices:
			t=m.textures[p.tex_index]
			if bt3:info=_tex_info_bt3(m,p.tex_index);H,I=G.raw_buffers(m.data,t);info[_A]=A(H);info[_B]=A(I)
			else:info=_tex_info(m,p.tex_index);info[_A]=A(m.data[t.pix_off:t.pix_off+t.pix_size]);info[_B]=A(m.data[t.clut_off:t.clut_off+t.clut_size])
			indices[p.tex_index]=len(B);B.append(info)
		D={'name':(nombres or{}).get((g,i),f"g{g}p{i}"),'tex':indices[p.tex_index],'group':g,_C:A(m.data[p.dl_off:p.dl_off+p.dl_size])}
		if bt3:D['flags']=p.flags
		else:D.update({'f00':p.f00,'f10':p.f10,'f18':p.f18,'anim':p.anim})
		E.append(D)
	return{'version':VERSION,'fmt':fmt,_E:E,_F:B},F
def inline(m,keys,nombres=None,fmt=_D):
	A,C=package(m,keys,nombres,fmt);B=b''.join(C)
	for t in A[_F]:t[_I]=B[t[_A][0]:t[_A][0]+t[_A][1]];t[_J]=B[t[_B][0]:t[_B][0]+t[_B][1]]
	for p in A[_E]:p[_K]=B[p[_C][0]:p[_C][0]+p[_C][1]]
	return A
def save(path,m,keys,nombres=None,fmt=_D):
	B,C=package(m,keys,nombres,fmt);crudo=json.dumps(B,ensure_ascii=False).encode('utf-8')
	with open(path,'wb')as A:
		A.write(MAGIC);A.write(struct.pack('<I',len(crudo)));A.write(crudo)
		for b in C:A.write(b)
	return path
def load(path):
	with open(path,'rb')as E:B=E.read()
	if len(B)<12 or B[:8]!=MAGIC:raise ValueError(_tr('no es un archivo .mpart'))
	n=struct.unpack_from('<I',B,8)[0];A=json.loads(B[12:12+n].decode('utf-8'));base=12+n;D=B[base:]
	def C(par):
		A,size=par
		if A+size>len(D):raise ValueError(_tr('archivo .mpart truncado'))
		return D[A:A+size]
	for t in A.get(_F,[]):t[_I]=C(t[_A]);t[_J]=C(t[_B])
	for p in A.get(_E,[]):p[_K]=C(p[_C])
	A.setdefault('fmt',_D);A['path']=path;A['name']=os.path.splitext(os.path.basename(path))[0];return A
