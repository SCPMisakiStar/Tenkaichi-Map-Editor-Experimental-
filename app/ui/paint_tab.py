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
def tool_icon(nombre):A=os.path.join(ICON_DIR,f"{nombre}.png");return QIcon(A)if os.path.isfile(A)else QIcon()
def luz_icon(nombre):A=os.path.join(LUZ_ICON_DIR,f"{nombre}.png");return QIcon(A)if os.path.isfile(A)else QIcon()
class Swatch(QPushButton):
	def __init__(A,rgb,alto=22,parent=_C):super().__init__(parent);A.rgb=tuple(rgb);A.setFixedHeight(alto);A.setCursor(Qt.PointingHandCursor);A.paint(A.rgb)
	def paint(B,rgb):A=rgb;B.rgb=tuple(A);B.setStyleSheet(f"background: rgb({A[0]},{A[1]},{A[2]}); border: 1px solid #3A3B40; border-radius: 4px;")
class PaintTab(QWidget):
	fill_requested=pyqtSignal(tuple);settings_changed=pyqtSignal();clear_selection=pyqtSignal();option_changed=pyqtSignal(str,bool);tool_changed=pyqtSignal();light_enter=pyqtSignal();light_apply=pyqtSignal();light_cancel=pyqtSignal();light_add=pyqtSignal(str);light_delete=pyqtSignal();light_selected=pyqtSignal(int);lights_changed=pyqtSignal();light_exclude_clear=pyqtSignal();light_preset=pyqtSignal(str);exclusion_changed=pyqtSignal(object,bool)
	def __init__(A,parent=_C):
		c='Intensidad %';b='Color';a='preset';Z='primary';Y='panel';Q='ghost';super().__init__(parent);A.color=NEUTRO;A.tool=_F;A._quiet=_B;A.light_mode=_B;A._exc_items={};A._luces=[];A._ajustes=LUZ.ajustes_de(_C);P=QHBoxLayout(A);P.setContentsMargins(0,0,0,0);P.setSpacing(0);A.split=QSplitter(Qt.Horizontal);A.split.setChildrenCollapsible(_B);A.split.setHandleWidth(8);P.addWidget(A.split);M=QFrame();M.setObjectName(Y);R=QVBoxLayout(M);R.setContentsMargins(1,1,1,1);A.view_slot=M;A.slot_layout=R;A.split.addWidget(M);H=QFrame();H.setObjectName(Y);H.setMinimumWidth(280);H.setMaximumWidth(560);I=QVBoxLayout(H);I.setContentsMargins(10,10,10,10);I.setSpacing(8);A.btn_mode=QPushButton(_tr('Entrar en modo luz'));A.btn_mode.setObjectName(Z);A.btn_mode.clicked.connect(A.light_enter.emit);I.addWidget(A.btn_mode);A.scroll=QScrollArea();A.scroll.setWidgetResizable(_A);A.scroll.setFrameShape(QFrame.NoFrame);A.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);S=QWidget();J=QVBoxLayout(S);J.setContentsMargins(0,0,4,0);J.setSpacing(8);A.scroll.setWidget(S);I.addWidget(A.scroll,1);A.paint_panel=QWidget();F=QVBoxLayout(A.paint_panel);F.setContentsMargins(0,0,0,0);F.setSpacing(8);J.addWidget(A.paint_panel);T=QLabel(_tr('Herramienta'));T.setObjectName('h2');F.addWidget(T);N=QHBoxLayout();N.setSpacing(6);A._tools={}
		for(clave,etiqueta)in HERRAMIENTAS:
			C=QToolButton();C.setObjectName(a);C.setCheckable(_A);C.setToolTip(_tr(etiqueta));C.setToolTipDuration(4000);K=tool_icon(clave)
			if K.isNull():C.setText(_tr(etiqueta));C.setToolButtonStyle(Qt.ToolButtonTextOnly)
			else:C.setIcon(K);C.setIconSize(QSize(58,58));C.setToolButtonStyle(Qt.ToolButtonIconOnly)
			C.setFixedSize(62,62);C.clicked.connect(lambda _c,k=clave:A.set_tool(k));A._tools[clave]=C;N.addWidget(C)
		N.addStretch(1);F.addLayout(N);A.brush_box=QWidget();B=QVBoxLayout(A.brush_box);B.setContentsMargins(0,0,0,0);B.setSpacing(8);A.big=Swatch(A.color,42);A.big.clicked.connect(A._pick_color);B.addWidget(A.big);A.pal_head=QLabel(_tr(_H));A.pal_head.setStyleSheet(f"color: {DIM};");B.addWidget(A.pal_head);A.pal_area=QScrollArea();A.pal_area.setWidgetResizable(_A);A.pal_area.setFrameShape(QFrame.NoFrame);A.pal_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);A.pal_area.setMinimumHeight(90);A.pal_area.setMaximumHeight(150);A.pal_holder=QWidget();A.pal_grid=QGridLayout(A.pal_holder);A.pal_grid.setSpacing(3);A.pal_grid.setContentsMargins(0,0,0,0);A.pal_area.setWidget(A.pal_holder);B.addWidget(A.pal_area);A.modo=QComboBox();A.modo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.modo.setMinimumContentsLength(1);A.modo.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed)
		for(d,m)in MODOS:A.modo.addItem(d)
		B.addLayout(A._row(_tr('Modo'),A.modo));A.size_slider,A.size_spin=A._slider(6,400,60);B.addLayout(A._row(_tr('Tamaño'),A.size_spin));B.addWidget(A.size_slider);A.force_slider,A.force_spin=A._slider(1,100,60);B.addLayout(A._row(_tr('Fuerza'),A.force_spin));B.addWidget(A.force_slider);A.chk_opac=QCheckBox(_tr('Pintar también la opacidad'));A.chk_opac.setToolTip(_tr('Al pintar, el vértice se lleva al valor de opacidad elegido'));A.chk_opac.toggled.connect(A._on_opac_toggle);B.addWidget(A.chk_opac);A.opac_slider,A.opac_spin=A._slider(0,100,100);A.opac_spin.setSuffix(' %');A.fila_opac=A._row(_tr('Opacidad'),A.opac_spin);B.addLayout(A.fila_opac);B.addWidget(A.opac_slider);A._on_opac_toggle(_B);A.chk_face=QCheckBox(_tr('Pintar solo la cara visible'));A.chk_face.setChecked(_A);B.addWidget(A.chk_face);A.chk_sel=QCheckBox(_tr('Limitar a la selección'));B.addWidget(A.chk_sel);F.addWidget(A.brush_box);A.btn_fill=QPushButton(_tr('Rellenar la selección'));A.btn_fill.clicked.connect(lambda:A.fill_requested.emit(A.color));F.addWidget(A.btn_fill);A.btn_neutro=QPushButton(_tr('Devolver al tono base'));A.btn_neutro.clicked.connect(lambda:A.fill_requested.emit(NEUTRO));F.addWidget(A.btn_neutro);A.sec_view=Section(_tr('Vista'),expanded=_B);A._boxes={}
		for(e,f)in VIEW_GRUPOS:
			U=QLabel(_tr(e));U.setStyleSheet(f"color: {GOLD}; font-size: 11px; font-weight: 600; margin-top: 4px;");A.sec_view.add(U)
			for(key,g)in f:V=QCheckBox(_tr(g));V.stateChanged.connect(lambda _s,k=key:A.option_changed.emit(k,A.sender().isChecked()));A._boxes[key]=A.sec_view.add(V)
		F.addWidget(A.sec_view);F.addStretch(1);A.info=QLabel('');A.info.setStyleSheet(f"color: {DIM};");A.info.setWordWrap(_A);F.addWidget(A.info);A.light_panel=QWidget();G=QVBoxLayout(A.light_panel);G.setContentsMargins(0,0,0,0);G.setSpacing(8);J.addWidget(A.light_panel);J.addStretch(1);A.light_head=QLabel(_tr('MODO LUZ'));A.light_head.setStyleSheet(f"color: {GOLD}; font-weight: 700;");G.addWidget(A.light_head);A.sec_preset=Section(_tr('Ambientes listos'),expanded=_A);A.preset_list=QListWidget();A.preset_list.setFixedHeight(120)
		for W in LUZ.PRESETS:X=QListWidgetItem(_tr(W[_I]));X.setData(Qt.UserRole,W['clave']);A.preset_list.addItem(X)
		A.preset_list.currentRowChanged.connect(A._on_preset_row);A.sec_preset.add(A.preset_list);A.btn_preset=QPushButton(_tr('Aplicar ambiente'));A.btn_preset.setEnabled(_B);A.btn_preset.clicked.connect(A._on_preset_apply);A.sec_preset.add(A.btn_preset);G.addWidget(A.sec_preset);anadir=QLabel(_tr('Añadir luz'));anadir.setStyleSheet(f"color: {DIM};");G.addWidget(anadir);O=QHBoxLayout();O.setSpacing(5)
		for(clave,etiqueta)in LUZ.TIPOS:
			D=QToolButton();D.setObjectName(a);D.setToolTip(_tr(etiqueta));D.setToolTipDuration(4000);K=luz_icon(clave)
			if K.isNull():D.setText(_tr(etiqueta));D.setToolButtonStyle(Qt.ToolButtonTextOnly)
			else:D.setIcon(K);D.setIconSize(QSize(46,46));D.setToolButtonStyle(Qt.ToolButtonIconOnly)
			D.setFixedSize(52,52);D.clicked.connect(lambda _c,k=clave:A.light_add.emit(k));O.addWidget(D)
		O.addStretch(1);G.addLayout(O);A.light_list=QListWidget();A.light_list.setFixedHeight(110);A.light_list.currentRowChanged.connect(A._on_row);A.light_list.itemChanged.connect(A._on_item_check);G.addWidget(A.light_list);A.lp_box=QWidget();E=QVBoxLayout(A.lp_box);E.setContentsMargins(0,0,0,0);E.setSpacing(4);A.lp_color=Swatch((255,244,224),30);E.addWidget(A._row_widget(_tr(b),A.lp_color,ancho=110));A.lp_color.clicked.connect(A._pick_light_color);A.lp_energia,A.bloque_energia=A._bloque(_tr(c),5,600,100);E.addWidget(A.bloque_energia);A.lp_alcance,A.bloque_alcance=A._bloque(_tr('Alcance'),10,20000,400);E.addWidget(A.bloque_alcance);A.lp_radio,A.bloque_radio=A._bloque(_tr('Suavidad de sombra'),0,400,8);E.addWidget(A.bloque_radio);A.lp_angulo,A.bloque_angulo=A._bloque(_tr('Ángulo'),5,120,45);E.addWidget(A.bloque_angulo);A.lp_ancho,A.bloque_ancho=A._bloque(_tr('Ancho'),5,10000,120);E.addWidget(A.bloque_ancho);A.lp_alto,A.bloque_alto=A._bloque(_tr('Alto'),5,10000,120);E.addWidget(A.bloque_alto);A.lp_sombra=QCheckBox(_tr('Proyecta sombra'));A.lp_sombra.setChecked(_A);E.addWidget(A.lp_sombra);A.btn_luz_del=QPushButton(_tr('Eliminar luz'));A.btn_luz_del.setObjectName(Q);A.btn_luz_del.clicked.connect(A.light_delete.emit);E.addWidget(A.btn_luz_del);G.addWidget(A.lp_box);A.sec_amb=Section(_tr('Ambiente'),expanded=_A);A.amb_color=Swatch(tuple(A._ajustes[_D]),26);A.amb_color.clicked.connect(A._pick_ambient_color);A.sec_amb.add(A._row_widget(_tr(b),A.amb_color,ancho=110));A.amb_spin,h=A._bloque(_tr(c),0,300,100);A.sec_amb.add(h);A.exp_spin,i=A._bloque(_tr('Exposición %'),20,400,100);A.sec_amb.add(i);A.suave_spin,j=A._bloque(_tr('Suavizado %'),0,100,50);A.sec_amb.add(j);A.sesgo_spin,k=A._bloque(_tr('Separación de sombra %'),0,400,100);A.sesgo_spin.setToolTip(_tr('Súbelo si aparecen sombras donde no hay nada que las proyecte'));A.sesgo_spin.setToolTipDuration(6000);A.sec_amb.add(k);A.chk_lejos=QCheckBox(_tr('El escenario lejano proyecta sombra'));A.sec_amb.add(A.chk_lejos);A.chk_ao=QCheckBox(_tr('Oclusión ambiental'));A.chk_ao.setChecked(_A);A.sec_amb.add(A.chk_ao);A.chk_rebote=QCheckBox(_tr('Rebote de color'));A.chk_rebote.setChecked(_A);A.sec_amb.add(A.chk_rebote);G.addWidget(A.sec_amb);A.sec_bake=Section(_tr('Partes excluidas'),expanded=_A);A.exc_tree=QTreeWidget();A.exc_tree.setHeaderHidden(_A);A.exc_tree.setFixedHeight(220);A.exc_tree.itemChanged.connect(A._on_exc_item);A.sec_bake.add(A.exc_tree);A.exc_info=QLabel('');A.exc_info.setStyleSheet(f"color: {DIM};");A.sec_bake.add(A.exc_info);A.btn_exc_clear=QPushButton(_tr('Vaciar la lista'));A.btn_exc_clear.setObjectName(Q);A.btn_exc_clear.clicked.connect(A.light_exclude_clear.emit);A.sec_bake.add(A.btn_exc_clear);A.chk_cielo=QCheckBox(_tr('Pintar también el cielo'));A.sec_bake.add(A.chk_cielo);G.addWidget(A.sec_bake);L=QHBoxLayout();L.setSpacing(6);A.btn_luz_ok=QPushButton(_tr('Aplicar'));A.btn_luz_ok.setObjectName(Z);A.btn_luz_ok.clicked.connect(A.light_apply.emit);A.btn_luz_no=QPushButton(_tr('Cancelar'));A.btn_luz_no.setObjectName(Q);A.btn_luz_no.clicked.connect(A.light_cancel.emit);L.addWidget(A.btn_luz_ok);L.addWidget(A.btn_luz_no);A.light_foot=QWidget();A.light_foot.setLayout(L);L.setContentsMargins(0,0,0,0);A.light_foot.setVisible(_B);I.addWidget(A.light_foot);A.light_panel.setVisible(_B);A.split.addWidget(H);A.split.setStretchFactor(0,1);A.split.setStretchFactor(1,0);A.split.setSizes([900,300])
		for l in(A.size_spin,A.force_spin):l.valueChanged.connect(A._on_change)
		A.modo.currentIndexChanged.connect(A._on_change);A.chk_face.stateChanged.connect(A._on_change);A.lp_energia.valueChanged.connect(A._on_light_param);A.lp_alcance.valueChanged.connect(A._on_light_param);A.lp_radio.valueChanged.connect(A._on_light_param);A.lp_angulo.valueChanged.connect(A._on_light_param);A.lp_ancho.valueChanged.connect(A._on_light_param);A.lp_alto.valueChanged.connect(A._on_light_param);A.lp_sombra.stateChanged.connect(A._on_light_param);A.amb_spin.valueChanged.connect(A._on_ambient);A.exp_spin.valueChanged.connect(A._on_ambient);A.suave_spin.valueChanged.connect(A._on_ambient);A.sesgo_spin.valueChanged.connect(A._on_ambient);A.chk_lejos.stateChanged.connect(A._on_ambient);A.chk_ao.stateChanged.connect(A._on_ambient);A.chk_rebote.stateChanged.connect(A._on_ambient);A.set_tool(_F)
	def load_palette(B,colores):
		A=colores
		while B.pal_grid.count():
			E=B.pal_grid.takeAt(0)
			if E.widget()is not _C:E.widget().deleteLater()
		A=list(A or[])
		for(F,C)in enumerate(A):D=Swatch(C,20);D.setToolTip('%02X%02X%02X'%tuple(C));D.clicked.connect(lambda _c,c=tuple(C):B.set_color(c));B.pal_grid.addWidget(D,F//COLUMNAS,F%COLUMNAS)
		B.pal_head.setText(_tr('Colores del mapa · {0}').format(len(A))if A else _tr(_H))
		if A:B.set_color(A[0])
	def _row(D,texto,widget,ancho=_C):
		B=widget;A=QHBoxLayout();C=QLabel(texto);C.setStyleSheet(f"color: {DIM};");A.addWidget(C);A.addStretch(1)
		if ancho:B.setFixedWidth(ancho)
		A.addWidget(B);return A
	def _row_widget(C,texto,widget,ancho=_C):A=QWidget();B=C._row(texto,widget,ancho);B.setContentsMargins(0,0,0,0);A.setLayout(B);return A
	def _slider(D,lo,hi,valor):C=valor;B=QSlider(Qt.Horizontal);B.setRange(lo,hi);B.setValue(C);A=QSpinBox();A.setRange(lo,hi);A.setValue(C);A.setFixedWidth(64);B.valueChanged.connect(A.setValue);A.valueChanged.connect(B.setValue);return B,A
	def _spin(B,lo,hi,valor):A=QSpinBox();A.setRange(lo,hi);A.setValue(valor);A.setFixedWidth(74);return A
	def _bloque(B,texto,lo,hi,valor):C=QWidget();A=QVBoxLayout(C);A.setContentsMargins(0,0,0,0);A.setSpacing(1);E,D=B._slider(lo,hi,valor);A.addWidget(B._row_widget(texto,D));A.addWidget(E);return D,C
	def _on_change(A,_v=_C):
		if not A._quiet:A.settings_changed.emit()
	def _pick_color(B):
		A=QColorDialog.getColor(QColor(*B.color),B,_tr('Color del pincel'))
		if A.isValid():B.set_color(cuantizar((A.red(),A.green(),A.blue())))
	def set_tool(A,clave):
		A.tool=clave
		for(D,B)in A._tools.items():B.blockSignals(_A);B.setChecked(D==clave);B.blockSignals(_B)
		C=clave==_G;A.brush_box.setVisible(C)
		for E in(A.btn_fill,A.btn_neutro):E.setEnabled(not C)
		A.tool_changed.emit()
	def painting(A):return A.tool==_G and not A.light_mode
	def set_color(A,rgb):A.color=tuple(int(A)for A in cuantizar(rgb));A.big.paint(A.color)
	def set_radius(A,valor):A._quiet=_A;A.size_spin.setValue(int(valor));A._quiet=_B
	def sync_options(B,gl):
		for(key,A)in B._boxes.items():A.blockSignals(_A);A.setChecked(bool(getattr(gl,key)));A.blockSignals(_B)
	def radius(A):return int(A.size_spin.value())
	def force(A):return A.force_spin.value()/1e2
	def opacidad(A):
		if not A.chk_opac.isChecked():return
		B=int(round(A.opac_spin.value()*15./1e2));return 0 if B==0 else B<<4|15
	def _on_opac_toggle(A,on):
		for C in range(A.fila_opac.count()):
			B=A.fila_opac.itemAt(C).widget()
			if B is not _C:B.setVisible(bool(on))
		A.opac_slider.setVisible(bool(on))
	def mode(A):return MODOS[max(0,A.modo.currentIndex())][1]
	def only_facing(A):return A.chk_face.isChecked()
	def only_selection(A):return A.chk_sel.isChecked()
	def set_info(A,texto):A.info.setText(texto)
	def take_view(A,widget):
		B=widget
		if B.parent()is not A.view_slot:A.slot_layout.addWidget(B)
	def set_light_mode(A,on):
		A.light_mode=bool(on);A.paint_panel.setVisible(not A.light_mode);A.light_panel.setVisible(A.light_mode);A.light_foot.setVisible(A.light_mode);A.btn_mode.setVisible(not A.light_mode);A.scroll.verticalScrollBar().setValue(0)
		if A.light_mode:A.refresh_lights(A.light_list.currentRow())
		A.tool_changed.emit()
	def load_lights(A,lista,ajustes):B=ajustes;A._luces=lista;A._ajustes=B;C=A.light_list.currentRow();A._quiet=_A;A.amb_color.paint(tuple(int(A)for A in B[_D]));A.amb_spin.setValue(int(round(B[_J]*100)));A.exp_spin.setValue(int(round(B.get(_K,1.)*100)));A.suave_spin.setValue(int(round(B.get(_L,.5)*100)));A.sesgo_spin.setValue(int(round(B.get('sesgo',1.)*100)));A.chk_lejos.setChecked(bool(B.get(_M,_B)));A.chk_ao.setChecked(bool(B.get(_N,_A)));A.chk_rebote.setChecked(bool(B.get(_O,_A)));A._quiet=_B;A.refresh_lights(C)
	def refresh_lights(A,sel=-1):
		A._quiet=_A;A.light_list.blockSignals(_A);A.light_list.clear()
		for C in A._luces:B=QListWidgetItem(C[_I]);B.setFlags(B.flags()|Qt.ItemIsUserCheckable);B.setCheckState(Qt.Checked if C.get(_P,_A)else Qt.Unchecked);A.light_list.addItem(B)
		if 0<=sel<len(A._luces):A.light_list.setCurrentRow(sel)
		A.light_list.blockSignals(_B);A._quiet=_B;A._show_params(A.current_light())
	def select_light(A,fila):A.light_list.blockSignals(_A);A.light_list.setCurrentRow(-1 if fila is _C else fila);A.light_list.blockSignals(_B);A._show_params(A.current_light())
	def current_light(A):B=A.light_list.currentRow();return B if 0<=B<len(A._luces)else-1
	def _on_row(A,fila):
		B=fila
		if A._quiet:return
		A._show_params(B if 0<=B<len(A._luces)else-1);A.light_selected.emit(B)
	def _on_item_check(A,item):
		if A._quiet:return
		B=A.light_list.row(item)
		if 0<=B<len(A._luces):A._luces[B][_P]=item.checkState()==Qt.Checked;A.lights_changed.emit()
	def _show_params(A,fila):
		D=0<=fila<len(A._luces);A.lp_box.setVisible(D)
		if not D:return
		B=A._luces[fila];C=B['tipo'];A._quiet=_A;A.lp_color.paint(tuple(int(A)for A in B[_E]));A.lp_energia.setValue(int(round(B[_Q]*100)));A.lp_alcance.setValue(int(round(B[_R])));A.lp_radio.setValue(int(round(B.get('radio',8.))));A.lp_angulo.setValue(int(round(B[_S])));A.lp_ancho.setValue(int(round(B['ancho'])));A.lp_alto.setValue(int(round(B['alto'])));A.lp_sombra.setChecked(bool(B.get(_T,_A)));A._quiet=_B;A.bloque_alcance.setVisible(C in(LUZ.PUNTO,LUZ.FOCO,LUZ.AREA));A.bloque_radio.setVisible(C!=LUZ.AREA);A.bloque_angulo.setVisible(C==LUZ.FOCO);A.bloque_ancho.setVisible(C==LUZ.AREA);A.bloque_alto.setVisible(C==LUZ.AREA)
	def _on_light_param(A,_v=_C):
		if A._quiet:return
		C=A.current_light()
		if C<0:return
		B=A._luces[C];B[_Q]=A.lp_energia.value()/1e2;B[_R]=float(A.lp_alcance.value());B['radio']=float(A.lp_radio.value());B[_S]=float(A.lp_angulo.value());B['ancho']=float(A.lp_ancho.value());B['alto']=float(A.lp_alto.value());B[_T]=A.lp_sombra.isChecked();A.lights_changed.emit()
	def _on_preset_row(A,fila):A.btn_preset.setEnabled(fila>=0)
	def _on_preset_apply(A):
		B=A.preset_list.currentItem()
		if B is not _C:A.light_preset.emit(str(B.data(Qt.UserRole)))
	def bake_sky(A):return A.chk_cielo.isChecked()
	def load_parts(A,mp,sc):
		A._quiet=_A;A.exc_tree.blockSignals(_A);A.exc_tree.clear();A._exc_items={}
		if mp is not _C:
			for B in mp.groups:
				C=QTreeWidgetItem(A.exc_tree,[f"{group_name(B.index)} · {B.n_parts}"]);C.setData(0,Qt.UserRole,('grupo',B.index));C.setFlags(C.flags()|Qt.ItemIsUserCheckable);C.setCheckState(0,Qt.Unchecked)
				for p in B.parts:clave=B.index,p.index;D=QTreeWidgetItem(C,[sc.part_names.get(clave,str(clave))]);D.setData(0,Qt.UserRole,('parte',clave));D.setFlags(D.flags()|Qt.ItemIsUserCheckable);D.setCheckState(0,Qt.Unchecked);A._exc_items[clave]=D
		A.exc_tree.blockSignals(_B);A._quiet=_B
	def set_excluded(A,claves):
		A._quiet=_A;A.exc_tree.blockSignals(_A)
		for(clave,D)in A._exc_items.items():D.setCheckState(0,Qt.Checked if clave in claves else Qt.Unchecked)
		for E in range(A.exc_tree.topLevelItemCount()):B=A.exc_tree.topLevelItem(E);C=sum(1 for A in range(B.childCount())if B.child(A).checkState(0)==Qt.Checked);B.setCheckState(0,Qt.Checked if C and C==B.childCount()else Qt.PartiallyChecked if C else Qt.Unchecked)
		A.exc_tree.blockSignals(_B);A._quiet=_B;A.exc_info.setText(_tr('{0} partes excluidas').format(len(claves))if claves else'');A.btn_exc_clear.setEnabled(bool(claves))
	def _on_exc_item(B,item,_col):
		A=item
		if B._quiet:return
		C=A.data(0,Qt.UserRole)
		if not C:return
		D=A.checkState(0)==Qt.Checked
		if C[0]=='parte':B.exclusion_changed.emit([C[1]],D)
		else:claves=[A.child(B).data(0,Qt.UserRole)[1]for B in range(A.childCount())];B.exclusion_changed.emit(claves,D)
	def _pick_light_color(A):
		D=A.current_light()
		if D<0:return
		C=A._luces[D];B=QColorDialog.getColor(QColor(*[int(A)for A in C[_E]]),A,_tr('Color de la luz'))
		if B.isValid():C[_E]=[B.red(),B.green(),B.blue()];A.lp_color.paint(tuple(C[_E]));A.lights_changed.emit()
	def _pick_ambient_color(A):
		B=QColorDialog.getColor(QColor(*[int(A)for A in A._ajustes[_D]]),A,_tr('Color del ambiente'))
		if B.isValid():A._ajustes[_D]=[B.red(),B.green(),B.blue()];A.amb_color.paint(tuple(A._ajustes[_D]));A.lights_changed.emit()
	def _on_ambient(A,_v=_C):
		if A._quiet:return
		A._ajustes[_J]=A.amb_spin.value()/1e2;A._ajustes[_K]=A.exp_spin.value()/1e2;A._ajustes[_L]=A.suave_spin.value()/1e2;A._ajustes['sesgo']=A.sesgo_spin.value()/1e2;A._ajustes[_M]=A.chk_lejos.isChecked();A._ajustes[_N]=A.chk_ao.isChecked();A._ajustes[_O]=A.chk_rebote.isChecked();A.lights_changed.emit()
