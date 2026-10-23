_N='Selección · {0}'
_M='cloud_parts'
_L='sin textura'
_K='Selección'
_J='Límites de combate'
_I='show_agua'
_H='Domo de nubes'
_G='show_clouds'
_F='Vértices'
_E='Parte'
_D='Grupo'
_C=True
_B=None
_A=False
import math
from PyQt5.QtCore import Qt,QEvent,pyqtSignal,QSize
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QCheckBox,QScrollArea,QPushButton,QComboBox,QSizePolicy,QDoubleSpinBox,QColorDialog,QSpinBox,QListWidget,QListWidgetItem,QSlider
from PyQt5.QtGui import QColor
from.widgets import Section,FieldGrid,pil_to_pixmap,ScaledPreview
from.outliner import group_name
from.theme import DIM,GOLD
from..core import bma7
from..core.idioma import t as _tr
LIM_RANGO=2000
VEL_ANIM_MAX=100
def alfa_a_pct(alfa):A=0 if int(alfa)<16 else int(alfa)>>4&15;return int(round(A*1e2/15.))
def pct_a_alfa(pct):A=int(round(max(0,min(100,int(pct)))*15./1e2));return 0 if A==0 else A<<4|15
VIEW_GRUPOS=('Geometría',(('show_textures','Texturas'),('show_vcolor','Color de vértice'),('wireframe','Malla'),('backface_cull','Ocultar caras traseras'))),('Efectos',(('anim_preview','Animar texturas'),('show_anim_tex','Texturas animadas'),('show_objetos','Objetos animados'),('show_fragments','Fragmentos de destrucción'),('show_particles','Partículas de ambiente'),(_G,_H),(_I,'Agua y lava'))),('Ayudas',(('show_grid','Rejilla'),('show_spawns','Puntos de aparición'),('show_sun','Sol'),('show_collision','Colisión'),('show_limits',_J),('show_spheres','Esferas de visibilidad')))
VIEW_OPTIONS=tuple((B,C)for(D,A)in VIEW_GRUPOS[:2]for(B,C)in A)
DIRECCIONES=('Derecha  →',(1,0)),('Izquierda  ←',(-1,0)),('Abajo  ↓',(0,1)),('Arriba  ↑',(0,-1)),('Diagonal  ↘',(1,1)),('Diagonal  ↗',(1,-1)),('Diagonal  ↙',(-1,1)),('Diagonal  ↖',(-1,-1))
OVERLAY_OPTIONS=VIEW_GRUPOS[2][1][3:]
class ClickablePreview(ScaledPreview):
	clicked=pyqtSignal()
	def mousePressEvent(A,ev):
		if ev.button()==Qt.LeftButton:A.clicked.emit()
		super().mousePressEvent(ev)
class ListaFija(QListWidget):
	def wheelEvent(A,ev):super().wheelEvent(ev);ev.accept()
	def viewportEvent(B,ev):
		A=super().viewportEvent(ev)
		if ev.type()==QEvent.Wheel:ev.accept();return _C
		return A
