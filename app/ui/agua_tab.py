_H='brillo'
_G='Color del agua'
_F='img'
_E='capas'
_D='relieve'
_C=None
_B=False
_A=True
from PyQt5.QtCore import Qt,QSize,pyqtSignal
from PyQt5.QtGui import QIcon,QColor
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,QListWidget,QListWidgetItem,QComboBox,QSlider,QDoubleSpinBox,QSpinBox,QCheckBox,QSizePolicy,QSplitter,QScrollArea,QAbstractItemView,QPushButton,QColorDialog
from.theme import DIM,GOLD
from.widgets import ScaledPreview,pil_to_pixmap,Section
from..core import formato
from..core.idioma import t as _tr
ANCHO_PANEL=345
ICONO=64
CELDA=QSize(96,116)
GRIS_MAX=255
ALFA_MAX=128
VEL_MAX=.2
def _fila(etiqueta,widget,tip=''):
	B=widget;A=tip;row=QHBoxLayout();row.setContentsMargins(0,0,0,0);lab=QLabel(etiqueta);lab.setStyleSheet(f"color: {DIM};")
	if A:lab.setToolTip(A);B.setToolTip(A)
	row.addWidget(lab);row.addWidget(B,1);return row
class Deslizador(QWidget):
	changed=pyqtSignal(float)
	def __init__(self,lo,hi,decimales=0,parent=_C):
		super().__init__(parent);self.decimales=decimales;self.factor=10**decimales;self.setObjectName('deslizador');self.setStyleSheet('QWidget#deslizador { background: transparent; }');A=QHBoxLayout(self);A.setContentsMargins(0,0,0,0);A.setSpacing(6);self.sl=QSlider(Qt.Horizontal);self.sl.setRange(int(round(lo*self.factor)),int(round(hi*self.factor)))
		if decimales:self.num=QDoubleSpinBox();self.num.setDecimals(decimales);self.num.setSingleStep(1./self.factor)
		else:self.num=QSpinBox()
		self.num.setRange(lo,hi);self.num.setFixedWidth(74);A.addWidget(self.sl,1);A.addWidget(self.num);self._mudo=_B;self.sl.valueChanged.connect(self._del_slider);self.sl.sliderReleased.connect(self._emitir);self.num.valueChanged.connect(self._del_num)
	def value(self):return float(self.num.value())
	def setValue(self,v):self._mudo=_A;self.num.setValue(float(v)if self.decimales else int(round(v)));self.sl.setValue(int(round(v*self.factor)));self._mudo=_B
	def setToolTip(self,txt):A=txt;super().setToolTip(A);self.sl.setToolTip(A);self.num.setToolTip(A)
	def _del_slider(self,v):
		if self._mudo:return
		self._mudo=_A;self.num.setValue(v/self.factor if self.decimales else int(v));self._mudo=_B
		if not self.sl.isSliderDown():self._emitir()
	def _del_num(self,v):
		if self._mudo:return
		self._mudo=_A;self.sl.setValue(int(round(v*self.factor)));self._mudo=_B;self._emitir()
	def _emitir(self):self.changed.emit(self.value())
