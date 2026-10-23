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
def _desde_angulos(centro,radio,az,elev,largo=1.4):B,A=math.radians(az),math.radians(elev);C=math.cos(A)*math.cos(B),math.cos(A)*math.sin(B),math.sin(A);return[centro[A]+C[A]*radio*largo for A in range(3)]
def luces_de_preset(clave,centro,radio):
	E=preset(clave)
	if E is _X or not E.get(_M):return[]
	D=max(float(radio or _I),5e1);C=[float(A)for A in centro];F=[]
	for(G,A)in enumerate(E[_M]):
		B=nueva(A[_E],C,D,G+1);B[_A]=_tr(A.get(_A,B[_A]));B[_B]=list(A[_B]);B[_G]=float(A[_G]);B[_U]=bool(A.get(_U,_D))
		if _H in A:B[_H]=round(D*float(A[_H]),2)
		if _K in A:B[_V]=_desde_angulos(C,D,A[_K],A[_N]);B[_Y]=list(C)
		else:B[_V]=[C[0],C[1],C[2]+D*float(A.get(_d,.2))];B[_Y]=[C[0],C[1],C[2]]
		if _Z in A:B[_a]=round(D*float(A[_Z]),1)
		if _e in A:B[_b]=round(D*float(A[_e]),1)
		if _f in A:B[_c]=round(D*float(A[_f]),1)
		F.append(B)
	return F
def ajustes_de_preset(clave):
	A=preset(clave)
	if A is _X or not A.get(_J):return
	out=ajustes_de(A[_J]);out[_F]=list(A[_J][_F]);return out
def nueva(tipo,centro,radio,numero=1):
	C=tipo;B=max(float(radio or _I),5e1);D,E,F=[float(A)for A in centro];A=copiar(CAMPOS);A[_E]=C;A[_A]=f"{_tr(NOMBRES.get(C,"Luz"))} {numero}";A[_Y]=[D,E,F];A[_a]=round(B*.8,1);A[_H]=round(B*.015,2);A[_b]=A[_c]=round(B*.25,1)
	if C==SOL:A[_V]=[D+B*.4,E+B*.4,F+B*.8];A[_B]=[255,250,240]
	elif C==AREA:A[_V]=[D,E,F+B*.15]
	elif C==FOCO:A[_V]=[D,E,F+B*.2]
	else:A[_V]=[D,E,F]
	return A
def copiar(luz):
	out={}
	for(B,A)in luz.items():out[B]=list(A)if isinstance(A,(list,tuple))else A
	return out
def a_dict(luz):
	out=copiar(CAMPOS)
	for A in out:
		if A in luz:B=luz[A];out[A]=[round(float(A),3)for A in B]if isinstance(B,(list,tuple))else B
	return out
def de_dict(d):
	A=copiar(CAMPOS)
	if not isinstance(d,dict):return A
	for(C,base)in CAMPOS.items():
		B=d.get(C,base)
		if isinstance(base,list):
			try:
				B=[float(A)for A in B][:len(base)]
				while len(B)<len(base):B.append(float(base[len(B)]))
			except(TypeError,ValueError):B=list(base)
			A[C]=B
		elif isinstance(base,bool):A[C]=bool(B)
		elif isinstance(base,float):
			try:A[C]=float(B)
			except(TypeError,ValueError):A[C]=base
		else:A[C]=str(B)if B is not _X else base
	if A[_E]not in NOMBRES:A[_E]=PUNTO
	A[_B]=[max(0,min(255,int(A)))for A in A[_B]];return A
def ajustes_de(d):
	out=dict(AJUSTES);out[_F]=list(AJUSTES[_F])
	if not isinstance(d,dict):return out
	try:
		B=[max(0,min(255,int(A)))for A in d.get(_F,())][:3]
		if len(B)==3:out[_F]=B
	except(TypeError,ValueError):0
	for A in(_O,_P,_Q,_R):
		try:out[A]=max(_I,float(d.get(A,out[A])))
		except(TypeError,ValueError):0
	for A in(_S,_T,_g):out[A]=bool(d.get(A,out[A]))
	return out
