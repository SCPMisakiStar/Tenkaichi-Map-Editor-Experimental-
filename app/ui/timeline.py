_D='#17181B'
_C=True
_B=False
_A=None
import time
from PyQt5.QtCore import Qt,QRectF,QPointF,pyqtSignal
from PyQt5.QtGui import QColor,QPainter,QPen,QBrush,QPolygonF
from PyQt5.QtWidgets import QWidget,QSizePolicy
from..core.cman import CHANNELS
from.theme import GOLD,DIM,LINE
from..core.idioma import t as _tr
LABELS=118
RULER=24
ROW=20
PICK=6.
class Timeline(QWidget):
	frame_changed=pyqtSignal(int);selection_changed=pyqtSignal(int);edit_started=pyqtSignal();edited=pyqtSignal();expand_changed=pyqtSignal()
	def __init__(A,parent=_A):super().__init__(parent);A.setFocusPolicy(Qt.StrongFocus);A.setMouseTracking(_C);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding);A.setMinimumHeight(RULER+ROW+10);A.cam=_A;A.frame=0;A.selected=set();A._box=_A;A._drag=_A;A._moved=_B;A._mode=_B;A._num='';A._base=_A;A._scrub=_B;A._duplicate=_B;A._pending=_A;A.expanded=_B;A.solo_lectura=_B;A.etiquetas=_A;A._ultima_a=.0
	def set_camera(A,cam):A.cam=cam;A.selected=set();A._mode=_B;A.selection_changed.emit(0);A.update()
	def rows(A):return 7 if A.expanded else 1
	def sizeHint(A):from PyQt5.QtCore import QSize;return QSize(600,RULER+ROW*A.rows()+10)
	def toggle_expand(A):A.expanded=not A.expanded;A.setMinimumHeight(RULER+ROW*A.rows()+10);A.updateGeometry();A.expand_changed.emit();A.update()
	def total(A):return max(1,int(A.cam.frame_end)if A.cam else 1)
	def x_of(A,frame):ancho=max(1,A.width()-LABELS-24);return LABELS+12+ancho*frame/A.total()
	def frame_of(A,x):ancho=max(1,A.width()-LABELS-24);return max(0,min(A.total(),round((x-LABELS-12)*A.total()/ancho)))
	def y_of(A,row):return RULER+ROW*row+ROW/2
	def _keys(A):
		if A.cam is _A:return[]
		out=[]
		for B in range(6):
			for C in A.cam.keys(B):out.append((B,C))
		return out
	def paintEvent(A,_ev):
		B=QPainter(A);B.fillRect(A.rect(),QColor(_D))
		if A.cam is _A:B.setPen(QColor(DIM));B.drawText(A.rect(),Qt.AlignCenter,'Sin cámara cargada');return
		B.setRenderHint(QPainter.Antialiasing);A._draw_rows(B);A._draw_ruler(B);A._draw_keys(B);A._draw_playhead(B)
		if A._box is not _A:B.setPen(QPen(QColor(GOLD),1,Qt.DashLine));B.setBrush(QBrush(QColor(222,160,1,40)));B.drawRect(QRectF(A._box[0],A._box[1]).normalized())
	def _draw_rows(C,pt):
		A=pt
		for D in range(C.rows()):
			B=RULER+ROW*D
			if D%2:A.fillRect(QRectF(0,B,C.width(),ROW),QColor('#1C1D21'))
			A.setPen(QColor(DIM if D else GOLD));E=C.etiquetas or CHANNELS;F=_tr('Animación')if D==0 else'   '+_tr(E[D-1]);A.drawText(QRectF(20,B,LABELS-24,ROW),Qt.AlignVCenter|Qt.AlignLeft,F)
		A.setPen(QColor(GOLD));A.setBrush(QColor(GOLD));B=RULER+ROW/2
		if C.expanded:A.drawPolygon(QPolygonF([QPointF(6,B-3),QPointF(14,B-3),QPointF(10,B+3)]))
		else:A.drawPolygon(QPolygonF([QPointF(7,B-4),QPointF(13,B),QPointF(7,B+4)]))
		A.setPen(QColor(LINE));A.drawLine(LABELS,RULER,LABELS,C.height())
	def _step(A):
		ancho=max(1,A.width()-LABELS-24)
		for B in(1,2,5,10,20,50,100,200,500,1000,2000,5000):
			if ancho*B/A.total()>=58:return B
		return 10000
	def _draw_ruler(A,pt):
		pt.fillRect(QRectF(0,0,A.width(),RULER),QColor('#1E1F23'));C=A.total();E=A._step();F=[1,C+1];B=E
		while B<=C:
			if abs(A.x_of(B-1)-A.x_of(0))>34 and abs(A.x_of(B-1)-A.x_of(C))>34:F.append(B)
			B+=E
		pt.setPen(QColor(DIM))
		for B in sorted(set(F)):D=A.x_of(B-1);pt.drawLine(QPointF(D,RULER-6),QPointF(D,RULER));pt.drawText(QRectF(D-24,2,48,RULER-8),Qt.AlignCenter,str(B))
	def _draw_keys(A,pt):
		D={}
		for(E,B)in A._keys():
			C=(E,round(B.frame))in A.selected
			if A.expanded:A._diamond(pt,A.x_of(B.frame),A.y_of(E+1),C)
			D[round(B.frame)]=D.get(round(B.frame),_B)or C
		for(F,C)in D.items():A._diamond(pt,A.x_of(F),A.y_of(0),C)
	def _diamond(C,pt,x,y,sel):A=5.;B=QPolygonF([QPointF(x,y-A),QPointF(x+A,y),QPointF(x,y+A),QPointF(x-A,y)]);pt.setPen(QPen(QColor('#101114'),1.));pt.setBrush(QBrush(QColor(GOLD)if sel else QColor('#D6D6D6')));pt.drawPolygon(B)
	def _draw_playhead(B,pt):A=pt;C=B.x_of(B.frame);A.setPen(QPen(QColor(GOLD),1.4));A.drawLine(QPointF(C,0),QPointF(C,B.height()));A.setBrush(QBrush(QColor(GOLD)));A.setPen(Qt.NoPen);A.drawRect(QRectF(C-16,2,32,RULER-8));A.setPen(QColor(_D));A.drawText(QRectF(C-16,2,32,RULER-8),Qt.AlignCenter,str(B.frame+1))
	def _hit(A,pos):
		C,dist=_A,9.
		if A.expanded:
			for(D,B)in A._keys():
				F=A.x_of(B.frame);G=A.y_of(D+1);E=max(abs(F-pos.x()),abs(G-pos.y()))
				if E<dist:C,dist=(D,round(B.frame)),E
		if C is _A and abs(pos.y()-A.y_of(0))<9:
			for(D,B)in A._keys():
				if abs(A.x_of(B.frame)-pos.x())<7:return'todos',round(B.frame)
		return C
	def mousePressEvent(A,ev):
		B=ev
		if A.cam is _A:return
		A.setFocus()
		if A._mode:
			if B.button()==Qt.LeftButton:A._end_mode(_C)
			else:A._end_mode(_B)
			return
		if B.pos().x()<20 and B.pos().y()>=RULER and B.pos().y()<RULER+ROW:A.toggle_expand();return
		if B.pos().y()<RULER or B.pos().x()<LABELS:A._scrub=_C;A._set_frame(A.frame_of(B.pos().x()));return
		C=A._hit(B.pos());aditivo=bool(B.modifiers()&(Qt.ShiftModifier|Qt.ControlModifier))
		if C is _A:
			if not aditivo:A.selected=set();A.selection_changed.emit(0)
			A._box=QPointF(B.pos()),QPointF(B.pos())
		else:
			objetivo=A._expand(C)
			if aditivo:A.selected^=objetivo
			elif not objetivo&A.selected:A.selected=set(objetivo)
			A.selection_changed.emit(len(A.selected))
			if not A.solo_lectura:A._drag=A.frame_of(B.pos().x());A._moved=_B;A._duplicate=bool(B.modifiers()&Qt.AltModifier)
		A.update()
	def _expand(C,hit):
		A,B=hit
		if A=='todos':return{(C,round(A.frame))for(C,A)in C._keys()if round(A.frame)==B}
		return{(A,B)}
	def mouseMoveEvent(A,ev):
		B=ev
		if A.cam is _A:return
		if A._mode:
			if not A._num:A._apply_offset(A.frame_of(B.pos().x())-A._base[0])
			return
		if A._scrub:A._set_frame(A.frame_of(B.pos().x()));return
		if A._box is not _A:A._box=A._box[0],QPointF(B.pos());A.update();return
		if A._drag is not _A and B.buttons()&Qt.LeftButton:
			C=A.frame_of(B.pos().x())
			if C!=A._drag:
				if not A._moved:
					A.edit_started.emit()
					if A._duplicate:A._clone_selection()
					A._snapshot();A._moved=_C
				A._apply_offset(C-A._base[0])
	def mouseReleaseEvent(A,_ev):
		A._scrub=_B
		if A._box is not _A:
			D=QRectF(A._box[0],A._box[1]).normalized()
			for(B,C)in A._keys():
				E=B+1 if A.expanded else 0
				if D.contains(QPointF(A.x_of(C.frame),A.y_of(E))):A.selected.add((B,round(C.frame)))
			A._box=_A;A.selection_changed.emit(len(A.selected));A.update()
		if A._drag is not _A and A._moved:A.edited.emit()
		A._drag=_A
	def _clone_selection(A):
		C=[]
		for(B,D)in list(A._keys()):
			if(B,round(D.frame))in A.selected:E=D.copy();A.cam.channels[B].append(E);C.append((B,E))
		for B in A.cam.channels:A.cam.channels[B].sort(key=lambda x:x.frame)
		A._pending=C
	def _snapshot(A):
		D={}
		if A._pending:
			for(B,C)in A._pending:D.setdefault(B,[]).append(C)
			A._pending=_A
		else:
			for(B,C)in A._keys():
				if(B,round(C.frame))in A.selected:D.setdefault(B,[]).append(C)
		A._base=A._drag if A._drag is not _A else A.frame,{A:[(A,A.frame)for A in B]for(A,B)in D.items()}
	def _apply_offset(A,delta):
		if A._base is _A:return
		B=set()
		for(D,E)in A._base[1].items():
			for(C,F)in E:C.frame=max(.0,min(float(A.total()),F+delta));B.add((D,round(C.frame)))
		A.selected=B;A.update()
	def start_move(A):
		if A.cam is _A or not A.selected or A._mode or A.solo_lectura:return
		A.edit_started.emit();A._drag=A.frame;A._snapshot();A._mode=_C;A._num=''
	def _teclado_num(A,ev):
		B,C=ev.key(),ev.text()
		if B in(Qt.Key_Right,Qt.Key_Up,Qt.Key_Left,Qt.Key_Down):D=1 if B in(Qt.Key_Right,Qt.Key_Up)else-1;A._num=str(int(A._leer_num())+D)
		elif B==Qt.Key_Backspace:A._num=A._num[:-1]
		elif B==Qt.Key_Minus:A._num=A._num[1:]if A._num.startswith('-')else'-'+A._num
		elif C and C.isdigit():A._num+=C
		else:return
		A._apply_offset(int(A._leer_num()))
	def _leer_num(A):
		try:return int(A._num)if A._num not in('','-')else 0
		except ValueError:return 0
	def _end_mode(A,aplicar):
		if not aplicar and A._base is not _A:
			for(E,B)in A._base[1].items():
				for(C,D)in B:C.frame=D
		A._mode=_B;A._num='';A._drag=_A
		if aplicar:A.edited.emit()
		A.update()
	def delete_selected(A):
		if A.cam is _A or not A.selected or A.solo_lectura:return
		A.edit_started.emit();A.cam.remove(list(A.selected));A.selected=set();A.selection_changed.emit(0);A.edited.emit();A.update()
	def select_all(A,deseleccionar=_A):
		B=deseleccionar
		if A.cam is _A:return
		if B is _A:C=time.monotonic();B=C-A._ultima_a<.45 and bool(A.selected);A._ultima_a=C
		A.selected=set()if B else{(A,round(B.frame))for(A,B)in A._keys()};A.selection_changed.emit(len(A.selected));A.update()
	def _set_frame(A,frame):
		B=frame
		if B!=A.frame:A.frame=B;A.frame_changed.emit(B)
		A.update()
	def set_frame(A,frame):A.frame=max(0,min(A.total(),int(frame)));A.update()
	def keyPressEvent(A,ev):
		B=ev
		if A._mode:
			if B.key()==Qt.Key_Escape:A._end_mode(_B)
			elif B.key()in(Qt.Key_Return,Qt.Key_Enter):A._end_mode(_C)
			else:A._teclado_num(B)
			return
		if B.key()==Qt.Key_G:A.start_move()
		elif B.key()==Qt.Key_Delete:A.delete_selected()
		elif B.key()==Qt.Key_A:A.select_all()
		elif B.key()==Qt.Key_Left:A._set_frame(max(0,A.frame-1))
		elif B.key()==Qt.Key_Right:A._set_frame(min(A.total(),A.frame+1))
