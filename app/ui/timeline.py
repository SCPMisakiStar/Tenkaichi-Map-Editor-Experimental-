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
	def __init__(self,parent=_A):super().__init__(parent);self.setFocusPolicy(Qt.StrongFocus);self.setMouseTracking(_C);self.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding);self.setMinimumHeight(RULER+ROW+10);self.cam=_A;self.frame=0;self.selected=set();self._box=_A;self._drag=_A;self._moved=_B;self._mode=_B;self._num='';self._base=_A;self._scrub=_B;self._duplicate=_B;self._pending=_A;self.expanded=_B;self.solo_lectura=_B;self.etiquetas=_A;self._ultima_a=.0
	def set_camera(self,cam):self.cam=cam;self.selected=set();self._mode=_B;self.selection_changed.emit(0);self.update()
	def rows(self):return 7 if self.expanded else 1
	def sizeHint(self):from PyQt5.QtCore import QSize;return QSize(600,RULER+ROW*self.rows()+10)
	def toggle_expand(self):self.expanded=not self.expanded;self.setMinimumHeight(RULER+ROW*self.rows()+10);self.updateGeometry();self.expand_changed.emit();self.update()
	def total(self):return max(1,int(self.cam.frame_end)if self.cam else 1)
	def x_of(self,frame):ancho=max(1,self.width()-LABELS-24);return LABELS+12+ancho*frame/self.total()
	def frame_of(self,x):ancho=max(1,self.width()-LABELS-24);return max(0,min(self.total(),round((x-LABELS-12)*self.total()/ancho)))
	def y_of(self,row):return RULER+ROW*row+ROW/2
	def _keys(self):
		if self.cam is _A:return[]
		out=[]
		for A in range(6):
			for k in self.cam.keys(A):out.append((A,k))
		return out
	def paintEvent(self,_ev):
		A=QPainter(self);A.fillRect(self.rect(),QColor(_D))
		if self.cam is _A:A.setPen(QColor(DIM));A.drawText(self.rect(),Qt.AlignCenter,'Sin cámara cargada');return
		A.setRenderHint(QPainter.Antialiasing);self._draw_rows(A);self._draw_ruler(A);self._draw_keys(A);self._draw_playhead(A)
		if self._box is not _A:A.setPen(QPen(QColor(GOLD),1,Qt.DashLine));A.setBrush(QBrush(QColor(222,160,1,40)));A.drawRect(QRectF(self._box[0],self._box[1]).normalized())
	def _draw_rows(self,pt):
		A=pt
		for i in range(self.rows()):
			y=RULER+ROW*i
			if i%2:A.fillRect(QRectF(0,y,self.width(),ROW),QColor('#1C1D21'))
			A.setPen(QColor(DIM if i else GOLD));B=self.etiquetas or CHANNELS;C=_tr('Animación')if i==0 else'   '+_tr(B[i-1]);A.drawText(QRectF(20,y,LABELS-24,ROW),Qt.AlignVCenter|Qt.AlignLeft,C)
		A.setPen(QColor(GOLD));A.setBrush(QColor(GOLD));y=RULER+ROW/2
		if self.expanded:A.drawPolygon(QPolygonF([QPointF(6,y-3),QPointF(14,y-3),QPointF(10,y+3)]))
		else:A.drawPolygon(QPolygonF([QPointF(7,y-4),QPointF(13,y),QPointF(7,y+4)]))
		A.setPen(QColor(LINE));A.drawLine(LABELS,RULER,LABELS,self.height())
	def _step(self):
		ancho=max(1,self.width()-LABELS-24)
		for A in(1,2,5,10,20,50,100,200,500,1000,2000,5000):
			if ancho*A/self.total()>=58:return A
		return 10000
	def _draw_ruler(self,pt):
		pt.fillRect(QRectF(0,0,self.width(),RULER),QColor('#1E1F23'));total=self.total();B=self._step();C=[1,total+1];A=B
		while A<=total:
			if abs(self.x_of(A-1)-self.x_of(0))>34 and abs(self.x_of(A-1)-self.x_of(total))>34:C.append(A)
			A+=B
		pt.setPen(QColor(DIM))
		for A in sorted(set(C)):x=self.x_of(A-1);pt.drawLine(QPointF(x,RULER-6),QPointF(x,RULER));pt.drawText(QRectF(x-24,2,48,RULER-8),Qt.AlignCenter,str(A))
	def _draw_keys(self,pt):
		B={}
		for(C,k)in self._keys():
			A=(C,round(k.frame))in self.selected
			if self.expanded:self._diamond(pt,self.x_of(k.frame),self.y_of(C+1),A)
			B[round(k.frame)]=B.get(round(k.frame),_B)or A
		for(D,A)in B.items():self._diamond(pt,self.x_of(D),self.y_of(0),A)
	def _diamond(self,pt,x,y,sel):r=5.;A=QPolygonF([QPointF(x,y-r),QPointF(x+r,y),QPointF(x,y+r),QPointF(x-r,y)]);pt.setPen(QPen(QColor('#101114'),1.));pt.setBrush(QBrush(QColor(GOLD)if sel else QColor('#D6D6D6')));pt.drawPolygon(A)
	def _draw_playhead(self,pt):A=pt;x=self.x_of(self.frame);A.setPen(QPen(QColor(GOLD),1.4));A.drawLine(QPointF(x,0),QPointF(x,self.height()));A.setBrush(QBrush(QColor(GOLD)));A.setPen(Qt.NoPen);A.drawRect(QRectF(x-16,2,32,RULER-8));A.setPen(QColor(_D));A.drawText(QRectF(x-16,2,32,RULER-8),Qt.AlignCenter,str(self.frame+1))
	def _hit(self,pos):
		A,dist=_A,9.
		if self.expanded:
			for(B,k)in self._keys():
				x=self.x_of(k.frame);y=self.y_of(B+1);C=max(abs(x-pos.x()),abs(y-pos.y()))
				if C<dist:A,dist=(B,round(k.frame)),C
		if A is _A and abs(pos.y()-self.y_of(0))<9:
			for(B,k)in self._keys():
				if abs(self.x_of(k.frame)-pos.x())<7:return'todos',round(k.frame)
		return A
	def mousePressEvent(self,ev):
		A=ev
		if self.cam is _A:return
		self.setFocus()
		if self._mode:
			if A.button()==Qt.LeftButton:self._end_mode(_C)
			else:self._end_mode(_B)
			return
		if A.pos().x()<20 and A.pos().y()>=RULER and A.pos().y()<RULER+ROW:self.toggle_expand();return
		if A.pos().y()<RULER or A.pos().x()<LABELS:self._scrub=_C;self._set_frame(self.frame_of(A.pos().x()));return
		B=self._hit(A.pos());aditivo=bool(A.modifiers()&(Qt.ShiftModifier|Qt.ControlModifier))
		if B is _A:
			if not aditivo:self.selected=set();self.selection_changed.emit(0)
			self._box=QPointF(A.pos()),QPointF(A.pos())
		else:
			objetivo=self._expand(B)
			if aditivo:self.selected^=objetivo
			elif not objetivo&self.selected:self.selected=set(objetivo)
			self.selection_changed.emit(len(self.selected))
			if not self.solo_lectura:self._drag=self.frame_of(A.pos().x());self._moved=_B;self._duplicate=bool(A.modifiers()&Qt.AltModifier)
		self.update()
	def _expand(self,hit):
		A,B=hit
		if A=='todos':return{(A,round(k.frame))for(A,k)in self._keys()if round(k.frame)==B}
		return{(A,B)}
	def mouseMoveEvent(self,ev):
		A=ev
		if self.cam is _A:return
		if self._mode:
			if not self._num:self._apply_offset(self.frame_of(A.pos().x())-self._base[0])
			return
		if self._scrub:self._set_frame(self.frame_of(A.pos().x()));return
		if self._box is not _A:self._box=self._box[0],QPointF(A.pos());self.update();return
		if self._drag is not _A and A.buttons()&Qt.LeftButton:
			B=self.frame_of(A.pos().x())
			if B!=self._drag:
				if not self._moved:
					self.edit_started.emit()
					if self._duplicate:self._clone_selection()
					self._snapshot();self._moved=_C
				self._apply_offset(B-self._base[0])
	def mouseReleaseEvent(self,_ev):
		self._scrub=_B
		if self._box is not _A:
			B=QRectF(self._box[0],self._box[1]).normalized()
			for(A,k)in self._keys():
				C=A+1 if self.expanded else 0
				if B.contains(QPointF(self.x_of(k.frame),self.y_of(C))):self.selected.add((A,round(k.frame)))
			self._box=_A;self.selection_changed.emit(len(self.selected));self.update()
		if self._drag is not _A and self._moved:self.edited.emit()
		self._drag=_A
	def _clone_selection(self):
		B=[]
		for(A,k)in list(self._keys()):
			if(A,round(k.frame))in self.selected:C=k.copy();self.cam.channels[A].append(C);B.append((A,C))
		for A in self.cam.channels:self.cam.channels[A].sort(key=lambda x:x.frame)
		self._pending=B
	def _snapshot(self):
		B={}
		if self._pending:
			for(A,k)in self._pending:B.setdefault(A,[]).append(k)
			self._pending=_A
		else:
			for(A,k)in self._keys():
				if(A,round(k.frame))in self.selected:B.setdefault(A,[]).append(k)
		self._base=self._drag if self._drag is not _A else self.frame,{A:[(k,k.frame)for k in B]for(A,B)in B.items()}
	def _apply_offset(self,delta):
		if self._base is _A:return
		A=set()
		for(B,C)in self._base[1].items():
			for(k,D)in C:k.frame=max(.0,min(float(self.total()),D+delta));A.add((B,round(k.frame)))
		self.selected=A;self.update()
	def start_move(self):
		if self.cam is _A or not self.selected or self._mode or self.solo_lectura:return
		self.edit_started.emit();self._drag=self.frame;self._snapshot();self._mode=_C;self._num=''
	def _teclado_num(self,ev):
		k,A=ev.key(),ev.text()
		if k in(Qt.Key_Right,Qt.Key_Up,Qt.Key_Left,Qt.Key_Down):B=1 if k in(Qt.Key_Right,Qt.Key_Up)else-1;self._num=str(int(self._leer_num())+B)
		elif k==Qt.Key_Backspace:self._num=self._num[:-1]
		elif k==Qt.Key_Minus:self._num=self._num[1:]if self._num.startswith('-')else'-'+self._num
		elif A and A.isdigit():self._num+=A
		else:return
		self._apply_offset(int(self._leer_num()))
	def _leer_num(self):
		try:return int(self._num)if self._num not in('','-')else 0
		except ValueError:return 0
	def _end_mode(self,aplicar):
		if not aplicar and self._base is not _A:
			for(C,A)in self._base[1].items():
				for(k,B)in A:k.frame=B
		self._mode=_B;self._num='';self._drag=_A
		if aplicar:self.edited.emit()
		self.update()
	def delete_selected(self):
		if self.cam is _A or not self.selected or self.solo_lectura:return
		self.edit_started.emit();self.cam.remove(list(self.selected));self.selected=set();self.selection_changed.emit(0);self.edited.emit();self.update()
	def select_all(self,deseleccionar=_A):
		A=deseleccionar
		if self.cam is _A:return
		if A is _A:B=time.monotonic();A=B-self._ultima_a<.45 and bool(self.selected);self._ultima_a=B
		self.selected=set()if A else{(A,round(k.frame))for(A,k)in self._keys()};self.selection_changed.emit(len(self.selected));self.update()
	def _set_frame(self,frame):
		A=frame
		if A!=self.frame:self.frame=A;self.frame_changed.emit(A)
		self.update()
	def set_frame(self,frame):self.frame=max(0,min(self.total(),int(frame)));self.update()
	def keyPressEvent(self,ev):
		A=ev
		if self._mode:
			if A.key()==Qt.Key_Escape:self._end_mode(_B)
			elif A.key()in(Qt.Key_Return,Qt.Key_Enter):self._end_mode(_C)
			else:self._teclado_num(A)
			return
		if A.key()==Qt.Key_G:self.start_move()
		elif A.key()==Qt.Key_Delete:self.delete_selected()
		elif A.key()==Qt.Key_A:self.select_all()
		elif A.key()==Qt.Key_Left:self._set_frame(max(0,self.frame-1))
		elif A.key()==Qt.Key_Right:self._set_frame(min(self.total(),self.frame+1))
