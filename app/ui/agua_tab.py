_H='brillo'
_G='Color del agua'
_F='img'
_E='capas'
_D='relieve'
_C=False
_B=None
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
	D=widget;B=tip;A=QHBoxLayout();A.setContentsMargins(0,0,0,0);C=QLabel(etiqueta);C.setStyleSheet(f"color: {DIM};")
	if B:C.setToolTip(B);D.setToolTip(B)
	A.addWidget(C);A.addWidget(D,1);return A
class Deslizador(QWidget):
	changed=pyqtSignal(float)
	def __init__(A,lo,hi,decimales=0,parent=_B):
		super().__init__(parent);A.decimales=decimales;A.factor=10**decimales;A.setObjectName('deslizador');A.setStyleSheet('QWidget#deslizador { background: transparent; }');B=QHBoxLayout(A);B.setContentsMargins(0,0,0,0);B.setSpacing(6);A.sl=QSlider(Qt.Horizontal);A.sl.setRange(int(round(lo*A.factor)),int(round(hi*A.factor)))
		if decimales:A.num=QDoubleSpinBox();A.num.setDecimals(decimales);A.num.setSingleStep(1./A.factor)
		else:A.num=QSpinBox()
		A.num.setRange(lo,hi);A.num.setFixedWidth(74);B.addWidget(A.sl,1);B.addWidget(A.num);A._mudo=_C;A.sl.valueChanged.connect(A._del_slider);A.sl.sliderReleased.connect(A._emitir);A.num.valueChanged.connect(A._del_num)
	def value(A):return float(A.num.value())
	def setValue(A,v):A._mudo=_A;A.num.setValue(float(v)if A.decimales else int(round(v)));A.sl.setValue(int(round(v*A.factor)));A._mudo=_C
	def setToolTip(B,txt):A=txt;super().setToolTip(A);B.sl.setToolTip(A);B.num.setToolTip(A)
	def _del_slider(A,v):
		if A._mudo:return
		A._mudo=_A;A.num.setValue(v/A.factor if A.decimales else int(v));A._mudo=_C
		if not A.sl.isSliderDown():A._emitir()
	def _del_num(A,v):
		if A._mudo:return
		A._mudo=_A;A.sl.setValue(int(round(v*A.factor)));A._mudo=_C;A._emitir()
	def _emitir(A):A.changed.emit(A.value())
