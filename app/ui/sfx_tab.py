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
def _titulo(texto):lab=QLabel(texto);lab.setObjectName('h2');return lab
def _nota(texto=''):lab=QLabel(texto);lab.setObjectName('dim');lab.setWordWrap(_A);return lab
def _plano():A=QWidget();A.setObjectName('plano');A.setStyleSheet('QWidget#plano { background: transparent; }');return A
def _fila(etiqueta,widget,tip=''):
	B=widget;A=tip;C=_plano();row=QHBoxLayout(C);row.setContentsMargins(0,0,0,0);lab=QLabel(etiqueta);lab.setStyleSheet(f"color: {DIM};")
	if A:lab.setToolTip(A);B.setToolTip(A)
	row.addWidget(lab);row.addWidget(B,1);return C
def _ruta(ev,exts):
	if not ev.mimeData().hasUrls():return''
	for url in ev.mimeData().urls():
		destino=url.toLocalFile()
		if destino.lower().endswith(exts):return destino
	return''
class DropZone(QLabel):
	soltado=pyqtSignal(str)
	def __init__(self,texto,exts=EXT_AUDIO):super().__init__(texto);self._exts=exts;self.setAcceptDrops(_A);self.setAlignment(Qt.AlignCenter);self.setWordWrap(_A);self.setMinimumHeight(90);self.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Preferred);self._pintar(_C)
	def _pintar(self,activo):color=GOLD if activo else LINE;self.setStyleSheet(f"border: 1px dashed {color}; border-radius: 6px; color: {DIM};")
	def dragEnterEvent(self,ev):
		if self.isEnabled()and _ruta(ev,self._exts):ev.acceptProposedAction();self._pintar(_A)
	def dragLeaveEvent(self,_ev):self._pintar(_C)
	def dropEvent(self,ev):
		self._pintar(_C);destino=_ruta(ev,self._exts)
		if self.isEnabled()and destino:ev.acceptProposedAction();self.soltado.emit(destino)
class DropPanel(QFrame):
	soltado=pyqtSignal(str)
	def __init__(self,exts=EXT_PAK):super().__init__();self._exts=exts;self.setAcceptDrops(_A)
	def dragEnterEvent(self,ev):
		if _ruta(ev,self._exts):ev.acceptProposedAction()
	def dropEvent(self,ev):
		destino=_ruta(ev,self._exts)
		if destino:ev.acceptProposedAction();self.soltado.emit(destino)
