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
	def __init__(self,parent=_C):super().__init__(parent);self.setObjectName('panel');self.setSizePolicy(QSizePolicy.Preferred,QSizePolicy.Fixed);A=QHBoxLayout(self);A.setContentsMargins(12,6,12,6);A.setSpacing(18);A.addStretch(1);self.btn_piezas=self._modo('piezas','Piezas','Seleccionar y transformar partes enteras');self.btn_vertices=self._modo('vertices','Vértices','Editar los vértices de las partes seleccionadas');self.btn_piezas.setChecked(_A);self.btn_piezas.clicked.connect(lambda:self._cambiar(_B));self.btn_vertices.clicked.connect(lambda:self._cambiar(_A));self.btn_vertices.setEnabled(_B);A.addLayout(self._bloque('Selección',[self.btn_piezas,self.btn_vertices]));A.addWidget(self._sep());self.btn_iman=self._archivo('iman','Imán','Al mover vértices se pegan a los que tengan cerca');self.btn_iman.setCheckable(_A);self.btn_iman.toggled.connect(self.iman.emit);A.addLayout(self._bloque('Ajuste',[self.btn_iman]));A.addWidget(self._sep());A.addLayout(self._bloque('Formas',[self._boton(k)for k in PRIMITIVOS]));A.addWidget(self._sep());C=self._boton(B.MESH);C.setToolTip(_tr('Importar OBJ'));C.clicked.disconnect();C.clicked.connect(self.importar.emit);A.addLayout(self._bloque('Importar',[C]));A.addWidget(self._sep());self.btn_reducir=self._archivo('reducir','Reducir','Reducir la geometría de las partes seleccionadas');self.btn_reducir.clicked.connect(self.reducir.emit);self.btn_reducir.setEnabled(_B);A.addLayout(self._bloque('Malla',[self.btn_reducir]));A.addStretch(1)
	def _cambiar(self,a_vertices):A=a_vertices;self.btn_piezas.setChecked(not A);self.btn_vertices.setChecked(A);self.vertices.emit(A)
	def modo_vertices(self,on):self.btn_vertices.setChecked(bool(on));self.btn_piezas.setChecked(not on)
	def _bloque(self,titulo,hijos):
		A=QVBoxLayout();A.setSpacing(3);A.setContentsMargins(0,0,0,0);lab=QLabel(_tr(titulo));lab.setStyleSheet(f"color: {DIM}; font-size: 10px;");A.addWidget(lab);B=QHBoxLayout();B.setSpacing(6)
		for C in hijos:B.addWidget(C)
		B.addStretch(1);A.addLayout(B);return A
	def _sep(self):line=QFrame();line.setFrameShape(QFrame.VLine);line.setStyleSheet('color: #33363D;');return line
	def _base(self,etiqueta,tip,icono):
		B=icono;A=QToolButton();A.setObjectName('preset');A.setToolTip(_tr(tip));A.setToolTipDuration(4000)
		if B.isNull():A.setText(_tr(etiqueta));A.setToolButtonStyle(Qt.ToolButtonTextOnly)
		else:A.setIcon(B);A.setIconSize(QSize(52,52));A.setToolButtonStyle(Qt.ToolButtonIconOnly)
		A.setFixedSize(56,56);return A
	def _modo(self,clave,etiqueta,tip):A=self._base(etiqueta,tip,tool_icon(clave));A.setCheckable(_A);return A
	def _archivo(self,nombre,etiqueta,tip):return self._base(etiqueta,tip,icono_de(nombre))
	def _boton(self,kind):A=self._base(B.LABELS[kind],B.LABELS[kind],brush_icon(kind));A.clicked.connect(lambda _c,k=kind:self.pedido.emit(k));return A
