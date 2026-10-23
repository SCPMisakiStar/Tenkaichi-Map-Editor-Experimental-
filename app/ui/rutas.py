import os
from PyQt5.QtCore import QSettings
_AJUSTES=QSettings('Los ijue30s','Tenkaichi Map Editor')
def carpeta(clave):A=_AJUSTES.value(f"rutas/{clave}",'',type=str);return A if A and os.path.isdir(A)else''
def inicial(clave,nombre=''):
	A=nombre;base=carpeta(clave)
	if not A:return base
	return os.path.join(base,A)if base else A
def recordar(clave,ruta):
	A=ruta
	if not A:return
	B=A if os.path.isdir(A)else os.path.dirname(A)
	if B:_AJUSTES.setValue(f"rutas/{clave}",B)
