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
def _titulo(texto):lab=QLabel(texto);lab.setObjectName('h2');return lab
def _fila(etiqueta,widget,tip=''):
	B=widget;A=tip;C=QWidget();row=QHBoxLayout(C);row.setContentsMargins(0,0,0,0);lab=QLabel(etiqueta);lab.setStyleSheet(f"color: {DIM};")
	if A:lab.setToolTip(A);B.setToolTip(A)
	row.addWidget(lab);row.addWidget(B,1);return C
class ParticlesTab(QWidget):
	changed=pyqtSignal(dict);add_requested=pyqtSignal(str,int);remove_requested=pyqtSignal();salpicadura=pyqtSignal(dict);salp_remove=pyqtSignal();filtro_changed=pyqtSignal(tuple);gei_edited=pyqtSignal(dict);gei_remove=pyqtSignal();gei_seleccion=pyqtSignal(list);gei_add=pyqtSignal(int);gei_del=pyqtSignal(int);tor_changed=pyqtSignal(bool);tor_remove=pyqtSignal();lluvia_changed=pyqtSignal(int);lluvia_remove=pyqtSignal();capa_changed=pyqtSignal(int)
	def __init__(self,parent=_A):
		e='Velocidad';d='Altura a la que se produce la salpicadura';c='Altura del agua';b='Profundidad';a='Vertical';Z='Lateral';Y='panel';U='Apaga el efecto y borra su banco de texturas';T=1.;M='Eliminar efecto';L='dim';H='danger';super().__init__(parent);self._cargando=_C;self._presets=[];self.info=_A;self.salp=_A;self._salp_img=_A;self.geiser=[];self._gei_img=_A;self.tormenta=_A;self._tor_img=_A;self.lluvia=_A;self._llu_img=_A;self.fmt='TTT';self._paginas=[];self._vis={};self._estado_amb='';self._amb_img=_A;O=QHBoxLayout(self);O.setContentsMargins(0,8,0,0);O.setSpacing(8);self.split=QSplitter(Qt.Horizontal);P=QFrame();P.setObjectName(Y);Q=QVBoxLayout(P);Q.setContentsMargins(6,6,6,6);Q.setSpacing(6);self.view_home=Q;self.split.addWidget(P);N=QFrame();N.setObjectName(Y);V=QVBoxLayout(N);V.setContentsMargins(0,0,0,0);I=QScrollArea();I.setWidgetResizable(_B);I.setFrameShape(QFrame.NoFrame);I.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);W=QWidget();V.addWidget(I);I.setWidget(W);A=QVBoxLayout(W);A.setContentsMargins(10,10,10,10);A.setSpacing(6);self.capas=QTabBar();self.capas.setObjectName('sub');self.capas.setExpanding(_C);self.capas.setDrawBase(_B);self.capas.currentChanged.connect(self._on_capa);A.addWidget(self.capas);self.sin_efectos=QLabel(_tr('Este mapa no tiene partículas'));self.sin_efectos.setWordWrap(_B);self.sin_efectos.setObjectName(L);A.addWidget(self.sin_efectos);self.estado=QLabel('');self.estado.setWordWrap(_B);self.estado.setObjectName(L);A.addWidget(self.estado);self.preview=ScaledPreview();self.preview.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Fixed);self.preview.setMinimumSize(120,130);self.preview.setFixedHeight(130);A.addWidget(self.preview);self.btn_quitar=QPushButton(_tr(M));self.btn_quitar.setObjectName(H);self.btn_quitar.setToolTip(_tr('Apaga el efecto y borra su textura del mapa'));self.btn_quitar.clicked.connect(self.remove_requested.emit);self.caja_add=QWidget();D=QVBoxLayout(self.caja_add);D.setContentsMargins(0,0,0,0);D.setSpacing(6);self.preview_add=ScaledPreview();self.preview_add.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Fixed);self.preview_add.setMinimumSize(120,110);self.preview_add.setFixedHeight(110);D.addWidget(self.preview_add);self.presets=QListWidget();self.presets.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff);self.presets.currentRowChanged.connect(self._on_preset);self.presets.itemDoubleClicked.connect(lambda _it:self._add());D.addWidget(self.presets);self.variante=QComboBox();self.variante.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);self.variante.setMinimumContentsLength(1);self.variante.currentIndexChanged.connect(self._on_variante);self.fila_var=_fila(_tr(_Y),self.variante);self.lab_var=self.fila_var.layout().itemAt(0).widget();D.addWidget(self.fila_var);self.nota=QLabel('');self.nota.setWordWrap(_B);self.nota.setObjectName(L);D.addWidget(self.nota);self.btn_add=QPushButton(_tr('Añadir al mapa'));self.btn_add.setObjectName('primary');self.btn_add.clicked.connect(self._add);D.addWidget(self.btn_add);self.caja_mov=QWidget();E=QVBoxLayout(self.caja_mov);E.setContentsMargins(0,0,0,0);E.setSpacing(6);self.titulo_mov=_titulo(_tr(_Z));E.addWidget(self.titulo_mov);self.sp_vx=self._spin(.05,-5e1,5e1);self.sp_vy=self._spin(.05,-5e1,5e1);self.sp_vz=self._spin(.05,-5e1,5e1);self.filas_mov=[]
		for(etiqueta,J,R)in((_tr(Z),self.sp_vx,_tr('Hacia los lados; el signo cambia el sentido')),(_tr(a),self.sp_vy,_tr('Negativo cae, positivo sube')),(_tr(b),self.sp_vz,_tr('Hacia el fondo o hacia el frente'))):C=_fila(etiqueta,J,R);self.filas_mov.append(C);E.addWidget(C)
		self.sp_tam=self._spin(2.,T,5e2,1);C=_fila(_tr('Tamaño'),self.sp_tam,_tr('Tamaño de cada partícula'));self.filas_mov.append(C);E.addWidget(C);self.sp_num=QSpinBox();self.sp_num.setRange(0,255);self.tope_cantidad=255;self.sp_num.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);self.sp_num.valueChanged.connect(self._emit);C=_fila(_tr('Cantidad'),self.sp_num,_tr('Cuántas hay a la vez en el mapa'));self.filas_mov.append(C);E.addWidget(C);self.sp_alt=self._spin(1e1,-2e4,2e4,1);self.fila_alt=_fila(_tr(c),self.sp_alt,_tr(d));E.addWidget(self.fila_alt);A.addWidget(self.caja_mov);A.addWidget(self.btn_quitar);self.caja_salp=QWidget();F=QVBoxLayout(self.caja_salp);F.setContentsMargins(0,0,0,0);F.setSpacing(6);self.sp_salp=self._spin(1e1,-2e4,2e4,1);self.sp_salp.valueChanged.disconnect();self.sp_salp.valueChanged.connect(self._emit_salp);self.fila_salp=_fila(_tr(c),self.sp_salp,_tr(d));F.addWidget(self.fila_salp);self.btn_filtro=QPushButton('');self.btn_filtro.setFixedHeight(22);self.btn_filtro.clicked.connect(self._pedir_filtro);self.fila_filtro=_fila(_tr(_a),self.btn_filtro,_tr('Tiñe todo el escenario al estar sumergido'));F.addWidget(self.fila_filtro);self.aviso_salp=QLabel('');self.aviso_salp.setWordWrap(_B);self.aviso_salp.setStyleSheet(f"color: {GOLD};");self.aviso_salp.setVisible(_C);F.addWidget(self.aviso_salp);self.btn_quitar_salp=QPushButton(_tr(M));self.btn_quitar_salp.setObjectName(H);self.btn_quitar_salp.setToolTip(_tr(U));self.btn_quitar_salp.clicked.connect(self.salp_remove.emit);F.addWidget(self.btn_quitar_salp);self.caja_salp.setVisible(_C);A.addWidget(self.caja_salp);self.caja_gei=QWidget();B=QVBoxLayout(self.caja_gei);B.setContentsMargins(0,0,0,0);B.setSpacing(6);self.lista_gei=QListWidget();self.lista_gei.setFixedHeight(124);self.lista_gei.setSelectionMode(QAbstractItemView.ExtendedSelection);self.lista_gei.itemSelectionChanged.connect(self._on_gei);B.addWidget(self.lista_gei);self.sp_gei_r=self._spin(1e1,T,4e3,1);self.sp_gei_r.valueChanged.disconnect();self.sp_gei_r.valueChanged.connect(self._emit_gei);B.addWidget(_fila(_tr('Radio'),self.sp_gei_r,_tr('Ancho de la columna')));self.sp_gei_h=self._spin(5e1,T,2e4,1);self.sp_gei_h.valueChanged.disconnect();self.sp_gei_h.valueChanged.connect(self._emit_gei);B.addWidget(_fila(_tr('Altura'),self.sp_gei_h,_tr('Hasta dónde sube')));self.sp_gei_v=self._spin(.01,.0,5.,3);self.sp_gei_v.valueChanged.disconnect();self.sp_gei_v.valueChanged.connect(self._emit_gei);B.addWidget(_fila(_tr(e),self.sp_gei_v,_tr('Ritmo de la animación de la llama')));self.sp_gei_x=self._spin(1e1,-1e5,1e5,1);self.sp_gei_y=self._spin(1e1,-1e5,1e5,1);self.sp_gei_z=self._spin(1e1,-1e5,1e5,1)
		for(etiqueta,J,R)in((_tr(Z),self.sp_gei_x,_tr('Posición de lado')),(_tr(a),self.sp_gei_y,_tr('Posición en altura')),(_tr(b),self.sp_gei_z,_tr('Posición al fondo'))):J.valueChanged.disconnect();J.valueChanged.connect(self._emit_gei);B.addWidget(_fila(etiqueta,J,R))
		self.btn_gei_col=QPushButton(_tr(_R));self.btn_gei_col.clicked.connect(self._pedir_color);B.addWidget(self.btn_gei_col);X=QWidget();S=QHBoxLayout(X);S.setContentsMargins(0,0,0,0);self.btn_gei_col_add=QPushButton(_tr('Añadir columna'));self.btn_gei_col_add.clicked.connect(lambda:self.gei_add.emit(0));S.addWidget(self.btn_gei_col_add);self.btn_gei_bru_add=QPushButton(_tr('Añadir bruma'));self.btn_gei_bru_add.clicked.connect(lambda:self.gei_add.emit(1));S.addWidget(self.btn_gei_bru_add);B.addWidget(X);self.btn_gei_del=QPushButton(_tr('Quitar este emisor'));self.btn_gei_del.setObjectName(H);self.btn_gei_del.clicked.connect(lambda:self.gei_del.emit(self.geiser.index(self._gei_actual())if self._gei_actual()is not _A else-1));B.addWidget(self.btn_gei_del);self.btn_quitar_gei=QPushButton(_tr(M));self.btn_quitar_gei.setObjectName(H);self.btn_quitar_gei.setToolTip(_tr(U));self.btn_quitar_gei.clicked.connect(self.gei_remove.emit);B.addWidget(self.btn_quitar_gei);self.caja_gei.setVisible(_C);A.addWidget(self.caja_gei);self.caja_tor=QWidget();G=QVBoxLayout(self.caja_tor);G.setContentsMargins(0,0,0,0);G.setSpacing(6);self.lab_tor=QLabel(_tr('La lluvia cae sola mientras el efecto esté puesto'));self.lab_tor.setWordWrap(_B);self.lab_tor.setObjectName(L);G.addWidget(self.lab_tor);self.chk_rayos=QCheckBox(_tr('Rayos'));self.chk_rayos.setToolTip(_tr('Caen solos cada pocos segundos; al apagarlos queda solo la lluvia'));self.chk_rayos.toggled.connect(self._emit_tor);G.addWidget(self.chk_rayos);self.aviso_tor=QLabel('');self.aviso_tor.setWordWrap(_B);self.aviso_tor.setStyleSheet(f"color: {GOLD};");self.aviso_tor.setVisible(_C);G.addWidget(self.aviso_tor);self.btn_quitar_tor=QPushButton(_tr(M));self.btn_quitar_tor.setObjectName(H);self.btn_quitar_tor.setToolTip(_tr(U));self.btn_quitar_tor.clicked.connect(self.tor_remove.emit);G.addWidget(self.btn_quitar_tor);self.caja_tor.setVisible(_C);A.addWidget(self.caja_tor);self.caja_llu=QWidget();K=QVBoxLayout(self.caja_llu);K.setContentsMargins(0,0,0,0);K.setSpacing(6);self.lab_llu=QLabel(_tr('Son planos con textura animada dentro del mapa'));self.lab_llu.setWordWrap(_B);self.lab_llu.setObjectName(L);K.addWidget(self.lab_llu);self.des_llu=Deslizador(1,127);self.des_llu.changed.connect(self._emit_lluvia);K.addWidget(_fila(_tr(e),self.des_llu,_tr('Lo rápido que cae')));self.btn_quitar_llu=QPushButton(_tr(M));self.btn_quitar_llu.setObjectName(H);self.btn_quitar_llu.setToolTip(_tr('Borra los planos de lluvia del mapa'));self.btn_quitar_llu.clicked.connect(self.lluvia_remove.emit);K.addWidget(self.btn_quitar_llu);self.caja_llu.setVisible(_C);A.addWidget(self.caja_llu);self.aviso=QLabel('');self.aviso.setWordWrap(_B);self.aviso.setStyleSheet(f"color: {GOLD};");A.addWidget(self.aviso);A.addSpacing(28);self.sec_add=Section(_tr('Añadir un efecto'));self.sec_add.add(self.caja_add);A.addWidget(self.sec_add);A.addStretch(1);N.setMinimumWidth(330);self.split.addWidget(N);self.split.setStretchFactor(0,1);self.split.setStretchFactor(1,0);self.split.setSizes([940,330]);O.addWidget(self.split)
	def _spin(self,paso,lo,hi,dec=3):A=QDoubleSpinBox();A.setDecimals(dec);A.setRange(lo,hi);A.setSingleStep(paso);A.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.valueChanged.connect(self._emit);return A
	def set_limites(self,tope):self.tope_cantidad=int(tope);self.sp_num.setRange(0,self.tope_cantidad)
	def take_view(self,widget):A=widget;self.view_home.insertWidget(0,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def load_presets(self,entradas):self._todos=list(entradas);self._refrescar_presets()
	def _refrescar_presets(self):
		E=bool(self.info and self.info.get(_D));F=bool(self.salp and self.salp.get(_D));G=bool(self.geiser);B=[]
		for A in getattr(self,'_todos',[]):
			C=A[_H]
			if C==_Q:
				if F or G or self.fmt!='BT3'and E:continue
			elif C==_V:
				if G or F:continue
			elif C==_W:
				if self.tormenta and self.tormenta.get(_D):continue
			elif C==_X:
				if self.lluvia and self.lluvia.get(_D):continue
			elif E:continue
			B.append(A)
		if B==self._presets:return
		self._presets=B;H=self.presets.currentRow();self.presets.blockSignals(_B);self.presets.clear()
		for A in B:
			it=QListWidgetItem(_tr(A[_H]));D=A.get('imgs')or[]
			if D and D[0]is not _A:it.setIcon(QIcon(pil_to_pixmap(D[0],48)))
			self.presets.addItem(it)
		self.presets.blockSignals(_C);self.presets.setVisible(bool(self.presets.count()))
		if self.presets.count():I=sum(self.presets.sizeHintForRow(i)for i in range(self.presets.count()));self.presets.setFixedHeight(I+2*self.presets.frameWidth()+4);self.presets.setCurrentRow(min(max(H,0),self.presets.count()-1));self._on_preset(self.presets.currentRow())
		self.preview_add.setVisible(bool(self.presets.count()));self.btn_add.setVisible(bool(self.presets.count()))
	def _preset_img(self):
		B=self.presets.currentRow()
		if not 0<=B<len(self._presets):return
		A=self._presets[B].get('imgs')or[]
		if not A:return
		i=max(0,self.variante.currentIndex());return A[i]if i<len(A)else A[0]
	def _on_preset(self,fila):
		C='nota';B='variantes';self._cargando=_B;self.variante.clear()
		if 0<=fila<len(self._presets):
			A=self._presets[fila]
			for D in A[B]:self.variante.addItem(_tr(D))
			self.fila_var.setVisible(len(A[B])>1);self.lab_var.setText(_tr(_R)if A[_H]==_Q else _tr(_Y));self.nota.setText(_tr(A.get(C,'')));self.nota.setVisible(bool(A.get(C)))
		else:self.fila_var.setVisible(_C);self.nota.setText('');self.nota.setVisible(_C)
		self._cargando=_C;self._on_variante()
	def _on_variante(self,*B):A=self._preset_img();self.preview_add.set_image(pil_to_pixmap(A)if A is not _A else _A,'elige un efecto')
	def _add(self):
		A=self.presets.currentRow()
		if 0<=A<len(self._presets):self.add_requested.emit(self._presets[A][_H],max(0,self.variante.currentIndex()))
	def set_formato(self,fmt):self.fmt=fmt
	def _on_capa(self,_fila):
		if self._cargando:return
		self._aplicar_capa();self.capa_changed.emit(max(0,self.capas.currentIndex()))
	def _pagina(self):
		A=self.capas.currentIndex()
		if 0<=A<len(self._paginas):return self._paginas[A]
		return self._paginas[0]if self._paginas else _A
	def _rehacer_paginas(self):
		A=self._pagina();self._paginas=[]
		if self.info and self.info.get(_D):self._paginas.append(_U)
		if self.lluvia and self.lluvia.get(_D):self._paginas.append(_P)
		if self.salp and self.salp.get(_D):self._paginas.append(_M)
		if self.geiser:self._paginas.append(_N)
		if self.tormenta and self.tormenta.get(_D):self._paginas.append(_O)
		self.capas.blockSignals(_B)
		while self.capas.count():self.capas.removeTab(0)
		for clave in self._paginas:self.capas.addTab(_tr(ETIQUETAS[clave]))
		if self._paginas:self.capas.setCurrentIndex(self._paginas.index(A)if A in self._paginas else 0)
		self.capas.blockSignals(_C);self.capas.setVisible(bool(self._paginas));self.sin_efectos.setVisible(not self._paginas)
	def _aplicar_capa(self):
		A=self._pagina();C=A==_M;D=A==_N;E=A==_O;F=A==_P;B=C or D or E or F;self.caja_salp.setVisible(C);self.caja_gei.setVisible(D);self.caja_tor.setVisible(E);self.caja_llu.setVisible(F);G=self._salp_img if C else self._gei_img if D else self._tor_img if E else self._llu_img if F else _A
		if B:self.preview.set_image(pil_to_pixmap(G)if G is not _A else _A,'sin texturas del efecto')
		elif self._amb_img is not _A:self.preview.set_image(pil_to_pixmap(self._amb_img),_b)
		for(w,v)in self._vis.items():w.setVisible(v and not B)
		self.preview.setVisible(B or self._vis.get(self.preview,_C));self.estado.setText(''if B else self._estado_amb);self._refrescar_presets();self.sec_add.setVisible(bool(self._presets)and self.info is not _A)
	def load_salpicadura(self,salp,editable=_B,img=_A):
		A=salp;self._cargando=_B;self.salp=A;self._salp_img=img
		if A is not _A:
			self.sp_salp.setValue(float(A.get(_E,.0)));self.sp_salp.setEnabled(editable);B=A.get(_c);self.fila_filtro.setVisible(B is not _A)
			if B is not _A:self.btn_filtro.setStyleSheet(f"background: rgb({B[0]},{B[1]},{B[2]});");self.btn_filtro.setEnabled(editable)
			self.btn_quitar_salp.setEnabled(editable);C=A.get(_d,0)!=RANURAS_SALPICADURA;self.aviso_salp.setText(_tr('Sin las {0} texturas del efecto solo suena, no se ve.').format(RANURAS_SALPICADURA)if C else'');self.aviso_salp.setVisible(C)
		self._cargando=_C;self._rehacer_paginas();self._aplicar_capa()
	def load_lluvia(self,info,editable=_B,img=_A):
		self._cargando=_B;self.lluvia=info;self._llu_img=img
		if info is not _A and info.get(_D):self.des_llu.setValue(int(info.get(_I,26)));self.des_llu.setEnabled(editable);self.btn_quitar_llu.setEnabled(editable)
		self._cargando=_C;self._rehacer_paginas();self._aplicar_capa()
	def _emit_lluvia(self,*A):
		if self._cargando or not self.lluvia:return
		self.lluvia_changed.emit(int(self.des_llu.value()))
	def load_tormenta(self,info,editable=_B,img=_A):
		self._cargando=_B;self.tormenta=info;self._tor_img=img
		if info is not _A:self.chk_rayos.setChecked(bool(info.get(_J)));self.chk_rayos.setEnabled(editable);self.btn_quitar_tor.setEnabled(editable);A=info.get(_d,0)!=RANURAS_TORMENTA and info.get(_J);self.aviso_tor.setText(_tr('Faltan texturas: los rayos salen como cuadros blancos')if A else'');self.aviso_tor.setVisible(A)
		self._cargando=_C;self._rehacer_paginas();self._aplicar_capa()
	def _emit_tor(self,*A):
		if self._cargando or not self.tormenta:return
		self.tor_changed.emit(self.chk_rayos.isChecked())
	def load_geiser(self,emisores,editable=_B,img=_A):
		self._cargando=_B;self.geiser=list(emisores or[]);self._gei_img=img;A=self.gei_seleccionados()or[self.lista_gei.currentRow()];self.lista_gei.clear()
		for(i,g)in enumerate(self.geiser):self.lista_gei.addItem(QListWidgetItem(_tr('{0} {1}').format(_tr(g['tipo']),g['orden']+1)))
		B=[i for i in A if 0<=i<len(self.geiser)]
		for i in B or([0]if self.geiser else[]):self.lista_gei.item(i).setSelected(_B)
		for w in(self.sp_gei_r,self.sp_gei_h,self.sp_gei_v,self.sp_gei_x,self.sp_gei_y,self.sp_gei_z,self.btn_gei_col,self.btn_quitar_gei,self.btn_gei_col_add,self.btn_gei_bru_add):w.setEnabled(editable)
		self.btn_gei_del.setEnabled(editable and len(self.geiser)>1);self._cargando=_C;self._mostrar_gei();self._rehacer_paginas();self._aplicar_capa()
	def gei_seleccionados(self):return sorted(i.row()for i in self.lista_gei.selectedIndexes())
	def seleccionar_gei(self,indices):
		self._cargando=_B;self.lista_gei.clearSelection()
		for i in indices:
			if 0<=i<self.lista_gei.count():self.lista_gei.item(i).setSelected(_B)
		if indices:self.lista_gei.setCurrentRow(indices[-1],self.lista_gei.selectionModel().NoUpdate)
		self._cargando=_C;self._mostrar_gei()
	def _gei_actual(self):A=self.gei_seleccionados();i=A[-1]if A else self.lista_gei.currentRow();return self.geiser[i]if 0<=i<len(self.geiser)else _A
	def _mostrar_gei(self):
		g=self._gei_actual()
		if g is _A:return
		self._cargando=_B;self.sp_gei_r.setValue(g[_S]);self.sp_gei_h.setValue(g[_E]);self.sp_gei_v.setValue(g[_I]);self.sp_gei_x.setValue(g[_G][0]);self.sp_gei_y.setValue(g[_G][1]);self.sp_gei_z.setValue(g[_G][2]);A=g[_F];self.btn_gei_col.setStyleSheet(f"background: rgb({A[0]},{A[1]},{A[2]});");self._cargando=_C
	def _on_gei(self):
		if self._cargando:return
		self._mostrar_gei();self.gei_seleccion.emit(self.gei_seleccionados())
	def _emit_gei(self,*A):
		g=self._gei_actual()
		if self._cargando or g is _A:return
		self.gei_edited.emit({_e:self.geiser.index(g),_S:self.sp_gei_r.value(),_E:self.sp_gei_h.value(),_I:self.sp_gei_v.value(),_G:(self.sp_gei_x.value(),self.sp_gei_y.value(),self.sp_gei_z.value()),_F:g[_F]})
	def _pedir_color(self):
		g=self._gei_actual()
		if g is _A:return
		A=QColorDialog.getColor(QColor(*g[_F][:3]),self,_tr(_R))
		if not A.isValid():return
		self.gei_edited.emit({_e:self.geiser.index(g),_S:self.sp_gei_r.value(),_E:self.sp_gei_h.value(),_I:self.sp_gei_v.value(),_G:(self.sp_gei_x.value(),self.sp_gei_y.value(),self.sp_gei_z.value()),_F:(A.red(),A.green(),A.blue(),g[_F][3])})
	def _pedir_filtro(self):
		B=(self.salp or{}).get(_c)
		if B is _A:return
		A=QColorDialog.getColor(QColor(*B[:3]),self,_tr(_a))
		if A.isValid():self.filtro_changed.emit((A.red(),A.green(),A.blue(),B[3]))
	def _emit_salp(self,*A):
		if self._cargando or self.salp is _A:return
		self.salpicadura.emit({_D:_B,_E:self.sp_salp.value()})
	def load(self,info,img,editable=_B):
		B=img;self._cargando=_B;self.info=info;A=bool(info and info.get(_D));self._vis={self.caja_mov:A,self.preview:A,self.btn_quitar:A,self.aviso:_B};self.btn_quitar.setEnabled(A and editable)
		for w in(self.sp_vx,self.sp_vy,self.sp_vz,self.sp_tam,self.sp_num,self.sp_alt):w.setEnabled(A and editable)
		D=bool(A and info.get(_J));C=bool(A and info.get(_T))
		for E in self.filas_mov:E.setVisible(A and not D and not C)
		self.fila_alt.setVisible(C);self.titulo_mov.setText(_tr('Agua')if C else _tr(_Z));self._vis[self.caja_mov]=A and not D;self.btn_add.setEnabled(editable);self.presets.setEnabled(editable)
		if info:self.sp_vx.setValue(info[_K][0]);self.sp_vy.setValue(info[_K][1]);self.sp_vz.setValue(info[_K][2]);self.sp_tam.setValue(info['size']);self.sp_num.setRange(0,max(self.tope_cantidad,int(info[_L])));self.sp_num.setValue(int(info[_L]));self.sp_alt.setValue(float(info.get(_E,.0)))
		self._amb_img=B if A else _A
		if A:self.preview.set_image(pil_to_pixmap(B)if B is not _A else _A,_b)
		self.btn_quitar.setEnabled(editable)
		if not info:self.preview.set_image(_A,'sin partículas');self._estado_amb='';self.aviso.setText('')
		elif A and B is _A:self._estado_amb=_tr('Efecto activo pero sin textura');self.aviso.setText(_tr('Falta la textura: añádela en la pestaña Texturas'))
		elif A and info.get(_J):self._estado_amb='';self.aviso.setText('')
		elif A and info.get(_T):self._estado_amb='';self.aviso.setText('')
		elif A:self._estado_amb='';self.aviso.setText(''if info[_L]else _tr('Con cantidad 0 no se ve nada'))
		else:self._estado_amb='';self.aviso.setText('')
		self._cargando=_C
		if not A:self._on_variante()
		self._rehacer_paginas();self._aplicar_capa()
	def _emit(self,*B):
		if self._cargando or not self.info:return
		A={_D:_B,_K:(self.sp_vx.value(),self.sp_vy.value(),self.sp_vz.value()),'size':self.sp_tam.value(),_L:self.sp_num.value()}
		if self.info.get(_T):A[_E]=self.sp_alt.value()
		self.changed.emit(A)
