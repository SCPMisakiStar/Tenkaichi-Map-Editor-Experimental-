_D=1.
_C=False
_B=True
_A=None
import numpy as np
from PyQt5.QtCore import Qt,QRectF,QPointF,QPoint,pyqtSignal
from PyQt5.QtGui import QColor,QPainter,QPen,QBrush,QImage,QPolygonF,QKeySequence
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,QListWidget,QListWidgetItem,QSpinBox,QSlider,QCheckBox,QShortcut,QSizePolicy,QAbstractItemView
from..core import zones
from.theme import DIM,GOLD
from..core.idioma import t as _tr
BRUSH_MAX=16
ZOOM_MIN=.5
ZOOM_MAX=24.
def _dark_text(rgb):A=rgb;return .299*A[0]+.587*A[1]+.114*A[2]>140
class ZoneCanvas(QWidget):
	edited=pyqtSignal();stroke=pyqtSignal();hovered=pyqtSignal(int,int,int);brush_changed=pyqtSignal(int)
	def __init__(self,parent=_A):super().__init__(parent);self.setFocusPolicy(Qt.StrongFocus);self.setMouseTracking(_B);self.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding);self.grid=_A;self.colors=[];self.mask=_A;self.area=0,0,zones.SIDE,zones.SIDE;self.value=0;self.brush=1;self.background=_A;self.bounds=_A;self.show_zones=_B;self.show_outline=_C;self.show_grid=_B;self.opacity=_D;self.zoom=_D;self.pan=[.0,.0];self._painting=_C;self._panning=_C;self._sizing=_C;self._last=QPoint();self._size_ref=0;self._cursor=_A
	def load(self,grid,colors,background,bounds,area_world):self.grid=grid;self.colors=colors;self.background=background;self.bounds=bounds;self.zoom=_D;self.pan=[.0,.0];self._cursor=_A;self._build_mask(area_world);self.update()
	def _build_mask(self,area_world):
		B=area_world;self.mask=np.zeros((zones.SIDE,zones.SIDE),dtype=bool);self.area=0,0,zones.SIDE,zones.SIDE
		if not B:self.mask[:,:]=_B;return
		F,G,H,I=B
		for C in range(zones.SIDE):
			for col in range(zones.SIDE):
				J,K,L,M=zones.cell_to_world(col,C)
				if L>F and J<H and M>G and K<I:self.mask[C][col]=_B
		A=np.argwhere(self.mask)
		if not len(A):self.mask[:,:]=_B;return
		D,E=A.min(axis=0);N,O=A.max(axis=0);self.area=int(E),int(D),int(O-E+1),int(N-D+1)
	def _geom(self):C,D,A,B=self.area;base=min((self.width()-8)/max(A,1),(self.height()-8)/max(B,1));lado=base*self.zoom;ancho,E=lado*A,lado*B;return C,D,A,B,lado,(self.width()-ancho)/2+self.pan[0],(self.height()-E)/2+self.pan[1]
	def _cell(self,pos):
		B,C,F,G,lado,D,E=self._geom()
		if lado<=0 or pos.x()<D or pos.y()<E:return
		col=B+int((pos.x()-D)/lado);A=C+int((pos.y()-E)/lado)
		if col>=B+F or A>=C+G:return
		if self.mask is not _A and not self.mask[A][col]:return
		return col,A
	def _span(self):return(self.brush-1)//2,self.brush//2
	def paintEvent(self,_ev):
		A=QPainter(self);A.fillRect(self.rect(),QColor('#141518'))
		if self.grid is _A:return
		E,F,I,J,lado,G,H=self._geom();B=QRectF(G,H,lado*I,lado*J)
		if self.background is not _A and self.bounds:M,N,span=self.bounds;tope=zones.ORIGIN[1]+zones.SIDE*zones.STEP;dx=G+((M-zones.ORIGIN[0])/zones.STEP-E)*lado;O=H+((tope-(N+span))/zones.STEP-F)*lado;C=span/zones.STEP*lado;A.save();A.setClipRect(B);A.drawImage(QRectF(dx,O,C,C),self.background);A.restore()
		if self.show_outline:self._paint_outlines(A,E,F,I,J,lado,G,H)
		elif self.show_zones:
			A.setOpacity(self.opacity);A.setPen(Qt.NoPen)
			for D in range(F,F+J):
				for col in range(E,E+I):
					if not self.mask[D][col]:continue
					v=int(self.grid[D][col]);color=self.colors[v]if v<len(self.colors)else(255,0,255);A.setBrush(QBrush(QColor(*color)));A.drawRect(QRectF(G+(col-E)*lado,H+(D-F)*lado,lado+.6,lado+.6))
			A.setOpacity(_D)
		A.setRenderHint(QPainter.Antialiasing,_C)
		if self.show_grid and lado>=4:
			K=QPen(QColor(255,255,255,46));K.setWidth(1);K.setCosmetic(_B);A.setPen(K);P,Q=int(round(B.top())),int(round(B.bottom()));R,S=int(round(B.left())),int(round(B.right()))
			for col in range(I+1):x=int(round(G+col*lado));A.drawLine(x,P,x,Q)
			for D in range(J+1):y=int(round(H+D*lado));A.drawLine(R,y,S,y)
		A.setPen(QPen(QColor(GOLD),1));A.setBrush(Qt.NoBrush);A.drawRect(QRectF(B.x(),B.y(),max(_D,B.width()-1),max(_D,B.height()-1)))
		if self._cursor is not _A and lado>0:L,T=self._span();col,D=self._cursor;x=G+(col-L-E)*lado;y=H+(D-L-F)*lado;C=lado*(L+T+1);A.setPen(QPen(QColor(0,0,0,170),3));A.drawRect(QRectF(x,y,C,C));A.setPen(QPen(QColor(255,255,255,235),1));A.drawRect(QRectF(x,y,C,C))
	def _paint_outlines(self,pt,c0,f0,nc,nf,lado,ox,oy):
		A=pt;E=max(2.,min(7.,lado*.2));C=E/2.;A.setRenderHint(QPainter.Antialiasing,_B);A.setBrush(Qt.NoBrush)
		for fondo in(_B,_C):
			B=QPen(QColor(0,0,0,190)if fondo else QColor(255,255,255));B.setWidthF(E+2. if fondo else E);B.setCapStyle(Qt.SquareCap);B.setJoinStyle(Qt.MiterJoin)
			for D in range(f0,f0+nf):
				for col in range(c0,c0+nc):
					if not self.mask[D][col]:continue
					v=int(self.grid[D][col])
					if not fondo:color=self.colors[v]if v<len(self.colors)else(255,0,255);B.setColor(QColor(*color))
					A.setPen(B);x=ox+(col-c0)*lado;y=oy+(D-f0)*lado
					for(F,df)in((-1,0),(1,0),(0,-1),(0,1)):
						G,H=col+F,D+df;K=0<=G<zones.SIDE and 0<=H<zones.SIDE and self.mask[H][G]and int(self.grid[H][G])==v
						if K:continue
						if F:I=x+(C if F<0 else lado-C);A.drawLine(QPointF(I,y),QPointF(I,y+lado))
						else:J=y+(C if df<0 else lado-C);A.drawLine(QPointF(x,J),QPointF(x+lado,J))
		A.setRenderHint(QPainter.Antialiasing,_C)
	def wheelEvent(self,ev):
		B=ev.angleDelta().y()
		if not B or self.grid is _A:return
		H,I,D,E,lado,F,G=self._geom();A=1.15 if B>0 else 1/1.15;C=max(ZOOM_MIN,min(ZOOM_MAX,self.zoom*A));A=C/self.zoom;self.zoom=C;p=ev.pos();self.pan[0]=p.x()-(p.x()-F)*A-(self.width()-lado*D*A)/2;self.pan[1]=p.y()-(p.y()-G)*A-(self.height()-lado*E*A)/2;self._cursor=self._cell(QPointF(p));self.update()
	def mousePressEvent(self,ev):
		A=ev
		if self.grid is _A:return
		self.setFocus()
		if A.button()==Qt.MiddleButton:self._panning=_B;self._last=A.pos();return
		if A.button()==Qt.RightButton and A.modifiers()&Qt.AltModifier:self._sizing=_B;self._last=A.pos();self._size_ref=self.brush;return
		B=self._cell(QPointF(A.pos()))
		if B is _A:return
		if A.button()==Qt.RightButton:self.value=int(self.grid[B[1]][B[0]]);self.edited.emit();return
		self.stroke.emit();self._painting=_B;self._paint(B)
	def mouseMoveEvent(self,ev):
		if self._panning:delta=ev.pos()-self._last;self._last=ev.pos();self.pan[0]+=delta.x();self.pan[1]+=delta.y();self.update();return
		if self._sizing:
			C=int((ev.pos().x()-self._last.x())/10);B=max(1,min(BRUSH_MAX,self._size_ref+C))
			if B!=self.brush:self.brush=B;self.brush_changed.emit(B);self.update()
			return
		A=self._cell(QPointF(ev.pos()))
		if A!=self._cursor:self._cursor=A;self.update()
		if A is _A:return
		self.hovered.emit(A[0],A[1],int(self.grid[A[1]][A[0]]))
		if self._painting:self._paint(A)
	def mouseReleaseEvent(self,ev):
		if ev.button()==Qt.MiddleButton:self._panning=_C
		elif ev.button()==Qt.RightButton:self._sizing=_C
		self._painting=_C
	def leaveEvent(self,_ev):self._cursor=_A;self.update()
	def _paint(self,celda):
		col,B=celda;C,D=self._span()
		for f in range(B-C,B+D+1):
			for A in range(col-C,col+D+1):
				if 0<=f<zones.SIDE and 0<=A<zones.SIDE and self.mask[f][A]:self.grid[f][A]=self.value
		self.edited.emit();self.update()
