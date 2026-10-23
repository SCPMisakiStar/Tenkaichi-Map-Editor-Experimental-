_e='indice'
_d='texturas'
_c='filtro'
_b='sin textura de partículas'
_a='Bajo el agua'
_Z='Movimiento'
_Y='Variante'
_X='Lluvia'
_W='Tormenta'
_V='Géiseres'
_U='ambiente'
_T='agua'
_S='radio'
_R='Color'
_Q='Salpicadura'
_P='lluvia'
_O='tormenta'
_N='geiser'
_M='salpicadura'
_L='count'
_K='vel'
_J='rayos'
_I='velocidad'
_H='nombre'
_G='pos'
_F='color'
_E='altura'
_D='on'
_C=False
_B=True
_A=None
from PyQt5.QtCore import Qt,pyqtSignal
from PyQt5.QtGui import QColor,QIcon
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,QPushButton,QListWidget,QListWidgetItem,QComboBox,QDoubleSpinBox,QSpinBox,QSizePolicy,QSplitter,QCheckBox,QTabBar,QColorDialog,QScrollArea,QAbstractItemView
from.agua_tab import Deslizador
from.theme import DIM,GOLD
from.widgets import ScaledPreview,pil_to_pixmap,Section
from..core.idioma import t as _tr
RANURAS_SALPICADURA=5
RANURAS_TORMENTA=6
ETIQUETAS={_U:'Ambiente',_M:_Q,_N:_V,_O:_W,_P:_X}
def _titulo(texto):A=QLabel(texto);A.setObjectName('h2');return A
def _fila(etiqueta,widget,tip=''):
	D=widget;A=tip;E=QWidget();B=QHBoxLayout(E);B.setContentsMargins(0,0,0,0);C=QLabel(etiqueta);C.setStyleSheet(f"color: {DIM};")
	if A:C.setToolTip(A);D.setToolTip(A)
	B.addWidget(C);B.addWidget(D,1);return E
