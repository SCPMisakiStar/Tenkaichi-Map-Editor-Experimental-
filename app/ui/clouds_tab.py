_M='direccion'
_L='escala'
_K='Color de nubes'
_J='primary'
_I='preset'
_H='velocidad'
_G='color'
_F='nivel'
_E='id'
_D='hay'
_C=False
_B=True
_A=None
from PyQt5.QtCore import Qt,QSize,pyqtSignal
from PyQt5.QtGui import QIcon,QColor
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,QPushButton,QListWidget,QListWidgetItem,QComboBox,QSpinBox,QSizePolicy,QSplitter,QColorDialog,QSlider,QScrollArea,QTabBar,QButtonGroup
from.props import DIRECCIONES
from.theme import DIM,GOLD
from.widgets import ScaledPreview,pil_to_pixmap,Section
from..core import clouds,formato
from..core.BT3 import dbes_BT3 as dbes
from..core.idioma import t as _tr
VEL_MAX_SLIDER=100
ANCHO_PANEL=345
ICONO=80
CELDA=QSize(106,126)
def _fila(etiqueta,widget,tip=''):
	B=widget;A=tip;row=QHBoxLayout();row.setContentsMargins(0,0,0,0);lab=QLabel(etiqueta);lab.setStyleSheet(f"color: {DIM};")
	if A:lab.setToolTip(A);B.setToolTip(A)
	row.addWidget(lab);row.addWidget(B,1);return row
class ChipBar(QWidget):
	changed=pyqtSignal(int)
	def __init__(self,parent=_A):super().__init__(parent);self.fila=QHBoxLayout(self);self.fila.setContentsMargins(0,0,0,0);self.fila.setSpacing(4);self.grupo=QButtonGroup(self);self.grupo.setExclusive(_B);self.grupo.buttonClicked.connect(lambda _b:self.changed.emit(self.currentIndex()))
	def set_items(self,etiquetas):
		A=etiquetas
		for b in self.grupo.buttons():self.grupo.removeButton(b);b.setParent(_A)
		for(i,B)in enumerate(A):b=QPushButton(B);b.setObjectName(_I);b.setCheckable(_B);b.setChecked(i==0);self.grupo.addButton(b,i);self.fila.addWidget(b)
		self.fila.addStretch(1);self.setVisible(len(A)>1)
	def currentIndex(self):return max(0,self.grupo.checkedId())
	def setCurrentIndex(self,i):
		b=self.grupo.button(i)
		if b is not _A:b.setChecked(_B)
class CloudTexturePicker(QWidget):
	picked=pyqtSignal(str)
	def __init__(self,parent=_A,boton=_B):super().__init__(parent);A=QVBoxLayout(self);A.setContentsMargins(0,0,0,0);A.setSpacing(6);self.categoria=QTabBar();self.categoria.setObjectName('sub');self.categoria.setDocumentMode(_B);self.categoria.setExpanding(_C);self.categoria.currentChanged.connect(self._recargar);A.addWidget(self.categoria);self.lista=QListWidget();self.lista.setViewMode(QListWidget.IconMode);self.lista.setIconSize(QSize(ICONO,ICONO));self.lista.setGridSize(CELDA);self.lista.setResizeMode(QListWidget.Adjust);self.lista.setMovement(QListWidget.Static);self.lista.setSpacing(4);self.lista.setUniformItemSizes(_B);self.lista.setWordWrap(_B);self.lista.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);self.lista.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn);self.lista.setMinimumHeight(CELDA.height()*2+16);self.lista.itemDoubleClicked.connect(lambda _it:self._emitir());A.addWidget(self.lista,1);self.btn=QPushButton(_tr('Usar esta textura'));self.btn.setObjectName(_J);self.btn.clicked.connect(self._emitir);self.btn.setVisible(boton);A.addWidget(self.btn);self._archivos=[];self._categorias=[];self._llenar_categorias()
	def _llenar_categorias(self):
		self.categoria.blockSignals(_B)
		while self.categoria.count():self.categoria.removeTab(0)
		self._categorias=[]
		for m in clouds.momentos():
			if clouds.texturas(m):self.categoria.addTab(_tr(m));self._categorias.append(m)
		self.categoria.setVisible(len(self._categorias)>1);self.categoria.blockSignals(_C);self._recargar()
	def _recargar(self,*B):
		self.lista.clear();self._archivos=[];i=self.categoria.currentIndex();actual=self._categorias[i]if 0<=i<len(self._categorias)else''
		for archivo in clouds.texturas(actual):
			A=clouds.imagen(archivo)
			if A is _A:continue
			it=QListWidgetItem(clouds.etiqueta(archivo));it.setIcon(QIcon(pil_to_pixmap(A,ICONO)));it.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);self.lista.addItem(it);self._archivos.append(archivo)
		if self._archivos:self.lista.setCurrentRow(0)
	def seleccionar(self,archivo):
		if archivo in self._archivos:self.lista.setCurrentRow(self._archivos.index(archivo))
	def archivo(self):A=self.lista.currentRow();return self._archivos[A]if 0<=A<len(self._archivos)else''
	def imagen(self):archivo=self.archivo();return clouds.imagen(archivo)if archivo else _A
	def _emitir(self):
		archivo=self.archivo()
		if archivo:self.picked.emit(archivo)
