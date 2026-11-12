_T='sombra'
_S='angulo'
_R='alcance'
_Q='energia'
_P='activa'
_O='rebote'
_N='oclusion'
_M='sombra_lejana'
_L='suavizado'
_K='exposicion'
_J='intensidad_ambiente'
_I='nombre'
_H='Colores del mapa'
_G='pincel'
_F='seleccion'
_E='color'
_D='ambiente'
_C=None
_B=False
_A=True
import os
from PyQt5.QtCore import Qt,pyqtSignal,QSize
from PyQt5.QtGui import QColor,QIcon
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QGridLayout,QLabel,QFrame,QPushButton,QCheckBox,QComboBox,QSlider,QSpinBox,QColorDialog,QSizePolicy,QToolButton,QScrollArea,QListWidget,QListWidgetItem,QTreeWidget,QTreeWidgetItem,QSplitter
from..core.vpaint import NEUTRO,cuantizar
from..core import luces as LUZ,recursos
from.widgets import Section
from.props import VIEW_GRUPOS
from.outliner import group_name
from.theme import DIM,GOLD
from..core.idioma import t as _tr
ICON_DIR=recursos.assets('tools')
LUZ_ICON_DIR=recursos.assets('luces')
HERRAMIENTAS=(_F,'Selección'),(_G,'Pincel')
COLUMNAS=8
MODOS=('Mezclar','mezclar'),('Aclarar','aclarar'),('Oscurecer','oscurecer'),('Suavizar','suavizar')
def tool_icon(nombre):path=os.path.join(ICON_DIR,f"{nombre}.png");return QIcon(path)if os.path.isfile(path)else QIcon()
def luz_icon(nombre):path=os.path.join(LUZ_ICON_DIR,f"{nombre}.png");return QIcon(path)if os.path.isfile(path)else QIcon()
class Swatch(QPushButton):
	def __init__(self,rgb,alto=22,parent=_C):super().__init__(parent);self.rgb=tuple(rgb);self.setFixedHeight(alto);self.setCursor(Qt.PointingHandCursor);self.paint(self.rgb)
	def paint(self,rgb):A=rgb;self.rgb=tuple(A);self.setStyleSheet(f"background: rgb({A[0]},{A[1]},{A[2]}); border: 1px solid #3A3B40; border-radius: 4px;")
