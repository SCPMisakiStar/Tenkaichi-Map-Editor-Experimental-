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
	def __init__(self,parent=_A):
		F='panel';super().__init__(parent);self.cameras=[];self.current=-1;self.scale=2e2;self._undo=[];self._redo=[];self.playing=_C;self.override=_A;self.clipboard=[];C=QVBoxLayout(self);C.setContentsMargins(0,0,0,0);C.setSpacing(8);G=QFrame();G.setObjectName(F);B=QHBoxLayout(G);B.setContentsMargins(10,8,10,8);self.btn_play=QPushButton(_tr(_D));self.btn_play.setObjectName('primary');self.btn_play.clicked.connect(self.toggle_play);B.addWidget(self.btn_play);B.addWidget(self._label(_tr('Duración')));self.spin_end=QSpinBox();self.spin_end.setRange(2,100000);self.spin_end.valueChanged.connect(self._on_end);B.addWidget(self.spin_end);B.addStretch(1);self.info=QLabel('');self.info.setStyleSheet(f"color: {DIM};");B.addWidget(self.info);C.addWidget(G);self.split=QSplitter(Qt.Vertical);I=QWidget();D=QHBoxLayout(I);D.setContentsMargins(0,0,0,0);D.setSpacing(8);E=QFrame();E.setObjectName(F);J=QVBoxLayout(E);J.setContentsMargins(1,1,1,1);self.view_slot=E;self.slot_layout=J;D.addWidget(E,1);right=QFrame();right.setObjectName(F);right.setFixedWidth(230);A=QVBoxLayout(right);A.setContentsMargins(10,10,10,10);A.setSpacing(6);K=QLabel(_tr('Cámaras de la intro'));K.setObjectName('h2');A.addWidget(K);self.list=QListWidget();self.list.currentRowChanged.connect(self._on_row);A.addWidget(self.list);self.pose=QLabel('');self.pose.setStyleSheet(f"color: {DIM};");self.pose.setWordWrap(_B);A.addWidget(self.pose);A.addStretch(1);self.btn_key=QPushButton(_tr('Insertar keyframe  (I)'));self.btn_key.clicked.connect(self.insert_menu);A.addWidget(self.btn_key);self.btn_view=QPushButton(_tr('Vista de cámara  (0)'));self.btn_view.setCheckable(_B);A.addWidget(self.btn_view);D.addWidget(right);self.split.addWidget(I);H=QFrame();H.setObjectName(F);L=QVBoxLayout(H);L.setContentsMargins(8,6,8,6);self.timeline=Timeline();self.timeline.frame_changed.connect(self.set_frame);self.timeline.edit_started.connect(self.push_history);self.timeline.edited.connect(self._on_edit);self.timeline.selection_changed.connect(self._on_selection);L.addWidget(self.timeline);self.split.addWidget(H);self.split.setStretchFactor(0,1);self.split.setStretchFactor(1,0);self.split.setCollapsible(0,_C);self.split.setSizes([600,90]);self.split.splitterMoved.connect(self._on_split_moved);C.addWidget(self.split,1);self._user_split=_A;self.timeline.expand_changed.connect(self._on_expand)
		for(N,slot)in((QKeySequence('Ctrl+Z'),self.undo),(QKeySequence('Ctrl+Y'),self.redo),(QKeySequence('Ctrl+Shift+Z'),self.redo),(QKeySequence('Ctrl+C'),self.copy_keys),(QKeySequence('Ctrl+V'),self.paste_keys)):M=QShortcut(N,self);M.setContext(Qt.WidgetWithChildrenShortcut);M.activated.connect(slot)
		self._timer=QTimer(self);self._timer.timeout.connect(self._tick);self._quiet=_C
	def _on_split_moved(self,_pos,_idx):self._user_split=self.split.sizes()[1]
	def _on_expand(self):A=self.timeline.minimumHeight()+16;B=max(A,self._user_split or A);total=sum(self.split.sizes());self.split.setSizes([max(120,total-B),B])
	def _label(self,texto):lab=QLabel(texto);lab.setStyleSheet(f"color: {DIM};");return lab
	def take_view(self,widget):
		A=widget
		if A.parent()is not self.view_slot:self.slot_layout.addWidget(A)
	def load(self,cameras,scale):
		A=cameras;self.cameras=A;self.scale=max(5e1,scale);self._undo=[];self._redo=[];self.stop();self._quiet=_B;self.list.clear()
		for B in A:self.list.addItem(QListWidgetItem(B.name))
		self._quiet=_C;self.current=0 if A else-1
		if A:self.list.setCurrentRow(0)
		else:self.timeline.set_camera(_A)
		self._refresh()
	def camera(self):
		if 0<=self.current<len(self.cameras):return self.cameras[self.current]
	def _on_row(self,row):
		if self._quiet:return
		self.current=row;self._undo=[];self._redo=[];self._refresh()
	def _refresh(self):
		A=self.camera();self.timeline.set_camera(A);self._quiet=_B;self.spin_end.setEnabled(A is not _A)
		if A is not _A:self.spin_end.setValue(int(A.frame_end)+1)
		self._quiet=_C;self._update_info();self.pose_changed.emit()
	def _update_info(self):
		A=self.camera()
		if A is _A:self.info.setText('');self.pose.setText('');return
		claves=sum(len(v)for v in A.channels.values());self.info.setText(_tr('{0} claves · {1} fotogramas con clave').format(claves,len(A.frames())));pos,B=A.pose(self.timeline.frame);self.pose.setText(_tr('Posición')+'  '+', '.join(f"{v:.0f}"for v in pos)+'\n'+_tr(_E)+'  '+', '.join(f"{np.degrees(v):.1f}°"for v in B))
	def set_frame(self,frame):self.timeline.set_frame(frame);self.override=_A;self._update_info();self.pose_changed.emit()
	def set_override(self,pos,rot):self.override=list(pos),list(rot);self._update_info();self.timeline.update()
	def _on_end(self,value):
		A=self.camera()
		if A is _A or self._quiet:return
		A.frame_end=float(max(1,value-1));A.dirty=_B;self.timeline.update();self.camera_dirty.emit()
	def _on_selection(self,_n):self.timeline.update()
	def _on_edit(self):
		A=self.camera()
		if A is not _A:A.dirty=_B
		self._update_info();self.camera_dirty.emit();self.pose_changed.emit()
	def push_history(self):
		A=self.camera()
		if A is _A:return
		self._undo.append(A.copy_channels())
		if len(self._undo)>80:self._undo.pop(0)
		self._redo=[]
	def undo(self):
		A=self.camera()
		if A is _A or not self._undo:return
		self._redo.append(A.copy_channels());A.restore(self._undo.pop());self.timeline.selected=set();self._on_edit();self.timeline.update()
	def redo(self):
		A=self.camera()
		if A is _A or not self._redo:return
		self._undo.append(A.copy_channels());A.restore(self._redo.pop());self.timeline.selected=set();self._on_edit();self.timeline.update()
	def toggle_play(self):self.stop()if self.playing else self.play()
	def play(self):
		if self.camera()is _A:return
		self.playing=_B;self.btn_play.setText(_tr('Pausar  (Espacio)'));self._timer.start(int(1000/FPS))
	def stop(self):self.playing=_C;self.btn_play.setText(_tr(_D));self._timer.stop()
	def _tick(self):
		B=self.camera()
		if B is _A:self.stop();return
		A=self.timeline.frame+1
		if A>B.frame_end:A=0
		self.set_frame(A)
	def insert_menu(self):
		B=self.camera()
		if B is _A:return
		A=QMenu(self);A.addAction(_tr('Locación'),lambda:self.insert_key(_B,_C));A.addAction(_tr(_E),lambda:self.insert_key(_C,_B));A.addAction(_tr('Locación y rotación'),lambda:self.insert_key(_B,_B));A.exec_(QCursor.pos())
	def insert_key(self,loc,rot):
		A=self.camera()
		if A is _A:return
		self.push_history();B=self.timeline.frame;pos,C=self.current_pose()
		if loc:
			for i in range(3):A.insert(i,B,pos[i])
		if rot:
			C=cman.euler_cercano(C,self._ref_rotacion(A,B))
			for i in range(3):A.insert(i+3,B,C[i])
		self._on_edit();self.timeline.update()
	def _ref_rotacion(self,cam,frame):
		A,dist=_A,_A
		for i in range(3,6):
			for k in cam.keys(i):
				B=abs(k.frame-frame)
				if B>=.5 and(dist is _A or B<dist):A,dist=k.frame,B
		if A is _A:return
		return[cam.value_at(i,A)for i in range(3,6)]
	def current_pose(self):
		A=self.camera()
		if A is _A:return[.0]*3,[.0]*3
		if self.override is not _A:return list(self.override[0]),list(self.override[1])
		return A.pose(self.timeline.frame)
	def gizmo_arrays(self):
		A,B=[],[]
		for(i,C)in enumerate(self.cameras):pos,D=self.current_pose()if i==self.current else C.pose(self.timeline.frame);E=cman.gizmo_lines(pos,D,self.scale);(B if i==self.current else A).extend(E)
		return np.asarray(A,dtype=np.float32)if A else _A,np.asarray(B,dtype=np.float32)if B else _A
	def view_pose(self):
		if self.camera()is _A:return
		pos,A=self.current_pose();return cman.view_basis(pos,A)
	def copy_keys(self):
		C=self.camera()
		if C is _A or not self.timeline.selected:return
		base=min(f for(A,f)in self.timeline.selected);A=[]
		for(B,k)in self.timeline._keys():
			if(B,round(k.frame))in self.timeline.selected:A.append((B,round(k.frame)-base,k.value,k.flags))
		self.clipboard=A
	def paste_keys(self):
		A=self.camera()
		if A is _A or not self.clipboard:return
		self.push_history();D=self.timeline.frame;B=set()
		for(C,E,value,flags)in self.clipboard:k=A.insert(C,D+E,value);k.flags=flags;B.add((C,round(k.frame)))
		self.timeline.selected=B;self._on_edit();self.timeline.update()
