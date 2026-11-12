_b='Arrastra aquí una imagen de {0}×{1}'
_a='no se pudo decodificar'
_Z='nombre'
_Y='{0} partes'
_X='sin imagen'
_W='Ninguna textura seleccionada'
_V='paletas'
_U='Partículas'
_T='Barrera del mapa'
_S='Partículas de ambiente'
_R='tex'
_Q='cielos'
_P='crear'
_O='png'
_N='Agua/Lava'
_M='entry'
_L='Textura'
_K='Peso'
_J='Usada por'
_I='Colores'
_H='Tamaño'
_G='img'
_F='Textura {0}'
_E='eliminar'
_D='medida'
_C=False
_B=True
_A=None
from PyQt5.QtCore import Qt,QSize,pyqtSignal
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QListWidget,QListWidgetItem,QLabel,QPushButton,QFrame,QFileDialog,QMessageBox,QSplitter,QTabWidget,QAbstractItemView
from PIL import Image
from.widgets import pil_to_pixmap,FieldGrid,ScaledPreview
from.animtex_tab import AnimTexPanel
from.objtex_tab import ObjTexPanel
from.import rutas,marca
from..core import placeholders
from.theme import DIM
from..core.idioma import t as _tr
ESPECIALES=(10,_S),(19,'Luna'),(20,_T)
ESPECIALES_BT3=(5,'Nubes'),(10,_S),(13,'Tormenta'),(19,'Luna'),(20,_T),(12,_N),(17,'Efecto del escenario'),(9,'Relieve')
PROPIAS={5:'Nubes',9:_N,12:_N,13:_U,17:_U}
ENTRADA_AGUA=12
ENTRADA_BARRERA=20
ENTRADA_NORMALES=9
ENTRADA_EFECTO=17
ENTRADA_MEF=18
ENTRADA_TORMENTA=13
NOMBRES_SALPICADURA='Primera onda','Bruma','Ondas siguientes','Gotas grandes','Gotas pequeñas'
NOMBRES_GEISER='Núcleo','Llama','Humo','Chispas'
NOMBRES_TORMENTA='Rayo 1','Rayo 2','Rayo 3','Destello 1','Destello 2','Destello 3'
CELDA_ESP=QSize(100,132)
REGLAS={10:{_D:_A,_V:(16,),'marca':0},20:{_D:(64,64),_V:_A,'marca':1}}
class TexturesTab(QWidget):
	replace_requested=pyqtSignal(int,object);seleccion_pedida=pyqtSignal(str,int);replace_special_requested=pyqtSignal(int,object);delete_requested=pyqtSignal(object);delete_special_requested=pyqtSignal(int);create_requested=pyqtSignal();subtab_changed=pyqtSignal(int);obj_export_requested=pyqtSignal(int,int);obj_replace_requested=pyqtSignal(int,int);export_all_requested=pyqtSignal();edit_requested=pyqtSignal();sky_requested=pyqtSignal()
	def __init__(self,parent=_A):
		K='primary';F='panel';super().__init__(parent);self.map=_A;self._pick_ctx=_A;self.scene=_A;self.sky_index=-1;self.sky_texturas=set();self.especiales=[];self.current_special=-1;self._cap={_P:_B,_E:_B,_D:_B,_Q:_B};self._quiet=_C;G=QHBoxLayout(self);G.setContentsMargins(0,0,0,0);self.split=QSplitter(Qt.Horizontal);G.addWidget(self.split);self.izquierda=QTabWidget();left=QFrame();left.setObjectName(F);A=QVBoxLayout(left);A.setContentsMargins(10,10,10,10);E=QHBoxLayout();H=QLabel(_tr('Texturas del mapa'));H.setObjectName('h2');E.addWidget(H);E.addStretch(1);self.btn_all=QPushButton(_tr('Exportar todas'));self.btn_all.setToolTip(_tr('Guardar todas las texturas del mapa en una carpeta'));self.btn_all.clicked.connect(self.export_all_requested.emit);E.addWidget(self.btn_all);self.btn_new=QPushButton(_tr('Nueva'));self.btn_new.clicked.connect(self.create_requested.emit);E.addWidget(self.btn_new);A.addLayout(E);self.list=QListWidget();self.list.setViewMode(QListWidget.IconMode);self.list.setIconSize(QSize(84,84));self.list.setGridSize(QSize(108,126));self.list.setResizeMode(QListWidget.Adjust);self.list.setMovement(QListWidget.Static);self.list.setSpacing(4);self.list.setUniformItemSizes(_B);self.list.setWordWrap(_C);self.list.setSelectionMode(QAbstractItemView.ExtendedSelection);self.list.currentRowChanged.connect(self._show);self.list.itemClicked.connect(lambda it:self._show(self.list.row(it)));A.addWidget(self.list,3);A.addSpacing(2);self.head_esp=QLabel(_tr('Texturas especiales'));self.head_esp.setObjectName('h2');A.addWidget(self.head_esp);self.list_esp=QListWidget();self.list_esp.setViewMode(QListWidget.IconMode);self.list_esp.setIconSize(QSize(84,84));self.list_esp.setGridSize(QSize(108,140));self.list_esp.setResizeMode(QListWidget.Adjust);self.list_esp.setMovement(QListWidget.Static);self.list_esp.setFlow(QListWidget.LeftToRight);self.list_esp.setSpacing(4);self.list_esp.setUniformItemSizes(_B);self.list_esp.setWordWrap(_B);self.list_esp.setMinimumHeight(148);self.list_esp.currentRowChanged.connect(lambda r:self._show_special(self._map_esp[r])if 0<=r<len(self._map_esp)else _A);self.list_esp.itemClicked.connect(lambda it:self._fila_esp(self.list_esp.row(it)));A.addWidget(self.list_esp,1);self.head_agua=QLabel(_tr(_N));self.head_agua.setObjectName('dim');self.head_agua.setVisible(_C);A.addWidget(self.head_agua);self.list_agua=QListWidget();self.list_agua.setViewMode(QListWidget.IconMode);self.list_agua.setIconSize(QSize(84,84));self.list_agua.setGridSize(QSize(108,140));self.list_agua.setResizeMode(QListWidget.Adjust);self.list_agua.setMovement(QListWidget.Static);self.list_agua.setFlow(QListWidget.LeftToRight);self.list_agua.setSpacing(4);self.list_agua.setUniformItemSizes(_B);self.list_agua.setWordWrap(_B);self.list_agua.setMinimumHeight(148);self.list_agua.setVisible(_C);self.list_agua.currentRowChanged.connect(lambda r:self._show_special(self._map_agua[r])if 0<=r<len(self._map_agua)else _A);self.list_agua.itemClicked.connect(lambda it:self._fila_agua(self.list_agua.row(it)));A.addWidget(self.list_agua,1);self._map_esp=[];self._map_agua=[];self._cols=A;self._panel_izq=left;self.izquierda.addTab(left,_tr('Texturas'));self.izquierda.tabBar().setObjectName('sub');self.izquierda.currentChanged.connect(self._on_subtab);self.anim=AnimTexPanel();self.anim.frame_changed.connect(self._anim_frame);self.anim.image_picked.connect(self._anim_imagen);self.objs=ObjTexPanel();self.objs.preview.connect(self._obj_mostrar);self.pagina_objs=QFrame();self.pagina_objs.setObjectName(F);I=QVBoxLayout(self.pagina_objs);I.setContentsMargins(0,0,0,0);I.addWidget(self.objs);self.pagina_anim=QFrame();self.pagina_anim.setObjectName(F);J=QVBoxLayout(self.pagina_anim);J.setContentsMargins(0,0,0,0);J.addWidget(self.anim);self.split.addWidget(self.izquierda);B=QSplitter(Qt.Vertical);right=QFrame();right.setObjectName(F);D=QVBoxLayout(right);D.setContentsMargins(12,12,12,12);D.setSpacing(8);self.title=QLabel(_tr(_W));self.title.setObjectName('h1');D.addWidget(self.title);self.preview=ScaledPreview();self.preview.file_dropped.connect(self._on_dropped);D.addWidget(self.preview,2);self.fields=FieldGrid()
		for n in(_H,_I,_J,_K,_L):self.fields.field(n,'—')
		D.addWidget(self.fields);C=QHBoxLayout();self.btn_export=QPushButton(_tr('Exportar PNG'));self.btn_replace=QPushButton(_tr('Reemplazar'));self.btn_replace.setObjectName(K);self.btn_export.clicked.connect(self._export);self.btn_replace.clicked.connect(self._replace);self.btn_export.setEnabled(_C);self.btn_replace.setEnabled(_C);self.btn_edit=QPushButton(_tr('Editar'));self.btn_edit.setEnabled(_C);self.btn_edit.setToolTip(_tr('Cambiar el tamaño y la paleta de esta textura'));self.btn_edit.clicked.connect(self.edit_requested.emit);self.btn_delete=QPushButton(_tr('Eliminar'));self.btn_delete.setEnabled(_C);self.btn_delete.clicked.connect(self._delete);self.btn_pick=QPushButton(_tr('Seleccionar'));self.btn_pick.setToolTip(_tr('Selecciona en la vista todas las partes que usan esta textura'));self.btn_pick.setEnabled(_C);self.btn_pick.clicked.connect(self._pedir_seleccion);self.btn_sky=QPushButton(_tr('Cielos'));self.btn_sky.setObjectName(K);self.btn_sky.setToolTip(_tr('Aplicar un cielo de la galería'));self.btn_sky.setVisible(_C);self.btn_sky.clicked.connect(self.sky_requested.emit);C.addWidget(self.btn_sky);C.addWidget(self.btn_pick);C.addWidget(self.btn_edit);C.addWidget(self.btn_delete);C.addWidget(self.btn_export);C.addWidget(self.btn_replace);D.addLayout(C);B.addWidget(right);self.view_slot=QFrame();self.view_slot.setObjectName(F);self.view_slot.setMinimumHeight(140);self.slot_layout=QVBoxLayout(self.view_slot);self.slot_layout.setContentsMargins(1,1,1,1);B.addWidget(self.view_slot);B.setStretchFactor(0,1);B.setStretchFactor(1,1);B.setSizes([460,300]);self.derecha=B;self.split.addWidget(B);self.split.setStretchFactor(0,3);self.split.setStretchFactor(1,2);self.split.setSizes([760,520])
	def en_animadas(self):return self.izquierda.widget(self.izquierda.currentIndex())is self.pagina_anim
	def en_objetos(self):return self.izquierda.widget(self.izquierda.currentIndex())is self.pagina_objs
	def _obj_mostrar(self,obj,tex):
		D='Solo para las texturas del mapa';C='medidas';A=self.objs.objetos[obj]if 0<=obj<len(self.objs.objetos)else _A;B=self.objs.imagen(obj,tex);self.title.setText(_tr('Objeto {0} · textura {1}').format(obj+1,tex+1)if A else _tr(_W));self.preview.set_image(pil_to_pixmap(B)if B is not _A else _A,_tr(_X));self.fields.clear_values()
		if A is _A or not 0<=tex<len(A[C]):return
		w,E,F,G=A[C][tex];self.fields.set(_H,f"{w} × {E}");self.fields.set(_I,F);self.fields.set(_J,_tr('Objeto {0}').format(obj+1));self.fields.set(_K,f"{G/1024:.0f} KB");self.fields.set(_L,_tr(_F).format(tex+1));self._pick_ctx='objeto',obj;self.btn_pick.setVisible(_B);self.btn_pick.setEnabled(_B)
		for b in(self.btn_export,self.btn_replace):b.setVisible(_B);b.setEnabled(_B)
		self.btn_edit.setVisible(_B);self.btn_edit.setEnabled(_C);self.btn_edit.setToolTip(_tr(D));self.btn_delete.setVisible(_B);self.btn_delete.setEnabled(_C);self.btn_delete.setToolTip(_tr(D));self.btn_sky.setVisible(_C)
	def _on_subtab(self,indice):
		A=indice;self.subtab_changed.emit(A);B=self.izquierda.widget(A)is self._panel_izq;D=self.izquierda.widget(A)is self.pagina_objs
		for b in(self.btn_export,self.btn_replace,self.btn_edit,self.btn_delete,self.btn_sky):b.setVisible(B or D)
		if B:
			C=self.list.currentRow()
			if self.current_special>=0:self._show_special(self.current_special)
			elif C>=0:self._show(C)
		elif self.izquierda.widget(A)is self.pagina_anim:self.anim._reproducir()
		else:E,k=self.objs.seleccion();self._obj_mostrar(E or 0,k or 0)
		F=self.izquierda.widget(A)is self.pagina_anim
		if F:self._reparto=self.split.sizes(),self.derecha.sizes();ancho=max(700,sum(self.split.sizes()));self.split.setSizes([int(ancho*.5),int(ancho*.5)]);self.derecha.setSizes([300,480])
		elif getattr(self,'_reparto',_A):self.split.setSizes(self._reparto[0]);self.derecha.setSizes(self._reparto[1]);self._reparto=_A
	def _anim_frame(self,img,texto,indice):
		A=indice
		if not self.en_animadas():return
		self.title.setText(texto or _tr('Ninguna animación seleccionada'));self.preview.set_image(pil_to_pixmap(img)if img is not _A else _A,_tr(_X))
		for b in(self.btn_export,self.btn_replace,self.btn_edit,self.btn_delete,self.btn_sky):b.setVisible(_C)
		if self.map is not _A and 0<=A<len(self.map.textures):t=self.map.textures[A];self.fields.set(_H,f"{t.width} × {t.height}");self.fields.set(_I,t.n_colors);self.fields.set(_J,_tr(_Y).format(sum(1 for p in self.map.parts if p.tex_index==A)));self.fields.set(_K,f"{t.pix_size/1024:.0f} KB");self.fields.set(_L,_tr(_F).format(A))
		else:self.fields.clear_values()
	def _anim_imagen(self,indice):
		A=indice
		if self.map is _A or not 0<=A<len(self.map.textures):return
		self._quiet=_B;self.list.setCurrentRow(A);self._quiet=_C;self._show(A);self._pick_ctx='animada',A
		for b in(self.btn_export,self.btn_replace,self.btn_edit,self.btn_delete,self.btn_sky):b.setVisible(_B)
		self.fields.set(_L,_tr(_F).format(A))
	def set_animadas(self,activa):
		A=activa;B=self.izquierda.indexOf(self.pagina_anim)>=0
		if A and not B:self.izquierda.insertTab(1,self.pagina_anim,_tr('Animadas'))
		elif not A and B:self.izquierda.removeTab(self.izquierda.indexOf(self.pagina_anim))
	def set_objetos(self,activa):
		A=activa;B=self.izquierda.indexOf(self.pagina_objs)>=0
		if A and not B:self.izquierda.addTab(self.pagina_objs,_tr('Objetos'))
		elif not A and B:self.izquierda.removeTab(self.izquierda.indexOf(self.pagina_objs))
	def set_capacidades(self,crear=_B,eliminar=_B,medida=_B,cielos=_B):
		D=cielos;C=medida;B=eliminar;A=crear;self._cap={_P:A,_E:B,_D:C,_Q:D};self.btn_new.setVisible(A);self.btn_delete.setVisible(B);self.btn_edit.setVisible(C)
		if not D:self.btn_sky.setVisible(_C)
	def set_reparto(self,mitades):self._cols.setStretchFactor(self.list,2 if mitades else 3);self._cols.setStretchFactor(self.list_esp,1);self._cols.setStretchFactor(self.list_agua,1)
	def load_special(self,entradas):
		B=entradas;self._quiet=_B;C=self.current_special;self.especiales=B;self.list_esp.clear();self.list_agua.clear();self._map_esp,self._map_agua=[],[]
		for(i,A)in enumerate(B):
			F=A[_R]is _A;etiqueta=_tr(A[_Z])
			if A.get('total',1)>1:etiqueta+=f" {A["sub"]+1}"
			it=QListWidgetItem(etiqueta+(_tr('\n(vacía)')if F else''));D=A[_G]if A[_G]is not _A else placeholders.especial(A[_M])
			if D is not _A:it.setIcon(QIcon(pil_to_pixmap(D,84)))
			it.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);it.setSizeHint(CELDA_ESP)
			if A[_M]in(ENTRADA_AGUA,ENTRADA_NORMALES,ENTRADA_EFECTO):self._map_agua.append(i);self.list_agua.addItem(it)
			else:self._map_esp.append(i);self.list_esp.addItem(it)
		self.head_esp.setVisible(_B);self.list_esp.setVisible(_B);E=bool(self._map_agua);self.head_agua.setVisible(E);self.list_agua.setVisible(E);self._quiet=_C
		if 0<=C<len(B):self._show_special(C)
	def _delete(self):
		if self.current_special>=0:
			if self.btn_delete.isEnabled():self.delete_special_requested.emit(self.current_special)
		else:
			A=sorted(self.list.row(it)for it in self.list.selectedItems())
			if not A and self.list.currentRow()>=0:A=[self.list.currentRow()]
			if A:self.delete_requested.emit(A)
	def keyPressEvent(self,ev):
		if ev.key()==Qt.Key_Delete:self._delete();return
		super().keyPressEvent(ev)
	def set_sky_index(self,indices):
		if isinstance(indices,int):indices=[indices]
		self.sky_texturas={int(i)for i in indices if int(i)>=0};self.sky_index=min(self.sky_texturas)if self.sky_texturas else-1;self._sync_sky()
	def _sync_sky(self):
		if not self._cap[_Q]or self.izquierda.currentWidget()is not self._panel_izq:self.btn_sky.setVisible(_C);return
		self.btn_sky.setVisible(self.current_special<0 and self.list.currentRow()in self.sky_texturas)
	def load(self,m,sc):
		self.map,self.scene=m,sc;self.current_special=-1;self.list.clear()
		for t in m.textures:
			A=sc.images[t.index]if t.index<len(sc.images)else _A;it=QListWidgetItem(_tr(_F).format(t.index))
			if A is not _A:it.setIcon(QIcon(pil_to_pixmap(A,84)))
			it.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);self.list.addItem(it)
		if m.textures:self.list.setCurrentRow(0)
	def take_view(self,widget):
		A=widget
		if A.parent()is not self.view_slot:self.slot_layout.addWidget(A)
	def current_index(self):return self.list.currentRow()
	def refresh_current(self):self._show(self.list.currentRow())
	def refresh_icon(self,index):
		A=self.scene.images[index]if index<len(self.scene.images)else _A
		if A is not _A and index<self.list.count():self.list.item(index).setIcon(QIcon(pil_to_pixmap(A,84)))
	def _current_image(self):
		if self.current_special>=0:return self.especiales[self.current_special][_G]
		row=self.list.currentRow()
		if self.scene is _A or row<0:return
		return self.scene.images[row]
	def _current_tex(self):
		if self.current_special>=0:return self.especiales[self.current_special][_R]
		row=self.list.currentRow()
		if self.map is _A or row<0:return
		return self.map.textures[row]
	def _export(self):
		if self.en_objetos():
			A,k=self.objs.seleccion()
			if A is not _A:self.obj_export_requested.emit(A,k)
			return
		B=self._current_image()
		if B is _A:return
		C=self.title.text().replace(' ','_').lower()if self.current_special>=0 else f"textura_{self.list.currentRow():02d}";path,D=QFileDialog.getSaveFileName(self,'Exportar textura',rutas.inicial(_O,f"{C}.png"),_tr('PNG (*.png)'))
		if path:rutas.recordar(_O,path);B.save(path)
	def _replace(self):
		if self.en_objetos():
			A,k=self.objs.seleccion()
			if A is not _A:self.obj_replace_requested.emit(A,k)
			return
		path,B=QFileDialog.getOpenFileName(self,_tr('Elegir imagen'),rutas.inicial(_O),_tr('Imágenes (*.png *.bmp *.tga *.jpg *.jpeg *.gif)'))
		if path:rutas.recordar(_O,path);self._on_dropped(path)
	def _on_dropped(self,path):
		t=self._current_tex()
		if t is _A and self.current_special<0:return
		try:A=Image.open(path).convert('RGBA')
		except Exception as exc:marca.error(self,_tr('No se pudo abrir la imagen'),str(exc));return
		if self.current_special>=0:
			if self.btn_replace.isEnabled():self.replace_special_requested.emit(self.current_special,A)
		else:self.replace_requested.emit(self.list.currentRow(),A)
	def _fila_agua(self,fila):
		if 0<=fila<len(self._map_agua):self._show_special(self._map_agua[fila])
	def _fila_esp(self,fila):
		if 0<=fila<len(self._map_esp):self._show_special(self._map_esp[fila])
	def _show_special(self,row):
		F='Se añade desde la pestaña {0}'
		if self._quiet or row is _A or row<0 or row>=len(self.especiales):return
		self._quiet=_B;self.list.setCurrentRow(-1)
		for(G,mapa)in((self.list_esp,self._map_esp),(self.list_agua,self._map_agua)):G.setCurrentRow(mapa.index(row)if row in mapa else-1)
		self._quiet=_C;A=self.especiales[row];self.current_special=row;t=A[_R];B=PROPIAS.get(A[_M],'');self._pick_ctx=_A;self.btn_pick.setVisible(_C);self.title.setText(_tr(A[_Z]));D=A[_G]if A[_G]is not _A else placeholders.especial(A[_M])
		if t is not _A:C=_tr(_a)
		elif B:C=_tr(F).format(_tr(B))
		else:C=_tr('ranura vacía: arrastra una imagen para crearla')
		self.preview.set_image(pil_to_pixmap(D)if D is not _A else _A,C);self.fields.set(_H,f"{t.width} × {t.height}"if t else'—');self.fields.set(_I,t.n_colors if t else'—');self.fields.set(_J,_tr('el motor'));self.fields.set(_K,f"{t.pix_size/1024:.0f} KB"if t else'—');self.btn_export.setEnabled(A[_G]is not _A);self.btn_edit.setEnabled(self._cap[_D]and t is not _A);self.btn_delete.setVisible(self._cap[_E]and not B);self.btn_delete.setEnabled(self._cap[_E]and t is not _A and not B);self.btn_replace.setEnabled(t is not _A or self._cap[_P]and not B);H=REGLAS.get(A[_M],{});E=H.get(_D)
		if t is _A and B:aviso=_tr(F).format(_tr(B))
		elif E:aviso=_tr(_b).format(*E)
		else:aviso=_tr('Arrastra aquí una imagen para reemplazarla')
		self.preview.setToolTip(aviso);self._sync_sky()
	def _pedir_seleccion(self):
		if self._pick_ctx is not _A:self.seleccion_pedida.emit(*self._pick_ctx)
	def _show(self,row):
		if self.map is _A or row<0 or row>=len(self.map.textures):return
		if not self._quiet:self._quiet=_B;self.list_esp.setCurrentRow(-1);self.list_agua.setCurrentRow(-1);self._quiet=_C
		self.current_special=-1;self._pick_ctx='mapa',row;self.btn_pick.setVisible(_B);self.btn_pick.setEnabled(_B);t=self.map.textures[row];A=self.scene.images[row]if row<len(self.scene.images)else _A;self.title.setText(_tr(_F).format(row));self.preview.set_image(pil_to_pixmap(A)if A is not _A else _A,_a);self.btn_export.setEnabled(A is not _A);self.btn_replace.setEnabled(A is not _A);self.btn_edit.setEnabled(_B);self.preview.setToolTip(_tr(_b).format(t.width,t.height));B=sum(1 for p in self.map.parts if p.tex_index==row);self.fields.set(_H,f"{t.width} × {t.height}");self.fields.set(_I,t.n_colors);self.fields.set(_J,_tr(_Y).format(B));self.fields.set(_K,f"{t.pix_size/1024:.0f} KB");self.fields.set(_L,_tr(_F).format(row));self.btn_delete.setVisible(self._cap[_E]);self.btn_delete.setEnabled(self._cap[_E]and len(self.map.textures)>1);self.btn_edit.setEnabled(self._cap[_D]);self._sync_sky()
