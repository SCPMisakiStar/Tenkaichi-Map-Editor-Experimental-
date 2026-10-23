_F='Textura {0}'
_E='primary'
_D='dim'
_C=None
_B=False
_A=True
from PyQt5.QtCore import Qt,QSize,pyqtSignal
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QFrame,QHBoxLayout,QVBoxLayout,QLabel,QDialog,QComboBox,QSpinBox,QDoubleSpinBox,QListWidget,QListWidgetItem,QDialogButtonBox,QToolButton,QSizePolicy,QCheckBox
from..core import brushes as B,obj
from..core.idioma import t as _tr
from.collision_tab import brush_icon,icono_de,tool_icon
from.widgets import pil_to_pixmap
from.theme import GOLD,DIM
PRIMITIVOS=B.BOX,B.RAMP,B.PLANE,B.DISC,B.SPHERE,B.DOME,B.CAPSULE,B.CYLINDER
CELDA=QSize(96,116)
class BarraPrimitivos(QFrame):
	pedido=pyqtSignal(str);importar=pyqtSignal();reducir=pyqtSignal();vertices=pyqtSignal(bool);iman=pyqtSignal(bool)
	def __init__(A,parent=_C):super().__init__(parent);A.setObjectName('panel');A.setSizePolicy(QSizePolicy.Preferred,QSizePolicy.Fixed);C=QHBoxLayout(A);C.setContentsMargins(12,6,12,6);C.setSpacing(18);C.addStretch(1);A.btn_piezas=A._modo('piezas','Piezas','Seleccionar y transformar partes enteras');A.btn_vertices=A._modo('vertices','Vértices','Editar los vértices de las partes seleccionadas');A.btn_piezas.setChecked(_A);A.btn_piezas.clicked.connect(lambda:A._cambiar(_B));A.btn_vertices.clicked.connect(lambda:A._cambiar(_A));A.btn_vertices.setEnabled(_B);C.addLayout(A._bloque('Selección',[A.btn_piezas,A.btn_vertices]));C.addWidget(A._sep());A.btn_iman=A._archivo('iman','Imán','Al mover vértices se pegan a los que tengan cerca');A.btn_iman.setCheckable(_A);A.btn_iman.toggled.connect(A.iman.emit);C.addLayout(A._bloque('Ajuste',[A.btn_iman]));C.addWidget(A._sep());C.addLayout(A._bloque('Formas',[A._boton(B)for B in PRIMITIVOS]));C.addWidget(A._sep());D=A._boton(B.MESH);D.setToolTip(_tr('Importar OBJ'));D.clicked.disconnect();D.clicked.connect(A.importar.emit);C.addLayout(A._bloque('Importar',[D]));C.addWidget(A._sep());A.btn_reducir=A._archivo('reducir','Reducir','Reducir la geometría de las partes seleccionadas');A.btn_reducir.clicked.connect(A.reducir.emit);A.btn_reducir.setEnabled(_B);C.addLayout(A._bloque('Malla',[A.btn_reducir]));C.addStretch(1)
	def _cambiar(A,a_vertices):B=a_vertices;A.btn_piezas.setChecked(not B);A.btn_vertices.setChecked(B);A.vertices.emit(B)
	def modo_vertices(A,on):A.btn_vertices.setChecked(bool(on));A.btn_piezas.setChecked(not on)
	def _bloque(E,titulo,hijos):
		A=QVBoxLayout();A.setSpacing(3);A.setContentsMargins(0,0,0,0);C=QLabel(_tr(titulo));C.setStyleSheet(f"color: {DIM}; font-size: 10px;");A.addWidget(C);B=QHBoxLayout();B.setSpacing(6)
		for D in hijos:B.addWidget(D)
		B.addStretch(1);A.addLayout(B);return A
	def _sep(B):A=QFrame();A.setFrameShape(QFrame.VLine);A.setStyleSheet('color: #33363D;');return A
	def _base(C,etiqueta,tip,icono):
		B=icono;A=QToolButton();A.setObjectName('preset');A.setToolTip(_tr(tip));A.setToolTipDuration(4000)
		if B.isNull():A.setText(_tr(etiqueta));A.setToolButtonStyle(Qt.ToolButtonTextOnly)
		else:A.setIcon(B);A.setIconSize(QSize(52,52));A.setToolButtonStyle(Qt.ToolButtonIconOnly)
		A.setFixedSize(56,56);return A
	def _modo(B,clave,etiqueta,tip):A=B._base(etiqueta,tip,tool_icon(clave));A.setCheckable(_A);return A
	def _archivo(A,nombre,etiqueta,tip):return A._base(etiqueta,tip,icono_de(nombre))
	def _boton(A,kind):C=A._base(B.LABELS[kind],B.LABELS[kind],brush_icon(kind));C.clicked.connect(lambda _c,k=kind:A.pedido.emit(k));return C
