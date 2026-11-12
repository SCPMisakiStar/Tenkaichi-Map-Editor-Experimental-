_F='eje'
_E=False
_D=True
_C=.0
_B=1.
_A=None
import math,time,numpy as np
from PyQt5.QtCore import Qt,QPoint,QPointF,QRectF,pyqtSignal
from PyQt5.QtGui import QColor,QPainter,QPen,QBrush,QPixmap,QCursor
from PyQt5.QtWidgets import QWidget,QApplication
from..core.displaylist import raw_to_unit,unit_to_raw
from..core.idioma import t as _tr
from.theme import GOLD,STEEL,LINE
HANDLE=4.
PICK=9.
class UVCanvas(QWidget):
	changed=pyqtSignal(list);status=pyqtSignal(str);selection_changed=pyqtSignal(int)
	def __init__(self,parent=_A):super().__init__(parent);self.setFocusPolicy(Qt.StrongFocus);self.setMouseTracking(_D);self.setMinimumSize(320,320);self.tex=_A;self.tex_size=128,128;self.flotante=_E;self.points=[];self.edges=[];self.groups=[];self.selected=set();self._ultima_a=_C;self.show_tile=_D;self.scale=3e2;self.origin=np.zeros(2,dtype=np.float64);self._drag=_A;self._box=_A;self._last=QPoint();self._moved=_E;self.mode=_A;self.eje=_A;self._mode_base=_A;self._mode_origin=_A;self._mode_cur=_A;self._pivot=_A;self._undo=[];self._redo=[];self._tile_cache=0,_A
	def clear(self):self.points=[];self.edges=[];self.groups=[];self.selected=set();self.tex=_A;self.mode=_A;self._undo=[];self._redo=[];self.update()
	def load_part(self,part,image,tex_size,flotante=_E):
		self.flotante=bool(flotante);self.tex=QPixmap.fromImage(image)if image is not _A else _A;self.tex_size=tex_size;self.points=[];self.edges=[];self.groups=[];self.selected=set();self._drag=_A;self._box=_A;self.mode=_A;self._undo=[];self._redo=[];raw=[]
		for s in part.dl.strips:
			base=len(raw)
			for v in s.vertices:raw.append([v.offset,v.raw_uv[0],v.raw_uv[1],v.raw_pos])
			for(a,b,D)in s.triangles():self.edges.append((base+a,base+b));self.edges.append((base+b,base+D));self.edges.append((base+D,base+a))
		B={};C=[]
		for(E,F,G,pos)in raw:
			key=F,G,pos
			if key in B:A=B[key];self.groups[A].append(E)
			else:A=len(self.points);B[key]=A;self.points.append([F,G]);self.groups.append([E])
			C.append(A)
		self.edges=sorted({tuple(sorted((C[a],C[b])))for(a,b)in self.edges});self.selected=set();self.frame_all();self.selection_changed.emit(0)
	def _unit(self,crudo):return float(crudo)if self.flotante else raw_to_unit(crudo)
	def _crudo(self,unidad):A=unidad;return float(A)if self.flotante else unit_to_raw(A)
	def uv_of(self,i):A,B=self.points[i];return self._unit(A),self._unit(B)
	def to_screen(self,uv):x=(uv[0]-self.origin[0])*self.scale+self.width()*.5;y=(uv[1]-self.origin[1])*self.scale+self.height()*.5;return QPointF(x,y)
	def to_uv(self,pos):x=(pos.x()-self.width()*.5)/self.scale+self.origin[0];y=(pos.y()-self.height()*.5)/self.scale+self.origin[1];return np.array([x,y],dtype=np.float64)
	def frame_all(self):
		if not self.points:self.origin=np.array([.5,.5]);self.scale=min(self.width(),self.height())*.7;self.update();return
		C=np.array([self.uv_of(i)for i in range(len(self.points))]);A,B=C.min(axis=0),C.max(axis=0);A=np.minimum(A,[_C,_C]);B=np.maximum(B,[_B,_B]);span=np.maximum(B-A,.001);self.origin=(A+B)*.5;self.scale=.85*min(self.width()/span[0],self.height()/span[1]);self.update()
	def frame_selection(self):
		if not self.selected:self.frame_all();return
		A=np.array([self.uv_of(i)for i in sorted(self.selected)]);B,C=A.min(axis=0),A.max(axis=0);span=np.maximum(C-B,.05);self.origin=(B+C)*.5;self.scale=.7*min(self.width()/span[0],self.height()/span[1]);self.update()
	def select_all(self,deseleccionar=_A):
		A=deseleccionar
		if A is _A:B=time.monotonic();A=B-self._ultima_a<.45 and bool(self.selected);self._ultima_a=B
		self.selected=set()if A else set(range(len(self.points)));self.selection_changed.emit(len(self.selected));self.report();self.update()
	def snapshot(self):return[list(p)for p in self.points]
	def push_history(self):
		self._undo.append(self.snapshot())
		if len(self._undo)>100:self._undo.pop(0)
		self._redo=[]
	def undo(self):
		if not self._undo:self.status.emit(_tr('Nada que deshacer'));return
		self._redo.append(self.snapshot());self.points=self._undo.pop();self._emit_all();self.update()
	def redo(self):
		if not self._redo:self.status.emit(_tr('Nada que rehacer'));return
		self._undo.append(self.snapshot());self.points=self._redo.pop();self._emit_all();self.update()
	def _emit_all(self):
		A=[]
		for(i,(B,C))in enumerate(self.points):
			for D in self.groups[i]:A.append((D,B,C))
		if A:self.changed.emit(A)
		self.report()
	def start_mode(self,mode):
		if not self.selected or self.mode is not _A:return
		self.mode=mode;self.eje=_A;self.push_history();self._mode_base={i:list(self.points[i])for i in self.selected};self._pivot=self._selection_center();self._mode_origin=self.to_uv(QPointF(self.mapFromGlobal(QCursor.pos())));self.setMouseTracking(_D);self._report_mode()
	def _selection_center(self):A=np.array([self.uv_of(i)for i in sorted(self.selected)]);return A.mean(axis=0)
	def _report_mode(self):
		B=' · ';label={'g':_tr('Mover'),'r':_tr('Rotar'),'s':_tr('Escalar')}[self.mode];A=''
		if getattr(self,_F,_A)==0:A=B+_tr('solo horizontal')
		elif getattr(self,_F,_A)==1:A=B+_tr('solo vertical')
		self.status.emit(label+A+B+_tr('clic izquierdo aplica · clic derecho cancela'))
	def _apply_mode(self,cur):
		B=cur;G=self._mode_base
		if G is _A:return
		self._mode_cur=B;A=self._pivot;D=getattr(self,_F,_A)
		if self.mode=='g':
			delta=B-self._mode_origin
			if D==0:delta=np.array([delta[0],_C])
			elif D==1:delta=np.array([_C,delta[1]])
		elif self.mode=='r':N=math.atan2(self._mode_origin[1]-A[1],self._mode_origin[0]-A[0]);O=math.atan2(B[1]-A[1],B[0]-A[0]);H=O-N;I,J=math.cos(H),math.sin(H)
		else:K=np.linalg.norm(self._mode_origin-A);P=np.linalg.norm(B-A);L=P/K if K>1e-06 else _B
		for(i,base)in G.items():
			E=self._unit(base[0]);F=self._unit(base[1])
			if self.mode=='g':C,v=E+delta[0],F+delta[1]
			elif self.mode=='r':dx,M=E-A[0],F-A[1];C=A[0]+dx*I-M*J;v=A[1]+dx*J+M*I
			else:Q=L if D!=1 else _B;R=L if D!=0 else _B;C=A[0]+(E-A[0])*Q;v=A[1]+(F-A[1])*R
			C,v=self._snap(C,v);self.points[i]=[self._crudo(C),self._crudo(v)]
		self._emit_all();self.update()
	def confirm_mode(self):self.mode=_A;self.eje=_A;self._mode_base=_A;self._mode_cur=_A;self.report();self.update()
	def cancel_mode(self):
		if self._mode_base:
			for(i,base)in self._mode_base.items():self.points[i]=list(base)
		if self._undo:self._undo.pop()
		self.mode=_A;self.eje=_A;self._mode_base=_A;self._mode_cur=_A;self._emit_all();self.update()
	def paintEvent(self,_ev):
		A=QPainter(self);A.fillRect(self.rect(),QColor('#141518'))
		if not self.points:A.setPen(QColor(STEEL));A.drawText(self.rect(),Qt.AlignCenter,'Selecciona una parte del mapa para editar sus UV');return
		A.setRenderHint(QPainter.Antialiasing);self._draw_texture(A);self._draw_grid(A);self._draw_mesh(A);self._draw_pivot(A)
		if self._box is not _A:A.setPen(QPen(QColor(GOLD),1,Qt.DashLine));A.setBrush(QBrush(QColor(222,160,1,40)));A.drawRect(QRectF(self._box[0],self._box[1]).normalized())
	def _tile_pixmap(self):
		size=max(1,int(round(self.scale)))
		if self._tile_cache[0]!=size or self._tile_cache[1]is _A:mode=Qt.FastTransformation if size<self.tex.width()else Qt.SmoothTransformation;self._tile_cache=size,self.tex.scaled(size,size,Qt.IgnoreAspectRatio,mode)
		return self._tile_cache[1]
	def _draw_texture(self,pt):
		A=pt
		if self.tex is _A or self.scale<.5:return
		C=self._tile_pixmap();B=self.to_screen((_C,_C));A.setOpacity(.35);A.setBrushOrigin(B);A.fillRect(self.rect(),QBrush(C));A.setBrushOrigin(QPointF(0,0));A.setOpacity(_B);D=self.to_screen((_B,_B));A.drawPixmap(QRectF(B,D),self.tex,QRectF(self.tex.rect()))
	def _draw_grid(self,pt):
		A=pt
		if not self.show_tile:return
		a=self.to_screen((_C,_C));b=self.to_screen((_B,_B));A.setPen(QPen(QColor(GOLD),1.2));A.setBrush(Qt.NoBrush);A.drawRect(QRectF(a,b));w,B=self.tex_size
		if self.scale/max(w,1)>=6:
			A.setPen(QPen(QColor(255,255,255,26),1))
			for i in range(1,w):x=self.to_screen((i/w,0)).x();A.drawLine(QPointF(x,a.y()),QPointF(x,b.y()))
			for i in range(1,B):y=self.to_screen((0,i/B)).y();A.drawLine(QPointF(a.x(),y),QPointF(b.x(),y))
	def _draw_pivot(self,pt):
		A=pt
		if self.mode not in('r','s')or self._pivot is _A:return
		p=self.to_screen(self._pivot);A.setPen(QPen(QColor(GOLD),1.2));A.setBrush(Qt.NoBrush);A.drawLine(QPointF(p.x()-7,p.y()),QPointF(p.x()+7,p.y()));A.drawLine(QPointF(p.x(),p.y()-7),QPointF(p.x(),p.y()+7));A.drawEllipse(p,4.,4.)
	def _draw_mesh(self,pt):
		A=pt;B=[self.to_screen(self.uv_of(i))for i in range(len(self.points))];A.setPen(QPen(QColor(90,200,255,170),1.1))
		for(a,b)in self.edges:A.drawLine(B[a],B[b])
		for(i,p)in enumerate(B):
			if i in self.selected:A.setPen(QPen(QColor(GOLD),1.4));A.setBrush(QBrush(QColor(GOLD)));A.drawEllipse(p,HANDLE,HANDLE)
			else:A.setPen(QPen(QColor(20,20,24),_B));A.setBrush(QBrush(QColor(230,230,230)));A.drawEllipse(p,HANDLE-1.2,HANDLE-1.2)
	def _hit(self,pos):
		best,dist=_A,PICK
		for i in range(len(self.points)):
			p=self.to_screen(self.uv_of(i));A=((p.x()-pos.x())**2+(p.y()-pos.y())**2)**.5
			if A<dist:best,dist=i,A
		return best
	def mousePressEvent(self,ev):
		A=ev;self._last=A.pos();self._moved=_E
		if self.mode is not _A:
			if A.button()==Qt.LeftButton:self.confirm_mode()
			elif A.button()==Qt.RightButton:self.cancel_mode()
			return
		if A.button()==Qt.LeftButton:
			B=self._hit(A.pos())
			if B is _A:
				if not A.modifiers()&Qt.ShiftModifier:self.selected=set();self.selection_changed.emit(0)
				self._box=QPointF(A.pos()),QPointF(A.pos())
			else:
				if A.modifiers()&Qt.ShiftModifier:self.selected^={B}
				elif B not in self.selected:self.selected={B}
				self.selection_changed.emit(len(self.selected));self._drag=self.to_uv(QPointF(A.pos()))
			self.update()
	def mouseMoveEvent(self,ev):
		A=ev
		if self.mode is not _A:self._apply_mode(self.to_uv(QPointF(A.pos())));self._last=A.pos();return
		delta=A.pos()-self._last
		if A.buttons()&(Qt.MiddleButton|Qt.RightButton):self.origin-=np.array([delta.x(),delta.y()])/self.scale;self._last=A.pos();self.update();return
		if self._box is not _A:self._box=self._box[0],QPointF(A.pos());self.update();return
		if self._drag is not _A and A.buttons()&Qt.LeftButton:
			B=self.to_uv(QPointF(A.pos()))
			if not self._moved:self.push_history()
			self._apply_move(B-self._drag);self._drag=B;self._moved=_D
		self._last=A.pos()
	def mouseReleaseEvent(self,ev):
		if self._box is not _A:
			A=QRectF(self._box[0],self._box[1]).normalized()
			if A.width()>3 or A.height()>3:
				for i in range(len(self.points)):
					if A.contains(self.to_screen(self.uv_of(i))):self.selected.add(i)
				self.selection_changed.emit(len(self.selected))
			self._box=_A;self.update()
		if self._drag is not _A and self._moved:self._emit()
		self._drag=_A
	def wheelEvent(self,ev):before=self.to_uv(QPointF(ev.pos()));self.scale=max(4.,self.scale*1.15**(ev.angleDelta().y()/12e1));after=self.to_uv(QPointF(ev.pos()));self.origin+=before-after;self.update()
	def keyPressEvent(self,ev):
		key=ev.key()
		if self.mode is not _A:
			if key==Qt.Key_Escape:self.cancel_mode()
			elif key in(Qt.Key_Return,Qt.Key_Enter):self.confirm_mode()
			elif key in(Qt.Key_X,Qt.Key_Y)and self.mode in('g','s'):A=0 if key==Qt.Key_X else 1;self.eje=_A if getattr(self,_F,_A)==A else A;self._apply_mode(self._mode_cur if self._mode_cur is not _A else self._mode_origin);self._report_mode()
			return
		step={Qt.Key_Left:(-1,0),Qt.Key_Right:(1,0),Qt.Key_Up:(0,-1),Qt.Key_Down:(0,1)}.get(key)
		if step and self.selected:B=10 if ev.modifiers()&Qt.ShiftModifier else 1;self.push_history();self._nudge(step[0]*B,step[1]*B)
		elif key==Qt.Key_A:self.select_all()
		elif key in(Qt.Key_G,Qt.Key_R,Qt.Key_S):self.start_mode({Qt.Key_G:'g',Qt.Key_R:'r',Qt.Key_S:'s'}[key])
		elif key in(Qt.Key_Period,Qt.Key_Home):self.frame_selection()if self.selected else self.frame_all()
	def _snap(self,u,v):w,A=self.tex_size;return round(u*w)/w,round(v*A)/A
	def _nudge(self,du,dv):
		w,B=self.tex_size
		for i in self.selected:C,D=self.points[i];A=self._unit(C)+du/max(w,1);v=self._unit(D)+dv/max(B,1);A,v=self._snap(A,v);self.points[i]=[self._crudo(A),self._crudo(v)]
		self._emit();self.update()
	def _apply_move(self,delta):
		for i in self.selected:A,B=self.points[i];C,v=self._snap(self._unit(A)+delta[0],self._unit(B)+delta[1]);self.points[i]=[self._crudo(C),self._crudo(v)]
		self.update()
	def _emit(self):
		A=[]
		for i in self.selected:
			B,C=self.points[i]
			for D in self.groups[i]:A.append((D,B,C))
		if A:self.changed.emit(A)
		self.report()
	def report(self):
		if not self.selected:self.status.emit(_tr('{0} puntos · toca uno para moverlo').format(len(self.points)));return
		w,A=self.tex_size
		if len(self.selected)==1:B,C=self.points[next(iter(self.selected))];x=self._unit(B)*w;y=self._unit(C)*A;self.status.emit(_tr('1 punto · píxel {0:.0f}, {1:.0f}').format(x,y))
		else:self.status.emit(_tr('{0} puntos seleccionados').format(len(self.selected)))
