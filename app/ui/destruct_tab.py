_Q='quitar'
_P='duracion'
_O='Devuelve esa parte al escenario: deja de pertenecer al destructible'
_N='Quitar parte'
_M='despues'
_L='Sin selección'
_K='paquetes'
_J='fragmentos'
_I='volumen'
_H='crear'
_G='base'
_F='pos'
_E='sombra'
_D='dest'
_C=False
_B=True
_A=None
from PyQt5.QtCore import Qt,pyqtSignal
from PyQt5.QtGui import QCursor
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QGridLayout,QLabel,QFrame,QListWidget,QListWidgetItem,QPushButton,QToolButton,QCheckBox,QComboBox,QSpinBox,QDoubleSpinBox,QSplitter,QSizePolicy,QScrollArea
from.theme import DIM,GOLD
from.clock import Clock
from..core.idioma import t as _tr
PREVIO=.35
PAPELES={_I:'antes de romperse',_G:'después de romperse',_E:_E}
def _titulo(texto):A=QLabel(texto);A.setObjectName('h2');return A
def _dato(texto):A=QLabel(texto);A.setStyleSheet(f"color: {DIM};");A.setWordWrap(_B);return A
class Seccion(QWidget):
	hover=pyqtSignal(str,bool)
	def __init__(A,titulo,abierta=_C,clave='',parent=_A):super().__init__(parent);A.clave=clave;A.setAttribute(Qt.WA_Hover,_B);B=QVBoxLayout(A);B.setContentsMargins(0,0,0,0);B.setSpacing(4);A.boton=QToolButton();A.boton.setText(titulo);A.boton.setCheckable(_B);A.boton.setChecked(abierta);A.boton.setAutoRaise(_B);A.boton.setToolButtonStyle(Qt.ToolButtonTextBesideIcon);A.boton.setArrowType(Qt.DownArrow if abierta else Qt.RightArrow);A.boton.toggled.connect(A._toggle);B.addWidget(A.boton);A.cuerpo=QWidget();A.caja=QVBoxLayout(A.cuerpo);A.caja.setContentsMargins(6,0,0,0);A.caja.setSpacing(4);A.cuerpo.setVisible(abierta);B.addWidget(A.cuerpo)
	def _toggle(A,on):A.boton.setArrowType(Qt.DownArrow if on else Qt.RightArrow);A.cuerpo.setVisible(on)
	def add(A,widget):A.caja.addWidget(widget)
	def addLayout(A,lay):A.caja.addLayout(lay)
	def _dentro(A):return A.rect().contains(A.mapFromGlobal(QCursor.pos()))
	def enterEvent(A,ev):
		if A.clave and A.cuerpo.isVisible():A.hover.emit(A.clave,_B)
		super().enterEvent(ev)
	def leaveEvent(A,ev):
		if A.clave and not A._dentro():A.hover.emit(A.clave,_C)
		super().leaveEvent(ev)
