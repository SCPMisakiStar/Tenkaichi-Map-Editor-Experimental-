_R='borrar'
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
	def __init__(self,titulo,abierta=_C,clave='',parent=_A):super().__init__(parent);self.clave=clave;self.setAttribute(Qt.WA_Hover,_B);A=QVBoxLayout(self);A.setContentsMargins(0,0,0,0);A.setSpacing(4);self.boton=QToolButton();self.boton.setText(titulo);self.boton.setCheckable(_B);self.boton.setChecked(abierta);self.boton.setAutoRaise(_B);self.boton.setToolButtonStyle(Qt.ToolButtonTextBesideIcon);self.boton.setArrowType(Qt.DownArrow if abierta else Qt.RightArrow);self.boton.toggled.connect(self._toggle);A.addWidget(self.boton);self.cuerpo=QWidget();self.caja=QVBoxLayout(self.cuerpo);self.caja.setContentsMargins(6,0,0,0);self.caja.setSpacing(4);self.cuerpo.setVisible(abierta);A.addWidget(self.cuerpo)
	def _toggle(self,on):self.boton.setArrowType(Qt.DownArrow if on else Qt.RightArrow);self.cuerpo.setVisible(on)
	def add(self,widget):self.caja.addWidget(widget)
	def addLayout(self,lay):self.caja.addLayout(lay)
	def _dentro(self):return self.rect().contains(self.mapFromGlobal(QCursor.pos()))
	def enterEvent(self,ev):
		if self.clave and self.cuerpo.isVisible():self.hover.emit(self.clave,_B)
		super().enterEvent(ev)
	def leaveEvent(self,ev):
		if self.clave and not self._dentro():self.hover.emit(self.clave,_C)
		super().leaveEvent(ev)