class AguaTab(QWidget):
	edited=pyqtSignal(dict);seleccion=pyqtSignal(list);eliminar=pyqtSignal();color_changed=pyqtSignal(str,tuple)
	def __init__(self,parent=_C):
		K='dim';J='panel';super().__init__(parent);self._cargando=_B;self.info=_C;self.fmt=formato.BT3;D=QHBoxLayout(self);D.setContentsMargins(0,8,0,0);D.setSpacing(8);self.split=QSplitter(Qt.Horizontal);E=QFrame();E.setObjectName(J);F=QVBoxLayout(E);F.setContentsMargins(6,6,6,6);F.setSpacing(6);self.view_home=F;self.split.addWidget(E);C=QFrame();C.setObjectName(J);G=QVBoxLayout(C);G.setContentsMargins(0,0,0,0);B=QScrollArea();B.setWidgetResizable(_A);B.setFrameShape(QFrame.NoFrame);B.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);H=QWidget();A=QVBoxLayout(H);A.setContentsMargins(10,10,10,10);A.setSpacing(6);B.setWidget(H);G.addWidget(B);self.estado=QLabel('');self.estado.setWordWrap(_A);self.estado.setObjectName(K);A.addWidget(self.estado);self.preview=ScaledPreview();self.preview.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);self.preview.setFixedHeight(150);A.addWidget(self.preview);self.sec_capas=Section(_tr('Capas'));self.lista=QListWidget();self.lista.setViewMode(QListWidget.IconMode);self.lista.setIconSize(QSize(ICONO,ICONO));self.lista.setGridSize(CELDA);self.lista.setResizeMode(QListWidget.Adjust);self.lista.setMovement(QListWidget.Static);self.lista.setSpacing(4);self.lista.setUniformItemSizes(_A);self.lista.setWordWrap(_A);self.lista.setSelectionMode(QAbstractItemView.ExtendedSelection);self.lista.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);self.lista.setMinimumHeight(CELDA.height()*2+12);self.lista.itemSelectionChanged.connect(self._on_seleccion);self.sec_capas.add(self.lista);self.pista=QLabel(_tr('Clic en el visor para seleccionar · G mueve, R rota, S escala'));self.pista.setWordWrap(_A);self.pista.setObjectName(K);self.sec_capas.add(self.pista);self.btn_eliminar=QPushButton(_tr('Eliminar capa'));self.btn_eliminar.setToolTip(_tr('Elimina del mapa las capas de agua/lava seleccionadas'));self.btn_eliminar.clicked.connect(self.eliminar.emit);self.btn_eliminar.setEnabled(_B);self.sec_capas.add(self.btn_eliminar);A.addWidget(self.sec_capas);self.sec_mov=Section(_tr('Movimiento'));self.sp_u=Deslizador(-VEL_MAX,VEL_MAX,3);self.sp_u.changed.connect(self._emit_vel);self.sec_mov.add_layout(_fila(_tr('Velocidad horizontal'),self.sp_u,_tr('Desplaza la textura de lado sobre la superficie')));self.sp_v=Deslizador(-VEL_MAX,VEL_MAX,3);self.sp_v.changed.connect(self._emit_vel);self.sec_mov.add_layout(_fila(_tr('Velocidad vertical'),self.sp_v,_tr('Desplaza la textura hacia delante o hacia atrás')));A.addWidget(self.sec_mov);self.sec_asp=Section(_tr('Aspecto'));self.sl_brillo=Deslizador(0,GRIS_MAX);self.sl_brillo.changed.connect(self._emit_brillo);self.fila_brillo=_fila(_tr('Brillo'),self.sl_brillo,_tr('Aclara u oscurece la textura de la capa'));self.sec_asp.add_layout(self.fila_brillo);self.sl_alfa=Deslizador(0,ALFA_MAX);self.sl_alfa.changed.connect(self._emit_alfa);self.sec_asp.add_layout(_fila(_tr('Opacidad'),self.sl_alfa,_tr('Cuánto deja ver el fondo')));self.chk_relieve=QCheckBox(_tr('Relieve animado'));self.chk_relieve.setToolTip(_tr('Proyecta encima el juego de texturas de relieve del mapa'));self.chk_relieve.toggled.connect(self._emit_relieve);self.sec_asp.add(self.chk_relieve);self.nota=QLabel('');self.nota.setWordWrap(_A);self.nota.setStyleSheet(f"color: {GOLD};");self.nota.setVisible(_B);self.sec_asp.add(self.nota);A.addWidget(self.sec_asp);self.sec_color=Section(_tr(_G));self.botones_color={}
		for(clave,etiqueta,I)in(('superficie',_tr('Superficie'),_tr('Tiñe la lámina vista desde fuera')),(_D,_tr('Olas'),_tr('Tiñe la capa de relieve animado'))):b=QPushButton('');b.setToolTip(I);b.setFixedHeight(22);b.clicked.connect(lambda _c=_B,k=clave:self._pedir_color(k));self.botones_color[clave]=b;self.sec_color.add_layout(_fila(etiqueta,b,I))
		A.addWidget(self.sec_color);self.sec_tex=Section(_tr('Textura'));self.cb_tex=QComboBox();self.cb_tex.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);self.cb_tex.setMinimumContentsLength(1);self.cb_tex.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);self.cb_tex.currentIndexChanged.connect(self._emit_textura);self.sec_tex.add_layout(_fila(_tr('Textura de la capa'),self.cb_tex,_tr('Las texturas se cambian desde la pestaña de Texturas')));A.addWidget(self.sec_tex);A.addStretch(1);C.setMinimumWidth(ANCHO_PANEL);self.split.addWidget(C);self.split.setStretchFactor(0,1);self.split.setStretchFactor(1,0);self.split.setSizes([940,ANCHO_PANEL]);D.addWidget(self.split)
	def take_view(self,widget):A=widget;self.view_home.insertWidget(0,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def set_formato(self,fmt):self.fmt=fmt
	def capas_seleccionadas(self):return sorted(i.row()for i in self.lista.selectedIndexes())
	def seleccionar(self,indices):
		self._cargando=_A;self.lista.clearSelection()
		for i in indices:
			if 0<=i<self.lista.count():self.lista.item(i).setSelected(_A)
		self._cargando=_B;self._mostrar()
	def load(self,info,editable=_A):
		E='texturas';self._cargando=_A;F=self.capas_seleccionadas();self.info=info or{};self._editable=editable;A=self.info.get(_E)or[];self.lista.clear()
		for(i,B)in enumerate(A):
			C=_tr('Capa {0}').format(i+1);C+='\n'+_tr('{0} triángulos').format(B['triangulos']);it=QListWidgetItem(C)
			if B.get(_F)is not _C:it.setIcon(QIcon(pil_to_pixmap(B[_F],ICONO)))
			it.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);self.lista.addItem(it)
		self.cb_tex.blockSignals(_A);self.cb_tex.clear()
		for i in range(len(self.info.get(E)or[])):self.cb_tex.addItem(_tr('Textura {0}').format(i+1),i)
		self.cb_tex.blockSignals(_B);D=bool(A)
		for w in(self.sec_capas,self.sec_mov,self.sec_asp,self.sec_tex,self.preview):w.setVisible(D)
		self._cargar_color()
		if not D:self.btn_eliminar.setEnabled(_B);self.estado.setText(self._sin_agua());self._cargando=_B;return
		self.estado.setText(_tr('{0} capas · {1} texturas · altura {2:.1f}').format(len(A),len(self.info.get(E)or[]),self.info.get('altura',.0)))
		for w in(self.sp_u,self.sp_v,self.sl_brillo,self.sl_alfa,self.chk_relieve,self.cb_tex):w.setEnabled(editable)
		G=[i for i in F if i<len(A)]or[0]
		for i in G:self.lista.item(i).setSelected(_A)
		self._cargando=_B;self._mostrar()
	def _cargar_color(self):
		col=(self.info or{}).get('color');self.sec_color.setVisible(col is not _C)
		if col is _C:return
		for(clave,b)in self.botones_color.items():A=col.get(clave)or(255,255,255,128);b.setStyleSheet(f"background: rgb({A[0]},{A[1]},{A[2]});")
	def _pedir_color(self,clave):
		col=(self.info or{}).get('color')or{};B=col.get(clave)or(255,255,255,128);A=QColorDialog.getColor(QColor(*B[:3]),self,_tr(_G))
		if A.isValid():self.color_changed.emit(clave,(A.red(),A.green(),A.blue(),B[3]))
	def _sin_agua(self):
		if self.fmt!=formato.BT3:return _tr('En TTT el agua forma parte de la geometría del mapa, no de un sistema aparte.')
		return _tr('Este mapa no tiene agua ni lava. Poder añadirlas desde cero llegará en una versión próxima.')
	def _on_seleccion(self):
		if self._cargando:return
		self._mostrar();self.seleccion.emit(self.capas_seleccionadas())
	def _capa(self):A=(self.info or{}).get(_E)or[];B=self.capas_seleccionadas();i=B[-1]if B else-1;return A[i]if 0<=i<len(A)else _C
	def _mostrar(self):
		E='vel';A=self._capa();B=A is not _C;self.btn_eliminar.setEnabled(B and getattr(self,'_editable',_A))
		for w in(self.sec_mov,self.sec_asp,self.sec_tex):w.setVisible(B)
		if not B:self.preview.set_image(_C);return
		self._cargando=_A;self.preview.set_image(pil_to_pixmap(A[_F],512)if A.get(_F)is not _C else _C);self.sp_u.setValue(A[E][0]);self.sp_v.setValue(A[E][1]);self.sl_brillo.setValue(int(round(A[_H])));self.sl_alfa.setValue(int(round(A['alfa'])));self.chk_relieve.setChecked(A[_D]);self.cb_tex.setCurrentIndex(A['tex']);C=bool(self.info.get('relieve_disponible'));self.chk_relieve.setEnabled(C or A[_D])
		for i in range(self.fila_brillo.count()):
			w=self.fila_brillo.itemAt(i).widget()
			if w is not _C:w.setEnabled(not A[_D])
		D=not C and not A[_D];self.nota.setText(_tr('Este mapa no trae texturas de relieve.')if D else'');self.nota.setVisible(D);self._cargando=_B
	def _emitir(self,campo,valor):
		D='superficies';C=(self.info or{}).get(_E)or[];A=self.capas_seleccionadas()
		if self._cargando or not A:return
		B=[]
		for i in A:
			if 0<=i<len(C):B+=C[i][D]
		if not B:return
		self.edited.emit({_E:A,'campo':campo,'valor':valor,D:B})
	def _emit_vel(self):self._emitir('velocidad',(self.sp_u.value(),self.sp_v.value()))
	def _emit_brillo(self,v):self._emitir(_H,float(v))
	def _emit_alfa(self,v):self._emitir('alfa',float(v))
	def _emit_relieve(self):self._emitir(_D,self.chk_relieve.isChecked())
	def _emit_textura(self):self._emitir('textura',max(0,self.cb_tex.currentIndex()))
