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
	data={'kind':b.kind,'name':b.name,'pos':[round(float(v),4)for v in b.pos],'size':[round(float(v),4)for v in b.size],'rot':[round(float(v),4)for v in b.rot],_M:bool(b.visible),_N:int(b.surface),_C:bool(getattr(b,_C,_D)),_E:bool(getattr(b,_E,_A)),_F:bool(getattr(b,_F,_A))}
	if b.tris is not _B and len(b.tris)and not B.is_default(b):arr=np.asarray(b.tris,dtype=np.float64).reshape(-1,9);data[_G]=[[round(float(v),6)for v in row]for row in arr]
	return data
def _brush_from_dict(d):
	C=1.;A=.0;tris=_B
	if d.get(_G):tris=np.asarray(d[_G],dtype=np.float64).reshape(-1,3,3)
	b=B.Brush(d.get('kind',B.BOX),d.get('name','Pieza'),d.get('pos',[A,A,A]),d.get('size',[C,C,C]),d.get('rot',[A,A,A]),tris,int(d.get(_N,2)));b.visible=bool(d.get(_M,_D));b.user=bool(d.get(_C,_D));b.pegada=bool(d.get(_E,_A));b.crudo=bool(d.get(_F,_A));return b
def save(map_path,brushes,settings,luces=_B,luz_ajustes=_B,luz_excluidas=_B):
	A=map_path;B={'version':VERSION,'map':os.path.basename(A),_H:settings,_I:[_brush_to_dict(b)for b in brushes if getattr(b,_C,_D)],_J:[L.a_dict(x)for x in luces or[]],_K:L.ajustes_de(luz_ajustes),_L:[[int(g),int(i)]for(g,i)in sorted(luz_excluidas or())]};target=path_for(A)
	with open(target,'w',encoding='utf-8')as C:json.dump(B,C,ensure_ascii=_A,separators=(',',':'))
	return target
def load(map_path):
	target=path_for(map_path)
	if not os.path.isfile(target):return
	try:
		with open(target,'r',encoding='utf-8')as G:A=json.load(G)
	except(OSError,ValueError):return
	if not isinstance(A,dict):return
	C=[]
	for B in A.get(_I,[]):
		try:C.append(_brush_from_dict(B))
		except Exception:continue
	D=[]
	for B in A.get(_J,[]):
		try:D.append(L.de_dict(B))
		except Exception:continue
	E=set()
	for F in A.get(_L,[]):
		try:E.add((int(F[0]),int(F[1])))
		except(TypeError,ValueError,IndexError):continue
	return{_H:A.get(_H,{}),_I:C,_J:D,_L:E,_K:L.ajustes_de(A.get(_K)),'path':target}
