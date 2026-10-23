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
	def __init__(A,parent=_A):super().__init__(parent);A.setFocusPolicy(Qt.StrongFocus);A.setMouseTracking(_B);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding);A.grid=_A;A.colors=[];A.mask=_A;A.area=0,0,zones.SIDE,zones.SIDE;A.value=0;A.brush=1;A.background=_A;A.bounds=_A;A.show_zones=_B;A.show_outline=_C;A.show_grid=_B;A.opacity=_D;A.zoom=_D;A.pan=[.0,.0];A._painting=_C;A._panning=_C;A._sizing=_C;A._last=QPoint();A._size_ref=0;A._cursor=_A
	def load(A,grid,colors,background,bounds,area_world):A.grid=grid;A.colors=colors;A.background=background;A.bounds=bounds;A.zoom=_D;A.pan=[.0,.0];A._cursor=_A;A._build_mask(area_world);A.update()
	def _build_mask(A,area_world):
		C=area_world;A.mask=np.zeros((zones.SIDE,zones.SIDE),dtype=bool);A.area=0,0,zones.SIDE,zones.SIDE
		if not C:A.mask[:,:]=_B;return
		H,I,J,K=C
		for D in range(zones.SIDE):
			for E in range(zones.SIDE):
				L,M,N,O=zones.cell_to_world(E,D)
				if N>H and L<J and O>I and M<K:A.mask[D][E]=_B
		B=np.argwhere(A.mask)
		if not len(B):A.mask[:,:]=_B;return
		F,G=B.min(axis=0);P,Q=B.max(axis=0);A.area=int(G),int(F),int(Q-G+1),int(P-F+1)
	def _geom(A):D,E,B,C=A.area;base=min((A.width()-8)/max(B,1),(A.height()-8)/max(C,1));lado=base*A.zoom;ancho,F=lado*B,lado*C;return D,E,B,C,lado,(A.width()-ancho)/2+A.pan[0],(A.height()-F)/2+A.pan[1]
	def _cell(A,pos):
		D,E,H,I,lado,F,G=A._geom()
		if lado<=0 or pos.x()<F or pos.y()<G:return
		B=D+int((pos.x()-F)/lado);C=E+int((pos.y()-G)/lado)
		if B>=D+H or C>=E+I:return
		if A.mask is not _A and not A.mask[C][B]:return
		return B,C
	def _span(A):return(A.brush-1)//2,A.brush//2
	def paintEvent(B,_ev):
		A=QPainter(B);A.fillRect(B.rect(),QColor('#141518'))
		if B.grid is _A:return
		G,H,M,N,lado,I,J=B._geom();C=QRectF(I,J,lado*M,lado*N)
		if B.background is not _A and B.bounds:S,T,Q=B.bounds;tope=zones.ORIGIN[1]+zones.SIDE*zones.STEP;U=I+((S-zones.ORIGIN[0])/zones.STEP-G)*lado;V=J+((tope-(T+Q))/zones.STEP-H)*lado;D=Q/zones.STEP*lado;A.save();A.setClipRect(C);A.drawImage(QRectF(U,V,D,D),B.background);A.restore()
		if B.show_outline:B._paint_outlines(A,G,H,M,N,lado,I,J)
		elif B.show_zones:
			A.setOpacity(B.opacity);A.setPen(Qt.NoPen)
			for E in range(H,H+N):
				for F in range(G,G+M):
					if not B.mask[E][F]:continue
					R=int(B.grid[E][F]);W=B.colors[R]if R<len(B.colors)else(255,0,255);A.setBrush(QBrush(QColor(*W)));A.drawRect(QRectF(I+(F-G)*lado,J+(E-H)*lado,lado+.6,lado+.6))
			A.setOpacity(_D)
		A.setRenderHint(QPainter.Antialiasing,_C)
		if B.show_grid and lado>=4:
			O=QPen(QColor(255,255,255,46));O.setWidth(1);O.setCosmetic(_B);A.setPen(O);X,Y=int(round(C.top())),int(round(C.bottom()));Z,a=int(round(C.left())),int(round(C.right()))
			for F in range(M+1):K=int(round(I+F*lado));A.drawLine(K,X,K,Y)
			for E in range(N+1):L=int(round(J+E*lado));A.drawLine(Z,L,a,L)
		A.setPen(QPen(QColor(GOLD),1));A.setBrush(Qt.NoBrush);A.drawRect(QRectF(C.x(),C.y(),max(_D,C.width()-1),max(_D,C.height()-1)))
		if B._cursor is not _A and lado>0:P,b=B._span();F,E=B._cursor;K=I+(F-P-G)*lado;L=J+(E-P-H)*lado;D=lado*(P+b+1);A.setPen(QPen(QColor(0,0,0,170),3));A.drawRect(QRectF(K,L,D,D));A.setPen(QPen(QColor(255,255,255,235),1));A.drawRect(QRectF(K,L,D,D))
	def _paint_outlines(A,pt,c0,f0,nc,nf,lado,ox,oy):
		B=pt;G=max(2.,min(7.,lado*.2));D=G/2.;B.setRenderHint(QPainter.Antialiasing,_B);B.setBrush(Qt.NoBrush)
		for fondo in(_B,_C):
			C=QPen(QColor(0,0,0,190)if fondo else QColor(255,255,255));C.setWidthF(G+2. if fondo else G);C.setCapStyle(Qt.SquareCap);C.setJoinStyle(Qt.MiterJoin)
			for E in range(f0,f0+nf):
				for F in range(c0,c0+nc):
					if not A.mask[E][F]:continue
					H=int(A.grid[E][F])
					if not fondo:Q=A.colors[H]if H<len(A.colors)else(255,0,255);C.setColor(QColor(*Q))
					B.setPen(C);I=ox+(F-c0)*lado;J=oy+(E-f0)*lado
					for(K,N)in((-1,0),(1,0),(0,-1),(0,1)):
						L,M=F+K,E+N;R=0<=L<zones.SIDE and 0<=M<zones.SIDE and A.mask[M][L]and int(A.grid[M][L])==H
						if R:continue
						if K:O=I+(D if K<0 else lado-D);B.drawLine(QPointF(O,J),QPointF(O,J+lado))
						else:P=J+(D if N<0 else lado-D);B.drawLine(QPointF(I,P),QPointF(I+lado,P))
		B.setRenderHint(QPainter.Antialiasing,_C)
	def wheelEvent(A,ev):
		C=ev.angleDelta().y()
		if not C or A.grid is _A:return
		I,J,E,F,lado,G,H=A._geom();B=1.15 if C>0 else 1/1.15;D=max(ZOOM_MIN,min(ZOOM_MAX,A.zoom*B));B=D/A.zoom;A.zoom=D;p=ev.pos();A.pan[0]=p.x()-(p.x()-G)*B-(A.width()-lado*E*B)/2;A.pan[1]=p.y()-(p.y()-H)*B-(A.height()-lado*F*B)/2;A._cursor=A._cell(QPointF(p));A.update()
	def mousePressEvent(A,ev):
		B=ev
		if A.grid is _A:return
		A.setFocus()
		if B.button()==Qt.MiddleButton:A._panning=_B;A._last=B.pos();return
		if B.button()==Qt.RightButton and B.modifiers()&Qt.AltModifier:A._sizing=_B;A._last=B.pos();A._size_ref=A.brush;return
		C=A._cell(QPointF(B.pos()))
		if C is _A:return
		if B.button()==Qt.RightButton:A.value=int(A.grid[C[1]][C[0]]);A.edited.emit();return
		A.stroke.emit();A._painting=_B;A._paint(C)
	def mouseMoveEvent(A,ev):
		if A._panning:D=ev.pos()-A._last;A._last=ev.pos();A.pan[0]+=D.x();A.pan[1]+=D.y();A.update();return
		if A._sizing:
			E=int((ev.pos().x()-A._last.x())/10);C=max(1,min(BRUSH_MAX,A._size_ref+E))
			if C!=A.brush:A.brush=C;A.brush_changed.emit(C);A.update()
			return
		B=A._cell(QPointF(ev.pos()))
		if B!=A._cursor:A._cursor=B;A.update()
		if B is _A:return
		A.hovered.emit(B[0],B[1],int(A.grid[B[1]][B[0]]))
		if A._painting:A._paint(B)
	def mouseReleaseEvent(A,ev):
		if ev.button()==Qt.MiddleButton:A._panning=_C
		elif ev.button()==Qt.RightButton:A._sizing=_C
		A._painting=_C
	def leaveEvent(A,_ev):A._cursor=_A;A.update()
	def _paint(A,celda):
		D,E=celda;F,G=A._span()
		for B in range(E-F,E+G+1):
			for C in range(D-F,D+G+1):
				if 0<=B<zones.SIDE and 0<=C<zones.SIDE and A.mask[B][C]:A.grid[B][C]=A.value
		A.edited.emit();A.update()
