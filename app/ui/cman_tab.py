_E='Rotación'
_D='Reproducir  (Espacio)'
_C=False
_B=True
_A=None
import numpy as np
from PyQt5.QtCore import Qt,QTimer,pyqtSignal
from PyQt5.QtGui import QKeySequence,QCursor
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,QPushButton,QCheckBox,QListWidget,QListWidgetItem,QSpinBox,QMenu,QShortcut,QSizePolicy,QSplitter
from..core import cman
from.timeline import Timeline
from.theme import DIM,GOLD
from..core.idioma import t as _tr
FPS=60
class CmanTab(QWidget):
	pose_changed=pyqtSignal();camera_dirty=pyqtSignal()
	def __init__(A,parent=_A):
		H='panel';super().__init__(parent);A.cameras=[];A.current=-1;A.scale=2e2;A._undo=[];A._redo=[];A.playing=_C;A.override=_A;A.clipboard=[];D=QVBoxLayout(A);D.setContentsMargins(0,0,0,0);D.setSpacing(8);I=QFrame();I.setObjectName(H);C=QHBoxLayout(I);C.setContentsMargins(10,8,10,8);A.btn_play=QPushButton(_tr(_D));A.btn_play.setObjectName('primary');A.btn_play.clicked.connect(A.toggle_play);C.addWidget(A.btn_play);C.addWidget(A._label(_tr('Duración')));A.spin_end=QSpinBox();A.spin_end.setRange(2,100000);A.spin_end.valueChanged.connect(A._on_end);C.addWidget(A.spin_end);C.addStretch(1);A.info=QLabel('');A.info.setStyleSheet(f"color: {DIM};");C.addWidget(A.info);D.addWidget(I);A.split=QSplitter(Qt.Vertical);K=QWidget();E=QHBoxLayout(K);E.setContentsMargins(0,0,0,0);E.setSpacing(8);F=QFrame();F.setObjectName(H);L=QVBoxLayout(F);L.setContentsMargins(1,1,1,1);A.view_slot=F;A.slot_layout=L;E.addWidget(F,1);G=QFrame();G.setObjectName(H);G.setFixedWidth(230);B=QVBoxLayout(G);B.setContentsMargins(10,10,10,10);B.setSpacing(6);M=QLabel(_tr('Cámaras de la intro'));M.setObjectName('h2');B.addWidget(M);A.list=QListWidget();A.list.currentRowChanged.connect(A._on_row);B.addWidget(A.list);A.pose=QLabel('');A.pose.setStyleSheet(f"color: {DIM};");A.pose.setWordWrap(_B);B.addWidget(A.pose);B.addStretch(1);A.btn_key=QPushButton(_tr('Insertar keyframe  (I)'));A.btn_key.clicked.connect(A.insert_menu);B.addWidget(A.btn_key);A.btn_view=QPushButton(_tr('Vista de cámara  (0)'));A.btn_view.setCheckable(_B);B.addWidget(A.btn_view);E.addWidget(G);A.split.addWidget(K);J=QFrame();J.setObjectName(H);N=QVBoxLayout(J);N.setContentsMargins(8,6,8,6);A.timeline=Timeline();A.timeline.frame_changed.connect(A.set_frame);A.timeline.edit_started.connect(A.push_history);A.timeline.edited.connect(A._on_edit);A.timeline.selection_changed.connect(A._on_selection);N.addWidget(A.timeline);A.split.addWidget(J);A.split.setStretchFactor(0,1);A.split.setStretchFactor(1,0);A.split.setCollapsible(0,_C);A.split.setSizes([600,90]);A.split.splitterMoved.connect(A._on_split_moved);D.addWidget(A.split,1);A._user_split=_A;A.timeline.expand_changed.connect(A._on_expand)
		for(P,slot)in((QKeySequence('Ctrl+Z'),A.undo),(QKeySequence('Ctrl+Y'),A.redo),(QKeySequence('Ctrl+Shift+Z'),A.redo),(QKeySequence('Ctrl+C'),A.copy_keys),(QKeySequence('Ctrl+V'),A.paste_keys)):O=QShortcut(P,A);O.setContext(Qt.WidgetWithChildrenShortcut);O.activated.connect(slot)
		A._timer=QTimer(A);A._timer.timeout.connect(A._tick);A._quiet=_C
	def _on_split_moved(A,_pos,_idx):A._user_split=A.split.sizes()[1]
	def _on_expand(A):B=A.timeline.minimumHeight()+16;C=max(B,A._user_split or B);D=sum(A.split.sizes());A.split.setSizes([max(120,D-C),C])
	def _label(B,texto):A=QLabel(texto);A.setStyleSheet(f"color: {DIM};");return A
	def take_view(A,widget):
		B=widget
		if B.parent()is not A.view_slot:A.slot_layout.addWidget(B)
	def load(A,cameras,scale):
		B=cameras;A.cameras=B;A.scale=max(5e1,scale);A._undo=[];A._redo=[];A.stop();A._quiet=_B;A.list.clear()
		for C in B:A.list.addItem(QListWidgetItem(C.name))
		A._quiet=_C;A.current=0 if B else-1
		if B:A.list.setCurrentRow(0)
		else:A.timeline.set_camera(_A)
		A._refresh()
	def camera(A):
		if 0<=A.current<len(A.cameras):return A.cameras[A.current]
	def _on_row(A,row):
		if A._quiet:return
		A.current=row;A._undo=[];A._redo=[];A._refresh()
	def _refresh(A):
		B=A.camera();A.timeline.set_camera(B);A._quiet=_B;A.spin_end.setEnabled(B is not _A)
		if B is not _A:A.spin_end.setValue(int(B.frame_end)+1)
		A._quiet=_C;A._update_info();A.pose_changed.emit()
	def _update_info(A):
		B=A.camera()
		if B is _A:A.info.setText('');A.pose.setText('');return
		claves=sum(len(A)for A in B.channels.values());A.info.setText(_tr('{0} claves · {1} fotogramas con clave').format(claves,len(B.frames())));pos,C=B.pose(A.timeline.frame);A.pose.setText(_tr('Posición')+'  '+', '.join(f"{A:.0f}"for A in pos)+'\n'+_tr(_E)+'  '+', '.join(f"{np.degrees(A):.1f}°"for A in C))
	def set_frame(A,frame):A.timeline.set_frame(frame);A.override=_A;A._update_info();A.pose_changed.emit()
	def set_override(A,pos,rot):A.override=list(pos),list(rot);A._update_info();A.timeline.update()
	def _on_end(A,value):
		B=A.camera()
		if B is _A or A._quiet:return
		B.frame_end=float(max(1,value-1));B.dirty=_B;A.timeline.update();A.camera_dirty.emit()
	def _on_selection(A,_n):A.timeline.update()
	def _on_edit(A):
		B=A.camera()
		if B is not _A:B.dirty=_B
		A._update_info();A.camera_dirty.emit();A.pose_changed.emit()
	def push_history(A):
		B=A.camera()
		if B is _A:return
		A._undo.append(B.copy_channels())
		if len(A._undo)>80:A._undo.pop(0)
		A._redo=[]
	def undo(A):
		B=A.camera()
		if B is _A or not A._undo:return
		A._redo.append(B.copy_channels());B.restore(A._undo.pop());A.timeline.selected=set();A._on_edit();A.timeline.update()
	def redo(A):
		B=A.camera()
		if B is _A or not A._redo:return
		A._undo.append(B.copy_channels());B.restore(A._redo.pop());A.timeline.selected=set();A._on_edit();A.timeline.update()
	def toggle_play(A):A.stop()if A.playing else A.play()
	def play(A):
		if A.camera()is _A:return
		A.playing=_B;A.btn_play.setText(_tr('Pausar  (Espacio)'));A._timer.start(int(1000/FPS))
	def stop(A):A.playing=_C;A.btn_play.setText(_tr(_D));A._timer.stop()
	def _tick(A):
		C=A.camera()
		if C is _A:A.stop();return
		B=A.timeline.frame+1
		if B>C.frame_end:B=0
		A.set_frame(B)
	def insert_menu(A):
		C=A.camera()
		if C is _A:return
		B=QMenu(A);B.addAction(_tr('Locación'),lambda:A.insert_key(_B,_C));B.addAction(_tr(_E),lambda:A.insert_key(_C,_B));B.addAction(_tr('Locación y rotación'),lambda:A.insert_key(_B,_B));B.exec_(QCursor.pos())
	def insert_key(A,loc,rot):
		C=A.camera()
		if C is _A:return
		A.push_history();D=A.timeline.frame;pos,E=A.current_pose()
		if loc:
			for B in range(3):C.insert(B,D,pos[B])
		if rot:
			E=cman.euler_cercano(E,A._ref_rotacion(C,D))
			for B in range(3):C.insert(B+3,D,E[B])
		A._on_edit();A.timeline.update()
	def _ref_rotacion(E,cam,frame):
		A,dist=_A,_A
		for D in range(3,6):
			for C in cam.keys(D):
				B=abs(C.frame-frame)
				if B>=.5 and(dist is _A or B<dist):A,dist=C.frame,B
		if A is _A:return
		return[cam.value_at(B,A)for B in range(3,6)]
	def current_pose(A):
		B=A.camera()
		if B is _A:return[.0]*3,[.0]*3
		if A.override is not _A:return list(A.override[0]),list(A.override[1])
		return B.pose(A.timeline.frame)
	def gizmo_arrays(A):
		B,C=[],[]
		for(D,E)in enumerate(A.cameras):pos,F=A.current_pose()if D==A.current else E.pose(A.timeline.frame);G=cman.gizmo_lines(pos,F,A.scale);(C if D==A.current else B).extend(G)
		return np.asarray(B,dtype=np.float32)if B else _A,np.asarray(C,dtype=np.float32)if C else _A
	def view_pose(A):
		if A.camera()is _A:return
		pos,B=A.current_pose();return cman.view_basis(pos,B)
	def copy_keys(A):
		E=A.camera()
		if E is _A or not A.timeline.selected:return
		base=min(A for(B,A)in A.timeline.selected);C=[]
		for(D,B)in A.timeline._keys():
			if(D,round(B.frame))in A.timeline.selected:C.append((D,round(B.frame)-base,B.value,B.flags))
		A.clipboard=C
	def paste_keys(A):
		B=A.camera()
		if B is _A or not A.clipboard:return
		A.push_history();F=A.timeline.frame;C=set()
		for(D,G,H,flags)in A.clipboard:E=B.insert(D,F+G,H);E.flags=flags;C.add((D,round(E.frame)))
		A.timeline.selected=C;A._on_edit();A.timeline.update()
