_A='idioma'
import json,os
from PyQt5.QtCore import QSettings
from.import recursos
CARPETA='lang'
BASE='es'
IDIOMAS=('es','Español'),('en','English'),('pt_BR','Português (Brasil)')
_AJUSTES=QSettings('Los ijue30s','Tenkaichi Map Editor')
_actual=None
_tabla={}
def disponibles():return list(IDIOMAS)
def nombre(codigo):A=codigo;return dict(IDIOMAS).get(A,A)
def guardado():A=_AJUSTES.value(_A,'',type=str);return A if A in dict(IDIOMAS)else BASE
def actual():
	if _actual is None:cargar(guardado())
	return _actual
def cargar(codigo):
	A=codigo;global _actual,_tabla;_actual=A if A in dict(IDIOMAS)else BASE;_tabla={}
	if _actual==BASE:return _actual
	B=recursos.assets(CARPETA,f"{_actual}.json")
	if os.path.isfile(B):
		try:
			with open(B,'r',encoding='utf-8')as C:D=json.load(C)
			_tabla={B:A for(B,A)in D.items()if isinstance(A,str)and A}
		except Exception:_tabla={}
	return _actual
def establecer(codigo):A=codigo;_AJUSTES.setValue(_A,A);return cargar(A)
def t(texto):
	A=texto
	if _actual is None:cargar(guardado())
	if A in _tabla:return _tabla[A]
	if'|'in A:return A.split('|',1)[1]
	return A