class PaintTab(QWidget):
	fill_requested=pyqtSignal(tuple);settings_changed=pyqtSignal();clear_selection=pyqtSignal();option_changed=pyqtSignal(str,bool);tool_changed=pyqtSignal();light_enter=pyqtSignal();light_apply=pyqtSignal();light_cancel=pyqtSignal();light_add=pyqtSignal(str);light_delete=pyqtSignal();light_selected=pyqtSignal(int);lights_changed=pyqtSignal();light_exclude_clear=pyqtSignal();light_preset=pyqtSignal(str);exclusion_changed=pyqtSignal(object,bool)
	def __init__(self,parent=_C):
		Y='Intensidad %';X='Color';W='preset';V='primary';U='panel';N='ghost';super().__init__(parent);self.color=NEUTRO;self.tool=_F;self._quiet=_B;self.light_mode=_B;self._exc_items={};self._luces=[];self._ajustes=LUZ.ajustes_de(_C);M=QHBoxLayout(self);M.setContentsMargins(0,0,0,0);M.setSpacing(0);self.split=QSplitter(Qt.Horizontal);self.split.setChildrenCollapsible(_B);self.split.setHandleWidth(8);M.addWidget(self.split);J=QFrame();J.setObjectName(U);O=QVBoxLayout(J);O.setContentsMargins(1,1,1,1);self.view_slot=J;self.slot_layout=O;self.split.addWidget(J);right=QFrame();right.setObjectName(U);right.setMinimumWidth(280);right.setMaximumWidth(560);F=QVBoxLayout(right);F.setContentsMargins(10,10,10,10);F.setSpacing(8);self.btn_mode=QPushButton(_tr('Entrar en modo luz'));self.btn_mode.setObjectName(V);self.btn_mode.clicked.connect(self.light_enter.emit);F.addWidget(self.btn_mode);self.scroll=QScrollArea();self.scroll.setWidgetResizable(_A);self.scroll.setFrameShape(QFrame.NoFrame);self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);P=QWidget();G=QVBoxLayout(P);G.setContentsMargins(0,0,4,0);G.setSpacing(8);self.scroll.setWidget(P);F.addWidget(self.scroll,1);self.paint_panel=QWidget();D=QVBoxLayout(self.paint_panel);D.setContentsMargins(0,0,0,0);D.setSpacing(8);G.addWidget(self.paint_panel);Q=QLabel(_tr('Herramienta'));Q.setObjectName('h2');D.addWidget(Q);K=QHBoxLayout();K.setSpacing(6);self._tools={}
		for(clave,etiqueta)in HERRAMIENTAS:
			B=QToolButton();B.setObjectName(W);B.setCheckable(_A);B.setToolTip(_tr(etiqueta));B.setToolTipDuration(4000);H=tool_icon(clave)
			if H.isNull():B.setText(_tr(etiqueta));B.setToolButtonStyle(Qt.ToolButtonTextOnly)
			else:B.setIcon(H);B.setIconSize(QSize(58,58));B.setToolButtonStyle(Qt.ToolButtonIconOnly)
			B.setFixedSize(62,62);B.clicked.connect(lambda _c,k=clave:self.set_tool(k));self._tools[clave]=B;K.addWidget(B)
		K.addStretch(1);D.addLayout(K);self.brush_box=QWidget();A=QVBoxLayout(self.brush_box);A.setContentsMargins(0,0,0,0);A.setSpacing(8);self.big=Swatch(self.color,42);self.big.clicked.connect(self._pick_color);A.addWidget(self.big);self.pal_head=QLabel(_tr(_H));self.pal_head.setStyleSheet(f"color: {DIM};");A.addWidget(self.pal_head);self.pal_area=QScrollArea();self.pal_area.setWidgetResizable(_A);self.pal_area.setFrameShape(QFrame.NoFrame);self.pal_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);self.pal_area.setMinimumHeight(90);self.pal_area.setMaximumHeight(150);self.pal_holder=QWidget();self.pal_grid=QGridLayout(self.pal_holder);self.pal_grid.setSpacing(3);self.pal_grid.setContentsMargins(0,0,0,0);self.pal_area.setWidget(self.pal_holder);A.addWidget(self.pal_area);self.modo=QComboBox();self.modo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);self.modo.setMinimumContentsLength(1);self.modo.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed)
		for(Z,h)in MODOS:self.modo.addItem(Z)
		A.addLayout(self._row(_tr('Modo'),self.modo));self.size_slider,self.size_spin=self._slider(6,400,60);A.addLayout(self._row(_tr('Tamaño'),self.size_spin));A.addWidget(self.size_slider);self.force_slider,self.force_spin=self._slider(1,100,60);A.addLayout(self._row(_tr('Fuerza'),self.force_spin));A.addWidget(self.force_slider);self.chk_opac=QCheckBox(_tr('Pintar también la opacidad'));self.chk_opac.setToolTip(_tr('Al pintar, el vértice se lleva al valor de opacidad elegido'));self.chk_opac.toggled.connect(self._on_opac_toggle);A.addWidget(self.chk_opac);self.opac_slider,self.opac_spin=self._slider(0,100,100);self.opac_spin.setSuffix(' %');self.fila_opac=self._row(_tr('Opacidad'),self.opac_spin);A.addLayout(self.fila_opac);A.addWidget(self.opac_slider);self._on_opac_toggle(_B);self.chk_face=QCheckBox(_tr('Pintar solo la cara visible'));self.chk_face.setChecked(_A);A.addWidget(self.chk_face);self.chk_sel=QCheckBox(_tr('Limitar a la selección'));A.addWidget(self.chk_sel);D.addWidget(self.brush_box);self.btn_fill=QPushButton(_tr('Rellenar la selección'));self.btn_fill.clicked.connect(lambda:self.fill_requested.emit(self.color));D.addWidget(self.btn_fill);self.btn_neutro=QPushButton(_tr('Devolver al tono base'));self.btn_neutro.clicked.connect(lambda:self.fill_requested.emit(NEUTRO));D.addWidget(self.btn_neutro);self.sec_view=Section(_tr('Vista'),expanded=_B);self._boxes={}
		for(a,c)in VIEW_GRUPOS:
			R=QLabel(_tr(a));R.setStyleSheet(f"color: {GOLD}; font-size: 11px; font-weight: 600; margin-top: 4px;");self.sec_view.add(R)
			for(key,label)in c:S=QCheckBox(_tr(label));S.stateChanged.connect(lambda _s,k=key:self.option_changed.emit(k,self.sender().isChecked()));self._boxes[key]=self.sec_view.add(S)
		D.addWidget(self.sec_view);D.addStretch(1);self.info=QLabel('');self.info.setStyleSheet(f"color: {DIM};");self.info.setWordWrap(_A);D.addWidget(self.info);self.light_panel=QWidget();E=QVBoxLayout(self.light_panel);E.setContentsMargins(0,0,0,0);E.setSpacing(8);G.addWidget(self.light_panel);G.addStretch(1);self.light_head=QLabel(_tr('MODO LUZ'));self.light_head.setStyleSheet(f"color: {GOLD}; font-weight: 700;");E.addWidget(self.light_head);self.sec_preset=Section(_tr('Ambientes listos'),expanded=_A);self.preset_list=QListWidget();self.preset_list.setFixedHeight(120)
		for T in LUZ.PRESETS:it=QListWidgetItem(_tr(T[_I]));it.setData(Qt.UserRole,T['clave']);self.preset_list.addItem(it)
		self.preset_list.currentRowChanged.connect(self._on_preset_row);self.sec_preset.add(self.preset_list);self.btn_preset=QPushButton(_tr('Aplicar ambiente'));self.btn_preset.setEnabled(_B);self.btn_preset.clicked.connect(self._on_preset_apply);self.sec_preset.add(self.btn_preset);E.addWidget(self.sec_preset);anadir=QLabel(_tr('Añadir luz'));anadir.setStyleSheet(f"color: {DIM};");E.addWidget(anadir);L=QHBoxLayout();L.setSpacing(5)
		for(clave,etiqueta)in LUZ.TIPOS:
			b=QToolButton();b.setObjectName(W);b.setToolTip(_tr(etiqueta));b.setToolTipDuration(4000);H=luz_icon(clave)
			if H.isNull():b.setText(_tr(etiqueta));b.setToolButtonStyle(Qt.ToolButtonTextOnly)
			else:b.setIcon(H);b.setIconSize(QSize(46,46));b.setToolButtonStyle(Qt.ToolButtonIconOnly)
			b.setFixedSize(52,52);b.clicked.connect(lambda _c,k=clave:self.light_add.emit(k));L.addWidget(b)
		L.addStretch(1);E.addLayout(L);self.light_list=QListWidget();self.light_list.setFixedHeight(110);self.light_list.currentRowChanged.connect(self._on_row);self.light_list.itemChanged.connect(self._on_item_check);E.addWidget(self.light_list);self.lp_box=QWidget();C=QVBoxLayout(self.lp_box);C.setContentsMargins(0,0,0,0);C.setSpacing(4);self.lp_color=Swatch((255,244,224),30);C.addWidget(self._row_widget(_tr(X),self.lp_color,ancho=110));self.lp_color.clicked.connect(self._pick_light_color);self.lp_energia,self.bloque_energia=self._bloque(_tr(Y),5,600,100);C.addWidget(self.bloque_energia);self.lp_alcance,self.bloque_alcance=self._bloque(_tr('Alcance'),10,20000,400);C.addWidget(self.bloque_alcance);self.lp_radio,self.bloque_radio=self._bloque(_tr('Suavidad de sombra'),0,400,8);C.addWidget(self.bloque_radio);self.lp_angulo,self.bloque_angulo=self._bloque(_tr('Ángulo'),5,120,45);C.addWidget(self.bloque_angulo);self.lp_ancho,self.bloque_ancho=self._bloque(_tr('Ancho'),5,10000,120);C.addWidget(self.bloque_ancho);self.lp_alto,self.bloque_alto=self._bloque(_tr('Alto'),5,10000,120);C.addWidget(self.bloque_alto);self.lp_sombra=QCheckBox(_tr('Proyecta sombra'));self.lp_sombra.setChecked(_A);C.addWidget(self.lp_sombra);self.btn_luz_del=QPushButton(_tr('Eliminar luz'));self.btn_luz_del.setObjectName(N);self.btn_luz_del.clicked.connect(self.light_delete.emit);C.addWidget(self.btn_luz_del);E.addWidget(self.lp_box);self.sec_amb=Section(_tr('Ambiente'),expanded=_A);self.amb_color=Swatch(tuple(self._ajustes[_D]),26);self.amb_color.clicked.connect(self._pick_ambient_color);self.sec_amb.add(self._row_widget(_tr(X),self.amb_color,ancho=110));self.amb_spin,d=self._bloque(_tr(Y),0,300,100);self.sec_amb.add(d);self.exp_spin,e=self._bloque(_tr('Exposición %'),20,400,100);self.sec_amb.add(e);self.suave_spin,f=self._bloque(_tr('Suavizado %'),0,100,50);self.sec_amb.add(f);self.sesgo_spin,g=self._bloque(_tr('Separación de sombra %'),0,400,100);self.sesgo_spin.setToolTip(_tr('Súbelo si aparecen sombras donde no hay nada que las proyecte'));self.sesgo_spin.setToolTipDuration(6000);self.sec_amb.add(g);self.chk_lejos=QCheckBox(_tr('El escenario lejano proyecta sombra'));self.sec_amb.add(self.chk_lejos);self.chk_ao=QCheckBox(_tr('Oclusión ambiental'));self.chk_ao.setChecked(_A);self.sec_amb.add(self.chk_ao);self.chk_rebote=QCheckBox(_tr('Rebote de color'));self.chk_rebote.setChecked(_A);self.sec_amb.add(self.chk_rebote);E.addWidget(self.sec_amb);self.sec_bake=Section(_tr('Partes excluidas'),expanded=_A);self.exc_tree=QTreeWidget();self.exc_tree.setHeaderHidden(_A);self.exc_tree.setFixedHeight(220);self.exc_tree.itemChanged.connect(self._on_exc_item);self.sec_bake.add(self.exc_tree);self.exc_info=QLabel('');self.exc_info.setStyleSheet(f"color: {DIM};");self.sec_bake.add(self.exc_info);self.btn_exc_clear=QPushButton(_tr('Vaciar la lista'));self.btn_exc_clear.setObjectName(N);self.btn_exc_clear.clicked.connect(self.light_exclude_clear.emit);self.sec_bake.add(self.btn_exc_clear);self.chk_cielo=QCheckBox(_tr('Pintar también el cielo'));self.sec_bake.add(self.chk_cielo);E.addWidget(self.sec_bake);I=QHBoxLayout();I.setSpacing(6);self.btn_luz_ok=QPushButton(_tr('Aplicar'));self.btn_luz_ok.setObjectName(V);self.btn_luz_ok.clicked.connect(self.light_apply.emit);self.btn_luz_no=QPushButton(_tr('Cancelar'));self.btn_luz_no.setObjectName(N);self.btn_luz_no.clicked.connect(self.light_cancel.emit);I.addWidget(self.btn_luz_ok);I.addWidget(self.btn_luz_no);self.light_foot=QWidget();self.light_foot.setLayout(I);I.setContentsMargins(0,0,0,0);self.light_foot.setVisible(_B);F.addWidget(self.light_foot);self.light_panel.setVisible(_B);self.split.addWidget(right);self.split.setStretchFactor(0,1);self.split.setStretchFactor(1,0);self.split.setSizes([900,300])
		for w in(self.size_spin,self.force_spin):w.valueChanged.connect(self._on_change)
		self.modo.currentIndexChanged.connect(self._on_change);self.chk_face.stateChanged.connect(self._on_change);self.lp_energia.valueChanged.connect(self._on_light_param);self.lp_alcance.valueChanged.connect(self._on_light_param);self.lp_radio.valueChanged.connect(self._on_light_param);self.lp_angulo.valueChanged.connect(self._on_light_param);self.lp_ancho.valueChanged.connect(self._on_light_param);self.lp_alto.valueChanged.connect(self._on_light_param);self.lp_sombra.stateChanged.connect(self._on_light_param);self.amb_spin.valueChanged.connect(self._on_ambient);self.exp_spin.valueChanged.connect(self._on_ambient);self.suave_spin.valueChanged.connect(self._on_ambient);self.sesgo_spin.valueChanged.connect(self._on_ambient);self.chk_lejos.stateChanged.connect(self._on_ambient);self.chk_ao.stateChanged.connect(self._on_ambient);self.chk_rebote.stateChanged.connect(self._on_ambient);self.set_tool(_F)
	def load_palette(self,colores):
		A=colores
		while self.pal_grid.count():
			it=self.pal_grid.takeAt(0)
			if it.widget()is not _C:it.widget().deleteLater()
		A=list(A or[])
		for(i,B)in enumerate(A):s=Swatch(B,20);s.setToolTip('%02X%02X%02X'%tuple(B));s.clicked.connect(lambda _c,c=tuple(B):self.set_color(c));self.pal_grid.addWidget(s,i//COLUMNAS,i%COLUMNAS)
		self.pal_head.setText(_tr('Colores del mapa · {0}').format(len(A))if A else _tr(_H))
		if A:self.set_color(A[0])
	def _row(self,texto,widget,ancho=_C):
		A=widget;row=QHBoxLayout();lab=QLabel(texto);lab.setStyleSheet(f"color: {DIM};");row.addWidget(lab);row.addStretch(1)
		if ancho:A.setFixedWidth(ancho)
		row.addWidget(A);return row
	def _row_widget(self,texto,widget,ancho=_C):w=QWidget();A=self._row(texto,widget,ancho);A.setContentsMargins(0,0,0,0);w.setLayout(A);return w
	def _slider(self,lo,hi,valor):C=valor;B=QSlider(Qt.Horizontal);B.setRange(lo,hi);B.setValue(C);A=QSpinBox();A.setRange(lo,hi);A.setValue(C);A.setFixedWidth(64);B.valueChanged.connect(A.setValue);A.valueChanged.connect(B.setValue);return B,A
	def _spin(self,lo,hi,valor):A=QSpinBox();A.setRange(lo,hi);A.setValue(valor);A.setFixedWidth(74);return A
	def _bloque(self,texto,lo,hi,valor):A=QWidget();col=QVBoxLayout(A);col.setContentsMargins(0,0,0,0);col.setSpacing(1);C,B=self._slider(lo,hi,valor);col.addWidget(self._row_widget(texto,B));col.addWidget(C);return B,A
	def _on_change(self,_v=_C):
		if not self._quiet:self.settings_changed.emit()
	def _pick_color(self):
		col=QColorDialog.getColor(QColor(*self.color),self,_tr('Color del pincel'))
		if col.isValid():self.set_color(cuantizar((col.red(),col.green(),col.blue())))
	def set_tool(self,clave):
		self.tool=clave
		for(k,A)in self._tools.items():A.blockSignals(_A);A.setChecked(k==clave);A.blockSignals(_B)
		B=clave==_G;self.brush_box.setVisible(B)
		for w in(self.btn_fill,self.btn_neutro):w.setEnabled(not B)
		self.tool_changed.emit()
	def painting(self):return self.tool==_G and not self.light_mode
	def set_color(self,rgb):self.color=tuple(int(A)for A in cuantizar(rgb));self.big.paint(self.color)
	def set_radius(self,valor):self._quiet=_A;self.size_spin.setValue(int(valor));self._quiet=_B
	def sync_options(self,gl):
		for(key,A)in self._boxes.items():A.blockSignals(_A);A.setChecked(bool(getattr(gl,key)));A.blockSignals(_B)
	def radius(self):return int(self.size_spin.value())
	def force(self):return self.force_spin.value()/1e2
	def opacidad(self):
		if not self.chk_opac.isChecked():return
		n=int(round(self.opac_spin.value()*15./1e2));return 0 if n==0 else n<<4|15
	def _on_opac_toggle(self,on):
		for i in range(self.fila_opac.count()):
			A=self.fila_opac.itemAt(i).widget()
			if A is not _C:A.setVisible(bool(on))
		self.opac_slider.setVisible(bool(on))
	def mode(self):return MODOS[max(0,self.modo.currentIndex())][1]
	def only_facing(self):return self.chk_face.isChecked()
	def only_selection(self):return self.chk_sel.isChecked()
	def set_info(self,texto):self.info.setText(texto)
	def take_view(self,widget):
		A=widget
		if A.parent()is not self.view_slot:self.slot_layout.addWidget(A)
	def set_light_mode(self,on):
		self.light_mode=bool(on);self.paint_panel.setVisible(not self.light_mode);self.light_panel.setVisible(self.light_mode);self.light_foot.setVisible(self.light_mode);self.btn_mode.setVisible(not self.light_mode);self.scroll.verticalScrollBar().setValue(0)
		if self.light_mode:self.refresh_lights(self.light_list.currentRow())
		self.tool_changed.emit()
	def load_lights(self,lista,ajustes):A=ajustes;self._luces=lista;self._ajustes=A;B=self.light_list.currentRow();self._quiet=_A;self.amb_color.paint(tuple(int(A)for A in A[_D]));self.amb_spin.setValue(int(round(A[_J]*100)));self.exp_spin.setValue(int(round(A.get(_K,1.)*100)));self.suave_spin.setValue(int(round(A.get(_L,.5)*100)));self.sesgo_spin.setValue(int(round(A.get('sesgo',1.)*100)));self.chk_lejos.setChecked(bool(A.get(_M,_B)));self.chk_ao.setChecked(bool(A.get(_N,_A)));self.chk_rebote.setChecked(bool(A.get(_O,_A)));self._quiet=_B;self.refresh_lights(B)
	def refresh_lights(self,sel=-1):
		self._quiet=_A;self.light_list.blockSignals(_A);self.light_list.clear()
		for A in self._luces:it=QListWidgetItem(A[_I]);it.setFlags(it.flags()|Qt.ItemIsUserCheckable);it.setCheckState(Qt.Checked if A.get(_P,_A)else Qt.Unchecked);self.light_list.addItem(it)
		if 0<=sel<len(self._luces):self.light_list.setCurrentRow(sel)
		self.light_list.blockSignals(_B);self._quiet=_B;self._show_params(self.current_light())
	def select_light(self,fila):self.light_list.blockSignals(_A);self.light_list.setCurrentRow(-1 if fila is _C else fila);self.light_list.blockSignals(_B);self._show_params(self.current_light())
	def current_light(self):f=self.light_list.currentRow();return f if 0<=f<len(self._luces)else-1
	def _on_row(self,fila):
		A=fila
		if self._quiet:return
		self._show_params(A if 0<=A<len(self._luces)else-1);self.light_selected.emit(A)
	def _on_item_check(self,item):
		if self._quiet:return
		A=self.light_list.row(item)
		if 0<=A<len(self._luces):self._luces[A][_P]=item.checkState()==Qt.Checked;self.lights_changed.emit()
	def _show_params(self,fila):
		C=0<=fila<len(self._luces);self.lp_box.setVisible(C)
		if not C:return
		A=self._luces[fila];B=A['tipo'];self._quiet=_A;self.lp_color.paint(tuple(int(A)for A in A[_E]));self.lp_energia.setValue(int(round(A[_Q]*100)));self.lp_alcance.setValue(int(round(A[_R])));self.lp_radio.setValue(int(round(A.get('radio',8.))));self.lp_angulo.setValue(int(round(A[_S])));self.lp_ancho.setValue(int(round(A['ancho'])));self.lp_alto.setValue(int(round(A['alto'])));self.lp_sombra.setChecked(bool(A.get(_T,_A)));self._quiet=_B;self.bloque_alcance.setVisible(B in(LUZ.PUNTO,LUZ.FOCO,LUZ.AREA));self.bloque_radio.setVisible(B!=LUZ.AREA);self.bloque_angulo.setVisible(B==LUZ.FOCO);self.bloque_ancho.setVisible(B==LUZ.AREA);self.bloque_alto.setVisible(B==LUZ.AREA)
	def _on_light_param(self,_v=_C):
		if self._quiet:return
		B=self.current_light()
		if B<0:return
		A=self._luces[B];A[_Q]=self.lp_energia.value()/1e2;A[_R]=float(self.lp_alcance.value());A['radio']=float(self.lp_radio.value());A[_S]=float(self.lp_angulo.value());A['ancho']=float(self.lp_ancho.value());A['alto']=float(self.lp_alto.value());A[_T]=self.lp_sombra.isChecked();self.lights_changed.emit()
	def _on_preset_row(self,fila):self.btn_preset.setEnabled(fila>=0)
	def _on_preset_apply(self):
		it=self.preset_list.currentItem()
		if it is not _C:self.light_preset.emit(str(it.data(Qt.UserRole)))
	def bake_sky(self):return self.chk_cielo.isChecked()
	def load_parts(self,mp,sc):
		self._quiet=_A;self.exc_tree.blockSignals(_A);self.exc_tree.clear();self._exc_items={}
		if mp is not _C:
			for g in mp.groups:
				A=QTreeWidgetItem(self.exc_tree,[f"{group_name(g.index)} · {g.n_parts}"]);A.setData(0,Qt.UserRole,('grupo',g.index));A.setFlags(A.flags()|Qt.ItemIsUserCheckable);A.setCheckState(0,Qt.Unchecked)
				for p in g.parts:clave=g.index,p.index;it=QTreeWidgetItem(A,[sc.part_names.get(clave,str(clave))]);it.setData(0,Qt.UserRole,('parte',clave));it.setFlags(it.flags()|Qt.ItemIsUserCheckable);it.setCheckState(0,Qt.Unchecked);self._exc_items[clave]=it
		self.exc_tree.blockSignals(_B);self._quiet=_B
	def set_excluded(self,claves):
		self._quiet=_A;self.exc_tree.blockSignals(_A)
		for(clave,it)in self._exc_items.items():it.setCheckState(0,Qt.Checked if clave in claves else Qt.Unchecked)
		for i in range(self.exc_tree.topLevelItemCount()):A=self.exc_tree.topLevelItem(i);B=sum(1 for k in range(A.childCount())if A.child(k).checkState(0)==Qt.Checked);A.setCheckState(0,Qt.Checked if B and B==A.childCount()else Qt.PartiallyChecked if B else Qt.Unchecked)
		self.exc_tree.blockSignals(_B);self._quiet=_B;self.exc_info.setText(_tr('{0} partes excluidas').format(len(claves))if claves else'');self.btn_exc_clear.setEnabled(bool(claves))
	def _on_exc_item(self,item,_col):
		if self._quiet:return
		A=item.data(0,Qt.UserRole)
		if not A:return
		B=item.checkState(0)==Qt.Checked
		if A[0]=='parte':self.exclusion_changed.emit([A[1]],B)
		else:claves=[item.child(k).data(0,Qt.UserRole)[1]for k in range(item.childCount())];self.exclusion_changed.emit(claves,B)
	def _pick_light_color(self):
		B=self.current_light()
		if B<0:return
		A=self._luces[B];col=QColorDialog.getColor(QColor(*[int(A)for A in A[_E]]),self,_tr('Color de la luz'))
		if col.isValid():A[_E]=[col.red(),col.green(),col.blue()];self.lp_color.paint(tuple(A[_E]));self.lights_changed.emit()
	def _pick_ambient_color(self):
		col=QColorDialog.getColor(QColor(*[int(A)for A in self._ajustes[_D]]),self,_tr('Color del ambiente'))
		if col.isValid():self._ajustes[_D]=[col.red(),col.green(),col.blue()];self.amb_color.paint(tuple(self._ajustes[_D]));self.lights_changed.emit()
	def _on_ambient(self,_v=_C):
		if self._quiet:return
		self._ajustes[_J]=self.amb_spin.value()/1e2;self._ajustes[_K]=self.exp_spin.value()/1e2;self._ajustes[_L]=self.suave_spin.value()/1e2;self._ajustes['sesgo']=self.sesgo_spin.value()/1e2;self._ajustes[_M]=self.chk_lejos.isChecked();self._ajustes[_N]=self.chk_ao.isChecked();self._ajustes[_O]=self.chk_rebote.isChecked();self.lights_changed.emit()