class DialogoPrimitivo(QDialog):
	def __init__(A,parent,kind,imagenes,grupos,tex=0,grupo=_C,repite=1):
		F=imagenes;super().__init__(parent);A.setWindowTitle(_tr(B.LABELS[kind]));A.setMinimumWidth(440);C=QVBoxLayout(A);C.setContentsMargins(12,12,12,12);C.setSpacing(8);A.lista=QListWidget();A.lista.setViewMode(QListWidget.IconMode);A.lista.setIconSize(QSize(72,72));A.lista.setGridSize(CELDA);A.lista.setResizeMode(QListWidget.Adjust);A.lista.setMovement(QListWidget.Static);A.lista.setSpacing(4);A.lista.setUniformItemSizes(_A);A.lista.setWordWrap(_B);A.lista.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);A.lista.setMinimumHeight(CELDA.height()*2+16)
		for(H,G)in enumerate(F):
			E=QListWidgetItem(_tr(_F).format(H))
			if G is not _C:E.setIcon(QIcon(pil_to_pixmap(G,72)))
			E.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);A.lista.addItem(E)
		A.lista.setCurrentRow(tex if 0<=tex<len(F)else 0);C.addWidget(A.lista,1);A.grupo=QComboBox()
		for(I,J)in grupos:A.grupo.addItem(J,I)
		pos=A.grupo.findData(grupo);A.grupo.setCurrentIndex(pos if pos>=0 else 0);C.addLayout(A._fila(_tr('Grupo'),A.grupo));A.repite=QSpinBox();A.repite.setRange(1,64);A.repite.setValue(max(1,int(repite)));C.addLayout(A._fila(_tr('Repeticiones'),A.repite));D=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);D.button(QDialogButtonBox.Ok).setObjectName(_E);D.accepted.connect(A.accept);D.rejected.connect(A.reject);C.addWidget(D);A.lista.itemDoubleClicked.connect(lambda _it:A.accept())
	def _fila(C,etiqueta,widget):A=QHBoxLayout();B=QLabel(etiqueta);B.setObjectName(_D);B.setMinimumWidth(110);A.addWidget(B);A.addWidget(widget,1);return A
	def valores(A):return max(0,A.lista.currentRow()),A.grupo.currentData(),A.repite.value()
