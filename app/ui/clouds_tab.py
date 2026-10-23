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
	D=widget;B=tip;A=QHBoxLayout();A.setContentsMargins(0,0,0,0);C=QLabel(etiqueta);C.setStyleSheet(f"color: {DIM};")
	if B:C.setToolTip(B);D.setToolTip(B)
	A.addWidget(C);A.addWidget(D,1);return A
class ChipBar(QWidget):
	changed=pyqtSignal(int)
	def __init__(A,parent=_A):super().__init__(parent);A.fila=QHBoxLayout(A);A.fila.setContentsMargins(0,0,0,0);A.fila.setSpacing(4);A.grupo=QButtonGroup(A);A.grupo.setExclusive(_B);A.grupo.buttonClicked.connect(lambda _b:A.changed.emit(A.currentIndex()))
	def set_items(B,etiquetas):
		C=etiquetas
		for A in B.grupo.buttons():B.grupo.removeButton(A);A.setParent(_A)
		for(D,E)in enumerate(C):A=QPushButton(E);A.setObjectName(_I);A.setCheckable(_B);A.setChecked(D==0);B.grupo.addButton(A,D);B.fila.addWidget(A)
		B.fila.addStretch(1);B.setVisible(len(C)>1)
	def currentIndex(A):return max(0,A.grupo.checkedId())
	def setCurrentIndex(B,i):
		A=B.grupo.button(i)
		if A is not _A:A.setChecked(_B)
class CloudTexturePicker(QWidget):
	picked=pyqtSignal(str)
	def __init__(A,parent=_A,boton=_B):super().__init__(parent);B=QVBoxLayout(A);B.setContentsMargins(0,0,0,0);B.setSpacing(6);A.categoria=QTabBar();A.categoria.setObjectName('sub');A.categoria.setDocumentMode(_B);A.categoria.setExpanding(_C);A.categoria.currentChanged.connect(A._recargar);B.addWidget(A.categoria);A.lista=QListWidget();A.lista.setViewMode(QListWidget.IconMode);A.lista.setIconSize(QSize(ICONO,ICONO));A.lista.setGridSize(CELDA);A.lista.setResizeMode(QListWidget.Adjust);A.lista.setMovement(QListWidget.Static);A.lista.setSpacing(4);A.lista.setUniformItemSizes(_B);A.lista.setWordWrap(_B);A.lista.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);A.lista.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn);A.lista.setMinimumHeight(CELDA.height()*2+16);A.lista.itemDoubleClicked.connect(lambda _it:A._emitir());B.addWidget(A.lista,1);A.btn=QPushButton(_tr('Usar esta textura'));A.btn.setObjectName(_J);A.btn.clicked.connect(A._emitir);A.btn.setVisible(boton);B.addWidget(A.btn);A._archivos=[];A._categorias=[];A._llenar_categorias()
	def _llenar_categorias(A):
		A.categoria.blockSignals(_B)
		while A.categoria.count():A.categoria.removeTab(0)
		A._categorias=[]
		for m in clouds.momentos():
			if clouds.texturas(m):A.categoria.addTab(_tr(m));A._categorias.append(m)
		A.categoria.setVisible(len(A._categorias)>1);A.categoria.blockSignals(_C);A._recargar()
	def _recargar(A,*F):
		A.lista.clear();A._archivos=[];C=A.categoria.currentIndex();E=A._categorias[C]if 0<=C<len(A._categorias)else''
		for archivo in clouds.texturas(E):
			D=clouds.imagen(archivo)
			if D is _A:continue
			B=QListWidgetItem(clouds.etiqueta(archivo));B.setIcon(QIcon(pil_to_pixmap(D,ICONO)));B.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);A.lista.addItem(B);A._archivos.append(archivo)
		if A._archivos:A.lista.setCurrentRow(0)
	def seleccionar(A,archivo):
		if archivo in A._archivos:A.lista.setCurrentRow(A._archivos.index(archivo))
	def archivo(A):B=A.lista.currentRow();return A._archivos[B]if 0<=B<len(A._archivos)else''
	def imagen(A):archivo=A.archivo();return clouds.imagen(archivo)if archivo else _A
	def _emitir(A):
		archivo=A.archivo()
		if archivo:A.picked.emit(archivo)