class SfxTab(QWidget):
	changed=pyqtSignal(dict);vista_cambiada=pyqtSignal(bool);abrir_sfx=pyqtSignal(str);cerrar_sfx=pyqtSignal();guardar_sfx=pyqtSignal(bool);reproducir=pyqtSignal(int);exportar=pyqtSignal(int);reemplazar=pyqtSignal(int,str)
	def __init__(self,parent=_B):
		I='panel';super().__init__(parent);self._cargando=_C;self.info=_B;self.sfx=_B;self._bt3=_C;E=QHBoxLayout(self);E.setContentsMargins(0,8,0,0);E.setSpacing(8);self.split=QSplitter(Qt.Horizontal);B=DropPanel();self.panel_pak=B;B.setObjectName(I);B.soltado.connect(self.abrir_sfx.emit);A=QVBoxLayout(B);A.setContentsMargins(10,10,10,10);A.setSpacing(6);A.addWidget(_titulo(_tr('Audios del mapa')));self.btn_abrir=QPushButton(_tr('Abrir SFX del mapa'));self.btn_abrir.setToolTip(_tr('También puedes soltar el archivo aquí'));self.btn_abrir.clicked.connect(lambda:self.abrir_sfx.emit(''));A.addWidget(self.btn_abrir);self.archivo=_nota();A.addWidget(self.archivo);self.lista=QListWidget();self.lista.setContextMenuPolicy(Qt.CustomContextMenu);self.lista.customContextMenuRequested.connect(self._menu);self.lista.itemDoubleClicked.connect(self._doble);A.addWidget(self.lista,1);J=_plano();K=QHBoxLayout(J);K.setContentsMargins(0,0,0,0);self.btn_guardar=QPushButton(_tr('Guardar'));self.btn_guardar.clicked.connect(lambda:self.guardar_sfx.emit(_C));self.btn_guardar_como=QPushButton(_tr('Guardar como'));self.btn_guardar_como.clicked.connect(lambda:self.guardar_sfx.emit(_A));self.btn_cerrar=QPushButton(_tr('Cerrar'));self.btn_cerrar.clicked.connect(self.cerrar_sfx.emit)
		for b in(self.btn_guardar,self.btn_guardar_como,self.btn_cerrar):K.addWidget(b)
		A.addWidget(J);B.setMinimumWidth(260);self.split.addWidget(B);F=QFrame();F.setObjectName(I);G=QVBoxLayout(F);G.setContentsMargins(6,6,6,6);G.setSpacing(6);self.view_home=G;self.split.addWidget(F);D=QFrame();D.setObjectName(I);C=QVBoxLayout(D);C.setContentsMargins(10,10,10,10);C.setSpacing(6);self.sec_vista=Section(_tr('Vista'),expanded=_A);self.chk_vista=QCheckBox(_tr('Escuchar ambiente'));self.chk_vista.setChecked(_A);self.chk_vista.toggled.connect(self.vista_cambiada.emit);self.sec_vista.add(self.chk_vista);C.addWidget(self.sec_vista);self.sec_amb=Section(_tr('Ambiente'),expanded=_A);self.chk=QCheckBox(_tr('Sonido ambiental en mapa'));self.chk.toggled.connect(self._emitir);self.sec_amb.add(self.chk);self.cb_nivel=QComboBox();self.cb_nivel.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);self.cb_nivel.setMinimumContentsLength(1)
		for(etiqueta,M)in NIVELES:self.cb_nivel.addItem(_tr('nivel|'+etiqueta))
		self.cb_nivel.currentIndexChanged.connect(self._emitir);self.fila_nivel=_fila(_tr('Volumen'),self.cb_nivel);self.sec_amb.add(self.fila_nivel);self.amb_info=_nota();self.sec_amb.add(self.amb_info);self.zona=DropZone(_tr('Arrastra aquí el audio del ambiente'));self.zona.soltado.connect(self._soltar_ambiente);self.sec_amb.add(self.zona);L=_plano();H=QHBoxLayout(L);H.setContentsMargins(0,0,0,0);self.btn_amb_exp=QPushButton(_tr(_F));self.btn_amb_exp.clicked.connect(self._exp_ambiente);self.btn_amb_rep=QPushButton(_tr(_G));self.btn_amb_rep.clicked.connect(self._rep_ambiente);H.addWidget(self.btn_amb_exp);H.addWidget(self.btn_amb_rep);self.sec_amb.add(L);C.addWidget(self.sec_amb);C.addStretch(1);D.setMinimumWidth(280);self.split.addWidget(D);self.split.setStretchFactor(0,0);self.split.setStretchFactor(1,1);self.split.setStretchFactor(2,0);self.split.setSizes([300,700,300]);E.addWidget(self.split);self.load_sfx(_B)
	def take_view(self,widget):A=widget;self.view_home.insertWidget(0,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def vista_activa(self):return self.chk_vista.isChecked()
	def load(self,info,editable=_A):
		self._cargando=_A;self.info=info;A=info is not _B;self.chk.setEnabled(A and editable);B=bool(info and info['on']);self.cb_nivel.setEnabled(A and editable and B);self.fila_nivel.setVisible(B)
		if A:
			self.chk.setChecked(B);claves=[A for(B,A)in NIVELES]
			if info[_E]in claves:self.cb_nivel.setCurrentIndex(claves.index(info[_E]))
		else:self.chk.setChecked(_C)
		self._cargando=_C
	def set_formato(self,fmt):self._bt3=fmt=='BT3';self.panel_pak._exts=EXT_PAK_BT3 if self._bt3 else EXT_PAK;self.fila_nivel.setVisible(self.chk.isChecked())
	def load_sfx(self,sfx,nombre='',sucio=_C):
		E='frecuencia';D=sucio;C='tamano';self.sfx=sfx;A=sfx is not _B;self.lista.clear()
		if A:
			for a in sfx.listados():F=f"{a[_D]+1:2d} · {_tr(a["nombre"])}   {a[E]} Hz · {a[C]:,} B";it=QListWidgetItem(F);it.setData(Qt.UserRole,a[_D]);self.lista.addItem(it)
			B=sfx.ambiente();self.amb_info.setText(f"{B[E]} Hz · {B[C]:,} B"if B[C]else _tr('Vacío'));self.archivo.setText(nombre+(_tr(' · sin guardar')if D else''))
		else:self.amb_info.setText('');self.archivo.setText('')
		self.lista.setEnabled(A);self.zona.setEnabled(A)
		for b in(self.btn_guardar_como,self.btn_cerrar,self.btn_amb_exp,self.btn_amb_rep):b.setEnabled(A)
		self.btn_guardar.setEnabled(A and D)
	def _indice(self,item):return-1 if item is _B else int(item.data(Qt.UserRole))
	def _doble(self,item):
		i=self._indice(item)
		if i>=0:self.reproducir.emit(i)
	def _menu(self,pos):
		i=self._indice(self.lista.itemAt(pos))
		if i<0:return
		A=QMenu(self);C=A.addAction(_tr(_F));D=A.addAction(_tr(_G));B=A.exec_(self.lista.viewport().mapToGlobal(pos))
		if B==C:self.exportar.emit(i)
		elif B==D:self.reemplazar.emit(i,'')
	def _soltar_ambiente(self,ruta):
		if self.sfx is not _B:self.reemplazar.emit(self.sfx.ambiente()[_D],ruta)
	def _rep_ambiente(self):
		if self.sfx is not _B:self.reemplazar.emit(self.sfx.ambiente()[_D],'')
	def _exp_ambiente(self):
		if self.sfx is not _B:self.exportar.emit(self.sfx.ambiente()[_D])
	def _emitir(self):
		if self._cargando or self.info is _B:return
		A=self.chk.isChecked();self.cb_nivel.setEnabled(A);self.fila_nivel.setVisible(A);self.changed.emit({'on':A,_E:NIVELES[self.cb_nivel.currentIndex()][1]})
