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
def alfa_a_pct(alfa):n=0 if int(alfa)<16 else int(alfa)>>4&15;return int(round(n*1e2/15.))
def pct_a_alfa(pct):n=int(round(max(0,min(100,int(pct)))*15./1e2));return 0 if n==0 else n<<4|15
VIEW_GRUPOS=('Geometría',(('show_textures','Texturas'),('show_vcolor','Color de vértice'),('wireframe','Malla'),('backface_cull','Ocultar caras traseras'))),('Efectos',(('anim_preview','Animar texturas'),('show_anim_tex','Texturas animadas'),('show_objetos','Objetos animados'),('show_fragments','Fragmentos de destrucción'),('show_particles','Partículas de ambiente'),(_G,_H),(_I,'Agua y lava'))),('Ayudas',(('show_grid','Rejilla'),('show_spawns','Puntos de aparición'),('show_sun','Sol'),('show_collision','Colisión'),('show_limits',_J),('show_spheres','Esferas de visibilidad')))
VIEW_OPTIONS=tuple((k,e)for(B,A)in VIEW_GRUPOS[:2]for(k,e)in A)
DIRECCIONES=('Derecha  →',(1,0)),('Izquierda  ←',(-1,0)),('Abajo  ↓',(0,1)),('Arriba  ↑',(0,-1)),('Diagonal  ↘',(1,1)),('Diagonal  ↗',(1,-1)),('Diagonal  ↙',(-1,1)),('Diagonal  ↖',(-1,-1))
OVERLAY_OPTIONS=VIEW_GRUPOS[2][1][3:]
class ClickablePreview(ScaledPreview):
	clicked=pyqtSignal()
	def mousePressEvent(self,ev):
		if ev.button()==Qt.LeftButton:self.clicked.emit()
		super().mousePressEvent(ev)
class ListaFija(QListWidget):
	def wheelEvent(self,ev):super().wheelEvent(ev);ev.accept()
	def viewportEvent(self,ev):
		A=super().viewportEvent(ev)
		if ev.type()==QEvent.Wheel:ev.accept();return _C
		return A
