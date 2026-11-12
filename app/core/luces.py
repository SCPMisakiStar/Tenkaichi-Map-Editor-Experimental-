_g='sombra_lejana'
_f='largo_rel'
_e='ancho_rel'
_d='alto_rel'
_c='alto'
_b='ancho'
_a='alcance'
_Z='alcance_rel'
_Y='mira'
_X=None
_W=False
_V='pos'
_U='sombra'
_T='rebote'
_S='oclusion'
_R='sesgo'
_Q='suavizado'
_P='exposicion'
_O='intensidad_ambiente'
_N='elev'
_M='luces'
_L='clave'
_K='az'
_J='ajustes'
_I=.0
_H='radio'
_G='energia'
_F='ambiente'
_E='tipo'
_D=True
_C=1.
_B='color'
_A='nombre'
import math
from.idioma import t as _tr
PUNTO,SOL,FOCO,AREA='punto','sol','foco','area'
TIPOS=(PUNTO,'Punto'),(SOL,'Sol'),(FOCO,'Foco'),(AREA,'Área')
NOMBRES=dict(TIPOS)
AJUSTES={_F:[46,50,58],_O:_C,_P:_C,_Q:.5,_R:_C,_g:_W,_S:_D,_T:_D}
CAMPOS={_E:PUNTO,_A:'','activa':_D,_U:_D,_V:[_I,_I,_I],_Y:[_I,_I,_I],_B:[255,244,224],_G:_C,_a:4e2,_H:8.,'angulo':45.,_b:12e1,_c:12e1}
PRESETS={_L:'mediodia',_A:'Mediodía',_J:{_F:[112,118,128],_O:.7,_P:_C,_Q:.5,_R:_C,_S:_D,_T:_D},_M:[{_E:SOL,_A:'Sol',_B:[255,248,232],_G:.82,_H:.01,_K:4e1,_N:68.},{_E:SOL,_A:'Relleno del cielo',_B:[168,186,214],_G:.16,_U:_W,_K:22e1,_N:4e1}]},{_L:'atardecer',_A:'Atardecer',_J:{_F:[96,58,72],_O:1.1,_P:_C,_Q:.6,_R:_C,_S:_D,_T:_D},_M:[{_E:SOL,_A:'Sol poniente',_B:[255,118,34],_G:2.55,_H:.02,_K:285.,_N:11.},{_E:SOL,_A:'Contraluz del cielo',_B:[96,112,190],_G:.4,_U:_W,_K:105.,_N:34.}]},{_L:'noche',_A:'Noche',_J:{_F:[32,44,78],_O:.84,_P:_C,_Q:.55,_R:_C,_S:_D,_T:_W},_M:[{_E:SOL,_A:'Luna',_B:[150,178,255],_G:.5,_H:.014,_K:14e1,_N:52.}]},{_L:'interior',_A:'Interior',_J:{_F:[56,50,46],_O:1.3,_P:_C,_Q:.45,_R:_C,_S:_D,_T:_D},_M:[{_E:AREA,_A:'Techo',_B:[255,226,178],_G:1.55,_d:.3,_e:.85,_f:.85,_Z:2.6},{_E:PUNTO,_A:'Relleno cálido',_B:[255,190,130],_G:.7,_U:_W,_d:.12,_Z:2.2,_H:.05}]},{_L:'lluvioso',_A:'Lluvioso',_J:{_F:[84,96,116],_O:1.22,_P:_C,_Q:.85,_R:_C,_S:_D,_T:_D},_M:[{_E:SOL,_A:'Cielo cubierto',_B:[178,192,214],_G:.46,_H:.06,_K:55.,_N:76.},{_E:SOL,_A:'Relleno frío',_B:[98,122,162],_G:.26,_U:_W,_K:235.,_N:24.}]},{_L:'original',_A:'Como el mapa original',_J:_X,_M:_X}
NOMBRES_PRESET={A[_L]:A[_A]for A in PRESETS}
def preset(clave):
	for A in PRESETS:
		if A[_L]==clave:return A
