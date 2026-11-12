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
def _gl_format():f=QSurfaceFormat();f.setVersion(3,3);f.setProfile(QSurfaceFormat.CoreProfile);f.setDepthBufferSize(24);f.setSamples(4);QSurfaceFormat.setDefaultFormat(f)
def _mapa_de_argv(args):
	for a in args:
		if a.startswith('-'):continue
		A=os.path.abspath(os.path.expanduser(a))
		if os.path.isfile(A):return A
	return''
def main():
	sys.setrecursionlimit(10000);sys.excepthook=_hook;_gl_format();app=QApplication(sys.argv);from app.core import recursos as A
	if os.path.isfile(A.icono()):app.setWindowIcon(QIcon(A.icono()))
	from app.ui.mainwindow import MainWindow as D;B=D();B.show();C=_mapa_de_argv(sys.argv[1:])
	if C:B.load(C)
	sys.exit(app.exec_())
if __name__=='__main__':main()
