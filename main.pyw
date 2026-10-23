import os,sys,traceback
from datetime import datetime
from PyQt5.QtGui import QIcon,QSurfaceFormat
from PyQt5.QtWidgets import QApplication
_RAIZ=os.path.dirname(sys.executable)if getattr(sys,'frozen',False)else os.path.dirname(os.path.abspath(__file__))
LOG=os.path.join(_RAIZ,'error.log')
def _hook(kind,value,tb):
	text=''.join(traceback.format_exception(kind,value,tb));A=datetime.now().strftime('%Y-%m-%d %H:%M:%S');sys.stderr.write(f"\n[{A}]\n{text}")
	try:
		with open(LOG,'a',encoding='utf-8')as B:B.write(f"\n[{A}]\n{text}")
	except OSError:0
def _gl_format():A=QSurfaceFormat();A.setVersion(3,3);A.setProfile(QSurfaceFormat.CoreProfile);A.setDepthBufferSize(24);A.setSamples(4);QSurfaceFormat.setDefaultFormat(A)
def _mapa_de_argv(args):
	for A in args:
		if A.startswith('-'):continue
		B=os.path.abspath(os.path.expanduser(A))
		if os.path.isfile(B):return B
	return''
def main():
	sys.setrecursionlimit(10000);sys.excepthook=_hook;_gl_format();A=QApplication(sys.argv);from app.core import recursos as B
	if os.path.isfile(B.icono()):A.setWindowIcon(QIcon(B.icono()))
	from app.ui.mainwindow import MainWindow as E;C=E();C.show();D=_mapa_de_argv(sys.argv[1:])
	if D:C.load(D)
	sys.exit(A.exec_())
if __name__=='__main__':main()