class ZonesTab(QWidget):
	changed=pyqtSignal()
	def __init__(A,parent=_A):
		K='panel';super().__init__(parent);A.entry=-1;A.data=_A;A._undo=[];A._redo=[];A._row=0;E=QHBoxLayout(A);E.setContentsMargins(0,0,0,0);E.setSpacing(8);G=QFrame();G.setObjectName(K);H=QVBoxLayout(G);H.setContentsMargins(10,10,10,10);A.canvas=ZoneCanvas();A.canvas.edited.connect(A._on_edit);A.canvas.stroke.connect(A.push_history);A.canvas.hovered.connect(A._on_hover);A.canvas.brush_changed.connect(A._on_brush_drag);H.addWidget(A.canvas,1);A.status=QLabel('');A.status.setStyleSheet(f"color: {DIM};");H.addWidget(A.status);E.addWidget(G,3);F=QFrame();F.setObjectName(K);F.setFixedWidth(250);B=QVBoxLayout(F);B.setContentsMargins(10,10,10,10);B.setSpacing(6);I=QLabel(_tr('Mapa de combate'));I.setObjectName('h2');B.addWidget(I);A.list=QListWidget();A.list.setSelectionMode(QAbstractItemView.NoSelection);A.list.setFocusPolicy(Qt.NoFocus);A.list.itemClicked.connect(A._on_item);B.addWidget(A.list,1);C=QHBoxLayout();D=QLabel(_tr('Pincel'));D.setStyleSheet(f"color: {DIM};");C.addWidget(D);A.spin_brush=QSpinBox();A.spin_brush.setRange(1,BRUSH_MAX);A.spin_brush.setSuffix(' '+_tr('celdas'));A.spin_brush.valueChanged.connect(A._on_brush_spin);C.addWidget(A.spin_brush,1);B.addLayout(C);A.chk_zones=QCheckBox(_tr('Zonas'));A.chk_zones.setChecked(_B);A.chk_zones.stateChanged.connect(A._on_zones);B.addWidget(A.chk_zones);A.chk_outline=QCheckBox(_tr('Contornos'));A.chk_outline.stateChanged.connect(A._on_outline);B.addWidget(A.chk_outline);A.chk_grid=QCheckBox(_tr('Lineas guía'));A.chk_grid.setChecked(_B);A.chk_grid.stateChanged.connect(A._on_grid);B.addWidget(A.chk_grid);C=QHBoxLayout();D=QLabel(_tr('Opacidad'));D.setStyleSheet(f"color: {DIM};");C.addWidget(D);A.sld_op=QSlider(Qt.Horizontal);A.sld_op.setRange(10,100);A.sld_op.setValue(100);A.sld_op.setSingleStep(10);A.sld_op.setPageStep(10);A.sld_op.setTickInterval(10);A.sld_op.setTickPosition(QSlider.TicksBelow);A.sld_op.valueChanged.connect(A._on_opacity);C.addWidget(A.sld_op,1);A.lbl_op=QLabel(_tr('100 %'));A.lbl_op.setStyleSheet(f"color: {DIM};");C.addWidget(A.lbl_op);B.addLayout(C);A.resumen=QLabel('');A.resumen.setStyleSheet(f"color: {DIM};");A.resumen.setWordWrap(_B);B.addWidget(A.resumen);E.addWidget(F)
		for(L,slot)in((QKeySequence('Ctrl+Z'),A.undo),(QKeySequence('Ctrl+Y'),A.redo),(QKeySequence('Ctrl+Shift+Z'),A.redo)):J=QShortcut(L,A);J.setContext(Qt.WidgetWithChildrenShortcut);J.activated.connect(slot)
	def load(A,entry,data,vista):
		E=vista;A.entry=entry;A.data=data;A._undo=[];A._redo=[];G,H,I=E if E else(_A,_A,_A);F=zones.parse(data);B=zones.palette(data);A.list.clear()
		for(C,J)in zones.MAPS:
			D=QListWidgetItem(f"      {J}")
			if C<len(B):D.setBackground(QColor(*B[C]));D.setForeground(QColor('#111'if _dark_text(B[C])else'#EEE'))
			A.list.addItem(D)
		A.canvas.load(F,B,G,H,I);K,L,M,N=A.canvas.area;A._set_row(int(F[L+N//2][K+M//2]));A._update_summary()
	def _on_item(A,item):A._set_row(A.list.row(item))
	def _set_row(A,row):
		B=row
		if not 0<=B<A.list.count():return
		A._row=B;A.canvas.value=B
		for C in range(A.list.count()):D=zones.NAMES.get(C,str(C));A.list.item(C).setText(f"  ▶  {D}"if C==B else f"      {D}")
	def _on_brush_spin(A,valor):A.canvas.brush=valor;A.canvas.update()
	def _on_zones(A,estado):A.canvas.show_zones=bool(estado);A.canvas.update()
	def _on_outline(A,estado):B=bool(estado);A.canvas.show_outline=B;A.chk_zones.setEnabled(not B);A.sld_op.setEnabled(not B);A.lbl_op.setEnabled(not B);A.canvas.update()
	def _on_grid(A,estado):A.canvas.show_grid=bool(estado);A.canvas.update()
	def _on_opacity(A,valor):
		C=valor;B=int(round(C/1e1))*10
		if B!=C:A.sld_op.setValue(B);return
		A.lbl_op.setText(_tr('{0} %').format(B));A.canvas.opacity=B/1e2;A.canvas.update()
	def _on_brush_drag(A,valor):B=valor;A.spin_brush.blockSignals(_B);A.spin_brush.setValue(B);A.spin_brush.blockSignals(_C);A.status.setText(_tr('Pincel  ·  {0} x {1} celdas').format(B,B))
	def _on_hover(B,col,fila,valor):A=valor;C,D,E,F=zones.cell_to_world(col,fila);B.status.setText(f"Celda {col}, {fila}  ·  mundo X {C:g}..{E:g}  Z {D:g}..{F:g}  ·  {zones.NAMES.get(A,A)}")
	def _on_edit(A):
		if A.canvas.value!=A._row:A._set_row(A.canvas.value)
		A._update_summary();A.changed.emit()
	def _update_summary(A):
		if A.canvas.grid is _A:return
		B=zones.counts(A.canvas.grid[A.canvas.mask]);C=[f"{zones.NAMES.get(A,A)}: {B}"for(A,B)in sorted(B.items(),key=lambda x:-x[1])];A.resumen.setText(_tr('Celdas por mapa')+'\n'+'\n'.join(C))
	def push_history(A):
		if A.canvas.grid is not _A:
			A._undo.append(A.canvas.grid.copy())
			if len(A._undo)>60:A._undo.pop(0)
			A._redo=[]
	def undo(A):
		if not A._undo:return
		A._redo.append(A.canvas.grid.copy());A.canvas.grid=A._undo.pop();A.canvas.update();A._on_edit()
	def redo(A):
		if not A._redo:return
		A._undo.append(A.canvas.grid.copy());A.canvas.grid=A._redo.pop();A.canvas.update();A._on_edit()
	def result(A):
		if A.data is _A or A.canvas.grid is _A:return
		return zones.build(A.data,A.canvas.grid)
def top_view(scene,size=1024):
	D=scene
	if D is _A or D.vertices is _A:return
	K=D.vertices;C=K[:,0:2].min(axis=0);G=K[:,0:2].max(axis=0);L=max(float(G[0]-C[0]),float(G[1]-C[1]),_D);O=float(C[0]),float(C[1]),L;P=float(C[0]),float(C[1]),float(G[0]),float(G[1]);Q=[np.asarray(A.convert('RGBA'),dtype=np.uint8)if A is not _A else _A for A in D.images];A,E,B=[],[],[]
	for F in D.draws:
		R=D.indices[F.start:F.start+F.count].reshape(-1,3)
		if not len(R):continue
		H=K[R];tex=Q[F.tex]if 0<=F.tex<len(Q)else _A
		if tex is not _A:S=H[:,:,3:5].mean(axis=1);T,ancho=tex.shape[0],tex.shape[1];X=np.mod((S[:,0]*ancho).astype(np.int64),ancho);Y=np.mod((S[:,1]*T).astype(np.int64),T);U=tex[Y,X]
		else:U=(np.clip(H[:,:,5:9].mean(axis=1)*2.,.0,_D)*255).astype(np.uint8)
		A.append(H[:,:,0:2]);E.append(H[:,:,2].mean(axis=1));B.append(U)
	I=QImage(size,size,QImage.Format_ARGB32);I.fill(QColor(0,0,0,0))
	if not A:return I,O,P
	A=np.concatenate(A);E=np.concatenate(E);B=np.concatenate(B);M=B[:,3]>=128;A,E,B=A[M],E[M],B[M];V=np.argsort(E,kind='stable');A,B=A[V],B[V];W=(A[:,:,0]-C[0])/L*size;Z=size-(A[:,:,1]-C[1])/L*size;J=QPainter(I);J.setPen(Qt.NoPen)
	for N in range(len(W)):a,b,c,d=B[N];J.setBrush(QBrush(QColor(int(a),int(b),int(c))));J.drawPolygon(QPolygonF([QPointF(float(W[N][A]),float(Z[N][A]))for A in range(3)]))
	J.end();return I,O,P
