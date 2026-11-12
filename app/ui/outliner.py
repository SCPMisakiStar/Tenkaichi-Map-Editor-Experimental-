_F='virtual'
_E='group'
_D='part'
_C=True
_B=False
_A=None
from PyQt5.QtCore import Qt,QItemSelection,QItemSelectionModel,QTimer,pyqtSignal
from PyQt5.QtGui import QIcon,QPixmap,QColor,QCursor,QPainter,QPen
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QTreeWidget,QTreeWidgetItem,QLineEdit,QLabel,QPushButton,QAbstractItemView,QMenu,QApplication
from.widgets import pil_to_pixmap
from.theme import DIM,GOLD
from..core.idioma import t as _tr
from..viewer3d import scene
def group_name(index):return f"{_tr("Grupo")} {index:02d}"
def sub_name(index):return f"{_tr("Sub-grupo")} {index:02d}"
def _hojas(item):
	if item.childCount()==0:yield item;return
	for A in range(item.childCount()):
		for x in _hojas(item.child(A)):yield x
def _ramas(item):
	for B in range(item.childCount()):
		A=item.child(B)
		if A.childCount():
			yield A
			for x in _ramas(A):yield x
BORDE_AUTO=32
class PartTree(QTreeWidget):
	dropped=pyqtSignal(int);_mover=_B
	def __init__(self,parent=_A):super().__init__(parent);self._inicio=_A;self._pulsado=_A;self._arrastre=_B;self._destino=_A;self._paso=0;self._auto=QTimer(self);self._auto.setInterval(40);self._auto.timeout.connect(self._desplazar)
	def setDragDropMode(self,modo):super().setDragDropMode(modo);self._mover=modo!=QAbstractItemView.NoDragDrop;self.setDragEnabled(_B);self.setAcceptDrops(_B)
	def _partes_elegidas(self):
		for it in self.selectedItems():
			A=it.data(0,Qt.UserRole)
			if A and A[0]==_D:return _C
		return _B
	def _sobre_check(self,it,pos):return pos.x()<self.visualItemRect(it).left()+22
	def mousePressEvent(self,ev):
		A=ev;self._pulsado=_A;self._inicio=A.pos()if A.button()==Qt.LeftButton else _A;it=self.itemAt(A.pos())
		if A.button()==Qt.LeftButton and it is not _A and it.isSelected()and not A.modifiers()&(Qt.ControlModifier|Qt.ShiftModifier)and not self._sobre_check(it,A.pos()):self._pulsado=it;return
		super().mousePressEvent(A)
	def mouseMoveEvent(self,ev):
		A=ev
		if self._arrastre:self._seguir(A.pos());return
		if self._mover and self._inicio is not _A and A.buttons()&Qt.LeftButton and(A.pos()-self._inicio).manhattanLength()>=QApplication.startDragDistance()and self._partes_elegidas():self._arrastre=_C;self.setCursor(Qt.ClosedHandCursor);self._seguir(A.pos());return
		super().mouseMoveEvent(A)
	def mouseReleaseEvent(self,ev):
		if self._arrastre:destino=self._destino;self._fin_arrastre();self._soltar(destino);return
		if self._pulsado is not _A and ev.button()==Qt.LeftButton:self.setCurrentItem(self._pulsado);self._pulsado=_A;self._inicio=_A;return
		self._inicio=_A;super().mouseReleaseEvent(ev)
	def wheelEvent(self,ev):
		super().wheelEvent(ev)
		if self._arrastre:self._bajo_cursor()
	def keyPressEvent(self,ev):
		if self._arrastre and ev.key()==Qt.Key_Escape:self._fin_arrastre();return
		super().keyPressEvent(ev)
	def _fin_arrastre(self):self._auto.stop();self._paso=0;self._arrastre=_B;self._destino=_A;self._pulsado=_A;self._inicio=_A;self.unsetCursor();self.viewport().update()
	def _seguir(self,pos):
		self._destino=self.itemAt(pos);A=self.viewport().height()
		if pos.y()<BORDE_AUTO:self._paso=-max(1,(BORDE_AUTO-pos.y())//5)
		elif pos.y()>A-BORDE_AUTO:self._paso=max(1,(pos.y()-(A-BORDE_AUTO))//5)
		else:self._paso=0
		if self._paso and not self._auto.isActive():self._auto.start()
		elif not self._paso:self._auto.stop()
		self.viewport().update()
	def _bajo_cursor(self):self._destino=self.itemAt(self.viewport().mapFromGlobal(QCursor.pos()));self.viewport().update()
	def _desplazar(self):A=self.verticalScrollBar();A.setValue(A.value()+self._paso);self._bajo_cursor()
	def _soltar(self,destino):
		if destino is _A:return
		A=destino.data(0,Qt.UserRole)
		if not A or A[0]not in(_E,'sub',_D):return
		self.dropped.emit(A[1])
	def paintEvent(self,ev):
		super().paintEvent(ev)
		if not self._arrastre or self._destino is _A:return
		r=self.visualItemRect(self._destino)
		if r.isNull():return
		r.setLeft(0);r.setRight(self.viewport().width()-1);p=QPainter(self.viewport());p.setPen(QPen(QColor(GOLD),2));p.drawRect(r.adjusted(1,1,-2,-2));p.end()
class Outliner(QWidget):
	selected=pyqtSignal(object);visibility_changed=pyqtSignal(set,set);focus_requested=pyqtSignal();reparent_requested=pyqtSignal(int);export_requested=pyqtSignal();import_requested=pyqtSignal(int);virtual_selected=pyqtSignal(str,int)
	def __init__(self,parent=_A):D='ghost';super().__init__(parent);A=QVBoxLayout(self);A.setContentsMargins(0,0,0,0);A.setSpacing(6);B=QHBoxLayout();title=QLabel(_tr('Escenario'));title.setObjectName('h2');B.addWidget(title);B.addStretch(1);self.count=QLabel('');self.count.setStyleSheet(f"color: {DIM};");B.addWidget(self.count);self.btn_exp=QPushButton(_tr('Exportar'));self.btn_exp.setToolTip(_tr('Guarda las partes seleccionadas en un .mpart'));self.btn_exp.clicked.connect(self.export_requested.emit);B.addWidget(self.btn_exp);self.btn_imp=QPushButton(_tr('Importar'));self.btn_imp.setToolTip(_tr('Añade partes desde un .mpart'));self.btn_imp.clicked.connect(self._menu_import);B.addWidget(self.btn_imp);A.addLayout(B);self.search=QLineEdit();self.search.setPlaceholderText(_tr('Buscar parte…'));self.search.textChanged.connect(self._filter);A.addWidget(self.search);self.tree=PartTree();self.tree.setHeaderHidden(_C);self.tree.setDragDropMode(QAbstractItemView.InternalMove);self.tree.setDefaultDropAction(Qt.MoveAction);self.tree.setContextMenuPolicy(Qt.CustomContextMenu);self.tree.customContextMenuRequested.connect(self._menu);self.tree.dropped.connect(self.reparent_requested.emit);self.tree.setAlternatingRowColors(_C);self.tree.setIconSize(QPixmap(1,1).size().expandedTo(QPixmap(20,20).size()));self.tree.setSelectionMode(QAbstractItemView.ExtendedSelection);self.tree.itemChanged.connect(self._on_check);self.tree.itemSelectionChanged.connect(self._on_selection);self.tree.itemDoubleClicked.connect(lambda*A:self.focus_requested.emit());A.addWidget(self.tree,1);C=QHBoxLayout();C.setSpacing(6);self.btn_all=QPushButton(_tr('Mostrar todo  (Alt+H)'));self.btn_all.setObjectName(D);self.btn_all.clicked.connect(self.show_all);self.btn_iso=QPushButton(_tr('Aislar  ( ç )'));self.btn_iso.setObjectName(D);self.btn_iso.setCheckable(_C);self.btn_iso.clicked.connect(self._on_iso);self.btn_all.setVisible(_B);self.btn_iso.setVisible(_B);C.addStretch(1);A.addLayout(C);self._icons=[];self._items={};self._quiet=_B;self.scene=_A;self._tex_of={};self._grupos=[];self._solo_lectura=_B
	def load(self,m,sc):
		self.scene=sc;self._grupos=[g.index for g in m.groups];self._mezcla={g.index:scene.grupo_con_alfa(sc,g.index)for g in m.groups};self._quiet=_C;self.tree.clear();self._items={};self._tex_of={};self._icons=[]
		for B in sc.images:self._icons.append(QIcon(pil_to_pixmap(B,20))if B else QIcon())
		for g in m.groups:
			A=QTreeWidgetItem(self.tree,[f"{group_name(g.index)}   ·   {g.n_parts} {_tr("parte")if g.n_parts==1 else _tr("partes")}"]);A.setData(0,Qt.UserRole,(_E,g.index));A.setFlags(A.flags()|Qt.ItemIsUserCheckable);A.setCheckState(0,Qt.Checked)
			for(C,D)in self._ramas_de(g):
				for p in D:self._part_item(C or A,p,g.index,sc)
		self.tree.expandItem(self.tree.topLevelItem(0))if self.tree.topLevelItemCount()else _A;self.count.setText(_tr('{0} partes').format(len(m.parts)));self._quiet=_B;self._emit_visibility()
	def set_virtuales(self,bloques):
		for i in reversed(range(self.tree.topLevelItemCount())):
			it=self.tree.topLevelItem(i);C=it.data(0,Qt.UserRole)
			if C and C[0]==_F:self.tree.takeTopLevelItem(i)
		self._quiet=_C
		for(clave,F,A)in bloques:
			if not A:continue
			B=QTreeWidgetItem(self.tree,[f"{_tr(F)}   ·   {len(A)}"]);B.setData(0,Qt.UserRole,(_F,clave,-1));B.setForeground(0,QColor(DIM))
			for(i,(n,D))in enumerate(A):
				E=QTreeWidgetItem(B,[n]);E.setData(0,Qt.UserRole,(_F,clave,i))
				if D is not _A:E.setIcon(0,QIcon(pil_to_pixmap(D,20)))
		self._quiet=_B
	def _ramas_de(self,g):
		B=getattr(g,'subgroups',_A)
		if not B:return[(_A,g.parts)]
		item=self.tree.topLevelItem(self.tree.topLevelItemCount()-1);out=[]
		for s in B:
			A=QTreeWidgetItem(item,[f"{sub_name(s.index)}   ·   {_tr("Textura")} {s.tex_index}"]);A.setData(0,Qt.UserRole,('sub',g.index,s.index));A.setFlags(A.flags()|Qt.ItemIsUserCheckable);A.setCheckState(0,Qt.Checked)
			if 0<=s.tex_index<len(self._icons):A.setIcon(0,self._icons[s.tex_index])
			out.append((A,s.parts))
		return out
	def _part_item(self,padre,p,gi,sc):
		tris=sum(len(s.triangles())for s in p.dl.strips);it=QTreeWidgetItem(padre,[sc.part_names.get((gi,p.index))]);it.setData(0,Qt.UserRole,(_D,gi,p.index));it.setFlags(it.flags()|Qt.ItemIsUserCheckable);it.setCheckState(0,Qt.Checked);self._tex_of[gi,p.index]=p.tex_index
		if 0<=p.tex_index<len(self._icons):it.setIcon(0,self._icons[p.tex_index])
		it.setToolTip(0,_tr('Textura {0}\n{1} triángulos · {2} tiras').format(p.tex_index,tris,p.dl.n_strips));self._items[gi,p.index]=it
	def refresh_icons(self,sc):
		self._icons=[QIcon(pil_to_pixmap(A,20))if A else QIcon()for A in sc.images]
		for((g,i),it)in self._items.items():
			tex=self._tex_of.get((g,i),-1)
			if 0<=tex<len(self._icons):it.setIcon(0,self._icons[tex])
	def set_part_texture(self,key,tex_index,sc):
		A=tex_index;self._tex_of[key]=A;it=self._items.get(key)
		if it is not _A and 0<=A<len(self._icons):it.setIcon(0,self._icons[A])
	def _filter(self,text):
		text=text.strip().lower()
		for i in range(self.tree.topLevelItemCount()):
			g=self.tree.topLevelItem(i);A=0
			for it in _hojas(g):match=not text or text in it.text(0).lower()or text in it.toolTip(0).lower();it.setHidden(not match);A+=bool(match)
			for B in _ramas(g):
				C=any(not x.isHidden()for x in _hojas(B));B.setHidden(not C)
				if text and C:B.setExpanded(_C)
			g.setHidden(not A)
			if text and A:g.setExpanded(_C)
	def _on_check(self,item,_col):
		if self._quiet:return
		if item.childCount():
			self._quiet=_C;state=item.checkState(0)
			for A in range(item.childCount()):item.child(A).setCheckState(0,state)
			for it in _hojas(item):it.setCheckState(0,state)
			self._quiet=_B
		self._emit_visibility()
	def set_read_only(self,valor,importar=_A):B=importar;A=valor;self._solo_lectura=bool(A);self._sin_import=not(not A if B is _A else B);self.btn_imp.setEnabled(not self._sin_import);self.tree.setDragDropMode(QAbstractItemView.NoDragDrop if A else QAbstractItemView.InternalMove)
	def _menu_import(self):
		if getattr(self,'_sin_import',self._solo_lectura):return
		A=QMenu(self)
		for g in self._grupos:B=A.addAction(_tr('Importar en {0}').format(group_name(g))+self._pista(g));B.triggered.connect(lambda _c=_B,x=g:self.import_requested.emit(x))
		if not self._grupos:return
		A.exec_(self.btn_imp.mapToGlobal(self.btn_imp.rect().bottomLeft()))
	def _pista(self,g):
		A=getattr(self,'_mezcla',{}).get(g)
		if A is _A:return''
		return _tr(' · transparencias')if A else _tr(' · objetos sólidos')
	def _menu(self,pos):
		it=self.tree.itemAt(pos)
		if it is _A or not self.part_keys():return
		A=QMenu(self)
		if not self._solo_lectura:
			for g in self._grupos:B=A.addAction(_tr('Mover a {0}').format(group_name(g))+self._pista(g));B.triggered.connect(lambda _c=_B,x=g:self.reparent_requested.emit(x))
			A.addSeparator()
		A.addAction(_tr('Exportar a .mpart')).triggered.connect(lambda:self.export_requested.emit());A.exec_(self.tree.viewport().mapToGlobal(pos))
	def _on_selection(self):
		if self._quiet:return
		B=[it.data(0,Qt.UserRole)for it in self.tree.selectedItems()];A=[A for A in B if A and A[0]==_F]
		if A:self.virtual_selected.emit(A[0][1],A[0][2]);return
		self.selected.emit([A for A in B if A])
	def _on_iso(self):self._emit_visibility()
	def _emit_visibility(self):
		B=set();C=set()
		for i in range(self.tree.topLevelItemCount()):
			g=self.tree.topLevelItem(i);A=g.data(0,Qt.UserRole)
			if not A or A[0]!=_E:continue
			gid=A[1]
			if g.checkState(0)!=Qt.Unchecked:C.add(gid)
			for it in _hojas(g):
				if it.checkState(0)==Qt.Unchecked:B.add(tuple(it.data(0,Qt.UserRole)[1:]))
		self.visibility_changed.emit(C,B)
	def apply_hidden(self,keys):
		objetivo=set(keys);self._quiet=_C
		for i in range(self.tree.topLevelItemCount()):
			g=self.tree.topLevelItem(i);A=g.data(0,Qt.UserRole)
			if not A or A[0]!=_E:continue
			for it in _hojas(g):clave=tuple(it.data(0,Qt.UserRole)[1:]);it.setCheckState(0,Qt.Unchecked if clave in objetivo else Qt.Checked)
		self._quiet=_B;self._emit_visibility()
	def show_all(self):
		self._quiet=_C
		for i in range(self.tree.topLevelItemCount()):
			g=self.tree.topLevelItem(i);A=g.data(0,Qt.UserRole)
			if not A or A[0]!=_E:continue
			g.setCheckState(0,Qt.Checked)
			for B in _ramas(g):B.setCheckState(0,Qt.Checked)
			for it in _hojas(g):it.setCheckState(0,Qt.Checked)
		self.btn_iso.setChecked(_B);self._quiet=_B;self._emit_visibility()
	def isolated_key(self):
		if not self.btn_iso.isChecked():return
		item=self.tree.currentItem()
		if item is _A:return
		data=item.data(0,Qt.UserRole)
		if data and data[0]==_D:return tuple(data[1:])
	def select_key(self,key):self.select_keys([key])
	def select_keys(self,keys):
		self._quiet=_C;self.tree.setUpdatesEnabled(_B);B=self.tree.selectionModel();B.clearSelection();seleccion=QItemSelection();A=_A
		for k in keys:
			it=self._items.get(k)
			if it is _A:continue
			C=self.tree.indexFromItem(it);seleccion.select(C,C);A=C
		if A is not _A:B.select(seleccion,QItemSelectionModel.Select);B.setCurrentIndex(A,QItemSelectionModel.NoUpdate);self.tree.scrollTo(A)
		self.tree.setUpdatesEnabled(_C);self._quiet=_B
	def part_keys(self):return[tuple(it.data(0,Qt.UserRole)[1:])for it in self.tree.selectedItems()if it.data(0,Qt.UserRole)and it.data(0,Qt.UserRole)[0]==_D]
	def all_keys(self):return list(self._items.keys())
	def hide_key(self,key):
		it=self._items.get(key)
		if it is not _A:it.setCheckState(0,Qt.Unchecked)
	def set_isolated(self,on):self.btn_iso.setChecked(bool(on));self._emit_visibility()