class Props(QWidget):
	option_changed=pyqtSignal(str,bool);focus_requested=pyqtSignal();texture_changed=pyqtSignal(object,int);agua_requested=pyqtSignal(list);objeto_requested=pyqtSignal(list);texture_pick_requested=pyqtSignal(object);limits_changed=pyqtSignal(list);destruction_changed=pyqtSignal(int);light_changed=pyqtSignal(float,float);tint_changed=pyqtSignal(int,int,tuple);anim_changed=pyqtSignal(list,int,int);moon_changed=pyqtSignal(bool);opacity_changed=pyqtSignal(list,int)
	def __init__(self,parent=_B):
		L='dim';super().__init__(parent);G=QVBoxLayout(self);G.setContentsMargins(0,0,0,0);G.setSpacing(0);C=QScrollArea();C.setWidgetResizable(_C);C.setFrameShape(QScrollArea.NoFrame);C.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);H=QWidget();B=QVBoxLayout(H);B.setContentsMargins(0,0,4,0);B.setSpacing(4);self.sec_sel=Section(_tr(_K));self.thumb=ClickablePreview();self.thumb.setAcceptDrops(_A);self.thumb.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);self.thumb.setFixedHeight(112);self.thumb.setMinimumWidth(60);self.thumb.setStyleSheet('background: #1A1B1F; border-radius: 4px;');self.thumb.setToolTip(_tr('Pulsa para cambiar la textura'));self.thumb.clicked.connect(self._on_thumb);self.sec_sel.add(self.thumb);self.sel_fields=FieldGrid()
		for name in(_D,_E,_F):self.sel_fields.field(name,'—')
		self.sec_sel.add(self.sel_fields);self.btn_agua=QPushButton(_tr('Convertir en agua/lava'));self.btn_agua.setObjectName('primary');self.btn_agua.clicked.connect(lambda:self.agua_requested.emit(list(self._keys)));self.btn_agua.setVisible(_A);self.sec_sel.add(self.btn_agua);self.btn_objeto=QPushButton(_tr('Convertir en objeto animado'));self.btn_objeto.clicked.connect(lambda:self.objeto_requested.emit(list(self._keys)));self.btn_objeto.setVisible(_A);self.sec_sel.add(self.btn_objeto);row=QHBoxLayout();self.lab_opac=QLabel(_tr('Opacidad'));self.lab_opac.setStyleSheet(f"color: {DIM};");self.lab_opac.setToolTip(_tr('Baja la opacidad de toda la parte sin tocar su color'));row.addWidget(self.lab_opac);self.opac_spin=QSpinBox();self.opac_spin.setRange(0,100);self.opac_spin.setSuffix(' %');self.opac_spin.setValue(100);self.opac_spin.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);self.opac_spin.valueChanged.connect(self._on_opacidad);row.addWidget(self.opac_spin,1);self.fila_opac=row;self.sec_sel.add_layout(row);self.opac_sld=QSlider(Qt.Horizontal);self.opac_sld.setRange(0,100);self.opac_sld.setValue(100);self.opac_sld.valueChanged.connect(self.opac_spin.setValue);self.opac_sld.sliderReleased.connect(self._emitir_opacidad);self.sec_sel.add(self.opac_sld);self._opac_vis=_A;self._keys=[];self._anim_keys=[];self._lim_ajuste=_A;self._quiet=_A;self._solo_lectura=_A;self._tex_activa=_A;self._tint_values={};B.addWidget(self.sec_sel);self.sec_lim=Section(_tr(_J));self._lim_boxes=[];self._lim_sliders=[]
		for(label,D)in((_tr('Radio de vuelo'),_tr('Hasta dónde se puede alejar el combate')),(_tr('Techo de vuelo'),_tr('Altura máxima a la que se puede subir (negativo = hacia arriba)')),(_tr('Profundidad de vuelo'),_tr('Cuánto se puede descender por debajo del suelo donde arranca el combate'))):row=QHBoxLayout();lab=QLabel(label);lab.setStyleSheet(f"color: {DIM};");lab.setToolTip(D);row.addWidget(lab);box=QDoubleSpinBox();box.setRange(-1e5,1e5);box.setDecimals(1);box.setSingleStep(25.);box.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);box.valueChanged.connect(self._on_limits);row.addWidget(box,1);self._lim_boxes.append(box);self.sec_lim.add_layout(row);A=QSlider(Qt.Horizontal);A.setRange(-LIM_RANGO,LIM_RANGO);A.setToolTip(D);A.valueChanged.connect(lambda v,b=box:self._on_lim_slider(b,v));self._lim_sliders.append(A);self.sec_lim.add(A)
		B.addWidget(self.sec_lim);self.sec_dest=Section(_tr('Destrucción del mapa'),expanded=_A);self.dest_cb=QComboBox();self.dest_cb.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);self.dest_cb.setMinimumContentsLength(1);self.dest_cb.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);self.dest_cb.setToolTip(_tr('A qué mapa pasa el escenario tras un ataque muy fuerte'));self.dest_cb.currentIndexChanged.connect(self._on_destruction);self.sec_dest.add(self.dest_cb);self.sec_dest.setVisible(_A);B.addWidget(self.sec_dest);self.sec_luz=Section(_tr('Luz del mapa'),expanded=_A);self._luz_boxes=[];self._luz_sliders=[]
		for(label,D,F,M)in((_tr('Giro'),_tr('Desde qué lado del mapa llega la luz'),180,5.),(_tr('Altura'),_tr('Cuánto sube la luz sobre el horizonte: 90 es justo encima del mapa'),90,2.)):row=QHBoxLayout();lab=QLabel(label);lab.setStyleSheet(f"color: {DIM};");lab.setToolTip(D);row.addWidget(lab);box=QDoubleSpinBox();box.setRange(-float(F),float(F));box.setDecimals(1);box.setSingleStep(M);box.setSuffix('°');box.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);box.valueChanged.connect(self._on_light);row.addWidget(box,1);self._luz_boxes.append(box);self.sec_luz.add_layout(row);A=QSlider(Qt.Horizontal);A.setRange(-F*10,F*10);A.setToolTip(D);A.valueChanged.connect(lambda v,b=box:self._on_luz_slider(b,v));self._luz_sliders.append(A);self.sec_luz.add(A)
		self.sec_luz.setVisible(_A);B.addWidget(self.sec_luz);self.sec_amb=Section(_tr('Ambiente'));self._tints={}
		for(etiqueta,slot,I)in((_tr('Color de polvo'),13,0),):row=QHBoxLayout();lab=QLabel(etiqueta);lab.setStyleSheet(f"color: {DIM};");row.addWidget(lab);E=QPushButton('');E.setFixedHeight(22);E.setFlat(_C);E.clicked.connect(lambda _c,s=slot,w=I:self._pick_tint(s,w));row.addWidget(E,1);self._tints[slot,I]=E;self.sec_amb.add_layout(row)
		self.luna=QCheckBox(_tr('Noche con luna'));self.luna.setToolTip(_tr('Marca el mapa como nocturno y permite el Oozaru'));self.luna.toggled.connect(self._on_luna);self.sec_amb.add(self.luna);B.addWidget(self.sec_amb);self.sec_anim=Section(_tr('Animación'));self.anim_hint=QLabel('');self.anim_hint.setObjectName(L);self.anim_hint.setWordWrap(_C);self.sec_anim.add(self.anim_hint);self.anim_on=QCheckBox(_tr('Textura animada'));self.anim_on.stateChanged.connect(self._on_anim);self.sec_anim.add(self.anim_on);row=QHBoxLayout();lab=QLabel(_tr('Dirección'));lab.setStyleSheet(f"color: {DIM};");row.addWidget(lab);self.anim_dir=QComboBox();self.anim_dir.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);self.anim_dir.setMinimumContentsLength(1);self.anim_dir.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed)
		for(J,Q)in DIRECCIONES:N=J.split()[-1];self.anim_dir.addItem(f"{_tr(J.rsplit(_B,1)[0])}  {N}")
		self.anim_dir.currentIndexChanged.connect(self._on_anim);row.addWidget(self.anim_dir,1);self.sec_anim.add_layout(row);row=QHBoxLayout();lab=QLabel(_tr('Velocidad'));lab.setStyleSheet(f"color: {DIM};");row.addWidget(lab);self.anim_speed=QSpinBox();self.anim_speed.setRange(1,127);self.anim_speed.setValue(30);self.anim_speed.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);self.anim_speed.valueChanged.connect(self._on_anim);row.addWidget(self.anim_speed,1);self.sec_anim.add_layout(row);self.anim_speed_sld=QSlider(Qt.Horizontal);self.anim_speed_sld.setRange(1,VEL_ANIM_MAX);self.anim_speed_sld.setValue(30);self.anim_speed_sld.valueChanged.connect(lambda v:_B if self._quiet else self.anim_speed.setValue(int(v)));self.sec_anim.add(self.anim_speed_sld);B.addWidget(self.sec_anim);self.sec_view=Section(_tr('Vista'),expanded=_A);self._boxes={}
		for(O,P)in VIEW_GRUPOS:
			K=QLabel(_tr(O));K.setStyleSheet(f"color: {GOLD}; font-size: 11px; font-weight: 600; margin-top: 4px;");self.sec_view.add(K)
			for(key,label)in P:self._boxes[key]=self.sec_view.add(self._checkbox(key,_tr(label)))
		self.aviso_barrera=QLabel(_tr('Con los rayos activos la barrera no se ve en el juego'));self.aviso_barrera.setObjectName(L);self.aviso_barrera.setWordWrap(_C);self.aviso_barrera.setVisible(_A);self.sec_view.add(self.aviso_barrera);B.addWidget(self.sec_view);B.addStretch(1);C.setWidget(H);G.addWidget(C)
	def _combo(self,opciones,traducir=_A):
		A=QComboBox();A.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.setMinimumContentsLength(1);A.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed)
		for B in opciones:A.addItem(_tr(B)if traducir else B,B)
		return A
	def set_barrier_note(self,activo):self.aviso_barrera.setVisible(bool(activo))
	def _checkbox(self,key,label):A=QCheckBox(label);A.stateChanged.connect(lambda _s,k=key,c=_B:self.option_changed.emit(k,self.sender().isChecked()));return A
	def sync_options(self,gl):
		for(key,A)in self._boxes.items():A.blockSignals(_C);A.setChecked(bool(getattr(gl,key)));A.blockSignals(_A)
	def _on_anim(self,_v):
		self._sync_anim_speed()
		if self._quiet or self._solo_lectura or not self._anim_keys:return
		if not self.anim_on.isChecked():A=v=0
		else:C,D=DIRECCIONES[max(0,self.anim_dir.currentIndex())][1];B=self.anim_speed.value();A,v=C*B,D*B
		self._anim_enable(self.anim_on.isChecked());self.anim_changed.emit(list(self._anim_keys),A,v)
	def _anim_enable(self,on):self.anim_dir.setEnabled(on and not self._solo_lectura);self.anim_speed.setEnabled(on and not self._solo_lectura);self.anim_speed_sld.setEnabled(on and not self._solo_lectura)
	def _sync_anim_speed(self):
		v=int(self.anim_speed.value());tope=max(VEL_ANIM_MAX,v);self.anim_speed_sld.blockSignals(_C)
		if self.anim_speed_sld.maximum()!=tope:self.anim_speed_sld.setRange(1,tope)
		self.anim_speed_sld.setValue(v);self.anim_speed_sld.blockSignals(_A)
	def show_anim(self,m,keys,nubes=()):
		E='TTT';self._quiet=_C
		if m is not _B and getattr(m,'fmt',E)!=E:keys=[]
		claves=[k for k in keys if bma7.can_animate(k[0])];D=bool(claves)and all(k in nubes for k in claves)
		if D:claves=[]
		self._anim_keys=claves
		if D:self.anim_hint.setText(_tr('El movimiento de las nubes se ajusta en la pestaña Nubes'))
		elif not keys:self.anim_hint.setText(_tr('Selecciona una parte para animar su textura'))
		else:self.anim_hint.setText('')
		self.anim_hint.setVisible(bool(self.anim_hint.text()));self.anim_on.setEnabled(bool(claves)and not self._solo_lectura);A={getattr(m.groups[g].parts[i],'anim',0)for(g,i)in claves}if claves else set();B=bool(A)and len(A)==1 and A!={0};self.anim_on.setChecked(B)
		if B:
			C,v=bma7.anim_speeds(A.pop());F=(C>0)-(C<0),(v>0)-(v<0)
			for(G,(I,H))in enumerate(DIRECCIONES):
				if H==F:self.anim_dir.setCurrentIndex(G);break
			self.anim_speed.setValue(max(1,min(127,max(abs(C),abs(v)))))
		self._sync_anim_speed();self._anim_enable(B);self._quiet=_A
	def _on_limits(self,_v):
		self._sync_lim_sliders()
		if self._quiet:return
		self.limits_changed.emit([b.value()for b in self._lim_boxes])
	def _on_destruction(self,fila):
		if self._quiet or fila<0:return
		self.destruction_changed.emit(int(self.dest_cb.itemData(fila)))
	def show_destruction(self,valor,opciones):
		B=opciones;A=valor;self._quiet=_C;self.sec_dest.setVisible(bool(B));self.dest_cb.clear();C=[v for(v,A)in B or()]
		for(v,n)in B or():self.dest_cb.addItem(_tr(n),v)
		if B and A is not _B and A not in C:self.dest_cb.addItem(_tr('Valor {0}').format(A),A);C.append(A)
		self.dest_cb.setCurrentIndex(C.index(A)if B and A in C else-1);self._quiet=_A
	def _on_light(self,_v):
		self._sync_luz_sliders()
		if self._quiet:return
		self.light_changed.emit(self._luz_boxes[0].value(),self._luz_boxes[1].value())
	def _on_luz_slider(self,box,valor):
		if self._quiet:return
		box.setValue(valor/1e1)
	def _sync_luz_sliders(self):
		for(box,A)in zip(self._luz_boxes,self._luz_sliders):A.blockSignals(_C);A.setValue(int(round(box.value()*10)));A.blockSignals(_A)
	def show_light(self,angulos):
		A=angulos;self._quiet=_C;self.sec_luz.setVisible(A is not _B)
		if A is not _B:self._luz_boxes[0].setValue(float(A['giro']));self._luz_boxes[1].setValue(float(A['altura']));self._sync_luz_sliders()
		self._quiet=_A
	def _on_lim_slider(self,box,valor):
		if self._quiet:return
		box.setValue(float(valor))
	def _sync_lim_topes(self):
		if self._lim_ajuste or len(self._lim_boxes)<3:return
		self._lim_ajuste=_C;A,B=self._lim_boxes[1],self._lim_boxes[2];B.setMinimum(A.value());A.setMaximum(B.value());self._lim_ajuste=_A
	def _sync_lim_sliders(self):
		self._sync_lim_topes()
		for(i,(box,C))in enumerate(zip(self._lim_boxes,self._lim_sliders)):
			v=int(round(box.value()));tope=max(abs(v),LIM_RANGO);A,B=-tope,tope
			if i==1:B=min(B,int(math.floor(box.maximum())))
			elif i==2:A=max(A,int(math.ceil(box.minimum())))
			if A>B:A=B
			C.blockSignals(_C);C.setRange(A,B);C.setValue(max(A,min(B,v)));C.blockSignals(_A)
	def show_limits(self,limits):
		self._quiet=_C;A=len(limits)>=3
		for box in self._lim_boxes:box.setRange(-1e5,1e5)
		for(i,box)in enumerate(self._lim_boxes):box.setEnabled(A);box.setValue(float(limits[i])if A else .0)
		for B in self._lim_sliders:B.setEnabled(A)
		self._sync_lim_sliders();self._quiet=_A
	def _pick_tint(self,slot,word):
		actual=self._tint_values.get((slot,word))or(255,255,255,255);col=QColorDialog.getColor(QColor(*actual[:3]),self,_tr('Elegir color'))
		if not col.isValid():return
		self.tint_changed.emit(slot,word,(col.red(),col.green(),col.blue(),actual[3]))
	def _on_luna(self,on):
		if not self._quiet and not self._solo_lectura:self.moon_changed.emit(bool(on))
	def show_moon(self,estado):A=estado;self._quiet=_C;self.luna.setVisible(A is not _B);self.luna.setChecked(bool(A));self.luna.setEnabled(not self._solo_lectura);self._quiet=_A
	def show_ambient(self,tints):
		C=tints;self._quiet=_C;self._tint_values=dict(C)
		for(key,B)in self._tints.items():
			A=C.get(key);B.setEnabled(A is not _B);B.setText('')
			if A:B.setStyleSheet(f"background: rgb({A[0]},{A[1]},{A[2]}); border: 1px solid #3A3B40; border-radius: 3px;")
		self._quiet=_A
	def set_formato(self,fmt):
		C='BT3';self.sec_anim.setVisible(fmt!=C);self._bt3=fmt==C;A=self._boxes.get(_I)
		if A is not _B:A.setVisible(self._bt3)
		B=self._boxes.get(_G)
		if B is not _B:B.setText(_tr(_H)if self._bt3 else _tr('Nubes'))
		self.btn_agua.setVisible(self._bt3 and bool(self._keys));self.btn_objeto.setVisible(self._bt3 and bool(self._keys))
	def set_read_only(self,valor):A=valor;self._solo_lectura=bool(A);self.sec_lim.setEnabled(not A);self.sec_dest.setEnabled(not A);self.sec_luz.setEnabled(not A);self.sec_amb.setEnabled(not A);self.sec_anim.setEnabled(not A)
	def _on_thumb(self):
		if self._solo_lectura or not self._tex_activa or not self._keys:return
		self.texture_pick_requested.emit(list(self._keys))
	def show_parts(self,m,sc,keys):
		keys=list(keys);keys=[(g,i)for(g,i)in keys or()if 0<=g<len(m.groups)and 0<=i<len(m.groups[g].parts)]
		if not keys:self.clear_selection();return
		if len(keys)==1:self.show_part(m,sc,keys[0]);return
		self._keys=keys;A=[m.groups[g].parts[i]for(g,i)in keys];B=sorted({g for(g,A)in keys});f=self.sel_fields;f.set(_D,self._grupo_txt(A,B[0])if len(B)==1 else _tr('{0} grupos').format(len(B)));f.set(_E,_tr('{0} partes').format(len(keys)));f.set(_F,sum(len(s.vertices)for p in A for s in p.dl.strips));C={p.tex_index for p in A};self._quiet=_C;self._tex_activa=_C
		if len(C)==1:tex=C.pop();D=sc.images[tex]if 0<=tex<len(sc.images)else _B;self.thumb.set_image(pil_to_pixmap(D)if D is not _B else _B,_L)
		else:self.thumb.set_image(_B,_tr('varias texturas'))
		self._quiet=_A;self.show_anim(m,keys,getattr(sc,_M,()));self.sec_sel.head.setText(_tr('Selección · {0} partes').format(len(keys)));self.btn_agua.setVisible(getattr(self,'_bt3',_A)and not self._solo_lectura);self.btn_objeto.setVisible(self.btn_agua.isVisibleTo(self))
	def show_part(self,m,sc,key):
		A=sc;g,i=key
		if not(0<=g<len(m.groups)and 0<=i<len(m.groups[g].parts)):self.clear_selection();return
		self._keys=[key];B=m.groups[g].parts[i];E=A.by_part.get(key);f=self.sel_fields;f.set(_D,self._grupo_txt([B],g));f.set(_E,i);name=A.part_names.get(key,f"Parte_{g:02d}_{i:02d}");D=sum(len(s.vertices)for s in B.dl.strips);f.set(_F,D);self._tex_activa=_C;C=A.images[B.tex_index]if 0<=B.tex_index<len(A.images)else _B;self.thumb.set_image(pil_to_pixmap(C)if C is not _B else _B,_L);self.show_anim(m,[key],getattr(A,_M,()));self.sec_sel.head.setText(_tr(_N).format(name));self.btn_agua.setVisible(getattr(self,'_bt3',_A)and not self._solo_lectura);self.btn_objeto.setVisible(self.btn_agua.isVisibleTo(self))
	def _on_opacidad(self,valor):
		self.opac_sld.blockSignals(_C);self.opac_sld.setValue(int(valor));self.opac_sld.blockSignals(_A)
		if self.opac_sld.isSliderDown():return
		self._emitir_opacidad()
	def _emitir_opacidad(self):
		if self._quiet or self._solo_lectura or not self._keys:return
		self.opacity_changed.emit(list(self._keys),pct_a_alfa(self.opac_spin.value()))
	def show_opacidad(self,alfa,visible):
		self._opac_vis=bool(visible)
		for w in(self.lab_opac,self.opac_spin,self.opac_sld):w.setVisible(self._opac_vis);w.setEnabled(not self._solo_lectura)
		if not self._opac_vis:return
		self._quiet=_C;self.opac_spin.setValue(100 if alfa is _B else alfa_a_pct(alfa));self._quiet=_A
	def _grupo_txt(self,partes,g):
		A=sorted({p.subgroup for p in partes if hasattr(p,'subgroup')})
		if not A:return group_name(g)
		return f"{group_name(g)} · {_tr("sub")} {A[0]:02d}"if len(A)==1 else f"{group_name(g)} · {len(A)} {_tr("sub-grupos")}"
	def show_group(self,m,key):g=key;self._keys=[];self._tex_activa=_A;A=m.groups[g];f=self.sel_fields;f.clear_values();f.set(_D,group_name(g));f.set(_E,f"{A.n_parts} partes");f.set(_F,sum(len(s.vertices)for p in A.parts for s in p.dl.strips));self.thumb.set_image(_B,'');self.show_anim(m,[]);self.sec_sel.head.setText(_tr(_N).format(group_name(g)))
	def clear_selection(self):self._keys=[];self._tex_activa=_A;self.btn_agua.setVisible(_A);self.btn_objeto.setVisible(_A);self.sel_fields.clear_values();self.thumb.set_image(_B,'');self.show_anim(_B,[]);self.sec_sel.head.setText(_tr(_K))
