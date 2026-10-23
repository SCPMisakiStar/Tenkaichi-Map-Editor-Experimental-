_G='Reemplazar'
_F='Exportar'
_E='nivel'
_D='indice'
_C=False
_B=None
_A=True
from PyQt5.QtCore import Qt,pyqtSignal
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,QCheckBox,QComboBox,QSplitter,QListWidget,QListWidgetItem,QPushButton,QMenu,QSizePolicy
from.theme import DIM,LINE,GOLD
from.widgets import Section
from..core.idioma import t as _tr
NIVELES=('Alto','alto'),('Bajo','bajo')
EXT_AUDIO='.wav','.vag'
EXT_PAK='.pck1','.pak'
EXT_PAK_BT3='.pck2',
def _titulo(texto):A=QLabel(texto);A.setObjectName('h2');return A
def _nota(texto=''):A=QLabel(texto);A.setObjectName('dim');A.setWordWrap(_A);return A
def _plano():A=QWidget();A.setObjectName('plano');A.setStyleSheet('QWidget#plano { background: transparent; }');return A
def _fila(etiqueta,widget,tip=''):
	D=widget;A=tip;E=_plano();B=QHBoxLayout(E);B.setContentsMargins(0,0,0,0);C=QLabel(etiqueta);C.setStyleSheet(f"color: {DIM};")
	if A:C.setToolTip(A);D.setToolTip(A)
	B.addWidget(C);B.addWidget(D,1);return E
def _ruta(ev,exts):
	if not ev.mimeData().hasUrls():return''
	for A in ev.mimeData().urls():
		destino=A.toLocalFile()
		if destino.lower().endswith(exts):return destino
	return''
class DropZone(QLabel):
	soltado=pyqtSignal(str)
	def __init__(A,texto,exts=EXT_AUDIO):super().__init__(texto);A._exts=exts;A.setAcceptDrops(_A);A.setAlignment(Qt.AlignCenter);A.setWordWrap(_A);A.setMinimumHeight(90);A.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Preferred);A._pintar(_C)
	def _pintar(A,activo):B=GOLD if activo else LINE;A.setStyleSheet(f"border: 1px dashed {B}; border-radius: 6px; color: {DIM};")
	def dragEnterEvent(A,ev):
		if A.isEnabled()and _ruta(ev,A._exts):ev.acceptProposedAction();A._pintar(_A)
	def dragLeaveEvent(A,_ev):A._pintar(_C)
	def dropEvent(A,ev):
		A._pintar(_C);destino=_ruta(ev,A._exts)
		if A.isEnabled()and destino:ev.acceptProposedAction();A.soltado.emit(destino)
class DropPanel(QFrame):
	soltado=pyqtSignal(str)
	def __init__(A,exts=EXT_PAK):super().__init__();A._exts=exts;A.setAcceptDrops(_A)
	def dragEnterEvent(A,ev):
		if _ruta(ev,A._exts):ev.acceptProposedAction()
	def dropEvent(A,ev):
		destino=_ruta(ev,A._exts)
		if destino:ev.acceptProposedAction();A.soltado.emit(destino)