class DialogoPrimitivo(QDialog):
	def __init__(self,parent,kind,imagenes,grupos,tex=0,grupo=_C,repite=1):
		D=imagenes;super().__init__(parent);self.setWindowTitle(_tr(B.LABELS[kind]));self.setMinimumWidth(440);A=QVBoxLayout(self);A.setContentsMargins(12,12,12,12);A.setSpacing(8);self.lista=QListWidget();self.lista.setViewMode(QListWidget.IconMode);self.lista.setIconSize(QSize(72,72));self.lista.setGridSize(CELDA);self.lista.setResizeMode(QListWidget.Adjust);self.lista.setMovement(QListWidget.Static);self.lista.setSpacing(4);self.lista.setUniformItemSizes(_A);self.lista.setWordWrap(_B);self.lista.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);self.lista.setMinimumHeight(CELDA.height()*2+16)
		for(i,E)in enumerate(D):
			it=QListWidgetItem(_tr(_F).format(i))
			if E is not _C:it.setIcon(QIcon(pil_to_pixmap(E,72)))
			it.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);self.lista.addItem(it)
		self.lista.setCurrentRow(tex if 0<=tex<len(D)else 0);A.addWidget(self.lista,1);self.grupo=QComboBox()
		for(F,G)in grupos:self.grupo.addItem(G,F)
		pos=self.grupo.findData(grupo);self.grupo.setCurrentIndex(pos if pos>=0 else 0);A.addLayout(self._fila(_tr('Grupo'),self.grupo));self.repite=QSpinBox();self.repite.setRange(1,64);self.repite.setValue(max(1,int(repite)));A.addLayout(self._fila(_tr('Repeticiones'),self.repite));C=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);C.button(QDialogButtonBox.Ok).setObjectName(_E);C.accepted.connect(self.accept);C.rejected.connect(self.reject);A.addWidget(C);self.lista.itemDoubleClicked.connect(lambda _it:self.accept())
	def _fila(self,etiqueta,widget):row=QHBoxLayout();lab=QLabel(etiqueta);lab.setObjectName(_D);lab.setMinimumWidth(110);row.addWidget(lab);row.addWidget(widget,1);return row
	def valores(self):return max(0,self.lista.currentRow()),self.grupo.currentData(),self.repite.value()
