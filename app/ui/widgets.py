_C='RGBA'
_B=True
_A=None
from PyQt5.QtCore import Qt,QEvent,QObject,QTimer,pyqtSignal
from PyQt5.QtGui import QImage,QPixmap
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QToolButton,QFrame,QSizePolicy,QGridLayout,QAbstractSpinBox,QLineEdit,QPushButton
from.theme import DIM
from..core.idioma import t as _tr
class SeleccionRapida(QObject):
	def __init__(A,parent=_A):super().__init__(parent);A._pendiente=_A
	@staticmethod
	def _caja(obj):
		A=obj
		if isinstance(A,QAbstractSpinBox):return A.lineEdit()
		if isinstance(A,QLineEdit)and isinstance(A.parent(),QAbstractSpinBox):return A
	def eventFilter(A,obj,ev):
		B=ev.type()
		if B==QEvent.FocusIn:
			C=A._caja(obj)
			if C is not _A:A._pendiente=C;QTimer.singleShot(0,A._aplicar)
		elif B==QEvent.MouseButtonRelease and A._pendiente is not _A and A._caja(obj)is A._pendiente:A._aplicar()
		return False
	def _aplicar(A):
		B,A._pendiente=A._pendiente,_A
		if B is _A:return
		try:B.selectAll()
		except RuntimeError:0
def pil_to_qimage(img):A=img.convert(_C);return QImage(A.tobytes('raw',_C),A.width,A.height,QImage.Format_RGBA8888).copy()
def pil_to_pixmap(img,size=_A):
	A=img.convert(_C);C=QImage(A.tobytes('raw',_C),A.width,A.height,QImage.Format_RGBA8888);B=QPixmap.fromImage(C.copy())
	if size:B=B.scaled(size,size,Qt.KeepAspectRatio,Qt.SmoothTransformation)
	return B
class Section(QWidget):
	def __init__(A,title,expanded=_B,parent=_A):super().__init__(parent);B=QVBoxLayout(A);B.setContentsMargins(0,0,0,0);B.setSpacing(0);A.head=QToolButton();A.head.setObjectName('section');A.head.setCheckable(_B);A.head.setChecked(expanded);A.head.setText(title);A.head.setArrowType(Qt.DownArrow if expanded else Qt.RightArrow);A.head.setToolButtonStyle(Qt.ToolButtonTextBesideIcon);A.head.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Fixed);A.head.clicked.connect(A._toggle);A.body=QFrame();A.body.setObjectName('card');A.inner=QVBoxLayout(A.body);A.inner.setContentsMargins(9,8,9,9);A.inner.setSpacing(6);A.body.setVisible(expanded);B.addWidget(A.head);B.addWidget(A.body)
	def _toggle(A):on=A.head.isChecked();A.body.setVisible(on);A.head.setArrowType(Qt.DownArrow if on else Qt.RightArrow)
	def add(B,widget):A=widget;B.inner.addWidget(A);return A
	def add_layout(B,layout):A=layout;B.inner.addLayout(A);return A
class FieldGrid(QWidget):
	def __init__(A,parent=_A):super().__init__(parent);A.grid=QGridLayout(A);A.grid.setContentsMargins(0,0,0,0);A.grid.setHorizontalSpacing(10);A.grid.setVerticalSpacing(4);A.grid.setColumnStretch(1,1);A._rows=0;A._values={}
	def field(A,label,value='',texto=_A):D=texto;C=label;E=QLabel(D if D is not _A else _tr(C));E.setStyleSheet(f"color: {DIM};");B=QLabel(str(value));B.setWordWrap(_B);B.setAlignment(Qt.AlignRight|Qt.AlignVCenter);A.grid.addWidget(E,A._rows,0);A.grid.addWidget(B,A._rows,1);A._rows+=1;A._values[C]=B;return B
	def set(A,label,value):
		B=label
		if B in A._values:A._values[B].setText(str(value))
	def clear_values(A):
		for B in A._values.values():B.setText(_tr('—'))
class Toolbar(QWidget):
	def __init__(A,parent=_A):super().__init__(parent);A.row=QHBoxLayout(A);A.row.setContentsMargins(0,0,0,0);A.row.setSpacing(6)
	def add(B,widget,stretch=0):A=widget;B.row.addWidget(A,stretch);return A
	def stretch(A):A.row.addStretch(1)
class Hint(QLabel):
	def __init__(A,text,parent=_A):super().__init__(text,parent);A.setObjectName('dim');A.setWordWrap(_B)
class ClickableLabel(QLabel):
	clicked=pyqtSignal()
	def mousePressEvent(A,ev):A.clicked.emit()
class ScaledPreview(QLabel):
	file_dropped=pyqtSignal(str)
	def __init__(A,parent=_A):super().__init__(parent);A.setAlignment(Qt.AlignCenter);A.setMinimumSize(120,120);A.setAcceptDrops(_B);A.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Ignored);A._source=_A;A._placeholder=''
	def set_image(A,pix,placeholder=''):A._source=pix;A._placeholder=placeholder;A._rescale()
	def _rescale(A):
		if A._source is _A or A._source.isNull():A.setPixmap(QPixmap());A.setText(A._placeholder);return
		A.setText('');B=A.size()
		if B.width()<8 or B.height()<8:return
		C=Qt.FastTransformation if A._source.width()*3<=B.width()else Qt.SmoothTransformation;super().setPixmap(A._source.scaled(B,Qt.KeepAspectRatio,C))
	def resizeEvent(A,ev):super().resizeEvent(ev);A._rescale()
	def dragEnterEvent(A,ev):
		if A._image_path(ev)is not _A:ev.acceptProposedAction()
	def dragMoveEvent(A,ev):
		if A._image_path(ev)is not _A:ev.acceptProposedAction()
	def dropEvent(A,ev):
		B=A._image_path(ev)
		if B is not _A:ev.acceptProposedAction();A.file_dropped.emit(B)
	@staticmethod
	def _image_path(ev):
		A=ev.mimeData()
		if not A.hasUrls():return
		for C in A.urls():
			B=C.toLocalFile()
			if B.lower().endswith(('.png','.bmp','.tga','.jpg','.jpeg','.gif')):return B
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
	def __init__(A,texto='',extensiones=(),parent=_A):super().__init__(texto,parent);A._ext=tuple(extensiones);A.setAcceptDrops(_B)
	def set_extensiones(A,extensiones):A._ext=tuple(extensiones)
	def dragEnterEvent(A,ev):
		if A.isEnabled()and ruta_soltada(ev.mimeData(),A._ext):ev.acceptProposedAction()
	dragMoveEvent=dragEnterEvent
	def dropEvent(A,ev):
		B=ruta_soltada(ev.mimeData(),A._ext)if A.isEnabled()else''
		if B:ev.acceptProposedAction();A.soltado.emit(B)
