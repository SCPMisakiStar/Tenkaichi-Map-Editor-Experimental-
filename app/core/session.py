_N='surface'
_M='visible'
_L='luz_excluidas'
_K='luz_ajustes'
_J='luces'
_I='brushes'
_H='settings'
_G='tris'
_F='crudo'
_E='pegada'
_D=True
_C='user'
_B=None
_A=False
import json,os,numpy as np
from.import brushes as B,luces as L
EXT='.mkmap'
VERSION=1
def path_for(map_path):return os.path.splitext(map_path)[0]+EXT
def _brush_to_dict(b):
	data={'kind':b.kind,'name':b.name,'pos':[round(float(A),4)for A in b.pos],'size':[round(float(A),4)for A in b.size],'rot':[round(float(A),4)for A in b.rot],_M:bool(b.visible),_N:int(b.surface),_C:bool(getattr(b,_C,_D)),_E:bool(getattr(b,_E,_A)),_F:bool(getattr(b,_F,_A))}
	if b.tris is not _B and len(b.tris)and not B.is_default(b):A=np.asarray(b.tris,dtype=np.float64).reshape(-1,9);data[_G]=[[round(float(A),6)for A in A]for A in A]
	return data
def _brush_from_dict(d):
	D=1.;A=.0;tris=_B
	if d.get(_G):tris=np.asarray(d[_G],dtype=np.float64).reshape(-1,3,3)
	C=B.Brush(d.get('kind',B.BOX),d.get('name','Pieza'),d.get('pos',[A,A,A]),d.get('size',[D,D,D]),d.get('rot',[A,A,A]),tris,int(d.get(_N,2)));C.visible=bool(d.get(_M,_D));C.user=bool(d.get(_C,_D));C.pegada=bool(d.get(_E,_A));C.crudo=bool(d.get(_F,_A));return C
def save(map_path,brushes,settings,luces=_B,luz_ajustes=_B,luz_excluidas=_B):
	A=map_path;C={'version':VERSION,'map':os.path.basename(A),_H:settings,_I:[_brush_to_dict(A)for A in brushes if getattr(A,_C,_D)],_J:[L.a_dict(A)for A in luces or[]],_K:L.ajustes_de(luz_ajustes),_L:[[int(A),int(B)]for(A,B)in sorted(luz_excluidas or())]};B=path_for(A)
	with open(B,'w',encoding='utf-8')as D:json.dump(C,D,ensure_ascii=_A,separators=(',',':'))
	return B
def load(map_path):
	B=path_for(map_path)
	if not os.path.isfile(B):return
	try:
		with open(B,'r',encoding='utf-8')as H:A=json.load(H)
	except(OSError,ValueError):return
	if not isinstance(A,dict):return
	D=[]
	for C in A.get(_I,[]):
		try:D.append(_brush_from_dict(C))
		except Exception:continue
	E=[]
	for C in A.get(_J,[]):
		try:E.append(L.de_dict(C))
		except Exception:continue
	F=set()
	for G in A.get(_L,[]):
		try:F.add((int(G[0]),int(G[1])))
		except(TypeError,ValueError,IndexError):continue
	return{_H:A.get(_H,{}),_I:D,_J:E,_L:F,_K:L.ajustes_de(A.get(_K)),'path':B}