class SfxTab(QWidget):
	changed=pyqtSignal(dict);vista_cambiada=pyqtSignal(bool);abrir_sfx=pyqtSignal(str);cerrar_sfx=pyqtSignal();guardar_sfx=pyqtSignal(bool);reproducir=pyqtSignal(int);exportar=pyqtSignal(int);reemplazar=pyqtSignal(int,str)
	def __init__(A,parent=_B):
		J='panel';super().__init__(parent);A._cargando=_C;A.info=_B;A.sfx=_B;A._bt3=_C;F=QHBoxLayout(A);F.setContentsMargins(0,8,0,0);F.setSpacing(8);A.split=QSplitter(Qt.Horizontal);C=DropPanel();A.panel_pak=C;C.setObjectName(J);C.soltado.connect(A.abrir_sfx.emit);B=QVBoxLayout(C);B.setContentsMargins(10,10,10,10);B.setSpacing(6);B.addWidget(_titulo(_tr('Audios del mapa')));A.btn_abrir=QPushButton(_tr('Abrir SFX del mapa'));A.btn_abrir.setToolTip(_tr('También puedes soltar el archivo aquí'));A.btn_abrir.clicked.connect(lambda:A.abrir_sfx.emit(''));B.addWidget(A.btn_abrir);A.archivo=_nota();B.addWidget(A.archivo);A.lista=QListWidget();A.lista.setContextMenuPolicy(Qt.CustomContextMenu);A.lista.customContextMenuRequested.connect(A._menu);A.lista.itemDoubleClicked.connect(A._doble);B.addWidget(A.lista,1);K=_plano();L=QHBoxLayout(K);L.setContentsMargins(0,0,0,0);A.btn_guardar=QPushButton(_tr('Guardar'));A.btn_guardar.clicked.connect(lambda:A.guardar_sfx.emit(_C));A.btn_guardar_como=QPushButton(_tr('Guardar como'));A.btn_guardar_como.clicked.connect(lambda:A.guardar_sfx.emit(_A));A.btn_cerrar=QPushButton(_tr('Cerrar'));A.btn_cerrar.clicked.connect(A.cerrar_sfx.emit)
		for N in(A.btn_guardar,A.btn_guardar_como,A.btn_cerrar):L.addWidget(N)
		B.addWidget(K);C.setMinimumWidth(260);A.split.addWidget(C);G=QFrame();G.setObjectName(J);H=QVBoxLayout(G);H.setContentsMargins(6,6,6,6);H.setSpacing(6);A.view_home=H;A.split.addWidget(G);E=QFrame();E.setObjectName(J);D=QVBoxLayout(E);D.setContentsMargins(10,10,10,10);D.setSpacing(6);A.sec_vista=Section(_tr('Vista'),expanded=_A);A.chk_vista=QCheckBox(_tr('Escuchar ambiente'));A.chk_vista.setChecked(_A);A.chk_vista.toggled.connect(A.vista_cambiada.emit);A.sec_vista.add(A.chk_vista);D.addWidget(A.sec_vista);A.sec_amb=Section(_tr('Ambiente'),expanded=_A);A.chk=QCheckBox(_tr('Sonido ambiental en mapa'));A.chk.toggled.connect(A._emitir);A.sec_amb.add(A.chk);A.cb_nivel=QComboBox();A.cb_nivel.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.cb_nivel.setMinimumContentsLength(1)
		for(etiqueta,O)in NIVELES:A.cb_nivel.addItem(_tr('nivel|'+etiqueta))
		A.cb_nivel.currentIndexChanged.connect(A._emitir);A.fila_nivel=_fila(_tr('Volumen'),A.cb_nivel);A.sec_amb.add(A.fila_nivel);A.amb_info=_nota();A.sec_amb.add(A.amb_info);A.zona=DropZone(_tr('Arrastra aquí el audio del ambiente'));A.zona.soltado.connect(A._soltar_ambiente);A.sec_amb.add(A.zona);M=_plano();I=QHBoxLayout(M);I.setContentsMargins(0,0,0,0);A.btn_amb_exp=QPushButton(_tr(_F));A.btn_amb_exp.clicked.connect(A._exp_ambiente);A.btn_amb_rep=QPushButton(_tr(_G));A.btn_amb_rep.clicked.connect(A._rep_ambiente);I.addWidget(A.btn_amb_exp);I.addWidget(A.btn_amb_rep);A.sec_amb.add(M);D.addWidget(A.sec_amb);D.addStretch(1);E.setMinimumWidth(280);A.split.addWidget(E);A.split.setStretchFactor(0,0);A.split.setStretchFactor(1,1);A.split.setStretchFactor(2,0);A.split.setSizes([300,700,300]);F.addWidget(A.split);A.load_sfx(_B)
	def take_view(B,widget):A=widget;B.view_home.insertWidget(0,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def vista_activa(A):return A.chk_vista.isChecked()
	def load(A,info,editable=_A):
		E=editable;B=info;A._cargando=_A;A.info=B;C=B is not _B;A.chk.setEnabled(C and E);D=bool(B and B['on']);A.cb_nivel.setEnabled(C and E and D);A.fila_nivel.setVisible(D)
		if C:
			A.chk.setChecked(D);claves=[A for(B,A)in NIVELES]
			if B[_E]in claves:A.cb_nivel.setCurrentIndex(claves.index(B[_E]))
		else:A.chk.setChecked(_C)
		A._cargando=_C
	def set_formato(A,fmt):A._bt3=fmt=='BT3';A.panel_pak._exts=EXT_PAK_BT3 if A._bt3 else EXT_PAK;A.fila_nivel.setVisible(A.chk.isChecked())
	def load_sfx(A,sfx,nombre='',sucio=_C):
		I='frecuencia';G=sucio;F='tamano';D=sfx;A.sfx=D;B=D is not _B;A.lista.clear()
		if B:
			for C in D.listados():J=f"{C[_D]+1:2d} · {_tr(C["nombre"])}   {C[I]} Hz · {C[F]:,} B";H=QListWidgetItem(J);H.setData(Qt.UserRole,C[_D]);A.lista.addItem(H)
			E=D.ambiente();A.amb_info.setText(f"{E[I]} Hz · {E[F]:,} B"if E[F]else _tr('Vacío'));A.archivo.setText(nombre+(_tr(' · sin guardar')if G else''))
		else:A.amb_info.setText('');A.archivo.setText('')
		A.lista.setEnabled(B);A.zona.setEnabled(B)
		for K in(A.btn_guardar_como,A.btn_cerrar,A.btn_amb_exp,A.btn_amb_rep):K.setEnabled(B)
		A.btn_guardar.setEnabled(B and G)
	def _indice(A,item):return-1 if item is _B else int(item.data(Qt.UserRole))
	def _doble(A,item):
		B=A._indice(item)
		if B>=0:A.reproducir.emit(B)
	def _menu(A,pos):
		B=A._indice(A.lista.itemAt(pos))
		if B<0:return
		C=QMenu(A);E=C.addAction(_tr(_F));F=C.addAction(_tr(_G));D=C.exec_(A.lista.viewport().mapToGlobal(pos))
		if D==E:A.exportar.emit(B)
		elif D==F:A.reemplazar.emit(B,'')
	def _soltar_ambiente(A,ruta):
		if A.sfx is not _B:A.reemplazar.emit(A.sfx.ambiente()[_D],ruta)
	def _rep_ambiente(A):
		if A.sfx is not _B:A.reemplazar.emit(A.sfx.ambiente()[_D],'')
	def _exp_ambiente(A):
		if A.sfx is not _B:A.exportar.emit(A.sfx.ambiente()[_D])
	def _emitir(A):
		if A._cargando or A.info is _B:return
		B=A.chk.isChecked();A.cb_nivel.setEnabled(B);A.fila_nivel.setVisible(B);A.changed.emit({'on':B,_E:NIVELES[A.cb_nivel.currentIndex()][1]})
