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
def _titulo(texto):lab=QLabel(texto);lab.setStyleSheet(f"color: {GOLD}; font-weight: 600;");return lab
def _cabecera(texto):lab=QLabel(texto);lab.setObjectName('h2');return lab
class ImagenPicker(QDialog):
	def __init__(self,imagenes,candidatas,parent=_A,todas=_E):
		C=imagenes;super().__init__(parent);self.setWindowTitle(_tr('Elegir imagen'));self.resize(420,480);self.elegida=_A;A=QVBoxLayout(self)
		if not todas:aviso=QLabel(_tr('Solo aparecen las texturas que miden lo mismo que la primera imagen de la animación'));aviso.setWordWrap(_C);aviso.setObjectName(_I);A.addWidget(aviso)
		self.lista=QListWidget();self.lista.setViewMode(QListWidget.IconMode);self.lista.setIconSize(QSize(72,72));self.lista.setGridSize(QSize(96,108));self.lista.setResizeMode(QListWidget.Adjust);self.lista.setMovement(QListWidget.Static);self.lista.itemDoubleClicked.connect(lambda _i:self.accept())
		for i in candidatas:
			it=QListWidgetItem(str(i+1))
			if C.get(i)is not _A:it.setIcon(QIcon(pil_to_pixmap(C[i],72)))
			it.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);it.setData(Qt.UserRole,i);self.lista.addItem(it)
		A.addWidget(self.lista,1);B=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);B.accepted.connect(self.accept);B.rejected.connect(self.reject);A.addWidget(B)
	def accept(self):it=self.lista.currentItem();self.elegida=it.data(Qt.UserRole)if it is not _A else _A;super().accept()