class ParticlesTab(QWidget):
	changed=pyqtSignal(dict);add_requested=pyqtSignal(str,int);remove_requested=pyqtSignal();salpicadura=pyqtSignal(dict);salp_remove=pyqtSignal();filtro_changed=pyqtSignal(tuple);gei_edited=pyqtSignal(dict);gei_remove=pyqtSignal();gei_seleccion=pyqtSignal(list);gei_add=pyqtSignal(int);gei_del=pyqtSignal(int);tor_changed=pyqtSignal(bool);tor_remove=pyqtSignal();lluvia_changed=pyqtSignal(int);lluvia_remove=pyqtSignal();capa_changed=pyqtSignal(int)
	def __init__(A,parent=_A):
		f='Velocidad';e='Altura a la que se produce la salpicadura';d='Altura del agua';c='Profundidad';b='Vertical';a='Lateral';Z='panel';V='Apaga el efecto y borra su banco de texturas';U=1.;N='Eliminar efecto';M='dim';I='danger';super().__init__(parent);A._cargando=_C;A._presets=[];A.info=_A;A.salp=_A;A._salp_img=_A;A.geiser=[];A._gei_img=_A;A.tormenta=_A;A._tor_img=_A;A.lluvia=_A;A._llu_img=_A;A.fmt='TTT';A._paginas=[];A._vis={};A._estado_amb='';A._amb_img=_A;P=QHBoxLayout(A);P.setContentsMargins(0,8,0,0);P.setSpacing(8);A.split=QSplitter(Qt.Horizontal);Q=QFrame();Q.setObjectName(Z);R=QVBoxLayout(Q);R.setContentsMargins(6,6,6,6);R.setSpacing(6);A.view_home=R;A.split.addWidget(Q);O=QFrame();O.setObjectName(Z);W=QVBoxLayout(O);W.setContentsMargins(0,0,0,0);J=QScrollArea();J.setWidgetResizable(_B);J.setFrameShape(QFrame.NoFrame);J.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);X=QWidget();W.addWidget(J);J.setWidget(X);B=QVBoxLayout(X);B.setContentsMargins(10,10,10,10);B.setSpacing(6);A.capas=QTabBar();A.capas.setObjectName('sub');A.capas.setExpanding(_C);A.capas.setDrawBase(_B);A.capas.currentChanged.connect(A._on_capa);B.addWidget(A.capas);A.sin_efectos=QLabel(_tr('Este mapa no tiene partículas'));A.sin_efectos.setWordWrap(_B);A.sin_efectos.setObjectName(M);B.addWidget(A.sin_efectos);A.estado=QLabel('');A.estado.setWordWrap(_B);A.estado.setObjectName(M);B.addWidget(A.estado);A.preview=ScaledPreview();A.preview.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Fixed);A.preview.setMinimumSize(120,130);A.preview.setFixedHeight(130);B.addWidget(A.preview);A.btn_quitar=QPushButton(_tr(N));A.btn_quitar.setObjectName(I);A.btn_quitar.setToolTip(_tr('Apaga el efecto y borra su textura del mapa'));A.btn_quitar.clicked.connect(A.remove_requested.emit);A.caja_add=QWidget();E=QVBoxLayout(A.caja_add);E.setContentsMargins(0,0,0,0);E.setSpacing(6);A.preview_add=ScaledPreview();A.preview_add.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Fixed);A.preview_add.setMinimumSize(120,110);A.preview_add.setFixedHeight(110);E.addWidget(A.preview_add);A.presets=QListWidget();A.presets.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff);A.presets.currentRowChanged.connect(A._on_preset);A.presets.itemDoubleClicked.connect(lambda _it:A._add());E.addWidget(A.presets);A.variante=QComboBox();A.variante.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.variante.setMinimumContentsLength(1);A.variante.currentIndexChanged.connect(A._on_variante);A.fila_var=_fila(_tr(_Y),A.variante);A.lab_var=A.fila_var.layout().itemAt(0).widget();E.addWidget(A.fila_var);A.nota=QLabel('');A.nota.setWordWrap(_B);A.nota.setObjectName(M);E.addWidget(A.nota);A.btn_add=QPushButton(_tr('Añadir al mapa'));A.btn_add.setObjectName('primary');A.btn_add.clicked.connect(A._add);E.addWidget(A.btn_add);A.caja_mov=QWidget();F=QVBoxLayout(A.caja_mov);F.setContentsMargins(0,0,0,0);F.setSpacing(6);A.titulo_mov=_titulo(_tr(_Z));F.addWidget(A.titulo_mov);A.sp_vx=A._spin(.05,-5e1,5e1);A.sp_vy=A._spin(.05,-5e1,5e1);A.sp_vz=A._spin(.05,-5e1,5e1);A.filas_mov=[]
		for(etiqueta,K,S)in((_tr(a),A.sp_vx,_tr('Hacia los lados; el signo cambia el sentido')),(_tr(b),A.sp_vy,_tr('Negativo cae, positivo sube')),(_tr(c),A.sp_vz,_tr('Hacia el fondo o hacia el frente'))):D=_fila(etiqueta,K,S);A.filas_mov.append(D);F.addWidget(D)
		A.sp_tam=A._spin(2.,U,5e2,1);D=_fila(_tr('Tamaño'),A.sp_tam,_tr('Tamaño de cada partícula'));A.filas_mov.append(D);F.addWidget(D);A.sp_num=QSpinBox();A.sp_num.setRange(0,255);A.tope_cantidad=255;A.sp_num.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.sp_num.valueChanged.connect(A._emit);D=_fila(_tr('Cantidad'),A.sp_num,_tr('Cuántas hay a la vez en el mapa'));A.filas_mov.append(D);F.addWidget(D);A.sp_alt=A._spin(1e1,-2e4,2e4,1);A.fila_alt=_fila(_tr(d),A.sp_alt,_tr(e));F.addWidget(A.fila_alt);B.addWidget(A.caja_mov);B.addWidget(A.btn_quitar);A.caja_salp=QWidget();G=QVBoxLayout(A.caja_salp);G.setContentsMargins(0,0,0,0);G.setSpacing(6);A.sp_salp=A._spin(1e1,-2e4,2e4,1);A.sp_salp.valueChanged.disconnect();A.sp_salp.valueChanged.connect(A._emit_salp);A.fila_salp=_fila(_tr(d),A.sp_salp,_tr(e));G.addWidget(A.fila_salp);A.btn_filtro=QPushButton('');A.btn_filtro.setFixedHeight(22);A.btn_filtro.clicked.connect(A._pedir_filtro);A.fila_filtro=_fila(_tr(_a),A.btn_filtro,_tr('Tiñe todo el escenario al estar sumergido'));G.addWidget(A.fila_filtro);A.aviso_salp=QLabel('');A.aviso_salp.setWordWrap(_B);A.aviso_salp.setStyleSheet(f"color: {GOLD};");A.aviso_salp.setVisible(_C);G.addWidget(A.aviso_salp);A.btn_quitar_salp=QPushButton(_tr(N));A.btn_quitar_salp.setObjectName(I);A.btn_quitar_salp.setToolTip(_tr(V));A.btn_quitar_salp.clicked.connect(A.salp_remove.emit);G.addWidget(A.btn_quitar_salp);A.caja_salp.setVisible(_C);B.addWidget(A.caja_salp);A.caja_gei=QWidget();C=QVBoxLayout(A.caja_gei);C.setContentsMargins(0,0,0,0);C.setSpacing(6);A.lista_gei=QListWidget();A.lista_gei.setFixedHeight(124);A.lista_gei.setSelectionMode(QAbstractItemView.ExtendedSelection);A.lista_gei.itemSelectionChanged.connect(A._on_gei);C.addWidget(A.lista_gei);A.sp_gei_r=A._spin(1e1,U,4e3,1);A.sp_gei_r.valueChanged.disconnect();A.sp_gei_r.valueChanged.connect(A._emit_gei);C.addWidget(_fila(_tr('Radio'),A.sp_gei_r,_tr('Ancho de la columna')));A.sp_gei_h=A._spin(5e1,U,2e4,1);A.sp_gei_h.valueChanged.disconnect();A.sp_gei_h.valueChanged.connect(A._emit_gei);C.addWidget(_fila(_tr('Altura'),A.sp_gei_h,_tr('Hasta dónde sube')));A.sp_gei_v=A._spin(.01,.0,5.,3);A.sp_gei_v.valueChanged.disconnect();A.sp_gei_v.valueChanged.connect(A._emit_gei);C.addWidget(_fila(_tr(f),A.sp_gei_v,_tr('Ritmo de la animación de la llama')));A.sp_gei_x=A._spin(1e1,-1e5,1e5,1);A.sp_gei_y=A._spin(1e1,-1e5,1e5,1);A.sp_gei_z=A._spin(1e1,-1e5,1e5,1)
		for(etiqueta,K,S)in((_tr(a),A.sp_gei_x,_tr('Posición de lado')),(_tr(b),A.sp_gei_y,_tr('Posición en altura')),(_tr(c),A.sp_gei_z,_tr('Posición al fondo'))):K.valueChanged.disconnect();K.valueChanged.connect(A._emit_gei);C.addWidget(_fila(etiqueta,K,S))
		A.btn_gei_col=QPushButton(_tr(_R));A.btn_gei_col.clicked.connect(A._pedir_color);C.addWidget(A.btn_gei_col);Y=QWidget();T=QHBoxLayout(Y);T.setContentsMargins(0,0,0,0);A.btn_gei_col_add=QPushButton(_tr('Añadir columna'));A.btn_gei_col_add.clicked.connect(lambda:A.gei_add.emit(0));T.addWidget(A.btn_gei_col_add);A.btn_gei_bru_add=QPushButton(_tr('Añadir bruma'));A.btn_gei_bru_add.clicked.connect(lambda:A.gei_add.emit(1));T.addWidget(A.btn_gei_bru_add);C.addWidget(Y);A.btn_gei_del=QPushButton(_tr('Quitar este emisor'));A.btn_gei_del.setObjectName(I);A.btn_gei_del.clicked.connect(lambda:A.gei_del.emit(A.geiser.index(A._gei_actual())if A._gei_actual()is not _A else-1));C.addWidget(A.btn_gei_del);A.btn_quitar_gei=QPushButton(_tr(N));A.btn_quitar_gei.setObjectName(I);A.btn_quitar_gei.setToolTip(_tr(V));A.btn_quitar_gei.clicked.connect(A.gei_remove.emit);C.addWidget(A.btn_quitar_gei);A.caja_gei.setVisible(_C);B.addWidget(A.caja_gei);A.caja_tor=QWidget();H=QVBoxLayout(A.caja_tor);H.setContentsMargins(0,0,0,0);H.setSpacing(6);A.lab_tor=QLabel(_tr('La lluvia cae sola mientras el efecto esté puesto'));A.lab_tor.setWordWrap(_B);A.lab_tor.setObjectName(M);H.addWidget(A.lab_tor);A.chk_rayos=QCheckBox(_tr('Rayos'));A.chk_rayos.setToolTip(_tr('Caen solos cada pocos segundos; al apagarlos queda solo la lluvia'));A.chk_rayos.toggled.connect(A._emit_tor);H.addWidget(A.chk_rayos);A.aviso_tor=QLabel('');A.aviso_tor.setWordWrap(_B);A.aviso_tor.setStyleSheet(f"color: {GOLD};");A.aviso_tor.setVisible(_C);H.addWidget(A.aviso_tor);A.btn_quitar_tor=QPushButton(_tr(N));A.btn_quitar_tor.setObjectName(I);A.btn_quitar_tor.setToolTip(_tr(V));A.btn_quitar_tor.clicked.connect(A.tor_remove.emit);H.addWidget(A.btn_quitar_tor);A.caja_tor.setVisible(_C);B.addWidget(A.caja_tor);A.caja_llu=QWidget();L=QVBoxLayout(A.caja_llu);L.setContentsMargins(0,0,0,0);L.setSpacing(6);A.lab_llu=QLabel(_tr('Son planos con textura animada dentro del mapa'));A.lab_llu.setWordWrap(_B);A.lab_llu.setObjectName(M);L.addWidget(A.lab_llu);A.des_llu=Deslizador(1,127);A.des_llu.changed.connect(A._emit_lluvia);L.addWidget(_fila(_tr(f),A.des_llu,_tr('Lo rápido que cae')));A.btn_quitar_llu=QPushButton(_tr(N));A.btn_quitar_llu.setObjectName(I);A.btn_quitar_llu.setToolTip(_tr('Borra los planos de lluvia del mapa'));A.btn_quitar_llu.clicked.connect(A.lluvia_remove.emit);L.addWidget(A.btn_quitar_llu);A.caja_llu.setVisible(_C);B.addWidget(A.caja_llu);A.aviso=QLabel('');A.aviso.setWordWrap(_B);A.aviso.setStyleSheet(f"color: {GOLD};");B.addWidget(A.aviso);B.addSpacing(28);A.sec_add=Section(_tr('Añadir un efecto'));A.sec_add.add(A.caja_add);B.addWidget(A.sec_add);B.addStretch(1);O.setMinimumWidth(330);A.split.addWidget(O);A.split.setStretchFactor(0,1);A.split.setStretchFactor(1,0);A.split.setSizes([940,330]);P.addWidget(A.split)
	def _spin(B,paso,lo,hi,dec=3):A=QDoubleSpinBox();A.setDecimals(dec);A.setRange(lo,hi);A.setSingleStep(paso);A.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.valueChanged.connect(B._emit);return A
	def set_limites(A,tope):A.tope_cantidad=int(tope);A.sp_num.setRange(0,A.tope_cantidad)
	def take_view(B,widget):A=widget;B.view_home.insertWidget(0,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def load_presets(A,entradas):A._todos=list(entradas);A._refrescar_presets()
	def _refrescar_presets(A):
		F=bool(A.info and A.info.get(_D));G=bool(A.salp and A.salp.get(_D));H=bool(A.geiser);C=[]
		for B in getattr(A,'_todos',[]):
			D=B[_H]
			if D==_Q:
				if G or H or A.fmt!='BT3'and F:continue
			elif D==_V:
				if H or G:continue
			elif D==_W:
				if A.tormenta and A.tormenta.get(_D):continue
			elif D==_X:
				if A.lluvia and A.lluvia.get(_D):continue
			elif F:continue
			C.append(B)
		if C==A._presets:return
		A._presets=C;J=A.presets.currentRow();A.presets.blockSignals(_B);A.presets.clear()
		for B in C:
			I=QListWidgetItem(_tr(B[_H]));E=B.get('imgs')or[]
			if E and E[0]is not _A:I.setIcon(QIcon(pil_to_pixmap(E[0],48)))
			A.presets.addItem(I)
		A.presets.blockSignals(_C);A.presets.setVisible(bool(A.presets.count()))
		if A.presets.count():K=sum(A.presets.sizeHintForRow(B)for B in range(A.presets.count()));A.presets.setFixedHeight(K+2*A.presets.frameWidth()+4);A.presets.setCurrentRow(min(max(J,0),A.presets.count()-1));A._on_preset(A.presets.currentRow())
		A.preview_add.setVisible(bool(A.presets.count()));A.btn_add.setVisible(bool(A.presets.count()))
	def _preset_img(A):
		C=A.presets.currentRow()
		if not 0<=C<len(A._presets):return
		B=A._presets[C].get('imgs')or[]
		if not B:return
		D=max(0,A.variante.currentIndex());return B[D]if D<len(B)else B[0]
	def _on_preset(A,fila):
		D='nota';C='variantes';A._cargando=_B;A.variante.clear()
		if 0<=fila<len(A._presets):
			B=A._presets[fila]
			for E in B[C]:A.variante.addItem(_tr(E))
			A.fila_var.setVisible(len(B[C])>1);A.lab_var.setText(_tr(_R)if B[_H]==_Q else _tr(_Y));A.nota.setText(_tr(B.get(D,'')));A.nota.setVisible(bool(B.get(D)))
		else:A.fila_var.setVisible(_C);A.nota.setText('');A.nota.setVisible(_C)
		A._cargando=_C;A._on_variante()
	def _on_variante(A,*C):B=A._preset_img();A.preview_add.set_image(pil_to_pixmap(B)if B is not _A else _A,'elige un efecto')
	def _add(A):
		B=A.presets.currentRow()
		if 0<=B<len(A._presets):A.add_requested.emit(A._presets[B][_H],max(0,A.variante.currentIndex()))
	def set_formato(A,fmt):A.fmt=fmt
	def _on_capa(A,_fila):
		if A._cargando:return
		A._aplicar_capa();A.capa_changed.emit(max(0,A.capas.currentIndex()))
	def _pagina(A):
		B=A.capas.currentIndex()
		if 0<=B<len(A._paginas):return A._paginas[B]
		return A._paginas[0]if A._paginas else _A
	def _rehacer_paginas(A):
		B=A._pagina();A._paginas=[]
		if A.info and A.info.get(_D):A._paginas.append(_U)
		if A.lluvia and A.lluvia.get(_D):A._paginas.append(_P)
		if A.salp and A.salp.get(_D):A._paginas.append(_M)
		if A.geiser:A._paginas.append(_N)
		if A.tormenta and A.tormenta.get(_D):A._paginas.append(_O)
		A.capas.blockSignals(_B)
		while A.capas.count():A.capas.removeTab(0)
		for clave in A._paginas:A.capas.addTab(_tr(ETIQUETAS[clave]))
		if A._paginas:A.capas.setCurrentIndex(A._paginas.index(B)if B in A._paginas else 0)
		A.capas.blockSignals(_C);A.capas.setVisible(bool(A._paginas));A.sin_efectos.setVisible(not A._paginas)
	def _aplicar_capa(A):
		B=A._pagina();D=B==_M;E=B==_N;F=B==_O;G=B==_P;C=D or E or F or G;A.caja_salp.setVisible(D);A.caja_gei.setVisible(E);A.caja_tor.setVisible(F);A.caja_llu.setVisible(G);H=A._salp_img if D else A._gei_img if E else A._tor_img if F else A._llu_img if G else _A
		if C:A.preview.set_image(pil_to_pixmap(H)if H is not _A else _A,'sin texturas del efecto')
		elif A._amb_img is not _A:A.preview.set_image(pil_to_pixmap(A._amb_img),_b)
		for(I,J)in A._vis.items():I.setVisible(J and not C)
		A.preview.setVisible(C or A._vis.get(A.preview,_C));A.estado.setText(''if C else A._estado_amb);A._refrescar_presets();A.sec_add.setVisible(bool(A._presets)and A.info is not _A)
	def load_salpicadura(A,salp,editable=_B,img=_A):
		D=editable;B=salp;A._cargando=_B;A.salp=B;A._salp_img=img
		if B is not _A:
			A.sp_salp.setValue(float(B.get(_E,.0)));A.sp_salp.setEnabled(D);C=B.get(_c);A.fila_filtro.setVisible(C is not _A)
			if C is not _A:A.btn_filtro.setStyleSheet(f"background: rgb({C[0]},{C[1]},{C[2]});");A.btn_filtro.setEnabled(D)
			A.btn_quitar_salp.setEnabled(D);E=B.get(_d,0)!=RANURAS_SALPICADURA;A.aviso_salp.setText(_tr('Sin las {0} texturas del efecto solo suena, no se ve.').format(RANURAS_SALPICADURA)if E else'');A.aviso_salp.setVisible(E)
		A._cargando=_C;A._rehacer_paginas();A._aplicar_capa()
	def load_lluvia(A,info,editable=_B,img=_A):
		C=editable;B=info;A._cargando=_B;A.lluvia=B;A._llu_img=img
		if B is not _A and B.get(_D):A.des_llu.setValue(int(B.get(_I,26)));A.des_llu.setEnabled(C);A.btn_quitar_llu.setEnabled(C)
		A._cargando=_C;A._rehacer_paginas();A._aplicar_capa()
	def _emit_lluvia(A,*B):
		if A._cargando or not A.lluvia:return
		A.lluvia_changed.emit(int(A.des_llu.value()))
	def load_tormenta(A,info,editable=_B,img=_A):
		C=editable;B=info;A._cargando=_B;A.tormenta=B;A._tor_img=img
		if B is not _A:A.chk_rayos.setChecked(bool(B.get(_J)));A.chk_rayos.setEnabled(C);A.btn_quitar_tor.setEnabled(C);D=B.get(_d,0)!=RANURAS_TORMENTA and B.get(_J);A.aviso_tor.setText(_tr('Faltan texturas: los rayos salen como cuadros blancos')if D else'');A.aviso_tor.setVisible(D)
		A._cargando=_C;A._rehacer_paginas();A._aplicar_capa()
	def _emit_tor(A,*B):
		if A._cargando or not A.tormenta:return
		A.tor_changed.emit(A.chk_rayos.isChecked())
	def load_geiser(A,emisores,editable=_B,img=_A):
		B=editable;A._cargando=_B;A.geiser=list(emisores or[]);A._gei_img=img;E=A.gei_seleccionados()or[A.lista_gei.currentRow()];A.lista_gei.clear()
		for(C,D)in enumerate(A.geiser):A.lista_gei.addItem(QListWidgetItem(_tr('{0} {1}').format(_tr(D['tipo']),D['orden']+1)))
		F=[B for B in E if 0<=B<len(A.geiser)]
		for C in F or([0]if A.geiser else[]):A.lista_gei.item(C).setSelected(_B)
		for G in(A.sp_gei_r,A.sp_gei_h,A.sp_gei_v,A.sp_gei_x,A.sp_gei_y,A.sp_gei_z,A.btn_gei_col,A.btn_quitar_gei,A.btn_gei_col_add,A.btn_gei_bru_add):G.setEnabled(B)
		A.btn_gei_del.setEnabled(B and len(A.geiser)>1);A._cargando=_C;A._mostrar_gei();A._rehacer_paginas();A._aplicar_capa()
	def gei_seleccionados(A):return sorted(A.row()for A in A.lista_gei.selectedIndexes())
	def seleccionar_gei(A,indices):
		A._cargando=_B;A.lista_gei.clearSelection()
		for B in indices:
			if 0<=B<A.lista_gei.count():A.lista_gei.item(B).setSelected(_B)
		if indices:A.lista_gei.setCurrentRow(indices[-1],A.lista_gei.selectionModel().NoUpdate)
		A._cargando=_C;A._mostrar_gei()
	def _gei_actual(A):B=A.gei_seleccionados();C=B[-1]if B else A.lista_gei.currentRow();return A.geiser[C]if 0<=C<len(A.geiser)else _A
	def _mostrar_gei(A):
		B=A._gei_actual()
		if B is _A:return
		A._cargando=_B;A.sp_gei_r.setValue(B[_S]);A.sp_gei_h.setValue(B[_E]);A.sp_gei_v.setValue(B[_I]);A.sp_gei_x.setValue(B[_G][0]);A.sp_gei_y.setValue(B[_G][1]);A.sp_gei_z.setValue(B[_G][2]);C=B[_F];A.btn_gei_col.setStyleSheet(f"background: rgb({C[0]},{C[1]},{C[2]});");A._cargando=_C
	def _on_gei(A):
		if A._cargando:return
		A._mostrar_gei();A.gei_seleccion.emit(A.gei_seleccionados())
	def _emit_gei(A,*C):
		B=A._gei_actual()
		if A._cargando or B is _A:return
		A.gei_edited.emit({_e:A.geiser.index(B),_S:A.sp_gei_r.value(),_E:A.sp_gei_h.value(),_I:A.sp_gei_v.value(),_G:(A.sp_gei_x.value(),A.sp_gei_y.value(),A.sp_gei_z.value()),_F:B[_F]})
	def _pedir_color(A):
		B=A._gei_actual()
		if B is _A:return
		C=QColorDialog.getColor(QColor(*B[_F][:3]),A,_tr(_R))
		if not C.isValid():return
		A.gei_edited.emit({_e:A.geiser.index(B),_S:A.sp_gei_r.value(),_E:A.sp_gei_h.value(),_I:A.sp_gei_v.value(),_G:(A.sp_gei_x.value(),A.sp_gei_y.value(),A.sp_gei_z.value()),_F:(C.red(),C.green(),C.blue(),B[_F][3])})
	def _pedir_filtro(B):
		C=(B.salp or{}).get(_c)
		if C is _A:return
		A=QColorDialog.getColor(QColor(*C[:3]),B,_tr(_a))
		if A.isValid():B.filtro_changed.emit((A.red(),A.green(),A.blue(),C[3]))
	def _emit_salp(A,*B):
		if A._cargando or A.salp is _A:return
		A.salpicadura.emit({_D:_B,_E:A.sp_salp.value()})
	def load(A,info,img,editable=_B):
		E=img;D=editable;B=info;A._cargando=_B;A.info=B;C=bool(B and B.get(_D));A._vis={A.caja_mov:C,A.preview:C,A.btn_quitar:C,A.aviso:_B};A.btn_quitar.setEnabled(C and D)
		for H in(A.sp_vx,A.sp_vy,A.sp_vz,A.sp_tam,A.sp_num,A.sp_alt):H.setEnabled(C and D)
		G=bool(C and B.get(_J));F=bool(C and B.get(_T))
		for I in A.filas_mov:I.setVisible(C and not G and not F)
		A.fila_alt.setVisible(F);A.titulo_mov.setText(_tr('Agua')if F else _tr(_Z));A._vis[A.caja_mov]=C and not G;A.btn_add.setEnabled(D);A.presets.setEnabled(D)
		if B:A.sp_vx.setValue(B[_K][0]);A.sp_vy.setValue(B[_K][1]);A.sp_vz.setValue(B[_K][2]);A.sp_tam.setValue(B['size']);A.sp_num.setRange(0,max(A.tope_cantidad,int(B[_L])));A.sp_num.setValue(int(B[_L]));A.sp_alt.setValue(float(B.get(_E,.0)))
		A._amb_img=E if C else _A
		if C:A.preview.set_image(pil_to_pixmap(E)if E is not _A else _A,_b)
		A.btn_quitar.setEnabled(D)
		if not B:A.preview.set_image(_A,'sin partículas');A._estado_amb='';A.aviso.setText('')
		elif C and E is _A:A._estado_amb=_tr('Efecto activo pero sin textura');A.aviso.setText(_tr('Falta la textura: añádela en la pestaña Texturas'))
		elif C and B.get(_J):A._estado_amb='';A.aviso.setText('')
		elif C and B.get(_T):A._estado_amb='';A.aviso.setText('')
		elif C:A._estado_amb='';A.aviso.setText(''if B[_L]else _tr('Con cantidad 0 no se ve nada'))
		else:A._estado_amb='';A.aviso.setText('')
		A._cargando=_C
		if not C:A._on_variante()
		A._rehacer_paginas();A._aplicar_capa()
	def _emit(A,*C):
		if A._cargando or not A.info:return
		B={_D:_B,_K:(A.sp_vx.value(),A.sp_vy.value(),A.sp_vz.value()),'size':A.sp_tam.value(),_L:A.sp_num.value()}
		if A.info.get(_T):B[_E]=A.sp_alt.value()
		A.changed.emit(B)
