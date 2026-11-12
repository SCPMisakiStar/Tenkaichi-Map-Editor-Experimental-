_A='Sin parte seleccionada'
from PyQt5.QtCore import Qt,pyqtSignal
from PyQt5.QtGui import QKeySequence
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,QPushButton,QCheckBox,QShortcut,QSplitter
from.uv_canvas import UVCanvas
from.widgets import Hint
from.theme import DIM
from..core.idioma import t as _tr
class UVTab(QWidget):
	uv_edited=pyqtSignal(list)
	def __init__(self,parent=None):
		G='panel';super().__init__(parent);D=QHBoxLayout(self);D.setContentsMargins(0,0,0,0);self.split=QSplitter(Qt.Horizontal);D.addWidget(self.split);left=QFrame();left.setObjectName(G);A=QVBoxLayout(left);A.setContentsMargins(10,10,10,10);A.setSpacing(8);B=QHBoxLayout();self.title=QLabel(_tr(_A));self.title.setObjectName('h2');B.addWidget(self.title);B.addStretch(1);self.chk_tile=QCheckBox(_tr('Cuadrícula'));self.chk_tile.setChecked(True);B.addWidget(self.chk_tile);A.addLayout(B);self.canvas=UVCanvas();A.addWidget(self.canvas,1);self.status=QLabel('');self.status.setStyleSheet(f"color: {DIM};");A.addWidget(self.status);self.split.addWidget(left);right=QFrame();right.setObjectName(G);C=QVBoxLayout(right);C.setContentsMargins(10,10,10,10);C.setSpacing(8);E=QLabel(_tr('Vista del mapa'));E.setObjectName('h2');C.addWidget(E);self.view_slot=QFrame();self.view_slot.setObjectName('card');self.slot_layout=QVBoxLayout(self.view_slot);self.slot_layout.setContentsMargins(1,1,1,1);C.addWidget(self.view_slot,1);self.split.addWidget(right);self.split.setStretchFactor(0,3);self.split.setStretchFactor(1,2);self.split.setSizes([780,500]);self.chk_tile.stateChanged.connect(self._on_tile)
		for(H,slot)in((QKeySequence('Ctrl+Z'),self.canvas.undo),(QKeySequence('Ctrl+Y'),self.canvas.redo),(QKeySequence('Ctrl+Shift+Z'),self.canvas.redo)):F=QShortcut(H,self);F.setContext(Qt.WidgetWithChildrenShortcut);F.activated.connect(slot)
		self.canvas.status.connect(self.status.setText);self.canvas.changed.connect(self.uv_edited.emit)
	def _on_tile(self,state):self.canvas.show_tile=bool(state);self.canvas.update()
	def take_view(self,widget):
		A=widget
		if A.parent()is not self.view_slot:self.slot_layout.addWidget(A)
	def load_part(self,name,part,image,tex_size,flotante=False):A=tex_size;self.title.setText(_tr('{0}   ·   textura {1}   ·   {2}×{3}').format(name,part.tex_index,A[0],A[1]));self.canvas.load_part(part,image,A,flotante);self.canvas.report()
	def clear(self):self.title.setText(_tr(_A));self.canvas.clear();self.status.setText('')
