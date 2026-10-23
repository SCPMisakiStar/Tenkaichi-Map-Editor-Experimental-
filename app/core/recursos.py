import os,sys
def base():
	if hasattr(sys,'_MEIPASS'):return os.path.join(sys._MEIPASS,'app')
	return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def ruta(*A):return os.path.join(base(),*A)
def assets(*A):return ruta('assets',*A)
def tools(*A):return ruta('tools',*A)
def icono():return assets('icon.ico')