class AguaTab(QWidget):
	edited=pyqtSignal(dict);seleccion=pyqtSignal(list);color_changed=pyqtSignal(str,tuple)
	def __init__(A,parent=_B):
		M='dim';L='panel';super().__init__(parent);A._cargando=_C;A.info=_B;A.fmt=formato.BT3;F=QHBoxLayout(A);F.setContentsMargins(0,8,0,0);F.setSpacing(8);A.split=QSplitter(Qt.Horizontal);G=QFrame();G.setObjectName(L);H=QVBoxLayout(G);H.setContentsMargins(6,6,6,6);H.setSpacing(6);A.view_home=H;A.split.addWidget(G);E=QFrame();E.setObjectName(L);I=QVBoxLayout(E);I.setContentsMargins(0,0,0,0);C=QScrollArea();C.setWidgetResizable(_A);C.setFrameShape(QFrame.NoFrame);C.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);J=QWidget();B=QVBoxLayout(J);B.setContentsMargins(10,10,10,10);B.setSpacing(6);C.setWidget(J);I.addWidget(C);A.estado=QLabel('');A.estado.setWordWrap(_A);A.estado.setObjectName(M);B.addWidget(A.estado);A.preview=ScaledPreview();A.preview.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.preview.setFixedHeight(150);B.addWidget(A.preview);A.sec_capas=Section(_tr('Capas'));A.lista=QListWidget();A.lista.setViewMode(QListWidget.IconMode);A.lista.setIconSize(QSize(ICONO,ICONO));A.lista.setGridSize(CELDA);A.lista.setResizeMode(QListWidget.Adjust);A.lista.setMovement(QListWidget.Static);A.lista.setSpacing(4);A.lista.setUniformItemSizes(_A);A.lista.setWordWrap(_A);A.lista.setSelectionMode(QAbstractItemView.ExtendedSelection);A.lista.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);A.lista.setMinimumHeight(CELDA.height()*2+12);A.lista.itemSelectionChanged.connect(A._on_seleccion);A.sec_capas.add(A.lista);A.pista=QLabel(_tr('Clic en el visor para seleccionar · G mueve, R rota, S escala'));A.pista.setWordWrap(_A);A.pista.setObjectName(M);A.sec_capas.add(A.pista);B.addWidget(A.sec_capas);A.sec_mov=Section(_tr('Movimiento'));A.sp_u=Deslizador(-VEL_MAX,VEL_MAX,3);A.sp_u.changed.connect(A._emit_vel);A.sec_mov.add_layout(_fila(_tr('Velocidad horizontal'),A.sp_u,_tr('Desplaza la textura de lado sobre la superficie')));A.sp_v=Deslizador(-VEL_MAX,VEL_MAX,3);A.sp_v.changed.connect(A._emit_vel);A.sec_mov.add_layout(_fila(_tr('Velocidad vertical'),A.sp_v,_tr('Desplaza la textura hacia delante o hacia atrás')));B.addWidget(A.sec_mov);A.sec_asp=Section(_tr('Aspecto'));A.sl_brillo=Deslizador(0,GRIS_MAX);A.sl_brillo.changed.connect(A._emit_brillo);A.fila_brillo=_fila(_tr('Brillo'),A.sl_brillo,_tr('Aclara u oscurece la textura de la capa'));A.sec_asp.add_layout(A.fila_brillo);A.sl_alfa=Deslizador(0,ALFA_MAX);A.sl_alfa.changed.connect(A._emit_alfa);A.sec_asp.add_layout(_fila(_tr('Opacidad'),A.sl_alfa,_tr('Cuánto deja ver el fondo')));A.chk_relieve=QCheckBox(_tr('Relieve animado'));A.chk_relieve.setToolTip(_tr('Proyecta encima el juego de texturas de relieve del mapa'));A.chk_relieve.toggled.connect(A._emit_relieve);A.sec_asp.add(A.chk_relieve);A.nota=QLabel('');A.nota.setWordWrap(_A);A.nota.setStyleSheet(f"color: {GOLD};");A.nota.setVisible(_C);A.sec_asp.add(A.nota);B.addWidget(A.sec_asp);A.sec_color=Section(_tr(_G));A.botones_color={}
		for(clave,etiqueta,K)in(('superficie',_tr('Superficie'),_tr('Tiñe la lámina vista desde fuera')),(_D,_tr('Olas'),_tr('Tiñe la capa de relieve animado'))):D=QPushButton('');D.setToolTip(K);D.setFixedHeight(22);D.clicked.connect(lambda _c=_C,k=clave:A._pedir_color(k));A.botones_color[clave]=D;A.sec_color.add_layout(_fila(etiqueta,D,K))
		B.addWidget(A.sec_color);A.sec_tex=Section(_tr('Textura'));A.cb_tex=QComboBox();A.cb_tex.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.cb_tex.setMinimumContentsLength(1);A.cb_tex.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.cb_tex.currentIndexChanged.connect(A._emit_textura);A.sec_tex.add_layout(_fila(_tr('Textura de la capa'),A.cb_tex,_tr('Las texturas se cambian desde la pestaña de Texturas')));B.addWidget(A.sec_tex);B.addStretch(1);E.setMinimumWidth(ANCHO_PANEL);A.split.addWidget(E);A.split.setStretchFactor(0,1);A.split.setStretchFactor(1,0);A.split.setSizes([940,ANCHO_PANEL]);F.addWidget(A.split)
	def take_view(B,widget):A=widget;B.view_home.insertWidget(0,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def set_formato(A,fmt):A.fmt=fmt
	def capas_seleccionadas(A):return sorted(A.row()for A in A.lista.selectedIndexes())
	def seleccionar(A,indices):
		A._cargando=_A;A.lista.clearSelection()
		for B in indices:
			if 0<=B<A.lista.count():A.lista.item(B).setSelected(_A)
		A._cargando=_C;A._mostrar()
	def load(A,info,editable=_A):
		I='texturas';A._cargando=_A;J=A.capas_seleccionadas();A.info=info or{};C=A.info.get(_E)or[];A.lista.clear()
		for(B,D)in enumerate(C):
			G=_tr('Capa {0}').format(B+1);G+='\n'+_tr('{0} triángulos').format(D['triangulos']);E=QListWidgetItem(G)
			if D.get(_F)is not _B:E.setIcon(QIcon(pil_to_pixmap(D[_F],ICONO)))
			E.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);A.lista.addItem(E)
		A.cb_tex.blockSignals(_A);A.cb_tex.clear()
		for B in range(len(A.info.get(I)or[])):A.cb_tex.addItem(_tr('Textura {0}').format(B+1),B)
		A.cb_tex.blockSignals(_C);H=bool(C)
		for F in(A.sec_capas,A.sec_mov,A.sec_asp,A.sec_tex,A.preview):F.setVisible(H)
		A._cargar_color()
		if not H:A.estado.setText(A._sin_agua());A._cargando=_C;return
		A.estado.setText(_tr('{0} capas · {1} texturas · altura {2:.1f}').format(len(C),len(A.info.get(I)or[]),A.info.get('altura',.0)))
		for F in(A.sp_u,A.sp_v,A.sl_brillo,A.sl_alfa,A.chk_relieve,A.cb_tex):F.setEnabled(editable)
		K=[A for A in J if A<len(C)]or[0]
		for B in K:A.lista.item(B).setSelected(_A)
		A._cargando=_C;A._mostrar()
	def _cargar_color(A):
		B=(A.info or{}).get('color');A.sec_color.setVisible(B is not _B)
		if B is _B:return
		for(clave,D)in A.botones_color.items():C=B.get(clave)or(255,255,255,128);D.setStyleSheet(f"background: rgb({C[0]},{C[1]},{C[2]});")
	def _pedir_color(B,clave):
		D=(B.info or{}).get('color')or{};C=D.get(clave)or(255,255,255,128);A=QColorDialog.getColor(QColor(*C[:3]),B,_tr(_G))
		if A.isValid():B.color_changed.emit(clave,(A.red(),A.green(),A.blue(),C[3]))
	def _sin_agua(A):
		if A.fmt!=formato.BT3:return _tr('En TTT el agua forma parte de la geometría del mapa, no de un sistema aparte.')
		return _tr('Este mapa no tiene agua ni lava. Poder añadirlas desde cero llegará en una versión próxima.')
	def _on_seleccion(A):
		if A._cargando:return
		A._mostrar();A.seleccion.emit(A.capas_seleccionadas())
	def _capa(A):B=(A.info or{}).get(_E)or[];C=A.capas_seleccionadas();D=C[-1]if C else-1;return B[D]if 0<=D<len(B)else _B
	def _mostrar(A):
		G='vel';B=A._capa();D=B is not _B
		for C in(A.sec_mov,A.sec_asp,A.sec_tex):C.setVisible(D)
		if not D:A.preview.set_image(_B);return
		A._cargando=_A;A.preview.set_image(pil_to_pixmap(B[_F],512)if B.get(_F)is not _B else _B);A.sp_u.setValue(B[G][0]);A.sp_v.setValue(B[G][1]);A.sl_brillo.setValue(int(round(B[_H])));A.sl_alfa.setValue(int(round(B['alfa'])));A.chk_relieve.setChecked(B[_D]);A.cb_tex.setCurrentIndex(B['tex']);E=bool(A.info.get('relieve_disponible'));A.chk_relieve.setEnabled(E or B[_D])
		for H in range(A.fila_brillo.count()):
			C=A.fila_brillo.itemAt(H).widget()
			if C is not _B:C.setEnabled(not B[_D])
		F=not E and not B[_D];A.nota.setText(_tr('Este mapa no trae texturas de relieve.')if F else'');A.nota.setVisible(F);A._cargando=_C
	def _emitir(A,campo,valor):
		F='superficies';D=(A.info or{}).get(_E)or[];B=A.capas_seleccionadas()
		if A._cargando or not B:return
		C=[]
		for E in B:
			if 0<=E<len(D):C+=D[E][F]
		if not C:return
		A.edited.emit({_E:B,'campo':campo,'valor':valor,F:C})
	def _emit_vel(A):A._emitir('velocidad',(A.sp_u.value(),A.sp_v.value()))
	def _emit_brillo(A,v):A._emitir(_H,float(v))
	def _emit_alfa(A,v):A._emitir('alfa',float(v))
	def _emit_relieve(A):A._emitir(_D,A.chk_relieve.isChecked())
	def _emit_textura(A):A._emitir('textura',max(0,A.cb_tex.currentIndex()))
