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
def tool_icon(nombre):A=os.path.join(TOOL_DIR,f"{nombre}.png");return QIcon(A)if os.path.isfile(A)else QIcon()
ICON_NAMES={B.BOX:'cubo',B.PLANE:'plano',B.SPHERE:'esfera',B.CAPSULE:'capsula',B.CYLINDER:'cilindro',B.DOME:'domo',B.DISC:'circulo',B.RAMP:'rampa',B.MESH:'malla',B.CLIP:'recorte'}
def icono_de(nombre):A=os.path.join(ICON_DIR,f"{nombre}.png");return QIcon(A)if os.path.isfile(A)else QIcon()
def brush_icon(kind):A=os.path.join(ICON_DIR,f"{ICON_NAMES[kind]}.png");return QIcon(A)if os.path.isfile(A)else QIcon()
class CollisionTab(QWidget):
	xray_changed=pyqtSignal(bool);aviso_estado=pyqtSignal(str);mode_entered=pyqtSignal();bake_requested=pyqtSignal(float,float,bool,float,bool,bool,bool,int);bake_destruct_requested=pyqtSignal(int,int,float,bool);destruct_clear_requested=pyqtSignal(int,int);destruct_load_requested=pyqtSignal(int,int);destruct_target_changed=pyqtSignal();mode_cancelled=pyqtSignal();clear_requested=pyqtSignal();capture_requested=pyqtSignal(float);obj_requested=pyqtSignal();reducir_requested=pyqtSignal();clip_requested=pyqtSignal(float);brushes_changed=pyqtSignal();spawn_requested=pyqtSignal(str);tool_changed=pyqtSignal()
	def __init__(A,parent=_A):
		g='Cancelar';Y='primary';U='panel';O='ghost';super().__init__(parent);A.brushes=[];A._respaldo=[];A.selected=-1;A.edit_mode=_B;A._objetivo='';A._con_parte=_B;A.vtool=_R;A.vsel=set();A.iman=_B;A._formato='TTT';A._vbase=_A;A._undo_stack=[];A._undo_tag=_A;A._undo_time=_D;A._quiet=_B;A._base=_A;A.scale_hint=1e2;A.clip_height=4e3;A.clip_center=_A;A.clip=_A;A.touched=_B;A.target=0;A._brush_sets={0:[],1:[]};M=QVBoxLayout(A);M.setContentsMargins(0,0,0,0);M.setSpacing(8);A.tabsel=QTabBar();A.tabsel.setObjectName('sub');A.tabsel.setExpanding(_B);A.tabsel.addTab(_tr('Colisión del mapa'));A.tabsel.addTab(_tr('Colisión de destructibles'));A.tabsel.currentChanged.connect(A._on_target);M.addWidget(A.tabsel);V=QFrame();V.setObjectName(U);G=QHBoxLayout(V);G.setContentsMargins(10,8,10,8);A.btn_mode=QPushButton(_tr('Entrar en modo edición'));A.btn_mode.setObjectName(Y);A.btn_mode.setToolTip(_tr('También con la tecla Tab'));A.btn_mode.clicked.connect(lambda:A.toggle_mode());G.addWidget(A.btn_mode);A.mode_label=QLabel('');A.mode_label.setObjectName('h2');G.addWidget(A.mode_label);A.info=QLabel(_tr('—'));G.addWidget(A.info);A.dest_box=QWidget();J=QHBoxLayout(A.dest_box);J.setContentsMargins(0,0,0,0);J.setSpacing(6);A.cb_dest=QComboBox();A.cb_dest.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.cb_dest.setMinimumContentsLength(1);A.cb_dest.setMinimumWidth(130);A.cb_dest.currentIndexChanged.connect(lambda _i:A.destruct_target_changed.emit());J.addWidget(A.cb_dest);A.cb_flag=QComboBox();A.cb_flag.addItem(_tr('en pie'),0);A.cb_flag.addItem(_tr('roto'),1);A.cb_flag.currentIndexChanged.connect(lambda _i:A.destruct_target_changed.emit());J.addWidget(A.cb_flag);A.btn_load_sub=QPushButton(_tr('Cargar la actual'));A.btn_load_sub.setToolTip(_tr('Trae al editor la colisión que ya tiene este destructible en este estado'));A.btn_load_sub.clicked.connect(A._emit_load_sub);J.addWidget(A.btn_load_sub);A.btn_del_sub=QPushButton(_tr('Eliminar esta colisión'));A.btn_del_sub.setObjectName(O);A.btn_del_sub.setToolTip(_tr('Quita del mapa la colisión de este destructible en el estado elegido'));A.btn_del_sub.clicked.connect(A._emit_del_sub);J.addWidget(A.btn_del_sub);A.dest_box.setVisible(_B);G.addWidget(A.dest_box);G.addStretch(1);A.part_label=QLabel('');A.part_label.setStyleSheet(f"color: {DIM};");G.addWidget(A.part_label);A.chk_xray=QCheckBox(_tr('Ver a través del mapa'));A.chk_xray.setToolTip(_tr('Dibuja las piezas por encima de la geometría'));A.chk_xray.stateChanged.connect(lambda st:A.xray_changed.emit(bool(st)));G.addWidget(A.chk_xray);A.btn_clear=QPushButton(_tr('Borrar colisión del mapa'));A.btn_clear.clicked.connect(A.clear_requested.emit);G.addWidget(A.btn_clear);M.addWidget(V);A.split=QSplitter(Qt.Vertical);Z=QWidget();P=QHBoxLayout(Z);P.setContentsMargins(0,0,0,0);P.setSpacing(8);Q=QFrame();Q.setObjectName(U);a=QVBoxLayout(Q);a.setContentsMargins(1,1,1,1);A.view_slot=Q;A.slot_layout=a;P.addWidget(Q,1);N=QFrame();N.setObjectName(U);N.setMinimumWidth(330);N.setMaximumWidth(380);K=QVBoxLayout(N);K.setContentsMargins(10,10,10,10);K.setSpacing(6);b=QLabel(_tr('Piezas de colisión'));b.setObjectName('h2');K.addWidget(b);A.list=QListWidget();A.list.setSelectionMode(QListWidget.ExtendedSelection);A.list.currentRowChanged.connect(A._on_row);A.list.itemChanged.connect(A._on_item_changed);K.addWidget(A.list,1);R=QHBoxLayout();A.btn_del=QPushButton(_tr('Eliminar'));A.btn_del.setObjectName(O);A.btn_del.clicked.connect(A.delete_selected);R.addWidget(A.btn_del);A.btn_dup=QPushButton(_tr('Duplicar'));A.btn_dup.setObjectName(O);A.btn_dup.clicked.connect(A.duplicate_selected);R.addWidget(A.btn_dup);R.addStretch(1);K.addLayout(R);A.sec_tr=Section(_tr('Transformación'));L=QGridLayout();L.setHorizontalSpacing(4);L.setVerticalSpacing(4);A._spins={}
		for(S,axis)in enumerate('XYZ'):E=QLabel(axis);E.setAlignment(Qt.AlignCenter);E.setStyleSheet(f"color: {DIM};");L.addWidget(E,0,S+1)
		for(c,(key,h,d,i))in enumerate((('pos','Posición',1e5,1e1),(_F,'Tamaño',1e5,1e1),('rot','Rotación',36e1,5.))):
			E=QLabel(_tr(h));E.setStyleSheet(f"color: {DIM};");L.addWidget(E,c+1,0)
			for S in range(3):H=QDoubleSpinBox();H.setRange(-d,d);H.setDecimals(1);H.setSingleStep(i);H.setMinimumWidth(82);H.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);H.valueChanged.connect(A._on_spin);L.addWidget(H,c+1,S+1);A._spins[key,S]=H
		A.sec_tr.add_layout(L);W=QHBoxLayout();E=QLabel(_tr('Superficie'));E.setStyleSheet(f"color: {DIM};");E.setToolTip(_tr('Tipo de suelo que se escribe en cada cara.\nLos valores provienen de los mapas oficiales; su efecto exacto en el juego no está confirmado'));W.addWidget(E);A.surface=QComboBox();A._llenar_superficies(C.SURFACES);A.surface.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.surface.currentIndexChanged.connect(A._on_surface);W.addWidget(A.surface,1);A.sec_tr.add_layout(W);K.addWidget(A.sec_tr);P.addWidget(N);A.split.addWidget(Z);e=QFrame();T=QVBoxLayout(e);T.setContentsMargins(12,6,12,6);T.setSpacing(6);A._tool_buttons={};A._preset_buttons=[];X=[]
		for(clave,etiqueta)in TOOLS:
			D=QToolButton();D.setObjectName(_S);D.setCheckable(_C);D.setToolTip(_tr(etiqueta));D.setToolTipDuration(4000);f=tool_icon(clave)
			if f.isNull():D.setText(_tr(etiqueta));D.setToolButtonStyle(Qt.ToolButtonTextOnly)
			else:D.setIcon(f);D.setIconSize(QSize(58,58));D.setToolButtonStyle(Qt.ToolButtonIconOnly)
			D.setFixedSize(62,62);D.clicked.connect(lambda _c,k=clave:A.set_tool(k));A._tool_buttons[clave]=D;X.append(D)
		A.btn_reducir=A._tool(_A,lambda:A.reducir_requested.emit(),text='Reducir',archivo='reducir');A.btn_reducir.setToolTip(_tr('Reduce la geometría de las piezas de malla seleccionadas'));X.append(A.btn_reducir);A._preset_buttons.remove(A.btn_reducir);j=[A._tool(kind,lambda _c,k=kind:A.spawn_requested.emit(k))for kind in PRESETS];A.btn_capture=A._tool(B.MESH,lambda:A.capture_requested.emit(A.slope.value()),text='Malla');A.btn_obj=A._tool(_A,lambda:A.obj_requested.emit(),text='OBJ',archivo='obj');A.btn_obj.setToolTip(_tr('Importar OBJ como pieza de colisión'));A.btn_clip=A._tool(B.CLIP,lambda:A.start_clip(),text='Recorte');A.btn_do_clip=QPushButton(_tr('Cortar y generar'));A.btn_do_clip.setObjectName(Y);A.btn_do_clip.setFixedHeight(62);A.btn_do_clip.setMinimumWidth(150);A.btn_do_clip.setToolTip(_tr('Corta las partes seleccionadas del mapa por el cilindro y crea una pieza de colisión'));A.btn_do_clip.clicked.connect(lambda:A.clip_requested.emit(A.slope.value()));A.btn_do_clip.setVisible(_B);A.btn_cancel_clip=QPushButton(_tr(g));A.btn_cancel_clip.setObjectName(O);A.btn_cancel_clip.setFixedHeight(62);A.btn_cancel_clip.clicked.connect(lambda:A.end_clip());A.btn_cancel_clip.setVisible(_B);I=QHBoxLayout();I.setSpacing(18);I.addLayout(A._bloque('Herramientas',X));I.addWidget(A._sep());I.addLayout(A._bloque('Formas',j));I.addWidget(A._sep());I.addLayout(A._bloque('Desde el mapa o un archivo',[A.btn_capture,A.btn_obj,A.btn_clip,A.btn_do_clip,A.btn_cancel_clip]));I.addStretch(1);T.addLayout(I);k=A._campo(_I,'Pendiente','Descarta las caras más inclinadas que este ángulo al pasar una malla del mapa a colisión',6e1,(_D,9e1),'°');A.skip_alpha=QCheckBox(_tr('Ignorar alfa'));A.skip_alpha.setChecked(_C);A.skip_alpha.setToolTip(_tr('Descarta las partes cuya textura tiene transparencia (hierba, árboles, rejas) al convertir mallas o recortes'));l=A._campo(_J,'Simplificar','Fusiona en una sola cara las zonas cuya inclinación varía menos que este ángulo',15.,(_D,45.),'°');m=A._campo(_K,'Máx. caras','Reduce la malla hasta este número de caras colapsando aristas; en automático usa las que caben en el espacio que le queda al mapa',_D,(_D,2e4),'',auto=_C);A.walls=QCheckBox(_tr('Paredes'));A.walls.setChecked(_C);A.walls.setToolTip(_tr('Marca las caras verticales con el modificador que usan los mapas oficiales en sus paredes'));A.todo=QCheckBox(_tr('Procesar original'));A.todo.setToolTip(_tr('Vuelve a generar también la colisión que ya traía el mapa; si está apagado se conserva intacta y solo se añaden tus piezas'));n=A._campo(_L,'Altura','Desplaza la colisión final en vertical',_D,(-2e3,2e3),' u');A.flat=QCheckBox(_tr('Aplanar'));A.flat.setToolTip(_tr('Deja toda la colisión a una única altura'));A.compensate=QCheckBox(_tr('Compensar'));A.compensate.setToolTip(_tr('Sube la colisión lo justo para que la simplificación no la hunda bajo la superficie. Sube todo por igual, también las zonas planas'));A.btn_bake=QPushButton(_tr(_T));A.btn_bake.setObjectName(Y);A.btn_bake.setFixedHeight(30);A.btn_bake.setMinimumWidth(150);A.btn_bake.clicked.connect(A._bake);A.btn_cancel=QPushButton(_tr(g));A.btn_cancel.setObjectName(O);A.btn_cancel.setFixedHeight(30);A.btn_cancel.setToolTip(_tr('Sale del modo edición y descarta los cambios'));A.btn_cancel.clicked.connect(A.cancel_mode);F=QHBoxLayout();F.setSpacing(18);F.addLayout(A._bloque('Al capturar del mapa',[k,A.skip_alpha]));F.addWidget(A._sep());F.addLayout(A._bloque('Al aplicar',[l,m,A.walls,A.todo]));F.addWidget(A._sep());F.addLayout(A._bloque('Ajuste vertical',[n,A.flat,A.compensate]));F.addStretch(1);F.addWidget(A.btn_bake);F.addWidget(A.btn_cancel);T.addLayout(F);A.marco=QScrollArea();A.marco.setObjectName(U);A.marco.setWidget(e);A.marco.setWidgetResizable(_C);A.marco.setFrameShape(QFrame.NoFrame);A.marco.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff);A.marco.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded);A.split.addWidget(A.marco);A.split.setStretchFactor(0,1);A.split.setStretchFactor(1,0);A.split.setCollapsible(0,_B);A.split.setSizes([560,152]);M.addWidget(A.split,1);A._sync_mode()
	def _bloque(E,titulo,hijos):
		A=QVBoxLayout();A.setSpacing(3);A.setContentsMargins(0,0,0,0);D=QLabel(_tr(titulo));D.setStyleSheet(f"color: {DIM}; font-size: 10px;");A.addWidget(D);B=QHBoxLayout();B.setSpacing(8)
		for C in hijos:
			if isinstance(C,QLayout):B.addLayout(C)
			else:B.addWidget(C)
		B.addStretch(1);A.addLayout(B);return A
	def _campo(D,attr,texto,tip,val,rng,suf,auto=_B):
		B=QHBoxLayout();B.setSpacing(4);C=QLabel(_tr(texto));C.setStyleSheet(f"color: {DIM}; font-size: 11px;");C.setToolTip(_tr(tip));B.addWidget(C);A=QDoubleSpinBox();A.setRange(*rng);A.setDecimals(0);A.setValue(val);A.setSuffix(suf);A.setToolTip(_tr(tip));A.setFixedWidth(112 if auto else 78)
		if auto:A.setSpecialValueText(_tr('automático'))
		B.addWidget(A);setattr(D,attr,A);return B
	def _tool(D,kind,slot,text=_A,archivo=_A):
		A=QToolButton();A.setObjectName(_S);etiqueta=_tr(text or B.LABELS[kind]);A.setToolTip(_tr(etiqueta));A.setToolTipDuration(4000);C=icono_de(archivo)if archivo else brush_icon(kind)
		if C.isNull():A.setText(etiqueta);A.setToolButtonStyle(Qt.ToolButtonTextOnly)
		else:A.setIcon(C);A.setIconSize(QSize(58,58));A.setToolButtonStyle(Qt.ToolButtonIconOnly)
		A.setFixedSize(62,62);A.clicked.connect(slot);D._preset_buttons.append(A);return A
	def _sep(B):A=QFrame();A.setFrameShape(QFrame.VLine);A.setStyleSheet('color: #33363D;');A.setFixedWidth(1);return A
	def set_part(B,name):A=name;B._con_parte=bool(A);B.part_label.setText(_tr('Parte para convertir:  {0}').format(A)if A else _tr('Ninguna parte seleccionada'));B.btn_capture.setToolTip(_tr('Convertir {0} en colisión').format(A)if A else _tr('Selecciona una parte del mapa'));B._sync_mode()
	def _snapshot(A,tag):
		B=time.monotonic()
		if tag==A._undo_tag and B-A._undo_time<1.:A._undo_time=B;return
		C=[(A.kind,A.name,list(A.pos),list(A.size),list(A.rot),A.visible,_A if A.tris is _A else np.array(A.tris,copy=_C),A.surface)for A in A.brushes];A._undo_stack.append(C);del A._undo_stack[:-30];A._undo_tag=tag;A._undo_time=B
	def undo_brushes(A):
		if not A._undo_stack:return _B
		E=A._undo_stack.pop();A._undo_tag=_A;C=[]
		for(kind,F,pos,size,G,H,tris,I)in E:D=B.Brush(kind,F,pos,size,G,tris,I);D.visible=H;C.append(D)
		A.brushes[:]=C;A.selected=min(A.selected,len(A.brushes)-1);A._refresh_list();A.brushes_changed.emit();return _C
	def set_tool(A,clave):
		A.vtool=clave
		for(C,B)in A._tool_buttons.items():B.blockSignals(_C);B.setChecked(C==clave);B.blockSignals(_B)
		if clave!=_E:A.vsel=set()
		A._sync_mode();A.tool_changed.emit();A.brushes_changed.emit()
	def editing_vertices(A):return A.edit_mode and A.vtool==_E and not A.clip_mode
	def vertex_groups(G):
		B=G.current()
		if B is _A or B.tris is _A or not len(B.tris):return _A,[]
		E=np.asarray(B.tris,dtype=np.float64).reshape(-1,3);F={};A=[]
		for(H,D)in enumerate(np.round(E,4)):
			clave=D[0],D[1],D[2];C=F.get(clave)
			if C is _A:C=len(A);F[clave]=C;A.append([])
			A[C].append(H)
		A=[np.asarray(A,dtype=np.int64)for A in A];I=np.asarray([E[A[0]]for A in A],dtype=np.float64);return I,A
	def vertex_points(A):
		B=A.current();C,D=A.vertex_groups()
		if B is _A or C is _A:return
		return B.local_to_world(C)
	def vertex_pick(A,mvp,x,y,width,height,additive=_B,radio=12.):
		G=additive;B=A.vertex_points()
		if B is _A or not len(B):return _B
		m=np.asarray(mvp,dtype=np.float64).T;H=np.concatenate([B,np.ones((len(B),1))],axis=1)@m.T;C=H[:,3].copy();C[np.abs(C)<1e-09]=1e-09;D=H[:,:3]/C[:,_A];I=(D[:,0]*.5+.5)*width;J=(.5-D[:,1]*.5)*height;K=(C>0)&(np.abs(D[:,0])<=1.2)&(np.abs(D[:,1])<=1.2);E=np.hypot(I-x,J-y);E[~K]=1e9;F=int(np.argmin(E))
		if E[F]>radio:
			if not G:A.vsel=set();A.brushes_changed.emit()
			return _B
		if G:A.vsel^={F}
		else:A.vsel={F}
		A.brushes_changed.emit();return _C
	def vertex_box(A,gl,x0,y0,x1,y1,aditivo=_B):
		B=A.vertex_points()
		if B is _A or not len(B):return
		C=set(np.nonzero(gl.dentro_de(B,x0,y0,x1,y1))[0].tolist());A.vsel=A.vsel|C if aditivo else C;A.brushes_changed.emit()
	def caja_piezas(A,gl,x0,y0,x1,y1,aditivo=_B):
		B=[]
		for(C,D)in enumerate(A.brushes):
			if not D.visible:continue
			if gl.dentro_de(D.triangles(),x0,y0,x1,y1).any():B.append(C)
		if not B and not aditivo:A.list.clearSelection();return
		E=QItemSelectionModel.Select if aditivo else QItemSelectionModel.ClearAndSelect
		for(F,C)in enumerate(B):A.list.selectionModel().select(A.list.model().index(C,0),E if F==0 else QItemSelectionModel.Select)
	def select_all_vertices(A,deseleccionar=_B):
		B=A.vertex_points()
		if B is _A:return
		A.vsel=set()if deseleccionar else set(range(len(B)));A.brushes_changed.emit()
	def begin_vertex_transform(A):
		B=A.current();C,D=A.vertex_groups()
		if B is _A or C is _A or not A.vsel:return
		A._snapshot(_E);A._touch();E=sorted(A for A in A.vsel if A<len(D));F=B.local_to_world(C[E]);A._vbase=E,D,np.array(B.tris,copy=_C),F;return tuple(F.mean(axis=0))
	def apply_vertex_transform(A,mode,value,pivote,iman=_A):
		D=value;E=A.current()
		if E is _A or A._vbase is _A:return
		I,M,base,F=A._vbase;C=np.asarray(pivote,dtype=np.float64)
		if mode==_G:
			B=F+np.asarray(D,dtype=np.float64)
			if iman is not _A:B=A._imantar(B,I,*iman)
		elif mode==_H:B=C+(F-C)*np.asarray(D,dtype=np.float64)
		else:N,O=D;J=math.radians(N);K,L=math.cos(J),math.sin(J);rel=F-C;out=rel.copy();G,H=[A for A in range(3)if A!=O];out[:,G]=rel[:,G]*K-rel[:,H]*L;out[:,H]=rel[:,G]*L+rel[:,H]*K;B=C+out
		P=E.world_to_local(B);tris=np.array(base,copy=_C).reshape(-1,3)
		for(Q,R)in enumerate(I):tris[M[R]]=P[Q]
		E.tris=tris.reshape(-1,3,3);A.brushes_changed.emit()
	def end_vertex_transform(A,applied):
		C=applied;B=A.current()
		if not C and A._vbase is not _A:
			if B is not _A:B.tris=A._vbase[2];A.brushes_changed.emit()
		elif C and B is not _A:A._fusionar_pieza(B)
		A._vbase=_A
	def _imantar(G,nuevos,idx,mvp,ancho,alto):
		A=nuevos;F=G.vertex_points()
		if F is _A:return A
		H=[A for A in range(len(F))if A not in G.vsel]
		if not H:return A
		from.vertices import _pantalla as I,RADIO_IMAN as K;J=F[H];L,M,N=I(A,mvp,ancho,alto);O,P,Q=I(J,mvp,ancho,alto);B=_A
		for D in range(len(A)):
			if not N[D]:continue
			C=np.hypot(O-L[D],P-M[D]);C[~Q]=1e9;E=int(np.argmin(C))
			if C[E]<=K and(B is _A or C[E]<B[0]):B=C[E],D,E
		if B is _A:return A
		return A+(J[B[2]]-A[B[1]])
	def _fusionar_pieza(A,b):
		from.vertices import _fusionar as C,FUSION as D;tris=[tuple(tuple(float(A)for A in A)+(_D,_D,0)for A in A)for A in np.asarray(b.tris,dtype=np.float64).reshape(-1,3,3)];antes=len(tris);B=C(tris,D.get(A._formato,.25))
		if len(B)!=antes:b.tris=np.asarray([[A[:3]for A in A]for A in B],dtype=np.float32);b.firma=_A;b._clave=_A;b._hclave=_A;A.vsel=set();A.brushes_changed.emit()
	def delete_vertices(A):
		B=A.current();H,C=A.vertex_groups()
		if B is _A or H is _A or not A.vsel:return 0
		A._snapshot(_E);A._touch();D=set()
		for E in A.vsel:
			if E<len(C):D.update(int(A)//3 for A in C[E])
		tris=np.asarray(B.tris,dtype=np.float32).reshape(-1,3,3);F=[B for(A,B)in enumerate(tris)if A not in D];G=len(A.vsel);A.vsel=set()
		if not F:A.delete_selected();return G
		B.tris=np.asarray(F,dtype=np.float32);B.firma=_A;B._clave=_A;B._hclave=_A;A.brushes_changed.emit();return G
	def select_all(A,deseleccionar=_B):
		B=deseleccionar
		if A.editing_vertices():A.select_all_vertices(B);return
		if not A.edit_mode or not A.brushes:return
		if B:A.list.clearSelection()
		else:A.list.selectAll()
		A.brushes_changed.emit()
	def selected_rows(A):
		B=sorted({A.list.row(B)for B in A.list.selectedItems()});B=[B for B in B if 0<=B<len(A.brushes)]
		if not B and 0<=A.selected<len(A.brushes):B=[A.selected]
		return B
	def take_view(A,widget):
		B=widget
		if B.parent()is not A.view_slot:A.slot_layout.addWidget(B)
	def cancel_mode(A):
		if not A.edit_mode:return
		if A.clip is not _A:A.end_clip()
		from..core import session as B;A.brushes[:]=[B._brush_from_dict(A)for A in A._respaldo or[]];A.selected=min(A.selected,len(A.brushes)-1);A.edit_mode=_B;A._refresh_list();A._sync_mode();A.brushes_changed.emit();A.mode_cancelled.emit()
	def toggle_mode(A):
		if A.clip is not _A:A.end_clip();return
		if not A.edit_mode:from..core import session as B;A._respaldo=[B._brush_to_dict(A)for A in A.brushes]
		A.edit_mode=not A.edit_mode;A._sync_mode()
		if A.edit_mode:A.mode_entered.emit()
		elif A.brushes:A._bake()
	def _sync_mode(A):
		C=A.clip_mode;A.btn_mode.setVisible(not A.edit_mode);objetivo=A._objetivo if A.target==1 else''
		if C:A.mode_label.setText(_tr('MODO RECORTE'));A.mode_label.setStyleSheet(f"color: {GOLD}; font-weight: 700;")
		elif A.edit_mode:A.mode_label.setText(_tr('EDITANDO · {0}').format(objetivo)if objetivo else'MODO EDICIÓN');A.mode_label.setStyleSheet(f"color: {GOLD}; font-weight: 700;")
		else:A.mode_label.setText(objetivo);A.mode_label.setStyleSheet(f"color: {DIM};")
		D=A.vtool==_E
		for(G,E)in A._tool_buttons.items():E.setEnabled(A.edit_mode and not C);E.setChecked(G==A.vtool)
		for H in A._preset_buttons:H.setEnabled(A.edit_mode and not C and not D)
		F=A.edit_mode and not C and not D and A._con_parte;A.btn_capture.setEnabled(F);A.btn_obj.setEnabled(A.edit_mode and not C and not D);A.btn_reducir.setEnabled(A.edit_mode and not C and not D and any(A.brushes[C].kind==B.MESH for C in A.selected_rows()if 0<=C<len(A.brushes)));A.btn_clip.setEnabled(F);A.btn_del.setEnabled(A.edit_mode and not C);A.btn_dup.setEnabled(A.edit_mode and not C);A.btn_do_clip.setVisible(C);A.btn_cancel_clip.setVisible(C);A.list.setEnabled(A.edit_mode and not C);A.sec_tr.setVisible(A.edit_mode);A.marco.setVisible(A.edit_mode);A.btn_bake.setEnabled(A.edit_mode and not C and bool(A.brushes));A.btn_cancel.setVisible(A.edit_mode)
	def set_stats(A,text):A.info.setText(text)
	def _touch(A):A.touched=_C
	def start_clip(A):
		if A.clip is not _A:return
		pos=[_D,_D,_D];A.clip=B.make(B.CLIP,pos,A.scale_hint,A.clip_height);A._load_spins();A._sync_mode();A.brushes_changed.emit()
	def end_clip(A):
		if A.clip is _A:return
		A.clip=_A;A._load_spins();A._sync_mode();A.brushes_changed.emit()
	@property
	def clip_mode(self):return self.clip is not _A
	def add_preset(A,kind,center=_A):C=center;pos=list(C)if C is not _A else[_D,_D,_D];A._snapshot('alta');A._touch();D=B.make(kind,pos,A.scale_hint,A.clip_height);D.name=A._unique(_tr(B.LABELS[kind]));A.brushes.append(D);A.selected=len(A.brushes)-1;A._refresh_list();A.brushes_changed.emit()
	def _unique(C,base,numbered=_C):
		B={A.name for A in C.brushes}
		if not numbered and base not in B:return base
		A=1
		while f"{base} {A}"in B:A+=1
		return f"{base} {A}"
	def add_mesh(A,name,tris,surface=2,numbered=_C,user=_C,pegada=_B,crudo=_B):
		if user:A._touch()
		D,E=B.centered(tris);C=B.Brush(B.MESH,A._unique(name,numbered=numbered),E,[1.,1.,1.],tris=D,surface=surface);C.user=bool(user);C.pegada=bool(pegada);C.crudo=bool(crudo)
		if not C.user:C.firma=B.firma_de(C.tris)
		A.brushes.append(C);A.selected=len(A.brushes)-1;A._refresh_list();A.brushes_changed.emit()
	def delete_selected(A):
		if A.clip_mode:return
		B=A.selected_rows()
		if not B:return
		A._snapshot('borrar');A._touch()
		for C in reversed(B):A.brushes.pop(C)
		A.selected=min(B[0],len(A.brushes)-1);A._refresh_list();A.brushes_changed.emit()
	def duplicate_selected(A):
		if A.clip_mode:return
		D=A.selected_rows()
		if not D:return
		A._snapshot('duplicar');A._touch()
		for E in D:C=A.brushes[E];copy=B.Brush(C.kind,A._unique(C.name.rstrip('0123456789 ')or C.name),list(C.pos),list(C.size),list(C.rot),_A if C.tris is _A else np.array(C.tris),C.surface);A.brushes.append(copy)
		A.selected=len(A.brushes)-1;A._refresh_list();A.brushes_changed.emit()
	def settings(A):return{_I:A.slope.value(),_J:A.detail.value(),_L:A.height.value(),_M:A.flat.isChecked(),_N:A.compensate.isChecked(),_O:A.walls.isChecked(),_P:A.todo.isChecked(),_K:A.tope.value(),_Q:A.skip_alpha.isChecked()}
	def apply_settings(A,data):
		if not data:return
		for(key,B)in((_I,A.slope),(_J,A.detail),(_L,A.height),(_K,A.tope)):
			if key in data:B.setValue(float(data[key]))
		if _M in data:A.flat.setChecked(bool(data[_M]))
		if _N in data:A.compensate.setChecked(bool(data[_N]))
		if _O in data:A.walls.setChecked(bool(data[_O]))
		if _Q in data:A.skip_alpha.setChecked(bool(data[_Q]))
		if _P in data:A.todo.setChecked(bool(data[_P]))
	def load_brushes(A,items,anadir=_B):
		B=items;A.touched=_C;C=[A for A in B if getattr(A,'user',_C)]
		if anadir:A.brushes.extend(C)
		else:A.brushes=list(B)
		A.selected=-1;A._refresh_list();A.brushes_changed.emit()
	def clear_brushes_all(A):
		A._brush_sets={0:[],1:[]}
		if A.tabsel.currentIndex()!=0:A.tabsel.setCurrentIndex(0)
		A.brushes=A._brush_sets[0];A.selected=-1;A._refresh_list()
	def clear_brushes(A):A.touched=_B;A.brushes=[];A.selected=-1;A._refresh_list();A.brushes_changed.emit()
	def current(A):
		if A.clip is not _A:return A.clip
		if 0<=A.selected<len(A.brushes):return A.brushes[A.selected]
	def _refresh_list(A):
		A._quiet=_C;A.list.clear()
		for(D,C)in enumerate(A.brushes):B=QListWidgetItem(C.name);B.setFlags(B.flags()|Qt.ItemIsUserCheckable|Qt.ItemIsEditable);B.setCheckState(Qt.Checked if C.visible else Qt.Unchecked);A.list.addItem(B)
		if 0<=A.selected<len(A.brushes):A.list.setCurrentRow(A.selected)
		A._quiet=_B;A._load_spins();A._sync_mode()
	def _on_row(A,row):
		if A._quiet or A.clip_mode:return
		A.selected=row;A._load_spins();A._sync_mode();A.brushes_changed.emit()
	def _on_item_changed(A,item):
		B=item
		if A._quiet:return
		D=A.list.row(B)
		if 0<=D<len(A.brushes):
			C=A.brushes[D];C.visible=B.checkState()==Qt.Checked;E=B.text().strip()
			if E:C.name=E
			else:A._quiet=_C;B.setText(C.name);A._quiet=_B
			A.brushes_changed.emit()
	def _load_spins(C):
		A=C.current();G=A is not _A and A.kind==B.CLIP;C._quiet=_C
		for((key,D),E)in C._spins.items():
			H=not G or key in('pos',_F)and D<2;E.setEnabled(A is not _A and H)
			if A is not _A:E.setValue(float(getattr(A,key)[D]))
		C.surface.setEnabled(A is not _A)
		if A is not _A:F=C.surface.findData(int(A.surface));C.surface.setCurrentIndex(F if F>=0 else 0)
		C._quiet=_B
	def set_formato(A,fmt):A._formato=fmt
	def set_surfaces(A,tabla):
		B=tabla;C=A.surface.currentData()
		if[A.surface.itemData(B)for B in range(A.surface.count())]==[A for(A,B)in B]:return
		A.surface.blockSignals(_C);A.surface.clear();A._llenar_superficies(B);pos=A.surface.findData(C);A.surface.setCurrentIndex(max(0,pos));A.surface.blockSignals(_B)
	def _llenar_superficies(B,tabla):
		for(A,C)in tabla:B.surface.addItem(f"{_tr(C)}  ({A:#04x})",A)
	def _on_surface(A,_i):
		B=A.current()
		if A._quiet or B is _A:return
		A._touch();B.surface=int(A.surface.currentData());A.brushes_changed.emit()
	def _on_spin(A,_v):
		C=A.current()
		if A._quiet or C is _A:return
		A._snapshot('numeros');A._touch()
		if C.kind==B.CLIP:
			G=A.sender()
			for((key,D),E)in A._spins.items():
				if key==_F and D<2 and E is G:A._quiet=_C;A._spins[_F,1-D].setValue(E.value());A._quiet=_B;break
		H=[A.brushes[B]for B in A.selected_rows()if A.brushes[B]is not C]if C.kind!=B.CLIP else[]
		for((key,D),E)in A._spins.items():
			F=E.value()-getattr(C,key)[D];getattr(C,key)[D]=E.value()
			if F:
				for I in H:getattr(I,key)[D]+=F
		A.brushes_changed.emit()
	def begin_transform(A):
		B=A.current()
		if B is _A:return
		A._snapshot('gizmo');A._grupo=[A.brushes[B]for B in A.selected_rows()]or[B];A._bases={id(A):(list(A.pos),list(A.size),list(A.rot))for A in A._grupo};A._base=list(B.pos),list(B.size),list(B.rot);return B.center()
	def reset_channel(A,mode):
		B=A.current()
		if B is _A or not B.reset(mode):return _B
		A._touch();A._load_spins();A.brushes_changed.emit();C=_tr({_G:'posición',_H:'escala','rotate':'rotación'}[mode]);A.aviso_estado.emit(_tr('{0} restablecida en {1}').format(C,B.name));return _C
	def apply_transform(A,mode,value):
		F=mode;D=value;E=A.current()
		if E is _A or A._base is _A:return
		A._touch();pos,size,M=A._base
		if E.kind==B.CLIP:
			if F==_G:E.pos=[pos[0]+D[0],pos[1]+D[1],pos[2]]
			elif F==_H:G=(D[0]+D[1])*.5;E.size=[size[0]*G,size[1]*G,size[2]]
			else:return
			A._load_spins();A.brushes_changed.emit();return
		for C in getattr(A,'_grupo',_A)or[E]:
			H=getattr(A,'_bases',{}).get(id(C));J,K,I=H if H else(list(C.pos),list(C.size),list(C.rot))
			if F==_G:C.pos=[J[A]+D[A]for A in range(3)]
			elif F==_H:C.size=[K[A]*D[A]for A in range(3)]
			else:L,axis=D;C.rot=list(I);C.rot[axis]=I[axis]+L
		A._load_spins();A.brushes_changed.emit()
	def end_transform(A,applied):
		if not applied and A._base is not _A:
			B=A.current()
			if B is not _A:B.pos,B.size,B.rot=[list(A)for A in A._base];A._load_spins();A.brushes_changed.emit()
		A._base=_A
	def pick(D,mvp,x,y,width,height):
		if D.clip_mode:return-1
		E,F=-1,1e30
		for(H,G)in enumerate(D.brushes):
			if not G.visible:continue
			tris=G.triangles()
			if not tris:continue
			A=np.asarray(tris,dtype=np.float64);I=A[:,0],A[:,1],A[:,2];J=np.ones(len(tris),dtype=bool);B=picking.ray_from_screen(mvp,x,y,width,height)
			if B is _A:return-1
			C=picking.intersect(_A,I,J,B[0],B[1])
			if C and C[1]<F:E,F=H,C[1]
		return E
	def wire_arrays(A):
		D=[];C=[]
		for(H,E)in enumerate(A.brushes):
			if not E.visible:continue
			F=B.wire_segments(E)
			if not len(F):continue
			destino=C if not A.clip_mode and H==A.selected else D;destino.append(F)
		if A.clip is not _A:
			G=B.wire_segments(A.clip)
			if len(G):C.append(G)
		return np.concatenate(D).astype(np.float32)if D else _A,np.concatenate(C).astype(np.float32)if C else _A
	def vertex_arrays(A):
		F=A.current();J,P=A.vertex_groups()
		if not A.editing_vertices()or F is _A or J is _A:return _A,_A,_A
		D=F.local_to_world(J);E={}
		for(Q,R)in enumerate(P):
			for S in R:E[int(S)]=Q
		K=set();T=len(np.asarray(F.tris).reshape(-1,3))
		for G in range(T//3):
			L,M,N=E[G*3],E[G*3+1],E[G*3+2]
			for(B,C)in((L,M),(M,N),(N,L)):K.add((B,C)if B<=C else(C,B))
		crudo=np.asarray([.1,.11,.13],dtype=np.float32);U=np.asarray([1.,.82,.1],dtype=np.float32);H=[]
		for(B,C)in K:
			V=U if B in A.vsel and C in A.vsel else crudo
			for W in(B,C):H.append((D[W],V))
		O=[B for B in range(len(D))if B not in A.vsel];I=np.asarray([D[A]for A in sorted(A.vsel)if A<len(D)],dtype=np.float32)if A.vsel else _A;return np.asarray(D[O],dtype=np.float32)if O else _A,I if I is not _A and len(I)else _A,H if H else _A
	def all_triangles(C):
		out=[]
		for A in C.brushes:
			if A.visible and A.kind!=B.CLIP:out.extend(A.triangles())
		return out
	def triangles_by_surface(D):
		C={}
		for A in D.brushes:
			if A.visible and A.kind!=B.CLIP:C.setdefault(int(A.surface),[]).extend(A.triangles())
		return C
	def grupos_horneado(G,todo=_B):
		D,E,C,F={},{},{},set()
		for A in G.brushes:
			if not A.visible or A.kind==B.CLIP:continue
			if A.crudo and not todo:C.setdefault(int(A.surface),[]).extend(A.triangles())
			elif A.user or todo:destino=E if A.pegada else D;destino.setdefault(int(A.surface),[]).extend(A.triangles())
			elif B.intacta(A):F.add(int(A.surface))
			else:C.setdefault(int(A.surface),[]).extend(A.triangles())
		return D,E,C,F
	def _bake(A):
		if A.target==1:
			B=A.cb_dest.currentData()
			if B is _A:return
			A.bake_destruct_requested.emit(int(B),int(A.cb_flag.currentData()),A.detail.value(),A.walls.isChecked());return
		A.bake_requested.emit(A.slope.value(),A.detail.value(),A.flat.isChecked(),A.height.value(),A.compensate.isChecked(),A.walls.isChecked(),A.todo.isChecked(),int(A.tope.value()))
	def _emit_load_sub(A):
		B=A.cb_dest.currentData()
		if B is not _A:A.destruct_load_requested.emit(int(B),int(A.cb_flag.currentData()))
	def destruct_target(A):
		B=A.cb_dest.currentData()
		if B is _A:return _A,0
		return int(B),int(A.cb_flag.currentData())
	def set_submesh_state(A,existe,etiqueta=''):B=existe;A.btn_del_sub.setEnabled(bool(B));A.btn_load_sub.setEnabled(bool(B));A._objetivo=etiqueta;A._sync_mode()
	def _emit_del_sub(A):
		B=A.cb_dest.currentData()
		if B is not _A:A.destruct_clear_requested.emit(int(B),int(A.cb_flag.currentData()))
	def _on_target(A,i):
		if A.edit_mode:A.tabsel.blockSignals(_C);A.tabsel.setCurrentIndex(A.target);A.tabsel.blockSignals(_B);return
		A._brush_sets[A.target]=A.brushes;A.target=i;A.brushes=A._brush_sets[i];A.selected=-1;A._refresh_list();A.dest_box.setVisible(i==1);A.info.setVisible(i==0);A.destruct_target_changed.emit();A.btn_clear.setVisible(i==0);A.flat.setVisible(i==0);A.compensate.setVisible(i==0);A.height.setEnabled(i==0);A.btn_bake.setText(_tr(_T)if i==0 else _tr('Aplicar al destructible'));A.brushes_changed.emit();A._touch()
	def apuntar_destructible(A,ex_i,flag):
		A.tabsel.setCurrentIndex(1)
		for B in range(A.cb_dest.count()):
			if A.cb_dest.itemData(B)==ex_i:A.cb_dest.setCurrentIndex(B);break
		A.cb_flag.setCurrentIndex(1 if flag else 0);A.destruct_target_changed.emit()
	def set_destructibles(A,items):
		B=items;C=A.cb_dest.currentData();A.cb_dest.blockSignals(_C);A.cb_dest.clear()
		for D in B:A.cb_dest.addItem(f"Destructible {D.index}",D.index)
		if C is not _A and 0<=C<len(B):A.cb_dest.setCurrentIndex(C)
		A.cb_dest.blockSignals(_B);A.tabsel.setTabEnabled(1,bool(B))
		if not B and A.target==1:A.tabsel.setCurrentIndex(0)