class DialogoReducir(QDialog):
	def __init__(self,parent,titulo,caras,porcentaje=50):super().__init__(parent);self.setWindowTitle(titulo);self.setMinimumWidth(360);self._caras=int(caras);A=QVBoxLayout(self);A.setContentsMargins(12,12,12,12);A.setSpacing(8);self.porcentaje=QSpinBox();self.porcentaje.setRange(5,95);self.porcentaje.setValue(int(porcentaje));self.porcentaje.setSuffix(' %');self.porcentaje.valueChanged.connect(self._medir);C=QHBoxLayout();lab=QLabel(_tr('Dejar'));lab.setObjectName(_D);lab.setMinimumWidth(110);C.addWidget(lab);C.addWidget(self.porcentaje,1);A.addLayout(C);self.resumen=QLabel('');self.resumen.setObjectName(_D);A.addWidget(self.resumen);B=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);B.button(QDialogButtonBox.Ok).setObjectName(_E);B.accepted.connect(self.accept);B.rejected.connect(self.reject);A.addWidget(B);self._medir()
	def _medir(self):objetivo=max(1,self._caras*self.porcentaje.value()//100);self.resumen.setText(_tr('{0} triángulos pasarán a unos {1}').format(self._caras,objetivo))
	def valor(self):return self.porcentaje.value()
class DialogoObj(QDialog):
	def __init__(self,parent,nombre,medida,imagenes,grupos,sin_textura,tex=0,grupo=_C,escala=1.,eje='Y',minimo=.0,con_color=_B,solo_forma=_B):
		E=imagenes;B=sin_textura;super().__init__(parent);self.setWindowTitle(nombre);self.setMinimumWidth(440);self._medida=list(medida);self._minimo=float(minimo);A=QVBoxLayout(self);A.setContentsMargins(12,12,12,12);A.setSpacing(8);self.escala=QDoubleSpinBox();self.escala.setDecimals(3);self.escala.setRange(.001,1e4);self.escala.setValue(float(escala));self.escala.valueChanged.connect(self._medir);A.addLayout(self._fila(_tr('Escala'),self.escala));self.eje=QComboBox()
		for e in obj.EJES:self.eje.addItem(e)
		self.eje.setCurrentIndex(max(0,obj.EJES.index(eje)));A.addLayout(self._fila(_tr('Eje vertical del archivo'),self.eje));self.tamano=QLabel('');self.tamano.setObjectName(_D);A.addWidget(self.tamano);self.corto=QLabel(_tr('A esta escala TTT no guarda bien el detalle'));self.corto.setStyleSheet(f"color: {GOLD};");self.corto.setWordWrap(_A);A.addWidget(self.corto);self.color=QCheckBox(_tr('Usar el color de los vértices'));self.color.setChecked(_A);self.color.setVisible(bool(con_color));A.addWidget(self.color);self.procesar=QCheckBox(_tr('Procesar la malla al aplicar'));self.procesar.setChecked(_A);self.procesar.setToolTip(_tr('Simplifica y reduce la malla como el resto de piezas; si se desactiva se escribe tal cual, vértice a vértice'));self.procesar.setVisible(_B);A.addWidget(self.procesar);self.grupo=QComboBox()
		for(H,I)in grupos:self.grupo.addItem(I,H)
		pos=self.grupo.findData(grupo);self.grupo.setCurrentIndex(pos if pos>=0 else 0);D=self._fila(_tr('Grupo'),self.grupo);A.addLayout(D)
		if solo_forma:
			for i in range(D.count()):
				F=D.itemAt(i).widget()
				if F is not _C:F.setVisible(_B)
			B=0;self.color.setVisible(_B);self.procesar.setVisible(_A)
		self.lista=QListWidget();self.lista.setViewMode(QListWidget.IconMode);self.lista.setIconSize(QSize(72,72));self.lista.setGridSize(CELDA);self.lista.setResizeMode(QListWidget.Adjust);self.lista.setMovement(QListWidget.Static);self.lista.setSpacing(4);self.lista.setUniformItemSizes(_A);self.lista.setWordWrap(_B);self.lista.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);self.lista.setMinimumHeight(CELDA.height()*2+16)
		for(i,G)in enumerate(E):
			it=QListWidgetItem(_tr(_F).format(i))
			if G is not _C:it.setIcon(QIcon(pil_to_pixmap(G,72)))
			it.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);self.lista.addItem(it)
		self.lista.setCurrentRow(tex if 0<=tex<len(E)else 0);self.aviso=QLabel(_tr('Materiales sin imagen propia: {0}').format(B));self.aviso.setObjectName(_D);self.aviso.setWordWrap(_A);self.aviso.setVisible(bool(B));self.lista.setVisible(bool(B));A.addWidget(self.aviso);A.addWidget(self.lista,1);C=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);C.button(QDialogButtonBox.Ok).setObjectName(_E);C.accepted.connect(self.accept);C.rejected.connect(self.reject);A.addWidget(C);self._medir()
	def _fila(self,etiqueta,widget):row=QHBoxLayout();lab=QLabel(etiqueta);lab.setObjectName(_D);lab.setMinimumWidth(150);row.addWidget(lab);row.addWidget(widget,1);return row
	def _medir(self):k=self.escala.value();self.tamano.setText(_tr('Ocupará {0} × {1} × {2}').format(*[f"{v*k:.0f}"for v in self._medida]));self.corto.setVisible(bool(self._minimo)and max(self._medida)*k<self._minimo)
	def valores(self):return max(0,self.lista.currentRow()),self.grupo.currentData(),self.escala.value(),self.eje.currentText(),self.color.isChecked()and not self.color.isHidden(),self.procesar.isChecked()