class ZonesTab(QWidget):
	changed=pyqtSignal()
	def __init__(self,parent=_A):
		G='panel';super().__init__(parent);self.entry=-1;self.data=_A;self._undo=[];self._redo=[];self._row=0;C=QHBoxLayout(self);C.setContentsMargins(0,0,0,0);C.setSpacing(8);left=QFrame();left.setObjectName(G);D=QVBoxLayout(left);D.setContentsMargins(10,10,10,10);self.canvas=ZoneCanvas();self.canvas.edited.connect(self._on_edit);self.canvas.stroke.connect(self.push_history);self.canvas.hovered.connect(self._on_hover);self.canvas.brush_changed.connect(self._on_brush_drag);D.addWidget(self.canvas,1);self.status=QLabel('');self.status.setStyleSheet(f"color: {DIM};");D.addWidget(self.status);C.addWidget(left,3);right=QFrame();right.setObjectName(G);right.setFixedWidth(250);A=QVBoxLayout(right);A.setContentsMargins(10,10,10,10);A.setSpacing(6);E=QLabel(_tr('Mapa de combate'));E.setObjectName('h2');A.addWidget(E);self.list=QListWidget();self.list.setSelectionMode(QAbstractItemView.NoSelection);self.list.setFocusPolicy(Qt.NoFocus);self.list.itemClicked.connect(self._on_item);A.addWidget(self.list,1);B=QHBoxLayout();lab=QLabel(_tr('Pincel'));lab.setStyleSheet(f"color: {DIM};");B.addWidget(lab);self.spin_brush=QSpinBox();self.spin_brush.setRange(1,BRUSH_MAX);self.spin_brush.setSuffix(' '+_tr('celdas'));self.spin_brush.valueChanged.connect(self._on_brush_spin);B.addWidget(self.spin_brush,1);A.addLayout(B);self.chk_zones=QCheckBox(_tr('Zonas'));self.chk_zones.setChecked(_B);self.chk_zones.stateChanged.connect(self._on_zones);A.addWidget(self.chk_zones);self.chk_outline=QCheckBox(_tr('Contornos'));self.chk_outline.stateChanged.connect(self._on_outline);A.addWidget(self.chk_outline);self.chk_grid=QCheckBox(_tr('Lineas guía'));self.chk_grid.setChecked(_B);self.chk_grid.stateChanged.connect(self._on_grid);A.addWidget(self.chk_grid);B=QHBoxLayout();lab=QLabel(_tr('Opacidad'));lab.setStyleSheet(f"color: {DIM};");B.addWidget(lab);self.sld_op=QSlider(Qt.Horizontal);self.sld_op.setRange(10,100);self.sld_op.setValue(100);self.sld_op.setSingleStep(10);self.sld_op.setPageStep(10);self.sld_op.setTickInterval(10);self.sld_op.setTickPosition(QSlider.TicksBelow);self.sld_op.valueChanged.connect(self._on_opacity);B.addWidget(self.sld_op,1);self.lbl_op=QLabel(_tr('100 %'));self.lbl_op.setStyleSheet(f"color: {DIM};");B.addWidget(self.lbl_op);A.addLayout(B);self.resumen=QLabel('');self.resumen.setStyleSheet(f"color: {DIM};");self.resumen.setWordWrap(_B);A.addWidget(self.resumen);C.addWidget(right)
		for(H,slot)in((QKeySequence('Ctrl+Z'),self.undo),(QKeySequence('Ctrl+Y'),self.redo),(QKeySequence('Ctrl+Shift+Z'),self.redo)):F=QShortcut(H,self);F.setContext(Qt.WidgetWithChildrenShortcut);F.activated.connect(slot)
	def load(self,entry,data,vista):
		C=vista;self.entry=entry;self.data=data;self._undo=[];self._redo=[];E,F,G=C if C else(_A,_A,_A);D=zones.parse(data);A=zones.palette(data);self.list.clear()
		for(B,H)in zones.MAPS:
			it=QListWidgetItem(f"      {H}")
			if B<len(A):it.setBackground(QColor(*A[B]));it.setForeground(QColor('#111'if _dark_text(A[B])else'#EEE'))
			self.list.addItem(it)
		self.canvas.load(D,A,E,F,G);I,J,K,L=self.canvas.area;self._set_row(int(D[J+L//2][I+K//2]));self._update_summary()
	def _on_item(self,item):self._set_row(self.list.row(item))
	def _set_row(self,row):
		if not 0<=row<self.list.count():return
		self._row=row;self.canvas.value=row
		for i in range(self.list.count()):A=zones.NAMES.get(i,str(i));self.list.item(i).setText(f"  ▶  {A}"if i==row else f"      {A}")
	def _on_brush_spin(self,valor):self.canvas.brush=valor;self.canvas.update()
	def _on_zones(self,estado):self.canvas.show_zones=bool(estado);self.canvas.update()
	def _on_outline(self,estado):A=bool(estado);self.canvas.show_outline=A;self.chk_zones.setEnabled(not A);self.sld_op.setEnabled(not A);self.lbl_op.setEnabled(not A);self.canvas.update()
	def _on_grid(self,estado):self.canvas.show_grid=bool(estado);self.canvas.update()
	def _on_opacity(self,valor):
		B=valor;A=int(round(B/1e1))*10
		if A!=B:self.sld_op.setValue(A);return
		self.lbl_op.setText(_tr('{0} %').format(A));self.canvas.opacity=A/1e2;self.canvas.update()
	def _on_brush_drag(self,valor):A=valor;self.spin_brush.blockSignals(_B);self.spin_brush.setValue(A);self.spin_brush.blockSignals(_C);self.status.setText(_tr('Pincel  ·  {0} x {1} celdas').format(A,A))
	def _on_hover(self,col,fila,valor):A=valor;B,C,D,E=zones.cell_to_world(col,fila);self.status.setText(f"Celda {col}, {fila}  ·  mundo X {B:g}..{D:g}  Z {C:g}..{E:g}  ·  {zones.NAMES.get(A,A)}")
	def _on_edit(self):
		if self.canvas.value!=self._row:self._set_row(self.canvas.value)
		self._update_summary();self.changed.emit()
	def _update_summary(self):
		if self.canvas.grid is _A:return
		A=zones.counts(self.canvas.grid[self.canvas.mask]);B=[f"{zones.NAMES.get(v,v)}: {A}"for(v,A)in sorted(A.items(),key=lambda x:-x[1])];self.resumen.setText(_tr('Celdas por mapa')+'\n'+'\n'.join(B))
	def push_history(self):
		if self.canvas.grid is not _A:
			self._undo.append(self.canvas.grid.copy())
			if len(self._undo)>60:self._undo.pop(0)
			self._redo=[]
	def undo(self):
		if not self._undo:return
		self._redo.append(self.canvas.grid.copy());self.canvas.grid=self._undo.pop();self.canvas.update();self._on_edit()
	def redo(self):
		if not self._redo:return
		self._undo.append(self.canvas.grid.copy());self.canvas.grid=self._redo.pop();self.canvas.update();self._on_edit()
	def result(self):
		if self.data is _A or self.canvas.grid is _A:return
		return zones.build(self.data,self.canvas.grid)
def top_view(scene,size=1024):
	D=scene
	if D is _A or D.vertices is _A:return
	v=D.vertices;C=v[:,0:2].min(axis=0);G=v[:,0:2].max(axis=0);span=max(float(G[0]-C[0]),float(G[1]-C[1]),_D);L=float(C[0]),float(C[1]),span;M=float(C[0]),float(C[1]),float(G[0]),float(G[1]);N=[np.asarray(im.convert('RGBA'),dtype=np.uint8)if im is not _A else _A for im in D.images];A,E,B=[],[],[]
	for F in D.draws:
		O=D.indices[F.start:F.start+F.count].reshape(-1,3)
		if not len(O):continue
		H=v[O];tex=N[F.tex]if 0<=F.tex<len(N)else _A
		if tex is not _A:P=H[:,:,3:5].mean(axis=1);Q,ancho=tex.shape[0],tex.shape[1];T=np.mod((P[:,0]*ancho).astype(np.int64),ancho);U=np.mod((P[:,1]*Q).astype(np.int64),Q);col=tex[U,T]
		else:col=(np.clip(H[:,:,5:9].mean(axis=1)*2.,.0,_D)*255).astype(np.uint8)
		A.append(H[:,:,0:2]);E.append(H[:,:,2].mean(axis=1));B.append(col)
	I=QImage(size,size,QImage.Format_ARGB32);I.fill(QColor(0,0,0,0))
	if not A:return I,L,M
	A=np.concatenate(A);E=np.concatenate(E);B=np.concatenate(B);K=B[:,3]>=128;A,E,B=A[K],E[K],B[K];R=np.argsort(E,kind='stable');A,B=A[R],B[R];S=(A[:,:,0]-C[0])/span*size;V=size-(A[:,:,1]-C[1])/span*size;J=QPainter(I);J.setPen(Qt.NoPen)
	for i in range(len(S)):r,g,b,W=B[i];J.setBrush(QBrush(QColor(int(r),int(g),int(b))));J.drawPolygon(QPolygonF([QPointF(float(S[i][k]),float(V[i][k]))for k in range(3)]))
	J.end();return I,L,M