class DestructTab(QWidget):
	view_changed=pyqtSignal();hover_changed=pyqtSignal(str);layers_changed=pyqtSignal();focus_requested=pyqtSignal();export_requested=pyqtSignal();import_requested=pyqtSignal();select_requested=pyqtSignal(object);clear_all_requested=pyqtSignal();edited=pyqtSignal(str,object)
	def __init__(self,parent=_A):
		b='Después de romperse';a='Antes de romperse';Q='panel';super().__init__(parent);self.items=[];self.scene=_A;self.editable=_B;self._cargando=_C;self._estado_actual=-1;self._hover='';R=QHBoxLayout(self);R.setContentsMargins(0,8,0,0);R.setSpacing(8);self.split=QSplitter(Qt.Horizontal);J=QFrame();J.setObjectName(Q);E=QVBoxLayout(J);E.setContentsMargins(10,10,10,10);E.setSpacing(6);E.addWidget(_titulo(_tr('Objetos destructibles')));B=QHBoxLayout();B.setSpacing(4);self.btn_export=QPushButton(_tr('Exportar'));self.btn_export.setToolTip(_tr('Guarda este destructible completo en un archivo para llevarlo a otro mapa'));self.btn_export.clicked.connect(self.export_requested.emit);B.addWidget(self.btn_export);self.btn_import=QPushButton(_tr('Importar'));self.btn_import.setToolTip(_tr('Trae un destructible guardado con su geometría, texturas, fragmentos y colisión'));self.btn_import.clicked.connect(self.import_requested.emit);B.addWidget(self.btn_import);E.addLayout(B);self.list=QListWidget();self.list.currentRowChanged.connect(self._on_row);E.addWidget(self.list,1);self.btn_focus=QPushButton(_tr('Enfocar'));self.btn_focus.clicked.connect(self.focus_requested.emit);E.addWidget(self.btn_focus);self.btn_borrar_todos=QPushButton(_tr('Eliminar todos'));self.btn_borrar_todos.setToolTip(_tr('Elimina todos los destructibles del mapa'));self.btn_borrar_todos.clicked.connect(self.clear_all_requested.emit);E.addWidget(self.btn_borrar_todos);J.setMinimumWidth(190);self.split.addWidget(J);S=QFrame();S.setObjectName(Q);F=QVBoxLayout(S);F.setContentsMargins(6,6,6,6);F.setSpacing(6);self.view_home=F;self.lbl_fase=QLabel('');self.lbl_fase.setStyleSheet(f"color: {GOLD}; font-weight: bold;");F.addWidget(self.lbl_fase);W=QLabel(_tr('Mantén el tabulador para ver el escenario con todo destruido'));W.setStyleSheet(f"color: {DIM};");F.addWidget(W);self.clock=Clock();self.clock.combo.setCurrentIndex(3);self.clock.time_changed.connect(lambda _t:self.view_changed.emit());self.clock.playing_changed.connect(lambda _p:self.view_changed.emit());F.addWidget(self.clock);self.split.addWidget(S);K=QFrame();K.setObjectName(Q);X=QVBoxLayout(K);X.setContentsMargins(0,0,0,0);G=QScrollArea();G.setWidgetResizable(_B);G.setFrameShape(QFrame.NoFrame);G.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);Y=QWidget();A=QVBoxLayout(Y);A.setContentsMargins(10,10,10,10);A.setSpacing(6);G.setWidget(Y);X.addWidget(G);L=QFrame();L.setObjectName(Q);H=QVBoxLayout(L);H.setContentsMargins(8,8,8,8);H.setSpacing(4);H.addWidget(_titulo(_tr('Crear destructible')));M=QHBoxLayout();M.setSpacing(4);T=QLabel(_tr('Cantidad de fragmentos'));T.setStyleSheet(f"color: {DIM};");T.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);M.addWidget(T,1);self.sp_trozos=QSpinBox();self.sp_trozos.setRange(0,64);self.sp_trozos.setValue(4);self.sp_trozos.setToolTip(_tr('En cuántos pedazos se rompe (0 para ninguno)'));M.addWidget(self.sp_trozos);H.addLayout(M);self.btn_crear=QPushButton(_tr('Crear con la selección'));self.btn_crear.setObjectName('primary');self.btn_crear.setToolTip(_tr('Convierte las partes seleccionadas en un destructible nuevo, con su colisión y sus fragmentos generados solos'));self.btn_crear.clicked.connect(lambda:self._emit(_H,self.sp_trozos.value()));H.addWidget(self.btn_crear);self.caja_crear=L;A.addWidget(L);self.lbl_head=_titulo(_tr(_L));A.addWidget(self.lbl_head);self.sec_antes=Seccion(_tr(a),clave='antes');self.lista_antes=QListWidget();self.lista_antes.setMaximumHeight(76);self.lista_antes.currentRowChanged.connect(lambda _r:self._on_state(self.lista_antes));self.sec_antes.add(self.lista_antes);self.cb_parte_antes=self._combo_partes();self.sec_antes.add(self.cb_parte_antes);self.btn_anadir_antes,self.btn_quitar_antes=self._acciones(self.sec_antes,self.lista_antes,self.cb_parte_antes);self.btn_mover_despues=QPushButton(_tr('Pasar a después de romperse'));self.btn_mover_despues.setToolTip(_tr('Lo que elijas dejará de verse con el objeto entero y pasará a verse solo tras la rotura'));self.btn_mover_despues.clicked.connect(lambda:self._emit_mover(self.lista_antes,_G));self.sec_antes.add(self.btn_mover_despues);A.addWidget(self.sec_antes);self.sec_despues=Seccion(_tr(b),clave=_M);self.lista_despues=QListWidget();self.lista_despues.setMaximumHeight(76);self.lista_despues.currentRowChanged.connect(lambda _r:self._on_state(self.lista_despues));self.sec_despues.add(self.lista_despues);self.lbl_sin_resto=_dato(_tr('Este objeto desaparece por completo al romperse'));self.sec_despues.add(self.lbl_sin_resto);self.cb_parte_despues=self._combo_partes();self.sec_despues.add(self.cb_parte_despues);self.btn_anadir_despues,self.btn_quitar_despues=self._acciones(self.sec_despues,self.lista_despues,self.cb_parte_despues);self.btn_mover_antes=QPushButton(_tr('Pasar a antes de romperse'));self.btn_mover_antes.setToolTip(_tr('Lo que elijas volverá a verse con el objeto entero'));self.btn_mover_antes.clicked.connect(lambda:self._emit_mover(self.lista_despues,_I));self.sec_despues.add(self.btn_mover_antes);A.addWidget(self.sec_despues);self.sec_frags=Seccion(_tr('Fragmentos que caen'),clave=_J);self.frags=QListWidget();self.frags.currentRowChanged.connect(self._on_frag);self.frags.setMaximumHeight(96);self.sec_frags.add(self.frags);self.cb_parte_frag=self._combo_partes();self.sec_frags.add(self.cb_parte_frag);self.btn_quitar_frag=QPushButton(_tr(_N));self.btn_quitar_frag.setToolTip(_tr(_O));self.btn_quitar_frag.clicked.connect(lambda:self._emit_quitar(self.cb_parte_frag));self.sec_frags.add(self.btn_quitar_frag);C=QGridLayout();C.setSpacing(4);C.addWidget(_dato(_tr('Dónde cae')),0,0);self.sp_fx=self._spin_float();self.sp_fy=self._spin_float();self.sp_fz=self._spin_float();C.addWidget(self.sp_fx,0,1);C.addWidget(self.sp_fy,0,2);C.addWidget(self.sp_fz,0,3)
		for w in(self.sp_fx,self.sp_fy,self.sp_fz):w.editingFinished.connect(self._emit_fragment)
		C.addWidget(_dato(_tr('Tarda')),1,0);self.sp_fdur=self._spin_int(lambda v:self._emit_fragment());C.addWidget(self.sp_fdur,1,1,1,3);C.addWidget(_dato(_tr('Duración')),2,0);self.sp_dur=self._spin_int(lambda v:self._emit(_P,v));C.addWidget(self.sp_dur,2,1,1,3);self.sec_frags.addLayout(C);A.addWidget(self.sec_frags);self.sec_disparo=Seccion(_tr('Disparador'));D=QGridLayout();D.setSpacing(4);D.addWidget(_dato(_tr('Posición')),0,0);self.sp_tx=self._spin_float();self.sp_ty=self._spin_float();self.sp_tz=self._spin_float();D.addWidget(self.sp_tx,0,1);D.addWidget(self.sp_ty,0,2);D.addWidget(self.sp_tz,0,3);D.addWidget(_dato(_tr('Radio')),1,0);self.sp_tr=self._spin_float(.0,4e3);D.addWidget(self.sp_tr,1,1)
		for w in(self.sp_tx,self.sp_ty,self.sp_tz,self.sp_tr):w.editingFinished.connect(self._emit_trigger)
		self.sec_disparo.addLayout(D);A.addWidget(self.sec_disparo);self.sec_col=Seccion(_tr('Colisiones'));self.lbl_col={};self.btn_col_edit={};self.btn_col_quitar={}
		for(I,U)in((0,_tr(a)),(1,_tr(b))):B=QLabel(U);B.setStyleSheet(f"color: {GOLD}; font-size: 11px; font-weight: 600; margin-top: 4px;");self.sec_col.add(B);Z=_dato('');self.lbl_col[I]=Z;self.sec_col.add(Z);N=QHBoxLayout();N.setSpacing(4);O=QPushButton(_tr('Editar'));O.setToolTip(_tr('Abre esta colisión en la pestaña Colisión para retocarla'));O.clicked.connect(lambda _c=_C,f=I:self._emit_colision('editar',f));P=QPushButton(_tr('Quitar'));P.setObjectName('ghost');P.clicked.connect(lambda _c=_C,f=I:self._emit_colision(_Q,f));N.addWidget(O);N.addWidget(P);self.btn_col_edit[I]=O;self.btn_col_quitar[I]=P;self.sec_col.addLayout(N)
		A.addWidget(self.sec_col);self.lbl_aviso=_dato('');A.addWidget(self.lbl_aviso);self.sec_vista=Seccion(_tr('Vista'),abierta=_B);self.chk_fis=QCheckBox(_tr('Simular caída'));self.chk_fis.setChecked(_B);self.chk_fis.stateChanged.connect(lambda _s:self.view_changed.emit());self.chk_solo=QCheckBox(_tr('Ocultar el resto'));self.chk_solo.stateChanged.connect(lambda _s:self.view_changed.emit());self.chk_trg=QCheckBox(_tr('Disparadores'));self.chk_trg.setChecked(_B);self.chk_trg.setToolTip(_tr('Marca la zona que hay que golpear para romper cada objeto'));self.chk_trg.stateChanged.connect(lambda _s:self.layers_changed.emit());self.chk_coll=QCheckBox(_tr('Colisión'));self.chk_lim=QCheckBox(_tr('Límites'));self.chk_grid=QCheckBox(_tr('Rejilla'))
		for V in(self.chk_coll,self.chk_lim,self.chk_grid):V.stateChanged.connect(lambda _s:self.layers_changed.emit())
		for(U,c)in((_tr('Reproducción'),(self.chk_fis,self.chk_solo)),(_tr('Ayudas'),(self.chk_trg,self.chk_coll,self.chk_lim,self.chk_grid))):
			B=QLabel(U);B.setStyleSheet(f"color: {GOLD}; font-size: 11px; font-weight: 600; margin-top: 4px;");self.sec_vista.add(B)
			for V in c:self.sec_vista.add(V)
		A.addWidget(self.sec_vista);A.addStretch(1)
		for d in(self.sec_antes,self.sec_despues,self.sec_frags):d.hover.connect(self._on_hover)
		K.setMinimumWidth(275);self.split.addWidget(K);self.split.setStretchFactor(0,0);self.split.setStretchFactor(1,1);self.split.setStretchFactor(2,0);self.split.setSizes([200,900,290]);R.addWidget(self.split)
	def _combo_partes(self):A=QComboBox();A.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon);A.setMinimumContentsLength(1);return A
	def _acciones(self,seccion,lista,combo):A=QHBoxLayout();A.setSpacing(4);anadir=QPushButton(_tr('Añadir selección'));anadir.setToolTip(_tr('Mete en la malla elegida las partes seleccionadas en la pestaña Mapa'));anadir.clicked.connect(lambda:self._emit_anadir(lista));A.addWidget(anadir);B=QPushButton(_tr(_N));B.setToolTip(_tr(_O));B.clicked.connect(lambda:self._emit_quitar(combo));A.addWidget(B);seccion.addLayout(A);return anadir,B
	def _spin_int(self,cb):A=QSpinBox();A.setRange(0,99999);A.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);A.editingFinished.connect(lambda:cb(A.value()));return A
	def _spin_float(self,lo=-99999.,hi=99999.):A=QDoubleSpinBox();A.setRange(lo,hi);A.setDecimals(1);A.setSingleStep(1.);A.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Fixed);return A
	def _bloquear(self,on):
		for w in(self.sp_dur,self.sp_tx,self.sp_ty,self.sp_tz,self.sp_tr,self.sp_fx,self.sp_fy,self.sp_fz,self.sp_fdur,self.cb_parte_antes,self.cb_parte_despues,self.cb_parte_frag):w.blockSignals(on)
	def take_view(self,widget):A=widget;self.view_home.insertWidget(0,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def take_docbar(self,widget):self.view_home.insertWidget(0,widget)
	def load(self,items,scene,fila=_A,frag=_A):
		A=fila;self.items=items or[];self.scene=scene;self.list.blockSignals(_B);self.list.clear()
		for B in self.items:self.list.addItem(f"Destructible {B.index}")
		self.list.blockSignals(_C)
		if self.items:
			self.list.setCurrentRow(A if A is not _A and 0<=A<len(self.items)else 0)
			if frag is not _A and 0<=frag<self.frags.count():self.frags.setCurrentRow(frag)
		else:self._on_row(-1)
		self.set_actions(bool(self.items),self.editable)
	def current(self):i=self.list.currentRow();return self.items[i]if 0<=i<len(self.items)else _A
	def current_state(self):
		A=self.current()
		if A is _A:return
		i=self._estado_actual;return A.states[i]if 0<=i<len(A.states)else _A
	def current_fragment(self):
		A=self.current()
		if A is _A:return
		i=self.frags.currentRow();return A.fragments[i]if 0<=i<len(A.fragments)else _A
	def _on_hover(self,clave,dentro):
		A=clave if dentro else''
		if A==self._hover:return
		self._hover=A;self.hover_changed.emit(A)
	def hover_zone(self):return self._hover
	def claves_zona(self,zona):
		A=self.current()
		if A is _A:return[]
		if zona==_J:f=self.current_fragment();piezas=[f]if f is not _A else A.fragments;return[k for x in piezas for k in x.keys]
		B=self.lista_despues if zona==_M else self.lista_antes;it=B.currentItem();C=[it]if it is not _A else[B.item(i)for i in range(B.count())];claves=[]
		for x in C:
			i=int(x.data(Qt.UserRole))
			if 0<=i<len(A.states):claves.extend(A.states[i].keys)
		return claves
	def _nombre_parte(self,k):A=getattr(self.scene,'part_names',_A)or{};return A.get(k,_tr('grupo {0:02d} · parte {1}').format(*k))
	def _con_partes(self,d):return[s for s in d.states if s.keys]
	def playing(self):return self.clock.playing or self.clock.time>self.clock.lo
	def playback(self):
		A=self.current()
		if A is _A or not self.playing():return
		t=self.clock.time;claves=A.by_role(_I,_E)if t<.0 else A.by_role(_G,_E);return{'t':t,'claves':set(claves),_J:t>=.0,'fisica':self.chk_fis.isChecked(),'span':self.clock.hi}
	def sync_phase(self):
		A=self.current()
		if A is _A:self.lbl_fase.setText('');return
		if not self.playing():s=self.current_state();B=_tr(PAPELES.get(s.role,'vacío'))if s else _tr('sin selección');self.lbl_fase.setText(_tr('Viendo: {0}').format(B));return
		self.lbl_fase.setText(_tr('Entero')if self.clock.time<.0 else _tr('Roto'))
	def _on_state(self,lista):
		A=lista
		if self._cargando:return
		C=A.currentItem().data(Qt.UserRole)if A.currentItem()else _A
		if C is _A:return
		self._estado_actual=int(C);B=self.lista_despues if A is self.lista_antes else self.lista_antes;B.blockSignals(_B);B.setCurrentRow(-1);B.blockSignals(_C);self.fill_edit();self.view_changed.emit()
	def _on_frag(self,_row):self.fill_edit();self.view_changed.emit()
	def _lista_de(self,papel):return self.lista_despues if papel==_G else self.lista_antes
	def _emit_mover(self,lista,destino):
		A=self.current();it=lista.currentItem()
		if A is _A or it is _A:return
		origen=int(it.data(Qt.UserRole));self.edited.emit('mover',{_D:A,'origen':origen,'papel':destino})
	def _emit_colision(self,accion,flag):
		A=self.current()
		if A is _A:return
		self.edited.emit('colision',{_D:A,'accion':accion,'flag':flag})
	def _on_row(self,_row):
		A=self.current();self._cargando=_B;self.lista_antes.clear();self.lista_despues.clear();self.frags.clear();self._estado_actual=-1
		if A is _A:self.lbl_head.setText(_tr(_L));self.lbl_fase.setText('');self.lbl_sin_resto.setVisible(_C);self._cargando=_C;self.fill_edit();self.view_changed.emit();return
		self.lbl_head.setText(_tr('Destructible {0}').format(A.index))
		for(i,s)in enumerate(A.states):
			if not s.keys:continue
			C=_tr('parte')if len(s.keys)==1 else _tr('partes');B=self._lista_de(s.role);n=B.count()+1;D=_tr('Sombra')if s.role==_E else _tr('Malla {0}').format(n);it=QListWidgetItem('{0}   ·   {1} {2}'.format(D,len(s.keys),C));it.setData(Qt.UserRole,i);B.addItem(it)
		for f in A.fragments:self.frags.addItem(_tr('Fragmento {0}   ·   {1} partes').format(f.order+1,len(f.keys)))
		self.lbl_sin_resto.setVisible(self.lista_despues.count()==0);self.clock.stop();self.clock.set_range(-round(A.span*PREVIO),A.span);self._cargando=_C;B=self.lista_antes if self.lista_antes.count()else self.lista_despues
		if B.count():B.setCurrentRow(0)
		else:self.fill_edit();self.view_changed.emit()
	def fill_edit(self):
		A=self.current();self._cargando=_B;self._bloquear(_B)
		for w in(self.sp_dur,self.sec_antes,self.sec_despues,self.sec_frags,self.sec_disparo,self.sec_col):w.setEnabled(A is not _A)
		for b in(self.btn_anadir_antes,self.btn_anadir_despues):b.setEnabled(A is not _A and self.editable)
		self.btn_mover_despues.setEnabled(A is not _A and self.lista_antes.currentRow()>=0);self.btn_mover_antes.setEnabled(A is not _A and self.lista_despues.currentRow()>=0)
		if A is not _A:
			self.sp_dur.setValue(A.duration);E=A.trigger is not _A
			for w in(self.sp_tx,self.sp_ty,self.sp_tz,self.sp_tr):w.setEnabled(E)
			if E:self.sp_tx.setValue(A.trigger[_F][0]);self.sp_ty.setValue(A.trigger[_F][1]);self.sp_tz.setValue(A.trigger[_F][2]);self.sp_tr.setValue(A.trigger['radius'])
			I=self.current_state()
			for(F,D,G)in((self.lista_antes,self.cb_parte_antes,self.btn_quitar_antes),(self.lista_despues,self.cb_parte_despues,self.btn_quitar_despues)):
				it=F.currentItem();C=A.states[int(it.data(Qt.UserRole))]if it else _A;D.clear()
				for k in C.keys if C else[]:D.addItem(self._nombre_parte(k),k)
				D.setEnabled(bool(C and C.keys));G.setEnabled(bool(C and C.keys)and self.editable)
			f=self.current_fragment();self.cb_parte_frag.clear()
			for k in f.keys if f else[]:self.cb_parte_frag.addItem(self._nombre_parte(k),k)
			self.cb_parte_frag.setEnabled(bool(f and f.keys));self.btn_quitar_frag.setEnabled(bool(f and f.keys)and self.editable)
			for w in(self.sp_fx,self.sp_fy,self.sp_fz,self.sp_fdur):w.setEnabled(f is not _A and f.rel is not _A)
			if f is not _A:self.sp_fx.setValue(f.pos[0]);self.sp_fy.setValue(f.pos[1]);self.sp_fz.setValue(f.pos[2]);self.sp_fdur.setValue(f.duration)
			for B in(0,1):piezas=[A for A in A.submeshes if A.flag==B];H=sum(A.faces for A in piezas);self.lbl_col[B].setText(_tr('{0} caras').format(H)if piezas else _tr('sin colisión propia'));self.btn_col_quitar[B].setEnabled(bool(piezas)and self.editable);self.btn_col_edit[B].setEnabled(self.editable)
		else:
			for B in(0,1):self.lbl_col[B].setText('');self.btn_col_quitar[B].setEnabled(_C);self.btn_col_edit[B].setEnabled(_C)
		self._bloquear(_C);self._cargando=_C
	def set_warnings(self,fallos):A=fallos;self.lbl_aviso.setText('   ·   '.join(A[:2])if A else'')
	def set_capacidades(self,crear=_B,borrar=_B,paquetes=_B):B=crear;A=paquetes;self._cap={_H:B,_R:borrar,_K:A};self.caja_crear.setVisible(B);self._puede_borrar=borrar;self.btn_export.setVisible(A);self.btn_import.setVisible(A)
	def set_read_only(self,on):self.editable=not on;self.set_actions(bool(self.items),self.editable)
	def set_actions(self,hay,editable=_B):A=hay;B=getattr(self,'_cap',{});self.btn_focus.setEnabled(bool(A));self.btn_borrar_todos.setEnabled(bool(A)and editable and B.get(_R,_B));self.btn_export.setEnabled(bool(A)and editable and B.get(_K,_B));self.btn_import.setEnabled(editable and B.get(_K,_B))
	def set_selection(self,n):self.caja_crear.setEnabled(bool(n)and getattr(self,'_cap',{}).get(_H,_B));self.btn_crear.setToolTip(_tr('Convierte las partes seleccionadas en un destructible nuevo, con su colisión y sus trozos generados solos')if n else _tr('Selecciona antes las partes del objeto en la pestaña Mapa'))
	def _emit(self,tipo,valor):
		D='valor';C=valor;A=tipo
		if self._cargando:return
		B=self.current()
		if A==_H:self.edited.emit(A,{_D:B,D:C});return
		if B is not _A:self.edited.emit(A,{_D:B,D:C})
	def _emit_trigger(self):
		if self._cargando:return
		A=self.current()
		if A is _A or A.trigger is _A:return
		self.edited.emit('disparador',{_D:A,_F:(self.sp_tx.value(),self.sp_ty.value(),self.sp_tz.value()),'radio':self.sp_tr.value()})
	def _emit_fragment(self):
		if self._cargando:return
		A=self.current();f=self.current_fragment()
		if A is _A or f is _A or f.rel is _A:return
		self.edited.emit('fragmento',{_D:A,'frag':f,_F:(self.sp_fx.value(),self.sp_fy.value(),self.sp_fz.value()),_P:self.sp_fdur.value()})
	def _emit_anadir(self,lista):
		A=self.current();it=lista.currentItem()
		if A is _A or it is _A:return
		self._emit('anadir',int(it.data(Qt.UserRole)))
	def _emit_quitar(self,combo):
		A=self.current();k=combo.currentData()
		if A is _A or k is _A:return
		self.edited.emit(_Q,{_D:A,'clave':k})