class AnimTexPanel(QWidget):
	frame_changed=pyqtSignal(object,str,int);image_picked=pyqtSignal(int);edited=pyqtSignal(list);assign_requested=pyqtSignal(int);unassign_requested=pyqtSignal();create_requested=pyqtSignal()
	def __init__(self,parent=_A):
		super().__init__(parent);self.ciclos=[];self.imagenes={};self.medidas={};self._sel={_J:_E,_D:_A,_F:()};self._quiet=_E;self._paso=0;self._reloj=QTimer(self);self._reloj.timeout.connect(self._latido);B=QVBoxLayout(self);B.setContentsMargins(10,10,10,10);B.setSpacing(8);B.addWidget(_cabecera(_tr('Animaciones del mapa')));self.lista=QListWidget();self.lista.setViewMode(QListWidget.IconMode);self.lista.setIconSize(QSize(72,72));self.lista.setGridSize(QSize(100,122));self.lista.setResizeMode(QListWidget.Adjust);self.lista.setMovement(QListWidget.Static);self.lista.setWordWrap(_C);self.lista.setMinimumHeight(150);self.lista.currentRowChanged.connect(self._mostrar);self.lista.itemClicked.connect(self._volver_a_animar);B.addWidget(self.lista,1);self.vacio=QLabel(_tr('Este mapa no tiene animaciones de textura'));self.vacio.setWordWrap(_C);self.vacio.setObjectName(_I);B.addWidget(self.vacio);self.caja=QWidget();A=QVBoxLayout(self.caja);A.setContentsMargins(0,0,0,0);A.setSpacing(8);A.addWidget(_titulo(_tr('Imágenes en orden')));self.tira=QListWidget();self.tira.setViewMode(QListWidget.IconMode);self.tira.setIconSize(QSize(64,64));self.tira.setGridSize(CELDA);self.tira.setFlow(QListWidget.LeftToRight);self.tira.setWrapping(_E);self.tira.setMovement(QListWidget.Static);self.tira.setFixedHeight(140);self.tira.currentRowChanged.connect(self._on_tira);A.addWidget(self.tira);D=QHBoxLayout();self.btn_izq=QPushButton('◀');self.btn_izq.setFixedWidth(38);self.btn_izq.setToolTip(_tr('Mover la imagen hacia atrás'));self.btn_izq.clicked.connect(lambda:self._mover(-1));self.btn_der=QPushButton('▶');self.btn_der.setFixedWidth(38);self.btn_der.setToolTip(_tr('Mover la imagen hacia adelante'));self.btn_der.clicked.connect(lambda:self._mover(1));self.btn_mas=QPushButton(_tr('Añadir imagen'));self.btn_mas.clicked.connect(self._anadir);self.btn_menos=QPushButton(_tr('Quitar imagen'));self.btn_menos.clicked.connect(self._quitar)
		for b in(self.btn_izq,self.btn_der,self.btn_mas,self.btn_menos):D.addWidget(b)
		D.addStretch(1);A.addLayout(D);E=QHBoxLayout();lab=QLabel(_tr('Duración de cada imagen'));lab.setStyleSheet(f"color: {DIM};");E.addWidget(lab);self.des_dur=Deslizador(*DURACION,decimales=2);self.des_dur.setToolTip(_tr('Segundos que se ve cada imagen'));self.des_dur.changed.connect(self._on_dur);E.addWidget(self.des_dur,1);A.addLayout(E);F=QHBoxLayout();H=QLabel(_tr('Tipo de animación'));H.setStyleSheet(f"color: {DIM};");F.addWidget(H);self.cb_modo=QComboBox()
		for(I,n)in MODOS:self.cb_modo.addItem(_tr(n))
		self.cb_modo.setToolTip(_tr('En bucle vuelve a la primera imagen; boomerang recorre la lista al revés'));self.cb_modo.currentIndexChanged.connect(self._on_modo);F.addWidget(self.cb_modo,1);A.addLayout(F);self.estado_sel=QLabel('');self.estado_sel.setWordWrap(_C);self.estado_sel.setObjectName(_I);A.addWidget(self.estado_sel);G=QHBoxLayout();self.btn_aplicar=QPushButton(_tr('Animar esta superficie'));self.btn_aplicar.setObjectName('primary');self.btn_aplicar.clicked.connect(self._aplicar);self.btn_soltar=QPushButton(_tr('Dejar de animarla'));self.btn_soltar.clicked.connect(self.unassign_requested.emit);G.addWidget(self.btn_aplicar);G.addWidget(self.btn_soltar);A.addLayout(G);B.addWidget(self.caja);C=QHBoxLayout();self.btn_nueva=QPushButton(_tr('Nueva animación'));self.btn_nueva.setToolTip(_tr(_K));self.btn_nueva.clicked.connect(self.create_requested.emit);self.btn_borrar=QPushButton(_tr('Eliminar animación'));self.btn_borrar.setObjectName('danger');self.btn_borrar.clicked.connect(self._borrar);C.addWidget(self.btn_nueva);C.addWidget(self.btn_borrar);C.addStretch(1);B.addLayout(C)
	def load(self,ciclos,imagenes,medidas,editable=_C):
		self._quiet=_C;self.ciclos=[dict(A,refs=list(A[_B]))for A in ciclos];self.imagenes=imagenes or{};self.medidas=medidas or{};self._editable=editable;A=self.lista.currentRow();self._rehacer_lista()
		if self.ciclos:self.lista.setCurrentRow(min(max(A,0),len(self.ciclos)-1))
		self._quiet=_E;self._mostrar(self.lista.currentRow())
	def set_seleccion(self,puede,ciclo,texturas):self._sel={_J:puede,_D:ciclo,_F:tuple(texturas)};self._sync_botones()
	def _rehacer_lista(self):
		self.lista.clear()
		for(i,A)in enumerate(self.ciclos):
			it=QListWidgetItem(_tr('Animación {0}\n{1} imágenes').format(i+1,len(A[_B])));B=self.imagenes.get(A[_B][0]if A[_B]else-1)
			if B is not _A:it.setIcon(QIcon(pil_to_pixmap(B,72)))
			it.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);it.setSizeHint(QSize(96,118));self.lista.addItem(it)
		self.vacio.setVisible(not self.ciclos);self.lista.setVisible(bool(self.ciclos))
	def _actual(self):i=self.lista.currentRow();return self.ciclos[i]if 0<=i<len(self.ciclos)else _A
	def _mostrar(self,_fila=0):
		A=self._actual();self.caja.setVisible(A is not _A)
		if A is _A:self._reloj.stop();self.frame_changed.emit(_A,'',-1);self._sync_botones();return
		D,self._quiet=self._quiet,_C;B=self.tira.currentRow();self.tira.clear()
		for(k,ref)in enumerate(A[_B]):
			it=QListWidgetItem(_tr('Primera')if k==0 else str(k+1));C=self.imagenes.get(ref)
			if C is not _A:it.setIcon(QIcon(pil_to_pixmap(C,64)))
			it.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);it.setSizeHint(CELDA);self.tira.addItem(it)
		self.tira.setCurrentRow(B if 0<=B<len(A[_B])else-1);self.des_dur.setValue(max(DURACION[0],min(DURACION[1],A[_G]*ESCALA)));self.cb_modo.setCurrentIndex(0 if int(A[_H])&1 else 1);self._quiet=D;self._sync_botones();self._reproducir()
	def _volver_a_animar(self,*A):
		if self.tira.currentRow()>=0:self.tira.setCurrentRow(-1)
		else:self._reproducir()
	def _on_tira(self,fila):
		self._sync_botones()
		if self._quiet:return
		A=self._actual()
		if A is _A:return
		if fila<0:self._reproducir()
		else:self._reloj.stop();self.image_picked.emit(int(A[_B][fila]))
	def _sync_botones(self,*F):
		A=self._actual();editable=getattr(self,'_editable',_C);C=self.tira.currentRow();n=len(A[_B])if A else 0;self.btn_izq.setEnabled(editable and C>1);self.btn_der.setEnabled(editable and 0<C<n-1);self.btn_mas.setEnabled(editable and n<MAX_IMAGENES);self.btn_menos.setEnabled(editable and C>0 and n>2);self.btn_borrar.setEnabled(editable and A is not _A);self.des_dur.setEnabled(editable);self.cb_modo.setEnabled(editable);self.btn_nueva.setEnabled(editable);E=self.lista.currentRow();base=A[_B][0]if A and A[_B]else _A;D=bool(self._sel[_F])and base is not _A and all(t==base for t in self._sel[_F]);self.btn_aplicar.setEnabled(editable and D);self.btn_aplicar.setToolTip(_tr('Solo vale en superficies que usen la primera imagen')if not D else _tr('La superficie elegida pasa a animarse'));self.btn_soltar.setEnabled(editable and self._sel[_D]is not _A);self.btn_soltar.setToolTip(_tr('La superficie elegida deja de animarse'));self.btn_nueva.setToolTip(_tr(_K)if self._sel[_J]else _tr('Crea una animación eligiendo su primera imagen'))
		if not self._sel[_F]:B=_tr('Haz clic en una superficie del mapa en el visor')
		elif self._sel[_D]is not _A and self._sel[_D]==E:B=_tr('La superficie elegida ya usa esta animación')
		elif self._sel[_D]is not _A:B=_tr('La superficie elegida usa otra animación')
		elif D:B=_tr('Superficie elegida, lista para animarse')
		else:B=_tr('La superficie elegida usa otra textura')
		self.estado_sel.setText(B)
	def _latido(self):
		A=self._actual()
		if A is _A or len(A[_B])<2:return
		n=len(A[_B])
		if int(A[_H])&1:k=self._paso%n
		else:
			B=max(1,2*n-2);k=self._paso%B
			if k>=n:k=B-k
		self._paso+=1;ref=A[_B][k];C=_tr(MODOS[0 if int(A[_H])&1 else 1][1]);self.frame_changed.emit(self.imagenes.get(ref),_tr('Imagen {0} de {1} · {2} · {3} s').format(k+1,n,C,f"{A[_G]*ESCALA:.2f}"),ref)
	def _reproducir(self):
		A=self._actual();self._reloj.stop()
		if self.tira.currentRow()>=0:return
		if A is _A or len(A[_B])<2:self.frame_changed.emit(self.imagenes.get(A[_B][0])if A and A[_B]else _A,_tr('Añade más imágenes para ver la animación')if A else'',A[_B][0]if A and A[_B]else-1);return
		self._paso=0;self._latido();self._reloj.start(max(20,int(float(A[_G])*1000)))
	def _emitir(self):
		if not self._quiet:self.edited.emit([dict(A,refs=list(A[_B]))for A in self.ciclos])
	def _on_dur(self,valor):
		A=self._actual()
		if A is _A or self._quiet:return
		A[_G]=float(valor)/ESCALA;self._reproducir();self._emitir()
	def _on_modo(self,indice):
		A=indice;B=self._actual()
		if B is _A or self._quiet:return
		B[_H]=MODOS[A][0]if A<len(MODOS)else 1;self._reproducir();self._emitir()
	def _mover(self,paso):
		A=self._actual();B=self.tira.currentRow();destino=B+paso
		if A is _A or B<1 or not 1<=destino<len(A[_B]):return
		A[_B][B],A[_B][destino]=A[_B][destino],A[_B][B];self._mostrar();self.tira.setCurrentRow(destino);self._emitir()
	def elegir_imagen(self):
		B=sorted(self.medidas)
		if not B:return
		A=ImagenPicker(self.imagenes,B,self,todas=_C)
		if A.exec_()!=QDialog.Accepted or A.elegida is _A:return
		return int(A.elegida)
	def _anadir(self):
		A=self._actual()
		if A is _A or not A[_B]:return
		D=self.medidas.get(A[_B][0]);C=[i for(i,m)in self.medidas.items()if m==D]
		if not C:return
		B=ImagenPicker(self.imagenes,C,self)
		if B.exec_()!=QDialog.Accepted or B.elegida is _A:return
		A[_B].append(int(B.elegida));self._rehacer_lista();self._mostrar();self._emitir()
	def _quitar(self):
		A=self._actual();B=self.tira.currentRow()
		if A is _A or B<1 or len(A[_B])<=2:return
		A[_B].pop(B);self._rehacer_lista();self._mostrar();self._emitir()
	def _borrar(self):
		A=self.lista.currentRow()
		if not 0<=A<len(self.ciclos):return
		self.ciclos.pop(A);self._rehacer_lista()
		if self.ciclos:self.lista.setCurrentRow(min(A,len(self.ciclos)-1))
		self._mostrar();self._emitir()
	def _aplicar(self):
		A=self.lista.currentRow()
		if 0<=A<len(self.ciclos):self.assign_requested.emit(A)