class CloudsTab(QWidget):
	changed=pyqtSignal(dict);texture_requested=pyqtSignal(str,int);add_requested=pyqtSignal(str,list);remove_requested=pyqtSignal();tint_requested=pyqtSignal(tuple);anim_requested=pyqtSignal(int,int,int)
	def __init__(A,parent=_A):
		N='Dirección';M='A qué ritmo avanzan las nubes';L='Velocidad';K='panel';super().__init__(parent);A._cargando=_C;A.info=_A;A._color=255,255,255;A._elegidas=[''];A.fmt=formato.BT3;E=QHBoxLayout(A);E.setContentsMargins(0,8,0,0);E.setSpacing(8);A.split=QSplitter(Qt.Horizontal);F=QFrame();F.setObjectName(K);G=QVBoxLayout(F);G.setContentsMargins(6,6,6,6);G.setSpacing(6);A.view_home=G;A.split.addWidget(F);D=QFrame();D.setObjectName(K);H=QVBoxLayout(D);H.setContentsMargins(0,0,0,0);C=QScrollArea();C.setWidgetResizable(_B);C.setFrameShape(QFrame.NoFrame);C.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);I=QWidget();B=QVBoxLayout(I);B.setContentsMargins(10,10,10,10);B.setSpacing(6);C.setWidget(I);H.addWidget(C);A.estado=QLabel('');A.estado.setWordWrap(_B);A.estado.setObjectName('dim');A.estado.setVisible(_C);B.addWidget(A.estado);A.preview=ScaledPreview();A.preview.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.preview.setFixedHeight(170);B.addWidget(A.preview);A.sec_add=Section(_tr('Añadir nubes'));A.domo=QComboBox();A.domo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.domo.setMinimumContentsLength(1);A.domo.currentIndexChanged.connect(A._on_domo);A.sec_add.add_layout(_fila(_tr('Forma'),A.domo,_tr('Qué domo se coloca en el mapa')));A.tabs_add=ChipBar();A.tabs_add.changed.connect(A._on_tab_add);A.sec_add.add(A.tabs_add);A.picker_add=CloudTexturePicker(boton=_C);A.picker_add.lista.currentRowChanged.connect(A._on_elegida);A.picker_add.categoria.currentChanged.connect(A._on_elegida);A.sec_add.add(A.picker_add);A.btn_add=QPushButton(_tr('Añadir al mapa'));A.btn_add.setObjectName(_J);A.btn_add.clicked.connect(A._add);A.sec_add.add(A.btn_add);B.addWidget(A.sec_add);A.sec_mov=Section(_tr('Movimiento'));A.sp_escala=A._spin(1,255);A.fila_escala=_fila(_tr('Repeticiones'),A.sp_escala,_tr('Cuántas veces se repite la textura en el cielo'));A.sec_mov.add_layout(A.fila_escala);A.sp_vel=A._spin(0,1000);A.fila_vel=_fila(_tr(L),A.sp_vel,_tr(M));A.sec_mov.add_layout(A.fila_vel);A.sld_vel=A._slider(A.sp_vel);A.sec_mov.add(A.sld_vel);A.sp_dir=A._spin(0,359);A.sp_dir.setSuffix('°');A.sp_dir.setWrapping(_B);A.fila_dir=_fila(_tr(N),A.sp_dir,_tr('0° va de lado, 90° va hacia el fondo'));A.sec_mov.add_layout(A.fila_dir);A.rumbo=QComboBox();A.rumbo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.rumbo.setMinimumContentsLength(1)
		for(J,O)in DIRECCIONES:A.rumbo.addItem(_tr(J.rsplit(_A,1)[0])+'  '+J.rsplit(_A,1)[1])
		A.rumbo.currentIndexChanged.connect(A._on_anim);A.fila_rumbo=_fila(_tr(N),A.rumbo,_tr('Hacia dónde se desplaza la textura'));A.sec_mov.add_layout(A.fila_rumbo);A.sp_paso=QSpinBox();A.sp_paso.setRange(0,127);A.sp_paso.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.sp_paso.valueChanged.connect(A._on_anim);A.fila_paso=_fila(_tr(L),A.sp_paso,_tr(M));A.sec_mov.add_layout(A.fila_paso);A.sld_paso=A._slider(A.sp_paso);A.sec_mov.add(A.sld_paso);B.addWidget(A.sec_mov);A.sec_col=Section(_tr('Color'));A.preset=QComboBox();A.preset.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.preset.setMinimumContentsLength(1);A.preset.currentIndexChanged.connect(A._on_preset_color);A.sec_col.add_layout(_fila(_tr('Ambiente'),A.preset,_tr('Ajusta el tono del domo y el color de ambiente')));A.btn_color=QPushButton('');A.btn_color.setFixedHeight(22);A.btn_color.setFlat(_B);A.btn_color.clicked.connect(A._pedir_color);A.sec_col.add_layout(_fila(_tr(_K),A.btn_color,_tr('Tiñe todas las nubes conservando su degradado')));A.sl_brillo=QSlider(Qt.Horizontal);A.sl_brillo.setRange(10,255);A.sl_brillo.sliderReleased.connect(A._emit);A.fila_brillo=_fila(_tr('Brillo'),A.sl_brillo,_tr('Por encima de 128 el domo va sobrexpuesto'));A.sec_col.add_layout(A.fila_brillo);B.addWidget(A.sec_col);A.sec_tex=Section(_tr('Textura'));A.tabs_capa=ChipBar();A.tabs_capa.changed.connect(A._on_capa);A.sec_tex.add(A.tabs_capa);A.picker=CloudTexturePicker();A.picker.picked.connect(A._on_textura);A.sec_tex.add(A.picker);B.addWidget(A.sec_tex);A.btn_quitar=QPushButton(_tr('Eliminar nubes'));A.btn_quitar.setToolTip(_tr('Borra el domo y su textura del mapa'));A.btn_quitar.clicked.connect(A.remove_requested.emit);B.addWidget(A.btn_quitar);A.aviso=QLabel('');A.aviso.setWordWrap(_B);A.aviso.setStyleSheet(f"color: {GOLD};");B.addWidget(A.aviso);B.addStretch(1);D.setMinimumWidth(ANCHO_PANEL);A.split.addWidget(D);A.split.setStretchFactor(0,1);A.split.setStretchFactor(1,0);A.split.setSizes([940,ANCHO_PANEL]);E.addWidget(A.split);A.set_formato(formato.BT3)
	def set_formato(A,fmt):
		A.fmt=fmt;bt3=fmt==formato.BT3;A.domo.blockSignals(_B);A.domo.clear()
		if bt3:
			for p in dbes.PRESETS_DOMO:A.domo.addItem(_tr(p[_E]),p[_E])
		else:
			for D in clouds.CAPAS:A.domo.addItem(_tr(D),D)
		A.domo.blockSignals(_C);A.preset.blockSignals(_B);A.preset.clear();A.preset.addItem(_tr('Personalizado'),'')
		for p in dbes.PRESETS_COLOR if bt3 else clouds.PRESETS_LUZ:A.preset.addItem(_tr(p[_E]),p[_E])
		A.preset.blockSignals(_C)
		for(E,F)in((A.fila_dir,_B),(A.fila_rumbo,_C),(A.fila_paso,_C)):
			for C in range(E.count()):
				B=E.itemAt(C).widget()
				if B is not _A:B.setVisible(F==bt3)
		A.sld_paso.setVisible(not bt3);A.sld_vel.setVisible(bt3)
		for C in range(A.fila_escala.count()):
			B=A.fila_escala.itemAt(C).widget()
			if B is not _A:B.setVisible(bt3)
		for C in range(A.fila_vel.count()):
			B=A.fila_vel.itemAt(C).widget()
			if B is not _A:B.setVisible(bt3)
		A.btn_quitar.setVisible(_C)
		for C in range(A.fila_brillo.count()):
			B=A.fila_brillo.itemAt(C).widget()
			if B is not _A:B.setVisible(bt3)
		A._on_domo()
	def _capas_de(B,nombre):
		A=nombre
		if B.fmt==formato.BT3:return dbes.preset_domo(A)['capas']
		return len(clouds.CAPAS.get(A,('',)))
	def _slider(C,spin):B=spin;A=QSlider(Qt.Horizontal);A.setRange(B.minimum(),VEL_MAX_SLIDER);A.setValue(min(VEL_MAX_SLIDER,B.value()));A.valueChanged.connect(lambda v,s=B:_A if C._cargando else s.setValue(int(v)));B.valueChanged.connect(lambda v,s=A:C._sync_slider(s,int(v)));return A
	def _sync_slider(D,sld,valor):
		B=valor;A=sld;C=max(VEL_MAX_SLIDER,B);A.blockSignals(_B)
		if A.maximum()!=C:A.setRange(A.minimum(),C)
		A.setValue(B);A.blockSignals(_C)
	def _spin(B,lo,hi):A=QSpinBox();A.setRange(lo,hi);A.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.valueChanged.connect(B._emit);return A
	def take_view(B,widget):A=widget;B.view_home.insertWidget(0,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def _pestanas(B,barra,n):A=barra;A.blockSignals(_B);A.set_items([_tr('Nube {0}').format(A+1)for A in range(n)]);A.blockSignals(_C)
	def _on_domo(A,*C):B=max(1,A._capas_de(A.domo.currentData()or''));A._elegidas=['']*B;A._pestanas(A.tabs_add,B);A._on_elegida()
	def _on_tab_add(A,*C):
		B=max(0,A.tabs_add.currentIndex())
		if B<len(A._elegidas)and A._elegidas[B]:A.picker_add.seleccionar(A._elegidas[B])
		A._on_elegida()
	def _on_elegida(A,*D):
		B=max(0,A.tabs_add.currentIndex())
		if B<len(A._elegidas):A._elegidas[B]=A.picker_add.archivo()
		if A.info and A.info.get(_D):return
		C=A.picker_add.imagen();A.preview.set_image(pil_to_pixmap(C)if C is not _A else _A,_tr('elige una textura'))
	def _add(A):
		B=[B or A.picker_add.archivo()for B in A._elegidas]
		if all(B):A.add_requested.emit(A.domo.currentData()or'',B)
	def _on_anim(A,*E):
		if A._cargando or not A.info or not A.info.get(_D)or A.fmt==formato.BT3:return
		C,D=DIRECCIONES[max(0,A.rumbo.currentIndex())][1];B=A.sp_paso.value();A.anim_requested.emit(max(0,A.tabs_capa.currentIndex()),C*B,D*B)
	def _mostrar_anim(A):
		C=A.info.get('anim')or[];D=max(0,A.tabs_capa.currentIndex());E,F=C[D]if D<len(C)else(0,0);B=max(abs(int(E)),abs(int(F)));G=0
		for(I,(J,H))in enumerate(DIRECCIONES):
			if B and(int(E),int(F))==(H[0]*B,H[1]*B):G=I;break
		A.rumbo.setCurrentIndex(G);A.sp_paso.setValue(B)
	def _on_capa(A,*E):
		if A._cargando or not A.info:return
		if A.fmt!=formato.BT3 and A.info.get(_D):A._cargando=_B;A._mostrar_anim();A._cargando=_C
		B=A.info.get('imgs')or[];C=max(0,A.tabs_capa.currentIndex());D=B[C]if C<len(B)else _A;A.preview.set_image(pil_to_pixmap(D)if D is not _A else _A,_tr('sin textura de nubes'))
	def _on_textura(A,archivo):A.texture_requested.emit(archivo,max(0,A.tabs_capa.currentIndex()))
	def _pedir_color(A):
		B=QColorDialog.getColor(QColor(*A._color),A,_tr(_K))
		if B.isValid():A._color=B.red(),B.green(),B.blue();A._pintar_muestra();A._aplicar_color()
	def _aplicar_color(A,preset=''):
		if A.fmt==formato.BT3:A._emit(preset=preset)
		elif A.info and A.info.get(_D):A.tint_requested.emit(A._color)
	def _pintar_muestra(A):B,C,D=A._color;A.btn_color.setStyleSheet(f"background: rgb({B},{C},{D}); border: 1px solid #3A3B40; border-radius: 3px;")
	def _on_preset_color(A,*C):
		if A._cargando:return
		B=A.preset.currentData()or'';p=dbes.preset_color(B)if A.fmt==formato.BT3 else clouds.preset_luz(B)
		if p is _A:return
		A._cargando=_B
		if _F in p:A.sl_brillo.setValue(int(round(p[_F])))
		A._color=tuple(p[_G]);A._pintar_muestra();A._cargando=_C;A._aplicar_color(preset=p[_E])
	def load(A,info,editable=_B):
		D=editable;B=info;A._cargando=_B;A.info=B;C=bool(B and B.get(_D))
		for E in(A.sec_col,A.sec_tex):E.setVisible(C)
		A.sec_mov.setVisible(C);A.btn_quitar.setVisible(C);A.sec_add.setVisible(bool(B)and not C);A.btn_add.setEnabled(D);A.picker_add.setEnabled(D)
		for F in(A.sp_escala,A.sp_vel,A.sp_dir,A.preset,A.btn_color,A.sl_brillo,A.picker,A.rumbo,A.sp_paso,A.sld_vel,A.sld_paso,A.btn_quitar):F.setEnabled(C and D)
		if C:
			if A.fmt==formato.BT3:A.sp_escala.setValue(max(1,int(B[_L])));A.sp_vel.setValue(max(0,min(1000,int(B[_H]))));A.sp_dir.setValue(dbes.grados(B[_M]));A.sl_brillo.setValue(int(round(B[_F])))
			A._color=tuple(B[_G]);A._pintar_muestra();A.preset.setCurrentIndex(0);A._pestanas(A.tabs_capa,max(1,len(B.get('imgs')or[])))
		A._cargando=_C
		if not B:A.preview.set_image(_A,_tr('sin nubes'));A.estado.setText(_tr('Este mapa no admite nubes'));A.aviso.setText('')
		elif C:A.estado.setText('');A.aviso.setText(''if A.fmt!=formato.BT3 or B[_H]else _tr('Con velocidad 0 las nubes se quedan quietas'));A._on_capa()
		else:A.estado.setText(_tr('Este mapa no tiene nubes todavía'));A.aviso.setText('');A._on_elegida()
		A.estado.setVisible(bool(A.estado.text()));A.aviso.setVisible(bool(A.aviso.text()))
	def _emit(A,*B,preset=''):
		if A._cargando or not A.info or not A.info.get(_D)or A.fmt!=formato.BT3:return
		A.changed.emit({_L:A.sp_escala.value(),_H:A.sp_vel.value(),_M:A.sp_dir.value(),_G:A._color,_F:float(A.sl_brillo.value()),_I:preset})
