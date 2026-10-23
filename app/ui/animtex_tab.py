_K='Crea una animación para la superficie elegida en el visor'
_J='puede'
_I='dim'
_H='kind'
_G='value'
_F='texturas'
_E=False
_D='ciclo'
_C=True
_B='refs'
_A=None
from PyQt5.QtCore import Qt,QSize,QTimer,pyqtSignal
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QComboBox,QListWidget,QListWidgetItem,QDialog,QDialogButtonBox
from.agua_tab import Deslizador
from.widgets import pil_to_pixmap
from.theme import DIM,GOLD
from..core.idioma import t as _tr
CELDA=QSize(96,116)
MODOS=(1,'En bucle'),(0,'Boomerang')
ESCALA=.25
DURACION=.02,1.5
MAX_IMAGENES=16
def _titulo(texto):A=QLabel(texto);A.setStyleSheet(f"color: {GOLD}; font-weight: 600;");return A
def _cabecera(texto):A=QLabel(texto);A.setObjectName('h2');return A
class ImagenPicker(QDialog):
	def __init__(A,imagenes,candidatas,parent=_A,todas=_E):
		F=imagenes;super().__init__(parent);A.setWindowTitle(_tr('Elegir imagen'));A.resize(420,480);A.elegida=_A;D=QVBoxLayout(A)
		if not todas:aviso=QLabel(_tr('Solo aparecen las texturas que miden lo mismo que la primera imagen de la animación'));aviso.setWordWrap(_C);aviso.setObjectName(_I);D.addWidget(aviso)
		A.lista=QListWidget();A.lista.setViewMode(QListWidget.IconMode);A.lista.setIconSize(QSize(72,72));A.lista.setGridSize(QSize(96,108));A.lista.setResizeMode(QListWidget.Adjust);A.lista.setMovement(QListWidget.Static);A.lista.itemDoubleClicked.connect(lambda _i:A.accept())
		for B in candidatas:
			C=QListWidgetItem(str(B+1))
			if F.get(B)is not _A:C.setIcon(QIcon(pil_to_pixmap(F[B],72)))
			C.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);C.setData(Qt.UserRole,B);A.lista.addItem(C)
		D.addWidget(A.lista,1);E=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);E.accepted.connect(A.accept);E.rejected.connect(A.reject);D.addWidget(E)
	def accept(A):B=A.lista.currentItem();A.elegida=B.data(Qt.UserRole)if B is not _A else _A;super().accept()