def _desde_angulos(centro,radio,az,elev,largo=1.4):a,e=math.radians(az),math.radians(elev);A=math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e);return[centro[k]+A[k]*radio*largo for k in range(3)]
def luces_de_preset(clave,centro,radio):
	C=preset(clave)
	if C is _X or not C.get(_M):return[]
	r=max(float(radio or _I),5e1);B=[float(v)for v in centro];D=[]
	for(i,spec)in enumerate(C[_M]):
		A=nueva(spec[_E],B,r,i+1);A[_A]=_tr(spec.get(_A,A[_A]));A[_B]=list(spec[_B]);A[_G]=float(spec[_G]);A[_U]=bool(spec.get(_U,_D))
		if _H in spec:A[_H]=round(r*float(spec[_H]),2)
		if _K in spec:A[_V]=_desde_angulos(B,r,spec[_K],spec[_N]);A[_Y]=list(B)
		else:A[_V]=[B[0],B[1],B[2]+r*float(spec.get(_d,.2))];A[_Y]=[B[0],B[1],B[2]]
		if _Z in spec:A[_a]=round(r*float(spec[_Z]),1)
		if _e in spec:A[_b]=round(r*float(spec[_e]),1)
		if _f in spec:A[_c]=round(r*float(spec[_f]),1)
		D.append(A)
	return D
def ajustes_de_preset(clave):
	A=preset(clave)
	if A is _X or not A.get(_J):return
	out=ajustes_de(A[_J]);out[_F]=list(A[_J][_F]);return out
def nueva(tipo,centro,radio,numero=1):
	B=tipo;r=max(float(radio or _I),5e1);C,D,E=[float(v)for v in centro];A=copiar(CAMPOS);A[_E]=B;A[_A]=f"{_tr(NOMBRES.get(B,"Luz"))} {numero}";A[_Y]=[C,D,E];A[_a]=round(r*.8,1);A[_H]=round(r*.015,2);A[_b]=A[_c]=round(r*.25,1)
	if B==SOL:A[_V]=[C+r*.4,D+r*.4,E+r*.8];A[_B]=[255,250,240]
	elif B==AREA:A[_V]=[C,D,E+r*.15]
	elif B==FOCO:A[_V]=[C,D,E+r*.2]
	else:A[_V]=[C,D,E]
	return A
def copiar(luz):
	out={}
	for(k,v)in luz.items():out[k]=list(v)if isinstance(v,(list,tuple))else v
	return out
def a_dict(luz):
	out=copiar(CAMPOS)
	for k in out:
		if k in luz:v=luz[k];out[k]=[round(float(x),3)for x in v]if isinstance(v,(list,tuple))else v
	return out
def de_dict(d):
	A=copiar(CAMPOS)
	if not isinstance(d,dict):return A
	for(k,base)in CAMPOS.items():
		v=d.get(k,base)
		if isinstance(base,list):
			try:
				v=[float(x)for x in v][:len(base)]
				while len(v)<len(base):v.append(float(base[len(v)]))
			except(TypeError,ValueError):v=list(base)
			A[k]=v
		elif isinstance(base,bool):A[k]=bool(v)
		elif isinstance(base,float):
			try:A[k]=float(v)
			except(TypeError,ValueError):A[k]=base
		else:A[k]=str(v)if v is not _X else base
	if A[_E]not in NOMBRES:A[_E]=PUNTO
	A[_B]=[max(0,min(255,int(A)))for A in A[_B]];return A
def ajustes_de(d):
	out=dict(AJUSTES);out[_F]=list(AJUSTES[_F])
	if not isinstance(d,dict):return out
	try:
		col=[max(0,min(255,int(A)))for A in d.get(_F,())][:3]
		if len(col)==3:out[_F]=col
	except(TypeError,ValueError):0
	for k in(_O,_P,_Q,_R):
		try:out[k]=max(_I,float(d.get(k,out[k])))
		except(TypeError,ValueError):0
	for k in(_S,_T,_g):out[k]=bool(d.get(k,out[k]))
	return out
