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
	def __init__(self,parent=_B):super().__init__(parent);self.objetos=[];self.listas=[];self._quiet=_C;A=QVBoxLayout(self);A.setContentsMargins(10,10,10,10);A.setSpacing(8);B=QLabel(_tr('Texturas de los objetos animados'));B.setObjectName('h2');A.addWidget(B);self.scroll=QScrollArea();self.scroll.setWidgetResizable(_A);self.scroll.setFrameShape(QScrollArea.NoFrame);self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);self.caja=QWidget();self.cols=QVBoxLayout(self.caja);self.cols.setContentsMargins(0,0,0,0);self.cols.setSpacing(6);self.scroll.setWidget(self.caja);A.addWidget(self.scroll,1);self.vacio=QLabel(_tr('Este mapa no tiene objetos animados'));self.vacio.setWordWrap(_A);self.vacio.setObjectName('dim');A.addWidget(self.vacio)
	def _nueva_lista(self,indice):B=indice;A=QListWidget();A.setViewMode(QListWidget.IconMode);A.setIconSize(QSize(84,84));A.setGridSize(QSize(108,126));A.setResizeMode(QListWidget.Adjust);A.setMovement(QListWidget.Static);A.setSpacing(4);A.setUniformItemSizes(_A);A.setWordWrap(_C);A.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);A.currentRowChanged.connect(lambda fila,o=B:self._elegir(o,fila));A.itemClicked.connect(lambda it,o=B,l=A:self._elegir(o,l.row(it)));return A
	def load(self,objetos,editable=_A):
		C=self.seleccion();self._quiet=_A
		while self.cols.count():
			it=self.cols.takeAt(0)
			if it.widget():it.widget().deleteLater()
		self.listas=[];self.objetos=list(objetos or[])
		for(A,D)in enumerate(self.objetos):
			E=QLabel(_tr('Objeto {0}').format(A+1));E.setObjectName('dim');self.cols.addWidget(E);B=self._nueva_lista(A)
			for(k,F)in enumerate(D[_D]):
				it=QListWidgetItem(_tr('Textura {0}').format(k+1))
				if F is not _B:it.setIcon(QIcon(pil_to_pixmap(F,84)))
				it.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);B.addItem(it)
			G=max(1,(len(D[_D])+4)//5);B.setFixedHeight(G*132+8);self.cols.addWidget(B);self.listas.append(B)
		self.cols.addStretch(1);self.vacio.setVisible(not self.objetos);self.scroll.setVisible(bool(self.objetos));self._quiet=_C
		if self.objetos:A,k=C if C[0]is not _B else(0,0);self.seleccionar(A,k)
	def seleccion(self):
		for(B,A)in enumerate(self.listas):
			if A.currentRow()>=0 and A.selectedItems():return B,A.currentRow()
		return _B,_B
	def seleccionar(self,obj,tex=0):
		if not 0<=obj<len(self.listas):return
		A=self.listas[obj];self.listas[obj].setCurrentRow(min(max(tex,0),A.count()-1))
	def seleccionar_objeto(self,indice):self.seleccionar(indice,0)
	def imagen(self,obj,tex):
		if 0<=obj<len(self.objetos):
			A=self.objetos[obj][_D]
			if 0<=tex<len(A):return A[tex]
	def _elegir(self,obj,fila):
		if self._quiet or fila<0:return
		self._quiet=_A
		for(B,A)in enumerate(self.listas):
			if B!=obj:A.clearSelection();A.setCurrentRow(-1)
		self._quiet=_C;self.preview.emit(obj,fila)
