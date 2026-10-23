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
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QListWidget,QListWidgetItem,QLabel,QPushButton,QFrame,QFileDialog,QMessageBox,QSplitter,QTabWidget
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
	replace_requested=pyqtSignal(int,object);seleccion_pedida=pyqtSignal(str,int);replace_special_requested=pyqtSignal(int,object);delete_requested=pyqtSignal(int);delete_special_requested=pyqtSignal(int);create_requested=pyqtSignal();subtab_changed=pyqtSignal(int);obj_export_requested=pyqtSignal(int,int);obj_replace_requested=pyqtSignal(int,int);export_all_requested=pyqtSignal();edit_requested=pyqtSignal();sky_requested=pyqtSignal()
	def __init__(A,parent=_A):
		N='primary';G='panel';super().__init__(parent);A.map=_A;A._pick_ctx=_A;A.scene=_A;A.sky_index=-1;A.sky_texturas=set();A.especiales=[];A.current_special=-1;A._cap={_P:_B,_E:_B,_D:_B,_Q:_B};A._quiet=_C;J=QHBoxLayout(A);J.setContentsMargins(0,0,0,0);A.split=QSplitter(Qt.Horizontal);J.addWidget(A.split);A.izquierda=QTabWidget();H=QFrame();H.setObjectName(G);B=QVBoxLayout(H);B.setContentsMargins(10,10,10,10);F=QHBoxLayout();K=QLabel(_tr('Texturas del mapa'));K.setObjectName('h2');F.addWidget(K);F.addStretch(1);A.btn_all=QPushButton(_tr('Exportar todas'));A.btn_all.setToolTip(_tr('Guardar todas las texturas del mapa en una carpeta'));A.btn_all.clicked.connect(A.export_all_requested.emit);F.addWidget(A.btn_all);A.btn_new=QPushButton(_tr('Nueva'));A.btn_new.clicked.connect(A.create_requested.emit);F.addWidget(A.btn_new);B.addLayout(F);A.list=QListWidget();A.list.setViewMode(QListWidget.IconMode);A.list.setIconSize(QSize(84,84));A.list.setGridSize(QSize(108,126));A.list.setResizeMode(QListWidget.Adjust);A.list.setMovement(QListWidget.Static);A.list.setSpacing(4);A.list.setUniformItemSizes(_B);A.list.setWordWrap(_C);A.list.currentRowChanged.connect(A._show);A.list.itemClicked.connect(lambda it:A._show(A.list.row(it)));B.addWidget(A.list,3);B.addSpacing(2);A.head_esp=QLabel(_tr('Texturas especiales'));A.head_esp.setObjectName('h2');B.addWidget(A.head_esp);A.list_esp=QListWidget();A.list_esp.setViewMode(QListWidget.IconMode);A.list_esp.setIconSize(QSize(84,84));A.list_esp.setGridSize(QSize(108,140));A.list_esp.setResizeMode(QListWidget.Adjust);A.list_esp.setMovement(QListWidget.Static);A.list_esp.setFlow(QListWidget.LeftToRight);A.list_esp.setSpacing(4);A.list_esp.setUniformItemSizes(_B);A.list_esp.setWordWrap(_B);A.list_esp.setMinimumHeight(148);A.list_esp.currentRowChanged.connect(lambda r:A._show_special(A._map_esp[r])if 0<=r<len(A._map_esp)else _A);A.list_esp.itemClicked.connect(lambda it:A._fila_esp(A.list_esp.row(it)));B.addWidget(A.list_esp,1);A.head_agua=QLabel(_tr(_N));A.head_agua.setObjectName('dim');A.head_agua.setVisible(_C);B.addWidget(A.head_agua);A.list_agua=QListWidget();A.list_agua.setViewMode(QListWidget.IconMode);A.list_agua.setIconSize(QSize(84,84));A.list_agua.setGridSize(QSize(108,140));A.list_agua.setResizeMode(QListWidget.Adjust);A.list_agua.setMovement(QListWidget.Static);A.list_agua.setFlow(QListWidget.LeftToRight);A.list_agua.setSpacing(4);A.list_agua.setUniformItemSizes(_B);A.list_agua.setWordWrap(_B);A.list_agua.setMinimumHeight(148);A.list_agua.setVisible(_C);A.list_agua.currentRowChanged.connect(lambda r:A._show_special(A._map_agua[r])if 0<=r<len(A._map_agua)else _A);A.list_agua.itemClicked.connect(lambda it:A._fila_agua(A.list_agua.row(it)));B.addWidget(A.list_agua,1);A._map_esp=[];A._map_agua=[];A._cols=B;A._panel_izq=H;A.izquierda.addTab(H,_tr('Texturas'));A.izquierda.tabBar().setObjectName('sub');A.izquierda.currentChanged.connect(A._on_subtab);A.anim=AnimTexPanel();A.anim.frame_changed.connect(A._anim_frame);A.anim.image_picked.connect(A._anim_imagen);A.objs=ObjTexPanel();A.objs.preview.connect(A._obj_mostrar);A.pagina_objs=QFrame();A.pagina_objs.setObjectName(G);L=QVBoxLayout(A.pagina_objs);L.setContentsMargins(0,0,0,0);L.addWidget(A.objs);A.pagina_anim=QFrame();A.pagina_anim.setObjectName(G);M=QVBoxLayout(A.pagina_anim);M.setContentsMargins(0,0,0,0);M.addWidget(A.anim);A.split.addWidget(A.izquierda);C=QSplitter(Qt.Vertical);I=QFrame();I.setObjectName(G);E=QVBoxLayout(I);E.setContentsMargins(12,12,12,12);E.setSpacing(8);A.title=QLabel(_tr(_W));A.title.setObjectName('h1');E.addWidget(A.title);A.preview=ScaledPreview();A.preview.file_dropped.connect(A._on_dropped);E.addWidget(A.preview,2);A.fields=FieldGrid()
		for O in(_H,_I,_J,_K,_L):A.fields.field(O,'—')
		E.addWidget(A.fields);D=QHBoxLayout();A.btn_export=QPushButton(_tr('Exportar PNG'));A.btn_replace=QPushButton(_tr('Reemplazar'));A.btn_replace.setObjectName(N);A.btn_export.clicked.connect(A._export);A.btn_replace.clicked.connect(A._replace);A.btn_export.setEnabled(_C);A.btn_replace.setEnabled(_C);A.btn_edit=QPushButton(_tr('Editar'));A.btn_edit.setEnabled(_C);A.btn_edit.setToolTip(_tr('Cambiar el tamaño y la paleta de esta textura'));A.btn_edit.clicked.connect(A.edit_requested.emit);A.btn_delete=QPushButton(_tr('Eliminar'));A.btn_delete.setEnabled(_C);A.btn_delete.clicked.connect(A._delete);A.btn_pick=QPushButton(_tr('Seleccionar'));A.btn_pick.setToolTip(_tr('Selecciona en la vista todas las partes que usan esta textura'));A.btn_pick.setEnabled(_C);A.btn_pick.clicked.connect(A._pedir_seleccion);A.btn_sky=QPushButton(_tr('Cielos'));A.btn_sky.setObjectName(N);A.btn_sky.setToolTip(_tr('Aplicar un cielo de la galería'));A.btn_sky.setVisible(_C);A.btn_sky.clicked.connect(A.sky_requested.emit);D.addWidget(A.btn_sky);D.addWidget(A.btn_pick);D.addWidget(A.btn_edit);D.addWidget(A.btn_delete);D.addWidget(A.btn_export);D.addWidget(A.btn_replace);E.addLayout(D);C.addWidget(I);A.view_slot=QFrame();A.view_slot.setObjectName(G);A.view_slot.setMinimumHeight(140);A.slot_layout=QVBoxLayout(A.view_slot);A.slot_layout.setContentsMargins(1,1,1,1);C.addWidget(A.view_slot);C.setStretchFactor(0,1);C.setStretchFactor(1,1);C.setSizes([460,300]);A.derecha=C;A.split.addWidget(C);A.split.setStretchFactor(0,3);A.split.setStretchFactor(1,2);A.split.setSizes([760,520])
	def en_animadas(A):return A.izquierda.widget(A.izquierda.currentIndex())is A.pagina_anim
	def en_objetos(A):return A.izquierda.widget(A.izquierda.currentIndex())is A.pagina_objs
	def _obj_mostrar(A,obj,tex):
		G='Solo para las texturas del mapa';F='medidas';B=obj;C=A.objs.objetos[B]if 0<=B<len(A.objs.objetos)else _A;D=A.objs.imagen(B,tex);A.title.setText(_tr('Objeto {0} · textura {1}').format(B+1,tex+1)if C else _tr(_W));A.preview.set_image(pil_to_pixmap(D)if D is not _A else _A,_tr(_X));A.fields.clear_values()
		if C is _A or not 0<=tex<len(C[F]):return
		H,I,J,K=C[F][tex];A.fields.set(_H,f"{H} × {I}");A.fields.set(_I,J);A.fields.set(_J,_tr('Objeto {0}').format(B+1));A.fields.set(_K,f"{K/1024:.0f} KB");A.fields.set(_L,_tr(_F).format(tex+1));A._pick_ctx='objeto',B;A.btn_pick.setVisible(_B);A.btn_pick.setEnabled(_B)
		for E in(A.btn_export,A.btn_replace):E.setVisible(_B);E.setEnabled(_B)
		A.btn_edit.setVisible(_B);A.btn_edit.setEnabled(_C);A.btn_edit.setToolTip(_tr(G));A.btn_delete.setVisible(_B);A.btn_delete.setEnabled(_C);A.btn_delete.setToolTip(_tr(G));A.btn_sky.setVisible(_C)
	def _on_subtab(A,indice):
		B=indice;A.subtab_changed.emit(B);C=A.izquierda.widget(B)is A._panel_izq;E=A.izquierda.widget(B)is A.pagina_objs
		for F in(A.btn_export,A.btn_replace,A.btn_edit,A.btn_delete,A.btn_sky):F.setVisible(C or E)
		if C:
			D=A.list.currentRow()
			if A.current_special>=0:A._show_special(A.current_special)
			elif D>=0:A._show(D)
		elif A.izquierda.widget(B)is A.pagina_anim:A.anim._reproducir()
		else:G,H=A.objs.seleccion();A._obj_mostrar(G or 0,H or 0)
		I=A.izquierda.widget(B)is A.pagina_anim
		if I:A._reparto=A.split.sizes(),A.derecha.sizes();ancho=max(700,sum(A.split.sizes()));A.split.setSizes([int(ancho*.5),int(ancho*.5)]);A.derecha.setSizes([300,480])
		elif getattr(A,'_reparto',_A):A.split.setSizes(A._reparto[0]);A.derecha.setSizes(A._reparto[1]);A._reparto=_A
	def _anim_frame(A,img,texto,indice):
		B=indice
		if not A.en_animadas():return
		A.title.setText(texto or _tr('Ninguna animación seleccionada'));A.preview.set_image(pil_to_pixmap(img)if img is not _A else _A,_tr(_X))
		for D in(A.btn_export,A.btn_replace,A.btn_edit,A.btn_delete,A.btn_sky):D.setVisible(_C)
		if A.map is not _A and 0<=B<len(A.map.textures):C=A.map.textures[B];A.fields.set(_H,f"{C.width} × {C.height}");A.fields.set(_I,C.n_colors);A.fields.set(_J,_tr(_Y).format(sum(1 for p in A.map.parts if p.tex_index==B)));A.fields.set(_K,f"{C.pix_size/1024:.0f} KB");A.fields.set(_L,_tr(_F).format(B))
		else:A.fields.clear_values()
	def _anim_imagen(A,indice):
		B=indice
		if A.map is _A or not 0<=B<len(A.map.textures):return
		A._quiet=_B;A.list.setCurrentRow(B);A._quiet=_C;A._show(B);A._pick_ctx='animada',B
		for C in(A.btn_export,A.btn_replace,A.btn_edit,A.btn_delete,A.btn_sky):C.setVisible(_B)
		A.fields.set(_L,_tr(_F).format(B))
	def set_animadas(A,activa):
		B=activa;C=A.izquierda.indexOf(A.pagina_anim)>=0
		if B and not C:A.izquierda.insertTab(1,A.pagina_anim,_tr('Animadas'))
		elif not B and C:A.izquierda.removeTab(A.izquierda.indexOf(A.pagina_anim))
	def set_objetos(A,activa):
		B=activa;C=A.izquierda.indexOf(A.pagina_objs)>=0
		if B and not C:A.izquierda.addTab(A.pagina_objs,_tr('Objetos'))
		elif not B and C:A.izquierda.removeTab(A.izquierda.indexOf(A.pagina_objs))
	def set_capacidades(A,crear=_B,eliminar=_B,medida=_B,cielos=_B):
		E=cielos;D=medida;C=eliminar;B=crear;A._cap={_P:B,_E:C,_D:D,_Q:E};A.btn_new.setVisible(B);A.btn_delete.setVisible(C);A.btn_edit.setVisible(D)
		if not E:A.btn_sky.setVisible(_C)
	def set_reparto(A,mitades):A._cols.setStretchFactor(A.list,2 if mitades else 3);A._cols.setStretchFactor(A.list_esp,1);A._cols.setStretchFactor(A.list_agua,1)
	def load_special(A,entradas):
		D=entradas;A._quiet=_B;E=A.current_special;A.especiales=D;A.list_esp.clear();A.list_agua.clear();A._map_esp,A._map_agua=[],[]
		for(F,B)in enumerate(D):
			I=B[_R]is _A;etiqueta=_tr(B[_Z])
			if B.get('total',1)>1:etiqueta+=f" {B["sub"]+1}"
			C=QListWidgetItem(etiqueta+(_tr('\n(vacía)')if I else''));G=B[_G]if B[_G]is not _A else placeholders.especial(B[_M])
			if G is not _A:C.setIcon(QIcon(pil_to_pixmap(G,84)))
			C.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);C.setSizeHint(CELDA_ESP)
			if B[_M]in(ENTRADA_AGUA,ENTRADA_NORMALES,ENTRADA_EFECTO):A._map_agua.append(F);A.list_agua.addItem(C)
			else:A._map_esp.append(F);A.list_esp.addItem(C)
		A.head_esp.setVisible(_B);A.list_esp.setVisible(_B);H=bool(A._map_agua);A.head_agua.setVisible(H);A.list_agua.setVisible(H);A._quiet=_C
		if 0<=E<len(D):A._show_special(E)
	def _delete(A):
		if A.current_special>=0:
			if A.btn_delete.isEnabled():A.delete_special_requested.emit(A.current_special)
		elif A.list.currentRow()>=0:A.delete_requested.emit(A.list.currentRow())
	def keyPressEvent(A,ev):
		if ev.key()==Qt.Key_Delete:A._delete();return
		super().keyPressEvent(ev)
	def set_sky_index(A,indices):
		if isinstance(indices,int):indices=[indices]
		A.sky_texturas={int(A)for A in indices if int(A)>=0};A.sky_index=min(A.sky_texturas)if A.sky_texturas else-1;A._sync_sky()
	def _sync_sky(A):
		if not A._cap[_Q]or A.izquierda.currentWidget()is not A._panel_izq:A.btn_sky.setVisible(_C);return
		A.btn_sky.setVisible(A.current_special<0 and A.list.currentRow()in A.sky_texturas)
	def load(A,m,sc):
		A.map,A.scene=m,sc;A.current_special=-1;A.list.clear()
		for B in m.textures:
			D=sc.images[B.index]if B.index<len(sc.images)else _A;C=QListWidgetItem(_tr(_F).format(B.index))
			if D is not _A:C.setIcon(QIcon(pil_to_pixmap(D,84)))
			C.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);A.list.addItem(C)
		if m.textures:A.list.setCurrentRow(0)
	def take_view(A,widget):
		B=widget
		if B.parent()is not A.view_slot:A.slot_layout.addWidget(B)
	def current_index(A):return A.list.currentRow()
	def refresh_current(A):A._show(A.list.currentRow())
	def refresh_icon(A,index):
		B=A.scene.images[index]if index<len(A.scene.images)else _A
		if B is not _A and index<A.list.count():A.list.item(index).setIcon(QIcon(pil_to_pixmap(B,84)))
	def _current_image(A):
		if A.current_special>=0:return A.especiales[A.current_special][_G]
		B=A.list.currentRow()
		if A.scene is _A or B<0:return
		return A.scene.images[B]
	def _current_tex(A):
		if A.current_special>=0:return A.especiales[A.current_special][_R]
		B=A.list.currentRow()
		if A.map is _A or B<0:return
		return A.map.textures[B]
	def _export(A):
		if A.en_objetos():
			C,E=A.objs.seleccion()
			if C is not _A:A.obj_export_requested.emit(C,E)
			return
		D=A._current_image()
		if D is _A:return
		F=A.title.text().replace(' ','_').lower()if A.current_special>=0 else f"textura_{A.list.currentRow():02d}";B,G=QFileDialog.getSaveFileName(A,'Exportar textura',rutas.inicial(_O,f"{F}.png"),_tr('PNG (*.png)'))
		if B:rutas.recordar(_O,B);D.save(B)
	def _replace(A):
		if A.en_objetos():
			C,D=A.objs.seleccion()
			if C is not _A:A.obj_replace_requested.emit(C,D)
			return
		B,E=QFileDialog.getOpenFileName(A,_tr('Elegir imagen'),rutas.inicial(_O),_tr('Imágenes (*.png *.bmp *.tga *.jpg *.jpeg *.gif)'))
		if B:rutas.recordar(_O,B);A._on_dropped(B)
	def _on_dropped(A,path):
		C=A._current_tex()
		if C is _A and A.current_special<0:return
		try:B=Image.open(path).convert('RGBA')
		except Exception as D:marca.error(A,_tr('No se pudo abrir la imagen'),str(D));return
		if A.current_special>=0:
			if A.btn_replace.isEnabled():A.replace_special_requested.emit(A.current_special,B)
		else:A.replace_requested.emit(A.list.currentRow(),B)
	def _fila_agua(A,fila):
		if 0<=fila<len(A._map_agua):A._show_special(A._map_agua[fila])
	def _fila_esp(A,fila):
		if 0<=fila<len(A._map_esp):A._show_special(A._map_esp[fila])
	def _show_special(A,row):
		I='Se añade desde la pestaña {0}';D=row
		if A._quiet or D is _A or D<0 or D>=len(A.especiales):return
		A._quiet=_B;A.list.setCurrentRow(-1)
		for(J,mapa)in((A.list_esp,A._map_esp),(A.list_agua,A._map_agua)):J.setCurrentRow(mapa.index(D)if D in mapa else-1)
		A._quiet=_C;C=A.especiales[D];A.current_special=D;B=C[_R];E=PROPIAS.get(C[_M],'');A._pick_ctx=_A;A.btn_pick.setVisible(_C);A.title.setText(_tr(C[_Z]));G=C[_G]if C[_G]is not _A else placeholders.especial(C[_M])
		if B is not _A:F=_tr(_a)
		elif E:F=_tr(I).format(_tr(E))
		else:F=_tr('ranura vacía: arrastra una imagen para crearla')
		A.preview.set_image(pil_to_pixmap(G)if G is not _A else _A,F);A.fields.set(_H,f"{B.width} × {B.height}"if B else'—');A.fields.set(_I,B.n_colors if B else'—');A.fields.set(_J,_tr('el motor'));A.fields.set(_K,f"{B.pix_size/1024:.0f} KB"if B else'—');A.btn_export.setEnabled(C[_G]is not _A);A.btn_edit.setEnabled(A._cap[_D]and B is not _A);A.btn_delete.setVisible(A._cap[_E]and not E);A.btn_delete.setEnabled(A._cap[_E]and B is not _A and not E);A.btn_replace.setEnabled(B is not _A or A._cap[_P]and not E);K=REGLAS.get(C[_M],{});H=K.get(_D)
		if B is _A and E:aviso=_tr(I).format(_tr(E))
		elif H:aviso=_tr(_b).format(*H)
		else:aviso=_tr('Arrastra aquí una imagen para reemplazarla')
		A.preview.setToolTip(aviso);A._sync_sky()
	def _pedir_seleccion(A):
		if A._pick_ctx is not _A:A.seleccion_pedida.emit(*A._pick_ctx)
	def _show(A,row):
		B=row
		if A.map is _A or B<0 or B>=len(A.map.textures):return
		if not A._quiet:A._quiet=_B;A.list_esp.setCurrentRow(-1);A.list_agua.setCurrentRow(-1);A._quiet=_C
		A.current_special=-1;A._pick_ctx='mapa',B;A.btn_pick.setVisible(_B);A.btn_pick.setEnabled(_B);C=A.map.textures[B];D=A.scene.images[B]if B<len(A.scene.images)else _A;A.title.setText(_tr(_F).format(B));A.preview.set_image(pil_to_pixmap(D)if D is not _A else _A,_a);A.btn_export.setEnabled(D is not _A);A.btn_replace.setEnabled(D is not _A);A.btn_edit.setEnabled(_B);A.preview.setToolTip(_tr(_b).format(C.width,C.height));E=sum(1 for p in A.map.parts if p.tex_index==B);A.fields.set(_H,f"{C.width} × {C.height}");A.fields.set(_I,C.n_colors);A.fields.set(_J,_tr(_Y).format(E));A.fields.set(_K,f"{C.pix_size/1024:.0f} KB");A.fields.set(_L,_tr(_F).format(B));A.btn_delete.setVisible(A._cap[_E]);A.btn_delete.setEnabled(A._cap[_E]and len(A.map.textures)>1);A.btn_edit.setEnabled(A._cap[_D]);A._sync_sky()