class DestructTab(QWidget):
	view_changed=pyqtSignal();hover_changed=pyqtSignal(str);layers_changed=pyqtSignal();focus_requested=pyqtSignal();export_requested=pyqtSignal();import_requested=pyqtSignal();select_requested=pyqtSignal(object);edited=pyqtSignal(str,object)
	def __init__(A,parent=_A):
		d='Después de romperse';c='Antes de romperse';R='panel';super().__init__(parent);A.items=[];A.scene=_A;A.editable=_B;A._cargando=_C;A._estado_actual=-1;A._hover='';S=QHBoxLayout(A);S.setContentsMargins(0,8,0,0);S.setSpacing(8);A.split=QSplitter(Qt.Horizontal);K=QFrame();K.setObjectName(R);F=QVBoxLayout(K);F.setContentsMargins(10,10,10,10);F.setSpacing(6);F.addWidget(_titulo(_tr('Objetos destructibles')));C=QHBoxLayout();C.setSpacing(4);A.btn_export=QPushButton(_tr('Exportar'));A.btn_export.setToolTip(_tr('Guarda este destructible completo en un archivo para llevarlo a otro mapa'));A.btn_export.clicked.connect(A.export_requested.emit);C.addWidget(A.btn_export);A.btn_import=QPushButton(_tr('Importar'));A.btn_import.setToolTip(_tr('Trae un destructible guardado con su geometría, texturas, fragmentos y colisión'));A.btn_import.clicked.connect(A.import_requested.emit);C.addWidget(A.btn_import);F.addLayout(C);A.list=QListWidget();A.list.currentRowChanged.connect(A._on_row);F.addWidget(A.list,1);A.btn_focus=QPushButton(_tr('Enfocar'));A.btn_focus.clicked.connect(A.focus_requested.emit);F.addWidget(A.btn_focus);K.setMinimumWidth(190);A.split.addWidget(K);T=QFrame();T.setObjectName(R);G=QVBoxLayout(T);G.setContentsMargins(6,6,6,6);G.setSpacing(6);A.view_home=G;A.lbl_fase=QLabel('');A.lbl_fase.setStyleSheet(f"color: {GOLD}; font-weight: bold;");G.addWidget(A.lbl_fase);Y=QLabel(_tr('Mantén el tabulador para ver el escenario con todo destruido'));Y.setStyleSheet(f"color: {DIM};");G.addWidget(Y);A.clock=Clock();A.clock.combo.setCurrentIndex(3);A.clock.time_changed.connect(lambda _t:A.view_changed.emit());A.clock.playing_changed.connect(lambda _p:A.view_changed.emit());G.addWidget(A.clock);A.split.addWidget(T);L=QFrame();L.setObjectName(R);Z=QVBoxLayout(L);Z.setContentsMargins(0,0,0,0);H=QScrollArea();H.setWidgetResizable(_B);H.setFrameShape(QFrame.NoFrame);H.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);a=QWidget();B=QVBoxLayout(a);B.setContentsMargins(10,10,10,10);B.setSpacing(6);H.setWidget(a);Z.addWidget(H);M=QFrame();M.setObjectName(R);I=QVBoxLayout(M);I.setContentsMargins(8,8,8,8);I.setSpacing(4);I.addWidget(_titulo(_tr('Crear destructible')));N=QHBoxLayout();N.setSpacing(4);U=QLabel(_tr('Cantidad de fragmentos'));U.setStyleSheet(f"color: {DIM};");U.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);N.addWidget(U,1);A.sp_trozos=QSpinBox();A.sp_trozos.setRange(0,64);A.sp_trozos.setValue(4);A.sp_trozos.setToolTip(_tr('En cuántos pedazos se rompe (0 para ninguno)'));N.addWidget(A.sp_trozos);I.addLayout(N);A.btn_crear=QPushButton(_tr('Crear con la selección'));A.btn_crear.setObjectName('primary');A.btn_crear.setToolTip(_tr('Convierte las partes seleccionadas en un destructible nuevo, con su colisión y sus fragmentos generados solos'));A.btn_crear.clicked.connect(lambda:A._emit(_H,A.sp_trozos.value()));I.addWidget(A.btn_crear);A.caja_crear=M;B.addWidget(M);A.lbl_head=_titulo(_tr(_L));B.addWidget(A.lbl_head);A.sec_antes=Seccion(_tr(c),clave='antes');A.lista_antes=QListWidget();A.lista_antes.setMaximumHeight(76);A.lista_antes.currentRowChanged.connect(lambda _r:A._on_state(A.lista_antes));A.sec_antes.add(A.lista_antes);A.cb_parte_antes=A._combo_partes();A.sec_antes.add(A.cb_parte_antes);A.btn_anadir_antes,A.btn_quitar_antes=A._acciones(A.sec_antes,A.lista_antes,A.cb_parte_antes);A.btn_mover_despues=QPushButton(_tr('Pasar a después de romperse'));A.btn_mover_despues.setToolTip(_tr('Lo que elijas dejará de verse con el objeto entero y pasará a verse solo tras la rotura'));A.btn_mover_despues.clicked.connect(lambda:A._emit_mover(A.lista_antes,_G));A.sec_antes.add(A.btn_mover_despues);B.addWidget(A.sec_antes);A.sec_despues=Seccion(_tr(d),clave=_M);A.lista_despues=QListWidget();A.lista_despues.setMaximumHeight(76);A.lista_despues.currentRowChanged.connect(lambda _r:A._on_state(A.lista_despues));A.sec_despues.add(A.lista_despues);A.lbl_sin_resto=_dato(_tr('Este objeto desaparece por completo al romperse'));A.sec_despues.add(A.lbl_sin_resto);A.cb_parte_despues=A._combo_partes();A.sec_despues.add(A.cb_parte_despues);A.btn_anadir_despues,A.btn_quitar_despues=A._acciones(A.sec_despues,A.lista_despues,A.cb_parte_despues);A.btn_mover_antes=QPushButton(_tr('Pasar a antes de romperse'));A.btn_mover_antes.setToolTip(_tr('Lo que elijas volverá a verse con el objeto entero'));A.btn_mover_antes.clicked.connect(lambda:A._emit_mover(A.lista_despues,_I));A.sec_despues.add(A.btn_mover_antes);B.addWidget(A.sec_despues);A.sec_frags=Seccion(_tr('Fragmentos que caen'),clave=_J);A.frags=QListWidget();A.frags.currentRowChanged.connect(A._on_frag);A.frags.setMaximumHeight(96);A.sec_frags.add(A.frags);A.cb_parte_frag=A._combo_partes();A.sec_frags.add(A.cb_parte_frag);A.btn_quitar_frag=QPushButton(_tr(_N));A.btn_quitar_frag.setToolTip(_tr(_O));A.btn_quitar_frag.clicked.connect(lambda:A._emit_quitar(A.cb_parte_frag));A.sec_frags.add(A.btn_quitar_frag);D=QGridLayout();D.setSpacing(4);D.addWidget(_dato(_tr('Dónde cae')),0,0);A.sp_fx=A._spin_float();A.sp_fy=A._spin_float();A.sp_fz=A._spin_float();D.addWidget(A.sp_fx,0,1);D.addWidget(A.sp_fy,0,2);D.addWidget(A.sp_fz,0,3)
		for V in(A.sp_fx,A.sp_fy,A.sp_fz):V.editingFinished.connect(A._emit_fragment)
		D.addWidget(_dato(_tr('Tarda')),1,0);A.sp_fdur=A._spin_int(lambda v:A._emit_fragment());D.addWidget(A.sp_fdur,1,1,1,3);D.addWidget(_dato(_tr('Duración')),2,0);A.sp_dur=A._spin_int(lambda v:A._emit(_P,v));D.addWidget(A.sp_dur,2,1,1,3);A.sec_frags.addLayout(D);B.addWidget(A.sec_frags);A.sec_disparo=Seccion(_tr('Disparador'));E=QGridLayout();E.setSpacing(4);E.addWidget(_dato(_tr('Posición')),0,0);A.sp_tx=A._spin_float();A.sp_ty=A._spin_float();A.sp_tz=A._spin_float();E.addWidget(A.sp_tx,0,1);E.addWidget(A.sp_ty,0,2);E.addWidget(A.sp_tz,0,3);E.addWidget(_dato(_tr('Radio')),1,0);A.sp_tr=A._spin_float(.0,4e3);E.addWidget(A.sp_tr,1,1)
		for V in(A.sp_tx,A.sp_ty,A.sp_tz,A.sp_tr):V.editingFinished.connect(A._emit_trigger)
		A.sec_disparo.addLayout(E);B.addWidget(A.sec_disparo);A.sec_col=Seccion(_tr('Colisiones'));A.lbl_col={};A.btn_col_edit={};A.btn_col_quitar={}
		for(J,W)in((0,_tr(c)),(1,_tr(d))):C=QLabel(W);C.setStyleSheet(f"color: {GOLD}; font-size: 11px; font-weight: 600; margin-top: 4px;");A.sec_col.add(C);b=_dato('');A.lbl_col[J]=b;A.sec_col.add(b);O=QHBoxLayout();O.setSpacing(4);P=QPushButton(_tr('Editar'));P.setToolTip(_tr('Abre esta colisión en la pestaña Colisión para retocarla'));P.clicked.connect(lambda _c=_C,f=J:A._emit_colision('editar',f));Q=QPushButton(_tr('Quitar'));Q.setObjectName('ghost');Q.clicked.connect(lambda _c=_C,f=J:A._emit_colision(_Q,f));O.addWidget(P);O.addWidget(Q);A.btn_col_edit[J]=P;A.btn_col_quitar[J]=Q;A.sec_col.addLayout(O)
		B.addWidget(A.sec_col);A.lbl_aviso=_dato('');B.addWidget(A.lbl_aviso);A.sec_vista=Seccion(_tr('Vista'),abierta=_B);A.chk_fis=QCheckBox(_tr('Simular caída'));A.chk_fis.setChecked(_B);A.chk_fis.stateChanged.connect(lambda _s:A.view_changed.emit());A.chk_solo=QCheckBox(_tr('Ocultar el resto'));A.chk_solo.stateChanged.connect(lambda _s:A.view_changed.emit());A.chk_trg=QCheckBox(_tr('Disparadores'));A.chk_trg.setChecked(_B);A.chk_trg.setToolTip(_tr('Marca la zona que hay que golpear para romper cada objeto'));A.chk_trg.stateChanged.connect(lambda _s:A.layers_changed.emit());A.chk_coll=QCheckBox(_tr('Colisión'));A.chk_lim=QCheckBox(_tr('Límites'));A.chk_grid=QCheckBox(_tr('Rejilla'))
		for X in(A.chk_coll,A.chk_lim,A.chk_grid):X.stateChanged.connect(lambda _s:A.layers_changed.emit())
		for(W,e)in((_tr('Reproducción'),(A.chk_fis,A.chk_solo)),(_tr('Ayudas'),(A.chk_trg,A.chk_coll,A.chk_lim,A.chk_grid))):
			C=QLabel(W);C.setStyleSheet(f"color: {GOLD}; font-size: 11px; font-weight: 600; margin-top: 4px;");A.sec_vista.add(C)
			for X in e:A.sec_vista.add(X)
		B.addWidget(A.sec_vista);B.addStretch(1)
		for f in(A.sec_antes,A.sec_despues,A.sec_frags):f.hover.connect(A._on_hover)
		L.setMinimumWidth(275);A.split.addWidget(L);A.split.setStretchFactor(0,0);A.split.setStretchFactor(1,1);A.split.setStretchFactor(2,0);A.split.setSizes([200,900,290]);S.addWidget(A.split)
	def _combo_partes(B):A=QComboBox();A.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.setMinimumContentsLength(1);return A
	def _acciones(C,seccion,lista,combo):A=QHBoxLayout();A.setSpacing(4);anadir=QPushButton(_tr('Añadir selección'));anadir.setToolTip(_tr('Mete en la malla elegida las partes seleccionadas en la pestaña Mapa'));anadir.clicked.connect(lambda:C._emit_anadir(lista));A.addWidget(anadir);B=QPushButton(_tr(_N));B.setToolTip(_tr(_O));B.clicked.connect(lambda:C._emit_quitar(combo));A.addWidget(B);seccion.addLayout(A);return anadir,B
	def _spin_int(B,cb):A=QSpinBox();A.setRange(0,99999);A.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.editingFinished.connect(lambda:cb(A.value()));return A
	def _spin_float(B,lo=-99999.,hi=99999.):A=QDoubleSpinBox();A.setRange(lo,hi);A.setDecimals(1);A.setSingleStep(1.);A.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);return A
	def _bloquear(A,on):
		for B in(A.sp_dur,A.sp_tx,A.sp_ty,A.sp_tz,A.sp_tr,A.sp_fx,A.sp_fy,A.sp_fz,A.sp_fdur,A.cb_parte_antes,A.cb_parte_despues,A.cb_parte_frag):B.blockSignals(on)
	def take_view(B,widget):A=widget;B.view_home.insertWidget(0,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def take_docbar(A,widget):A.view_home.insertWidget(0,widget)
	def load(A,items,scene,fila=_A,frag=_A):
		B=fila;A.items=items or[];A.scene=scene;A.list.blockSignals(_B);A.list.clear()
		for C in A.items:A.list.addItem(f"Destructible {C.index}")
		A.list.blockSignals(_C)
		if A.items:
			A.list.setCurrentRow(B if B is not _A and 0<=B<len(A.items)else 0)
			if frag is not _A and 0<=frag<A.frags.count():A.frags.setCurrentRow(frag)
		else:A._on_row(-1)
		A.set_actions(bool(A.items),A.editable)
	def current(A):B=A.list.currentRow();return A.items[B]if 0<=B<len(A.items)else _A
	def current_state(B):
		A=B.current()
		if A is _A:return
		C=B._estado_actual;return A.states[C]if 0<=C<len(A.states)else _A
	def current_fragment(B):
		A=B.current()
		if A is _A:return
		C=B.frags.currentRow();return A.fragments[C]if 0<=C<len(A.fragments)else _A
	def _on_hover(A,clave,dentro):
		B=clave if dentro else''
		if B==A._hover:return
		A._hover=B;A.hover_changed.emit(B)
	def hover_zone(A):return A._hover
	def claves_zona(A,zona):
		B=A.current()
		if B is _A:return[]
		if zona==_J:D=A.current_fragment();piezas=[D]if D is not _A else B.fragments;return[B for A in piezas for B in A.keys]
		C=A.lista_despues if zona==_M else A.lista_antes;E=C.currentItem();G=[E]if E is not _A else[C.item(A)for A in range(C.count())];claves=[]
		for H in G:
			F=int(H.data(Qt.UserRole))
			if 0<=F<len(B.states):claves.extend(B.states[F].keys)
		return claves
	def _nombre_parte(A,k):B=getattr(A.scene,'part_names',_A)or{};return B.get(k,_tr('grupo {0:02d} · parte {1}').format(*k))
	def _con_partes(A,d):return[A for A in d.states if A.keys]
	def playing(A):return A.clock.playing or A.clock.time>A.clock.lo
	def playback(A):
		B=A.current()
		if B is _A or not A.playing():return
		C=A.clock.time;claves=B.by_role(_I,_E)if C<.0 else B.by_role(_G,_E);return{'t':C,'claves':set(claves),_J:C>=.0,'fisica':A.chk_fis.isChecked(),'span':A.clock.hi}
	def sync_phase(A):
		C=A.current()
		if C is _A:A.lbl_fase.setText('');return
		if not A.playing():B=A.current_state();D=_tr(PAPELES.get(B.role,'vacío'))if B else _tr('sin selección');A.lbl_fase.setText(_tr('Viendo: {0}').format(D));return
		A.lbl_fase.setText(_tr('Entero')if A.clock.time<.0 else _tr('Roto'))
	def _on_state(A,lista):
		B=lista
		if A._cargando:return
		D=B.currentItem().data(Qt.UserRole)if B.currentItem()else _A
		if D is _A:return
		A._estado_actual=int(D);C=A.lista_despues if B is A.lista_antes else A.lista_antes;C.blockSignals(_B);C.setCurrentRow(-1);C.blockSignals(_C);A.fill_edit();A.view_changed.emit()
	def _on_frag(A,_row):A.fill_edit();A.view_changed.emit()
	def _lista_de(A,papel):return A.lista_despues if papel==_G else A.lista_antes
	def _emit_mover(A,lista,destino):
		B=A.current();C=lista.currentItem()
		if B is _A or C is _A:return
		origen=int(C.data(Qt.UserRole));A.edited.emit('mover',{_D:B,'origen':origen,'papel':destino})
	def _emit_colision(A,accion,flag):
		B=A.current()
		if B is _A:return
		A.edited.emit('colision',{_D:B,'accion':accion,'flag':flag})
	def _on_row(A,_row):
		B=A.current();A._cargando=_B;A.lista_antes.clear();A.lista_despues.clear();A.frags.clear();A._estado_actual=-1
		if B is _A:A.lbl_head.setText(_tr(_L));A.lbl_fase.setText('');A.lbl_sin_resto.setVisible(_C);A._cargando=_C;A.fill_edit();A.view_changed.emit();return
		A.lbl_head.setText(_tr('Destructible {0}').format(B.index))
		for(G,C)in enumerate(B.states):
			if not C.keys:continue
			H=_tr('parte')if len(C.keys)==1 else _tr('partes');D=A._lista_de(C.role);I=D.count()+1;J=_tr('Sombra')if C.role==_E else _tr('Malla {0}').format(I);E=QListWidgetItem('{0}   ·   {1} {2}'.format(J,len(C.keys),H));E.setData(Qt.UserRole,G);D.addItem(E)
		for F in B.fragments:A.frags.addItem(_tr('Fragmento {0}   ·   {1} partes').format(F.order+1,len(F.keys)))
		A.lbl_sin_resto.setVisible(A.lista_despues.count()==0);A.clock.stop();A.clock.set_range(-round(B.span*PREVIO),B.span);A._cargando=_C;D=A.lista_antes if A.lista_antes.count()else A.lista_despues
		if D.count():D.setCurrentRow(0)
		else:A.fill_edit();A.view_changed.emit()
	def fill_edit(A):
		B=A.current();A._cargando=_B;A._bloquear(_B)
		for F in(A.sp_dur,A.sec_antes,A.sec_despues,A.sec_frags,A.sec_disparo,A.sec_col):F.setEnabled(B is not _A)
		for K in(A.btn_anadir_antes,A.btn_anadir_despues):K.setEnabled(B is not _A and A.editable)
		A.btn_mover_despues.setEnabled(B is not _A and A.lista_antes.currentRow()>=0);A.btn_mover_antes.setEnabled(B is not _A and A.lista_despues.currentRow()>=0)
		if B is not _A:
			A.sp_dur.setValue(B.duration);I=B.trigger is not _A
			for F in(A.sp_tx,A.sp_ty,A.sp_tz,A.sp_tr):F.setEnabled(I)
			if I:A.sp_tx.setValue(B.trigger[_F][0]);A.sp_ty.setValue(B.trigger[_F][1]);A.sp_tz.setValue(B.trigger[_F][2]);A.sp_tr.setValue(B.trigger['radius'])
			O=A.current_state()
			for(L,H,M)in((A.lista_antes,A.cb_parte_antes,A.btn_quitar_antes),(A.lista_despues,A.cb_parte_despues,A.btn_quitar_despues)):
				J=L.currentItem();E=B.states[int(J.data(Qt.UserRole))]if J else _A;H.clear()
				for G in E.keys if E else[]:H.addItem(A._nombre_parte(G),G)
				H.setEnabled(bool(E and E.keys));M.setEnabled(bool(E and E.keys)and A.editable)
			C=A.current_fragment();A.cb_parte_frag.clear()
			for G in C.keys if C else[]:A.cb_parte_frag.addItem(A._nombre_parte(G),G)
			A.cb_parte_frag.setEnabled(bool(C and C.keys));A.btn_quitar_frag.setEnabled(bool(C and C.keys)and A.editable)
			for F in(A.sp_fx,A.sp_fy,A.sp_fz,A.sp_fdur):F.setEnabled(C is not _A and C.rel is not _A)
			if C is not _A:A.sp_fx.setValue(C.pos[0]);A.sp_fy.setValue(C.pos[1]);A.sp_fz.setValue(C.pos[2]);A.sp_fdur.setValue(C.duration)
			for D in(0,1):piezas=[A for A in B.submeshes if A.flag==D];N=sum(A.faces for A in piezas);A.lbl_col[D].setText(_tr('{0} caras').format(N)if piezas else _tr('sin colisión propia'));A.btn_col_quitar[D].setEnabled(bool(piezas)and A.editable);A.btn_col_edit[D].setEnabled(A.editable)
		else:
			for D in(0,1):A.lbl_col[D].setText('');A.btn_col_quitar[D].setEnabled(_C);A.btn_col_edit[D].setEnabled(_C)
		A._bloquear(_C);A._cargando=_C
	def set_warnings(B,fallos):A=fallos;B.lbl_aviso.setText('   ·   '.join(A[:2])if A else'')
	def set_capacidades(A,crear=_B,borrar=_B,paquetes=_B):C=crear;B=paquetes;A._cap={_H:C,'borrar':borrar,_K:B};A.caja_crear.setVisible(C);A._puede_borrar=borrar;A.btn_export.setVisible(B);A.btn_import.setVisible(B)
	def set_read_only(A,on):A.editable=not on;A.set_actions(bool(A.items),A.editable)
	def set_actions(A,hay,editable=_B):B=editable;C=getattr(A,'_cap',{});A.btn_focus.setEnabled(bool(hay));A.btn_export.setEnabled(bool(hay)and B and C.get(_K,_B));A.btn_import.setEnabled(B and C.get(_K,_B))
	def set_selection(A,n):A.caja_crear.setEnabled(bool(n)and getattr(A,'_cap',{}).get(_H,_B));A.btn_crear.setToolTip(_tr('Convierte las partes seleccionadas en un destructible nuevo, con su colisión y sus trozos generados solos')if n else _tr('Selecciona antes las partes del objeto en la pestaña Mapa'))
	def _emit(A,tipo,valor):
		E='valor';D=valor;B=tipo
		if A._cargando:return
		C=A.current()
		if B==_H:A.edited.emit(B,{_D:C,E:D});return
		if C is not _A:A.edited.emit(B,{_D:C,E:D})
	def _emit_trigger(A):
		if A._cargando:return
		B=A.current()
		if B is _A or B.trigger is _A:return
		A.edited.emit('disparador',{_D:B,_F:(A.sp_tx.value(),A.sp_ty.value(),A.sp_tz.value()),'radio':A.sp_tr.value()})
	def _emit_fragment(A):
		if A._cargando:return
		C=A.current();B=A.current_fragment()
		if C is _A or B is _A or B.rel is _A:return
		A.edited.emit('fragmento',{_D:C,'frag':B,_F:(A.sp_fx.value(),A.sp_fy.value(),A.sp_fz.value()),_P:A.sp_fdur.value()})
	def _emit_anadir(A,lista):
		C=A.current();B=lista.currentItem()
		if C is _A or B is _A:return
		A._emit('anadir',int(B.data(Qt.UserRole)))
	def _emit_quitar(A,combo):
		B=A.current();C=combo.currentData()
		if B is _A or C is _A:return
		A.edited.emit(_Q,{_D:B,'clave':C})