class Props(QWidget):
	option_changed=pyqtSignal(str,bool);focus_requested=pyqtSignal();texture_changed=pyqtSignal(object,int);agua_requested=pyqtSignal(list);objeto_requested=pyqtSignal(list);texture_pick_requested=pyqtSignal(object);limits_changed=pyqtSignal(list);destruction_changed=pyqtSignal(int);light_changed=pyqtSignal(float,float);tint_changed=pyqtSignal(int,int,tuple);anim_changed=pyqtSignal(list,int,int);moon_changed=pyqtSignal(bool);opacity_changed=pyqtSignal(list,int)
	def __init__(A,parent=_B):
		Q='dim';super().__init__(parent);L=QVBoxLayout(A);L.setContentsMargins(0,0,0,0);L.setSpacing(0);G=QScrollArea();G.setWidgetResizable(_C);G.setFrameShape(QScrollArea.NoFrame);G.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);M=QWidget();F=QVBoxLayout(M);F.setContentsMargins(0,0,4,0);F.setSpacing(4);A.sec_sel=Section(_tr(_K));A.thumb=ClickablePreview();A.thumb.setAcceptDrops(_A);A.thumb.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.thumb.setFixedHeight(112);A.thumb.setMinimumWidth(60);A.thumb.setStyleSheet('background: #1A1B1F; border-radius: 4px;');A.thumb.setToolTip(_tr('Pulsa para cambiar la textura'));A.thumb.clicked.connect(A._on_thumb);A.sec_sel.add(A.thumb);A.sel_fields=FieldGrid()
		for R in(_D,_E,_F):A.sel_fields.field(R,'—')
		A.sec_sel.add(A.sel_fields);A.btn_agua=QPushButton(_tr('Convertir en agua/lava'));A.btn_agua.setObjectName('primary');A.btn_agua.clicked.connect(lambda:A.agua_requested.emit(list(A._keys)));A.btn_agua.setVisible(_A);A.sec_sel.add(A.btn_agua);A.btn_objeto=QPushButton(_tr('Convertir en objeto animado'));A.btn_objeto.clicked.connect(lambda:A.objeto_requested.emit(list(A._keys)));A.btn_objeto.setVisible(_A);A.sec_sel.add(A.btn_objeto);B=QHBoxLayout();A.lab_opac=QLabel(_tr('Opacidad'));A.lab_opac.setStyleSheet(f"color: {DIM};");A.lab_opac.setToolTip(_tr('Baja la opacidad de toda la parte sin tocar su color'));B.addWidget(A.lab_opac);A.opac_spin=QSpinBox();A.opac_spin.setRange(0,100);A.opac_spin.setSuffix(' %');A.opac_spin.setValue(100);A.opac_spin.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.opac_spin.valueChanged.connect(A._on_opacidad);B.addWidget(A.opac_spin,1);A.fila_opac=B;A.sec_sel.add_layout(B);A.opac_sld=QSlider(Qt.Horizontal);A.opac_sld.setRange(0,100);A.opac_sld.setValue(100);A.opac_sld.valueChanged.connect(A.opac_spin.setValue);A.opac_sld.sliderReleased.connect(A._emitir_opacidad);A.sec_sel.add(A.opac_sld);A._opac_vis=_A;A._keys=[];A._anim_keys=[];A._lim_ajuste=_A;A._quiet=_A;A._solo_lectura=_A;A._tex_activa=_A;A._tint_values={};F.addWidget(A.sec_sel);A.sec_lim=Section(_tr(_J));A._lim_boxes=[];A._lim_sliders=[]
		for(H,I)in((_tr('Radio de vuelo'),_tr('Hasta dónde se puede alejar el combate')),(_tr('Techo de vuelo'),_tr('Altura máxima a la que se puede subir (negativo = hacia arriba)')),(_tr('Profundidad de vuelo'),_tr('Cuánto se puede descender por debajo del suelo donde arranca el combate'))):B=QHBoxLayout();D=QLabel(H);D.setStyleSheet(f"color: {DIM};");D.setToolTip(I);B.addWidget(D);C=QDoubleSpinBox();C.setRange(-1e5,1e5);C.setDecimals(1);C.setSingleStep(25.);C.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);C.valueChanged.connect(A._on_limits);B.addWidget(C,1);A._lim_boxes.append(C);A.sec_lim.add_layout(B);E=QSlider(Qt.Horizontal);E.setRange(-LIM_RANGO,LIM_RANGO);E.setToolTip(I);E.valueChanged.connect(lambda v,b=C:A._on_lim_slider(b,v));A._lim_sliders.append(E);A.sec_lim.add(E)
		F.addWidget(A.sec_lim);A.sec_dest=Section(_tr('Destrucción del mapa'),expanded=_A);A.dest_cb=QComboBox();A.dest_cb.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.dest_cb.setMinimumContentsLength(1);A.dest_cb.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.dest_cb.setToolTip(_tr('A qué mapa pasa el escenario tras un ataque muy fuerte'));A.dest_cb.currentIndexChanged.connect(A._on_destruction);A.sec_dest.add(A.dest_cb);A.sec_dest.setVisible(_A);F.addWidget(A.sec_dest);A.sec_luz=Section(_tr('Luz del mapa'),expanded=_A);A._luz_boxes=[];A._luz_sliders=[]
		for(H,I,K,S)in((_tr('Giro'),_tr('Desde qué lado del mapa llega la luz'),180,5.),(_tr('Altura'),_tr('Cuánto sube la luz sobre el horizonte: 90 es justo encima del mapa'),90,2.)):B=QHBoxLayout();D=QLabel(H);D.setStyleSheet(f"color: {DIM};");D.setToolTip(I);B.addWidget(D);C=QDoubleSpinBox();C.setRange(-float(K),float(K));C.setDecimals(1);C.setSingleStep(S);C.setSuffix('°');C.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);C.valueChanged.connect(A._on_light);B.addWidget(C,1);A._luz_boxes.append(C);A.sec_luz.add_layout(B);E=QSlider(Qt.Horizontal);E.setRange(-K*10,K*10);E.setToolTip(I);E.valueChanged.connect(lambda v,b=C:A._on_luz_slider(b,v));A._luz_sliders.append(E);A.sec_luz.add(E)
		A.sec_luz.setVisible(_A);F.addWidget(A.sec_luz);A.sec_amb=Section(_tr('Ambiente'));A._tints={}
		for(etiqueta,slot,N)in((_tr('Color de polvo'),13,0),):B=QHBoxLayout();D=QLabel(etiqueta);D.setStyleSheet(f"color: {DIM};");B.addWidget(D);J=QPushButton('');J.setFixedHeight(22);J.setFlat(_C);J.clicked.connect(lambda _c,s=slot,w=N:A._pick_tint(s,w));B.addWidget(J,1);A._tints[slot,N]=J;A.sec_amb.add_layout(B)
		A.luna=QCheckBox(_tr('Noche con luna'));A.luna.setToolTip(_tr('Marca el mapa como nocturno y permite el Oozaru'));A.luna.toggled.connect(A._on_luna);A.sec_amb.add(A.luna);F.addWidget(A.sec_amb);A.sec_anim=Section(_tr('Animación'));A.anim_hint=QLabel('');A.anim_hint.setObjectName(Q);A.anim_hint.setWordWrap(_C);A.sec_anim.add(A.anim_hint);A.anim_on=QCheckBox(_tr('Textura animada'));A.anim_on.stateChanged.connect(A._on_anim);A.sec_anim.add(A.anim_on);B=QHBoxLayout();D=QLabel(_tr('Dirección'));D.setStyleSheet(f"color: {DIM};");B.addWidget(D);A.anim_dir=QComboBox();A.anim_dir.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.anim_dir.setMinimumContentsLength(1);A.anim_dir.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed)
		for(O,W)in DIRECCIONES:T=O.split()[-1];A.anim_dir.addItem(f"{_tr(O.rsplit(_B,1)[0])}  {T}")
		A.anim_dir.currentIndexChanged.connect(A._on_anim);B.addWidget(A.anim_dir,1);A.sec_anim.add_layout(B);B=QHBoxLayout();D=QLabel(_tr('Velocidad'));D.setStyleSheet(f"color: {DIM};");B.addWidget(D);A.anim_speed=QSpinBox();A.anim_speed.setRange(1,127);A.anim_speed.setValue(30);A.anim_speed.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.anim_speed.valueChanged.connect(A._on_anim);B.addWidget(A.anim_speed,1);A.sec_anim.add_layout(B);A.anim_speed_sld=QSlider(Qt.Horizontal);A.anim_speed_sld.setRange(1,VEL_ANIM_MAX);A.anim_speed_sld.setValue(30);A.anim_speed_sld.valueChanged.connect(lambda v:_B if A._quiet else A.anim_speed.setValue(int(v)));A.sec_anim.add(A.anim_speed_sld);F.addWidget(A.sec_anim);A.sec_view=Section(_tr('Vista'),expanded=_A);A._boxes={}
		for(U,V)in VIEW_GRUPOS:
			P=QLabel(_tr(U));P.setStyleSheet(f"color: {GOLD}; font-size: 11px; font-weight: 600; margin-top: 4px;");A.sec_view.add(P)
			for(key,H)in V:A._boxes[key]=A.sec_view.add(A._checkbox(key,_tr(H)))
		A.aviso_barrera=QLabel(_tr('Con los rayos activos la barrera no se ve en el juego'));A.aviso_barrera.setObjectName(Q);A.aviso_barrera.setWordWrap(_C);A.aviso_barrera.setVisible(_A);A.sec_view.add(A.aviso_barrera);F.addWidget(A.sec_view);F.addStretch(1);G.setWidget(M);L.addWidget(G)
	def _combo(C,opciones,traducir=_A):
		A=QComboBox();A.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.setMinimumContentsLength(1);A.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed)
		for B in opciones:A.addItem(_tr(B)if traducir else B,B)
		return A
	def set_barrier_note(A,activo):A.aviso_barrera.setVisible(bool(activo))
	def _checkbox(A,key,label):B=QCheckBox(label);B.stateChanged.connect(lambda _s,k=key,c=_B:A.option_changed.emit(k,A.sender().isChecked()));return B
	def sync_options(B,gl):
		for(key,A)in B._boxes.items():A.blockSignals(_C);A.setChecked(bool(getattr(gl,key)));A.blockSignals(_A)
	def _on_anim(A,_v):
		A._sync_anim_speed()
		if A._quiet or A._solo_lectura or not A._anim_keys:return
		if not A.anim_on.isChecked():B=C=0
		else:E,F=DIRECCIONES[max(0,A.anim_dir.currentIndex())][1];D=A.anim_speed.value();B,C=E*D,F*D
		A._anim_enable(A.anim_on.isChecked());A.anim_changed.emit(list(A._anim_keys),B,C)
	def _anim_enable(A,on):A.anim_dir.setEnabled(on and not A._solo_lectura);A.anim_speed.setEnabled(on and not A._solo_lectura);A.anim_speed_sld.setEnabled(on and not A._solo_lectura)
	def _sync_anim_speed(A):
		B=int(A.anim_speed.value());tope=max(VEL_ANIM_MAX,B);A.anim_speed_sld.blockSignals(_C)
		if A.anim_speed_sld.maximum()!=tope:A.anim_speed_sld.setRange(1,tope)
		A.anim_speed_sld.setValue(B);A.anim_speed_sld.blockSignals(_A)
	def show_anim(A,m,keys,nubes=()):
		G='TTT';A._quiet=_C
		if m is not _B and getattr(m,'fmt',G)!=G:keys=[]
		claves=[A for A in keys if bma7.can_animate(A[0])];F=bool(claves)and all(A in nubes for A in claves)
		if F:claves=[]
		A._anim_keys=claves
		if F:A.anim_hint.setText(_tr('El movimiento de las nubes se ajusta en la pestaña Nubes'))
		elif not keys:A.anim_hint.setText(_tr('Selecciona una parte para animar su textura'))
		else:A.anim_hint.setText('')
		A.anim_hint.setVisible(bool(A.anim_hint.text()));A.anim_on.setEnabled(bool(claves)and not A._solo_lectura);B={getattr(m.groups[A].parts[B],'anim',0)for(A,B)in claves}if claves else set();C=bool(B)and len(B)==1 and B!={0};A.anim_on.setChecked(C)
		if C:
			D,E=bma7.anim_speeds(B.pop());H=(D>0)-(D<0),(E>0)-(E<0)
			for(I,(K,J))in enumerate(DIRECCIONES):
				if J==H:A.anim_dir.setCurrentIndex(I);break
			A.anim_speed.setValue(max(1,min(127,max(abs(D),abs(E)))))
		A._sync_anim_speed();A._anim_enable(C);A._quiet=_A
	def _on_limits(A,_v):
		A._sync_lim_sliders()
		if A._quiet:return
		A.limits_changed.emit([A.value()for A in A._lim_boxes])
	def _on_destruction(A,fila):
		if A._quiet or fila<0:return
		A.destruction_changed.emit(int(A.dest_cb.itemData(fila)))
	def show_destruction(A,valor,opciones):
		C=opciones;B=valor;A._quiet=_C;A.sec_dest.setVisible(bool(C));A.dest_cb.clear();D=[A for(A,B)in C or()]
		for(E,F)in C or():A.dest_cb.addItem(_tr(F),E)
		if C and B is not _B and B not in D:A.dest_cb.addItem(_tr('Valor {0}').format(B),B);D.append(B)
		A.dest_cb.setCurrentIndex(D.index(B)if C and B in D else-1);A._quiet=_A
	def _on_light(A,_v):
		A._sync_luz_sliders()
		if A._quiet:return
		A.light_changed.emit(A._luz_boxes[0].value(),A._luz_boxes[1].value())
	def _on_luz_slider(A,box,valor):
		if A._quiet:return
		box.setValue(valor/1e1)
	def _sync_luz_sliders(B):
		for(C,A)in zip(B._luz_boxes,B._luz_sliders):A.blockSignals(_C);A.setValue(int(round(C.value()*10)));A.blockSignals(_A)
	def show_light(A,angulos):
		B=angulos;A._quiet=_C;A.sec_luz.setVisible(B is not _B)
		if B is not _B:A._luz_boxes[0].setValue(float(B['giro']));A._luz_boxes[1].setValue(float(B['altura']));A._sync_luz_sliders()
		A._quiet=_A
	def _on_lim_slider(A,box,valor):
		if A._quiet:return
		box.setValue(float(valor))
	def _sync_lim_topes(A):
		if A._lim_ajuste or len(A._lim_boxes)<3:return
		A._lim_ajuste=_C;B,C=A._lim_boxes[1],A._lim_boxes[2];C.setMinimum(B.value());B.setMaximum(C.value());A._lim_ajuste=_A
	def _sync_lim_sliders(D):
		D._sync_lim_topes()
		for(F,(E,C))in enumerate(zip(D._lim_boxes,D._lim_sliders)):
			G=int(round(E.value()));tope=max(abs(G),LIM_RANGO);A,B=-tope,tope
			if F==1:B=min(B,int(math.floor(E.maximum())))
			elif F==2:A=max(A,int(math.ceil(E.minimum())))
			if A>B:A=B
			C.blockSignals(_C);C.setRange(A,B);C.setValue(max(A,min(B,G)));C.blockSignals(_A)
	def show_limits(A,limits):
		D=limits;A._quiet=_C;C=len(D)>=3
		for B in A._lim_boxes:B.setRange(-1e5,1e5)
		for(E,B)in enumerate(A._lim_boxes):B.setEnabled(C);B.setValue(float(D[E])if C else .0)
		for F in A._lim_sliders:F.setEnabled(C)
		A._sync_lim_sliders();A._quiet=_A
	def _pick_tint(B,slot,word):
		C=B._tint_values.get((slot,word))or(255,255,255,255);A=QColorDialog.getColor(QColor(*C[:3]),B,_tr('Elegir color'))
		if not A.isValid():return
		B.tint_changed.emit(slot,word,(A.red(),A.green(),A.blue(),C[3]))
	def _on_luna(A,on):
		if not A._quiet and not A._solo_lectura:A.moon_changed.emit(bool(on))
	def show_moon(A,estado):B=estado;A._quiet=_C;A.luna.setVisible(B is not _B);A.luna.setChecked(bool(B));A.luna.setEnabled(not A._solo_lectura);A._quiet=_A
	def show_ambient(B,tints):
		D=tints;B._quiet=_C;B._tint_values=dict(D)
		for(key,C)in B._tints.items():
			A=D.get(key);C.setEnabled(A is not _B);C.setText('')
			if A:C.setStyleSheet(f"background: rgb({A[0]},{A[1]},{A[2]}); border: 1px solid #3A3B40; border-radius: 3px;")
		B._quiet=_A
	def set_formato(A,fmt):
		D='BT3';A.sec_anim.setVisible(fmt!=D);A._bt3=fmt==D;B=A._boxes.get(_I)
		if B is not _B:B.setVisible(A._bt3)
		C=A._boxes.get(_G)
		if C is not _B:C.setText(_tr(_H)if A._bt3 else _tr('Nubes'))
		A.btn_agua.setVisible(A._bt3 and bool(A._keys));A.btn_objeto.setVisible(A._bt3 and bool(A._keys))
	def set_read_only(A,valor):B=valor;A._solo_lectura=bool(B);A.sec_lim.setEnabled(not B);A.sec_dest.setEnabled(not B);A.sec_luz.setEnabled(not B);A.sec_amb.setEnabled(not B);A.sec_anim.setEnabled(not B)
	def _on_thumb(A):
		if A._solo_lectura or not A._tex_activa or not A._keys:return
		A.texture_pick_requested.emit(list(A._keys))
	def show_parts(A,m,sc,keys):
		keys=list(keys);keys=[(A,B)for(A,B)in keys or()if 0<=A<len(m.groups)and 0<=B<len(m.groups[A].parts)]
		if not keys:A.clear_selection();return
		if len(keys)==1:A.show_part(m,sc,keys[0]);return
		A._keys=keys;B=[m.groups[A].parts[B]for(A,B)in keys];C=sorted({A for(A,B)in keys});D=A.sel_fields;D.set(_D,A._grupo_txt(B,C[0])if len(C)==1 else _tr('{0} grupos').format(len(C)));D.set(_E,_tr('{0} partes').format(len(keys)));D.set(_F,sum(len(A.vertices)for p in B for A in p.dl.strips));E={p.tex_index for p in B};A._quiet=_C;A._tex_activa=_C
		if len(E)==1:tex=E.pop();F=sc.images[tex]if 0<=tex<len(sc.images)else _B;A.thumb.set_image(pil_to_pixmap(F)if F is not _B else _B,_L)
		else:A.thumb.set_image(_B,_tr('varias texturas'))
		A._quiet=_A;A.show_anim(m,keys,getattr(sc,_M,()));A.sec_sel.head.setText(_tr('Selección · {0} partes').format(len(keys)));A.btn_agua.setVisible(getattr(A,'_bt3',_A)and not A._solo_lectura);A.btn_objeto.setVisible(A.btn_agua.isVisibleTo(A))
	def show_part(A,m,sc,key):
		B=sc;C,D=key
		if not(0<=C<len(m.groups)and 0<=D<len(m.groups[C].parts)):A.clear_selection();return
		A._keys=[key];E=m.groups[C].parts[D];J=B.by_part.get(key);F=A.sel_fields;F.set(_D,A._grupo_txt([E],C));F.set(_E,D);H=B.part_names.get(key,f"Parte_{C:02d}_{D:02d}");I=sum(len(A.vertices)for A in E.dl.strips);F.set(_F,I);A._tex_activa=_C;G=B.images[E.tex_index]if 0<=E.tex_index<len(B.images)else _B;A.thumb.set_image(pil_to_pixmap(G)if G is not _B else _B,_L);A.show_anim(m,[key],getattr(B,_M,()));A.sec_sel.head.setText(_tr(_N).format(H));A.btn_agua.setVisible(getattr(A,'_bt3',_A)and not A._solo_lectura);A.btn_objeto.setVisible(A.btn_agua.isVisibleTo(A))
	def _on_opacidad(A,valor):
		A.opac_sld.blockSignals(_C);A.opac_sld.setValue(int(valor));A.opac_sld.blockSignals(_A)
		if A.opac_sld.isSliderDown():return
		A._emitir_opacidad()
	def _emitir_opacidad(A):
		if A._quiet or A._solo_lectura or not A._keys:return
		A.opacity_changed.emit(list(A._keys),pct_a_alfa(A.opac_spin.value()))
	def show_opacidad(A,alfa,visible):
		A._opac_vis=bool(visible)
		for B in(A.lab_opac,A.opac_spin,A.opac_sld):B.setVisible(A._opac_vis);B.setEnabled(not A._solo_lectura)
		if not A._opac_vis:return
		A._quiet=_C;A.opac_spin.setValue(100 if alfa is _B else alfa_a_pct(alfa));A._quiet=_A
	def _grupo_txt(B,partes,g):
		A=sorted({p.subgroup for p in partes if hasattr(p,'subgroup')})
		if not A:return group_name(g)
		return f"{group_name(g)} · {_tr("sub")} {A[0]:02d}"if len(A)==1 else f"{group_name(g)} · {len(A)} {_tr("sub-grupos")}"
	def show_group(A,m,key):C=key;A._keys=[];A._tex_activa=_A;D=m.groups[C];B=A.sel_fields;B.clear_values();B.set(_D,group_name(C));B.set(_E,f"{D.n_parts} partes");B.set(_F,sum(len(A.vertices)for p in D.parts for A in p.dl.strips));A.thumb.set_image(_B,'');A.show_anim(m,[]);A.sec_sel.head.setText(_tr(_N).format(group_name(C)))
	def clear_selection(A):A._keys=[];A._tex_activa=_A;A.btn_agua.setVisible(_A);A.btn_objeto.setVisible(_A);A.sel_fields.clear_values();A.thumb.set_image(_B,'');A.show_anim(_B,[]);A.sec_sel.head.setText(_tr(_K))
