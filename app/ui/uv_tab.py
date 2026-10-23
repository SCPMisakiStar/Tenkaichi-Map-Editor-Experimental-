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
	def __init__(A,parent=None):
		J='panel';super().__init__(parent);G=QHBoxLayout(A);G.setContentsMargins(0,0,0,0);A.split=QSplitter(Qt.Horizontal);G.addWidget(A.split);E=QFrame();E.setObjectName(J);B=QVBoxLayout(E);B.setContentsMargins(10,10,10,10);B.setSpacing(8);C=QHBoxLayout();A.title=QLabel(_tr(_A));A.title.setObjectName('h2');C.addWidget(A.title);C.addStretch(1);A.chk_tile=QCheckBox(_tr('Cuadrícula'));A.chk_tile.setChecked(True);C.addWidget(A.chk_tile);B.addLayout(C);A.canvas=UVCanvas();B.addWidget(A.canvas,1);A.status=QLabel('');A.status.setStyleSheet(f"color: {DIM};");B.addWidget(A.status);A.split.addWidget(E);F=QFrame();F.setObjectName(J);D=QVBoxLayout(F);D.setContentsMargins(10,10,10,10);D.setSpacing(8);H=QLabel(_tr('Vista del mapa'));H.setObjectName('h2');D.addWidget(H);A.view_slot=QFrame();A.view_slot.setObjectName('card');A.slot_layout=QVBoxLayout(A.view_slot);A.slot_layout.setContentsMargins(1,1,1,1);D.addWidget(A.view_slot,1);A.split.addWidget(F);A.split.setStretchFactor(0,3);A.split.setStretchFactor(1,2);A.split.setSizes([780,500]);A.chk_tile.stateChanged.connect(A._on_tile)
		for(K,slot)in((QKeySequence('Ctrl+Z'),A.canvas.undo),(QKeySequence('Ctrl+Y'),A.canvas.redo),(QKeySequence('Ctrl+Shift+Z'),A.canvas.redo)):I=QShortcut(K,A);I.setContext(Qt.WidgetWithChildrenShortcut);I.activated.connect(slot)
		A.canvas.status.connect(A.status.setText);A.canvas.changed.connect(A.uv_edited.emit)
	def _on_tile(A,state):A.canvas.show_tile=bool(state);A.canvas.update()
	def take_view(A,widget):
		B=widget
		if B.parent()is not A.view_slot:A.slot_layout.addWidget(B)
	def load_part(A,name,part,image,tex_size,flotante=False):B=tex_size;A.title.setText(_tr('{0}   ·   textura {1}   ·   {2}×{3}').format(name,part.tex_index,B[0],B[1]));A.canvas.load_part(part,image,B,flotante);A.canvas.report()
	def clear(A):A.title.setText(_tr(_A));A.canvas.clear();A.status.setText('')
