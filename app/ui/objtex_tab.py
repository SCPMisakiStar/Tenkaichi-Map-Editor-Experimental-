_D='imagenes'
_C=False
_B=None
_A=True
from PyQt5.QtCore import Qt,QSize,pyqtSignal
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QLabel,QListWidget,QListWidgetItem,QScrollArea
from.widgets import pil_to_pixmap
from..core.idioma import t as _tr
class ObjTexPanel(QWidget):
	preview=pyqtSignal(int,int)
	def __init__(A,parent=_B):super().__init__(parent);A.objetos=[];A.listas=[];A._quiet=_C;B=QVBoxLayout(A);B.setContentsMargins(10,10,10,10);B.setSpacing(8);C=QLabel(_tr('Texturas de los objetos animados'));C.setObjectName('h2');B.addWidget(C);A.scroll=QScrollArea();A.scroll.setWidgetResizable(_A);A.scroll.setFrameShape(QScrollArea.NoFrame);A.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);A.caja=QWidget();A.cols=QVBoxLayout(A.caja);A.cols.setContentsMargins(0,0,0,0);A.cols.setSpacing(6);A.scroll.setWidget(A.caja);B.addWidget(A.scroll,1);A.vacio=QLabel(_tr('Este mapa no tiene objetos animados'));A.vacio.setWordWrap(_A);A.vacio.setObjectName('dim');B.addWidget(A.vacio)
	def _nueva_lista(B,indice):C=indice;A=QListWidget();A.setViewMode(QListWidget.IconMode);A.setIconSize(QSize(84,84));A.setGridSize(QSize(108,126));A.setResizeMode(QListWidget.Adjust);A.setMovement(QListWidget.Static);A.setSpacing(4);A.setUniformItemSizes(_A);A.setWordWrap(_C);A.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);A.currentRowChanged.connect(lambda fila,o=C:B._elegir(o,fila));A.itemClicked.connect(lambda it,o=C,l=A:B._elegir(o,l.row(it)));return A
	def load(A,objetos,editable=_A):
		F=A.seleccion();A._quiet=_A
		while A.cols.count():
			B=A.cols.takeAt(0)
			if B.widget():B.widget().deleteLater()
		A.listas=[];A.objetos=list(objetos or[])
		for(C,G)in enumerate(A.objetos):
			H=QLabel(_tr('Objeto {0}').format(C+1));H.setObjectName('dim');A.cols.addWidget(H);D=A._nueva_lista(C)
			for(E,I)in enumerate(G[_D]):
				B=QListWidgetItem(_tr('Textura {0}').format(E+1))
				if I is not _B:B.setIcon(QIcon(pil_to_pixmap(I,84)))
				B.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);D.addItem(B)
			J=max(1,(len(G[_D])+4)//5);D.setFixedHeight(J*132+8);A.cols.addWidget(D);A.listas.append(D)
		A.cols.addStretch(1);A.vacio.setVisible(not A.objetos);A.scroll.setVisible(bool(A.objetos));A._quiet=_C
		if A.objetos:C,E=F if F[0]is not _B else(0,0);A.seleccionar(C,E)
	def seleccion(B):
		for(C,A)in enumerate(B.listas):
			if A.currentRow()>=0 and A.selectedItems():return C,A.currentRow()
		return _B,_B
	def seleccionar(A,obj,tex=0):
		B=obj
		if not 0<=B<len(A.listas):return
		C=A.listas[B];A.listas[B].setCurrentRow(min(max(tex,0),C.count()-1))
	def seleccionar_objeto(A,indice):A.seleccionar(indice,0)
	def imagen(A,obj,tex):
		if 0<=obj<len(A.objetos):
			B=A.objetos[obj][_D]
			if 0<=tex<len(B):return B[tex]
	def _elegir(A,obj,fila):
		if A._quiet or fila<0:return
		A._quiet=_A
		for(C,B)in enumerate(A.listas):
			if C!=obj:B.clearSelection();B.setCurrentRow(-1)
		A._quiet=_C;A.preview.emit(obj,fila)