class CloudsTab(QWidget):
	changed=pyqtSignal(dict);texture_requested=pyqtSignal(str,int);add_requested=pyqtSignal(str,list);remove_requested=pyqtSignal();tint_requested=pyqtSignal(tuple);anim_requested=pyqtSignal(int,int,int)
	def __init__(self,parent=_A):
		M='Dirección';L='A qué ritmo avanzan las nubes';K='Velocidad';J='panel';super().__init__(parent);self._cargando=_C;self.info=_A;self._color=255,255,255;self._elegidas=[''];self.fmt=formato.BT3;D=QHBoxLayout(self);D.setContentsMargins(0,8,0,0);D.setSpacing(8);self.split=QSplitter(Qt.Horizontal);E=QFrame();E.setObjectName(J);F=QVBoxLayout(E);F.setContentsMargins(6,6,6,6);F.setSpacing(6);self.view_home=F;self.split.addWidget(E);C=QFrame();C.setObjectName(J);G=QVBoxLayout(C);G.setContentsMargins(0,0,0,0);B=QScrollArea();B.setWidgetResizable(_B);B.setFrameShape(QFrame.NoFrame);B.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);H=QWidget();A=QVBoxLayout(H);A.setContentsMargins(10,10,10,10);A.setSpacing(6);B.setWidget(H);G.addWidget(B);self.estado=QLabel('');self.estado.setWordWrap(_B);self.estado.setObjectName('dim');self.estado.setVisible(_C);A.addWidget(self.estado);self.preview=ScaledPreview();self.preview.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);self.preview.setFixedHeight(170);A.addWidget(self.preview);self.sec_add=Section(_tr('Añadir nubes'));self.domo=QComboBox();self.domo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);self.domo.setMinimumContentsLength(1);self.domo.currentIndexChanged.connect(self._on_domo);self.sec_add.add_layout(_fila(_tr('Forma'),self.domo,_tr('Qué domo se coloca en el mapa')));self.tabs_add=ChipBar();self.tabs_add.changed.connect(self._on_tab_add);self.sec_add.add(self.tabs_add);self.picker_add=CloudTexturePicker(boton=_C);self.picker_add.lista.currentRowChanged.connect(self._on_elegida);self.picker_add.categoria.currentChanged.connect(self._on_elegida);self.sec_add.add(self.picker_add);self.btn_add=QPushButton(_tr('Añadir al mapa'));self.btn_add.setObjectName(_J);self.btn_add.clicked.connect(self._add);self.sec_add.add(self.btn_add);A.addWidget(self.sec_add);self.sec_mov=Section(_tr('Movimiento'));self.sp_escala=self._spin(1,255);self.fila_escala=_fila(_tr('Repeticiones'),self.sp_escala,_tr('Cuántas veces se repite la textura en el cielo'));self.sec_mov.add_layout(self.fila_escala);self.sp_vel=self._spin(0,1000);self.fila_vel=_fila(_tr(K),self.sp_vel,_tr(L));self.sec_mov.add_layout(self.fila_vel);self.sld_vel=self._slider(self.sp_vel);self.sec_mov.add(self.sld_vel);self.sp_dir=self._spin(0,359);self.sp_dir.setSuffix('°');self.sp_dir.setWrapping(_B);self.fila_dir=_fila(_tr(M),self.sp_dir,_tr('0° va de lado, 90° va hacia el fondo'));self.sec_mov.add_layout(self.fila_dir);self.rumbo=QComboBox();self.rumbo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);self.rumbo.setMinimumContentsLength(1)
		for(I,N)in DIRECCIONES:self.rumbo.addItem(_tr(I.rsplit(_A,1)[0])+'  '+I.rsplit(_A,1)[1])
		self.rumbo.currentIndexChanged.connect(self._on_anim);self.fila_rumbo=_fila(_tr(M),self.rumbo,_tr('Hacia dónde se desplaza la textura'));self.sec_mov.add_layout(self.fila_rumbo);self.sp_paso=QSpinBox();self.sp_paso.setRange(0,127);self.sp_paso.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);self.sp_paso.valueChanged.connect(self._on_anim);self.fila_paso=_fila(_tr(K),self.sp_paso,_tr(L));self.sec_mov.add_layout(self.fila_paso);self.sld_paso=self._slider(self.sp_paso);self.sec_mov.add(self.sld_paso);A.addWidget(self.sec_mov);self.sec_col=Section(_tr('Color'));self.preset=QComboBox();self.preset.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);self.preset.setMinimumContentsLength(1);self.preset.currentIndexChanged.connect(self._on_preset_color);self.sec_col.add_layout(_fila(_tr('Ambiente'),self.preset,_tr('Ajusta el tono del domo y el color de ambiente')));self.btn_color=QPushButton('');self.btn_color.setFixedHeight(22);self.btn_color.setFlat(_B);self.btn_color.clicked.connect(self._pedir_color);self.sec_col.add_layout(_fila(_tr(_K),self.btn_color,_tr('Tiñe todas las nubes conservando su degradado')));self.sl_brillo=QSlider(Qt.Horizontal);self.sl_brillo.setRange(10,255);self.sl_brillo.sliderReleased.connect(self._emit);self.fila_brillo=_fila(_tr('Brillo'),self.sl_brillo,_tr('Por encima de 128 el domo va sobrexpuesto'));self.sec_col.add_layout(self.fila_brillo);A.addWidget(self.sec_col);self.sec_tex=Section(_tr('Textura'));self.tabs_capa=ChipBar();self.tabs_capa.changed.connect(self._on_capa);self.sec_tex.add(self.tabs_capa);self.picker=CloudTexturePicker();self.picker.picked.connect(self._on_textura);self.sec_tex.add(self.picker);A.addWidget(self.sec_tex);self.btn_quitar=QPushButton(_tr('Eliminar nubes'));self.btn_quitar.setToolTip(_tr('Borra el domo y su textura del mapa'));self.btn_quitar.clicked.connect(self.remove_requested.emit);A.addWidget(self.btn_quitar);self.aviso=QLabel('');self.aviso.setWordWrap(_B);self.aviso.setStyleSheet(f"color: {GOLD};");A.addWidget(self.aviso);A.addStretch(1);C.setMinimumWidth(ANCHO_PANEL);self.split.addWidget(C);self.split.setStretchFactor(0,1);self.split.setStretchFactor(1,0);self.split.setSizes([940,ANCHO_PANEL]);D.addWidget(self.split);self.set_formato(formato.BT3)
	def set_formato(self,fmt):
		self.fmt=fmt;bt3=fmt==formato.BT3;self.domo.blockSignals(_B);self.domo.clear()
		if bt3:
			for p in dbes.PRESETS_DOMO:self.domo.addItem(_tr(p[_E]),p[_E])
		else:
			for B in clouds.CAPAS:self.domo.addItem(_tr(B),B)
		self.domo.blockSignals(_C);self.preset.blockSignals(_B);self.preset.clear();self.preset.addItem(_tr('Personalizado'),'')
		for p in dbes.PRESETS_COLOR if bt3 else clouds.PRESETS_LUZ:self.preset.addItem(_tr(p[_E]),p[_E])
		self.preset.blockSignals(_C)
		for(C,D)in((self.fila_dir,_B),(self.fila_rumbo,_C),(self.fila_paso,_C)):
			for i in range(C.count()):
				A=C.itemAt(i).widget()
				if A is not _A:A.setVisible(D==bt3)
		self.sld_paso.setVisible(not bt3);self.sld_vel.setVisible(bt3)
		for i in range(self.fila_escala.count()):
			A=self.fila_escala.itemAt(i).widget()
			if A is not _A:A.setVisible(bt3)
		for i in range(self.fila_vel.count()):
			A=self.fila_vel.itemAt(i).widget()
			if A is not _A:A.setVisible(bt3)
		self.btn_quitar.setVisible(_C)
		for i in range(self.fila_brillo.count()):
			A=self.fila_brillo.itemAt(i).widget()
			if A is not _A:A.setVisible(bt3)
		self._on_domo()
	def _capas_de(self,nombre):
		A=nombre
		if self.fmt==formato.BT3:return dbes.preset_domo(A)['capas']
		return len(clouds.CAPAS.get(A,('',)))
	def _slider(self,spin):B=spin;A=QSlider(Qt.Horizontal);A.setRange(B.minimum(),VEL_MAX_SLIDER);A.setValue(min(VEL_MAX_SLIDER,B.value()));A.valueChanged.connect(lambda v,s=B:_A if self._cargando else s.setValue(int(v)));B.valueChanged.connect(lambda v,s=A:self._sync_slider(s,int(v)));return A
	def _sync_slider(self,sld,valor):
		B=valor;A=sld;C=max(VEL_MAX_SLIDER,B);A.blockSignals(_B)
		if A.maximum()!=C:A.setRange(A.minimum(),C)
		A.setValue(B);A.blockSignals(_C)
	def _spin(self,lo,hi):A=QSpinBox();A.setRange(lo,hi);A.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.valueChanged.connect(self._emit);return A
	def take_view(self,widget):A=widget;self.view_home.insertWidget(0,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def _pestanas(self,barra,n):A=barra;A.blockSignals(_B);A.set_items([_tr('Nube {0}').format(i+1)for i in range(n)]);A.blockSignals(_C)
	def _on_domo(self,*A):n=max(1,self._capas_de(self.domo.currentData()or''));self._elegidas=['']*n;self._pestanas(self.tabs_add,n);self._on_elegida()
	def _on_tab_add(self,*A):
		i=max(0,self.tabs_add.currentIndex())
		if i<len(self._elegidas)and self._elegidas[i]:self.picker_add.seleccionar(self._elegidas[i])
		self._on_elegida()
	def _on_elegida(self,*B):
		i=max(0,self.tabs_add.currentIndex())
		if i<len(self._elegidas):self._elegidas[i]=self.picker_add.archivo()
		if self.info and self.info.get(_D):return
		A=self.picker_add.imagen();self.preview.set_image(pil_to_pixmap(A)if A is not _A else _A,_tr('elige una textura'))
	def _add(self):
		A=[a or self.picker_add.archivo()for a in self._elegidas]
		if all(A):self.add_requested.emit(self.domo.currentData()or'',A)
	def _on_anim(self,*D):
		if self._cargando or not self.info or not self.info.get(_D)or self.fmt==formato.BT3:return
		B,C=DIRECCIONES[max(0,self.rumbo.currentIndex())][1];A=self.sp_paso.value();self.anim_requested.emit(max(0,self.tabs_capa.currentIndex()),B*A,C*A)
	def _mostrar_anim(self):
		B=self.info.get('anim')or[];i=max(0,self.tabs_capa.currentIndex());C,v=B[i]if i<len(B)else(0,0);A=max(abs(int(C)),abs(int(v)));D=0
		for(k,(F,E))in enumerate(DIRECCIONES):
			if A and(int(C),int(v))==(E[0]*A,E[1]*A):D=k;break
		self.rumbo.setCurrentIndex(D);self.sp_paso.setValue(A)
	def _on_capa(self,*C):
		if self._cargando or not self.info:return
		if self.fmt!=formato.BT3 and self.info.get(_D):self._cargando=_B;self._mostrar_anim();self._cargando=_C
		A=self.info.get('imgs')or[];i=max(0,self.tabs_capa.currentIndex());B=A[i]if i<len(A)else _A;self.preview.set_image(pil_to_pixmap(B)if B is not _A else _A,_tr('sin textura de nubes'))
	def _on_textura(self,archivo):self.texture_requested.emit(archivo,max(0,self.tabs_capa.currentIndex()))
	def _pedir_color(self):
		col=QColorDialog.getColor(QColor(*self._color),self,_tr(_K))
		if col.isValid():self._color=col.red(),col.green(),col.blue();self._pintar_muestra();self._aplicar_color()
	def _aplicar_color(self,preset=''):
		if self.fmt==formato.BT3:self._emit(preset=preset)
		elif self.info and self.info.get(_D):self.tint_requested.emit(self._color)
	def _pintar_muestra(self):r,g,b=self._color;self.btn_color.setStyleSheet(f"background: rgb({r},{g},{b}); border: 1px solid #3A3B40; border-radius: 3px;")
	def _on_preset_color(self,*B):
		if self._cargando:return
		A=self.preset.currentData()or'';p=dbes.preset_color(A)if self.fmt==formato.BT3 else clouds.preset_luz(A)
		if p is _A:return
		self._cargando=_B
		if _F in p:self.sl_brillo.setValue(int(round(p[_F])))
		self._color=tuple(p[_G]);self._pintar_muestra();self._cargando=_C;self._aplicar_color(preset=p[_E])
	def load(self,info,editable=_B):
		self._cargando=_B;self.info=info;A=bool(info and info.get(_D))
		for s in(self.sec_col,self.sec_tex):s.setVisible(A)
		self.sec_mov.setVisible(A);self.btn_quitar.setVisible(A);self.sec_add.setVisible(bool(info)and not A);self.btn_add.setEnabled(editable);self.picker_add.setEnabled(editable)
		for w in(self.sp_escala,self.sp_vel,self.sp_dir,self.preset,self.btn_color,self.sl_brillo,self.picker,self.rumbo,self.sp_paso,self.sld_vel,self.sld_paso,self.btn_quitar):w.setEnabled(A and editable)
		if A:
			if self.fmt==formato.BT3:self.sp_escala.setValue(max(1,int(info[_L])));self.sp_vel.setValue(max(0,min(1000,int(info[_H]))));self.sp_dir.setValue(dbes.grados(info[_M]));self.sl_brillo.setValue(int(round(info[_F])))
			self._color=tuple(info[_G]);self._pintar_muestra();self.preset.setCurrentIndex(0);self._pestanas(self.tabs_capa,max(1,len(info.get('imgs')or[])))
		self._cargando=_C
		if not info:self.preview.set_image(_A,_tr('sin nubes'));self.estado.setText(_tr('Este mapa no admite nubes'));self.aviso.setText('')
		elif A:self.estado.setText('');self.aviso.setText(''if self.fmt!=formato.BT3 or info[_H]else _tr('Con velocidad 0 las nubes se quedan quietas'));self._on_capa()
		else:self.estado.setText(_tr('Este mapa no tiene nubes todavía'));self.aviso.setText('');self._on_elegida()
		self.estado.setVisible(bool(self.estado.text()));self.aviso.setVisible(bool(self.aviso.text()))
	def _emit(self,*A,preset=''):
		if self._cargando or not self.info or not self.info.get(_D)or self.fmt!=formato.BT3:return
		self.changed.emit({_L:self.sp_escala.value(),_H:self.sp_vel.value(),_M:self.sp_dir.value(),_G:self._color,_F:float(self.sl_brillo.value()),_I:preset})
