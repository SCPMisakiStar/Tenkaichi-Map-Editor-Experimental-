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
	D=widget;B=tip;A=QHBoxLayout();A.setContentsMargins(0,0,0,0);C=QLabel(etiqueta);C.setObjectName(_D)
	if B:C.setToolTip(B);D.setToolTip(B)
	A.addWidget(C);A.addWidget(D,1);return A
class ObjetosTab(QWidget):
	seleccion=pyqtSignal(int);pose_toggle=pyqtSignal();clave=pyqtSignal(bool,bool);linea_editada=pyqtSignal();simplificar=pyqtSignal();duracion=pyqtSignal(int);edited=pyqtSignal(int,object,float);play_toggled=pyqtSignal(bool);frame_changed=pyqtSignal(float);add_requested=pyqtSignal(object);import_requested=pyqtSignal();dup_requested=pyqtSignal(int);del_requested=pyqtSignal(int);export_requested=pyqtSignal(int)
	def __init__(A,parent=_C):
		X='primary';H='panel';super().__init__(parent);A._cargando=_A;A.instancias=[];A._editable=_B;M=QHBoxLayout(A);M.setContentsMargins(0,8,0,0);M.setSpacing(8);A.split=QSplitter(Qt.Horizontal);N=QFrame();N.setObjectName(H);I=QVBoxLayout(N);I.setContentsMargins(6,6,6,6);I.setSpacing(6);O=QFrame();O.setObjectName(H);C=QHBoxLayout(O);C.setContentsMargins(10,8,10,8);A.btn_mode=QPushButton(_tr('Entrar en modo pose'));A.btn_mode.setObjectName(X);A.btn_mode.setToolTip(_tr('También con la tecla Tab'));A.btn_mode.clicked.connect(A.pose_toggle.emit);C.addWidget(A.btn_mode);A.mode_label=QLabel('');A.mode_label.setObjectName('h2');C.addWidget(A.mode_label);C.addStretch(1);J=QLabel(_tr('Fotogramas'));J.setObjectName(_D);J.setVisible(_A);A.lab_dur=J;C.addWidget(J);A.spin_dur=QDoubleSpinBox();A.spin_dur.setRange(2,6000);A.spin_dur.setDecimals(0);A.spin_dur.setFixedWidth(90);A.spin_dur.setToolTip(_tr('Largo del ciclo; las claves se reparten igual'));A.spin_dur.setVisible(_A);A.spin_dur.editingFinished.connect(A._emitir_duracion);C.addWidget(A.spin_dur);A.btn_simple=QPushButton(_tr('Simplificar'));A.btn_simple.setToolTip(_tr('Quita las claves que la animación ya reproduce sola'));A.btn_simple.clicked.connect(A.simplificar.emit);A.btn_simple.setVisible(_A);C.addWidget(A.btn_simple);I.addWidget(O);A.view_home=I;A.split.addWidget(N);K=QFrame();K.setObjectName(H);Q=QVBoxLayout(K);Q.setContentsMargins(0,0,0,0);E=QScrollArea();E.setWidgetResizable(_B);E.setFrameShape(QFrame.NoFrame);E.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);R=QWidget();B=QVBoxLayout(R);B.setContentsMargins(10,10,10,10);B.setSpacing(6);E.setWidget(R);Q.addWidget(E);S=QLabel(_tr('Objetos animados'));S.setObjectName('h2');B.addWidget(S);A.preview=ScaledPreview();A.preview.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.preview.setFixedHeight(150);B.addWidget(A.preview);A.sec_lista=Section(_tr('En el mapa'));A.lista=QListWidget();A.lista.setIconSize(QSize(44,44));A.lista.currentRowChanged.connect(A._on_fila);A.sec_lista.add(A.lista);A.vacio=QLabel(_tr('Este mapa no tiene objetos animados'));A.vacio.setWordWrap(_B);A.vacio.setObjectName(_D);A.sec_lista.add(A.vacio);A.btn_imp=QPushButton(_tr('Importar'));A.btn_imp.setToolTip(_tr('Trae un objeto guardado en un archivo'));A.btn_imp.clicked.connect(A.import_requested.emit);A.sec_lista.add(A.btn_imp);A.lista.setContextMenuPolicy(Qt.CustomContextMenu);A.lista.customContextMenuRequested.connect(A._menu)
		for(Y,Z)in((QKeySequence(Qt.Key_Delete),lambda:A.del_requested.emit(A.lista.currentRow())),(QKeySequence('Shift+D'),lambda:A.dup_requested.emit(A.lista.currentRow()))):T=QShortcut(Y,A.lista);T.setContext(Qt.WidgetWithChildrenShortcut);T.activated.connect(Z)
		B.addWidget(A.sec_lista);A.sec_pos=Section(_tr(_F),expanded=_A);A.spins=[]
		for a in('X','Y','Z'):D=QDoubleSpinBox();D.setRange(-LIMITE,LIMITE);D.setDecimals(1);D.setSingleStep(5.);D.valueChanged.connect(A._emit);A.spins.append(D);A.sec_pos.add_layout(_fila(a,D))
		A.giro=QDoubleSpinBox();A.giro.setRange(-36e1,36e1);A.giro.setDecimals(1);A.giro.setSingleStep(5.);A.giro.setSuffix('°');A.giro.valueChanged.connect(A._emit);A.sec_pos.add_layout(_fila(_tr('Giro'),A.giro,_tr('Vuelta sobre sí mismo, en grados')));B.addWidget(A.sec_pos);A.sec_add=Section(_tr('Añadir'));A.preview_add=ScaledPreview();A.preview_add.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Fixed);A.preview_add.setFixedHeight(110);A.sec_add.add(A.preview_add);A.presets=QListWidget();A.presets.setIconSize(QSize(44,44));A.presets.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff);A.presets.currentRowChanged.connect(A._mostrar_preset);A.presets.itemDoubleClicked.connect(lambda _it:A._add());A.sec_add.add(A.presets);A.btn_add=QPushButton(_tr('Añadir al mapa'));A.btn_add.setObjectName(X);A.btn_add.clicked.connect(A._add);A.sec_add.add(A.btn_add);B.addWidget(A.sec_add);B.addStretch(1);A._catalogo=[];K.setMinimumWidth(ANCHO_PANEL);A.split.addWidget(K);A.split.setStretchFactor(0,1);A.split.setStretchFactor(1,0);A.split.setSizes([940,ANCHO_PANEL]);A.barra_baja=QFrame();A.barra_baja.setObjectName(H);P=QHBoxLayout(A.barra_baja);P.setContentsMargins(10,6,10,6);P.setSpacing(8);L=P;A.btn_play=QPushButton('⏸');A.btn_play.setFixedSize(40,26);A.btn_play.setToolTip(_tr('Reproducir o pausar'));A.btn_play.clicked.connect(A._on_play);A.btn_inicio=QPushButton(_tr('Al inicio'));A.btn_inicio.setFixedWidth(96);A.btn_inicio.setToolTip(_tr('Vuelve al punto de partida del recorrido'));A.btn_inicio.clicked.connect(A._al_inicio);A.lab_frame=QLabel('0');A.lab_frame.setObjectName(_D);A.lab_frame.setFixedWidth(120);A.lab_frame.setAlignment(Qt.AlignRight|Qt.AlignVCenter);L.addWidget(A.btn_play);L.addWidget(A.btn_inicio);A.barra=QSlider(Qt.Horizontal);A.barra.setRange(0,1);A.barra.sliderPressed.connect(lambda:A._pausar(_B));A.barra.valueChanged.connect(A._on_barra);L.addWidget(A.barra,1);L.addWidget(A.lab_frame);A.linea=Timeline();A.linea.etiquetas='Posición X','Posición Y','Posición Z','Giro X','Giro Y','Giro Z';A.linea.setVisible(_A);A.linea.frame_changed.connect(A._on_linea);A.linea.edited.connect(A.linea_editada.emit);A._en_marcha=_B;A._duracion=1;A.vertical=QSplitter(Qt.Vertical);U=QWidget();V=QVBoxLayout(U);V.setContentsMargins(0,0,0,0);V.addWidget(A.split);A.vertical.addWidget(U);F=QFrame();F.setObjectName(H);W=QVBoxLayout(F);W.setContentsMargins(8,6,8,6);W.addWidget(A.linea);A.vertical.addWidget(F);A.vertical.setStretchFactor(0,1);A.vertical.setStretchFactor(1,0);A.vertical.setCollapsible(0,_A);A.vertical.setSizes([600,90]);A.linea.expand_changed.connect(A._on_expand);A.caja_linea=F;F.setVisible(_A);G=QVBoxLayout();G.setContentsMargins(0,0,0,0);G.setSpacing(6);G.addWidget(A.vertical,1);G.addWidget(A.barra_baja);M.addLayout(G)
	def take_view(B,widget):A=widget;B.view_home.insertWidget(1,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def set_catalogo(A,presets,editable=_B,mapa=0):
		B=editable;A._catalogo=[(p['archivo'],p['nombre'],p.get('img'),sum(len(A)for A in p['piezas']))for p in presets];A._peso_mapa=mapa;E=A.presets.currentRow();A.presets.blockSignals(_B);A.presets.clear()
		for(H,F,C,I)in A._catalogo:
			D=QListWidgetItem(_tr(F))
			if C is not _C:D.setIcon(QIcon(pil_to_pixmap(C,48)))
			A.presets.addItem(D)
		A.presets.blockSignals(_A)
		if A.presets.count():G=sum(A.presets.sizeHintForRow(B)for B in range(A.presets.count()));A.presets.setFixedHeight(G+2*A.presets.frameWidth()+4);A.presets.setCurrentRow(min(max(E,0),A.presets.count()-1))
		A._mostrar_preset(A.presets.currentRow());A.btn_add.setEnabled(B and bool(A._catalogo));A.btn_imp.setEnabled(B)
	def load(A,instancias,imagenes,editable=_B):
		D=editable;C=imagenes;A._cargando=_B;A._editable=D;A._imagenes=C or{};A.instancias=list(instancias or[]);F=A.lista.currentRow();A.lista.clear()
		for(K,E)in enumerate(A.instancias):
			G=QListWidgetItem(_tr('Objeto {0} · sitio {1}').format(E[_E]+1,E['sitio']+1));H=C.get(E[_E])if C else _C
			if H is not _C:G.setIcon(QIcon(pil_to_pixmap(H,28)))
			A.lista.addItem(G)
		B=bool(A.instancias)
		if B:I=sum(A.lista.sizeHintForRow(B)for B in range(A.lista.count()));A.lista.setFixedHeight(I+2*A.lista.frameWidth()+4)
		A.vacio.setVisible(not B);A.lista.setVisible(B);A.sec_pos.setVisible(B);A.barra_baja.setVisible(B and not A.linea.isVisible());A.btn_mode.setEnabled(B and A.lista.currentRow()>=0);A._editable=D
		for J in A.spins+[A.giro]:J.setEnabled(D)
		A._cargando=_A
		if B and 0<=F<len(A.instancias):A.lista.setCurrentRow(F)
		else:A.lista.setCurrentRow(-1)
		A._on_fila(A.lista.currentRow())
	def seleccionar(A,indice):
		B=indice
		if 0<=B<A.lista.count():A.lista.setCurrentRow(B)
	def _menu(A,punto):
		C=punto;B=A.lista.indexAt(C).row()
		if B<0 or not A._editable:return
		A.lista.setCurrentRow(B);D=QMenu(A);E=(_tr('Duplicar'),A.dup_requested),(_tr('Exportar'),A.export_requested),(_tr('Eliminar'),A.del_requested)
		for(F,G)in E:H=D.addAction(F);H.triggered.connect(lambda _c,s=G,f=B:s.emit(f))
		D.exec_(A.lista.viewport().mapToGlobal(C))
	def _mostrar_preset(A,fila):
		B=_C
		if 0<=fila<len(A._catalogo):B=A._catalogo[fila][2]
		A.preview_add.set_image(pil_to_pixmap(B)if B is not _C else _C,_tr(_G))
	def _add(A):
		B=A.presets.currentRow()
		if 0<=B<len(A._catalogo):A.add_requested.emit(A._catalogo[B][0])
	def _on_fila(A,fila):
		C=fila
		if not 0<=C<len(A.instancias):A.preview.setVisible(_A);return
		A.preview.setVisible(_B)
		if A._cargando:return
		B=A.instancias[C];A._cargando=_B
		for(E,F)in zip(A.spins,B['pos']):E.setValue(float(F))
		A.giro.setValue(float(B.get('giro',.0)));D=getattr(A,'_imagenes',{}).get(B[_E]);A.preview.set_image(pil_to_pixmap(D)if D is not _C else _C,_tr(_G));A._duracion=max(1,int(B.get('duracion',1)));A.btn_mode.setEnabled(_B);A.barra.setRange(0,A._duracion-1);A._cargando=_A;A.seleccion.emit(C)
	def _on_expand(A):B=A.linea.sizeHint().height()+16;A.vertical.setSizes([max(200,A.vertical.height()-B),B])
	def set_pose(A,activo,hueso=-1,canal=_C):
		D=hueso;C=canal;B=activo;B=bool(B);A.caja_linea.setVisible(B);A.linea.setVisible(B);A.barra_baja.setVisible(not B and bool(A.instancias));A.btn_mode.setVisible(not B);A.btn_simple.setVisible(B);A.lab_dur.setVisible(B);A.spin_dur.setVisible(B)
		if B and C is not _C:A._cargando=_B;A.spin_dur.setValue(int(C.frame_end)+1);A._cargando=_A
		if B:A.linea.set_camera(C);A.mode_label.setText(_tr('MODO POSE · {0}').format(_tr('Hueso {0}').format(D+1)if D>=0 else''));A.mode_label.setStyleSheet(f"color: {GOLD}; font-weight: 700;")
		else:A.mode_label.setText('')
		A.btn_mode.setEnabled(A.lista.currentRow()>=0)
		for E in(A.sec_lista,A.sec_pos,A.sec_add):E.setEnabled(not B)
		if B:A.vertical.setSizes([max(200,A.vertical.height()-106),106])
	def _emitir_duracion(A):
		if not A._cargando:A.duracion.emit(int(A.spin_dur.value()))
	def menu_clave(A):
		B=QMenu(A)
		for(C,D,E)in((_tr(_F),_B,_A),(_tr('Giro'),_A,_B),(_tr('Posición y giro'),_B,_B)):F=B.addAction(C);F.triggered.connect(lambda _c,a=D,b=E:A.clave.emit(a,b))
		B.exec_(QCursor.pos())
	def _on_linea(A,frame):B=frame;A.play_toggled.emit(_A);A.frame_changed.emit(float(B));A._cargando=_B;A.barra.setValue(min(int(B),A.barra.maximum()));A._cargando=_A
	def set_frame(A,frame):
		B=frame
		if A.linea.isVisible():A.linea.frame=int(B);A.linea.update()
		if A.barra.isSliderDown():return
		A._cargando=_B;A.barra.setValue(int(B)%max(1,A._duracion));A.lab_frame.setText(_tr(_H).format(int(B)%A._duracion+1,A._duracion));A._cargando=_A
	def set_play(A,on):A._en_marcha=bool(on);A.btn_play.setText('⏸'if on else'▶')
	def _on_play(A):A.play_toggled.emit(not A._en_marcha)
	def _pausar(A,si):
		if si and A._en_marcha:A.play_toggled.emit(_A)
	def _al_inicio(A):A.play_toggled.emit(_A);A.barra.setValue(0);A.frame_changed.emit(.0)
	def _on_barra(A,valor):
		B=valor
		if A._cargando:return
		A.lab_frame.setText(_tr(_H).format(B+1,A._duracion));A.frame_changed.emit(float(B))
	def _emit(A,*C):
		if A._cargando:return
		B=A.lista.currentRow()
		if not 0<=B<len(A.instancias):return
		A.edited.emit(B,tuple(A.value()for A in A.spins),float(A.giro.value()))
