_T='Aplicar colisiones'
_S='preset'
_R='piezas'
_Q='skip_alpha'
_P='todo'
_O='walls'
_N='compensate'
_M='flat'
_L='height'
_K='tope'
_J='detail'
_I='slope'
_H='scale'
_G='move'
_F='size'
_E='vertices'
_D=.0
_C=True
_B=False
_A=None
import math,time,numpy as np,os
from PyQt5.QtCore import Qt,QSize,pyqtSignal,QItemSelectionModel
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QTabBar,QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,QPushButton,QCheckBox,QDoubleSpinBox,QListWidget,QListWidgetItem,QSizePolicy,QGridLayout,QToolButton,QComboBox,QSplitter,QScrollArea,QLayout
from..core import brushes as B,recursos
from..core.idioma import t as _tr
from..core import collision as C
from..viewer3d import picking
from.widgets import Section
from.theme import DIM,GOLD
PRESETS=B.BOX,B.RAMP,B.PLANE,B.DISC,B.SPHERE,B.DOME,B.CAPSULE,B.CYLINDER
ICON_DIR=recursos.assets('brushes')
TOOLS=(_R,'Piezas'),(_E,'Vértices')
TOOL_DIR=recursos.assets('tools')
def tool_icon(nombre):path=os.path.join(TOOL_DIR,f"{nombre}.png");return QIcon(path)if os.path.isfile(path)else QIcon()
ICON_NAMES={B.BOX:'cubo',B.PLANE:'plano',B.SPHERE:'esfera',B.CAPSULE:'capsula',B.CYLINDER:'cilindro',B.DOME:'domo',B.DISC:'circulo',B.RAMP:'rampa',B.MESH:'malla',B.CLIP:'recorte'}
def icono_de(nombre):path=os.path.join(ICON_DIR,f"{nombre}.png");return QIcon(path)if os.path.isfile(path)else QIcon()
def brush_icon(kind):path=os.path.join(ICON_DIR,f"{ICON_NAMES[kind]}.png");return QIcon(path)if os.path.isfile(path)else QIcon()
class CollisionTab(QWidget):
	xray_changed=pyqtSignal(bool);aviso_estado=pyqtSignal(str);mode_entered=pyqtSignal();bake_requested=pyqtSignal(float,float,bool,float,bool,bool,bool,int);bake_destruct_requested=pyqtSignal(int,int,float,bool);destruct_clear_requested=pyqtSignal(int,int);destruct_load_requested=pyqtSignal(int,int);destruct_target_changed=pyqtSignal();mode_cancelled=pyqtSignal();clear_requested=pyqtSignal();capture_requested=pyqtSignal(float);obj_requested=pyqtSignal();reducir_requested=pyqtSignal();clip_requested=pyqtSignal(float);brushes_changed=pyqtSignal();spawn_requested=pyqtSignal(str);tool_changed=pyqtSignal()
	def __init__(self,parent=_A):
		b='Cancelar';U='primary';Q='panel';L='ghost';super().__init__(parent);self.brushes=[];self._respaldo=[];self.selected=-1;self.edit_mode=_B;self._objetivo='';self._con_parte=_B;self.vtool=_R;self.vsel=set();self.iman=_B;self._formato='TTT';self._vbase=_A;self._undo_stack=[];self._undo_tag=_A;self._undo_time=_D;self._quiet=_B;self._base=_A;self.scale_hint=1e2;self.clip_height=4e3;self.clip_center=_A;self.clip=_A;self.touched=_B;self.target=0;self._brush_sets={0:[],1:[]};K=QVBoxLayout(self);K.setContentsMargins(0,0,0,0);K.setSpacing(8);self.tabsel=QTabBar();self.tabsel.setObjectName('sub');self.tabsel.setExpanding(_B);self.tabsel.addTab(_tr('Colisión del mapa'));self.tabsel.addTab(_tr('Colisión de destructibles'));self.tabsel.currentChanged.connect(self._on_target);K.addWidget(self.tabsel);R=QFrame();R.setObjectName(Q);E=QHBoxLayout(R);E.setContentsMargins(10,8,10,8);self.btn_mode=QPushButton(_tr('Entrar en modo edición'));self.btn_mode.setObjectName(U);self.btn_mode.setToolTip(_tr('También con la tecla Tab'));self.btn_mode.clicked.connect(lambda:self.toggle_mode());E.addWidget(self.btn_mode);self.mode_label=QLabel('');self.mode_label.setObjectName('h2');E.addWidget(self.mode_label);self.info=QLabel(_tr('—'));E.addWidget(self.info);self.dest_box=QWidget();H=QHBoxLayout(self.dest_box);H.setContentsMargins(0,0,0,0);H.setSpacing(6);self.cb_dest=QComboBox();self.cb_dest.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);self.cb_dest.setMinimumContentsLength(1);self.cb_dest.setMinimumWidth(130);self.cb_dest.currentIndexChanged.connect(lambda _i:self.destruct_target_changed.emit());H.addWidget(self.cb_dest);self.cb_flag=QComboBox();self.cb_flag.addItem(_tr('en pie'),0);self.cb_flag.addItem(_tr('roto'),1);self.cb_flag.currentIndexChanged.connect(lambda _i:self.destruct_target_changed.emit());H.addWidget(self.cb_flag);self.btn_load_sub=QPushButton(_tr('Cargar la actual'));self.btn_load_sub.setToolTip(_tr('Trae al editor la colisión que ya tiene este destructible en este estado'));self.btn_load_sub.clicked.connect(self._emit_load_sub);H.addWidget(self.btn_load_sub);self.btn_del_sub=QPushButton(_tr('Eliminar esta colisión'));self.btn_del_sub.setObjectName(L);self.btn_del_sub.setToolTip(_tr('Quita del mapa la colisión de este destructible en el estado elegido'));self.btn_del_sub.clicked.connect(self._emit_del_sub);H.addWidget(self.btn_del_sub);self.dest_box.setVisible(_B);E.addWidget(self.dest_box);E.addStretch(1);self.part_label=QLabel('');self.part_label.setStyleSheet(f"color: {DIM};");E.addWidget(self.part_label);self.chk_xray=QCheckBox(_tr('Ver a través del mapa'));self.chk_xray.setToolTip(_tr('Dibuja las piezas por encima de la geometría'));self.chk_xray.stateChanged.connect(lambda st:self.xray_changed.emit(bool(st)));E.addWidget(self.chk_xray);self.btn_clear=QPushButton(_tr('Borrar colisión del mapa'));self.btn_clear.clicked.connect(self.clear_requested.emit);E.addWidget(self.btn_clear);K.addWidget(R);self.split=QSplitter(Qt.Vertical);V=QWidget();M=QHBoxLayout(V);M.setContentsMargins(0,0,0,0);M.setSpacing(8);N=QFrame();N.setObjectName(Q);W=QVBoxLayout(N);W.setContentsMargins(1,1,1,1);self.view_slot=N;self.slot_layout=W;M.addWidget(N,1);right=QFrame();right.setObjectName(Q);right.setMinimumWidth(330);right.setMaximumWidth(380);I=QVBoxLayout(right);I.setContentsMargins(10,10,10,10);I.setSpacing(6);X=QLabel(_tr('Piezas de colisión'));X.setObjectName('h2');I.addWidget(X);self.list=QListWidget();self.list.setSelectionMode(QListWidget.ExtendedSelection);self.list.currentRowChanged.connect(self._on_row);self.list.itemChanged.connect(self._on_item_changed);I.addWidget(self.list,1);O=QHBoxLayout();self.btn_del=QPushButton(_tr('Eliminar'));self.btn_del.setObjectName(L);self.btn_del.clicked.connect(self.delete_selected);O.addWidget(self.btn_del);self.btn_dup=QPushButton(_tr('Duplicar'));self.btn_dup.setObjectName(L);self.btn_dup.clicked.connect(self.duplicate_selected);O.addWidget(self.btn_dup);O.addStretch(1);I.addLayout(O);self.sec_tr=Section(_tr('Transformación'));J=QGridLayout();J.setHorizontalSpacing(4);J.setVerticalSpacing(4);self._spins={}
		for(col,axis)in enumerate('XYZ'):lab=QLabel(axis);lab.setAlignment(Qt.AlignCenter);lab.setStyleSheet(f"color: {DIM};");J.addWidget(lab,0,col+1)
		for(row,(key,name,Y,step))in enumerate((('pos','Posición',1e5,1e1),(_F,'Tamaño',1e5,1e1),('rot','Rotación',36e1,5.))):
			lab=QLabel(_tr(name));lab.setStyleSheet(f"color: {DIM};");J.addWidget(lab,row+1,0)
			for col in range(3):F=QDoubleSpinBox();F.setRange(-Y,Y);F.setDecimals(1);F.setSingleStep(step);F.setMinimumWidth(82);F.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);F.valueChanged.connect(self._on_spin);J.addWidget(F,row+1,col+1);self._spins[key,col]=F
		self.sec_tr.add_layout(J);S=QHBoxLayout();lab=QLabel(_tr('Superficie'));lab.setStyleSheet(f"color: {DIM};");lab.setToolTip(_tr('Tipo de suelo que se escribe en cada cara.\nLos valores provienen de los mapas oficiales; su efecto exacto en el juego no está confirmado'));S.addWidget(lab);self.surface=QComboBox();self._llenar_superficies(C.SURFACES);self.surface.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);self.surface.currentIndexChanged.connect(self._on_surface);S.addWidget(self.surface,1);self.sec_tr.add_layout(S);I.addWidget(self.sec_tr);M.addWidget(right);self.split.addWidget(V);Z=QFrame();P=QVBoxLayout(Z);P.setContentsMargins(12,6,12,6);P.setSpacing(6);self._tool_buttons={};self._preset_buttons=[];T=[]
		for(clave,etiqueta)in TOOLS:
			A=QToolButton();A.setObjectName(_S);A.setCheckable(_C);A.setToolTip(_tr(etiqueta));A.setToolTipDuration(4000);a=tool_icon(clave)
			if a.isNull():A.setText(_tr(etiqueta));A.setToolButtonStyle(Qt.ToolButtonTextOnly)
			else:A.setIcon(a);A.setIconSize(QSize(58,58));A.setToolButtonStyle(Qt.ToolButtonIconOnly)
			A.setFixedSize(62,62);A.clicked.connect(lambda _c,k=clave:self.set_tool(k));self._tool_buttons[clave]=A;T.append(A)
		self.btn_reducir=self._tool(_A,lambda:self.reducir_requested.emit(),text='Reducir',archivo='reducir');self.btn_reducir.setToolTip(_tr('Reduce la geometría de las piezas de malla seleccionadas'));T.append(self.btn_reducir);self._preset_buttons.remove(self.btn_reducir);c=[self._tool(kind,lambda _c,k=kind:self.spawn_requested.emit(k))for kind in PRESETS];self.btn_capture=self._tool(B.MESH,lambda:self.capture_requested.emit(self.slope.value()),text='Malla');self.btn_obj=self._tool(_A,lambda:self.obj_requested.emit(),text='OBJ',archivo='obj');self.btn_obj.setToolTip(_tr('Importar OBJ como pieza de colisión'));self.btn_clip=self._tool(B.CLIP,lambda:self.start_clip(),text='Recorte');self.btn_do_clip=QPushButton(_tr('Cortar y generar'));self.btn_do_clip.setObjectName(U);self.btn_do_clip.setFixedHeight(62);self.btn_do_clip.setMinimumWidth(150);self.btn_do_clip.setToolTip(_tr('Corta las partes seleccionadas del mapa por el cilindro y crea una pieza de colisión'));self.btn_do_clip.clicked.connect(lambda:self.clip_requested.emit(self.slope.value()));self.btn_do_clip.setVisible(_B);self.btn_cancel_clip=QPushButton(_tr(b));self.btn_cancel_clip.setObjectName(L);self.btn_cancel_clip.setFixedHeight(62);self.btn_cancel_clip.clicked.connect(lambda:self.end_clip());self.btn_cancel_clip.setVisible(_B);G=QHBoxLayout();G.setSpacing(18);G.addLayout(self._bloque('Herramientas',T));G.addWidget(self._sep());G.addLayout(self._bloque('Formas',c));G.addWidget(self._sep());G.addLayout(self._bloque('Desde el mapa o un archivo',[self.btn_capture,self.btn_obj,self.btn_clip,self.btn_do_clip,self.btn_cancel_clip]));G.addStretch(1);P.addLayout(G);d=self._campo(_I,'Pendiente','Descarta las caras más inclinadas que este ángulo al pasar una malla del mapa a colisión',6e1,(_D,9e1),'°');self.skip_alpha=QCheckBox(_tr('Ignorar alfa'));self.skip_alpha.setChecked(_C);self.skip_alpha.setToolTip(_tr('Descarta las partes cuya textura tiene transparencia (hierba, árboles, rejas) al convertir mallas o recortes'));e=self._campo(_J,'Simplificar','Fusiona en una sola cara las zonas cuya inclinación varía menos que este ángulo',15.,(_D,45.),'°');f=self._campo(_K,'Máx. caras','Reduce la malla hasta este número de caras colapsando aristas; en automático usa las que caben en el espacio que le queda al mapa',_D,(_D,2e4),'',auto=_C);self.walls=QCheckBox(_tr('Paredes'));self.walls.setChecked(_C);self.walls.setToolTip(_tr('Marca las caras verticales con el modificador que usan los mapas oficiales en sus paredes'));self.todo=QCheckBox(_tr('Procesar original'));self.todo.setToolTip(_tr('Vuelve a generar también la colisión que ya traía el mapa; si está apagado se conserva intacta y solo se añaden tus piezas'));g=self._campo(_L,'Altura','Desplaza la colisión final en vertical',_D,(-2e3,2e3),' u');self.flat=QCheckBox(_tr('Aplanar'));self.flat.setToolTip(_tr('Deja toda la colisión a una única altura'));self.compensate=QCheckBox(_tr('Compensar'));self.compensate.setToolTip(_tr('Sube la colisión lo justo para que la simplificación no la hunda bajo la superficie. Sube todo por igual, también las zonas planas'));self.btn_bake=QPushButton(_tr(_T));self.btn_bake.setObjectName(U);self.btn_bake.setFixedHeight(30);self.btn_bake.setMinimumWidth(150);self.btn_bake.clicked.connect(self._bake);self.btn_cancel=QPushButton(_tr(b));self.btn_cancel.setObjectName(L);self.btn_cancel.setFixedHeight(30);self.btn_cancel.setToolTip(_tr('Sale del modo edición y descarta los cambios'));self.btn_cancel.clicked.connect(self.cancel_mode);D=QHBoxLayout();D.setSpacing(18);D.addLayout(self._bloque('Al capturar del mapa',[d,self.skip_alpha]));D.addWidget(self._sep());D.addLayout(self._bloque('Al aplicar',[e,f,self.walls,self.todo]));D.addWidget(self._sep());D.addLayout(self._bloque('Ajuste vertical',[g,self.flat,self.compensate]));D.addStretch(1);D.addWidget(self.btn_bake);D.addWidget(self.btn_cancel);P.addLayout(D);self.marco=QScrollArea();self.marco.setObjectName(Q);self.marco.setWidget(Z);self.marco.setWidgetResizable(_C);self.marco.setFrameShape(QFrame.NoFrame);self.marco.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff);self.marco.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded);self.split.addWidget(self.marco);self.split.setStretchFactor(0,1);self.split.setStretchFactor(1,0);self.split.setCollapsible(0,_B);self.split.setSizes([560,152]);K.addWidget(self.split,1);self._sync_mode()
	def _bloque(self,titulo,hijos):
		A=QVBoxLayout();A.setSpacing(3);A.setContentsMargins(0,0,0,0);lab=QLabel(_tr(titulo));lab.setStyleSheet(f"color: {DIM}; font-size: 10px;");A.addWidget(lab);B=QHBoxLayout();B.setSpacing(8)
		for C in hijos:
			if isinstance(C,QLayout):B.addLayout(C)
			else:B.addWidget(C)
		B.addStretch(1);A.addLayout(B);return A
	def _campo(self,attr,texto,tip,val,rng,suf,auto=_B):
		B=QHBoxLayout();B.setSpacing(4);lab=QLabel(_tr(texto));lab.setStyleSheet(f"color: {DIM}; font-size: 11px;");lab.setToolTip(_tr(tip));B.addWidget(lab);A=QDoubleSpinBox();A.setRange(*rng);A.setDecimals(0);A.setValue(val);A.setSuffix(suf);A.setToolTip(_tr(tip));A.setFixedWidth(112 if auto else 78)
		if auto:A.setSpecialValueText(_tr('automático'))
		B.addWidget(A);setattr(self,attr,A);return B
	def _tool(self,kind,slot,text=_A,archivo=_A):
		A=QToolButton();A.setObjectName(_S);etiqueta=_tr(text or B.LABELS[kind]);A.setToolTip(_tr(etiqueta));A.setToolTipDuration(4000);C=icono_de(archivo)if archivo else brush_icon(kind)
		if C.isNull():A.setText(etiqueta);A.setToolButtonStyle(Qt.ToolButtonTextOnly)
		else:A.setIcon(C);A.setIconSize(QSize(58,58));A.setToolButtonStyle(Qt.ToolButtonIconOnly)
		A.setFixedSize(62,62);A.clicked.connect(slot);self._preset_buttons.append(A);return A
	def _sep(self):line=QFrame();line.setFrameShape(QFrame.VLine);line.setStyleSheet('color: #33363D;');line.setFixedWidth(1);return line
	def set_part(self,name):self._con_parte=bool(name);self.part_label.setText(_tr('Parte para convertir:  {0}').format(name)if name else _tr('Ninguna parte seleccionada'));self.btn_capture.setToolTip(_tr('Convertir {0} en colisión').format(name)if name else _tr('Selecciona una parte del mapa'));self._sync_mode()
	def _snapshot(self,tag):
		A=time.monotonic()
		if tag==self._undo_tag and A-self._undo_time<1.:self._undo_time=A;return
		B=[(b.kind,b.name,list(b.pos),list(b.size),list(b.rot),b.visible,_A if b.tris is _A else np.array(b.tris,copy=_C),b.surface)for b in self.brushes];self._undo_stack.append(B);del self._undo_stack[:-30];self._undo_tag=tag;self._undo_time=A
	def undo_brushes(self):
		if not self._undo_stack:return _B
		C=self._undo_stack.pop();self._undo_tag=_A;A=[]
		for(kind,name,pos,size,D,E,tris,F)in C:b=B.Brush(kind,name,pos,size,D,tris,F);b.visible=E;A.append(b)
		self.brushes[:]=A;self.selected=min(self.selected,len(self.brushes)-1);self._refresh_list();self.brushes_changed.emit();return _C
	def set_tool(self,clave):
		self.vtool=clave
		for(k,A)in self._tool_buttons.items():A.blockSignals(_C);A.setChecked(k==clave);A.blockSignals(_B)
		if clave!=_E:self.vsel=set()
		self._sync_mode();self.tool_changed.emit();self.brushes_changed.emit()
	def editing_vertices(self):return self.edit_mode and self.vtool==_E and not self.clip_mode
	def vertex_groups(self):
		b=self.current()
		if b is _A or b.tris is _A or not len(b.tris):return _A,[]
		arr=np.asarray(b.tris,dtype=np.float64).reshape(-1,3);C={};A=[]
		for(D,B)in enumerate(np.round(arr,4)):
			clave=B[0],B[1],B[2];i=C.get(clave)
			if i is _A:i=len(A);C[clave]=i;A.append([])
			A[i].append(D)
		A=[np.asarray(g,dtype=np.int64)for g in A];E=np.asarray([arr[g[0]]for g in A],dtype=np.float64);return E,A
	def vertex_points(self):
		b=self.current();A,B=self.vertex_groups()
		if b is _A or A is _A:return
		return b.local_to_world(A)
	def vertex_pick(self,mvp,x,y,width,height,additive=_B,radio=12.):
		D=additive;A=self.vertex_points()
		if A is _A or not len(A):return _B
		m=np.asarray(mvp,dtype=np.float64).T;E=np.concatenate([A,np.ones((len(A),1))],axis=1)@m.T;w=E[:,3].copy();w[np.abs(w)<1e-09]=1e-09;B=E[:,:3]/w[:,_A];F=(B[:,0]*.5+.5)*width;G=(.5-B[:,1]*.5)*height;H=(w>0)&(np.abs(B[:,0])<=1.2)&(np.abs(B[:,1])<=1.2);C=np.hypot(F-x,G-y);C[~H]=1e9;i=int(np.argmin(C))
		if C[i]>radio:
			if not D:self.vsel=set();self.brushes_changed.emit()
			return _B
		if D:self.vsel^={i}
		else:self.vsel={i}
		self.brushes_changed.emit();return _C
	def vertex_box(self,gl,x0,y0,x1,y1,aditivo=_B):
		A=self.vertex_points()
		if A is _A or not len(A):return
		B=set(np.nonzero(gl.dentro_de(A,x0,y0,x1,y1))[0].tolist());self.vsel=self.vsel|B if aditivo else B;self.brushes_changed.emit()
	def caja_piezas(self,gl,x0,y0,x1,y1,aditivo=_B):
		A=[]
		for(i,b)in enumerate(self.brushes):
			if not b.visible:continue
			if gl.dentro_de(b.triangles(),x0,y0,x1,y1).any():A.append(i)
		if not A and not aditivo:self.list.clearSelection();return
		B=QItemSelectionModel.Select if aditivo else QItemSelectionModel.ClearAndSelect
		for(n,i)in enumerate(A):self.list.selectionModel().select(self.list.model().index(i,0),B if n==0 else QItemSelectionModel.Select)
	def select_all_vertices(self,deseleccionar=_B):
		A=self.vertex_points()
		if A is _A:return
		self.vsel=set()if deseleccionar else set(range(len(A)));self.brushes_changed.emit()
	def begin_vertex_transform(self):
		b=self.current();A,B=self.vertex_groups()
		if b is _A or A is _A or not self.vsel:return
		self._snapshot(_E);self._touch();C=sorted(i for i in self.vsel if i<len(B));D=b.local_to_world(A[C]);self._vbase=C,B,np.array(b.tris,copy=_C),D;return tuple(D.mean(axis=0))
	def apply_vertex_transform(self,mode,value,pivote,iman=_A):
		b=self.current()
		if b is _A or self._vbase is _A:return
		E,H,base,C=self._vbase;B=np.asarray(pivote,dtype=np.float64)
		if mode==_G:
			A=C+np.asarray(value,dtype=np.float64)
			if iman is not _A:A=self._imantar(A,E,*iman)
		elif mode==_H:A=B+(C-B)*np.asarray(value,dtype=np.float64)
		else:I,J=value;a=math.radians(I);F,G=math.cos(a),math.sin(a);rel=C-B;out=rel.copy();D,v=[k for k in range(3)if k!=J];out[:,D]=rel[:,D]*F-rel[:,v]*G;out[:,v]=rel[:,D]*G+rel[:,v]*F;A=B+out
		K=b.world_to_local(A);tris=np.array(base,copy=_C).reshape(-1,3)
		for(L,i)in enumerate(E):tris[H[i]]=K[L]
		b.tris=tris.reshape(-1,3,3);self.brushes_changed.emit()
	def end_vertex_transform(self,applied):
		A=applied;b=self.current()
		if not A and self._vbase is not _A:
			if b is not _A:b.tris=self._vbase[2];self.brushes_changed.emit()
		elif A and b is not _A:self._fusionar_pieza(b)
		self._vbase=_A
	def _imantar(self,nuevos,idx,mvp,ancho,alto):
		A=nuevos;F=self.vertex_points()
		if F is _A:return A
		G=[i for i in range(len(F))if i not in self.vsel]
		if not G:return A
		from.vertices import _pantalla as H,RADIO_IMAN as J;I=F[G];K,L,M=H(A,mvp,ancho,alto);N,O,P=H(I,mvp,ancho,alto);B=_A
		for D in range(len(A)):
			if not M[D]:continue
			C=np.hypot(N-K[D],O-L[D]);C[~P]=1e9;E=int(np.argmin(C))
			if C[E]<=J and(B is _A or C[E]<B[0]):B=C[E],D,E
		if B is _A:return A
		return A+(I[B[2]]-A[B[1]])
	def _fusionar_pieza(self,b):
		from.vertices import _fusionar as B,FUSION as C;tris=[tuple(tuple(float(A)for A in v)+(_D,_D,0)for v in t)for t in np.asarray(b.tris,dtype=np.float64).reshape(-1,3,3)];antes=len(tris);A=B(tris,C.get(self._formato,.25))
		if len(A)!=antes:b.tris=np.asarray([[v[:3]for v in t]for t in A],dtype=np.float32);b.firma=_A;b._clave=_A;b._hclave=_A;self.vsel=set();self.brushes_changed.emit()
	def delete_vertices(self):
		b=self.current();D,A=self.vertex_groups()
		if b is _A or D is _A or not self.vsel:return 0
		self._snapshot(_E);self._touch();B=set()
		for i in self.vsel:
			if i<len(A):B.update(int(A)//3 for A in A[i])
		tris=np.asarray(b.tris,dtype=np.float32).reshape(-1,3,3);C=[t for(n,t)in enumerate(tris)if n not in B];n=len(self.vsel);self.vsel=set()
		if not C:self.delete_selected();return n
		b.tris=np.asarray(C,dtype=np.float32);b.firma=_A;b._clave=_A;b._hclave=_A;self.brushes_changed.emit();return n
	def select_all(self,deseleccionar=_B):
		A=deseleccionar
		if self.editing_vertices():self.select_all_vertices(A);return
		if not self.edit_mode or not self.brushes:return
		if A:self.list.clearSelection()
		else:self.list.selectAll()
		self.brushes_changed.emit()
	def selected_rows(self):
		A=sorted({self.list.row(it)for it in self.list.selectedItems()});A=[f for f in A if 0<=f<len(self.brushes)]
		if not A and 0<=self.selected<len(self.brushes):A=[self.selected]
		return A
	def take_view(self,widget):
		A=widget
		if A.parent()is not self.view_slot:self.slot_layout.addWidget(A)
	def cancel_mode(self):
		if not self.edit_mode:return
		if self.clip is not _A:self.end_clip()
		from..core import session;self.brushes[:]=[session._brush_from_dict(A)for A in self._respaldo or[]];self.selected=min(self.selected,len(self.brushes)-1);self.edit_mode=_B;self._refresh_list();self._sync_mode();self.brushes_changed.emit();self.mode_cancelled.emit()
	def toggle_mode(self):
		if self.clip is not _A:self.end_clip();return
		if not self.edit_mode:from..core import session;self._respaldo=[session._brush_to_dict(b)for b in self.brushes]
		self.edit_mode=not self.edit_mode;self._sync_mode()
		if self.edit_mode:self.mode_entered.emit()
		elif self.brushes:self._bake()
	def _sync_mode(self):
		A=self.clip_mode;self.btn_mode.setVisible(not self.edit_mode);objetivo=self._objetivo if self.target==1 else''
		if A:self.mode_label.setText(_tr('MODO RECORTE'));self.mode_label.setStyleSheet(f"color: {GOLD}; font-weight: 700;")
		elif self.edit_mode:self.mode_label.setText(_tr('EDITANDO · {0}').format(objetivo)if objetivo else'MODO EDICIÓN');self.mode_label.setStyleSheet(f"color: {GOLD}; font-weight: 700;")
		else:self.mode_label.setText(objetivo);self.mode_label.setStyleSheet(f"color: {DIM};")
		C=self.vtool==_E
		for(k,D)in self._tool_buttons.items():D.setEnabled(self.edit_mode and not A);D.setChecked(k==self.vtool)
		for b in self._preset_buttons:b.setEnabled(self.edit_mode and not A and not C)
		E=self.edit_mode and not A and not C and self._con_parte;self.btn_capture.setEnabled(E);self.btn_obj.setEnabled(self.edit_mode and not A and not C);self.btn_reducir.setEnabled(self.edit_mode and not A and not C and any(self.brushes[i].kind==B.MESH for i in self.selected_rows()if 0<=i<len(self.brushes)));self.btn_clip.setEnabled(E);self.btn_del.setEnabled(self.edit_mode and not A);self.btn_dup.setEnabled(self.edit_mode and not A);self.btn_do_clip.setVisible(A);self.btn_cancel_clip.setVisible(A);self.list.setEnabled(self.edit_mode and not A);self.sec_tr.setVisible(self.edit_mode);self.marco.setVisible(self.edit_mode);self.btn_bake.setEnabled(self.edit_mode and not A and bool(self.brushes));self.btn_cancel.setVisible(self.edit_mode)
	def set_stats(self,text):self.info.setText(text)
	def _touch(self):self.touched=_C
	def start_clip(self):
		if self.clip is not _A:return
		pos=[_D,_D,_D];self.clip=B.make(B.CLIP,pos,self.scale_hint,self.clip_height);self._load_spins();self._sync_mode();self.brushes_changed.emit()
	def end_clip(self):
		if self.clip is _A:return
		self.clip=_A;self._load_spins();self._sync_mode();self.brushes_changed.emit()
	@property
	def clip_mode(self):return self.clip is not _A
	def add_preset(self,kind,center=_A):A=center;pos=list(A)if A is not _A else[_D,_D,_D];self._snapshot('alta');self._touch();b=B.make(kind,pos,self.scale_hint,self.clip_height);b.name=self._unique(_tr(B.LABELS[kind]));self.brushes.append(b);self.selected=len(self.brushes)-1;self._refresh_list();self.brushes_changed.emit()
	def _unique(self,base,numbered=_C):
		A={b.name for b in self.brushes}
		if not numbered and base not in A:return base
		i=1
		while f"{base} {i}"in A:i+=1
		return f"{base} {i}"
	def add_mesh(self,name,tris,surface=2,numbered=_C,user=_C,pegada=_B,crudo=_B):
		if user:self._touch()
		local,origin=B.centered(tris);b=B.Brush(B.MESH,self._unique(name,numbered=numbered),origin,[1.,1.,1.],tris=local,surface=surface);b.user=bool(user);b.pegada=bool(pegada);b.crudo=bool(crudo)
		if not b.user:b.firma=B.firma_de(b.tris)
		self.brushes.append(b);self.selected=len(self.brushes)-1;self._refresh_list();self.brushes_changed.emit()
	def delete_selected(self):
		if self.clip_mode:return
		A=self.selected_rows()
		if not A:return
		self._snapshot('borrar');self._touch()
		for f in reversed(A):self.brushes.pop(f)
		self.selected=min(A[0],len(self.brushes)-1);self._refresh_list();self.brushes_changed.emit()
	def duplicate_selected(self):
		if self.clip_mode:return
		A=self.selected_rows()
		if not A:return
		self._snapshot('duplicar');self._touch()
		for f in A:src=self.brushes[f];copy=B.Brush(src.kind,self._unique(src.name.rstrip('0123456789 ')or src.name),list(src.pos),list(src.size),list(src.rot),_A if src.tris is _A else np.array(src.tris),src.surface);self.brushes.append(copy)
		self.selected=len(self.brushes)-1;self._refresh_list();self.brushes_changed.emit()
	def settings(self):return{_I:self.slope.value(),_J:self.detail.value(),_L:self.height.value(),_M:self.flat.isChecked(),_N:self.compensate.isChecked(),_O:self.walls.isChecked(),_P:self.todo.isChecked(),_K:self.tope.value(),_Q:self.skip_alpha.isChecked()}
	def apply_settings(self,data):
		if not data:return
		for(key,A)in((_I,self.slope),(_J,self.detail),(_L,self.height),(_K,self.tope)):
			if key in data:A.setValue(float(data[key]))
		if _M in data:self.flat.setChecked(bool(data[_M]))
		if _N in data:self.compensate.setChecked(bool(data[_N]))
		if _O in data:self.walls.setChecked(bool(data[_O]))
		if _Q in data:self.skip_alpha.setChecked(bool(data[_Q]))
		if _P in data:self.todo.setChecked(bool(data[_P]))
	def load_brushes(self,items,anadir=_B):
		self.touched=_C;A=[b for b in items if getattr(b,'user',_C)]
		if anadir:self.brushes.extend(A)
		else:self.brushes=list(items)
		self.selected=-1;self._refresh_list();self.brushes_changed.emit()
	def clear_brushes_all(self):
		self._brush_sets={0:[],1:[]}
		if self.tabsel.currentIndex()!=0:self.tabsel.setCurrentIndex(0)
		self.brushes=self._brush_sets[0];self.selected=-1;self._refresh_list()
	def clear_brushes(self):self.touched=_B;self.brushes=[];self.selected=-1;self._refresh_list();self.brushes_changed.emit()
	def current(self):
		if self.clip is not _A:return self.clip
		if 0<=self.selected<len(self.brushes):return self.brushes[self.selected]
	def _refresh_list(self):
		self._quiet=_C;self.list.clear()
		for(i,b)in enumerate(self.brushes):it=QListWidgetItem(b.name);it.setFlags(it.flags()|Qt.ItemIsUserCheckable|Qt.ItemIsEditable);it.setCheckState(Qt.Checked if b.visible else Qt.Unchecked);self.list.addItem(it)
		if 0<=self.selected<len(self.brushes):self.list.setCurrentRow(self.selected)
		self._quiet=_B;self._load_spins();self._sync_mode()
	def _on_row(self,row):
		if self._quiet or self.clip_mode:return
		self.selected=row;self._load_spins();self._sync_mode();self.brushes_changed.emit()
	def _on_item_changed(self,item):
		if self._quiet:return
		row=self.list.row(item)
		if 0<=row<len(self.brushes):
			b=self.brushes[row];b.visible=item.checkState()==Qt.Checked;A=item.text().strip()
			if A:b.name=A
			else:self._quiet=_C;item.setText(b.name);self._quiet=_B
			self.brushes_changed.emit()
	def _load_spins(self):
		b=self.current();D=b is not _A and b.kind==B.CLIP;self._quiet=_C
		for((key,col),A)in self._spins.items():
			E=not D or key in('pos',_F)and col<2;A.setEnabled(b is not _A and E)
			if b is not _A:A.setValue(float(getattr(b,key)[col]))
		self.surface.setEnabled(b is not _A)
		if b is not _A:C=self.surface.findData(int(b.surface));self.surface.setCurrentIndex(C if C>=0 else 0)
		self._quiet=_B
	def set_formato(self,fmt):self._formato=fmt
	def set_surfaces(self,tabla):
		A=tabla;actual=self.surface.currentData()
		if[self.surface.itemData(i)for i in range(self.surface.count())]==[v for(v,A)in A]:return
		self.surface.blockSignals(_C);self.surface.clear();self._llenar_superficies(A);pos=self.surface.findData(actual);self.surface.setCurrentIndex(max(0,pos));self.surface.blockSignals(_B)
	def _llenar_superficies(self,tabla):
		for(value,A)in tabla:self.surface.addItem(f"{_tr(A)}  ({value:#04x})",value)
	def _on_surface(self,_i):
		b=self.current()
		if self._quiet or b is _A:return
		self._touch();b.surface=int(self.surface.currentData());self.brushes_changed.emit()
	def _on_spin(self,_v):
		b=self.current()
		if self._quiet or b is _A:return
		self._snapshot('numeros');self._touch()
		if b.kind==B.CLIP:
			C=self.sender()
			for((key,col),A)in self._spins.items():
				if key==_F and col<2 and A is C:self._quiet=_C;self._spins[_F,1-col].setValue(A.value());self._quiet=_B;break
		D=[self.brushes[f]for f in self.selected_rows()if self.brushes[f]is not b]if b.kind!=B.CLIP else[]
		for((key,col),A)in self._spins.items():
			delta=A.value()-getattr(b,key)[col];getattr(b,key)[col]=A.value()
			if delta:
				for E in D:getattr(E,key)[col]+=delta
		self.brushes_changed.emit()
	def begin_transform(self):
		b=self.current()
		if b is _A:return
		self._snapshot('gizmo');self._grupo=[self.brushes[f]for f in self.selected_rows()]or[b];self._bases={id(x):(list(x.pos),list(x.size),list(x.rot))for x in self._grupo};self._base=list(b.pos),list(b.size),list(b.rot);return b.center()
	def reset_channel(self,mode):
		b=self.current()
		if b is _A or not b.reset(mode):return _B
		self._touch();self._load_spins();self.brushes_changed.emit();A=_tr({_G:'posición',_H:'escala','rotate':'rotación'}[mode]);self.aviso_estado.emit(_tr('{0} restablecida en {1}').format(A,b.name));return _C
	def apply_transform(self,mode,value):
		b=self.current()
		if b is _A or self._base is _A:return
		self._touch();pos,size,G=self._base
		if b.kind==B.CLIP:
			if mode==_G:b.pos=[pos[0]+value[0],pos[1]+value[1],pos[2]]
			elif mode==_H:f=(value[0]+value[1])*.5;b.size=[size[0]*f,size[1]*f,size[2]]
			else:return
			self._load_spins();self.brushes_changed.emit();return
		for x in getattr(self,'_grupo',_A)or[b]:
			A=getattr(self,'_bases',{}).get(id(x));D,E,C=A if A else(list(x.pos),list(x.size),list(x.rot))
			if mode==_G:x.pos=[D[i]+value[i]for i in range(3)]
			elif mode==_H:x.size=[E[i]*value[i]for i in range(3)]
			else:F,axis=value;x.rot=list(C);x.rot[axis]=C[axis]+F
		self._load_spins();self.brushes_changed.emit()
	def end_transform(self,applied):
		if not applied and self._base is not _A:
			b=self.current()
			if b is not _A:b.pos,b.size,b.rot=[list(x)for x in self._base];self._load_spins();self.brushes_changed.emit()
		self._base=_A
	def pick(self,mvp,x,y,width,height):
		if self.clip_mode:return-1
		best,C=-1,1e30
		for(i,b)in enumerate(self.brushes):
			if not b.visible:continue
			tris=b.triangles()
			if not tris:continue
			arr=np.asarray(tris,dtype=np.float64);D=arr[:,0],arr[:,1],arr[:,2];mask=np.ones(len(tris),dtype=bool);A=picking.ray_from_screen(mvp,x,y,width,height)
			if A is _A:return-1
			B=picking.intersect(_A,D,mask,A[0],A[1])
			if B and B[1]<C:best,C=i,B[1]
		return best
	def wire_arrays(self):
		C=[];A=[]
		for(i,b)in enumerate(self.brushes):
			if not b.visible:continue
			D=B.wire_segments(b)
			if not len(D):continue
			destino=A if not self.clip_mode and i==self.selected else C;destino.append(D)
		if self.clip is not _A:
			E=B.wire_segments(self.clip)
			if len(E):A.append(E)
		return np.concatenate(C).astype(np.float32)if C else _A,np.concatenate(A).astype(np.float32)if A else _A
	def vertex_arrays(self):
		b=self.current();F,K=self.vertex_groups()
		if not self.editing_vertices()or b is _A or F is _A:return _A,_A,_A
		B=b.local_to_world(F);C={}
		for(i,g)in enumerate(K):
			for L in g:C[int(L)]=i
		G=set();n=len(np.asarray(b.tris).reshape(-1,3))
		for t in range(n//3):
			a,H,I=C[t*3],C[t*3+1],C[t*3+2]
			for(A,v)in((a,H),(H,I),(I,a)):G.add((A,v)if A<=v else(v,A))
		crudo=np.asarray([.1,.11,.13],dtype=np.float32);M=np.asarray([1.,.82,.1],dtype=np.float32);D=[]
		for(A,v)in G:
			col=M if A in self.vsel and v in self.vsel else crudo
			for k in(A,v):D.append((B[k],col))
		J=[i for i in range(len(B))if i not in self.vsel];E=np.asarray([B[i]for i in sorted(self.vsel)if i<len(B)],dtype=np.float32)if self.vsel else _A;return np.asarray(B[J],dtype=np.float32)if J else _A,E if E is not _A and len(E)else _A,D if D else _A
	def all_triangles(self):
		out=[]
		for b in self.brushes:
			if b.visible and b.kind!=B.CLIP:out.extend(b.triangles())
		return out
	def triangles_by_surface(self):
		A={}
		for b in self.brushes:
			if b.visible and b.kind!=B.CLIP:A.setdefault(int(b.surface),[]).extend(b.triangles())
		return A
	def grupos_horneado(self,todo=_B):
		C,D,A,E={},{},{},set()
		for b in self.brushes:
			if not b.visible or b.kind==B.CLIP:continue
			if b.crudo and not todo:A.setdefault(int(b.surface),[]).extend(b.triangles())
			elif b.user or todo:destino=D if b.pegada else C;destino.setdefault(int(b.surface),[]).extend(b.triangles())
			elif B.intacta(b):E.add(int(b.surface))
			else:A.setdefault(int(b.surface),[]).extend(b.triangles())
		return C,D,A,E
	def _bake(self):
		if self.target==1:
			A=self.cb_dest.currentData()
			if A is _A:return
			self.bake_destruct_requested.emit(int(A),int(self.cb_flag.currentData()),self.detail.value(),self.walls.isChecked());return
		self.bake_requested.emit(self.slope.value(),self.detail.value(),self.flat.isChecked(),self.height.value(),self.compensate.isChecked(),self.walls.isChecked(),self.todo.isChecked(),int(self.tope.value()))
	def _emit_load_sub(self):
		A=self.cb_dest.currentData()
		if A is not _A:self.destruct_load_requested.emit(int(A),int(self.cb_flag.currentData()))
	def destruct_target(self):
		A=self.cb_dest.currentData()
		if A is _A:return _A,0
		return int(A),int(self.cb_flag.currentData())
	def set_submesh_state(self,existe,etiqueta=''):A=existe;self.btn_del_sub.setEnabled(bool(A));self.btn_load_sub.setEnabled(bool(A));self._objetivo=etiqueta;self._sync_mode()
	def _emit_del_sub(self):
		A=self.cb_dest.currentData()
		if A is not _A:self.destruct_clear_requested.emit(int(A),int(self.cb_flag.currentData()))
	def _on_target(self,i):
		if self.edit_mode:self.tabsel.blockSignals(_C);self.tabsel.setCurrentIndex(self.target);self.tabsel.blockSignals(_B);return
		self._brush_sets[self.target]=self.brushes;self.target=i;self.brushes=self._brush_sets[i];self.selected=-1;self._refresh_list();self.dest_box.setVisible(i==1);self.info.setVisible(i==0);self.destruct_target_changed.emit();self.btn_clear.setVisible(i==0);self.flat.setVisible(i==0);self.compensate.setVisible(i==0);self.height.setEnabled(i==0);self.btn_bake.setText(_tr(_T)if i==0 else _tr('Aplicar al destructible'));self.brushes_changed.emit();self._touch()
	def apuntar_destructible(self,ex_i,flag):
		self.tabsel.setCurrentIndex(1)
		for i in range(self.cb_dest.count()):
			if self.cb_dest.itemData(i)==ex_i:self.cb_dest.setCurrentIndex(i);break
		self.cb_flag.setCurrentIndex(1 if flag else 0);self.destruct_target_changed.emit()
	def set_destructibles(self,items):
		actual=self.cb_dest.currentData();self.cb_dest.blockSignals(_C);self.cb_dest.clear()
		for A in items:self.cb_dest.addItem(f"Destructible {A.index}",A.index)
		if actual is not _A and 0<=actual<len(items):self.cb_dest.setCurrentIndex(actual)
		self.cb_dest.blockSignals(_B);self.tabsel.setTabEnabled(1,bool(items))
		if not items and self.target==1:self.tabsel.setCurrentIndex(0)
