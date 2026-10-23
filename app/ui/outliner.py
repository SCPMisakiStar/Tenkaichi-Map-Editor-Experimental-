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
	A=item
	if A.childCount()==0:yield A;return
	for B in range(A.childCount()):
		for C in _hojas(A.child(B)):yield C
def _ramas(item):
	for B in range(item.childCount()):
		A=item.child(B)
		if A.childCount():
			yield A
			for C in _ramas(A):yield C
BORDE_AUTO=32
class PartTree(QTreeWidget):
	dropped=pyqtSignal(int);_mover=_B
	def __init__(A,parent=_A):super().__init__(parent);A._inicio=_A;A._pulsado=_A;A._arrastre=_B;A._destino=_A;A._paso=0;A._auto=QTimer(A);A._auto.setInterval(40);A._auto.timeout.connect(A._desplazar)
	def setDragDropMode(A,modo):super().setDragDropMode(modo);A._mover=modo!=QAbstractItemView.NoDragDrop;A.setDragEnabled(_B);A.setAcceptDrops(_B)
	def _partes_elegidas(B):
		for C in B.selectedItems():
			A=C.data(0,Qt.UserRole)
			if A and A[0]==_D:return _C
		return _B
	def _sobre_check(A,it,pos):return pos.x()<A.visualItemRect(it).left()+22
	def mousePressEvent(B,ev):
		A=ev;B._pulsado=_A;B._inicio=A.pos()if A.button()==Qt.LeftButton else _A;C=B.itemAt(A.pos())
		if A.button()==Qt.LeftButton and C is not _A and C.isSelected()and not A.modifiers()&(Qt.ControlModifier|Qt.ShiftModifier)and not B._sobre_check(C,A.pos()):B._pulsado=C;return
		super().mousePressEvent(A)
	def mouseMoveEvent(A,ev):
		B=ev
		if A._arrastre:A._seguir(B.pos());return
		if A._mover and A._inicio is not _A and B.buttons()&Qt.LeftButton and(B.pos()-A._inicio).manhattanLength()>=QApplication.startDragDistance()and A._partes_elegidas():A._arrastre=_C;A.setCursor(Qt.ClosedHandCursor);A._seguir(B.pos());return
		super().mouseMoveEvent(B)
	def mouseReleaseEvent(A,ev):
		if A._arrastre:destino=A._destino;A._fin_arrastre();A._soltar(destino);return
		if A._pulsado is not _A and ev.button()==Qt.LeftButton:A.setCurrentItem(A._pulsado);A._pulsado=_A;A._inicio=_A;return
		A._inicio=_A;super().mouseReleaseEvent(ev)
	def wheelEvent(A,ev):
		super().wheelEvent(ev)
		if A._arrastre:A._bajo_cursor()
	def keyPressEvent(A,ev):
		if A._arrastre and ev.key()==Qt.Key_Escape:A._fin_arrastre();return
		super().keyPressEvent(ev)
	def _fin_arrastre(A):A._auto.stop();A._paso=0;A._arrastre=_B;A._destino=_A;A._pulsado=_A;A._inicio=_A;A.unsetCursor();A.viewport().update()
	def _seguir(A,pos):
		A._destino=A.itemAt(pos);B=A.viewport().height()
		if pos.y()<BORDE_AUTO:A._paso=-max(1,(BORDE_AUTO-pos.y())//5)
		elif pos.y()>B-BORDE_AUTO:A._paso=max(1,(pos.y()-(B-BORDE_AUTO))//5)
		else:A._paso=0
		if A._paso and not A._auto.isActive():A._auto.start()
		elif not A._paso:A._auto.stop()
		A.viewport().update()
	def _bajo_cursor(A):A._destino=A.itemAt(A.viewport().mapFromGlobal(QCursor.pos()));A.viewport().update()
	def _desplazar(A):B=A.verticalScrollBar();B.setValue(B.value()+A._paso);A._bajo_cursor()
	def _soltar(B,destino):
		if destino is _A:return
		A=destino.data(0,Qt.UserRole)
		if not A or A[0]not in(_E,'sub',_D):return
		B.dropped.emit(A[1])
	def paintEvent(A,ev):
		super().paintEvent(ev)
		if not A._arrastre or A._destino is _A:return
		B=A.visualItemRect(A._destino)
		if B.isNull():return
		B.setLeft(0);B.setRight(A.viewport().width()-1);p=QPainter(A.viewport());p.setPen(QPen(QColor(GOLD),2));p.drawRect(B.adjusted(1,1,-2,-2));p.end()
class Outliner(QWidget):
	selected=pyqtSignal(object);visibility_changed=pyqtSignal(set,set);focus_requested=pyqtSignal();reparent_requested=pyqtSignal(int);export_requested=pyqtSignal();import_requested=pyqtSignal(int);virtual_selected=pyqtSignal(str,int)
	def __init__(A,parent=_A):F='ghost';super().__init__(parent);B=QVBoxLayout(A);B.setContentsMargins(0,0,0,0);B.setSpacing(6);C=QHBoxLayout();E=QLabel(_tr('Escenario'));E.setObjectName('h2');C.addWidget(E);C.addStretch(1);A.count=QLabel('');A.count.setStyleSheet(f"color: {DIM};");C.addWidget(A.count);A.btn_exp=QPushButton(_tr('Exportar'));A.btn_exp.setToolTip(_tr('Guarda las partes seleccionadas en un .mpart'));A.btn_exp.clicked.connect(A.export_requested.emit);C.addWidget(A.btn_exp);A.btn_imp=QPushButton(_tr('Importar'));A.btn_imp.setToolTip(_tr('Añade partes desde un .mpart'));A.btn_imp.clicked.connect(A._menu_import);C.addWidget(A.btn_imp);B.addLayout(C);A.search=QLineEdit();A.search.setPlaceholderText(_tr('Buscar parte…'));A.search.textChanged.connect(A._filter);B.addWidget(A.search);A.tree=PartTree();A.tree.setHeaderHidden(_C);A.tree.setDragDropMode(QAbstractItemView.InternalMove);A.tree.setDefaultDropAction(Qt.MoveAction);A.tree.setContextMenuPolicy(Qt.CustomContextMenu);A.tree.customContextMenuRequested.connect(A._menu);A.tree.dropped.connect(A.reparent_requested.emit);A.tree.setAlternatingRowColors(_C);A.tree.setIconSize(QPixmap(1,1).size().expandedTo(QPixmap(20,20).size()));A.tree.setSelectionMode(QAbstractItemView.ExtendedSelection);A.tree.itemChanged.connect(A._on_check);A.tree.itemSelectionChanged.connect(A._on_selection);A.tree.itemDoubleClicked.connect(lambda*B:A.focus_requested.emit());B.addWidget(A.tree,1);D=QHBoxLayout();D.setSpacing(6);A.btn_all=QPushButton(_tr('Mostrar todo  (Alt+H)'));A.btn_all.setObjectName(F);A.btn_all.clicked.connect(A.show_all);A.btn_iso=QPushButton(_tr('Aislar  ( ç )'));A.btn_iso.setObjectName(F);A.btn_iso.setCheckable(_C);A.btn_iso.clicked.connect(A._on_iso);A.btn_all.setVisible(_B);A.btn_iso.setVisible(_B);D.addStretch(1);B.addLayout(D);A._icons=[];A._items={};A._quiet=_B;A.scene=_A;A._tex_of={};A._grupos=[];A._solo_lectura=_B
	def load(A,m,sc):
		A.scene=sc;A._grupos=[A.index for A in m.groups];A._mezcla={A.index:scene.grupo_con_alfa(sc,A.index)for A in m.groups};A._quiet=_C;A.tree.clear();A._items={};A._tex_of={};A._icons=[]
		for D in sc.images:A._icons.append(QIcon(pil_to_pixmap(D,20))if D else QIcon())
		for B in m.groups:
			C=QTreeWidgetItem(A.tree,[f"{group_name(B.index)}   ·   {B.n_parts} {_tr("parte")if B.n_parts==1 else _tr("partes")}"]);C.setData(0,Qt.UserRole,(_E,B.index));C.setFlags(C.flags()|Qt.ItemIsUserCheckable);C.setCheckState(0,Qt.Checked)
			for(E,F)in A._ramas_de(B):
				for p in F:A._part_item(E or C,p,B.index,sc)
		A.tree.expandItem(A.tree.topLevelItem(0))if A.tree.topLevelItemCount()else _A;A.count.setText(_tr('{0} partes').format(len(m.parts)));A._quiet=_B;A._emit_visibility()
	def set_virtuales(A,bloques):
		for B in reversed(range(A.tree.topLevelItemCount())):
			H=A.tree.topLevelItem(B);E=H.data(0,Qt.UserRole)
			if E and E[0]==_F:A.tree.takeTopLevelItem(B)
		A._quiet=_C
		for(clave,I,C)in bloques:
			if not C:continue
			D=QTreeWidgetItem(A.tree,[f"{_tr(I)}   ·   {len(C)}"]);D.setData(0,Qt.UserRole,(_F,clave,-1));D.setForeground(0,QColor(DIM))
			for(B,(J,F))in enumerate(C):
				G=QTreeWidgetItem(D,[J]);G.setData(0,Qt.UserRole,(_F,clave,B))
				if F is not _A:G.setIcon(0,QIcon(pil_to_pixmap(F,20)))
		A._quiet=_B
	def _ramas_de(C,g):
		D=getattr(g,'subgroups',_A)
		if not D:return[(_A,g.parts)]
		E=C.tree.topLevelItem(C.tree.topLevelItemCount()-1);out=[]
		for A in D:
			B=QTreeWidgetItem(E,[f"{sub_name(A.index)}   ·   {_tr("Textura")} {A.tex_index}"]);B.setData(0,Qt.UserRole,('sub',g.index,A.index));B.setFlags(B.flags()|Qt.ItemIsUserCheckable);B.setCheckState(0,Qt.Checked)
			if 0<=A.tex_index<len(C._icons):B.setIcon(0,C._icons[A.tex_index])
			out.append((B,A.parts))
		return out
	def _part_item(B,padre,p,gi,sc):
		tris=sum(len(A.triangles())for A in p.dl.strips);A=QTreeWidgetItem(padre,[sc.part_names.get((gi,p.index))]);A.setData(0,Qt.UserRole,(_D,gi,p.index));A.setFlags(A.flags()|Qt.ItemIsUserCheckable);A.setCheckState(0,Qt.Checked);B._tex_of[gi,p.index]=p.tex_index
		if 0<=p.tex_index<len(B._icons):A.setIcon(0,B._icons[p.tex_index])
		A.setToolTip(0,_tr('Textura {0}\n{1} triángulos · {2} tiras').format(p.tex_index,tris,p.dl.n_strips));B._items[gi,p.index]=A
	def refresh_icons(A,sc):
		A._icons=[QIcon(pil_to_pixmap(A,20))if A else QIcon()for A in sc.images]
		for((B,C),D)in A._items.items():
			tex=A._tex_of.get((B,C),-1)
			if 0<=tex<len(A._icons):D.setIcon(0,A._icons[tex])
	def set_part_texture(A,key,tex_index,sc):
		B=tex_index;A._tex_of[key]=B;C=A._items.get(key)
		if C is not _A and 0<=B<len(A._icons):C.setIcon(0,A._icons[B])
	def _filter(E,text):
		text=text.strip().lower()
		for H in range(E.tree.topLevelItemCount()):
			A=E.tree.topLevelItem(H);B=0
			for C in _hojas(A):F=not text or text in C.text(0).lower()or text in C.toolTip(0).lower();C.setHidden(not F);B+=bool(F)
			for D in _ramas(A):
				G=any(not A.isHidden()for A in _hojas(D));D.setHidden(not G)
				if text and G:D.setExpanded(_C)
			A.setHidden(not B)
			if text and B:A.setExpanded(_C)
	def _on_check(B,item,_col):
		A=item
		if B._quiet:return
		if A.childCount():
			B._quiet=_C;C=A.checkState(0)
			for D in range(A.childCount()):A.child(D).setCheckState(0,C)
			for E in _hojas(A):E.setCheckState(0,C)
			B._quiet=_B
		B._emit_visibility()
	def set_read_only(A,valor,importar=_A):C=importar;B=valor;A._solo_lectura=bool(B);A._sin_import=not(not B if C is _A else C);A.btn_imp.setEnabled(not A._sin_import);A.tree.setDragDropMode(QAbstractItemView.NoDragDrop if B else QAbstractItemView.InternalMove)
	def _menu_import(A):
		if getattr(A,'_sin_import',A._solo_lectura):return
		C=QMenu(A)
		for B in A._grupos:D=C.addAction(_tr('Importar en {0}').format(group_name(B))+A._pista(B));D.triggered.connect(lambda _c=_B,x=B:A.import_requested.emit(x))
		if not A._grupos:return
		C.exec_(A.btn_imp.mapToGlobal(A.btn_imp.rect().bottomLeft()))
	def _pista(B,g):
		A=getattr(B,'_mezcla',{}).get(g)
		if A is _A:return''
		return _tr(' · transparencias')if A else _tr(' · objetos sólidos')
	def _menu(A,pos):
		D=A.tree.itemAt(pos)
		if D is _A or not A.part_keys():return
		B=QMenu(A)
		if not A._solo_lectura:
			for C in A._grupos:E=B.addAction(_tr('Mover a {0}').format(group_name(C))+A._pista(C));E.triggered.connect(lambda _c=_B,x=C:A.reparent_requested.emit(x))
			B.addSeparator()
		B.addAction(_tr('Exportar a .mpart')).triggered.connect(lambda:A.export_requested.emit());B.exec_(A.tree.viewport().mapToGlobal(pos))
	def _on_selection(A):
		if A._quiet:return
		C=[A.data(0,Qt.UserRole)for A in A.tree.selectedItems()];B=[A for A in C if A and A[0]==_F]
		if B:A.virtual_selected.emit(B[0][1],B[0][2]);return
		A.selected.emit([A for A in C if A])
	def _on_iso(A):A._emit_visibility()
	def _emit_visibility(A):
		D=set();E=set()
		for G in range(A.tree.topLevelItemCount()):
			B=A.tree.topLevelItem(G);C=B.data(0,Qt.UserRole)
			if not C or C[0]!=_E:continue
			H=C[1]
			if B.checkState(0)!=Qt.Unchecked:E.add(H)
			for F in _hojas(B):
				if F.checkState(0)==Qt.Unchecked:D.add(tuple(F.data(0,Qt.UserRole)[1:]))
		A.visibility_changed.emit(E,D)
	def apply_hidden(A,keys):
		objetivo=set(keys);A._quiet=_C
		for E in range(A.tree.topLevelItemCount()):
			B=A.tree.topLevelItem(E);C=B.data(0,Qt.UserRole)
			if not C or C[0]!=_E:continue
			for D in _hojas(B):clave=tuple(D.data(0,Qt.UserRole)[1:]);D.setCheckState(0,Qt.Unchecked if clave in objetivo else Qt.Checked)
		A._quiet=_B;A._emit_visibility()
	def show_all(A):
		A._quiet=_C
		for D in range(A.tree.topLevelItemCount()):
			B=A.tree.topLevelItem(D);C=B.data(0,Qt.UserRole)
			if not C or C[0]!=_E:continue
			B.setCheckState(0,Qt.Checked)
			for E in _ramas(B):E.setCheckState(0,Qt.Checked)
			for F in _hojas(B):F.setCheckState(0,Qt.Checked)
		A.btn_iso.setChecked(_B);A._quiet=_B;A._emit_visibility()
	def isolated_key(A):
		if not A.btn_iso.isChecked():return
		B=A.tree.currentItem()
		if B is _A:return
		data=B.data(0,Qt.UserRole)
		if data and data[0]==_D:return tuple(data[1:])
	def select_key(A,key):A.select_keys([key])
	def select_keys(A,keys):
		A._quiet=_C;A.tree.setUpdatesEnabled(_B);C=A.tree.selectionModel();C.clearSelection();seleccion=QItemSelection();B=_A
		for F in keys:
			E=A._items.get(F)
			if E is _A:continue
			D=A.tree.indexFromItem(E);seleccion.select(D,D);B=D
		if B is not _A:C.select(seleccion,QItemSelectionModel.Select);C.setCurrentIndex(B,QItemSelectionModel.NoUpdate);A.tree.scrollTo(B)
		A.tree.setUpdatesEnabled(_C);A._quiet=_B
	def part_keys(A):return[tuple(A.data(0,Qt.UserRole)[1:])for A in A.tree.selectedItems()if A.data(0,Qt.UserRole)and A.data(0,Qt.UserRole)[0]==_D]
	def all_keys(A):return list(A._items.keys())
	def hide_key(B,key):
		A=B._items.get(key)
		if A is not _A:A.setCheckState(0,Qt.Unchecked)
	def set_isolated(A,on):A.btn_iso.setChecked(bool(on));A._emit_visibility()
