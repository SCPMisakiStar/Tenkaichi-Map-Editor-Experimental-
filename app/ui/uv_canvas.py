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
	def __init__(A,parent=_A):super().__init__(parent);A.setFocusPolicy(Qt.StrongFocus);A.setMouseTracking(_D);A.setMinimumSize(320,320);A.tex=_A;A.tex_size=128,128;A.flotante=_E;A.points=[];A.edges=[];A.groups=[];A.selected=set();A._ultima_a=_C;A.show_tile=_D;A.scale=3e2;A.origin=np.zeros(2,dtype=np.float64);A._drag=_A;A._box=_A;A._last=QPoint();A._moved=_E;A.mode=_A;A.eje=_A;A._mode_base=_A;A._mode_origin=_A;A._mode_cur=_A;A._pivot=_A;A._undo=[];A._redo=[];A._tile_cache=0,_A
	def clear(A):A.points=[];A.edges=[];A.groups=[];A.selected=set();A.tex=_A;A.mode=_A;A._undo=[];A._redo=[];A.update()
	def load_part(A,part,image,tex_size,flotante=_E):
		G=image;A.flotante=bool(flotante);A.tex=QPixmap.fromImage(G)if G is not _A else _A;A.tex_size=tex_size;A.points=[];A.edges=[];A.groups=[];A.selected=set();A._drag=_A;A._box=_A;A.mode=_A;A._undo=[];A._redo=[];D=[]
		for H in part.dl.strips:
			base=len(D)
			for B in H.vertices:D.append([B.offset,B.raw_uv[0],B.raw_uv[1],B.raw_pos])
			for(I,J,K)in H.triangles():A.edges.append((base+I,base+J));A.edges.append((base+J,base+K));A.edges.append((base+K,base+I))
		E={};F=[]
		for(L,M,N,pos)in D:
			key=M,N,pos
			if key in E:C=E[key];A.groups[C].append(L)
			else:C=len(A.points);E[key]=C;A.points.append([M,N]);A.groups.append([L])
			F.append(C)
		A.edges=sorted({tuple(sorted((F[A],F[B])))for(A,B)in A.edges});A.selected=set();A.frame_all();A.selection_changed.emit(0)
	def _unit(A,crudo):return float(crudo)if A.flotante else raw_to_unit(crudo)
	def _crudo(B,unidad):A=unidad;return float(A)if B.flotante else unit_to_raw(A)
	def uv_of(A,i):B,C=A.points[i];return A._unit(B),A._unit(C)
	def to_screen(A,uv):B=(uv[0]-A.origin[0])*A.scale+A.width()*.5;C=(uv[1]-A.origin[1])*A.scale+A.height()*.5;return QPointF(B,C)
	def to_uv(A,pos):B=(pos.x()-A.width()*.5)/A.scale+A.origin[0];C=(pos.y()-A.height()*.5)/A.scale+A.origin[1];return np.array([B,C],dtype=np.float64)
	def frame_all(A):
		if not A.points:A.origin=np.array([.5,.5]);A.scale=min(A.width(),A.height())*.7;A.update();return
		D=np.array([A.uv_of(B)for B in range(len(A.points))]);B,C=D.min(axis=0),D.max(axis=0);B=np.minimum(B,[_C,_C]);C=np.maximum(C,[_B,_B]);E=np.maximum(C-B,.001);A.origin=(B+C)*.5;A.scale=.85*min(A.width()/E[0],A.height()/E[1]);A.update()
	def frame_selection(A):
		if not A.selected:A.frame_all();return
		B=np.array([A.uv_of(B)for B in sorted(A.selected)]);C,D=B.min(axis=0),B.max(axis=0);E=np.maximum(D-C,.05);A.origin=(C+D)*.5;A.scale=.7*min(A.width()/E[0],A.height()/E[1]);A.update()
	def select_all(A,deseleccionar=_A):
		B=deseleccionar
		if B is _A:C=time.monotonic();B=C-A._ultima_a<.45 and bool(A.selected);A._ultima_a=C
		A.selected=set()if B else set(range(len(A.points)));A.selection_changed.emit(len(A.selected));A.report();A.update()
	def snapshot(A):return[list(p)for p in A.points]
	def push_history(A):
		A._undo.append(A.snapshot())
		if len(A._undo)>100:A._undo.pop(0)
		A._redo=[]
	def undo(A):
		if not A._undo:A.status.emit(_tr('Nada que deshacer'));return
		A._redo.append(A.snapshot());A.points=A._undo.pop();A._emit_all();A.update()
	def redo(A):
		if not A._redo:A.status.emit(_tr('Nada que rehacer'));return
		A._undo.append(A.snapshot());A.points=A._redo.pop();A._emit_all();A.update()
	def _emit_all(A):
		B=[]
		for(C,(D,E))in enumerate(A.points):
			for F in A.groups[C]:B.append((F,D,E))
		if B:A.changed.emit(B)
		A.report()
	def start_mode(A,mode):
		if not A.selected or A.mode is not _A:return
		A.mode=mode;A.eje=_A;A.push_history();A._mode_base={B:list(A.points[B])for B in A.selected};A._pivot=A._selection_center();A._mode_origin=A.to_uv(QPointF(A.mapFromGlobal(QCursor.pos())));A.setMouseTracking(_D);A._report_mode()
	def _selection_center(A):B=np.array([A.uv_of(B)for B in sorted(A.selected)]);return B.mean(axis=0)
	def _report_mode(A):
		C=' · ';D={'g':_tr('Mover'),'r':_tr('Rotar'),'s':_tr('Escalar')}[A.mode];B=''
		if getattr(A,_F,_A)==0:B=C+_tr('solo horizontal')
		elif getattr(A,_F,_A)==1:B=C+_tr('solo vertical')
		A.status.emit(D+B+C+_tr('clic izquierdo aplica · clic derecho cancela'))
	def _apply_mode(A,cur):
		D=cur;J=A._mode_base
		if J is _A:return
		A._mode_cur=D;B=A._pivot;G=getattr(A,_F,_A)
		if A.mode=='g':
			C=D-A._mode_origin
			if G==0:C=np.array([C[0],_C])
			elif G==1:C=np.array([_C,C[1]])
		elif A.mode=='r':R=math.atan2(A._mode_origin[1]-B[1],A._mode_origin[0]-B[0]);S=math.atan2(D[1]-B[1],D[0]-B[0]);K=S-R;L,M=math.cos(K),math.sin(K)
		else:N=np.linalg.norm(A._mode_origin-B);T=np.linalg.norm(D-B);O=T/N if N>1e-06 else _B
		for(U,base)in J.items():
			H=A._unit(base[0]);I=A._unit(base[1])
			if A.mode=='g':E,F=H+C[0],I+C[1]
			elif A.mode=='r':P,Q=H-B[0],I-B[1];E=B[0]+P*L-Q*M;F=B[1]+P*M+Q*L
			else:V=O if G!=1 else _B;W=O if G!=0 else _B;E=B[0]+(H-B[0])*V;F=B[1]+(I-B[1])*W
			E,F=A._snap(E,F);A.points[U]=[A._crudo(E),A._crudo(F)]
		A._emit_all();A.update()
	def confirm_mode(A):A.mode=_A;A.eje=_A;A._mode_base=_A;A._mode_cur=_A;A.report();A.update()
	def cancel_mode(A):
		if A._mode_base:
			for(B,base)in A._mode_base.items():A.points[B]=list(base)
		if A._undo:A._undo.pop()
		A.mode=_A;A.eje=_A;A._mode_base=_A;A._mode_cur=_A;A._emit_all();A.update()
	def paintEvent(A,_ev):
		B=QPainter(A);B.fillRect(A.rect(),QColor('#141518'))
		if not A.points:B.setPen(QColor(STEEL));B.drawText(A.rect(),Qt.AlignCenter,'Selecciona una parte del mapa para editar sus UV');return
		B.setRenderHint(QPainter.Antialiasing);A._draw_texture(B);A._draw_grid(B);A._draw_mesh(B);A._draw_pivot(B)
		if A._box is not _A:B.setPen(QPen(QColor(GOLD),1,Qt.DashLine));B.setBrush(QBrush(QColor(222,160,1,40)));B.drawRect(QRectF(A._box[0],A._box[1]).normalized())
	def _tile_pixmap(A):
		size=max(1,int(round(A.scale)))
		if A._tile_cache[0]!=size or A._tile_cache[1]is _A:B=Qt.FastTransformation if size<A.tex.width()else Qt.SmoothTransformation;A._tile_cache=size,A.tex.scaled(size,size,Qt.IgnoreAspectRatio,B)
		return A._tile_cache[1]
	def _draw_texture(A,pt):
		B=pt
		if A.tex is _A or A.scale<.5:return
		D=A._tile_pixmap();C=A.to_screen((_C,_C));B.setOpacity(.35);B.setBrushOrigin(C);B.fillRect(A.rect(),QBrush(D));B.setBrushOrigin(QPointF(0,0));B.setOpacity(_B);E=A.to_screen((_B,_B));B.drawPixmap(QRectF(C,E),A.tex,QRectF(A.tex.rect()))
	def _draw_grid(A,pt):
		B=pt
		if not A.show_tile:return
		C=A.to_screen((_C,_C));D=A.to_screen((_B,_B));B.setPen(QPen(QColor(GOLD),1.2));B.setBrush(Qt.NoBrush);B.drawRect(QRectF(C,D));E,G=A.tex_size
		if A.scale/max(E,1)>=6:
			B.setPen(QPen(QColor(255,255,255,26),1))
			for F in range(1,E):H=A.to_screen((F/E,0)).x();B.drawLine(QPointF(H,C.y()),QPointF(H,D.y()))
			for F in range(1,G):I=A.to_screen((0,F/G)).y();B.drawLine(QPointF(C.x(),I),QPointF(D.x(),I))
	def _draw_pivot(B,pt):
		A=pt
		if B.mode not in('r','s')or B._pivot is _A:return
		p=B.to_screen(B._pivot);A.setPen(QPen(QColor(GOLD),1.2));A.setBrush(Qt.NoBrush);A.drawLine(QPointF(p.x()-7,p.y()),QPointF(p.x()+7,p.y()));A.drawLine(QPointF(p.x(),p.y()-7),QPointF(p.x(),p.y()+7));A.drawEllipse(p,4.,4.)
	def _draw_mesh(B,pt):
		A=pt;C=[B.to_screen(B.uv_of(A))for A in range(len(B.points))];A.setPen(QPen(QColor(90,200,255,170),1.1))
		for(D,E)in B.edges:A.drawLine(C[D],C[E])
		for(F,p)in enumerate(C):
			if F in B.selected:A.setPen(QPen(QColor(GOLD),1.4));A.setBrush(QBrush(QColor(GOLD)));A.drawEllipse(p,HANDLE,HANDLE)
			else:A.setPen(QPen(QColor(20,20,24),_B));A.setBrush(QBrush(QColor(230,230,230)));A.drawEllipse(p,HANDLE-1.2,HANDLE-1.2)
	def _hit(A,pos):
		B,dist=_A,PICK
		for C in range(len(A.points)):
			p=A.to_screen(A.uv_of(C));D=((p.x()-pos.x())**2+(p.y()-pos.y())**2)**.5
			if D<dist:B,dist=C,D
		return B
	def mousePressEvent(A,ev):
		B=ev;A._last=B.pos();A._moved=_E
		if A.mode is not _A:
			if B.button()==Qt.LeftButton:A.confirm_mode()
			elif B.button()==Qt.RightButton:A.cancel_mode()
			return
		if B.button()==Qt.LeftButton:
			C=A._hit(B.pos())
			if C is _A:
				if not B.modifiers()&Qt.ShiftModifier:A.selected=set();A.selection_changed.emit(0)
				A._box=QPointF(B.pos()),QPointF(B.pos())
			else:
				if B.modifiers()&Qt.ShiftModifier:A.selected^={C}
				elif C not in A.selected:A.selected={C}
				A.selection_changed.emit(len(A.selected));A._drag=A.to_uv(QPointF(B.pos()))
			A.update()
	def mouseMoveEvent(A,ev):
		B=ev
		if A.mode is not _A:A._apply_mode(A.to_uv(QPointF(B.pos())));A._last=B.pos();return
		C=B.pos()-A._last
		if B.buttons()&(Qt.MiddleButton|Qt.RightButton):A.origin-=np.array([C.x(),C.y()])/A.scale;A._last=B.pos();A.update();return
		if A._box is not _A:A._box=A._box[0],QPointF(B.pos());A.update();return
		if A._drag is not _A and B.buttons()&Qt.LeftButton:
			D=A.to_uv(QPointF(B.pos()))
			if not A._moved:A.push_history()
			A._apply_move(D-A._drag);A._drag=D;A._moved=_D
		A._last=B.pos()
	def mouseReleaseEvent(A,ev):
		if A._box is not _A:
			B=QRectF(A._box[0],A._box[1]).normalized()
			if B.width()>3 or B.height()>3:
				for C in range(len(A.points)):
					if B.contains(A.to_screen(A.uv_of(C))):A.selected.add(C)
				A.selection_changed.emit(len(A.selected))
			A._box=_A;A.update()
		if A._drag is not _A and A._moved:A._emit()
		A._drag=_A
	def wheelEvent(A,ev):B=A.to_uv(QPointF(ev.pos()));A.scale=max(4.,A.scale*1.15**(ev.angleDelta().y()/12e1));C=A.to_uv(QPointF(ev.pos()));A.origin+=B-C;A.update()
	def keyPressEvent(A,ev):
		key=ev.key()
		if A.mode is not _A:
			if key==Qt.Key_Escape:A.cancel_mode()
			elif key in(Qt.Key_Return,Qt.Key_Enter):A.confirm_mode()
			elif key in(Qt.Key_X,Qt.Key_Y)and A.mode in('g','s'):C=0 if key==Qt.Key_X else 1;A.eje=_A if getattr(A,_F,_A)==C else C;A._apply_mode(A._mode_cur if A._mode_cur is not _A else A._mode_origin);A._report_mode()
			return
		B={Qt.Key_Left:(-1,0),Qt.Key_Right:(1,0),Qt.Key_Up:(0,-1),Qt.Key_Down:(0,1)}.get(key)
		if B and A.selected:D=10 if ev.modifiers()&Qt.ShiftModifier else 1;A.push_history();A._nudge(B[0]*D,B[1]*D)
		elif key==Qt.Key_A:A.select_all()
		elif key in(Qt.Key_G,Qt.Key_R,Qt.Key_S):A.start_mode({Qt.Key_G:'g',Qt.Key_R:'r',Qt.Key_S:'s'}[key])
		elif key in(Qt.Key_Period,Qt.Key_Home):A.frame_selection()if A.selected else A.frame_all()
	def _snap(C,u,v):A,B=C.tex_size;return round(u*A)/A,round(v*B)/B
	def _nudge(A,du,dv):
		E,F=A.tex_size
		for D in A.selected:G,H=A.points[D];B=A._unit(G)+du/max(E,1);C=A._unit(H)+dv/max(F,1);B,C=A._snap(B,C);A.points[D]=[A._crudo(B),A._crudo(C)]
		A._emit();A.update()
	def _apply_move(A,delta):
		B=delta
		for C in A.selected:D,E=A.points[C];F,G=A._snap(A._unit(D)+B[0],A._unit(E)+B[1]);A.points[C]=[A._crudo(F),A._crudo(G)]
		A.update()
	def _emit(A):
		B=[]
		for C in A.selected:
			D,E=A.points[C]
			for F in A.groups[C]:B.append((F,D,E))
		if B:A.changed.emit(B)
		A.report()
	def report(A):
		if not A.selected:A.status.emit(_tr('{0} puntos · toca uno para moverlo').format(len(A.points)));return
		B,C=A.tex_size
		if len(A.selected)==1:D,E=A.points[next(iter(A.selected))];F=A._unit(D)*B;G=A._unit(E)*C;A.status.emit(_tr('1 punto · píxel {0:.0f}, {1:.0f}').format(F,G))
		else:A.status.emit(_tr('{0} puntos seleccionados').format(len(A.selected)))
