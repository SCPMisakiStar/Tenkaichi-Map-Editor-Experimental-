_C='RGBA'
_B=True
_A=None
from PyQt5.QtCore import Qt,QEvent,QObject,QTimer,pyqtSignal
from PyQt5.QtGui import QImage,QPixmap
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QToolButton,QFrame,QSizePolicy,QGridLayout,QAbstractSpinBox,QLineEdit,QPushButton
from.theme import DIM
from..core.idioma import t as _tr
class SeleccionRapida(QObject):
	def __init__(self,parent=_A):super().__init__(parent);self._pendiente=_A
	@staticmethod
	def _caja(obj):
		if isinstance(obj,QAbstractSpinBox):return obj.lineEdit()
		if isinstance(obj,QLineEdit)and isinstance(obj.parent(),QAbstractSpinBox):return obj
	def eventFilter(self,obj,ev):
		A=ev.type()
		if A==QEvent.FocusIn:
			B=self._caja(obj)
			if B is not _A:self._pendiente=B;QTimer.singleShot(0,self._aplicar)
		elif A==QEvent.MouseButtonRelease and self._pendiente is not _A and self._caja(obj)is self._pendiente:self._aplicar()
		return False
	def _aplicar(self):
		A,self._pendiente=self._pendiente,_A
		if A is _A:return
		try:A.selectAll()
		except RuntimeError:0
def pil_to_qimage(img):A=img.convert(_C);return QImage(A.tobytes('raw',_C),A.width,A.height,QImage.Format_RGBA8888).copy()
def pil_to_pixmap(img,size=_A):
	A=img.convert(_C);C=QImage(A.tobytes('raw',_C),A.width,A.height,QImage.Format_RGBA8888);B=QPixmap.fromImage(C.copy())
	if size:B=B.scaled(size,size,Qt.KeepAspectRatio,Qt.SmoothTransformation)
	return B
class Section(QWidget):
	def __init__(self,title,expanded=_B,parent=_A):super().__init__(parent);A=QVBoxLayout(self);A.setContentsMargins(0,0,0,0);A.setSpacing(0);self.head=QToolButton();self.head.setObjectName('section');self.head.setCheckable(_B);self.head.setChecked(expanded);self.head.setText(title);self.head.setArrowType(Qt.DownArrow if expanded else Qt.RightArrow);self.head.setToolButtonStyle(Qt.ToolButtonTextBesideIcon);self.head.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Fixed);self.head.clicked.connect(self._toggle);self.body=QFrame();self.body.setObjectName('card');self.inner=QVBoxLayout(self.body);self.inner.setContentsMargins(9,8,9,9);self.inner.setSpacing(6);self.body.setVisible(expanded);A.addWidget(self.head);A.addWidget(self.body)
	def _toggle(self):on=self.head.isChecked();self.body.setVisible(on);self.head.setArrowType(Qt.DownArrow if on else Qt.RightArrow)
	def add(self,widget):A=widget;self.inner.addWidget(A);return A
	def add_layout(self,layout):A=layout;self.inner.addLayout(A);return A
class FieldGrid(QWidget):
	def __init__(self,parent=_A):super().__init__(parent);self.grid=QGridLayout(self);self.grid.setContentsMargins(0,0,0,0);self.grid.setHorizontalSpacing(10);self.grid.setVerticalSpacing(4);self.grid.setColumnStretch(1,1);self._rows=0;self._values={}
	def field(self,label,value='',texto=_A):B=texto;lab=QLabel(B if B is not _A else _tr(label));lab.setStyleSheet(f"color: {DIM};");A=QLabel(str(value));A.setWordWrap(_B);A.setAlignment(Qt.AlignRight|Qt.AlignVCenter);self.grid.addWidget(lab,self._rows,0);self.grid.addWidget(A,self._rows,1);self._rows+=1;self._values[label]=A;return A
	def set(self,label,value):
		if label in self._values:self._values[label].setText(str(value))
	def clear_values(self):
		for v in self._values.values():v.setText(_tr('—'))
class Toolbar(QWidget):
	def __init__(self,parent=_A):super().__init__(parent);self.row=QHBoxLayout(self);self.row.setContentsMargins(0,0,0,0);self.row.setSpacing(6)
	def add(self,widget,stretch=0):A=widget;self.row.addWidget(A,stretch);return A
	def stretch(self):self.row.addStretch(1)
class Hint(QLabel):
	def __init__(self,text,parent=_A):super().__init__(text,parent);self.setObjectName('dim');self.setWordWrap(_B)
class ClickableLabel(QLabel):
	clicked=pyqtSignal()
	def mousePressEvent(self,ev):self.clicked.emit()
class ScaledPreview(QLabel):
	file_dropped=pyqtSignal(str)
	def __init__(self,parent=_A):super().__init__(parent);self.setAlignment(Qt.AlignCenter);self.setMinimumSize(120,120);self.setAcceptDrops(_B);self.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Ignored);self._source=_A;self._placeholder=''
	def set_image(self,pix,placeholder=''):self._source=pix;self._placeholder=placeholder;self._rescale()
	def _rescale(self):
		if self._source is _A or self._source.isNull():self.setPixmap(QPixmap());self.setText(self._placeholder);return
		self.setText('');box=self.size()
		if box.width()<8 or box.height()<8:return
		mode=Qt.FastTransformation if self._source.width()*3<=box.width()else Qt.SmoothTransformation;super().setPixmap(self._source.scaled(box,Qt.KeepAspectRatio,mode))
	def resizeEvent(self,ev):super().resizeEvent(ev);self._rescale()
	def dragEnterEvent(self,ev):
		if self._image_path(ev)is not _A:ev.acceptProposedAction()
	def dragMoveEvent(self,ev):
		if self._image_path(ev)is not _A:ev.acceptProposedAction()
	def dropEvent(self,ev):
		path=self._image_path(ev)
		if path is not _A:ev.acceptProposedAction();self.file_dropped.emit(path)
	@staticmethod
	def _image_path(ev):
		A=ev.mimeData()
		if not A.hasUrls():return
		for url in A.urls():
			path=url.toLocalFile()
			if path.lower().endswith(('.png','.bmp','.tga','.jpg','.jpeg','.gif')):return path
def ruta_soltada(mime,extensiones):
	import os
	if not mime.hasUrls():return''
	B=[A.toLocalFile()for A in mime.urls()if A.isLocalFile()]
	if len(B)!=1:return''
	A=B[0]
	if os.path.splitext(A)[1].lower()not in tuple(extensiones):return''
	return A if os.path.isfile(A)else''
class BotonSuelta(QPushButton):
	soltado=pyqtSignal(str)
	def __init__(self,texto='',extensiones=(),parent=_A):super().__init__(texto,parent);self._ext=tuple(extensiones);self.setAcceptDrops(_B)
	def set_extensiones(self,extensiones):self._ext=tuple(extensiones)
	def dragEnterEvent(self,ev):
		if self.isEnabled()and ruta_soltada(ev.mimeData(),self._ext):ev.acceptProposedAction()
	dragMoveEvent=dragEnterEvent
	def dropEvent(self,ev):
		A=ruta_soltada(ev.mimeData(),self._ext)if self.isEnabled()else''
		if A:ev.acceptProposedAction();self.soltado.emit(A)
