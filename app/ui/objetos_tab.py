_H='{0} de {1}'
_G='sin imagen'
_F='Posición'
_E='objeto'
_D='dim'
_C=None
_B=True
_A=False
from PyQt5.QtCore import Qt,QSize,pyqtSignal
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,QSplitter,QScrollArea,QSizePolicy,QListWidget,QListWidgetItem,QDoubleSpinBox,QPushButton,QSlider,QShortcut,QMenu
from PyQt5.QtGui import QKeySequence,QCursor
from.timeline import Timeline
from.widgets import Section,ScaledPreview,pil_to_pixmap
from.theme import GOLD
from..core.idioma import t as _tr
ANCHO_PANEL=345
LIMITE=3e4
def _fila(etiqueta,widget,tip=''):
	B=widget;A=tip;row=QHBoxLayout();row.setContentsMargins(0,0,0,0);lab=QLabel(etiqueta);lab.setObjectName(_D)
	if A:lab.setToolTip(A);B.setToolTip(A)
	row.addWidget(lab);row.addWidget(B,1);return row
class ObjetosTab(QWidget):
	seleccion=pyqtSignal(int);pose_toggle=pyqtSignal();clave=pyqtSignal(bool,bool);linea_editada=pyqtSignal();simplificar=pyqtSignal();duracion=pyqtSignal(int);edited=pyqtSignal(int,object,float);play_toggled=pyqtSignal(bool);frame_changed=pyqtSignal(float);add_requested=pyqtSignal(object);import_requested=pyqtSignal();dup_requested=pyqtSignal(int);del_requested=pyqtSignal(int);export_requested=pyqtSignal(int)
	def __init__(self,parent=_C):
		W='primary';G='panel';super().__init__(parent);self._cargando=_A;self.instancias=[];self._editable=_B;L=QHBoxLayout(self);L.setContentsMargins(0,8,0,0);L.setSpacing(8);self.split=QSplitter(Qt.Horizontal);M=QFrame();M.setObjectName(G);H=QVBoxLayout(M);H.setContentsMargins(6,6,6,6);H.setSpacing(6);N=QFrame();N.setObjectName(G);B=QHBoxLayout(N);B.setContentsMargins(10,8,10,8);self.btn_mode=QPushButton(_tr('Entrar en modo pose'));self.btn_mode.setObjectName(W);self.btn_mode.setToolTip(_tr('También con la tecla Tab'));self.btn_mode.clicked.connect(self.pose_toggle.emit);B.addWidget(self.btn_mode);self.mode_label=QLabel('');self.mode_label.setObjectName('h2');B.addWidget(self.mode_label);B.addStretch(1);I=QLabel(_tr('Fotogramas'));I.setObjectName(_D);I.setVisible(_A);self.lab_dur=I;B.addWidget(I);self.spin_dur=QDoubleSpinBox();self.spin_dur.setRange(2,6000);self.spin_dur.setDecimals(0);self.spin_dur.setFixedWidth(90);self.spin_dur.setToolTip(_tr('Largo del ciclo; las claves se reparten igual'));self.spin_dur.setVisible(_A);self.spin_dur.editingFinished.connect(self._emitir_duracion);B.addWidget(self.spin_dur);self.btn_simple=QPushButton(_tr('Simplificar'));self.btn_simple.setToolTip(_tr('Quita las claves que la animación ya reproduce sola'));self.btn_simple.clicked.connect(self.simplificar.emit);self.btn_simple.setVisible(_A);B.addWidget(self.btn_simple);H.addWidget(N);self.view_home=H;self.split.addWidget(M);J=QFrame();J.setObjectName(G);P=QVBoxLayout(J);P.setContentsMargins(0,0,0,0);D=QScrollArea();D.setWidgetResizable(_B);D.setFrameShape(QFrame.NoFrame);D.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);Q=QWidget();A=QVBoxLayout(Q);A.setContentsMargins(10,10,10,10);A.setSpacing(6);D.setWidget(Q);P.addWidget(D);R=QLabel(_tr('Objetos animados'));R.setObjectName('h2');A.addWidget(R);self.preview=ScaledPreview();self.preview.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);self.preview.setFixedHeight(150);A.addWidget(self.preview);self.sec_lista=Section(_tr('En el mapa'));self.lista=QListWidget();self.lista.setIconSize(QSize(44,44));self.lista.currentRowChanged.connect(self._on_fila);self.sec_lista.add(self.lista);self.vacio=QLabel(_tr('Este mapa no tiene objetos animados'));self.vacio.setWordWrap(_B);self.vacio.setObjectName(_D);self.sec_lista.add(self.vacio);self.btn_imp=QPushButton(_tr('Importar'));self.btn_imp.setToolTip(_tr('Trae un objeto guardado en un archivo'));self.btn_imp.clicked.connect(self.import_requested.emit);self.sec_lista.add(self.btn_imp);self.lista.setContextMenuPolicy(Qt.CustomContextMenu);self.lista.customContextMenuRequested.connect(self._menu)
		for(X,Y)in((QKeySequence(Qt.Key_Delete),lambda:self.del_requested.emit(self.lista.currentRow())),(QKeySequence('Shift+D'),lambda:self.dup_requested.emit(self.lista.currentRow()))):S=QShortcut(X,self.lista);S.setContext(Qt.WidgetWithChildrenShortcut);S.activated.connect(Y)
		A.addWidget(self.sec_lista);self.sec_pos=Section(_tr(_F),expanded=_A);self.spins=[]
		for Z in('X','Y','Z'):C=QDoubleSpinBox();C.setRange(-LIMITE,LIMITE);C.setDecimals(1);C.setSingleStep(5.);C.valueChanged.connect(self._emit);self.spins.append(C);self.sec_pos.add_layout(_fila(Z,C))
		self.giro=QDoubleSpinBox();self.giro.setRange(-36e1,36e1);self.giro.setDecimals(1);self.giro.setSingleStep(5.);self.giro.setSuffix('°');self.giro.valueChanged.connect(self._emit);self.sec_pos.add_layout(_fila(_tr('Giro'),self.giro,_tr('Vuelta sobre sí mismo, en grados')));A.addWidget(self.sec_pos);self.sec_add=Section(_tr('Añadir'));self.preview_add=ScaledPreview();self.preview_add.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Fixed);self.preview_add.setFixedHeight(110);self.sec_add.add(self.preview_add);self.presets=QListWidget();self.presets.setIconSize(QSize(44,44));self.presets.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff);self.presets.currentRowChanged.connect(self._mostrar_preset);self.presets.itemDoubleClicked.connect(lambda _it:self._add());self.sec_add.add(self.presets);self.btn_add=QPushButton(_tr('Añadir al mapa'));self.btn_add.setObjectName(W);self.btn_add.clicked.connect(self._add);self.sec_add.add(self.btn_add);A.addWidget(self.sec_add);A.addStretch(1);self._catalogo=[];J.setMinimumWidth(ANCHO_PANEL);self.split.addWidget(J);self.split.setStretchFactor(0,1);self.split.setStretchFactor(1,0);self.split.setSizes([940,ANCHO_PANEL]);self.barra_baja=QFrame();self.barra_baja.setObjectName(G);O=QHBoxLayout(self.barra_baja);O.setContentsMargins(10,6,10,6);O.setSpacing(8);K=O;self.btn_play=QPushButton('⏸');self.btn_play.setFixedSize(40,26);self.btn_play.setToolTip(_tr('Reproducir o pausar'));self.btn_play.clicked.connect(self._on_play);self.btn_inicio=QPushButton(_tr('Al inicio'));self.btn_inicio.setFixedWidth(96);self.btn_inicio.setToolTip(_tr('Vuelve al punto de partida del recorrido'));self.btn_inicio.clicked.connect(self._al_inicio);self.lab_frame=QLabel('0');self.lab_frame.setObjectName(_D);self.lab_frame.setFixedWidth(120);self.lab_frame.setAlignment(Qt.AlignRight|Qt.AlignVCenter);K.addWidget(self.btn_play);K.addWidget(self.btn_inicio);self.barra=QSlider(Qt.Horizontal);self.barra.setRange(0,1);self.barra.sliderPressed.connect(lambda:self._pausar(_B));self.barra.valueChanged.connect(self._on_barra);K.addWidget(self.barra,1);K.addWidget(self.lab_frame);self.linea=Timeline();self.linea.etiquetas='Posición X','Posición Y','Posición Z','Giro X','Giro Y','Giro Z';self.linea.setVisible(_A);self.linea.frame_changed.connect(self._on_linea);self.linea.edited.connect(self.linea_editada.emit);self._en_marcha=_B;self._duracion=1;self.vertical=QSplitter(Qt.Vertical);T=QWidget();U=QVBoxLayout(T);U.setContentsMargins(0,0,0,0);U.addWidget(self.split);self.vertical.addWidget(T);E=QFrame();E.setObjectName(G);V=QVBoxLayout(E);V.setContentsMargins(8,6,8,6);V.addWidget(self.linea);self.vertical.addWidget(E);self.vertical.setStretchFactor(0,1);self.vertical.setStretchFactor(1,0);self.vertical.setCollapsible(0,_A);self.vertical.setSizes([600,90]);self.linea.expand_changed.connect(self._on_expand);self.caja_linea=E;E.setVisible(_A);F=QVBoxLayout();F.setContentsMargins(0,0,0,0);F.setSpacing(6);F.addWidget(self.vertical,1);F.addWidget(self.barra_baja);L.addLayout(F)
	def take_view(self,widget):A=widget;self.view_home.insertWidget(1,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def set_catalogo(self,presets,editable=_B,mapa=0):
		self._catalogo=[(p['archivo'],p['nombre'],p.get('img'),sum(len(x)for x in p['piezas']))for p in presets];self._peso_mapa=mapa;B=self.presets.currentRow();self.presets.blockSignals(_B);self.presets.clear()
		for(E,C,A,F)in self._catalogo:
			it=QListWidgetItem(_tr(C))
			if A is not _C:it.setIcon(QIcon(pil_to_pixmap(A,48)))
			self.presets.addItem(it)
		self.presets.blockSignals(_A)
		if self.presets.count():D=sum(self.presets.sizeHintForRow(i)for i in range(self.presets.count()));self.presets.setFixedHeight(D+2*self.presets.frameWidth()+4);self.presets.setCurrentRow(min(max(B,0),self.presets.count()-1))
		self._mostrar_preset(self.presets.currentRow());self.btn_add.setEnabled(editable and bool(self._catalogo));self.btn_imp.setEnabled(editable)
	def load(self,instancias,imagenes,editable=_B):
		B=imagenes;self._cargando=_B;self._editable=editable;self._imagenes=B or{};self.instancias=list(instancias or[]);C=self.lista.currentRow();self.lista.clear()
		for(i,inst)in enumerate(self.instancias):
			it=QListWidgetItem(_tr('Objeto {0} · sitio {1}').format(inst[_E]+1,inst['sitio']+1));D=B.get(inst[_E])if B else _C
			if D is not _C:it.setIcon(QIcon(pil_to_pixmap(D,28)))
			self.lista.addItem(it)
		A=bool(self.instancias)
		if A:E=sum(self.lista.sizeHintForRow(i)for i in range(self.lista.count()));self.lista.setFixedHeight(E+2*self.lista.frameWidth()+4)
		self.vacio.setVisible(not A);self.lista.setVisible(A);self.sec_pos.setVisible(A);self.barra_baja.setVisible(A and not self.linea.isVisible());self.btn_mode.setEnabled(A and self.lista.currentRow()>=0);self._editable=editable
		for w in self.spins+[self.giro]:w.setEnabled(editable)
		self._cargando=_A
		if A and 0<=C<len(self.instancias):self.lista.setCurrentRow(C)
		else:self.lista.setCurrentRow(-1)
		self._on_fila(self.lista.currentRow())
	def seleccionar(self,indice):
		A=indice
		if 0<=A<self.lista.count():self.lista.setCurrentRow(A)
	def _menu(self,punto):
		B=punto;A=self.lista.indexAt(B).row()
		if A<0 or not self._editable:return
		self.lista.setCurrentRow(A);C=QMenu(self);D=(_tr('Duplicar'),self.dup_requested),(_tr('Exportar'),self.export_requested),(_tr('Eliminar'),self.del_requested)
		for(E,F)in D:G=C.addAction(E);G.triggered.connect(lambda _c,s=F,f=A:s.emit(f))
		C.exec_(self.lista.viewport().mapToGlobal(B))
	def _mostrar_preset(self,fila):
		A=_C
		if 0<=fila<len(self._catalogo):A=self._catalogo[fila][2]
		self.preview_add.set_image(pil_to_pixmap(A)if A is not _C else _C,_tr(_G))
	def _add(self):
		A=self.presets.currentRow()
		if 0<=A<len(self._catalogo):self.add_requested.emit(self._catalogo[A][0])
	def _on_fila(self,fila):
		A=fila
		if not 0<=A<len(self.instancias):self.preview.setVisible(_A);return
		self.preview.setVisible(_B)
		if self._cargando:return
		inst=self.instancias[A];self._cargando=_B
		for(C,v)in zip(self.spins,inst['pos']):C.setValue(float(v))
		self.giro.setValue(float(inst.get('giro',.0)));B=getattr(self,'_imagenes',{}).get(inst[_E]);self.preview.set_image(pil_to_pixmap(B)if B is not _C else _C,_tr(_G));self._duracion=max(1,int(inst.get('duracion',1)));self.btn_mode.setEnabled(_B);self.barra.setRange(0,self._duracion-1);self._cargando=_A;self.seleccion.emit(A)
	def _on_expand(self):A=self.linea.sizeHint().height()+16;self.vertical.setSizes([max(200,self.vertical.height()-A),A])
	def set_pose(self,activo,hueso=-1,canal=_C):
		C=hueso;B=canal;A=activo;A=bool(A);self.caja_linea.setVisible(A);self.linea.setVisible(A);self.barra_baja.setVisible(not A and bool(self.instancias));self.btn_mode.setVisible(not A);self.btn_simple.setVisible(A);self.lab_dur.setVisible(A);self.spin_dur.setVisible(A)
		if A and B is not _C:self._cargando=_B;self.spin_dur.setValue(int(B.frame_end)+1);self._cargando=_A
		if A:self.linea.set_camera(B);self.mode_label.setText(_tr('MODO POSE · {0}').format(_tr('Hueso {0}').format(C+1)if C>=0 else''));self.mode_label.setStyleSheet(f"color: {GOLD}; font-weight: 700;")
		else:self.mode_label.setText('')
		self.btn_mode.setEnabled(self.lista.currentRow()>=0)
		for w in(self.sec_lista,self.sec_pos,self.sec_add):w.setEnabled(not A)
		if A:self.vertical.setSizes([max(200,self.vertical.height()-106),106])
	def _emitir_duracion(self):
		if not self._cargando:self.duracion.emit(int(self.spin_dur.value()))
	def menu_clave(self):
		A=QMenu(self)
		for(B,t,g)in((_tr(_F),_B,_A),(_tr('Giro'),_A,_B),(_tr('Posición y giro'),_B,_B)):C=A.addAction(B);C.triggered.connect(lambda _c,a=t,b=g:self.clave.emit(a,b))
		A.exec_(QCursor.pos())
	def _on_linea(self,frame):A=frame;self.play_toggled.emit(_A);self.frame_changed.emit(float(A));self._cargando=_B;self.barra.setValue(min(int(A),self.barra.maximum()));self._cargando=_A
	def set_frame(self,frame):
		A=frame
		if self.linea.isVisible():self.linea.frame=int(A);self.linea.update()
		if self.barra.isSliderDown():return
		self._cargando=_B;self.barra.setValue(int(A)%max(1,self._duracion));self.lab_frame.setText(_tr(_H).format(int(A)%self._duracion+1,self._duracion));self._cargando=_A
	def set_play(self,on):self._en_marcha=bool(on);self.btn_play.setText('⏸'if on else'▶')
	def _on_play(self):self.play_toggled.emit(not self._en_marcha)
	def _pausar(self,si):
		if si and self._en_marcha:self.play_toggled.emit(_A)
	def _al_inicio(self):self.play_toggled.emit(_A);self.barra.setValue(0);self.frame_changed.emit(.0)
	def _on_barra(self,valor):
		A=valor
		if self._cargando:return
		self.lab_frame.setText(_tr(_H).format(A+1,self._duracion));self.frame_changed.emit(float(A))
	def _emit(self,*B):
		if self._cargando:return
		A=self.lista.currentRow()
		if not 0<=A<len(self.instancias):return
		self.edited.emit(A,tuple(A.value()for A in self.spins),float(self.giro.value()))