class AnimTexPanel(QWidget):
	frame_changed=pyqtSignal(object,str,int);image_picked=pyqtSignal(int);edited=pyqtSignal(list);assign_requested=pyqtSignal(int);unassign_requested=pyqtSignal();create_requested=pyqtSignal()
	def __init__(A,parent=_A):
		super().__init__(parent);A.ciclos=[];A.imagenes={};A.medidas={};A._sel={_J:_E,_D:_A,_F:()};A._quiet=_E;A._paso=0;A._reloj=QTimer(A);A._reloj.timeout.connect(A._latido);C=QVBoxLayout(A);C.setContentsMargins(10,10,10,10);C.setSpacing(8);C.addWidget(_cabecera(_tr('Animaciones del mapa')));A.lista=QListWidget();A.lista.setViewMode(QListWidget.IconMode);A.lista.setIconSize(QSize(72,72));A.lista.setGridSize(QSize(100,122));A.lista.setResizeMode(QListWidget.Adjust);A.lista.setMovement(QListWidget.Static);A.lista.setWordWrap(_C);A.lista.setMinimumHeight(150);A.lista.currentRowChanged.connect(A._mostrar);A.lista.itemClicked.connect(A._volver_a_animar);C.addWidget(A.lista,1);A.vacio=QLabel(_tr('Este mapa no tiene animaciones de textura'));A.vacio.setWordWrap(_C);A.vacio.setObjectName(_I);C.addWidget(A.vacio);A.caja=QWidget();B=QVBoxLayout(A.caja);B.setContentsMargins(0,0,0,0);B.setSpacing(8);B.addWidget(_titulo(_tr('Imágenes en orden')));A.tira=QListWidget();A.tira.setViewMode(QListWidget.IconMode);A.tira.setIconSize(QSize(64,64));A.tira.setGridSize(CELDA);A.tira.setFlow(QListWidget.LeftToRight);A.tira.setWrapping(_E);A.tira.setMovement(QListWidget.Static);A.tira.setFixedHeight(140);A.tira.currentRowChanged.connect(A._on_tira);B.addWidget(A.tira);E=QHBoxLayout();A.btn_izq=QPushButton('◀');A.btn_izq.setFixedWidth(38);A.btn_izq.setToolTip(_tr('Mover la imagen hacia atrás'));A.btn_izq.clicked.connect(lambda:A._mover(-1));A.btn_der=QPushButton('▶');A.btn_der.setFixedWidth(38);A.btn_der.setToolTip(_tr('Mover la imagen hacia adelante'));A.btn_der.clicked.connect(lambda:A._mover(1));A.btn_mas=QPushButton(_tr('Añadir imagen'));A.btn_mas.clicked.connect(A._anadir);A.btn_menos=QPushButton(_tr('Quitar imagen'));A.btn_menos.clicked.connect(A._quitar)
		for K in(A.btn_izq,A.btn_der,A.btn_mas,A.btn_menos):E.addWidget(K)
		E.addStretch(1);B.addLayout(E);F=QHBoxLayout();I=QLabel(_tr('Duración de cada imagen'));I.setStyleSheet(f"color: {DIM};");F.addWidget(I);A.des_dur=Deslizador(*DURACION,decimales=2);A.des_dur.setToolTip(_tr('Segundos que se ve cada imagen'));A.des_dur.changed.connect(A._on_dur);F.addWidget(A.des_dur,1);B.addLayout(F);G=QHBoxLayout();J=QLabel(_tr('Tipo de animación'));J.setStyleSheet(f"color: {DIM};");G.addWidget(J);A.cb_modo=QComboBox()
		for(M,L)in MODOS:A.cb_modo.addItem(_tr(L))
		A.cb_modo.setToolTip(_tr('En bucle vuelve a la primera imagen; boomerang recorre la lista al revés'));A.cb_modo.currentIndexChanged.connect(A._on_modo);G.addWidget(A.cb_modo,1);B.addLayout(G);A.estado_sel=QLabel('');A.estado_sel.setWordWrap(_C);A.estado_sel.setObjectName(_I);B.addWidget(A.estado_sel);H=QHBoxLayout();A.btn_aplicar=QPushButton(_tr('Animar esta superficie'));A.btn_aplicar.setObjectName('primary');A.btn_aplicar.clicked.connect(A._aplicar);A.btn_soltar=QPushButton(_tr('Dejar de animarla'));A.btn_soltar.clicked.connect(A.unassign_requested.emit);H.addWidget(A.btn_aplicar);H.addWidget(A.btn_soltar);B.addLayout(H);C.addWidget(A.caja);D=QHBoxLayout();A.btn_nueva=QPushButton(_tr('Nueva animación'));A.btn_nueva.setToolTip(_tr(_K));A.btn_nueva.clicked.connect(A.create_requested.emit);A.btn_borrar=QPushButton(_tr('Eliminar animación'));A.btn_borrar.setObjectName('danger');A.btn_borrar.clicked.connect(A._borrar);D.addWidget(A.btn_nueva);D.addWidget(A.btn_borrar);D.addStretch(1);C.addLayout(D)
	def load(A,ciclos,imagenes,medidas,editable=_C):
		A._quiet=_C;A.ciclos=[dict(A,refs=list(A[_B]))for A in ciclos];A.imagenes=imagenes or{};A.medidas=medidas or{};A._editable=editable;B=A.lista.currentRow();A._rehacer_lista()
		if A.ciclos:A.lista.setCurrentRow(min(max(B,0),len(A.ciclos)-1))
		A._quiet=_E;A._mostrar(A.lista.currentRow())
	def set_seleccion(A,puede,ciclo,texturas):A._sel={_J:puede,_D:ciclo,_F:tuple(texturas)};A._sync_botones()
	def _rehacer_lista(A):
		A.lista.clear()
		for(E,C)in enumerate(A.ciclos):
			B=QListWidgetItem(_tr('Animación {0}\n{1} imágenes').format(E+1,len(C[_B])));D=A.imagenes.get(C[_B][0]if C[_B]else-1)
			if D is not _A:B.setIcon(QIcon(pil_to_pixmap(D,72)))
			B.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);B.setSizeHint(QSize(96,118));A.lista.addItem(B)
		A.vacio.setVisible(not A.ciclos);A.lista.setVisible(bool(A.ciclos))
	def _actual(A):B=A.lista.currentRow();return A.ciclos[B]if 0<=B<len(A.ciclos)else _A
	def _mostrar(A,_fila=0):
		B=A._actual();A.caja.setVisible(B is not _A)
		if B is _A:A._reloj.stop();A.frame_changed.emit(_A,'',-1);A._sync_botones();return
		G,A._quiet=A._quiet,_C;D=A.tira.currentRow();A.tira.clear()
		for(E,H)in enumerate(B[_B]):
			C=QListWidgetItem(_tr('Primera')if E==0 else str(E+1));F=A.imagenes.get(H)
			if F is not _A:C.setIcon(QIcon(pil_to_pixmap(F,64)))
			C.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);C.setSizeHint(CELDA);A.tira.addItem(C)
		A.tira.setCurrentRow(D if 0<=D<len(B[_B])else-1);A.des_dur.setValue(max(DURACION[0],min(DURACION[1],B[_G]*ESCALA)));A.cb_modo.setCurrentIndex(0 if int(B[_H])&1 else 1);A._quiet=G;A._sync_botones();A._reproducir()
	def _volver_a_animar(A,*B):
		if A.tira.currentRow()>=0:A.tira.setCurrentRow(-1)
		else:A._reproducir()
	def _on_tira(A,fila):
		A._sync_botones()
		if A._quiet:return
		B=A._actual()
		if B is _A:return
		if fila<0:A._reproducir()
		else:A._reloj.stop();A.image_picked.emit(int(B[_B][fila]))
	def _sync_botones(A,*I):
		C=A._actual();B=getattr(A,'_editable',_C);E=A.tira.currentRow();F=len(C[_B])if C else 0;A.btn_izq.setEnabled(B and E>1);A.btn_der.setEnabled(B and 0<E<F-1);A.btn_mas.setEnabled(B and F<MAX_IMAGENES);A.btn_menos.setEnabled(B and E>0 and F>2);A.btn_borrar.setEnabled(B and C is not _A);A.des_dur.setEnabled(B);A.cb_modo.setEnabled(B);A.btn_nueva.setEnabled(B);H=A.lista.currentRow();base=C[_B][0]if C and C[_B]else _A;G=bool(A._sel[_F])and base is not _A and all(A==base for A in A._sel[_F]);A.btn_aplicar.setEnabled(B and G);A.btn_aplicar.setToolTip(_tr('Solo vale en superficies que usen la primera imagen')if not G else _tr('La superficie elegida pasa a animarse'));A.btn_soltar.setEnabled(B and A._sel[_D]is not _A);A.btn_soltar.setToolTip(_tr('La superficie elegida deja de animarse'));A.btn_nueva.setToolTip(_tr(_K)if A._sel[_J]else _tr('Crea una animación eligiendo su primera imagen'))
		if not A._sel[_F]:D=_tr('Haz clic en una superficie del mapa en el visor')
		elif A._sel[_D]is not _A and A._sel[_D]==H:D=_tr('La superficie elegida ya usa esta animación')
		elif A._sel[_D]is not _A:D=_tr('La superficie elegida usa otra animación')
		elif G:D=_tr('Superficie elegida, lista para animarse')
		else:D=_tr('La superficie elegida usa otra textura')
		A.estado_sel.setText(D)
	def _latido(B):
		A=B._actual()
		if A is _A or len(A[_B])<2:return
		D=len(A[_B])
		if int(A[_H])&1:C=B._paso%D
		else:
			E=max(1,2*D-2);C=B._paso%E
			if C>=D:C=E-C
		B._paso+=1;F=A[_B][C];G=_tr(MODOS[0 if int(A[_H])&1 else 1][1]);B.frame_changed.emit(B.imagenes.get(F),_tr('Imagen {0} de {1} · {2} · {3} s').format(C+1,D,G,f"{A[_G]*ESCALA:.2f}"),F)
	def _reproducir(B):
		A=B._actual();B._reloj.stop()
		if B.tira.currentRow()>=0:return
		if A is _A or len(A[_B])<2:B.frame_changed.emit(B.imagenes.get(A[_B][0])if A and A[_B]else _A,_tr('Añade más imágenes para ver la animación')if A else'',A[_B][0]if A and A[_B]else-1);return
		B._paso=0;B._latido();B._reloj.start(max(20,int(float(A[_G])*1000)))
	def _emitir(A):
		if not A._quiet:A.edited.emit([dict(A,refs=list(A[_B]))for A in A.ciclos])
	def _on_dur(A,valor):
		B=A._actual()
		if B is _A or A._quiet:return
		B[_G]=float(valor)/ESCALA;A._reproducir();A._emitir()
	def _on_modo(A,indice):
		B=indice;C=A._actual()
		if C is _A or A._quiet:return
		C[_H]=MODOS[B][0]if B<len(MODOS)else 1;A._reproducir();A._emitir()
	def _mover(B,paso):
		A=B._actual();C=B.tira.currentRow();destino=C+paso
		if A is _A or C<1 or not 1<=destino<len(A[_B]):return
		A[_B][C],A[_B][destino]=A[_B][destino],A[_B][C];B._mostrar();B.tira.setCurrentRow(destino);B._emitir()
	def elegir_imagen(A):
		C=sorted(A.medidas)
		if not C:return
		B=ImagenPicker(A.imagenes,C,A,todas=_C)
		if B.exec_()!=QDialog.Accepted or B.elegida is _A:return
		return int(B.elegida)
	def _anadir(A):
		B=A._actual()
		if B is _A or not B[_B]:return
		E=A.medidas.get(B[_B][0]);D=[A for(A,m)in A.medidas.items()if m==E]
		if not D:return
		C=ImagenPicker(A.imagenes,D,A)
		if C.exec_()!=QDialog.Accepted or C.elegida is _A:return
		B[_B].append(int(C.elegida));A._rehacer_lista();A._mostrar();A._emitir()
	def _quitar(A):
		B=A._actual();C=A.tira.currentRow()
		if B is _A or C<1 or len(B[_B])<=2:return
		B[_B].pop(C);A._rehacer_lista();A._mostrar();A._emitir()
	def _borrar(A):
		B=A.lista.currentRow()
		if not 0<=B<len(A.ciclos):return
		A.ciclos.pop(B);A._rehacer_lista()
		if A.ciclos:A.lista.setCurrentRow(min(B,len(A.ciclos)-1))
		A._mostrar();A._emitir()
	def _aplicar(A):
		B=A.lista.currentRow()
		if 0<=B<len(A.ciclos):A.assign_requested.emit(B)