class DialogoReducir(QDialog):
	def __init__(A,parent,titulo,caras,porcentaje=50):super().__init__(parent);A.setWindowTitle(titulo);A.setMinimumWidth(360);A._caras=int(caras);B=QVBoxLayout(A);B.setContentsMargins(12,12,12,12);B.setSpacing(8);A.porcentaje=QSpinBox();A.porcentaje.setRange(5,95);A.porcentaje.setValue(int(porcentaje));A.porcentaje.setSuffix(' %');A.porcentaje.valueChanged.connect(A._medir);D=QHBoxLayout();E=QLabel(_tr('Dejar'));E.setObjectName(_D);E.setMinimumWidth(110);D.addWidget(E);D.addWidget(A.porcentaje,1);B.addLayout(D);A.resumen=QLabel('');A.resumen.setObjectName(_D);B.addWidget(A.resumen);C=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);C.button(QDialogButtonBox.Ok).setObjectName(_E);C.accepted.connect(A.accept);C.rejected.connect(A.reject);B.addWidget(C);A._medir()
	def _medir(A):objetivo=max(1,A._caras*A.porcentaje.value()//100);A.resumen.setText(_tr('{0} triángulos pasarán a unos {1}').format(A._caras,objetivo))
	def valor(A):return A.porcentaje.value()
class DialogoObj(QDialog):
	def __init__(A,parent,nombre,medida,imagenes,grupos,sin_textura,tex=0,grupo=_C,escala=1.,eje='Y',minimo=.0,con_color=_B,solo_forma=_B):
		H=imagenes;C=sin_textura;super().__init__(parent);A.setWindowTitle(nombre);A.setMinimumWidth(440);A._medida=list(medida);A._minimo=float(minimo);B=QVBoxLayout(A);B.setContentsMargins(12,12,12,12);B.setSpacing(8);A.escala=QDoubleSpinBox();A.escala.setDecimals(3);A.escala.setRange(.001,1e4);A.escala.setValue(float(escala));A.escala.valueChanged.connect(A._medir);B.addLayout(A._fila(_tr('Escala'),A.escala));A.eje=QComboBox()
		for K in obj.EJES:A.eje.addItem(K)
		A.eje.setCurrentIndex(max(0,obj.EJES.index(eje)));B.addLayout(A._fila(_tr('Eje vertical del archivo'),A.eje));A.tamano=QLabel('');A.tamano.setObjectName(_D);B.addWidget(A.tamano);A.corto=QLabel(_tr('A esta escala TTT no guarda bien el detalle'));A.corto.setStyleSheet(f"color: {GOLD};");A.corto.setWordWrap(_A);B.addWidget(A.corto);A.color=QCheckBox(_tr('Usar el color de los vértices'));A.color.setChecked(_A);A.color.setVisible(bool(con_color));B.addWidget(A.color);A.procesar=QCheckBox(_tr('Procesar la malla al aplicar'));A.procesar.setChecked(_A);A.procesar.setToolTip(_tr('Simplifica y reduce la malla como el resto de piezas; si se desactiva se escribe tal cual, vértice a vértice'));A.procesar.setVisible(_B);B.addWidget(A.procesar);A.grupo=QComboBox()
		for(L,M)in grupos:A.grupo.addItem(M,L)
		pos=A.grupo.findData(grupo);A.grupo.setCurrentIndex(pos if pos>=0 else 0);E=A._fila(_tr('Grupo'),A.grupo);B.addLayout(E)
		if solo_forma:
			for F in range(E.count()):
				I=E.itemAt(F).widget()
				if I is not _C:I.setVisible(_B)
			C=0;A.color.setVisible(_B);A.procesar.setVisible(_A)
		A.lista=QListWidget();A.lista.setViewMode(QListWidget.IconMode);A.lista.setIconSize(QSize(72,72));A.lista.setGridSize(CELDA);A.lista.setResizeMode(QListWidget.Adjust);A.lista.setMovement(QListWidget.Static);A.lista.setSpacing(4);A.lista.setUniformItemSizes(_A);A.lista.setWordWrap(_B);A.lista.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);A.lista.setMinimumHeight(CELDA.height()*2+16)
		for(F,J)in enumerate(H):
			G=QListWidgetItem(_tr(_F).format(F))
			if J is not _C:G.setIcon(QIcon(pil_to_pixmap(J,72)))
			G.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);A.lista.addItem(G)
		A.lista.setCurrentRow(tex if 0<=tex<len(H)else 0);A.aviso=QLabel(_tr('Materiales sin imagen propia: {0}').format(C));A.aviso.setObjectName(_D);A.aviso.setWordWrap(_A);A.aviso.setVisible(bool(C));A.lista.setVisible(bool(C));B.addWidget(A.aviso);B.addWidget(A.lista,1);D=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);D.button(QDialogButtonBox.Ok).setObjectName(_E);D.accepted.connect(A.accept);D.rejected.connect(A.reject);B.addWidget(D);A._medir()
	def _fila(C,etiqueta,widget):A=QHBoxLayout();B=QLabel(etiqueta);B.setObjectName(_D);B.setMinimumWidth(150);A.addWidget(B);A.addWidget(widget,1);return A
	def _medir(A):B=A.escala.value();A.tamano.setText(_tr('Ocupará {0} × {1} × {2}').format(*[f"{A*B:.0f}"for A in A._medida]));A.corto.setVisible(bool(A._minimo)and max(A._medida)*B<A._minimo)
	def valores(A):return max(0,A.lista.currentRow()),A.grupo.currentData(),A.escala.value(),A.eje.currentText(),A.color.isChecked()and not A.color.isHidden(),A.procesar.isChecked()
