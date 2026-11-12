_Bx='_geo_scene'
_Bw='{0} partes duplicadas · total {1}'
_Bv='duplicar {0} partes'
_Bu='No se pudo duplicar'
_Bt='{0} partes movidas al grupo {1:02d}'
_Bs='mover {0} partes al grupo {1:02d}'
_Br='Esas partes ya están en ese grupo'
_Bq='No se pudo mover'
_Bp='el archivo no contiene partes'
_Bo='Partes de mapa (*{0})'
_Bn='{0} partes'
_Bm='Falta el mapa receptor de TTT'
_Bl='eliminar las nubes'
_Bk='transformar'
_Bj='{0} · eje {1} · {2} capas'
_Bi='mover un objeto animado'
_Bh='focus_center'
_Bg='Objetos (*.mobj)'
_Bf='Objeto {0}'
_Be='direccion'
_Bd='Ninguna cara pasa el filtro de pendiente.'
_Bc='Las {0} partes seleccionadas usan texturas con alfa y quedan descartadas.\nDesmarca «Ignorar alfa» si quieres convertirlas igualmente.'
_Bb='{0} vértices borrados'
_Ba='Selecciona uno o varios vértices primero'
_BZ='{0} archivos'
_BY='Modelos (*{0})'
_BX='Importar OBJ'
_BW='Destructible de mapa (*{0})'
_BV='Selecciona antes las partes en la pestaña Mapa'
_BU='Las piezas no producen ninguna cara válida.'
_BT='Añade al menos una pieza en el modo edición.'
_BS='Nada que aplicar'
_BR='fragmentos'
_BQ='{0}\n\n{1:,} bytes escritos correctamente.{2}'
_BP='Mapa guardado'
_BO='El mapa no se guardó y el archivo original no se ha tocado.\n\n{0}'
_BN='_tam_original'
_BM='La superficie elegida ya se anima'
_BL='aplicar una animación'
_BK='Textura {0} reemplazada'
_BJ='No se pudo releer la textura'
_BI='Textura {0} creada · {1}×{2}, {3} colores'
_BH='crear la textura {0}'
_BG='En BT3 una textura necesita al menos 32 píxeles de lado.'
_BF='Imágenes (*.png *.bmp *.jpg *.jpeg *.tga)'
_BE='OpenGL no disponible: {0}'
_BD=' · {0} avisos'
_BC='{0} partes · {1:,} vértices · {2:,} triángulos · {3} texturas'
_BB='luz_excluidas'
_BA='luz_ajustes'
_B9='No se pudo preparar la vista'
_B8='Mapas (*.PCK1 *.PCK2 *.pak *.PAK);;Todos (*)'
_B7='Abrir otro mapa'
_B6='Importar al principal'
_B5='Abrir mapa secundario'
_B4='Cambios sin guardar'
_B3='Reparar mapa'
_B2='Abrir mapa'
_B1='Objetos animados'
_B0='parts'
_A_='Selecciona una o varias partes primero'
_Az='count'
_Ay='PCK1 (*.PCK1 *.pck1)'
_Ax='PCK2 (*.PCK2 *.pck2)'
_Aw='Se apaga el efecto y se borra su banco de texturas.\n\n¿Continuar?'
_Av='cambiar una animación'
_Au='imagenes'
_At='objetos'
_As='material'
_Ar='No se pudo crear'
_Aq='textures'
_Ap='mover'
_Ao='quitar'
_An='Error al guardar'
_Am='Sin selección'
_Al='group'
_Ak='Textura {0} · {1}×{2}, {3} colores'
_Aj='Corregir normales'
_Ai='repite'
_Ah='flags'
_Ag='parte'
_Af='sfxaudio'
_Ae='Faltan las texturas del efecto en la carpeta de recursos'
_Ad='indice'
_Ac='superficie'
_Ab='capas'
_Aa='No se pudo convertir'
_AZ='texturas'
_AY='nivel'
_AX='Transformación cancelada'
_AW='Sin caras utilizables'
_AV='radio'
_AU='flag'
_AT='duracion'
_AS='geiser'
_AR='Tamaño no admitido'
_AQ='No se pudo exportar'
_AP='total'
_AO='scene'
_AN='El mapa no tiene suelo de colisión'
_AM='abrir'
_AL='panel'
_AK='imgs'
_AJ='show_fragments'
_AI='port'
_AH='anim'
_AG='value'
_AF='kind'
_AE='Rotar'
_AD='Escalar'
_AC='destructible'
_AB='valor'
_AA='dest'
_A9='No se pudo guardar'
_A8='No se pudo eliminar'
_A7='hidden'
_A6='map'
_A5='partes'
_A4='pivot'
_A3='vel'
_A2='Mover'
_A1='libre'
_A0='XYZ'
_z='dl'
_y='piezas'
_x='<i'
_w='activo'
_v='filtro'
_u='grupo'
_t='frecuencia'
_s='No se pudo añadir'
_r='velocidad'
_q='index'
_p='sub'
_o='show_sun'
_n='show_spawns'
_m='relieve'
_l='superficies'
_k='registro'
_j='No se pudo reemplazar'
_i='png'
_h='No se pudo importar'
_g='fmt'
_f='escala'
_e='giro'
_d='eje'
_c='RGBA'
_b='show_spheres'
_a='show_limits'
_Z='refs'
_Y='id'
_X='datos'
_W='scale'
_V='color'
_U='destructibles'
_T='show_collision'
_S='rotate'
_R='offset'
_Q='on'
_P='entry'
_O='altura'
_N='base'
_M='img'
_L=b''
_K='mat'
_J='move'
_I=1.
_H='pos'
_G='tex'
_F='objeto'
_E='nombre'
_D=.0
_C=False
_B=True
_A=None
import math,os,struct,sys,tempfile,time,numpy as np
from PyQt5.QtCore import Qt,QEvent,QProcess,QSize,QThread,QTimer,pyqtSignal
from PyQt5.QtWidgets import QMainWindow,QWidget,QVBoxLayout,QHBoxLayout,QSplitter,QFrame,QLabel,QPushButton,QFileDialog,QMessageBox,QTabWidget,QApplication,QCheckBox,QAbstractSpinBox,QComboBox,QLineEdit,QStyle,QTabBar,QMenu,QDialog,QInputDialog,QDialogButtonBox,QFormLayout,QListWidget,QListWidgetItem,QSizePolicy,QProgressDialog,QSlider,QToolButton,QActionGroup
from PyQt5.QtGui import QIcon,QCursor
from..core.pck1 import Pck1,FIRMA as FIRMA_PCK1
from..core import formato
from..core.BT3 import bma3_BT3 as bma3
from..core.BT3.pck2_BT3 import Pck2
from..core.BT3 import compactor3_BT3 as compactor3,ctex_BT3 as ctex,dbes_BT3 as dbes,agua_BT3 as agua3,mef_BT3 as mef3,tormenta_BT3 as tormenta3,epck_BT3 as epck3,mobj_BT3 as mobj3,collision_BT3 as colision3,destruct_BT3 as destruct3,mpart_BT3 as mpart3,mdest_BT3 as mdest3
from..core import bma7,textures,collision,brushes,session,mapd,cman,luces,lightbake,destructibles,atex,zones,geometry,history,builder,malla,mpart,compactor,porte,obj as objfile,destruct_build,vpaint,mdest,partpreset,clouds,sfxpak,vagtool,cielos,lluvia,recursos,idioma
from..core.BT3 import sfx_BT3 as sfx3
from..core.displaylist import raw_to_unit
from.widgets import pil_to_qimage,pil_to_pixmap,SeleccionRapida,BotonSuelta,ruta_soltada
from.import rutas
from..viewer3d import scene,picking
from.theme import STYLE,DIM,GOLD,LINE,build_arrows,palette,estilo_sliders
from..viewer3d import glview
from..viewer3d.glview import GLView
from.outliner import Outliner,group_name
from.props import Props
from.objetos_tab import ObjetosTab
from.textures_tab import TexturesTab,ESPECIALES,ESPECIALES_BT3,REGLAS,ENTRADA_BARRERA,ENTRADA_AGUA,ENTRADA_NORMALES,ENTRADA_EFECTO,ENTRADA_MEF,ENTRADA_TORMENTA,NOMBRES_SALPICADURA,NOMBRES_GEISER,NOMBRES_TORMENTA
from.uv_tab import UVTab
from.collision_tab import CollisionTab
from.cman_tab import CmanTab
from.zones_tab import ZonesTab,top_view
from.destruct_tab import DestructTab
from.particles_tab import ParticlesTab
from.clouds_tab import CloudsTab
from.agua_tab import AguaTab
from.paint_tab import PaintTab
from.sfx_tab import SfxTab
from.port_tab import PortTab
from.audio import Player,GOLPE
from.marca import NOMBRE,TITULO,FIRMA
EXT_MAPA='.pck1','.pck2','.pak'
from.credits_tab import CreditsTab
from.primitivos import BarraPrimitivos,DialogoPrimitivo,DialogoObj,DialogoReducir
from.vertices import EditorVertices
from..core.idioma import t as _tr
from.import marca
TAB_MAPA,TAB_OBJ,TAB_TEX,TAB_UV=0,1,2,3
TAB_PINTURA,TAB_PART,TAB_AGUA,TAB_NUBES=4,5,6,7
TAB_COL,TAB_DEST,TAB_CAM,TAB_ZONAS=8,9,10,11
TAB_SFX,TAB_PORT,TAB_CRED=12,13,14
ALTURA_AGUA_DEFECTO=-3e1
BYTES_POR_CARA=110
SOLO_VISTA=TAB_PART,TAB_SFX,TAB_PORT
GRUPO_OBJ_DESTRUCT=2
GRUPO_CIELO=0
def _signo(b):return b-256 if b>127 else b
PART_ENTRY=10
CLOUD_TEX_ENTRY,CLOUD_ENTRY=5,6
COLOR_OTROS=.1,.45,.55,_I
COLOR_ACTUAL=.9,.22,.12,_I
COLOR_ANTES=.25,.85,.45,_I
COLOR_DESPUES=.7,.45,_I,_I
COLOR_FRAG=.2,.8,.95,_I
VISTA_PROPIA={TAB_PINTURA:(_T,_a,_b,_n,_o),TAB_CAM:(_T,_a,_b,_n,_o),TAB_PART:(_T,_a,_b,_n,_o),TAB_NUBES:(_T,_a,_b,_n,_o),TAB_AGUA:(_T,_a,_b,_n,_o),TAB_SFX:(_T,_a,_b,_n,_o),TAB_OBJ:(_T,_a,_b,_n,_o),TAB_DEST:(),TAB_PORT:(_T,)}
VISTA_ENCENDIDA={TAB_PINTURA:(_AJ,),TAB_DEST:(_AJ,),TAB_PORT:(_AJ,)}
def pck_entradas(pck):return pck.entries if pck is not _A else[]
def _to_game(v):return v[0],-v[2],v[1]
TAMANOS=8,16,32,64,128,256,512,1024
def tamanos_de(fmt=_A):
	if fmt==formato.TTT:return tuple(v for v in TAMANOS if v<=512)
	return TAMANOS
def ajustar_medida(img,fmt):
	B=img;ancho,A=B.size;limite=max(tamanos_de(fmt))
	while max(ancho,A)>limite and ancho%2==0 and A%2==0:ancho//=2;A//=2
	if(ancho,A)!=B.size:B=B.convert(_c).resize((ancho,A))
	return B,ancho,A
def medida_valida(w,h,fmt=_A):
	A=tamanos_de(fmt)
	if w not in A or h not in A:return _C
	B,C=max(w,h),min(w,h);return B//C in(1,2,4)and B%C==0
def color_valido(w,h,colores,fmt=_A):
	if fmt!=formato.BT3:return _B
	if colores<=16:return w>=128 and h>=128 or w==h and w>=32
	return w>=16
class AguaDialog(QDialog):
	def __init__(self,parent=_A,n=1):
		super().__init__(parent);self.setWindowTitle(_tr('Convertir en agua/lava'));self.setMinimumWidth(360);A=QFormLayout(self);aviso=QLabel(_tr('{0} partes pasarán a ser agua').format(n));aviso.setWordWrap(_B);A.addRow(aviso);self.cb_preset=QComboBox()
		for p in agua3.PRESETS:self.cb_preset.addItem(_tr(p[_Y]),p[_Y])
		A.addRow(_tr('Tipo'),self.cb_preset);self.cb_modo=QComboBox();self.cb_modo.addItem(_tr('Quieta'),'quieta');self.cb_modo.addItem(_tr('Corriente'),'corriente');self.cb_modo.setToolTip(_tr('Quieta: lago o mar. Corriente: orilla o río'));A.addRow(_tr('Modo'),self.cb_modo);self.cb_preset.currentIndexChanged.connect(self._on_preset);B=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);B.accepted.connect(self.accept);B.rejected.connect(self.reject);A.addRow(B)
	def _on_preset(self,_i):
		A=self.cb_preset.currentData()=='Lava'
		if A:self.cb_modo.setCurrentIndex(1)
		self.cb_modo.setEnabled(not A)
	def valores(self):return self.cb_preset.currentData(),self.cb_modo.currentData()=='quieta'
class NewTextureDialog(QDialog):
	def __init__(self,parent=_A,titulo=_A,w=128,h=128,colores=256,pedir_medida=_B,pedir_color=_B,aviso='',paletas=_A,fmt=_A):
		super().__init__(parent);self.setWindowTitle(titulo or _tr('Nueva textura'));self.setMinimumWidth(340);A=QFormLayout(self)
		if aviso:etiqueta=QLabel(aviso);etiqueta.setWordWrap(_B);A.addRow(etiqueta)
		self.fmt=fmt;self.tamanos=tamanos_de(fmt);self.cb_w=QComboBox();self.cb_h=QComboBox()
		for(B,C)in((self.cb_w,w),(self.cb_h,h)):
			for v in self.tamanos:B.addItem(f"{v} px",v)
			B.setCurrentIndex(self.tamanos.index(C)if C in self.tamanos else 4)
		self.cb_c=QComboBox();self._opciones_color=[v for v in builder.PALETAS if paletas is _A or v in paletas];self._color_deseado=colores;self._rebuild_colores()
		if pedir_medida:A.addRow(_tr('Ancho'),self.cb_w);A.addRow(_tr('Alto'),self.cb_h)
		if pedir_color:A.addRow(_tr('Paleta'),self.cb_c)
		self.botones=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);self.botones.accepted.connect(self.accept);self.botones.rejected.connect(self.reject);A.addRow(self.botones)
		for B in(self.cb_w,self.cb_h):B.currentIndexChanged.connect(self._on_medida)
		self._validar()
	def _rebuild_colores(self):
		w,C=self.cb_w.currentData(),self.cb_h.currentData();B=self.cb_c.currentData()if self.cb_c.count()else self._color_deseado;A=[v for v in self._opciones_color if color_valido(w,C,v,self.fmt)];self.cb_c.blockSignals(_B);self.cb_c.clear()
		for v in A:self.cb_c.addItem(_tr('{0} colores').format(v),v)
		if A:D=B if B in A else A[-1];self.cb_c.setCurrentIndex(A.index(D))
		self.cb_c.blockSignals(_C)
	def _on_medida(self):self._rebuild_colores();self._validar()
	def _validar(self):A=medida_valida(self.cb_w.currentData(),self.cb_h.currentData(),self.fmt)and self.cb_c.count()>0;self.botones.button(QDialogButtonBox.Ok).setEnabled(A)
	def values(self):return self.cb_w.currentData(),self.cb_h.currentData(),self.cb_c.currentData()
class TexturePicker(QDialog):
	def __init__(self,parent,m,sc,excluir,mensaje,ciclos=()):
		F=ciclos;C=excluir;super().__init__(parent);self.setWindowTitle(_tr('Elegir textura'));self.resize(520,460);B=QVBoxLayout(self);etiqueta=QLabel(mensaje);etiqueta.setWordWrap(_B);B.addWidget(etiqueta);self.list=QListWidget();self.list.setViewMode(QListWidget.IconMode);self.list.setIconSize(QSize(84,84));self.list.setGridSize(QSize(108,126));self.list.setResizeMode(QListWidget.Adjust);self.list.setMovement(QListWidget.Static);self.list.setUniformItemSizes(_B);self._indices=[];G=C if isinstance(C,(set,list,tuple))else{C}
		for t in m.textures:
			if t.index in G:continue
			it=QListWidgetItem(_tr('Textura {0}').format(t.index));A=sc.images[t.index]if t.index<len(sc.images)else _A
			if A is not _A:it.setIcon(QIcon(pil_to_pixmap(A,84)))
			it.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);self.list.addItem(it);self._indices.append(t.index)
		self.anim=_A
		if F:
			self.tabs=QTabWidget();self.tabs.tabBar().setObjectName(_p);self.tabs.addTab(self.list,_tr('Texturas'));self.anim=QListWidget();self.anim.setViewMode(QListWidget.IconMode);self.anim.setIconSize(QSize(84,84));self.anim.setGridSize(QSize(108,132));self.anim.setResizeMode(QListWidget.Adjust);self.anim.setMovement(QListWidget.Static)
			for(i,D)in enumerate(F):
				it=QListWidgetItem(_tr('Animación {0}\n{1} imágenes').format(i+1,len(D[_Z])));base=D[_Z][0]if D[_Z]else-1;A=sc.images[base]if 0<=base<len(sc.images)else _A
				if A is not _A:it.setIcon(QIcon(pil_to_pixmap(A,84)))
				it.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);self.anim.addItem(it)
			self.anim.itemDoubleClicked.connect(lambda _i:self.accept());self.tabs.addTab(self.anim,_tr('Animaciones'));B.addWidget(self.tabs,1)
		else:B.addWidget(self.list,1)
		E=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);E.accepted.connect(self.accept);E.rejected.connect(self.reject);B.addWidget(E);self.list.itemDoubleClicked.connect(lambda _i:self.accept())
		if self._indices:self.list.setCurrentRow(0)
	def es_animacion(self):return self.anim is not _A and self.tabs.currentIndex()==1 and self.anim.currentRow()>=0
	def chosen(self):
		if self.es_animacion():return self.anim.currentRow()
		A=self.list.currentRow();return self._indices[A]if 0<=A<len(self._indices)else _A
class SkyPicker(QDialog):
	def __init__(self,parent):
		super().__init__(parent);self.setWindowTitle(_tr('Cielos'));self.resize(620,520);C=QVBoxLayout(self);self.tabs=QTabWidget();self.tabs.tabBar().setUsesScrollButtons(_C);self._listas=[]
		for D in cielos.momentos():
			A=QListWidget();A.setViewMode(QListWidget.IconMode);A.setIconSize(QSize(110,110));A.setGridSize(QSize(134,152));A.setResizeMode(QListWidget.Adjust);A.setMovement(QListWidget.Static);A.setUniformItemSizes(_B)
			for archivo in cielos.texturas(D):
				E=cielos.imagen(archivo);it=QListWidgetItem(cielos.etiqueta(archivo))
				if E is not _A:it.setIcon(QIcon(pil_to_pixmap(E,110)))
				it.setData(Qt.UserRole,archivo);it.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);A.addItem(it)
			A.itemDoubleClicked.connect(lambda _i:self.accept());self._listas.append(A);self.tabs.addTab(A,f"{_tr(D)} ({A.count()})")
		C.addWidget(self.tabs,1);B=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);B.accepted.connect(self.accept);B.rejected.connect(self.reject);C.addWidget(B)
	def vacio(self):return all(A.count()==0 for A in self._listas)
	def chosen(self):A=self._listas[self.tabs.currentIndex()];it=A.currentItem();return it.data(Qt.UserRole)if it is not _A else _A
class _LuzWorker(QThread):
	resultado=pyqtSignal(object,str);terminado=pyqtSignal(object)
	def __init__(self,motor,lista,ajustes,sombras=_A,ao=_A,parent=_A):super().__init__(parent);self.motor=motor;self.luces=[luces.copiar(A)for A in lista];self.ajustes=luces.ajustes_de(ajustes);self.sombras=sombras;self.ao=ao;self.stop=_C;self._ultimo=_A
	def run(self):
		try:self.motor.trabajar(self.luces,self.ajustes,self._emitir,lambda:self.stop,self.sombras,self.ao)
		except Exception:0
		self.terminado.emit(self._ultimo)
	def _emitir(self,cols,texto):
		self._ultimo=cols
		if not self.stop:self.resultado.emit(cols,texto)
class MainWindow(QMainWindow):
	def __init__(self):
		E='Créditos';D='nota';C='variantes';super().__init__();self.setWindowTitle(TITULO);self.setAcceptDrops(_B);self._sel_rapida=SeleccionRapida(self);QApplication.instance().installEventFilter(self._sel_rapida);self.resize(1420,860);self._assets=tempfile.TemporaryDirectory(prefix='bma7_ui_');QApplication.instance().setPalette(palette());estilo_sliders(QApplication.instance());self.setStyleSheet(STYLE+build_arrows(self._assets.name));self.pck=_A;self.map=_A;self.formato=formato.TTT;self.map_entry=_A;self.scene=_A;self._agua=_A;self._agua_clave=_A;self._agua_capas=[];self._agua_imgs=[];self._agua_geo=_A;self._gei_geo=_A;self._prim={_G:0,_u:_A,_Ai:1,_f:_A,_d:'Y'};self._reducir_pct=50;self._vx=_A;self._vx_en_curso=_C;self._iman=_C;self._norm_clave=_A;self._norm_cache=[];self._mef=_A;self.path='';self.dirty=_C
		if os.path.isfile(recursos.icono()):self.setWindowIcon(QIcon(recursos.icono()))
		self._coll_saved=_A;self._sel_keys=[];self._geo_rows=_A;self._geo_base=_A;self._geo_pivot=_D,_D,_D;self._geo_mat=_A;self._geo_mode=_J;self._geo_state={};self._hidden_main=set();self.sec=_A;self.history=history.History();self._paint_buf=_A;self._paint_antes=_A;self._paint_n=0;self.luces=[];self.luz_ajustes=luces.ajustes_de(_A);self.luz_excluidas=set();self.normales_pend=set();self.luces_touched=_C;self._luz_snap=_A;self._luz_backup=_A;self._luz_mask=_A;self._luz_motor=_A;self._luz_worker=_A;self._luz_timer=QTimer(self);self._luz_timer.setSingleShot(_B);self._luz_timer.setInterval(240);self._luz_timer.timeout.connect(self._luz_lanzar);self._a_timer=QTimer(self);self._a_timer.setSingleShot(_B);self._a_timer.timeout.connect(self._select_all_disparo);self._a_ctx=_A;self._roto_activo=_C;self._roto_previo=_A;self._vistas={};self._view_tab=TAB_MAPA;self._vpivot=_A;self._sfx_apagado=0;self.sfx=_A;self.receptor=_A;self._port_ultimo=_A;self._sfx_sucio=_C;self.audio=Player(self);self._dest_t=_D;root=QWidget();A=QVBoxLayout(root);A.setContentsMargins(10,10,10,8);A.setSpacing(8);A.addWidget(self._build_topbar());self.tabs=QTabWidget();self.tabs.tabBar().setUsesScrollButtons(_C);bold=self.tabs.tabBar().font();bold.setBold(_B);self.tabs.tabBar().setFont(bold);self._tab_mapa=self._build_map_tab();self.tabs.addTab(self._tab_mapa,_tr('Mapa'));self.textures_tab=TexturesTab();self.textures_tab.replace_requested.connect(self._on_replace_texture);self.textures_tab.replace_special_requested.connect(self._on_replace_special);self.textures_tab.delete_requested.connect(self._on_delete_texture);self.textures_tab.seleccion_pedida.connect(self._on_sel_textura);self.textures_tab.delete_special_requested.connect(self._on_delete_special);self.textures_tab.create_requested.connect(self._on_create_texture);self.textures_tab.export_all_requested.connect(self._on_export_all);self.textures_tab.edit_requested.connect(self._on_edit_texture);self.textures_tab.sky_requested.connect(self._on_sky_preset);self.textures_tab.anim.edited.connect(self._on_anim_edited);self.textures_tab.anim.assign_requested.connect(self._on_anim_assign);self.textures_tab.anim.unassign_requested.connect(self._on_anim_unassign);self.textures_tab.anim.create_requested.connect(self._on_anim_create);self.textures_tab.subtab_changed.connect(self._on_tex_subtab);self.textures_tab.obj_export_requested.connect(self._on_obj_export);self.textures_tab.obj_replace_requested.connect(self._on_obj_replace);self.tabs.addTab(self.textures_tab,_tr('Texturas'));self.uv_tab=UVTab();self.uv_tab.uv_edited.connect(self._on_uv_edited);self.tabs.addTab(self.uv_tab,_tr('UVs'));self.paint_tab=PaintTab();self.paint_tab.fill_requested.connect(self._on_paint_fill);self.paint_tab.settings_changed.connect(self._sync_paint);self.paint_tab.tool_changed.connect(self._sync_paint);self.paint_tab.clear_selection.connect(self.tree_clear_selection);self.paint_tab.option_changed.connect(self._on_paint_option);self.gl.paint_stroke.connect(self._on_paint_stroke);self.gl.paint_end.connect(self._on_paint_end);self.gl.paint_pick.connect(self._on_paint_pick);self.gl.paint_radius_changed.connect(self.paint_tab.set_radius);self.paint_tab.light_enter.connect(self._light_enter);self.paint_tab.light_apply.connect(lambda:self._light_exit(_B));self.paint_tab.light_cancel.connect(lambda:self._light_exit(_C));self.paint_tab.light_add.connect(self._light_add);self.paint_tab.light_delete.connect(self._light_delete);self.paint_tab.light_selected.connect(self._on_light_row);self.paint_tab.lights_changed.connect(self._on_lights_changed);self.paint_tab.exclusion_changed.connect(self._luz_excluir);self.paint_tab.light_exclude_clear.connect(self._luz_excluir_vaciar);self.paint_tab.light_preset.connect(self._luz_preset);self.gl.luz_selection.connect(self._on_luz_pick);self.gl.luz_edited.connect(self._on_luz_edited);self.gl.luz_dragging.connect(self._luz_recalc);self.tabs.addTab(self.paint_tab,_tr('Pintura de vértices'));self.part_tab=ParticlesTab();self.part_tab.changed.connect(self._on_particles);self.part_tab.add_requested.connect(self._on_add_particles);self.part_tab.remove_requested.connect(self._on_remove_particles);self.part_tab.salpicadura.connect(self._on_salpicadura);self.part_tab.salp_remove.connect(self._on_remove_salpicadura);self.part_tab.filtro_changed.connect(lambda rgba:self._on_agua_color(_v,rgba));self.part_tab.gei_edited.connect(self._on_geiser_edit);self.part_tab.gei_remove.connect(self._on_remove_geiser);self.part_tab.gei_seleccion.connect(self.gl.set_geiser_selection);self.part_tab.gei_add.connect(self._on_geiser_add);self.part_tab.gei_del.connect(self._on_geiser_del);self.part_tab.tor_changed.connect(self._on_tormenta);self.part_tab.tor_remove.connect(self._on_remove_tormenta);self.part_tab.lluvia_changed.connect(self._on_lluvia_velocidad);self.part_tab.lluvia_remove.connect(self._on_remove_lluvia);self.part_tab.capa_changed.connect(self._on_part_capa);self._presets_cache={x[_Y]:{_E:x[_Y],_AK:[partpreset.imagen(x[_Y],i)for i in range(len(x[C]))],C:[v[0]for v in x[C]],D:x.get(D,'')}for x in partpreset.PRESETS};self._cargar_presets(formato.TTT);self.clouds_tab=CloudsTab();self.clouds_tab.changed.connect(self._on_domo);self.clouds_tab.add_requested.connect(self._on_add_clouds);self.clouds_tab.remove_requested.connect(self._on_remove_clouds);self.clouds_tab.texture_requested.connect(self._on_cloud_texture);self.clouds_tab.tint_requested.connect(self._on_cloud_tint);self.clouds_tab.anim_requested.connect(self._on_cloud_anim);self.tabs.addTab(self.part_tab,_tr('Partículas'));self.agua_tab=AguaTab();self.agua_tab.edited.connect(self._on_agua_edit);self.agua_tab.seleccion.connect(self._on_agua_sel);self.agua_tab.eliminar.connect(self._delete_agua_capas);self.agua_tab.color_changed.connect(self._on_agua_color);self.tabs.addTab(self.agua_tab,_tr('Agua/Lava'));self.tabs.addTab(self.clouds_tab,_tr('Nubes'));self.cman_tab=CmanTab();self.cman_tab.pose_changed.connect(self._refresh_cameras);self.cman_tab.camera_dirty.connect(self._mark_dirty);self.cman_tab.btn_view.clicked.connect(self._toggle_camera_view);self.tabs.addTab(self.cman_tab,_tr('Cámaras'));self.coll_tab=CollisionTab();self.coll_tab.bake_requested.connect(self._on_bake);self.coll_tab.clear_requested.connect(self._on_clear_collision);self.coll_tab.capture_requested.connect(self._on_capture_mesh);self.coll_tab.obj_requested.connect(self._on_obj_colision);self.coll_tab.reducir_requested.connect(self._on_reducir_piezas);self.coll_tab.clip_requested.connect(self._on_clip_mesh);self.coll_tab.brushes_changed.connect(self._refresh_brushes);self.coll_tab.xray_changed.connect(self._on_xray);self.coll_tab.aviso_estado.connect(lambda t:self.status.setText(t));self.tabs.addTab(self.coll_tab,_tr('Colisiones'));self.zones_tab=ZonesTab();self.zones_tab.changed.connect(self._mark_dirty);self._capas_previas=_A;self.destruct_tab=DestructTab();self.destruct_tab.view_changed.connect(self._sync_destruct);self.destruct_tab.hover_changed.connect(self._on_hover_destruct);self.destruct_tab.layers_changed.connect(self._sync_destruct_layers);self.destruct_tab.export_requested.connect(self._export_destruct);self.destruct_tab.import_requested.connect(self._import_destruct);self.destruct_tab.focus_requested.connect(self._focus_destruct);self.destruct_tab.select_requested.connect(self._select_destruct);self.destruct_tab.clear_all_requested.connect(self._delete_all_destruct);self.destruct_tab.edited.connect(self._on_destruct_edit);self.destruct_tab.clock.playing_changed.connect(self._dest_play);self.destruct_tab.clock.time_changed.connect(self._dest_reloj);self.coll_tab.bake_destruct_requested.connect(self._on_bake_destruct);self.coll_tab.destruct_clear_requested.connect(self._on_clear_destruct_sub);self.coll_tab.destruct_load_requested.connect(self._on_load_destruct_sub);self.coll_tab.destruct_target_changed.connect(self._on_destruct_target);self.coll_tab.mode_cancelled.connect(self._on_mode_cancelled);self.coll_tab.mode_entered.connect(self._on_coll_mode_entered);self.coll_tab.spawn_requested.connect(self._on_spawn_brush);self.coll_tab.tool_changed.connect(self._refresh_brushes);self.tabs.addTab(self.destruct_tab,_tr('Destructibles'));self.objetos_tab=ObjetosTab();self.objetos_tab.seleccion.connect(self._on_objeto_sel_tab);self.objetos_tab.edited.connect(self._on_objeto_tab_edit);self.objetos_tab.play_toggled.connect(self.gl.set_obj_play);self.objetos_tab.frame_changed.connect(self.gl.set_obj_frame);self.objetos_tab.add_requested.connect(self._on_objeto_add);self.objetos_tab.dup_requested.connect(self._on_objeto_dup);self.objetos_tab.del_requested.connect(self._on_objeto_del);self.objetos_tab.export_requested.connect(self._on_objeto_export);self.objetos_tab.import_requested.connect(lambda:self._on_objeto_add(_A));self.gl.objeto_frame.connect(self.objetos_tab.set_frame);self.gl.objeto_play.connect(self.objetos_tab.set_play);self.gl.pose_mode_changed.connect(self._on_pose_mode);self.gl.hueso_selection.connect(self._on_hueso);self.gl.clave_requested.connect(self.objetos_tab.menu_clave);self.gl.hueso_editado.connect(self._on_hueso_editado);self.objetos_tab.simplificar.connect(self._on_simplificar);self.objetos_tab.duracion.connect(self._on_duracion);self.props.objeto_requested.connect(self._on_convertir_objeto);self.objetos_tab.pose_toggle.connect(lambda:self.gl.set_pose_mode(not self.gl.pose_mode));self.objetos_tab.clave.connect(self._on_clave);self.objetos_tab.linea_editada.connect(self._on_linea_editada);self.tabs.addTab(self.objetos_tab,_tr(_B1));self.sfx_tab=SfxTab();self.sfx_tab.changed.connect(self._on_sfx);self.sfx_tab.abrir_sfx.connect(self._sfx_abrir);self.sfx_tab.vista_cambiada.connect(self._sfx_vista);self.sfx_tab.cerrar_sfx.connect(self._sfx_cerrar);self.sfx_tab.guardar_sfx.connect(self._sfx_guardar);self.sfx_tab.reproducir.connect(self._sfx_reproducir);self.sfx_tab.exportar.connect(self._sfx_exportar);self.sfx_tab.reemplazar.connect(self._sfx_reemplazar);self.tabs.addTab(self.sfx_tab,_tr('SFX'));self.port_tab=PortTab();self.port_tab.abrir_receptor.connect(self._port_abrir_receptor);self.port_tab.cerrar_receptor.connect(self._port_cerrar_receptor);self.port_tab.portear.connect(self._port_ejecutar);self.port_tab.portear_lote.connect(self._port_lote);self.port_tab.ajustes_cambiados.connect(self._port_estimar);self.port_tab.resaltar_destruct.connect(self._port_resaltar);self.tabs.addTab(self.port_tab,_tr('Port'));self.tabs.addTab(self.zones_tab,_tr('Zonas'));self.credits_tab=CreditsTab();self.tabs.addTab(self.credits_tab,_tr(E))
		for(destino,F)in enumerate((self._tab_mapa,self.objetos_tab,self.textures_tab,self.uv_tab,self.paint_tab,self.part_tab,self.agua_tab,self.clouds_tab,self.coll_tab,self.destruct_tab,self.cman_tab,self.zones_tab,self.sfx_tab,self.port_tab,self.credits_tab)):
			actual=self.tabs.indexOf(F)
			if actual>=0 and actual!=destino:self.tabs.tabBar().moveTab(actual,destino)
		self._tabs_vacias();self.btn_cred=QToolButton();self.btn_cred.setText(_tr(E));self.btn_cred.setCheckable(_B);self.btn_cred.setCursor(Qt.PointingHandCursor);self.btn_cred.setStyleSheet(f"QToolButton {{ background: transparent; border: 0; border-bottom: 2px solid transparent; color: {DIM}; padding: 6px 12px; }}QToolButton:hover {{ color: {GOLD}; }}QToolButton:checked {{ color: {GOLD}; border-bottom: 2px solid {GOLD}; }}");self.btn_cred.clicked.connect(lambda:self.tabs.setCurrentIndex(TAB_CRED));self.tabs.setCornerWidget(self.btn_cred,Qt.TopRightCorner);self.tabs.currentChanged.connect(self._on_tab);A.addWidget(self.tabs,1);B=QHBoxLayout();B.setContentsMargins(0,0,0,0);self.status=QLabel(_tr('Abre un mapa para empezar'));self.status.setStyleSheet(f"color: {DIM};");B.addWidget(self.status,1);firma=QLabel(FIRMA);firma.setStyleSheet(f"color: {DIM};");B.addWidget(firma);A.addLayout(B);self.setCentralWidget(root);QApplication.instance().installEventFilter(self)
	def _build_topbar(self):
		B=QFrame();B.setObjectName(_AL);row=QHBoxLayout(B);row.setContentsMargins(10,8,10,8);row.setSpacing(10);D=QPushButton(_tr(_B2));D.clicked.connect(self.open_file);row.addWidget(D);self.btn_save=QPushButton(_tr('Guardar'));self.btn_save.setObjectName('primary');self.btn_save.clicked.connect(self.save);self.btn_save.setEnabled(_C);row.addWidget(self.btn_save);self.btn_save_as=QPushButton(_tr('Guardar como'));self.btn_save_as.clicked.connect(self.save_as);self.btn_save_as.setEnabled(_C);row.addWidget(self.btn_save_as);E=self.style();self.btn_undo=QPushButton();self.btn_undo.setIcon(E.standardIcon(QStyle.SP_ArrowBack));self.btn_undo.setFixedWidth(38);self.btn_undo.setEnabled(_C);self.btn_undo.clicked.connect(self._undo);row.addWidget(self.btn_undo);self.btn_redo=QPushButton();self.btn_redo.setIcon(E.standardIcon(QStyle.SP_ArrowForward));self.btn_redo.setFixedWidth(38);self.btn_redo.setEnabled(_C);self.btn_redo.clicked.connect(self._redo);row.addWidget(self.btn_redo);self.lbl_file=QLabel(_tr('ningún mapa cargado'));self.lbl_file.setObjectName('h1');row.addWidget(self.lbl_file);row.addStretch(1);self.chk_fly=QCheckBox(_tr('Modo vuelo  (V)'));self.chk_fly.setToolTip(_tr('Navegación WASD; mientras está activo no se puede seleccionar geometría'));self.chk_fly.stateChanged.connect(lambda st:self.gl.set_fly(bool(st)));row.addWidget(self.chk_fly);self.btn_fix=QPushButton(_tr(_B3));self.btn_fix.setToolTip(_tr('Limpia referencias rotas que dejan otras herramientas y que impiden dibujar partes'));self.btn_fix.clicked.connect(self._repair_map);self.btn_fix.setVisible(_C);row.addWidget(self.btn_fix);self.btn_lang=QToolButton();self.btn_lang.setObjectName('lang');self.btn_lang.setPopupMode(QToolButton.InstantPopup);self.btn_lang.setToolButtonStyle(Qt.ToolButtonTextOnly);self.btn_lang.setCursor(Qt.PointingHandCursor);self.btn_lang.setToolTip(_tr('Idioma de la herramienta'));self.btn_lang.setStyleSheet(f"QToolButton#lang {{ background: transparent; border: 1px solid {LINE}; border-radius: 5px; color: {DIM}; padding: 4px 22px 4px 10px; }}QToolButton#lang:hover {{ color: {GOLD}; border-color: {GOLD}; }}QToolButton#lang::menu-indicator {{ subcontrol-origin: padding; subcontrol-position: center right; right: 7px; }}");C=QMenu(self.btn_lang);F=QActionGroup(C);F.setExclusive(_B)
		for(G,etiqueta)in idioma.disponibles():A=C.addAction(etiqueta);A.setCheckable(_B);A.setChecked(G==idioma.actual());A.triggered.connect(lambda _c,k=G:self._cambiar_idioma(k));F.addAction(A)
		self.btn_lang.setMenu(C);self.btn_lang.setText(idioma.nombre(idioma.actual()));row.addWidget(self.btn_lang);return B
	def _cambiar_idioma(self,codigo):
		A=codigo
		if A==idioma.actual():return
		if self._hay_cambios():
			r=QMessageBox.question(self,_tr(_B4),_tr('Hay cambios sin guardar.\n\n¿Guardarlos antes de cambiar el idioma?'),QMessageBox.Save|QMessageBox.Discard|QMessageBox.Cancel,QMessageBox.Save)
			if r==QMessageBox.Cancel:self.btn_lang.setText(idioma.nombre(idioma.actual()));return
			if r==QMessageBox.Save:
				if self.dirty:self.save()
				if self._sfx_sucio:self._sfx_guardar()
				if self._hay_cambios():self.btn_lang.setText(idioma.nombre(idioma.actual()));return
		idioma.establecer(A);self.btn_lang.setText(idioma.nombre(A));self._reiniciar()
	def _reiniciar(self):
		self.dirty=_C;self._sfx_sucio=_C;A=list(sys.argv[1:])
		if self.path:A=[self.path]
		if getattr(sys,'frozen',_C):QProcess.startDetached(sys.executable,A)
		else:QProcess.startDetached(sys.executable,[os.path.abspath(sys.argv[0])]+A)
		self.close()
	def _build_map_tab(self):F=QWidget();C=QHBoxLayout(F);C.setContentsMargins(0,8,0,0);C.setSpacing(8);self.split=QSplitter(Qt.Horizontal);left=QFrame();left.setObjectName(_AL);D=QVBoxLayout(left);D.setContentsMargins(10,10,10,10);self.outliner=Outliner();self.outliner.selected.connect(self._on_outliner);self.outliner.visibility_changed.connect(self._on_visibility);self.outliner.focus_requested.connect(self._focus);self.outliner.reparent_requested.connect(self._reparent);self.outliner.export_requested.connect(self._export_mpart);self.outliner.import_requested.connect(self._import_mpart);self.outliner.virtual_selected.connect(self._on_virtual);D.addWidget(self.outliner);self.btn_normales=QPushButton(_tr(_Aj));self.btn_normales.setToolTip(_tr('Analiza la malla y voltea las tiras cuyas caras quedaron invertidas al portar el mapa; la iluminación y el pintado dependen de ellas'));self.btn_normales.setToolTipDuration(7000);self.btn_normales.clicked.connect(self._fix_normales);D.addWidget(self.btn_normales);self.split.addWidget(left);E=QFrame();E.setObjectName(_AL);A=QVBoxLayout(E);A.setContentsMargins(1,1,1,1);self.docbar_host=QWidget();self.docbar_host.setSizePolicy(QSizePolicy.Preferred,QSizePolicy.Fixed);B=QHBoxLayout(self.docbar_host);B.setContentsMargins(4,0,4,0);self.doc_bar=QTabBar();self.doc_bar.setObjectName(_p);self.doc_bar.addTab(_tr('Mapa principal'));self.doc_bar.setTabsClosable(_B);self.doc_bar.setTabButton(0,QTabBar.RightSide,_A);self.doc_bar.currentChanged.connect(self._on_doc_tab);self.doc_bar.tabCloseRequested.connect(lambda i:self._close_secondary());B.addWidget(self.doc_bar);B.addStretch(1);self.btn_sec=BotonSuelta(_tr(_B5),EXT_MAPA);self.btn_sec.setToolTip(_tr('También puedes soltar aquí el mapa'));self.btn_sec.clicked.connect(self._open_secondary);self.btn_sec.soltado.connect(self._open_secondary);self.btn_sec.setEnabled(_C);B.addWidget(self.btn_sec);self.btn_take=QPushButton(_tr(_B6));self.btn_take.setObjectName('primary');self.btn_take.setVisible(_C);self.btn_take.clicked.connect(self._take_from_secondary);B.addWidget(self.btn_take);A.addWidget(self.docbar_host);self.gl=GLView();self.view_home=A;self.gl.part_picked.connect(self._on_picked);self.gl.dest_picked.connect(self._on_dest_picked);self.gl.face_flip.connect(self._on_face_flip);self.gl.select_all_requested.connect(self._select_all_ctx);self.gl.fly_changed.connect(self._on_fly);self.gl.edit_click.connect(self._on_edit_click);self.gl.box_select.connect(self._on_box_select);self.gl.agua_click.connect(self._on_agua_click);self.gl.geiser_click.connect(self._on_geiser_click);self.gl.spawn_edited.connect(self._on_spawn_edited);self.gl.objeto_selection.connect(self._on_objeto_sel_visor);self.gl.objeto_edited.connect(self._on_objeto_visor_edit);self.gl.spawn_selection.connect(self._on_spawn_selection);self.gl.transform_update.connect(self._on_transform);self.gl.transform_done.connect(self._on_transform_done);self.gl.view_moved.connect(self._on_view_moved);self.gl.hide_requested.connect(self._on_hide);self.gl.isolate_requested.connect(self._on_isolate);self.gl.unhide_requested.connect(self.outliner.show_all);A.addWidget(self.gl);self.prim_bar=BarraPrimitivos();self.prim_bar.pedido.connect(self._on_primitivo);self.prim_bar.importar.connect(self._on_importar_obj);self.prim_bar.reducir.connect(self._on_reducir_partes);self.prim_bar.vertices.connect(self._on_vertices_tool);self.prim_bar.iman.connect(self._on_iman);self.prim_bar.setVisible(_C);A.addWidget(self.prim_bar);self.split.addWidget(E);right=QFrame();right.setObjectName(_AL);G=QVBoxLayout(right);G.setContentsMargins(10,10,6,10);self.props=Props();self.props.option_changed.connect(self._on_option);self.props.focus_requested.connect(self._focus);self.props.texture_changed.connect(self._on_part_texture);self.props.agua_requested.connect(self._on_convertir_agua);self.props.texture_pick_requested.connect(self._on_pick_texture);self.props.limits_changed.connect(self._on_limits);self.props.opacity_changed.connect(self._on_opacidad);self.props.destruction_changed.connect(self._on_destruction);self.props.light_changed.connect(self._on_light);self.props.tint_changed.connect(self._on_tint);self.props.anim_changed.connect(self._on_part_anim);self.props.moon_changed.connect(self._on_moon);G.addWidget(self.props);self.split.addWidget(right);self.split.setStretchFactor(0,0);self.split.setStretchFactor(1,1);self.split.setStretchFactor(2,0);self.split.setSizes([195,940,300]);self.split.setCollapsible(1,_C);C.addWidget(self.split);return F
	def _hay_cambios(self):return bool(self.dirty or self._sfx_sucio)
	def _confirmar_descartar(self,accion):
		if not self._hay_cambios():return _B
		return QMessageBox.question(self,_tr(_B4),_tr('El mapa tiene cambios sin guardar.\n\n¿{0} sin guardar?').format(accion),QMessageBox.Yes|QMessageBox.No,QMessageBox.No)==QMessageBox.Yes
	def _modo_aislado(self):
		if self.paint_tab.light_mode:self.status.setText(_tr('Aplica o cancela el modo luz antes de hacer otra cosa'));return _B
		if self.coll_tab.edit_mode:self.status.setText(_tr('Aplica o cancela el modo edición antes de hacer otra cosa'));return _B
		return _C
	def open_file(self):
		if self._modo_aislado():return
		if not self._confirmar_descartar(_B7):return
		path,A=QFileDialog.getOpenFileName(self,_tr(_B2),rutas.inicial(_AM),_tr(_B8))
		if path:self.abrir_ruta(path,confirmar=_C)
	def abrir_ruta(self,ruta,confirmar=_B):
		if self._modo_aislado():return
		if confirmar and not self._confirmar_descartar(_B7):return
		rutas.recordar(_AM,ruta);self.load(ruta)
	def dragEnterEvent(self,ev):
		if ruta_soltada(ev.mimeData(),EXT_MAPA):ev.acceptProposedAction()
	dragMoveEvent=dragEnterEvent
	def dropEvent(self,ev):
		A=ruta_soltada(ev.mimeData(),EXT_MAPA)
		if A:ev.acceptProposedAction();self.abrir_ruta(A)
	def _doc_formato(self):
		if self.secondary_active()and self.sec:return self.sec.get(_g,self.formato)
		return self.formato
	def _codec(self):return bma3 if self.formato==formato.BT3 else bma7
	def _colisor(self):return colision3 if self.formato==formato.BT3 else collision
	VISIBLES_SIN_MAPA=TAB_MAPA,TAB_SFX
	def _tabs_vacias(self):
		for i in range(self.tabs.count()):self.tabs.setTabVisible(i,i in self.VISIBLES_SIN_MAPA)
		self.tabs.setCurrentIndex(TAB_MAPA)
	def _modo(self,fmt):
		self.formato=fmt;bt3=fmt==formato.BT3;self.prim_bar.setVisible(_C);self.prim_bar.modo_vertices(_C);self._vx=_A;self.tabs.setTabVisible(TAB_OBJ,bt3);self.tabs.setTabVisible(TAB_UV,_B);self.tabs.setTabVisible(TAB_PINTURA,_B);self.tabs.setTabVisible(TAB_COL,_B);self.coll_tab.set_surfaces(self._colisor().SURFACES);self.coll_tab.set_formato(fmt);self.tabs.setTabVisible(TAB_TEX,_B);self.textures_tab.set_capacidades();actual=self.tabs.currentIndex();self.part_tab.set_limites(partpreset.cantidad_max(fmt));self.clouds_tab.set_formato(fmt);self.port_tab.set_formato(fmt);self.port_tab.set_destructibles([{_q:A.index,_A5:sum(len(A.keys)for A in A.states)}for A in getattr(self,_U,_A)or()]);self.port_tab.set_receptor(self.receptor[_E]if self.receptor else'');self.tabs.setTabVisible(TAB_PORT,_B);self.tabs.setTabVisible(TAB_CAM,_B);self.agua_tab.set_formato(fmt);self.tabs.setTabVisible(TAB_AGUA,bt3);self._cargar_presets(fmt)
		if bt3:self.tabs.setTabVisible(TAB_ZONAS,_C)
		self.sfx_tab.set_formato(fmt);self.destruct_tab.set_capacidades()
		if not self.tabs.isTabVisible(actual):self.tabs.setCurrentIndex(TAB_MAPA)
		self.btn_save.setEnabled(_B);self.btn_save_as.setEnabled(_B);self.btn_sec.setEnabled(_B);self.btn_take.setVisible(_C);self.props.set_formato(fmt);self.props.set_read_only(_C);self.outliner.set_read_only(_C)
	def _load_bt3(self,path,pck,entry,mp):
		D=pck;A=mp;QApplication.setOverrideCursor(Qt.WaitCursor)
		try:B=scene.build(A)
		except Exception as exc:QApplication.restoreOverrideCursor();marca.error(self,_tr(_B9),str(exc));return
		QApplication.restoreOverrideCursor();self.sec=_A
		while self.doc_bar.count()>1:self.doc_bar.removeTab(1)
		self.pck,self.map,self.map_entry,self.scene=D,A,entry,B;self._tam_original=len(D.raw);self.path=path;self.dirty=_C;self.sfx=_A;self._sfx_sucio=_C;self._hidden_main=set();self._sel_keys=[];self._geo_state={};C=session.load(path);self.luces=(C or{}).get('luces')or[];self.luz_ajustes=luces.ajustes_de((C or{}).get(_BA));self.luz_excluidas=set((C or{}).get(_BB)or());self.luces_touched=_C;self.coll_tab.clear_brushes_all();self.coll_tab.scale_hint=max(5e1,B.focus_radius*.25);E=B.bbox[1][2]-B.bbox[0][2]if B.bbox else _D;self.coll_tab.clip_height=max(2e3,E*4.);self._cargar_colision_del_mapa(A,colision3)
		if C is not _A:self.coll_tab.apply_settings(C['settings']);self.coll_tab.load_brushes(C['brushes'],anadir=_B)
		self.coll_tab.selected=-1;self.coll_tab.list.setCurrentRow(-1);F=[z for z in A.sp2 if z.mesh];G=sum(len(z.mesh.faces)for z in F);self.coll_tab.set_stats(''if G else _tr(_AN));self.history.clear();self._sync_history();self._modo(formato.BT3);self._update_title();self.gl.set_luces(self.luces);self.paint_tab.load_lights(self.luces,self.luz_ajustes);self.gl.set_scene(B);self.outliner.load(A,B);self.props.sync_options(self.gl);self.props.show_limits(A.limits);self.props.clear_selection();self._show_ambient();self._sync_mapd_ui();self._sync_ground(A);self._sync_particles();self._sync_clouds();self.paint_tab.load_palette(vpaint.paleta(B));self.textures_tab.load(A,B);self.textures_tab.load_special(self._special_textures());self._sync_animadas();self._sync_sky_index();self._load_destructibles(A,B);self.uv_tab.clear();self.cman_tab.load(self._camaras(D),B.focus_radius*.12);tris=len(B.indices)//3;msg=_tr(_BC).format(len(A.parts),len(B.vertices),tris,len(A.textures))
		if A.anomalies:msg+=_tr(_BD).format(len(A.anomalies))
		msg+=_tr(' · mapa de BT3')
		if self.gl.error:msg=_tr(_BE).format(self.gl.error)
		self.status.setText(msg)
	def _guardar_sesion(self,path):
		try:
			B=[b for b in self.coll_tab.brushes if getattr(b,'user',_B)];E=bool(B)or bool(self.luces)or bool(self.luz_excluidas);C=self.coll_tab.touched or self.luces_touched
			if E:
				destino=session.save(path,self.coll_tab.brushes,self.coll_tab.settings(),self.luces,self.luz_ajustes,self.luz_excluidas);self.luces_touched=_C
				if not C:return''
				A=[]
				if B:A.append(_tr('colisión'))
				if self.luces:A.append((_tr('{0} luz')if len(self.luces)==1 else _tr('{0} luces')).format(len(self.luces)))
				return _tr('\nSesión ({0}) en {1}').format(' y '.join(A),os.path.basename(destino))
			if C:
				D=session.path_for(path)
				if os.path.isfile(D):os.remove(D)
				self.luces_touched=_C
		except OSError as exc:return _tr('\nNo se pudo guardar la sesión del mapa: {0}').format(exc)
		return''
	def _camaras(self,pck):
		out=[]
		for e in pck.entries:
			if e.size>=80 and e.data[:3]==b'CMA':
				A=cman.parse(e.data,f"{_tr("Cámara")} {len(out)+1}")
				if A is not _A:A.entry=e.index;out.append(A)
		return out
	def load(self,path):
		if self.paint_tab.light_mode:self._light_exit(_C)
		try:fmt,D,entry,B=formato.abrir(path)
		except Exception as exc:marca.error(self,_tr('No se pudo abrir'),str(exc));return
		if fmt==formato.BT3:self._load_bt3(path,D,entry,B);return
		QApplication.setOverrideCursor(Qt.WaitCursor)
		try:A=scene.build(B)
		except Exception as exc:QApplication.restoreOverrideCursor();marca.error(self,_tr(_B9),str(exc));return
		QApplication.restoreOverrideCursor();self.sec=_A
		while self.doc_bar.count()>1:self.doc_bar.removeTab(1)
		self.pck,self.map,self.map_entry,self.scene=D,B,entry,A;self._tam_original=len(D.raw);self.path=path;self.dirty=_C;self._hidden_main=set();self.history.clear();self._sync_history();self.btn_save.setEnabled(_B);self.btn_save_as.setEnabled(_B);self.btn_sec.setEnabled(_B);self._modo(formato.TTT);self.props.set_read_only(_C);self.outliner.set_read_only(_C);self._update_title();self.gl.set_scene(A);self.outliner.load(B,A);self.props.sync_options(self.gl);self.props.show_limits(B.limits);self.paint_tab.load_palette(vpaint.paleta(A));self._sync_paint();self._sync_barrier();self._sync_repair();self.destruct_tab.set_selection(len(self._sel_keys)or len(self.gl.obj_sels));self._show_ambient();self._sync_mapd_ui();self.sfx=_A;self._sfx_sucio=_C;self._sync_ground(B);self._sync_particles();self._sync_clouds();self.cman_tab.load(self._camaras(D),A.focus_radius*.12);self.coll_tab.clear_brushes_all();self.coll_tab.scale_hint=max(5e1,A.focus_radius*.25);E=A.bbox[1][2]-A.bbox[0][2]if A.bbox else _D;self.coll_tab.clip_height=max(2e3,E*4.);C=session.load(path);self.luces=(C or{}).get('luces')or[];self.luz_ajustes=luces.ajustes_de((C or{}).get(_BA));self.luz_excluidas=set((C or{}).get(_BB)or());self.luces_touched=_C;self.gl.set_luces(self.luces);self.paint_tab.load_lights(self.luces,self.luz_ajustes);self._cargar_colision_del_mapa(B)
		if C is not _A:self.coll_tab.apply_settings(C['settings']);self.coll_tab.load_brushes(C['brushes'],anadir=_B)
		self.coll_tab.selected=-1;self.coll_tab.list.setCurrentRow(-1);F=[z for z in B.sp2 if z.mesh];G=sum(len(z.mesh.faces)for z in F);self.coll_tab.set_stats(''if G else _tr(_AN));self._sel_keys=[];self._geo_state={};self._hidden_main=set();self.props.clear_selection();self.paint_tab.load_palette(vpaint.paleta(A));self.textures_tab.load(B,A);self._sync_sky_index();self.textures_tab.load_special(self._special_textures());self._sync_animadas();self._sync_objetos();self.uv_tab.clear();self._load_zones(A);self._load_destructibles(B,A);tris=len(A.indices)//3;msg=_tr(_BC).format(len(B.parts),len(A.vertices),tris,len(B.textures))
		if B.anomalies:msg+=_tr(_BD).format(len(B.anomalies))
		H,I=D.round_trip();msg+=_tr(' · reconstrucción verificada')if H else _tr(' · reconstrucción CON DIFERENCIAS ({0})').format(I)
		if self.gl.error:msg=_tr(_BE).format(self.gl.error)
		self.status.setText(msg)
	def doc_map(self):return self.sec[_A6]if self.sec and self.sec[_w]else self.map
	def doc_scene(self):return self.sec[_AO]if self.sec and self.sec[_w]else self.scene
	def secondary_active(self):return bool(self.sec and self.sec[_w])
	def _block_edit(self):
		if self.secondary_active():self.status.setText(_tr('El mapa secundario es solo de consulta'));return _B
		return _C
	def _open_secondary(self,ruta=''):
		A=ruta
		if self.map is _A or self._modo_aislado():return
		if not isinstance(A,str):A=''
		if not A:A,F=QFileDialog.getOpenFileName(self,_tr(_B5),rutas.inicial(_AM),_tr('Mapas (*.PCK1 *.pck1 *.PCK2 *.pck2 *.pak *.PAK);;Todos (*)'))
		if not A:return
		rutas.recordar(_AM,A)
		try:
			D,G,H,B=formato.abrir(A);QApplication.setOverrideCursor(Qt.WaitCursor)
			try:E=scene.build(B)
			finally:QApplication.restoreOverrideCursor()
		except Exception as exc:marca.error(self,_tr('No se pudo abrir el secundario'),str(exc));return
		self._close_secondary(silencioso=_B);C=os.path.splitext(os.path.basename(A))[0];self.sec={_A6:B,_AO:E,'name':C,'path':A,_g:D,_w:_C,_A7:set(),'history':history.History()};self.doc_bar.addTab(C);self.doc_bar.setCurrentIndex(1);self.status.setText(_tr('Secundario: {0} partes · {1} texturas').format(len(B.parts),len(B.textures)))
	def _close_secondary(self,silencioso=_C):
		if self.sec is _A:return
		self.sec=_A
		if self.doc_bar.count()>1:self.doc_bar.blockSignals(_B);self.doc_bar.removeTab(1);self.doc_bar.setCurrentIndex(0);self.doc_bar.blockSignals(_C)
		self._show_document(_C)
		if not silencioso:self.status.setText(_tr('Mapa secundario cerrado'))
	def _on_doc_tab(self,index):
		if self.sec is _A:return
		self._show_document(index==1)
	def _show_document(self,secundario):
		H='cam';G='sel';A=secundario
		if self.gl._tmode is not _A:self.gl.cancel_transform(_C)
		E=set(self.gl.hidden);F=np.array(self.gl.target),self.gl.dist,self.gl.yaw,self.gl.pitch
		if self.sec is not _A:
			if self.sec[_w]:self.sec[_A7]=E;self.sec[G]=list(self._sel_keys);self.sec[H]=F
			else:self._hidden_main=E;self._sel_main=list(self._sel_keys);self._cam_main=F
			self.sec[_w]=bool(A)
		C=self.doc_map();B=self.doc_scene()
		if C is _A:return
		self.gl.set_scene(B);D=self.sec.get(H)if A else getattr(self,'_cam_main',_A)
		if D is not _A:self.gl.target=np.array(D[0]);self.gl.dist,self.gl.yaw,self.gl.pitch=D[1:]
		self.gl.edit_mode=_C;self.outliner.load(C,B);self.props.sync_options(self.gl);self.props.show_limits(C.limits);self.props.clear_selection();I=self.sec[_A7]if A else getattr(self,'_hidden_main',set());self.outliner.apply_hidden({k for k in I if k in B.by_part});self.props.set_read_only(A);self.outliner.set_read_only(A);self.destruct_tab.set_read_only(A);self._load_destructibles(self.doc_map(),B);self._sync_barrier();J=(self.sec.get(G)if A else getattr(self,'_sel_main',_A))or[];self._set_selection([k for k in J if k in B.by_part],push=_C);self._sync_history();self._sync_take();self.uv_tab.clear();self._refresh_brushes();self.gl.update()
	def _take_from_secondary(self):
		if not self.secondary_active():return
		if self.tabs.currentIndex()==TAB_DEST:self._take_destruct();return
		if not self._sel_keys:return
		B=self.map.groups;A=QMenu(self)
		for g in range(len(B)):C=A.addAction(_tr('Añadir a Grupo {0:02d}').format(g));C.triggered.connect(lambda _c=_C,x=g:self._take_into(x))
		A.exec_(self.btn_take.mapToGlobal(self.btn_take.rect().bottomLeft()))
	def _take_destruct(self):
		A=self.destruct_tab.current()
		if A is _A or self.sec is _A:return
		try:B=mdest.inline(self.sec[_A6],A,f"secundario_{A.index}",self.sec.get(_g,self.formato))
		except Exception as exc:marca.error(self,_tr('No se pudo traer'),str(exc));return
		self._merge_destruct(B,'el secundario')
	def _take_into(self,destino):
		claves=sorted(self._sel_keys)
		if not claves:return
		try:B=mpart.inline(self.sec[_A6],claves,self.sec[_AO].part_names,self.sec.get(_g,self.formato));destino=self._destino_por_alfa(B,destino);D,n,C,A=self._merge_parts(B,destino)
		except Exception as exc:marca.error(self,_tr(_h),str(exc));return
		base=len(self.map.groups[destino].parts)
		if A is _A:A=[(destino,base+i)for i in range(n)]
		self.doc_bar.setCurrentIndex(0);self._rebuild_map(D,_tr('importar {0} partes del secundario').format(n),seleccion=A);extra=f" · {C} texturas añadidas"if C else'';self.status.setText(_tr('{0} partes traídas del secundario al grupo {1:02d}{2}').format(n,destino,extra))
	def _snap(self,indices):return{int(i):bytes(self.pck.entries[int(i)].data)for i in indices}
	def doc_history(self):
		if self.secondary_active():return self.sec['history']
		return self.history
	def _commit(self,label,before,sel_antes=_A):
		after={i:bytes(self.pck.entries[i].data)for i in before}
		if self.history.push(label,before,after,sel_antes,list(self._sel_keys)):self._sync_history();self._mark_dirty()
	def _sync_history(self):A=self.doc_history();self.btn_undo.setEnabled(A.can_undo());self.btn_redo.setEnabled(A.can_redo());self.btn_undo.setToolTip(_tr('Deshacer: {0}').format(A.undo_label())if A.can_undo()else _tr('Nada que deshacer'));self.btn_redo.setToolTip(_tr('Rehacer: {0}').format(A.redo_label())if A.can_redo()else _tr('Nada que rehacer'))
	def _undo(self):
		A=self.doc_history().undo()
		if A is _A:return
		self._restore(*A,verbo='Deshecho')
	def _redo(self):
		A=self.doc_history().redo()
		if A is _A:return
		self._restore(*A,verbo='Rehecho')
	def _restore(self,label,entries,seleccion,verbo='Deshecho'):
		if entries:
			for(B,C)in entries.items():self.pck.set_entry(B,C)
			if self.map_entry is not _A and self.map_entry.index in entries:self._refresh_map()
			self._show_ambient();self._sync_mapd_ui();self.textures_tab.load_special(self._special_textures());self._sync_barrier();self._sync_particles();self._sync_clouds()
			if self.formato==formato.BT3:self._load_destructibles(self.map,self.scene,mantener=_B);self._sync_objetos()
			self._mark_dirty()
		A=self.doc_scene()
		if A is not _A:self._set_selection([k for k in seleccion if k in A.by_part],push=_C)
		self._sync_history();self.status.setText(_tr('{0}: {1}').format(verbo,label))
	def _refresh_map(self):
		entry=self.pck.entries[self.map_entry.index];C=set(self.gl.hidden);seleccion=list(self._sel_keys);A=self._codec().parse(entry.data);B=scene.build(A);self.map,self.map_entry,self.scene=A,entry,B;self.gl.set_scene(B,keep_view=_B);self.gl.hidden=C;self.outliner.load(A,B);self.props.sync_options(self.gl);self.props.show_limits(A.limits);self.textures_tab.load(A,B);self.textures_tab.load_special(self._special_textures());self.uv_tab.clear();self.paint_tab.load_palette(vpaint.paleta(B))
		if self.formato==formato.BT3:self._sync_animadas();self._sync_sky_index();self._sync_ground(A);self._sync_particles();self._sync_clouds();self._load_destructibles(A,B);self._sel_keys=[];self._set_selection([k for k in seleccion if k in B.by_part],push=_C);return
		self._sync_sky_index();self._sync_barrier();self._sync_repair();self.destruct_tab.set_selection(len(self._sel_keys)or len(self.gl.obj_sels));self._sync_ground(A);self._sync_particles();self._sync_clouds();self._load_destructibles(A,B,mantener=_B);D=[z for z in A.sp2 if z.mesh];E=sum(len(z.mesh.faces)for z in D);self.coll_tab.set_stats(''if E else _tr(_AN));self._sync_geo_state();self._sel_keys=[];self._set_selection([k for k in seleccion if k in B.by_part],push=_C);self._refresh_brushes()
	def _update_title(self):name=os.path.splitext(os.path.basename(self.path))[0]if self.path else'';self.lbl_file.setText(name+(' *'if self.dirty else''));self.setWindowTitle(f"{name}{" *"if self.dirty else""} — {TITULO}"if self.path else TITULO)
	def _mark_dirty(self):self.dirty=_B;self._update_title()
	def _load_zones(self,sc):
		A=-1
		for e in pck_entradas(self.pck):
			if zones.valid(e.data):A=e.index;break
		if A<0:self.tabs.setTabVisible(TAB_ZONAS,_C);self.zones_tab.entry=-1;return
		self.zones_tab.load(A,self.pck.entries[A].data,top_view(sc));self.tabs.setTabVisible(TAB_ZONAS,_B)
	def _special_textures(self):
		bt3=self.formato==formato.BT3;out=[]
		for(C,F)in ESPECIALES_BT3 if bt3 else ESPECIALES:
			if C>=len(self.pck.entries):continue
			E=self.pck.entries[C].data
			if bt3 and C==ENTRADA_AGUA:A=agua3.parse(E).texturas
			elif bt3:A=ctex.parse(E,0)
			else:A=atex.parse(E)
			if bt3 and C==ENTRADA_NORMALES:A=[t for t in A if t.width>=agua3.LADO_MINIMO]
			D=_A
			if bt3 and C==ENTRADA_TORMENTA and len(A)==len(NOMBRES_TORMENTA):D=NOMBRES_TORMENTA
			if bt3 and C==ENTRADA_EFECTO:
				if len(A)==len(NOMBRES_SALPICADURA):D=NOMBRES_SALPICADURA
				elif len(A)==len(NOMBRES_GEISER):D=NOMBRES_GEISER
			decode=ctex.decode if bt3 else textures.decode
			if not A:out.append({_P:C,_E:F,_G:_A,_M:_A,_p:0,_AP:0});continue
			for tex in A:H=D[tex.index]if D else F;out.append({_P:C,_E:H,_G:tex,_M:decode(E,tex)[0],_p:0,_AP:0})
		total={}
		for B in out:total[B[_E]]=total.get(B[_E],0)+1
		G={}
		for B in out:B[_p]=G.get(B[_E],0);G[B[_E]]=B[_p]+1;B[_AP]=total[B[_E]]
		return out
	def _voltear(self,tiras):
		A=tiras
		if self.formato==formato.BT3:return bma3.flip_strips(self.map,A)
		return lightbake.voltear_tiras(self.map,A)
	def _on_export_all(self):
		if self.map is _A or not self.map.textures:return
		B=QFileDialog.getExistingDirectory(self,_tr('Carpeta donde exportar'),rutas.inicial(_i))
		if not B:return
		rutas.recordar(_i,B);base=os.path.join(B,os.path.splitext(os.path.basename(self.path or'mapa'))[0]);D=os.path.join(base,'especiales');QApplication.setOverrideCursor(Qt.WaitCursor);n=C=0
		try:
			os.makedirs(base,exist_ok=_B)
			for t in self.map.textures:
				E=self.scene.images[t.index]if t.index<len(self.scene.images)else _A
				if E is _A:C+=1;continue
				E.save(os.path.join(base,f"textura_{t.index:02d}.png"));n+=1
			for A in self.textures_tab.especiales:
				if A[_M]is _A:continue
				os.makedirs(D,exist_ok=_B);F=_tr(A[_E]).replace(' ','_').lower();A[_M].save(os.path.join(D,f"{A[_P]:02d}_{F}.png"));n+=1
		except OSError as exc:QApplication.restoreOverrideCursor();marca.error(self,_tr(_AQ),str(exc));return
		QApplication.restoreOverrideCursor();aviso=_tr(' · {0} no se pudieron decodificar').format(C)if C else'';self.status.setText(_tr('{0} texturas exportadas en {1}{2}').format(n,os.path.basename(base),aviso));marca.info(self,_tr('Texturas exportadas'),_tr('{0} imágenes guardadas en:\n{1}').format(n,base))
	def _reload_special(self):self.textures_tab.load_special(self._special_textures())
	def _pick_image(self,ancho,alto):
		A,B=QFileDialog.getOpenFileName(self,f"Imagen de {ancho}×{alto}",rutas.inicial(_i),_tr(_BF))
		if not A:return
		rutas.recordar(_i,A);from PIL import Image
		try:return Image.open(A).convert(_c)
		except Exception as exc:marca.error(self,_tr('No se pudo abrir la imagen'),str(exc));return
	def _tabla_bt3(self):return ctex.tabla(self.map.data,self.map.textures)
	def _aplicar_tabla_bt3(self,tabla,etiqueta,mapa=_A):
		try:A=compactor3.compact(self.map,tex=tabla)
		except Exception as exc:marca.error(self,_tr('No se pudo reconstruir la tabla de texturas'),str(exc));return _C
		self._rebuild_map(A,etiqueta,mapa=mapa);return _B
	def _crear_textura_bt3(self):
		D=NewTextureDialog(self,paletas=(16,256),fmt=self.formato)
		if D.exec_()!=QDialog.Accepted:return
		ancho,A,E=D.values()
		if ancho<32 or A<32:marca.aviso(self,_tr(_AR),_tr(_BG));return
		F=self._pick_image(ancho,A)
		if F is _A:return
		QApplication.setOverrideCursor(Qt.WaitCursor)
		try:B=self._tabla_bt3();B.append(ctex.nueva(ancho,A,E,F))
		finally:QApplication.restoreOverrideCursor()
		C=len(B)-1
		if self._aplicar_tabla_bt3(B,_tr(_BH).format(C)):self.textures_tab.list.setCurrentRow(C);self.status.setText(_tr(_BI).format(C,ancho,A,E))
	def _borrar_texturas_bt3(self,keep,remap,etiqueta):
		QApplication.setOverrideCursor(Qt.WaitCursor)
		try:
			A=self._tabla_bt3();A=[A[i]for i in keep];B=bytearray(self.map.data)
			for C in self.map.subgroups:D=remap.get(C.tex_index,0);struct.pack_into('<H',B,C.offset,D);struct.pack_into('<H',B,C.offset+12,D)
			self.map.data=bytes(B)
		finally:QApplication.restoreOverrideCursor()
		return self._aplicar_tabla_bt3(A,etiqueta)
	def _purge_textures_bt3(self):
		D={s.tex_index for s in self.map.subgroups};D|={p.tex_index for p in self.map.parts};A=[t.index for t in self.map.textures if t.index not in D]
		if not A or len(self.map.textures)-len(A)<1:return 0
		G=set(A);E=[t.index for t in self.map.textures if t.index not in G];H={B:A for(A,B)in enumerate(E)};I=[self._tabla_bt3()[i]for i in E];B=bytearray(self.map.data)
		for C in self.map.subgroups:F=H.get(C.tex_index,0);struct.pack_into('<H',B,C.offset,F);struct.pack_into('<H',B,C.offset+12,F)
		self.map.data=bytes(B);self.pck.set_entry(self.map_entry.index,compactor3.compact(self.map,tex=I));self._refresh_map();return len(A)
	def _medida_textura_bt3(self,indice,img,ancho,alto,colores):
		B=colores;A=indice;QApplication.setOverrideCursor(Qt.WaitCursor)
		try:C=self._tabla_bt3();C[A]=ctex.nueva(ancho,alto,B,img)
		finally:QApplication.restoreOverrideCursor()
		if self._aplicar_tabla_bt3(C,_tr('cambiar la textura {0}').format(A)):self.textures_tab.list.setCurrentRow(A);self.status.setText(_tr(_Ak).format(A,ancho,alto,B))
	def _on_create_texture(self):
		if self.map is _A or self._block_edit():return
		if self.formato==formato.BT3:self._crear_textura_bt3();return
		C=NewTextureDialog(self,fmt=self.formato)
		if C.exec_()!=QDialog.Accepted:return
		ancho,A,D=C.values();E=self._pick_image(ancho,A)
		if E is _A:return
		antes=self._snap([self.map_entry.index])
		try:F,B=builder.new_texture(self.map,ancho,A,D,E)
		except Exception as exc:marca.error(self,_tr('No se pudo crear la textura'),str(exc));return
		self.pck.set_entry(self.map_entry.index,F);self._refresh_map();self._commit(_tr(_BH).format(B),antes);self.textures_tab.list.setCurrentRow(B);self.status.setText(_tr(_BI).format(B,ancho,A,D))
	def _on_delete_texture(self,indices):
		if self.map is _A or self._block_edit():return
		if isinstance(indices,int):indices=[indices]
		borrar=sorted({i for i in indices if 0<=i<len(self.map.textures)})
		if not borrar:return
		if len(self.map.textures)-len(borrar)<1:self.status.setText(_tr('El mapa debe conservar al menos una textura'));return
		A=set(borrar);B=[p for p in self.map.parts if p.tex_index in A];D=0
		if B:
			E=TexturePicker(self,self.map,self.scene,A,_tr('{0} partes usan las texturas a eliminar. Elige con cuál sustituirlas:').format(len(B)))
			if E.exec_()!=QDialog.Accepted or E.chosen()is _A:return
			D=E.chosen()
		elif QMessageBox.question(self,_tr('Eliminar texturas'),_tr('¿Seguro que quieres eliminar {0} texturas?').format(len(borrar))if len(borrar)>1 else _tr('¿Seguro que quieres eliminar la textura {0}?').format(borrar[0]),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		F=[t.index for t in self.map.textures if t.index not in A];C={B:A for(A,B)in enumerate(F)};destino=C.get(D,0)
		for i in A:C[i]=destino
		etiqueta=_tr('eliminar la textura {0}').format(borrar[0])if len(borrar)==1 else _tr('eliminar {0} texturas').format(len(borrar))
		if self.formato==formato.BT3:
			if not self._borrar_texturas_bt3(F,C,etiqueta):return
		else:
			antes=self._snap([self.map_entry.index])
			try:G=builder.set_texture_set(self.map,F,C)
			except Exception as exc:marca.error(self,_tr(_A8),str(exc));return
			self._rebuild_map(G,etiqueta,seleccion=[],antes=antes)
		self.textures_tab.list.setCurrentRow(min(borrar[0],len(self.map.textures)-1));extra=_tr(' · {0} partes pasan a la {1}').format(len(B),D)if B else'';self.status.setText(_tr('Textura {0} eliminada{1}').format(borrar[0],extra)if len(borrar)==1 else _tr('{0} texturas eliminadas{1}').format(len(borrar),extra))
	def _on_delete_special(self,index):
		A=self.textures_tab.especiales[index]
		if A[_P]==ENTRADA_NORMALES and self._agua is not _A and any(s.relieve for s in self._agua.superficies):marca.error(self,_tr('No se puede eliminar'),_tr('Hay capas de agua con relieve que usan estas texturas. Quita primero el relieve de esas capas.'));return
		if A[_P]!=ENTRADA_BARRERA and QMessageBox.question(self,_tr('Eliminar textura especial'),_tr('¿Seguro que quieres eliminar {0}?').format(_tr(A[_E])),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		B=self.pck.entries[A[_P]];antes=self._snap([B.index]);self.pck.set_entry(B.index,_L);self._commit(_tr('eliminar {0}').format(A[_E]),antes);self.textures_tab.load_special(self._special_textures());self.status.setText(_tr('{0} eliminada').format(A[_E]))
	def _on_sel_textura(self,clase,indice):
		A=indice
		if self.map is _A:return
		if clase==_F:
			if self.formato!=formato.BT3:return
			self.tabs.setCurrentIndex(TAB_OBJ);self.objetos_tab.seleccionar(A);self.status.setText(_tr('Objeto {0} seleccionado').format(A+1));return
		claves=[(p.group,p.index)for p in self.map.parts if p.tex_index==A]
		if not claves:self.status.setText(_tr('Ninguna parte usa esta textura'));return
		self.tabs.setCurrentIndex(TAB_MAPA);self._set_selection(claves);self.gl.focus_selected();self.status.setText(_tr('{0} partes usan la textura {1}').format(len(claves),A))
	def _purge_textures(self):
		if self.map is _A:return 0
		B,A=builder.purge_textures(self.map)
		if not A:return 0
		self.pck.set_entry(self.map_entry.index,B);self._refresh_map();return len(A)
	def _compact(self):
		if self.map is _A:return 0
		B=len(self.map.data)
		try:A=compactor.compact(self.map);D=bma7.parse(A);C=compactor.verify(self.map,D)
		except Exception as exc:self.status.setText(_tr('Compactación omitida: {0}').format(exc));return 0
		if C:self.status.setText(_tr('Compactación omitida: ')+', '.join(C));return 0
		if len(A)>=B:return 0
		self.pck.set_entry(self.map_entry.index,A);self._refresh_map();return B-len(A)
	def _on_replace_special(self,index,img,medida=_A,colores=_A):
		D=colores;C=medida;B=img
		if self._block_edit():return
		if self.formato==formato.BT3:self._reemplazar_bt3(-1,B,especial=index);return
		A=self.textures_tab.especiales[index]
		if A.get(_AP,1)>1:marca.aviso(self,_tr(_j),_tr('Esta entrada guarda varias texturas y todavía no se pueden reemplazar por separado en TTT.'));return
		F=self.pck.entries[A[_P]];G=REGLAS.get(A[_P],{});t=A[_G]
		if C is _A:
			if t is _A:
				C,D=self._pedir_especial(A,B.size)
				if C is _A:return
			else:C,D=(t.width,t.height),t.n_colors
		ancho,E=C
		if B.size!=(ancho,E):B=B.convert(_c).resize((ancho,E))
		try:H=atex.build(ancho,E,D,B,G.get('marca',0))
		except Exception as exc:marca.error(self,_tr(_j),str(exc));return
		antes=self._snap([F.index]);self.pck.set_entry(F.index,H);verbo='crear'if t is _A else'reemplazar';self._commit(_tr('{0} {1}').format(verbo,A[_E]),antes);self.textures_tab.load_special(self._special_textures());self.textures_tab.list_esp.setCurrentRow(index);self._sync_barrier();self._sync_particles();self._sync_clouds();self._mark_dirty();self.status.setText(_tr('{0} · {1}×{2}, {3} colores').format(A[_E],ancho,E,D))
	def _pedir_especial(self,datos,tamano,colores=_A):
		B=datos;C=REGLAS.get(B[_P],{});A=C.get('medida');paletas=C.get('paletas');base=A or tamano;aviso=f"{B[_E]} debe ser de {A[0]}×{A[1]}."if A else f"{B[_E]}: elige tamaño y paleta."
		if paletas and len(paletas)==1:aviso+=_tr(' Solo admite {0} colores.').format(paletas[0])
		D=NewTextureDialog(self,B[_E],base[0],base[1],colores or(paletas[0]if paletas else 256),fmt=self.formato,pedir_medida=A is _A,pedir_color=not(paletas and len(paletas)==1),aviso=aviso,paletas=paletas)
		if D.exec_()!=QDialog.Accepted:return _A,_A
		ancho,E,col=D.values()
		if A:ancho,E=A
		if paletas:col=col if col in paletas else paletas[0]
		return(ancho,E),col
	def _on_edit_texture(self):
		if self.map is _A or self._block_edit():return
		F=self.textures_tab.current_special
		if F>=0:
			G=self.textures_tab.especiales[F];t,D=G[_G],G[_M]
			if t is _A or D is _A:return
			E,B=self._pedir_especial(G,(t.width,t.height),t.n_colors)
			if E is _A:return
			if(E[0],E[1],B)==(t.width,t.height,t.n_colors):return
			self._on_replace_special(F,D.convert(_c).resize(E),E,B);return
		A=self.textures_tab.current_index()
		if A<0 or A>=len(self.map.textures):return
		t=self.map.textures[A];D=self.scene.images[A]if A<len(self.scene.images)else _A
		if D is _A:return
		bt3=self.formato==formato.BT3;B=t.n_colors if t.n_colors in builder.PALETAS else 256;H=NewTextureDialog(self,_tr('Editar la textura {0}').format(A),t.width,t.height,B,fmt=self.formato,paletas=(16,256)if bt3 else _A)
		if H.exec_()!=QDialog.Accepted:return
		ancho,C,B=H.values()
		if(ancho,C,B)==(t.width,t.height,t.n_colors):return
		if bt3:
			if ancho<32 or C<32:marca.aviso(self,_tr(_AR),_tr(_BG));return
			self._medida_textura_bt3(A,D.convert(_c).resize((ancho,C)),ancho,C,B);return
		antes=self._snap([self.map_entry.index])
		try:I=builder.replace_texture(self.map,A,D.convert(_c).resize((ancho,C)),ancho,C,B)
		except Exception as exc:marca.error(self,_tr('No se pudo editar'),str(exc));return
		self.pck.set_entry(self.map_entry.index,I);self._refresh_map();self._commit(_tr('editar la textura {0}').format(A),antes);self.textures_tab.list.setCurrentRow(A);self.status.setText(_tr(_Ak).format(A,ancho,C,B))
	def _reemplazar_bt3(self,index,img,especial=-1):
		A=img
		if especial>=0:C=self.textures_tab.especiales[especial];t,base=C[_G],self.pck.entries[C[_P]].data
		else:t,base=self.map.textures[index],self.map.data
		if t is _A:marca.aviso(self,_tr('Ranura vacía'),_tr('Todavía no se pueden crear texturas nuevas en un mapa de BT3.'));return
		if A.size!=(t.width,t.height):
			if not marca.pregunta(self,_tr('Ajustar la imagen'),_tr('La imagen es de {0}×{1} y la textura de {2}×{3}.\n\n¿Ajustarla a la medida de la textura?').format(A.size[0],A.size[1],t.width,t.height)):return
			A=A.resize((t.width,t.height))
		antes=self._snap([self.map_entry.index if especial<0 else self.textures_tab.especiales[especial][_P]]);QApplication.setOverrideCursor(Qt.WaitCursor)
		try:B=ctex.replace(base,t,A)
		except Exception as exc:QApplication.restoreOverrideCursor();marca.error(self,_tr(_j),str(exc));return
		QApplication.restoreOverrideCursor()
		if especial>=0:self.pck.set_entry(self.textures_tab.especiales[especial][_P],B);self._commit(_tr('reemplazar una textura especial'),antes);self.textures_tab.load_special(self._special_textures());self._sync_barrier();self._sync_particles();self._sync_clouds();self.status.setText(_tr('Textura especial reemplazada'));return
		self.map.data=B;self.pck.set_entry(self.map_entry.index,B);D,err=ctex.decode(B,t)
		if err:marca.error(self,_tr(_BJ),err);return
		self.scene.images[index]=D;self._sync_tex_rota();self.gl.reload_textures();self.textures_tab.refresh_current();self.textures_tab.refresh_icon(index);self.outliner.refresh_icons(self.scene);self._commit(_tr('reemplazar la textura {0}').format(index),antes);self.status.setText(_tr(_BK).format(index))
	def _aviso_medida(self,ancho,alto):A=', '.join(str(v)for v in tamanos_de(self.formato));return _tr('Se admiten lados de {0}, con una proporción de 1:1, 1:2 o 1:4 en cualquier sentido.').format(A)
	def _on_replace_texture(self,index,img):
		B=img
		if self.formato==formato.BT3:self._reemplazar_bt3(index,B);return
		t=self.map.textures[index];C=B.size;B,ancho,A=ajustar_medida(B,self.formato)
		if not medida_valida(ancho,A,self.formato):marca.aviso(self,_tr(_AR),self._aviso_medida(ancho,A));return
		if(ancho,A)!=C:self.status.setText(_tr('La imagen se redujo de {0}×{1} a {2}×{3} para este juego').format(C[0],C[1],ancho,A))
		D=t.n_colors if t.n_colors in builder.PALETAS else 256;E=NewTextureDialog(self,_tr('Paleta de la textura'),ancho,A,D,fmt=self.formato,pedir_medida=_C,aviso=_tr('Imagen de {0}×{1}. Elige la paleta.').format(ancho,A))
		if E.exec_()!=QDialog.Accepted:return
		D=E.values()[2];self._aplicar_textura(index,B,ancho,A,D,f"reemplazar la textura {index}")
	def _aplicar_textura(self,index,img,ancho,alto,colores,etiqueta):
		C=img;B=colores;A=alto;t=self.map.textures[index]
		if self.formato==formato.BT3:
			if(ancho,A,B)==(t.width,t.height,t.n_colors):self._reemplazar_bt3(index,C);return
			self._medida_textura_bt3(index,C,ancho,A,B);return
		antes=self._snap([self.map_entry.index])
		if(ancho,A,B)!=(t.width,t.height,t.n_colors):
			QApplication.setOverrideCursor(Qt.WaitCursor)
			try:E=builder.replace_texture(self.map,index,C,ancho,A,B)
			except Exception as exc:QApplication.restoreOverrideCursor();marca.error(self,_tr(_j),str(exc));return
			QApplication.restoreOverrideCursor();self.pck.set_entry(self.map_entry.index,E);self._refresh_map();self._commit(etiqueta,antes);self.textures_tab.list.setCurrentRow(index);self.status.setText(_tr(_Ak).format(index,ancho,A,B));return
		QApplication.setOverrideCursor(Qt.WaitCursor)
		try:D=textures.replace(self.map.data,self.map.textures[index],C)
		except Exception as exc:QApplication.restoreOverrideCursor();marca.error(self,_tr(_j),str(exc));return
		QApplication.restoreOverrideCursor();self.map.data=D;F,err=textures.decode(D,self.map.textures[index])
		if err:marca.error(self,_tr(_BJ),err);return
		self.scene.images[index]=F;self.pck.set_entry(self.map_entry.index,D);self._sync_tex_rota();self.gl.reload_textures();self.textures_tab.refresh_current();self.textures_tab.refresh_icon(index);self.outliner.refresh_icons(self.scene);self._commit(etiqueta,antes);self.status.setText(_tr(_BK).format(index))
	def _selected_parts(self):
		if self.map is _A:return[]
		if self._sel_keys:return[self.map.groups[g].parts[i]for(g,i)in self._sel_keys]
		item=self.outliner.tree.currentItem();data=item.data(0,Qt.UserRole)if item else _A
		if data and data[0]==_Al:return list(self.map.groups[data[1]].parts)
		return[]
	def _shrink(self,tris,detail):
		if not tris:return tris
		C=[tuple((v[0],-v[2],v[1])for v in t)for t in tris];B,A=collision.weld(C);A,planes=collision.filter_faces(B,A,_A,orient=_C);A,D=collision.simplify(B,A,planes,detail,orient=_C);return[tuple(scene.conv(*B[i])for i in f)for f in A]
	def _solid_parts(self):
		A=[p for p in self._selected_parts()if(p.group,p.index)not in self.gl.hidden]
		if not self.coll_tab.skip_alpha.isChecked()or self.scene is _A:return A,0
		B=[]
		for p in A:
			tex=p.tex_index
			if 0<=tex<len(self.scene.tex_alpha)and self.scene.tex_alpha[tex]:continue
			B.append(p)
		return B,len(A)-len(B)
	def _on_clear_collision(self):
		if self.map is _A:return
		if QMessageBox.question(self,_tr('Borrar colisión'),_tr('Se quitará todo el suelo de colisión del mapa. ¿Continuar?'),QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes:return
		antes=self._snap([self.map_entry.index])
		if self.formato==formato.BT3:self.map.data=colision3.clear(self.map)
		else:self.map.data=collision.clear(self.map.data)
		self._reload_collision();self._commit(_tr('borrar la colisión'),antes);self.status.setText(_tr('Colisión eliminada'))
	def _reload_collision(self):entry=self.map_entry;self.pck.set_entry(entry.index,self.map.data);parsed=self._codec().parse(self.map.data,load_vertices=_C);self.map.sp2=parsed.sp2;self.map.header=parsed.header;scene.rebuild_collision(self.scene,self.map);self.gl.reload_lines();A=[z for z in self.map.sp2 if z.mesh];B=sum(len(z.mesh.faces)for z in A);self.coll_tab.set_stats(''if B else _tr(_AN));self._mark_dirty()
	def _on_pick_texture(self,keys):
		if self.map is _A or self._block_edit():return
		claves=list(keys)
		if not claves:return
		C={self.map.groups[g].parts[i].tex_index for(g,i)in claves};actual=C.pop()if len(C)==1 else-1;D=self._ciclos_mapa();A=TexturePicker(self,self.map,self.scene,-1,_tr('Elige la textura para la selección'),D);A.list.setCurrentRow(actual if 0<=actual<A.list.count()else 0)
		if A.exec_()!=QDialog.Accepted:return
		B=A.chosen()
		if B is _A:return
		if A.es_animacion():self._asignar_animacion(claves,B)
		elif B!=actual or len(claves)>1:self._on_part_texture(claves,B)
	def _asignar_animacion(self,claves,indice):
		C=indice;D=self._ciclos_mapa()
		if not 0<=C<len(D):return
		base=D[C][_Z][0];B=self.map;A,F=[],[]
		for(g,i)in claves:
			G=B.groups[g].parts[i];E=B.groups[g].subgroups[G.subgroup]
			if E not in A:A.append(E);F+=[(p.group,p.index)for p in E.parts]
		if not A:return
		if any(s.tex_index!=base for s in A):
			self._on_part_texture(F,base)
			for s in A:B.data=bma3.set_sub_textura(B.data,s,base);s.tex_index=s.tex_copy=base
			self.pck.set_entry(self.map_entry.index,B.data)
		self._aplicar_utx(D,{s.offset:C for s in A},_tr(_BL));self.status.setText(_tr(_BM))
	def _sync_sky_index(self):
		indices=[]
		if self.map is not _A and self.map.parts:
			fondo=[p for p in self.map.parts if p.group==GRUPO_CIELO]
			if not fondo:fondo=[self.map.parts[0]]
			n=len(self.map.textures);indices=sorted({p.tex_index for p in fondo if 0<=p.tex_index<n})
		self.textures_tab.set_sky_index(indices)
	def _on_sky_preset(self):
		if self.map is _A or self._block_edit():return
		D=self.textures_tab.current_index()
		if D<0 or D>=len(self.map.textures):return
		E=SkyPicker(self)
		if E.vacio():marca.info(self,_tr('Sin cielos'),_tr('No hay imágenes en la carpeta de cielos de la herramienta.'));return
		if E.exec_()!=QDialog.Accepted:return
		archivo=E.chosen()
		if not archivo:return
		A=cielos.imagen(archivo)
		if A is _A:marca.error(self,_tr('No se pudo abrir el cielo'),archivo);return
		C=A.size;A,ancho,B=ajustar_medida(A,self.formato)
		if not medida_valida(ancho,B,self.formato):marca.aviso(self,_tr(_AR),_tr('{0} es de {1}×{2}.').format(archivo,*C)+'\n\n'+self._aviso_medida(ancho,B));return
		F=256 if self.formato==formato.BT3 else cielos.COLORES;self._aplicar_textura(D,A,ancho,B,F,_tr('aplicar el cielo {0}').format(archivo))
		if(ancho,B)!=C:self.status.setText(_tr('{0} se redujo de {1}×{2} a {3}×{4} para este juego').format(archivo,C[0],C[1],ancho,B))
	def _on_part_texture(self,keys,tex_index):
		A=tex_index
		if self.map is _A or self._block_edit():return
		antes=self._snap([self.map_entry.index]);claves=[keys]if isinstance(keys,tuple)else list(keys);B=[]
		for key in claves:
			C=self.map.groups[key[0]].parts[key[1]]
			if C.tex_index==A:continue
			self.map.data=bma7.set_part_texture(self.map.data,C,A);C.tex_index=A;D=self.scene.by_part.get(key)
			if D is not _A:
				D.tex=A;E=self.scene.images[A]if A<len(self.scene.images)else _A
				if E is not _A:D.alpha=bool(self.scene.tex_alpha[A])
			self.outliner.set_part_texture(key,A,self.scene);B.append(key)
		if not B:return
		self.pck.set_entry(self.map_entry.index,self.map.data);self.props.show_parts(self.map,self.scene,claves);self._load_uv(claves[-1])
		if any(k[0]==bma7.ANIM_GROUP for k in B):self._sync_tex_rota();self.gl.reload_textures()
		self.gl.update();self._commit(_tr('textura {0} en {1} partes').format(A,len(B)),antes);self.status.setText(f"{self.scene.part_names[B[0]]} usa ahora la textura {A}"if len(B)==1 else f"{len(B)} partes usan ahora la textura {A}")
	def _sync_tex_rota(self):
		if self.map is _A or self.scene is _A:return
		self.scene.tex_rota=scene.texturas_rotas(self.map)
	def _anim_paleta_ok(self,keys):
		A=[]
		for key in keys:
			B=self.map.groups[key[0]].parts[key[1]];i=B.tex_index
			if 0<=i<len(self.map.textures)and self.map.textures[i].n_colors>16:A.append(i)
		if not A:return _B
		return marca.pregunta(self,_tr('La textura no admite animación'),_tr('Las texturas {0} tienen más de 16 colores y TTT solo lee 4 bits por píxel en las partes animadas: en el juego saldrán a bandas. Reduce la paleta a 16 colores antes de animarlas.\n\n¿Animar de todas formas?').format(', '.join(str(i)for i in sorted(set(A)))))
	def _on_part_anim(self,keys,u,v):
		if self.map is _A or self._block_edit():return
		if(u or v)and self.formato==formato.TTT and not self._anim_paleta_ok(keys):self.props.show_anim(self.map,keys,getattr(self.scene,'cloud_parts',()));return
		antes=self._snap([self.map_entry.index]);B=bma7.anim_word(u,v);A=[]
		for key in keys:
			C=self.map.groups[key[0]].parts[key[1]]
			if C.anim==B:continue
			self.map.data=bma7.set_part_anim(self.map.data,C,u,v);C.anim=B;A.append(key)
		if not A:return
		self.pck.set_entry(self.map_entry.index,self.map.data);self.gl._anim_any=any(A.part.anim for A in self.scene.draws);self.gl.update();self._commit(_tr('animación en {0} partes').format(len(A)),antes);self.status.setText(f"{len(A)} partes sin animación"if not B else f"{len(A)} partes se mueven a velocidad {max(abs(u),abs(v))}")
	def _sync_take(self):
		if not self.secondary_active():self.btn_take.setVisible(_C);return
		A=self.tabs.currentIndex()==TAB_DEST;self.btn_take.setVisible(_B);self.btn_take.setText(_tr('Traer destructible')if A else _tr(_B6));self.btn_take.setEnabled(self.destruct_tab.current()is not _A if A else bool(self._sel_keys))
	def _pendientes_reparar(self):
		if self.map is _A:return 0,0,0,0
		A=compactor.dead_refs(self.map)
		if self.formato==formato.BT3:return A,0,0,0
		return(A,)+tuple(destruct_build.pendientes(self.map))
	def _sync_repair(self):total=sum(self._pendientes_reparar());self.btn_fix.setVisible(bool(total)and not self.secondary_active());self.btn_fix.setText(_tr('Reparar mapa  ({0})').format(total))
	def _repair_map(self):
		if self.map is _A or self._block_edit():return
		D,A,B,C=self._pendientes_reparar()
		if not(D or A or B or C):self.status.setText(_tr('El mapa no tiene referencias rotas'));return
		if QMessageBox.question(self,_tr(_B3),_tr('El mapa arrastra {0} referencias sueltas en el octree, {1} sub-objetos de destructibles sin dueño, {2} pistas de animación incompletas y {3} esferas envolventes en cero. Son restos de altas y bajas anteriores y dejan el sistema de destrucción sin responder en el juego.\n\n¿Repararlo?').format(D,A,B,C),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		antes=self._snap([self.map_entry.index]);E,F=compactor.repair_octree(self.map)if D else(self.map.data,0)
		if A or B or C:E,A,B,C=destruct_build.reparar(bma7.parse(E))
		self.pck.set_entry(self.map_entry.index,E);self._refresh_map();self._commit(_tr('reparar el mapa'),antes);self.status.setText(_tr('Reparado: {0} referencias, {1} sub-objetos, {2} pistas y {3} esferas').format(F,A,B,C))
	def _rayos_activos(self):
		e=self._mapd_entry()
		if e is _A or self.pck is _A or self.formato==formato.BT3:return _C
		info=mapd.particles(e.data);return partpreset.tapa_barrera(self._entry_size(partpreset.ENTRADA_RAYOS),info and info[_Q])
	def _sync_barrier(self):
		B=self.doc_map()
		if B is _A:self.gl.set_barrier(_A,_A);return
		if self._rayos_activos():self.gl.set_barrier(_A,_A);self.props.set_barrier_note(_B);return
		C=_A
		for A in self._special_textures():
			if A[_P]==20 and A.get(_p,0)==0:C=A[_M]
		self.gl.set_barrier(scene.barrier_mesh(B),C);self.props.set_barrier_note(_C)
	def _light_enter(self):
		if self.map is _A:self.status.setText(_tr('Abre un mapa antes de entrar en el modo luz'));return
		if self.secondary_active():self.status.setText(_tr('Vuelve al mapa principal para usar el modo luz'));return
		self._luz_snap=[luces.copiar(A)for A in self.luces],dict(self.luz_ajustes,ambiente=list(self.luz_ajustes['ambiente']));self._luz_backup=self.scene.vertices[:,5:8].copy();self._luz_mask=self._luz_mascara();self._luz_motor=lightbake.Motor(self.scene);self.paint_tab.load_parts(self.map,self.scene);self.paint_tab.set_light_mode(_B);self.gl.set_light_mode(_B);self.gl.set_luces(self.luces);self._sync_paint();self._sync_excluidas();self._luz_recalc();self.status.setText(_tr('Modo luz · coloca luces y sal con Aplicar o Cancelar'))
	def _tira_de_triangulo(self,tri):
		B,C=self.scene,self.map
		if B is _A or C is _A:return
		for A in B.draws:
			if not A.start//3<=tri<(A.start+A.count)//3:continue
			p=C.groups[A.part.group].parts[A.part.index]if A.part.group<len(C.groups)else _A
			if p is _A:return
			local=int(B.indices[tri*3])-A.vert_start;D=0
			for(E,F)in enumerate(p.dl.strips):
				n=len(F.vertices)
				if D<=local<D+n:return A.part.group,A.part.index,E,A
				D+=n
			return
	def _on_face_flip(self,tri):
		if self.tabs.currentIndex()!=TAB_MAPA or not self.gl.normal_mode:return
		A=self._tira_de_triangulo(int(tri))
		if A is _A:return
		g,B,C,D=A;clave=g,B,C
		if clave in self.normales_pend:self.normales_pend.discard(clave)
		else:self.normales_pend.add(clave)
		p=self.map.groups[g].parts[B];base=D.start
		for(k,E)in enumerate(p.dl.strips):
			n=len(E.triangles())
			if k==C:
				for t in range(base//3,(base+n*3)//3):a=self.scene.indices[t*3+1];self.scene.indices[t*3+1]=self.scene.indices[t*3+2];self.scene.indices[t*3+2]=a
				break
			base+=n*3
		self.gl.build_normales();self.gl.update();self.status.setText(_tr('{0} tiras marcadas para voltear · suelta Tab para aplicarlas').format(len(self.normales_pend))if self.normales_pend else _tr('Sin tiras marcadas'))
	def _aplicar_volteos(self):
		if not self.normales_pend or self.map is _A:self.normales_pend.clear();return
		B=sorted(self.normales_pend);self.normales_pend.clear();QApplication.setOverrideCursor(Qt.WaitCursor)
		try:antes=self._snap([self.map_entry.index]);C,A=self._voltear(B);self.pck.set_entry(self.map_entry.index,C);self._refresh_map()
		finally:QApplication.restoreOverrideCursor()
		self._commit(_tr('voltear caras ({0} tiras)').format(A),antes);self.status.setText(_tr('{0} tiras volteadas en el mapa').format(A))
	def _fix_normales(self):
		if self.map is _A or self._block_edit():return
		if self.paint_tab.light_mode:self.status.setText(_tr('Aplica o cancela el modo luz antes de corregir'));return
		A=QProgressDialog('Analizando la orientación de la malla…','Cancelar',0,0,self);A.setWindowTitle(_tr(_Aj));A.setWindowModality(Qt.ApplicationModal);A.setMinimumDuration(0);A.show()
		def D():QApplication.processEvents();return A.wasCanceled()
		try:B,_mask=lightbake.tiras_invertidas(self.map,self.scene,D)
		finally:A.reset()
		if B is _A:self.status.setText(_tr('Análisis cancelado, el mapa no se ha tocado'));return
		if not B:self.status.setText(_tr('Las caras de este mapa ya están bien orientadas'));return
		if QMessageBox.question(self,_tr(_Aj),_tr('{0} tiras del mapa tienen las caras invertidas.\n\nSe reescribirán con el orden de vértices correcto. La forma y las texturas no cambian, y podrás deshacerlo.\n\n¿Continuar?').format(len(B)),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		QApplication.setOverrideCursor(Qt.WaitCursor)
		try:antes=self._snap([self.map_entry.index]);E,C=self._voltear(B);self.pck.set_entry(self.map_entry.index,E);self._refresh_map()
		finally:QApplication.restoreOverrideCursor()
		self._commit(_tr('corregir normales ({0} tiras)').format(C),antes);self.status.setText(_tr('{0} tiras reescritas con las caras bien orientadas').format(C))
	def _luz_mascara(self):
		m=np.ones(len(self.scene.vertices),dtype=bool)
		for A in self.scene.draws:
			if A.part.group==0 or(A.part.group,A.part.index)in self.luz_excluidas:m[A.vert_start:A.vert_start+A.vert_count]=_C
		return m
	def _sync_excluidas(self):
		self.paint_tab.set_excluded(self.luz_excluidas)
		if self.paint_tab.light_mode:self.gl.set_marked([(k,(.95,.3,.3,_I))for k in self.luz_excluidas])
	def _luz_excluir(self,claves,fuera):
		if not self.paint_tab.light_mode:return
		claves={tuple(k)for k in claves};antes=set(self.luz_excluidas)
		if fuera:self.luz_excluidas|=claves
		else:self.luz_excluidas-=claves
		if self.luz_excluidas==antes:return
		self.luces_touched=_B;self._luz_repintar()
	def _luz_preset(self,clave):
		F='original'
		if not self.paint_tab.light_mode or self.scene is _A:return
		base=luces.ajustes_de(_A)
		if self.luces or self.luz_ajustes!=base:
			r=QMessageBox.question(self,_tr('Aplicar ambiente'),_tr('Se reemplazarán las luces y los ajustes actuales por los del ambiente elegido. ¿Quieres continuar?'),QMessageBox.Yes|QMessageBox.No,QMessageBox.No)
			if r!=QMessageBox.Yes:return
		self._luz_timer.stop();self._luz_parar();C,radio=self.scene.focus_center,self.scene.focus_radius
		if radio<=_I:C,radio=self.scene.center,self.scene.radius*.4
		if clave==F:
			QApplication.setOverrideCursor(Qt.WaitCursor)
			try:A,G=lightbake.ajustar_original(self._luz_motor,self._luz_backup,lambda:_C)
			finally:QApplication.restoreOverrideCursor()
			if A is _A:self.status.setText(_tr('No se pudo analizar el mapa original'));return
			D=[]
			for(H,color,I)in G:B=luces.nueva(luces.SOL,C,radio,len(D)+1);B[_E]='Sol del original';B[_V]=list(color);B['energia']=I;B[_H]=[float(C[k]+H[k]*radio*1.4)for k in range(3)];B['mira']=[float(v)for v in C];D.append(B)
		else:
			A=luces.ajustes_de_preset(clave);D=luces.luces_de_preset(clave,C,radio)
			if A is _A:return
		for k in('sesgo','sombra_lejana'):A[k]=self.luz_ajustes.get(k,A.get(k))
		self.luces[:]=D;self.luz_ajustes.clear();self.luz_ajustes.update(A);self.luces_touched=_B;self._luz_motor.caches.clear();self._luz_motor.rebote_arr=_A;self._luz_motor._reb_clave=_A;self.gl.set_luces(self.luces);self.gl.clear_luz_selection()
		if clave==F and self.luces:
			QApplication.setOverrideCursor(Qt.WaitCursor)
			try:
				self._luz_motor.trabajar(self.luces,self.luz_ajustes,lambda _c,_t:_A,lambda:_C,4,self._luz_motor.ao_n);E=self._luz_motor.calibrar(self._luz_backup,self.luces,self.luz_ajustes)
				if E:self.luz_ajustes['exposicion']=round(E,3)
			finally:QApplication.restoreOverrideCursor()
		self.paint_tab.load_lights(self.luces,self.luz_ajustes);self.paint_tab.select_light(0 if self.luces else _A);self._luz_recalc();self.status.setText(f"Ambiente aplicado: {luces.NOMBRES_PRESET.get(clave,clave)} · {len(self.luces)} luces")
	def _luz_excluir_vaciar(self):
		if not self.luz_excluidas:return
		self.luz_excluidas=set();self.normales_pend=set();self.luces_touched=_B;self._luz_repintar()
	def _luz_repintar(self):
		if self._luz_backup is not _A:self.scene.vertices[:,5:8]=self._luz_backup
		self._luz_mask=self._luz_mascara();self._sync_excluidas();self._luz_recalc()
	def _luz_recalc(self):
		if not self.paint_tab.light_mode or self.scene is _A or self._luz_motor is _A:return
		if self._luz_worker is not _A:self._luz_worker.stop=_B
		A=self.scene;B=lightbake.a_colores(self._luz_motor.compuesto(self.luces,self.luz_ajustes));m=self._luz_mask;A.vertices[m,5:8]=B[m];self.gl.light_lit=_B;self.gl.refresh_colors();self._luz_timer.start()
	def _luz_parar(self):
		w,self._luz_worker=self._luz_worker,_A
		if w is not _A:w.stop=_B;w.wait(3000)
	def _luz_lanzar(self):
		if not self.paint_tab.light_mode or self._luz_motor is _A:return
		if self.gl._lz_mode is not _A:self._luz_timer.start();return
		self._luz_parar()
		if not self._luz_motor.pendientes(self.luces)and self._luz_motor.ao_n>=lightbake.AO_MUESTRAS and not self.luz_ajustes.get('rebote',_B):return
		w=_LuzWorker(self._luz_motor,self.luces,self.luz_ajustes,parent=self);w.resultado.connect(self._on_luz_resultado);self._luz_worker=w;w.start()
	def _on_luz_resultado(self,compuesto,texto):
		if not self.paint_tab.light_mode or self.scene is _A:return
		A=lightbake.a_colores(compuesto);m=self._luz_mask;self.scene.vertices[m,5:8]=A[m];self.gl.light_lit=_B;self.gl.refresh_colors();self.status.setText(texto)
	def _light_exit(self,aplicar):
		if not self.paint_tab.light_mode:return
		if aplicar and self.luces and self.map is not _A:
			if not self._luz_hornear():return
		if not aplicar and self._luz_snap is not _A:antes,A=self._luz_snap;self.luces[:]=antes;self.luz_ajustes.clear();self.luz_ajustes.update(A);self.paint_tab.load_lights(self.luces,self.luz_ajustes)
		elif self._luz_snap is not _A:
			antes,A=self._luz_snap
			if self.luces!=antes or self.luz_ajustes!=A:self.luces_touched=_B
		self._luz_snap=_A;self._luz_timer.stop();self._luz_parar();self._luz_motor=_A
		if self._luz_backup is not _A and self.scene is not _A:self.scene.vertices[:,5:8]=self._luz_backup
		self._luz_backup=_A;self._luz_mask=_A;self.paint_tab.set_light_mode(_C);self.gl.set_light_mode(_C);self.gl.set_marked([]);self.gl.refresh_colors();self._sync_paint();n=len(self.luces)
		if aplicar:return
		self.status.setText(_tr('Modo luz cancelado'))
	def _luz_objetivo(self):
		n=len(self.scene.vertices);m=np.ones(n,dtype=bool)
		for A in self.scene.draws:
			clave=A.part.group,A.part.index;B=clave in self.luz_excluidas or A.part.group==0 and not self.paint_tab.bake_sky()
			if B:m[A.vert_start:A.vert_start+A.vert_count]=_C
		return np.nonzero(m)[0]
	def _luz_hornear(self):
		C='cols';B=self._luz_objetivo()
		if not len(B):self.status.setText(_tr('No hay vértices que pintar con este alcance'));return _C
		self._luz_timer.stop();self._luz_parar();A=QProgressDialog('Calculando la iluminación final…','Cancelar',0,0,self);A.setWindowTitle(_tr('Horneando la iluminación'));A.setWindowModality(Qt.ApplicationModal);A.setMinimumDuration(0);D={C:_A};w=_LuzWorker(self._luz_motor,self.luces,self.luz_ajustes,lightbake.SOMBRA_FINAL,lightbake.AO_FINAL,parent=self);w.resultado.connect(lambda c,t:(A.setLabelText(t),D.__setitem__(C,c)));w.terminado.connect(lambda _c:A.reset());self._luz_worker=w;w.start();A.exec_()
		if A.wasCanceled():w.stop=_B
		w.wait(10000);self._luz_worker=_A;E=D[C]
		if E is _A:self.status.setText(_tr('Horneado cancelado, el mapa no se ha tocado'));return _C
		if self._luz_backup is not _A:self.scene.vertices[:,5:8]=self._luz_backup
		F=lightbake.hornear(E[B]);antes=self._snap([self.map_entry.index]);G=vpaint.escribir(self.scene,B,F.astype(np.float32)/255.);self.map.data=self._codec().set_vertex_colors(self.map.data,G);self.pck.set_entry(self.map_entry.index,self.map.data);self._luz_backup=self.scene.vertices[:,5:8].copy();self.paint_tab.load_palette(vpaint.paleta(self.scene));self._commit(_tr('iluminación horneada'),antes);self.status.setText(_tr('{0:,} vértices pintados con la iluminación').format(len(B)));return _B
	def _light_add(self,tipo):
		if self.scene is _A:return
		num=sum(1 for A in self.luces if A['tipo']==tipo)+1;A,radio=self.scene.focus_center,self.scene.focus_radius
		if radio<=_I:A,radio=self.scene.center,self.scene.radius*.4
		B=luces.nueva(tipo,A,radio,num);self.luces.append(B);C=len(self.luces)-1;self.gl.set_luces(self.luces);self.gl.set_luz_seleccion({C});self.paint_tab.refresh_lights(C);self._luz_recalc();self.status.setText(_tr('{0} añadida · G para moverla').format(B[_E]))
	def _light_delete(self):
		A=set(self.gl.luz_sels);actual=self.paint_tab.current_light()
		if not A and actual>=0:A={actual}
		if not A:return
		for f in sorted(A,reverse=_B):
			if 0<=f<len(self.luces):del self.luces[f]
		self.gl.clear_luz_selection();self.gl.set_luces(self.luces);self.paint_tab.refresh_lights(-1);self._luz_recalc();self.status.setText(_tr('Luz eliminada')if len(A)==1 else _tr('{0} luces eliminadas').format(len(A)))
	def _on_light_row(self,fila):self.gl.set_luz_seleccion({fila}if fila>=0 else set())
	def _on_luz_pick(self,fila):self.paint_tab.select_light(fila if fila>=0 else _A)
	def _on_luz_edited(self):self._luz_recalc()
	def _on_lights_changed(self):self._luz_recalc()
	def _sync_paint(self):
		A=self.tabs.currentIndex()==TAB_PINTURA and self.map is not _A and not self.secondary_active()
		if self.paint_tab.light_mode:self.gl.set_paint(_C);self.gl.set_fly(_C);return
		B=A and self.paint_tab.painting();self.gl.set_paint(B,self.paint_tab.radius())
		if not A:return
		self.gl.set_fly(_C);n=len(self._sel_keys)
		if B:self.paint_tab.set_info(_tr('Se pinta solo la selección')if self.paint_tab.only_selection()and n else'')
		else:self.paint_tab.set_info(_tr('{0} partes seleccionadas').format(n)if n else _tr(_Am))
	def _paint_draws(self):
		A=self.gl.visible_draws()
		if self.paint_tab.only_selection()and self._sel_keys:claves=set(self._sel_keys);A=[A for A in A if(A.part.group,A.part.index)in claves]
		return A
	def _paint_hit(self,x,y,dibujos):
		A=dibujos
		if not A or self.scene is _A or self.scene.indices is _A:return
		if self.gl._soup is _A:self.gl._soup=picking.triangle_soup(self.scene)
		op=picking.candidates(self.scene,A,self.gl.mvp(),x,y,self.gl.width(),self.gl.height(),self.gl._soup);return _A if not op else np.asarray(op[0][2],dtype=np.float32)
	def _paint_world_radius(self,punto):
		B=max(1,self.gl.height());C=float(np.linalg.norm(punto-self.gl.eye()));A=self.paint_tab.radius()/B
		if self.gl.ortho:return A*self.gl.dist
		return A*2.*math.tan(math.radians(25.))*C
	def _on_paint_stroke(self,x,y,primero):
		if self.map is _A or self.scene is _A or self._block_edit():return
		B=self._paint_draws();C=self._paint_hit(x,y,B)
		if C is _A:return
		if primero or self._paint_buf is _A:self._paint_antes=self._snap([self.map_entry.index]);self._paint_buf=bytearray(self.map.data);self._paint_n=0
		A,D=vpaint.pincel(self.scene,vpaint.mascara(self.scene,B),C,self._paint_world_radius(C),self.gl.eye(),self.paint_tab.only_facing())
		if A is _A:return
		F=vpaint.aplicar(self.scene,A,D,self.paint_tab.color,self.paint_tab.mode(),self.paint_tab.force());alfa=self.paint_tab.opacidad();E=_A if alfa is _A else vpaint.aplicar_alfa(self.scene,A,D,alfa,self.paint_tab.force());vpaint.volcar(self._paint_buf,vpaint.escribir(self.scene,A,F,E));self._paint_n+=len(A)
		if E is not _A:scene.refrescar_alpha(self.scene,B)
		self.gl.refresh_colors()
	def _on_paint_end(self):
		if self._paint_buf is _A:return
		A,antes,n=bytes(self._paint_buf),self._paint_antes,self._paint_n;self._paint_buf=_A;self._paint_antes=_A
		if not n:return
		self.map.data=A;self.pck.set_entry(self.map_entry.index,A);self._commit(_tr('pintura de vértices'),antes);self.status.setText(_tr('{0} vértices pintados').format(n))
	def _on_paint_pick(self,x,y):
		if self.scene is _A:return
		A=self._paint_draws();B=self._paint_hit(x,y,A)
		if B is _A:return
		C=vpaint.mascara(self.scene,A).nonzero()[0];pos=self.scene.vertices[C,0:3];D=int(C[int(np.argmin(np.linalg.norm(pos-B,axis=1)))]);self.paint_tab.set_color(vpaint.color_en(self.scene,D));self.status.setText(_tr('Color tomado del mapa'))
	def _on_paint_fill(self,color):
		if self.map is _A or self.scene is _A or self._block_edit():return
		if not self._sel_keys:self.status.setText(_tr('Selecciona antes las partes que quieres rellenar'));return
		A=vpaint.vertices_de(self.scene,self._sel_keys)
		if not len(A):return
		antes=self._snap([self.map_entry.index]);B=np.ones(len(A),dtype=np.float32);C=vpaint.aplicar(self.scene,A,B,color,'mezclar',_I);alfa=self.paint_tab.opacidad();D=vpaint.escribir(self.scene,A,C,alfa);self.map.data=self._codec().set_vertex_colors(self.map.data,D);self.pck.set_entry(self.map_entry.index,self.map.data)
		if alfa is not _A:scene.refrescar_alpha(self.scene,[self.scene.by_part[k]for k in self._sel_keys if k in self.scene.by_part])
		self.gl.refresh_colors();self._commit(_tr('relleno de color'),antes);self.status.setText(_tr('{0} vértices rellenados').format(len(A)))
	def save(self):
		if self.pck is _A or self._modo_aislado():return
		self._write(self.path)
	def save_as(self):
		A='guardar'
		if self.pck is _A or self._modo_aislado():return
		B=self.path or rutas.inicial(A,os.path.basename(self.path or''));path,C=QFileDialog.getSaveFileName(self,_tr('Guardar mapa'),B,_tr(_B8))
		if path:rutas.recordar(A,path);self.path=path;self._write(path)
	def _aviso_tamano(self,size):
		base=getattr(self,_BN,0);A=''
		if base:A=_tr('\n\n{0:+.0f} % respecto al archivo original ({1:,} bytes).').format(1e2*size/base-1e2,base)
		limite=formato.LIMITE.get(self.formato,0)
		if limite:A+=_tr('\n{0:.0f} % del límite.').format(1e2*size/limite)
		return A
	def _write_bt3(self,path):
		self._purge_textures_bt3();B=compactor3.compact(self.map);D=bma3.parse(B);C=compactor3.verify(self.map,D)
		if C:marca.error(self,_tr(_A9),_tr('La reconstrucción no superó la verificación: {0}').format(', '.join(C)));self.status.setText(_tr(_An));return
		self.pck.set_entry(self.map_entry.index,B)
		for A in getattr(self.cman_tab,'cameras',[]):
			if not A.dirty:continue
			A.signature=cman.SIGNATURE;self.pck.set_entry(A.entry,cman.build(A));A.dirty=_C
		try:size=self.pck.save(path)
		except Exception as exc:marca.error(self,_tr(_A9),_tr(_BO).format(exc));self.status.setText(_tr(_An));return
		E=self._guardar_sesion(path);self.dirty=_C;self._update_title();self.status.setText(_tr('Guardado en {0} · {1:,} bytes').format(os.path.basename(path),size));marca.info(self,_tr(_BP),_tr(_BQ).format(os.path.basename(path),size,E)+self._aviso_tamano(size))
	def _write(self,path):
		if self.formato==formato.BT3:self._write_bt3(path);return
		B=self._purge_textures();C=self._compact()
		if self.zones_tab.entry>=0:
			D=self.zones_tab.result()
			if D is not _A:self.pck.set_entry(self.zones_tab.entry,D)
		for A in getattr(self.cman_tab,'cameras',[]):
			if not A.dirty:continue
			A.signature=cman.SIGNATURE;self.pck.set_entry(A.entry,cman.build(A));A.dirty=_C
		try:size=self.pck.save(path)
		except Exception as exc:marca.error(self,_tr(_A9),_tr(_BO).format(exc));self.status.setText(_tr(_An));return
		E=self._guardar_sesion(path);self.dirty=_C;self._update_title();extra=''
		if B:extra+=f" · {B} texturas sin usar eliminadas"
		if C:extra+=f" · {C/1024:.0f} KB recuperados al compactar"
		self.status.setText(f"Guardado en {os.path.basename(path)} · {size:,} bytes{extra}");marca.info(self,_tr(_BP),_tr(_BQ).format(os.path.basename(path),size,E)+self._aviso_tamano(size))
	def _on_tab(self,index):
		if self.paint_tab.light_mode and index!=TAB_PINTURA:self.status.setText(_tr('Aplica o cancela el modo luz antes de salir'));self.tabs.blockSignals(_B);self.tabs.setCurrentIndex(TAB_PINTURA);self.tabs.blockSignals(_C);return
		if self.coll_tab.edit_mode and index!=TAB_COL:self.status.setText(_tr('Aplica o cancela el modo edición antes de salir'));self.tabs.blockSignals(_B);self.tabs.setCurrentIndex(TAB_COL);self.tabs.blockSignals(_C);return
		self.btn_cred.setChecked(index==TAB_CRED);self.gl.force_particles=index in SOLO_VISTA;self._sfx_vista()
		if index not in(TAB_MAPA,TAB_DEST)and self.secondary_active():self.doc_bar.setCurrentIndex(0)
		destino={TAB_TEX:self.textures_tab,TAB_UV:self.uv_tab,TAB_COL:self.coll_tab,TAB_CAM:self.cman_tab,TAB_DEST:self.destruct_tab,TAB_PINTURA:self.paint_tab,TAB_PART:self.part_tab,TAB_SFX:self.sfx_tab,TAB_PORT:self.port_tab,TAB_NUBES:self.clouds_tab,TAB_AGUA:self.agua_tab,TAB_OBJ:self.objetos_tab};self._switch_view(index if index in VISTA_PROPIA else TAB_MAPA)
		if index!=TAB_PINTURA:self.gl.set_mesh_overlay(_C)
		if index in destino:destino[index].take_view(self.gl)
		else:self.view_home.insertWidget(self.view_home.indexOf(self.prim_bar),self.gl)
		if index!=TAB_MAPA:self.prim_bar.setVisible(_C);self.prim_bar.modo_vertices(_C);self._vx=_A
		if index==TAB_DEST:self.destruct_tab.take_docbar(self.docbar_host)
		else:self.view_home.insertWidget(0,self.docbar_host)
		if index!=TAB_CAM:self._set_camera_view(_C)
		if index==TAB_COL:self._refresh_brushes()
		elif index==TAB_CAM:self._refresh_cameras()
		else:self.gl.set_brush_lines(_A,_A);self._sync_collision_overlay()
		if index==TAB_DEST:self._sync_destruct_layers();self._sync_destruct();self.destruct_tab.set_selection(len(self._sel_keys)or len(self.gl.obj_sels))
		else:self._clear_destruct()
		self._sync_take()
		if index==TAB_COL:self._on_destruct_target()
		self.gl.show_selection=index==TAB_PORT or index not in SOLO_VISTA and index not in(TAB_AGUA,TAB_TEX,TAB_OBJ);self.gl.solo_vista=index in(TAB_AGUA,TAB_TEX,TAB_OBJ)or index in SOLO_VISTA;self.gl.seleccion_simple=_C
		if index==TAB_TEX and self.textures_tab.en_animadas():self.gl.solo_vista=_C;self.gl.seleccion_simple=_B
		self.gl.agua_pick=index==TAB_AGUA;self.gl.set_objeto_mode(index==TAB_OBJ)
		if index==TAB_OBJ:A=self.objetos_tab.lista.currentRow();self.gl.set_objetos_selection([A]if A>=0 else[])
		self.gl.objeto_pick=index==TAB_DEST
		if index!=TAB_DEST and not self.gl.objeto_mode and self.gl.obj_sels:self.gl.set_objetos_selection([])
		self.gl.geiser_pick=index==TAB_PART and self.part_tab._pagina()==_AS
		if index==TAB_PORT:self._port_resaltar(self.port_tab.destructibles_elegidos())
		if index==TAB_AGUA:self._set_selection([])
		else:self.gl.set_agua_selection([]);self.agua_tab.seleccionar([])
		self.outliner.setEnabled(index not in(TAB_AGUA,TAB_OBJ));self.gl.dest_pick=index==TAB_DEST;self.gl.edit_mode=index==TAB_COL and self.coll_tab.edit_mode or index==TAB_MAPA and self._vx is not _A
		if self.gl.edit_mode:self.gl.set_fly(_C)
		self._sync_paint();self._sync_collision_overlay();self.gl.update()
	def _load_destructibles(self,mp,sc,mantener=_C):e=self._mapd_entry();A=destructibles.collect(mp,e.data if e is not _A else _A,sc);self.destructibles=A;B=self.destruct_tab.list.currentRow()if mantener else _A;frag=self.destruct_tab.frags.currentRow()if mantener else _A;sc.trigger_lines=scene.trigger_lines([A.trigger for A in A if A.trigger]);self.gl.reload_lines();self.destruct_tab.load(A,sc,B,frag);self.destruct_tab.set_warnings(destructibles.check(mp));self.port_tab.set_destructibles([{_q:A.index,_A5:sum(len(A.keys)for A in A.states)}for A in A]);self.coll_tab.set_destructibles(A);self.tabs.setTabVisible(TAB_DEST,mp is not _A)
	def _on_destruct_edit(self,tipo,datos):
		H='submalla';G='disparador';B=tipo;A=datos
		if self.map is _A or self._block_edit():return
		D=A[_AA];E=self._mapd_entry();indices=[self.map_entry.index]
		if B==G and E is not _A:indices=[E.index]
		antes=self._snap(indices)
		try:
			if B==_AT:I=self.map.ex[D.index];C=destructibles.set_duration(self.map.data,I.offset,A[_AB]);etiqueta=f"duración del destructible {D.index}"
			elif B=='fragmento':f=A['frag'];claves=[(A[_H],k.time)for k in f.rel.keys];C=destructibles.set_track(self.map.data,f.rel,claves,A[_AT]);etiqueta=f"pista REL {f.track}"
			elif B==H:F=A[H];J=self.map.sp2[F.zone];C=destructibles.set_submesh(self.map.data,J,F.index,A[_AU],F.ex);etiqueta=f"colisión de la zona {F.zone}"
			elif B==G and E is not _A:C=destructibles.set_trigger(E.data,D.trigger[_R],A[_H],A[_AV]);self.pck.set_entry(E.index,C);self._show_ambient();self._load_destructibles(self.map,self.scene,mantener=_B);self._commit(_tr('disparador del destructible {0}').format(D.index),antes);self._sync_destruct();return
			elif B in('anadir',_Ao):self._assign_state(B,A);return
			elif B==_Ap:self._move_state(A);return
			elif B=='colision':self._destruct_collision(A);return
			elif B=='crear':self._create_destruct(A[_AA],A[_AB]);return
			elif B=='borrar':self._delete_destruct(D);return
			else:return
		except Exception as exc:self.status.setText(str(exc));return
		self.pck.set_entry(self.map_entry.index,C);self.map=self._codec().parse(C);self.map_entry=self.pck.entries[self.map_entry.index];self._load_destructibles(self.map,self.scene,mantener=_B);self._commit(_tr('editar {0}').format(etiqueta),antes);self._sync_destruct()
	def _clear_destruct(self):self._ocultar_objetos([]);self.destruct_tab.clock.pause();self._restore_layers();self.gl.set_marked([]);self.gl.set_part_offsets({});self.gl.set_focus_keys(_A)
	def _sync_destruct(self):
		L='volumen'
		if self.tabs.currentIndex()!=TAB_DEST or self.doc_map()is _A:return
		if self._roto_activo:return
		tab=self.destruct_tab;actual=tab.current();A=tab.playback();self._ocultar_objetos([actual.index]if A is not _A and actual is not _A else[]);tab.sync_phase();self._sync_take();D=tab.hover_zone();B=[]
		if D and actual is not _A:B=self._marcas_zona(actual,D)
		elif A is _A:
			G={k for s in actual.states if s.role==L for k in s.keys}if actual is not _A else set();M={k for A in getattr(self,_U,[])for s in A.states if s.role==L for k in s.keys}
			for k in sorted(M-G):B.append((k,COLOR_OTROS))
			for k in sorted(G):B.append((k,COLOR_ACTUAL))
		E={}
		for N in getattr(self,_U,[]):
			for f in N.fragments:
				F=scene.conv(*f.pos)
				for k in f.keys:E[k]=F
		H=set()
		if A is not _A and actual is not _A:
			for f in actual.fragments:
				if A['fisica']:
					pos,visible=destructibles.simulate(actual,f,A['t'],A['span'])
					if not visible:H|=set(f.keys)
				else:pos=destructibles.sample(f.rel,A['t'])if f.rel is not _A else f.pos
				F=scene.conv(*pos)
				for k in f.keys:E[k]=F
		I=_A
		if actual is not _A:
			J=self.doc_scene();base=set(actual.keys)if tab.chk_solo.isChecked()else set(J.by_part if J is not _A else())
			if A is not _A:claves=A['claves']
			else:K=tab.current_state();claves=set(K.keys)if K is not _A else set()
			C={k for s in actual.states for k in s.keys}-claves
			if A is not _A and not A[_BR]:C|=set(actual.fragment_keys)
			C|=H
			if D:C-={k for(k,A)in B}
			if tab.chk_solo.isChecked()or C:I=base-C
		self.gl.set_marked(B);self.gl.set_part_offsets(E);self.gl.set_focus_keys(I)
	def _marcas_zona(self,_d,zona):color={_BR:COLOR_FRAG,'despues':COLOR_DESPUES}.get(zona,COLOR_ANTES);return[(k,color)for k in self.destruct_tab.claves_zona(zona)]
	def _on_hover_destruct(self,_zona):
		if self.tabs.currentIndex()!=TAB_DEST:return
		self._sync_destruct();self._sync_collision_overlay()
	def _on_bake_destruct(self,ex_i,flag,detail,paredes):
		H=flag;B=ex_i
		if self.map is _A or not 0<=B<len(self.map.ex):return
		O=self.coll_tab.triangles_by_surface()
		if not O:marca.aviso(self,_tr(_BS),_tr(_BT));return
		C,A,planes,flags=[],[],[],[]
		for(P,Q)in O.items():tris=[tuple(_to_game(v)for v in t)for t in Q];I,D=collision.weld(tris);D,F=collision.filter_faces(I,D,_A,orient=_C);D,F=collision.simplify(I,D,F,detail,orient=_C);R=len(C);C.extend(I);A.extend(tuple(i+R for i in f)for f in D);planes.extend(F);flags.extend(collision.flag_for(P,A,paredes)for A in F)
		if not A:marca.aviso(self,_tr(_AW),_tr(_BU));return
		E=next((x for x in self.destructibles if x.index==B),_A)
		if E is _A:return
		J=[C[i]for f in A for i in f]
		if E.state_keys:
			for(g,i)in E.state_keys:S=self.map.groups[g].parts[i];J.extend((v.x,v.y,v.z)for A in S.dl.strips for v in A.vertices)
		T=tuple(min(p[k]for p in J)for k in range(3));U=tuple(max(p[k]for p in J)for k in range(3));V=collision.zones_for_box(self.map,T,U);K=_tr('en pie')if H==0 else _tr('roto');aviso=''
		if H==0 and E.trigger is not _A:
			W,L,X=E.trigger[_H];L=-L;m=12.;M=tuple(min(C[i][k]for f in A for i in f)for k in range(3));N=tuple(max(C[i][k]for f in A for i in f)for k in range(3))
			if not(M[0]-m<=W<=N[0]+m and M[1]-m<=L<=N[1]+m and M[2]-m<=X<=N[2]+m):aviso='\n\nAVISO: la colisión no cubre el disparador (la esfera magenta). Sin eso el objeto podría no romperse al golpearlo.'
		if QMessageBox.question(self,_tr('Aplicar colisión del destructible'),_tr('Se escribirá la colisión del destructible {0} en estado {1} ({2} caras).\nReemplaza la que tuviera para ese estado.{3}\n¿Continuar?').format(B,K,len(A),aviso),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		antes=self._snap([self.map_entry.index]);G=self.map.data
		for Y in V:Z=self._codec().parse(G,_C);G=self._colisor().write_submesh(G,Z.sp2[Y],B,H,C,A,planes,flags)
		self.pck.set_entry(self.map_entry.index,G);self._refresh_map();self._load_destructibles(self.map,self.scene,mantener=_B);self._on_destruct_target();self._commit(_tr('colisión del destructible {0} ({1})').format(B,K),antes);self.status.setText(_tr('Colisión del destructible {0} ({1}) aplicada: {2} caras').format(B,K,len(A)))
		if self.coll_tab.edit_mode:self.coll_tab.clear_brushes();self.coll_tab.edit_mode=_C;self.coll_tab._sync_mode();self._sync_collision_overlay();self.gl.set_marked(self._marcas_destruct());self.gl.update()
	def _submeshes_of(self,ex_i,flag):
		B=[]
		if self.map is _A:return B
		for z in self.map.sp2:
			for A in z.submeshes:
				if A.ex_ref==ex_i and A.flag==flag and A.mesh:B.append((z,A))
		return B
	def _on_destruct_target(self):
		if self.map is _A or self.scene is _A:return
		A,C=self.coll_tab.destruct_target()
		if A is _A or self.coll_tab.target!=1:
			self.coll_tab.set_submesh_state(_C,'')
			if self.tabs.currentIndex()==TAB_COL:self.gl.set_marked([])
			return
		H=_tr('en pie')if C==0 else _tr('roto');piezas=self._submeshes_of(A,C);self.coll_tab.set_submesh_state(bool(piezas),_tr('Destructible {0} · {1}').format(A,H));D=next((x for x in self.destructibles if x.index==A),_A);E=[]
		if D is not _A:
			for k in D.state_keys:E.append((k,(.2,.85,.95,_I)))
		self.gl.set_marked(E);B=[]
		for(z,F)in piezas:
			for f in F.mesh.faces:
				G=[scene.conv(*F.mesh.vertices[i])for i in f.idx]
				for(a,b)in((0,1),(1,2),(2,0)):B.append(G[a]);B.append(G[b])
		self.scene.dsub_lines=np.asarray(B,dtype=np.float32)if B else _A;self.gl.reload_lines();self._sync_collision_overlay();self.gl.update()
	def _on_coll_mode_entered(self):
		if self.coll_tab.target!=1:return
		self.gl.set_marked([]);self._sync_collision_overlay();self.gl.update()
		if self.coll_tab.brushes:return
		A,B=self.coll_tab.destruct_target()
		if A is not _A and self._submeshes_of(A,B):self._on_load_destruct_sub(A,B)
	def _marcas_destruct(self):
		B,C=self.coll_tab.destruct_target();A=next((x for x in self.destructibles if x.index==B),_A)
		if A is _A:return[]
		return[(k,(.2,.85,.95,_I))for k in A.state_keys]
	def _on_load_destruct_sub(self,ex_i,flag):
		piezas=self._submeshes_of(ex_i,flag)
		if not piezas:self.status.setText(_tr('Este destructible no tiene colisión en ese estado'));return
		if not self.coll_tab.edit_mode:self.coll_tab.toggle_mode()
		self.coll_tab.clear_brushes();tris=[]
		for(z,A)in piezas:tris.extend(tuple(scene.conv(*A.mesh.vertices[i])for i in f.idx)for f in A.mesh.faces)
		if tris:self.coll_tab.add_mesh(_tr('Colisión actual'),tris,numbered=_C)
		self.status.setText(_tr('{0} caras cargadas al editor').format(len(tris)))
	def _on_clear_destruct_sub(self,ex_i,flag):
		A=ex_i
		if self.map is _A:return
		B,n=self._colisor().remove_submeshes(self.map.data,self.map,A,flag)
		if not n:self.status.setText(_tr('Ese destructible no tiene colisión en ese estado'));return
		antes=self._snap([self.map_entry.index]);self.pck.set_entry(self.map_entry.index,B);self._refresh_map();self._load_destructibles(self.map,self.scene,mantener=_B);self._on_destruct_target();self._commit(_tr('quitar la colisión del destructible {0}').format(A),antes);self.status.setText(_tr('{0} colisiones del destructible {1} eliminadas').format(n,A))
	def _nodo_escenario(self,grupo):
		C=grupo
		if self.formato==formato.BT3:return destruct3.nodo_escenario(C)
		A={}
		for B in self.map.sp1:
			if B.index in(7,8):continue
			for D in B.subs:
				for r in D.refs:
					p=self.map.part_by_offset(r)
					if p is not _A and p.group==C:A[B.index]=A.get(B.index,0)+1
		if A:return max(A,key=A.get)
		return builder.node_for(self.map,C)
	def _assign_state(self,tipo,datos):
		A=datos;C=A[_AA]
		if tipo==_Ao:clave=A['clave'];D=self._nodo_escenario(clave[0]);claves,B=[clave],_A;etiqueta=f"sacar la parte {clave[0]:02d}/{clave[1]} del destructible"
		else:
			E=C.states[A[_AB]]if 0<=A[_AB]<len(C.states)else _A;claves=[k for k in self._sel_keys if k in self.scene.by_part]
			if E is _A or not claves:self.status.setText(_tr(_BV));return
			D,B=E.node,E.index;etiqueta=f"añadir {len(claves)} partes al destructible {C.index}"
		try:
			if self.formato==formato.BT3:F,n=destruct3.set_membership(self.map,claves,_A if B is _A else D,B)
			else:F,n=builder.assign_sub(self.map,claves,D,B)
		except Exception as exc:self.status.setText(str(exc));return
		self._rebuild_map(F,etiqueta);self._load_destructibles(self.map,self.scene,mantener=_B);self._sync_destruct();self.status.setText(_tr('{0} · {1} partes').format(etiqueta,n))
	def _move_state(self,datos):
		D='origen';A=datos;B=A[_AA];origen=B.states[A[D]]if 0<=A[D]<len(B.states)else _A
		if origen is _A or not origen.keys:self.status.setText(_tr('Esa malla no tiene partes'));return
		destino=next((s for s in B.states if s.role==A['papel']and s is not origen),_A)
		if destino is _A:self.status.setText(_tr('Este destructible no tiene una malla de destino: crea antes una con partes'));return
		try:
			if self.formato==formato.BT3:C,n=destruct3.set_membership(self.map,list(origen.keys),destino.node,destino.index)
			else:C,n=builder.assign_sub(self.map,list(origen.keys),destino.node,destino.index)
		except Exception as exc:self.status.setText(str(exc));return
		etiqueta=_tr('mover {0} partes del destructible {1}').format(n,B.index);self._rebuild_map(C,etiqueta);self._load_destructibles(self.map,self.scene,mantener=_B);self._sync_destruct();self.status.setText(etiqueta)
	def _destruct_collision(self,datos):
		A=datos;B=A[_AA];C=int(A[_AU])
		if A['accion']==_Ao:self._on_clear_destruct_sub(B.index,C);return
		self.coll_tab.apuntar_destructible(B.index,C);self.tabs.setCurrentIndex(TAB_COL);self._on_load_destruct_sub(B.index,C)
	def _export_destruct(self):
		A=self.destruct_tab.current()
		if A is _A or self.doc_map()is _A:return
		base=os.path.splitext(os.path.basename(self.path or _AC))[0];B,C=QFileDialog.getSaveFileName(self,'Exportar destructible',rutas.inicial(_AC,f"{base}_{A.index}{mdest.EXT}"),_tr(_BW).format(mdest.EXT))
		if not B:return
		rutas.recordar(_AC,B)
		try:mdest.save(B,self.doc_map(),A,f"{base}_{A.index}",self._doc_formato())
		except Exception as exc:marca.error(self,_tr(_AQ),str(exc));return
		self.status.setText(_tr('Destructible {0} exportado a {1}').format(A.index,os.path.basename(B)))
	def _import_destruct(self):
		if self.map is _A or self._block_edit():return
		A,C=QFileDialog.getOpenFileName(self,'Importar destructible',rutas.inicial(_AC),_tr(_BW).format(mdest.EXT))
		if not A:return
		rutas.recordar(_AC,A)
		try:B=mdest.load(A)
		except Exception as exc:marca.error(self,_tr(_h),str(exc));return
		self._merge_destruct(B,os.path.basename(A))
	def _merge_destruct(self,paquete,origen):
		B=paquete;e=self._mapd_entry();antes=self._snap([self.map_entry.index]+([e.index]if e is not _A else[]));A=self._progreso('Importando destructible')
		try:
			A.setValue(10);QApplication.processEvents()
			if B.get(_g,formato.TTT)!=self.formato:raise ValueError(_tr('ese paquete es de un destructible de {0} y este mapa es de {1}').format(B.get(_g,formato.TTT),self.formato))
			bt3=self.formato==formato.BT3
			if bt3:E,tex,C=mdest3.merge_textures(self.map,B.get(_Aq,[]));actual=bma3.parse(E)
			else:actual,tex,C=self._merge_textures(B)
			A.setValue(30);QApplication.processEvents();F=mdest3 if bt3 else destruct_build;G,D=F.import_package(actual,B,e.data if e is not _A else _A,tex,aviso=lambda v:self._avance(A,30+int(v*55)))
		except Exception as exc:A.close();marca.error(self,_tr(_h),str(exc));return
		self.pck.set_entry(self.map_entry.index,G)
		if D is not _A and e is not _A:self.pck.set_entry(e.index,D)
		self._geo_state={};self._avance(A,90);self.doc_bar.setCurrentIndex(0);self._refresh_map();self._show_ambient();self._load_destructibles(self.map,self.scene);self._commit(_tr('importar destructible de {0}').format(origen),antes);self.tabs.setCurrentIndex(TAB_DEST);self.destruct_tab.list.setCurrentRow(len(self.destructibles)-1);self._sync_destruct();self._avance(A,100);A.close();extra=f" · {C} texturas añadidas"if C else'';self.status.setText(f"Destructible importado: {mdest.resumen(B)}{extra}")
	def _progreso(self,titulo):B=titulo;A=QProgressDialog(B,'',0,100,self);A.setWindowTitle(B);A.setCancelButton(_A);A.setWindowModality(Qt.ApplicationModal);A.setMinimumDuration(0);A.setAutoClose(_C);A.setValue(0);QApplication.processEvents();return A
	def _avance(self,barra,valor):A=barra;A.setValue(max(A.value(),min(100,int(valor))));QApplication.processEvents()
	def _merge_textures(self,paquete):
		E='clut_bytes';D='pix_bytes';B=self.map.data;actual=self.map;mapa={};C=0
		for(i,t)in enumerate(paquete.get(_Aq,[])):
			A=builder.same_texture(actual,t,t[D],t[E])
			if A is _A:B,A=builder.add_texture(actual,t,t[D],t[E]);actual=bma7.parse(B);C+=1
			mapa[i]=A
		return actual,mapa,C
	def _delete_destruct(self,d):
		if d is _A or self.map is _A or self._block_edit():return
		if QMessageBox.question(self,_tr('Eliminar destructible'),_tr('Se elimina el destructible {0}: desaparecen la versión rota, los {1} trozos, su colisión y el disparador.\nEl objeto seguirá visible en el mapa, pero ya no se romperá.\n\n¿Continuar?').format(d.index,len(d.fragments)),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		e=self._mapd_entry();antes=self._snap([self.map_entry.index]+([e.index]if e is not _A else[]))
		try:
			if self.formato==formato.BT3:B,A=destruct3.remove(self.map,d.index,e.data if e is not _A else _A)
			else:B,A=destruct_build.remove(self.map,d.index,e.data if e is not _A else _A)
		except Exception as exc:marca.error(self,_tr(_A8),str(exc));return
		self.pck.set_entry(self.map_entry.index,B)
		if A is not _A and e is not _A:self.pck.set_entry(e.index,A)
		self._geo_state={};self._refresh_map();self._show_ambient();self._load_destructibles(self.map,self.scene);self._commit(_tr('eliminar el destructible {0}').format(d.index),antes);self._sync_destruct();self.status.setText(_tr('Destructible {0} eliminado').format(d.index))
	def _delete_all_destruct(self):
		if self.map is _A or self._block_edit():return
		total=len(getattr(self,_U,_A)or[])
		if not total:return
		if QMessageBox.question(self,_tr('Eliminar todos los destructibles'),_tr('Se eliminarán los {0} destructibles del mapa. Los objetos seguirán visibles pero ya no se romperán.\n\n¿Continuar?').format(total),QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes:return
		e=self._mapd_entry();antes=self._snap([self.map_entry.index]+([e.index]if e is not _A else[]));QApplication.setOverrideCursor(Qt.WaitCursor)
		try:
			while self.destructibles:
				C=self.destructibles[0];A=self._mapd_entry()
				if self.formato==formato.BT3:D,B=destruct3.remove(self.map,C.index,A.data if A is not _A else _A)
				else:D,B=destruct_build.remove(self.map,C.index,A.data if A is not _A else _A)
				self.pck.set_entry(self.map_entry.index,D)
				if B is not _A and A is not _A:self.pck.set_entry(A.index,B)
				self._refresh_map();self._load_destructibles(self.map,self.scene)
		except Exception as exc:
			QApplication.restoreOverrideCursor();marca.error(self,_tr(_A8),str(exc))
			for(E,crudo)in antes.items():self.pck.set_entry(E,crudo)
			self._refresh_map();self._load_destructibles(self.map,self.scene);self._sync_destruct();return
		QApplication.restoreOverrideCursor();self._geo_state={};self._refresh_map();self._show_ambient();self._load_destructibles(self.map,self.scene);self._commit(_tr('eliminar todos los destructibles'),antes);self._sync_destruct();self.status.setText(_tr('{0} destructibles eliminados').format(total))
	def _create_destruct_objeto(self,trozos=4):
		D=self._objetos_epck();E=self._instancias_objetos();B=sorted(self.gl.obj_sels);inst=E[B[0]]if B and B[0]<len(E)else _A
		if inst is _A or not 0<=inst[_F]<len(D):return
		e=self._mapd_entry()
		if e is _A:return
		antes=self._snap([self.map_entry.index,e.index]);obj=D[inst[_F]]
		try:
			A,mapa_tex,G=mpart3.merge_textures(self.map,epck3.texturas_crudas(obj));m=self._codec().parse(A);F=epck3.entradas_mapa(obj,mapa_tex,inst[_H],inst[_e])
			if not F:raise ValueError(_tr('el objeto no tiene malla'))
			A,claves=mpart3.add_parts(m,F,GRUPO_OBJ_DESTRUCT);m=self._codec().parse(A);A,C=destruct3.create(m,_A,claves,e.data,trozos=trozos)
		except Exception as exc:marca.error(self,_tr(_Ar),str(exc));return
		m=self._codec().parse(A);C=self._unir_ficha(C,inst,len(m.ex)-1);self.pck.set_entry(self.map_entry.index,A);self.pck.set_entry(e.index,C);self._geo_state={};self._refresh_map();self._show_ambient();self._load_destructibles(self.map,self.scene);self._set_selection([],push=_C);self.gl.set_objetos_selection([]);self.destruct_tab.list.setCurrentRow(len(self.destructibles)-1);self._commit(_tr('crear un destructible con un objeto animado'),antes);self._sync_objetos();self._sync_destruct();self.status.setText(_tr('Destructible {0} creado con el objeto animado').format(len(m.ex)-1))
	def _unir_ficha(self,md,inst,ex):
		A=md;E=mapd.objects(A);B=next((A for A in E if A['ex']==ex and A.get(_F,-1)<1),_A)
		if B is _A:return A
		C=bytearray(A);struct.pack_into('<2i',C,B[_R],1,292);struct.pack_into(_x,C,B[_R]+8,int(inst[_F])+1);struct.pack_into('<3f',C,B[_R]+32,float(inst[_H][0]),-float(inst[_H][1]),float(inst[_H][2]));struct.pack_into('<f',C,B[_R]+44,_I);struct.pack_into('<f',C,B[_R]+52,float(inst[_e]));A=bytes(C);D=next((A for A in mapd.objects(A)if A[_q]==inst[_k]),_A);return mapd.remove_object(A,D[_q])if D else A
	def _create_destruct(self,plantilla,trozos=4):
		A=plantilla;claves=[k for k in self._sel_keys if k in self.scene.by_part]
		if not claves and self.formato==formato.BT3 and self.gl.obj_sels:self._create_destruct_objeto(trozos);return
		if not claves:self.status.setText(_tr(_BV));return
		D={k for A in getattr(self,_U,[])for k in A.keys};E=[k for k in claves if k in D]
		if E:marca.aviso(self,_tr('Partes ya usadas'),_tr('Algunas partes ya pertenecen a otro destructible. Quítalas antes de continuar.'));return
		e=self._mapd_entry();antes=self._snap([self.map_entry.index]+([e.index]if e is not _A else[]));F=list(self._sel_keys)
		try:
			if self.formato==formato.BT3:C,B=destruct3.create(self.map,A.index if A is not _A else _A,claves,e.data if e is not _A else _A,trozos=trozos)
			else:C,B=destruct_build.create(self.map,A.index if A is not _A else _A,claves,e.data if e is not _A else _A,trozos=trozos)
		except Exception as exc:marca.error(self,_tr(_Ar),str(exc));return
		self.pck.set_entry(self.map_entry.index,C)
		if B is not _A and e is not _A:self.pck.set_entry(e.index,B)
		self._geo_state={};self._refresh_map();self._show_ambient();self._load_destructibles(self.map,self.scene);self._set_selection([],push=_C);self.destruct_tab.list.setCurrentRow(len(self.destructibles)-1);self._commit(_tr('crear un destructible con {0} partes').format(len(claves)),antes,F);self._sync_destruct();self.status.setText(_tr('Destructible {0} creado con {1} partes').format(len(self.map.ex)-1,len(claves)))
	def _lista_destruct_doc(self):
		A='destruct'
		if not self.secondary_active():return getattr(self,_U,[])
		if self.sec.get(A)is _A:self.sec[A]=destructibles.collect(self.sec[_A6],_A,self.sec[_AO])
		return self.sec[A]
	def _claves_rotas(self):
		B=self.doc_scene()
		if B is _A:return
		A=set()
		for C in self._lista_destruct_doc():
			for s in C.states:
				if s.role!=_N:A|=set(s.keys)
			for f in C.fragments:A|=set(f.keys)
		if not A:return
		return set(B.by_part)-A
	def _objetos_de_destructible(self,indices):A=set(indices or());return{k for(k,i)in enumerate(self._instancias_objetos())if i.get('ex',-1)in A}
	def _ocultar_objetos(self,indices):self.gl.set_objetos_ocultos(self._objetos_de_destructible(indices))
	def _preview_roto(self,on):
		if on and self.destruct_tab.playing():self.status.setText(_tr('Para ver todo roto, detén antes la reproducción'));return
		if on==bool(self._roto_activo):return
		if on:
			claves=self._claves_rotas()
			if claves is _A:return
			self._roto_previo=self.gl.focus_keys;self._roto_activo=_B;self._ocultar_objetos([A.index for A in getattr(self,_U,[])]);self.gl.set_marked([]);self.gl.show_selection=_C;self.gl.set_focus_keys(claves);self.status.setText(_tr('Vista con todo destruido · suelta el tabulador para volver'))
		else:self._roto_activo=_C;self._roto_previo=_A;self.gl.show_selection=_B;self._ocultar_objetos([]);self._sync_destruct()
		self.gl.update()
	def _sync_destruct_layers(self):
		tab=self.destruct_tab
		if self._capas_previas is _A:self._capas_previas=self.gl.show_collision,self.gl.show_limits,self.gl.show_grid
		self.gl.show_collision=tab.chk_coll.isChecked();self.gl.show_limits=tab.chk_lim.isChecked();self.gl.show_grid=tab.chk_grid.isChecked();self.gl.show_triggers=tab.chk_trg.isChecked();self._coll_saved=_A;self.gl.update()
	def _restore_layers(self):
		if self._capas_previas is _A:return
		self.gl.show_collision,self.gl.show_limits,self.gl.show_grid=self._capas_previas;self._capas_previas=_A;self.gl.show_triggers=_C;self.props.sync_options(self.gl);self.gl.update()
	def _focus_destruct(self):
		A=self.destruct_tab.current()
		if A is _A or self.scene is _A:return
		claves=[k for k in A.state_keys if k in self.scene.by_part]
		if not claves:claves=[k for k in A.keys if k in self.scene.by_part]
		if not claves:return
		B=list(self._sel_keys);self.gl.select_keys(claves);self.gl.focus_selected();self.gl.select_keys(B)
	def _select_destruct(self,claves):self.tabs.setCurrentIndex(TAB_MAPA);self._set_selection([k for k in claves if k in self.scene.by_part])
	def _on_mode_cancelled(self):self._refresh_brushes();self._sync_collision_overlay();self.status.setText(_tr('Modo edición cancelado: nada se aplicó'))
	def _on_xray(self,on):self.gl.brush_xray=on;self.gl.update()
	CLAVES_CAPAS=_T,_a,_b,'show_selection'
	def _sync_collision_overlay(self):
		A=self.tabs.currentIndex();D=A==TAB_COL and self.coll_tab.edit_mode;C=A==TAB_COL and self.coll_tab.target==1;self.gl.show_dsub=C and not self.coll_tab.edit_mode;self.gl.show_triggers=C or A==TAB_DEST and self.destruct_tab.chk_trg.isChecked()and not self.destruct_tab.hover_zone();B={}
		if A==TAB_TEX:B={k:_C for k in self.CLAVES_CAPAS}
		elif A==TAB_UV:B={_T:_C,_a:_C,_b:_C}
		elif C or D:B={_T:_C}
		elif A==TAB_COL:B={_T:_B}
		if B:
			if self._coll_saved is _A:self._coll_saved={k:getattr(self.gl,k)for k in self.CLAVES_CAPAS}
			for k in self.CLAVES_CAPAS:setattr(self.gl,k,B.get(k,self._coll_saved[k]))
		elif self._coll_saved is not _A:
			for(k,v)in self._coll_saved.items():setattr(self.gl,k,v)
			self._coll_saved=_A
		self.props.sync_options(self.gl)
	def _refresh_cameras(self):
		if self.tabs.currentIndex()!=TAB_CAM or self.map is _A:return
		if self.gl.camera_view:self.gl.set_brush_lines(_A,_A)
		else:B,C=self.cman_tab.gizmo_arrays();self.gl.set_brush_lines(B,C)
		if self.gl.camera_view:
			A=self.cman_tab.view_pose()
			if A is not _A:self.gl.look_from(A[0],A[1],A[2],self.cman_tab.scale)
		self.gl.update()
	def _set_camera_view(self,on):
		self.gl.end_roll(_C);self.gl.camera_view=bool(on);self.cman_tab.btn_view.setChecked(bool(on))
		if not on:self.gl.roll=_D
		if on:
			A=self.cman_tab.view_pose()
			if A is not _A:self.gl.look_from(A[0],A[1],A[2],self.cman_tab.scale)
		self._refresh_cameras();self.gl.update()
	def _toggle_camera_view(self):self._set_camera_view(not self.gl.camera_view)
	def _on_view_moved(self):
		if not self.gl.camera_view or self.tabs.currentIndex()!=TAB_CAM:return
		A,B,C=self.gl.camera_basis();pos,D=cman.from_view(A,B,C);self.cman_tab.set_override(pos,D)
	def _refresh_brushes(self):
		self._sync_collision_overlay();A=self.tabs.currentIndex()==TAB_COL and self.coll_tab.edit_mode;B,C=self.coll_tab.wire_arrays()if A else(_A,_A);self.gl.set_brush_lines(B,C);self.gl.edit_mode=self.tabs.currentIndex()==TAB_COL and self.coll_tab.edit_mode or self.tabs.currentIndex()==TAB_MAPA and self._vx is not _A
		if self.gl.edit_mode:self.gl.set_fly(_C)
		b=self.coll_tab.current()
		if self.gl._tmode is _A and not self._vx_en_curso:self.gl.transform_pivot=b.center()if b is not _A else _A
		n=len(self.coll_tab.brushes);D=[x for x in self.coll_tab.brushes if x.visible];E=[t for x in D if x.kind!=brushes.CLIP for t in x.triangles()]if A else[];self.gl.set_brush_soup(E)
		if A and self.coll_tab.editing_vertices():self.gl.set_vertex_overlay(*self.coll_tab.vertex_arrays())
		elif self._vx is not _A and self.tabs.currentIndex()==TAB_MAPA:self.gl.set_vertex_overlay(*self._vx.capas())
		else:self.gl.set_vertex_overlay(_A,_A,_A)
	def _toggle_primitivos(self):
		if self.map is _A or self.secondary_active():return
		self.prim_bar.setVisible(not self.prim_bar.isVisible())
	def _grupos_primitivo(self):
		m=self.map
		if m is _A:return[]
		bt3=self.formato==formato.BT3;A=destruct3.NODO_FRAGMENTOS if bt3 else destruct_build.NODO_FRAGMENTOS;out=[]
		for g in range(len(m.groups)):
			B=destruct3.nodo_escenario(g)if bt3 else builder.node_for(m,g)
			if B!=A:out.append((g,group_name(g)))
		return out
	def _grupo_sugerido(self,grupos):
		A=grupos
		if self._prim[_u]is not _A and any(g==self._prim[_u]for(g,A)in A):return self._prim[_u]
		for(g,B)in sorted(A,key=lambda x:-len(self.map.groups[x[0]].parts)):return g
		return A[0][0]
	def _on_primitivo(self,kind):
		if self.map is _A or self._block_edit():return
		A=self._grupos_primitivo()
		if not A:return
		C=DialogoPrimitivo(self,kind,self.scene.images,A,self._prim[_G],self._grupo_sugerido(A),self._prim[_Ai])
		if C.exec_()!=QDialog.Accepted:return
		tex,B,D=C.valores();self._prim.update({_G:tex,_u:B,_Ai:D});E=self.gl.cursor_point();F=list(E)if E is not _A else[_D,_D,_D];G=max(2e1,self.scene.focus_radius*.05);color=malla.COLOR_BT3 if self.formato==formato.BT3 else malla.COLOR_TTT;antes=self._snap([self.map_entry.index])
		try:tris=malla.desde_pieza(brushes.make(kind,F,G),color,D);H,claves=malla.insertar(self.map,self.formato,tris,tex,B)
		except Exception as exc:marca.error(self,_tr(_Ar),str(exc));return
		etiqueta=_tr(brushes.LABELS[kind]);self._rebuild_map(H,_tr('añadir {0}').format(etiqueta.lower()),seleccion=claves,antes=antes);self.status.setText(_tr('{0} añadido al grupo {1:02d}').format(etiqueta,B))
	def _texturas_obj(self,materiales,reserva):
		I=materiales;from PIL import Image;mapa={};E={};bt3=self.formato==formato.BT3;F=self._tabla_bt3()if bt3 else _A
		for(G,J)in I.items():
			B=J.get('imagen')
			if not B:continue
			if B in E:mapa[G]=E[B];continue
			try:A=Image.open(B).convert(_c)
			except Exception:continue
			A,ancho,C=ajustar_medida(A,self.formato);ancho,C=self._medida_obj(ancho,C);A=A.resize((ancho,C))
			if bt3:F.append(ctex.nueva(ancho,C,256,A));H=len(F)-1
			else:D,H=builder.new_texture(self.map,ancho,C,256,A);self.pck.set_entry(self.map_entry.index,D);self.map=bma7.parse(D)
			mapa[G]=H;E[B]=H
		if bt3 and len(F)>len(self.map.textures):D=compactor3.compact(self.map,tex=F);self.pck.set_entry(self.map_entry.index,D);self.map=bma3.parse(D)
		for G in I:mapa.setdefault(G,reserva)
		return mapa,len(E)
	def _medida_obj(self,ancho,alto):
		A=alto;C=tamanos_de(self.formato);B=lambda v:min(C,key=lambda x:abs(x-v));ancho,A=B(ancho),B(A)
		while max(ancho,A)//min(ancho,A)>4:
			if ancho>A:A*=2
			else:ancho*=2
		return ancho,A
	def _on_importar_obj(self):
		K='materiales'
		if self.map is _A or self._block_edit():return
		A,S=QFileDialog.getOpenFileNames(self,_tr(_BX),rutas.inicial('obj'),_tr(_BY).format(objfile.EXT))
		if not A:return
		rutas.recordar('obj',A[0]);C=self._grupos_primitivo()
		if not C:return
		try:bases=[objfile.leer(r,_I,self._prim[_d])for r in A]
		except Exception as exc:marca.error(self,_tr(_h),str(exc));return
		L=[p for b in bases for p in b[_y]];M=sum(1 for b in bases for p in b[_y]if not b[K].get(p[_As],{}).get('imagen'));E=objfile.medida(L);B=self._prim[_f]or self._escala_sugerida(E);N=5e1 if self.formato!=formato.BT3 else _D;F=bases[0][_E]if len(bases)==1 else _tr(_BZ).format(len(bases));G=DialogoObj(self,F,E,self.scene.images,C,M,self._prim[_G],self._grupo_sugerido(C),B,self._prim[_d],N,any(b.get(_V)for b in bases))
		if G.exec_()!=QDialog.Accepted:return
		tex,D,B,H,O,T=G.valores();self._prim.update({_G:tex,_u:D,_f:B,_d:H});antes=self._snap([self.map_entry.index]);QApplication.setOverrideCursor(Qt.WaitCursor);claves=[];I=0
		try:
			for r in A:J=objfile.leer(r,B,H);piezas=objfile.colocar(J[_y],[_D,_D,_D]);P={x[_As]for x in piezas};Q,n=self._texturas_obj({k:v for(k,v)in J[K].items()if k in P},tex);claves.extend(self._meter_obj(piezas,Q,tex,D,O));I+=n
		except Exception as exc:
			QApplication.restoreOverrideCursor();marca.error(self,_tr(_h),str(exc))
			for(R,crudo)in antes.items():self.pck.set_entry(R,crudo)
			self._refresh_map();return
		QApplication.restoreOverrideCursor();self._rebuild_map(self.map.data,_tr('importar {0}').format(F),seleccion=claves,antes=antes);self.status.setText(_tr('{0} partes importadas en el grupo {1:02d} · {2} texturas').format(len(claves),D,I))
	def _escala_sugerida(self,medida):A=max(medida)or _I;objetivo=max(6e1,self.scene.focus_radius*.12);return max(.001,round(objetivo/A,3))
	def _meter_obj(self,piezas,texturas,reserva,grupo,usar_color=_C):
		color=malla.COLOR_BT3 if self.formato==formato.BT3 else malla.COLOR_TTT;tope=malla.TOPE_VERTICES.get(self.formato,1024);B=[]
		for C in piezas:
			tex=texturas.get(C[_As],reserva);D=malla.ordenar_por_localidad(C['tris'])
			for E in malla.partir(D,tope):B.append((malla.desde_triangulos(E,color,usar_color),tex))
		A,claves=malla.insertar_varias(self.map,self.formato,B,grupo);self.pck.set_entry(self.map_entry.index,A);self.map=bma3.parse(A)if self.formato==formato.BT3 else bma7.parse(A);return claves
	def _on_box_select(self,x0,y0,x1,y1,aditivo):
		E=y1;D=x1;C=y0;B=x0;G=self.tabs.currentIndex()
		if G==TAB_MAPA and self._vx is not _A:self._vx.caja(self.gl,B,C,D,E,aditivo);self._refresh_brushes();return
		if G==TAB_COL and self.coll_tab.edit_mode:
			if self.coll_tab.editing_vertices():self.coll_tab.vertex_box(self.gl,B,C,D,E,aditivo)
			else:self.coll_tab.caja_piezas(self.gl,B,C,D,E,aditivo)
			self._refresh_brushes();return
		if G==TAB_PINTURA and self.paint_tab.light_mode:self.gl.caja_luces(B,C,D,E,aditivo);return
		H=self.doc_scene()
		if H is _A or self.gl.solo_vista:return
		A=[]
		for F in self.gl.visible_draws():
			I=H.vertices[F.vert_start:F.vert_start+F.vert_count,0:3]
			if self.gl.dentro_de(I,B,C,D,E).any():A.append((F.part.group,F.part.index))
		if aditivo and not self.gl.seleccion_simple:A=list(dict.fromkeys(list(self._sel_keys)+A))
		elif self.gl.seleccion_simple:A=A[:1]
		self._set_selection(A)
	def _on_iman(self,on):self._iman=bool(on);self.coll_tab.iman=self._iman
	def _on_vertices_tool(self,on):
		if on and(self.map is _A or not self._sel_keys):self.prim_bar.modo_vertices(_C);return
		self._vx=EditorVertices(self.map,self.formato,self.scene,self._sel_keys)if on else _A;self._vx_en_curso=_C;self.gl.edit_mode=on
		if on:self.gl.set_fly(_C)
		self._refresh_brushes();self.gl.update()
	def _refresh_map_vertices(self):
		if self._vx is _A:return
		for i in range(len(self._vx.puntos)):
			A=self._vx.filas[i]
			if len(A):self.scene.vertices[A,0:3]=np.asarray(self._vx.puntos[i],dtype=np.float32)
		self.gl.reload_vertices();self._refresh_brushes()
	def _start_vertex_transform(self,mode):
		if self._vx is _A or self._block_edit():return
		A=self._vx.pivote()
		if A is _A:self.status.setText(_tr(_Ba));return
		self._vx.empezar();self._vx_pivote=A;self._vx_candidatos=self._vx.candidatos_iman()if self._iman else _A;self._vx_en_curso=_B;self.gl.transform_pivot=A;self.gl.setFocus()
		if not self.gl.start_transform(mode):self._vx_en_curso=_C;self._vx.cancelar()
	def _escribir_vertices(self,etiqueta,borrar=_C):
		if self._vx is _A:return
		antes=self._snap([self.map_entry.index]);A=self._vx.resultado(borrar=borrar);claves=list(self._vx.claves)
		if any(not tris for tris in A.values()):marca.aviso(self,_tr('Parte vacía'),_tr('Una parte se quedaría sin triángulos. Borra la parte entera en su lugar.'));self._vx.cancelar();self._refresh_map_vertices();return
		try:B=self._sustituir_geometria(A)
		except Exception as exc:marca.error(self,_tr('No se pudo escribir la geometría'),str(exc));self._vx.cancelar();self._refresh_map_vertices();return
		C=[tuple(round(float(A),3)for A in self._vx.puntos[i])for i in sorted(self._vx.sel)];self._rebuild_map(B,etiqueta,seleccion=claves,antes=antes);self._vx=EditorVertices(self.map,self.formato,self.scene,claves);self._vx.restaurar(C);self.gl.edit_mode=_B;self._refresh_brushes()
	def _borrar_vertices(self):
		if self._vx is _A or not self._vx.sel or self._block_edit():return
		n=len(self._vx.sel);self._escribir_vertices(_tr('borrar vértices'),borrar=_B);self.status.setText(_tr(_Bb).format(n))
	def _sustituir_geometria(self,cambios):
		B=cambios
		if self.formato==formato.BT3:
			C={}
			for(clave,tris)in B.items():D=self.map.groups[clave[0]].parts[clave[1]];C[D.record_off]=malla.geometria('BT3',tris,ext=D.dl.ext)
			return compactor3.compact(self.map,C)
		E=builder.plan_from(self.map)
		for((g,i),tris)in B.items():E[g][i][_z]=malla.geometria('TTT',tris)
		A=builder.build(self.map,E);F=compactor.compact(bma7.parse(A))
		if not compactor.verify(bma7.parse(A),bma7.parse(F)):A=F
		return A
	def _on_reducir_partes(self):
		if self.map is _A or self._block_edit():return
		claves=[k for k in self._sel_keys if k in self.scene.by_part]
		if not claves:return
		C={};total=0
		for k in claves:
			tris=malla.leer_parte(self.map,self.formato,self.map.groups[k[0]].parts[k[1]])
			if tris:C[k]=tris;total+=len(tris)
		if not total:return
		D=DialogoReducir(self,_tr('Reducir'),total,self._reducir_pct)
		if D.exec_()!=QDialog.Accepted:return
		self._reducir_pct=D.valor();antes=self._snap([self.map_entry.index]);QApplication.setOverrideCursor(Qt.WaitCursor);A,E={},0
		try:
			for(k,tris)in C.items():
				objetivo=max(4,len(tris)*self._reducir_pct//100);B=malla.reducir(tris,objetivo)
				if not B:continue
				A[k]=B;E+=len(B)
			F=self._sustituir_geometria(A)if A else _A
		except Exception as exc:QApplication.restoreOverrideCursor();marca.error(self,_tr('No se pudo reducir'),str(exc));return
		QApplication.restoreOverrideCursor()
		if F is _A:return
		self._rebuild_map(F,_tr('reducir la geometría'),seleccion=claves,antes=antes);self.status.setText(_tr('{0} partes reducidas · {1} triángulos pasan a {2}').format(len(A),total,E))
	def _on_reducir_piezas(self):
		if self.map is _A or self._block_edit():return
		piezas=[self.coll_tab.brushes[i]for i in self.coll_tab.selected_rows()if 0<=i<len(self.coll_tab.brushes)];piezas=[b for b in piezas if b.kind==brushes.MESH and b.tris is not _A]
		if not piezas:return
		total=sum(len(b.tris)for b in piezas);B=DialogoReducir(self,_tr('Reducir'),total,self._reducir_pct)
		if B.exec_()!=QDialog.Accepted:return
		self._reducir_pct=B.valor();QApplication.setOverrideCursor(Qt.WaitCursor);C=0
		for b in piezas:
			tris=[tuple(tuple(float(A)for A in v)+(_D,_D,0)for v in t)for t in b.tris];objetivo=max(4,len(tris)*self._reducir_pct//100);A=malla.reducir(tris,objetivo)
			if not A:continue
			b.tris=np.asarray([[v[:3]for v in t]for t in A],dtype=np.float32);b.firma=_A;b._clave=_A;b._hclave=_A;C+=len(A)
		QApplication.restoreOverrideCursor();self.coll_tab.touched=_B;self.coll_tab.brushes_changed.emit();self._refresh_brushes();self.status.setText(_tr('{0} piezas reducidas · {1} triángulos pasan a {2}').format(len(piezas),total,C))
	def _on_spawn_brush(self,kind):A=self.gl.cursor_point();self.coll_tab.add_preset(kind,_A if A is _A else list(A));self._refresh_brushes()
	def _on_edit_click(self,x,y,additive=_C):
		B=additive
		if self._vx is not _A and self.tabs.currentIndex()==TAB_MAPA:self._vx.pick(self.gl.mvp(),x,y,self.gl.width(),self.gl.height(),B);self._refresh_brushes();return
		if self.coll_tab.editing_vertices():
			if not self.coll_tab.vertex_pick(self.gl.mvp(),x,y,self.gl.width(),self.gl.height(),B):
				A=self.coll_tab.pick(self.gl.mvp(),x,y,self.gl.width(),self.gl.height())
				if A>=0 and A!=self.coll_tab.selected:self.coll_tab.selected=A;self.coll_tab.list.setCurrentRow(A);self.coll_tab.vsel=set()
			self._refresh_brushes();return
		A=self.coll_tab.pick(self.gl.mvp(),x,y,self.gl.width(),self.gl.height())
		if A>=0:self.coll_tab.selected=A;self.coll_tab.list.setCurrentRow(A);self._refresh_brushes();return
		C=self.gl.pick_at(x,y);self._on_picked(_A if C is _A else(C[0].part.group,C[0].part.index),B);self._refresh_brushes()
	def _texto_num(self):A=self.gl.texto_transform();return f" · {A}"if A else''
	def _on_transform(self,mode,value):
		F='vértices'
		if self._vx_en_curso:
			G=geometry.matrix(mode,value,self._vx_pivote);A=_A
			if self._iman and mode==_J:A=self.gl.mvp(),self.gl.width(),self.gl.height(),self._vx_candidatos
			for(D,H)in self._vx.transformar(G,A):
				if len(D):self.scene.vertices[D,0:3]=np.asarray(H,dtype=np.float32)
			self.gl.reload_vertices();self._refresh_brushes();B=_A0[self.gl.taxis]if self.gl.taxis is not _A else _A1;etiqueta={_J:_A2,_W:_AD,_S:_AE}[mode];self.status.setText(f"{_tr(etiqueta)} {len(self._vx.sel)} {_tr(F)} · {_tr(_d)} {B}{self._texto_num()}");return
		if self._gei_geo is not _A:self._on_geiser_transform(mode,value);return
		if self._agua_geo is not _A:self._on_agua_transform(mode,value);return
		if self._geo_rows is not _A:self._on_part_transform(mode,value);return
		if self.coll_tab.editing_vertices():
			if self.coll_tab._vbase is _A:
				C=self.coll_tab.begin_vertex_transform()
				if C is _A:self.gl.cancel_transform(_C);return
				self._vpivot=C;self.gl.transform_pivot=C
			A=_A
			if self._iman and mode==_J:A=self.gl.mvp(),self.gl.width(),self.gl.height()
			self.coll_tab.apply_vertex_transform(mode,value,self._vpivot,A);B=_A0[self.gl.taxis]if self.gl.taxis is not _A else _A1;etiqueta={_J:_A2,_W:_AD,_S:_AE}[mode];self.status.setText(f"{_tr(etiqueta)} {len(self.coll_tab.vsel)} {_tr(F)} · {_tr(_d)} {B}{self._texto_num()}");self._refresh_brushes();return
		if self.coll_tab._base is _A:
			E=self.coll_tab.begin_transform()
			if E is _A:self.gl.cancel_transform(_C);return
			self.gl.transform_pivot=E
		self.coll_tab.apply_transform(mode,value);B=_A0[self.gl.taxis]if self.gl.taxis is not _A else _A1;etiqueta={_J:_A2,_W:_AD,_S:_AE}[mode];self.status.setText(_tr('{0} · eje {1}').format(_tr(etiqueta),B)+self._texto_num())
	def _on_transform_done(self,applied):
		A=applied
		if self._vx_en_curso:
			self._vx_en_curso=_C
			if not A:self._vx.cancelar();self._refresh_map_vertices();self.status.setText(_tr(_AX));return
			self._vx.terminar();self._escribir_vertices(_tr('mover vértices'));return
		if self._gei_geo is not _A:self._end_geiser_transform(A);return
		if self._agua_geo is not _A:self._end_agua_transform(A);return
		if self._geo_rows is not _A:self._end_part_transform(A);return
		if self.coll_tab.editing_vertices():self.coll_tab.end_vertex_transform(A);self._refresh_brushes();return
		self.coll_tab.end_transform(A);self._refresh_brushes()
	def _on_clip_mesh(self,slope):
		G=slope;A=self.coll_tab.clip
		if A is _A:return
		H,D=self._solid_parts()
		if not H:marca.aviso(self,_tr(_Am),_tr('Selecciona una o varias partes en la pestaña Mapa.')if not D else _tr(_Bc).format(D));return
		tris=collision.triangles_from_parts(H);I,E=collision.weld(tris);E,K=collision.filter_faces(I,E,_A if G>=90 else G)
		if not E:marca.aviso(self,_tr(_AW),_tr(_Bd));return
		conv=[tuple(scene.conv(*I[i])for i in f)for f in E];radio=abs(A.size[0])*.5;B=collision.clip_to_cylinder(conv,A.pos,radio);J=len(B);F=_A
		if self.map.limits and len(self.map.limits)>=2:F=max(abs(float(self.map.limits[1]))*2.,6e2)+2e2
		if F is not _A:B=[t for t in B if min(v[2]for v in t)<=F]or B
		C=collision.drape(B,A.pos,radio);C=self._shrink(C,self.coll_tab.detail.value())
		if not C:marca.aviso(self,_tr('Recorte vacío'),_tr('El cilindro no toca ningún triángulo de la selección.\nMuévelo o aumenta su radio.'));return
		self.coll_tab.end_clip();self.coll_tab.add_mesh('Recorte',C,surface=A.surface,pegada=_B);extra=f" · {D} partes con alfa descartadas"if D else'';self.status.setText(f"Recorte: {len(C)} caras a partir de {J} recortadas de {len(conv)}, radio {radio:.0f} u{extra}")
	def _on_capture_mesh(self,slope):
		C=slope;D,A=self._solid_parts()
		if not D:marca.aviso(self,_tr(_Am),_tr('Selecciona una parte del mapa en la pestaña Mapa.')if not A else _tr(_Bc).format(A));return
		tris=collision.triangles_from_parts(D);E,B=collision.weld(tris);B,F=collision.filter_faces(E,B,_A if C>=90 else C)
		if not B:marca.aviso(self,_tr(_AW),_tr(_Bd));return
		conv=self._shrink([tuple(scene.conv(*E[i])for i in f)for f in B],self.coll_tab.detail.value());self.coll_tab.add_mesh(brushes.LABELS[brushes.MESH],conv,pegada=_B);self.status.setText(f"{len(conv)} caras añadidas al editor de colisión"+(f" · {A} partes con alfa descartadas"if A else''))
	def _on_obj_colision(self):
		if self.map is _A or self._block_edit():return
		A,J=QFileDialog.getOpenFileNames(self,_tr(_BX),rutas.inicial('obj'),_tr(_BY).format(objfile.EXT))
		if not A:return
		rutas.recordar('obj',A[0])
		try:bases=[objfile.leer(r,_I,self._prim[_d])for r in A]
		except Exception as exc:marca.error(self,_tr(_h),str(exc));return
		G=[p for b in bases for p in b[_y]];C=objfile.medida(G);B=self._prim[_f]or self._escala_sugerida(C);H=bases[0][_E]if len(bases)==1 else _tr(_BZ).format(len(bases));D=DialogoObj(self,H,C,[],[],0,0,_A,B,self._prim[_d],_D,_C,solo_forma=_B)
		if D.exec_()!=QDialog.Accepted:return
		K,L,B,E,M,I=D.valores();self._prim.update({_f:B,_d:E});total=0
		for r in A:
			try:F=objfile.leer(r,B,E)
			except Exception as exc:marca.error(self,_tr(_h),str(exc));continue
			piezas=objfile.colocar(F[_y],[_D,_D,_D]);tris=[tuple(tuple(v[:3])for v in t)for p in piezas for t in p['tris']]
			if not tris:continue
			self.coll_tab.add_mesh(F[_E],tris,crudo=not I);total+=len(tris)
		if not total:return
		self._refresh_brushes();self.status.setText(_tr('{0} caras añadidas al editor de colisión').format(total))
	def _load_uv(self,key):
		if key is _A or self.map is _A or self.secondary_active()or not(0<=key[0]<len(self.map.groups)and 0<=key[1]<len(self.map.groups[key[0]].parts)):self.uv_tab.clear();return
		A=self.map.groups[key[0]].parts[key[1]];B=self.scene.images[A.tex_index]if 0<=A.tex_index<len(self.scene.images)else _A;tex=self.map.textures[A.tex_index]if 0<=A.tex_index<len(self.map.textures)else _A;size=(tex.width,tex.height)if tex else(128,128);C=pil_to_qimage(B)if B is not _A else _A;self.uv_tab.load_part(self.scene.part_names[key],A,C,size,self.formato==formato.BT3)
	def _on_uv_edited(self,edits):
		A=edits
		if self.map is _A or not A:return
		antes=self._snap([self.map_entry.index]);bt3=self.formato==formato.BT3;D=bma3 if bt3 else bma7;self.map.data=D.set_vertex_uvs(self.map.data,A);self.pck.set_entry(self.map_entry.index,self.map.data);E=self.scene.vert_offsets
		for(F,B,C)in A:
			G,v=(float(B),float(C))if bt3 else(raw_to_unit(B),raw_to_unit(C))
			for row in np.flatnonzero(E==F):self.scene.vertices[row,3]=G;self.scene.vertices[row,4]=v
		self.gl.reload_vertices();self._commit(_tr('editar UV de {0} vértices').format(len(A)),antes)
	def _mapd_entry(self):
		if self.pck is _A:return
		for e in self.pck.entries:
			if mapd.valid(e.data):return e
	def _show_ambient(self):
		e=self._mapd_entry()
		if e is _A:self.props.show_ambient({});self.props.show_moon(_A);return
		self.props.show_ambient({(13,0):mapd.color(e.data,13,0)});self.props.show_moon(mapd.moon(e.data))
	def _on_moon(self,on):
		e=self._mapd_entry()
		if e is _A or self._block_edit():return
		antes=self._snap([e.index]);self.pck.set_entry(e.index,mapd.set_moon(e.data,on));self._commit(_tr('encender la luna')if on else _tr('apagar la luna'),antes);self._show_ambient();self._mark_dirty()
	def _sync_clouds(self):
		self._sync_agua()
		if self.pck is _A:self.gl.set_clouds([],(4,0,_I,_D));self.tabs.setTabVisible(TAB_NUBES,_C);self.clouds_tab.load(_A);return
		if self.formato!=formato.BT3:self.gl.set_clouds([],(4,0,_I,_D));self.tabs.setTabVisible(TAB_NUBES,_B);self.clouds_tab.load(self._nubes_ttt(),not self.secondary_active());return
		C=self.pck.entries[CLOUD_ENTRY].data if len(self.pck.entries)>CLOUD_ENTRY else _L;B=self.pck.entries[CLOUD_TEX_ENTRY].data if len(self.pck.entries)>CLOUD_TEX_ENTRY else _L;self.tabs.setTabVisible(TAB_NUBES,_B)
		if not dbes.valid(C):self.gl.set_clouds([],(4,0,_I,_D));self.clouds_tab.load({'hay':_C},not self.secondary_active());return
		A=dbes.parse(C);D=ctex.parse(B,0)if B else[];E,F=[],[];G=max(1,dbes.preambulo(A,dbes.ESCALA))
		for(H,arr)in dbes.mallas(A,scene.conv_array).items():arr[:,3:5]*=G;I=ctex.decode(B,D[H])[0]if 0<=H<len(D)else _A;E.append({_X:arr,_M:I});F.append(I)
		J,K=dbes.direccion_uv(dbes.preambulo(A,dbes.DIRECCION));self.gl.set_clouds(E,(G,dbes.preambulo(A,dbes.VELOCIDAD),J,K));self._sync_virtuales();self.clouds_tab.load({'hay':_B,_AK:F,_f:dbes.preambulo(A,dbes.ESCALA),_r:dbes.preambulo(A,dbes.VELOCIDAD),_Be:dbes.preambulo(A,dbes.DIRECCION),_V:dbes.color_medio(A),_AY:dbes.nivel(A)},not self.secondary_active())
	def _sync_agua(self):
		A=_L
		if self.pck is not _A and self.formato==formato.BT3 and len(self.pck.entries)>ENTRADA_AGUA:A=self.pck.entries[ENTRADA_AGUA].data
		if not agua3.valid(A):self._agua=_A;self._agua_clave=_A;self._agua_capas=[];self.gl.set_agua([],[]);self.textures_tab.set_reparto(_C);self.agua_tab.load({},not self.secondary_active());return
		clave=hash(A)
		if self._agua_clave!=clave:
			m=agua3.parse(A);B=agua3.imagenes(m);C=agua3.mallas(m,scene.conv_array)
			for D in C:D[_M]=B[D[_G]]if 0<=D[_G]<len(B)else _A
			self._agua=m;self._agua_capas=C;self._agua_imgs=B;self._agua_clave=clave;self.gl.set_agua(C,self._normales_agua(),self._tintes_agua())
		self.textures_tab.set_reparto(_B);self.gl.set_agua_tintes(self._tintes_agua());self.agua_tab.load(self._info_agua(),not self.secondary_active());self._sync_virtuales()
	def _normales_agua(self):
		A=_L
		if self.pck is not _A and len(self.pck.entries)>ENTRADA_NORMALES:A=self.pck.entries[ENTRADA_NORMALES].data
		clave=hash(A)
		if self._norm_clave!=clave:self._norm_clave=clave;self._norm_cache=agua3.relieve(A)
		return self._norm_cache
	def _info_salpicadura(self):
		e=self._mapd_entry()
		if e is _A or self.formato!=formato.BT3:return
		A=self.pck.entries[ENTRADA_EFECTO].data if len(self.pck.entries)>ENTRADA_EFECTO else _L;return{_Q:bool(mapd.ambient_flags(e.data)&mapd.SPLASH_BIT),_O:mapd.height(e.data),_v:mapd.filtro_agua(e.data),_AZ:len(ctex.parse(A,0))if A else 0}
	def _subgrupos_seleccionados(self):
		A=self.doc_map()
		if A is _A or self.formato!=formato.BT3:return[]
		B=[]
		for(g,i)in self._sel_keys:
			if g>=len(A.groups)or i>=len(A.groups[g].parts):continue
			D=A.groups[g].parts[i];C=A.groups[g].subgroups[D.subgroup]
			if C not in B:B.append(C)
		return B
	def _partes_animadas(self):
		A=self.doc_map()
		if A is _A or self.formato!=formato.BT3:return{}
		indices={A.offset:A.index for A in A.utx};B={}
		for s in A.subgroups:
			C=indices.get(s.utx_off)if s.utx_off else _A
			if C is _A:continue
			for p in s.parts:B[p.group,p.index]=C
		return B
	def _ciclos_mapa(self):
		A=self.doc_map()
		if A is _A or self.formato!=formato.BT3:return[]
		return[{_Y:A.index,_AF:A.kind,_AG:A.value,_Z:list(A.refs)}for A in A.utx]
	def _sync_virtuales(self):
		F='Capa {0}';A=[];B=self._objetos_epck()
		if B:C=self.textures_tab.objs.objetos;A.append((_At,_B1,[(_tr(_Bf).format(i+1),(C[i][_Au]or[_A])[0]if i<len(C)else _A)for i in range(len(B))]))
		D=getattr(self.gl,'_nubes',[])or[]
		if D:A.append(('nubes','Nubes',[(_tr(F).format(i+1),A.get(_M))for(i,A)in enumerate(D)]))
		E=[(_tr(F).format(i+1),A.get(_M))for(i,A)in enumerate(getattr(self,'_agua_capas',[])or[])]
		if E:A.append(('agua','Agua y lava',E))
		self.outliner.set_virtuales(A)
	def _on_virtual(self,clave,indice):
		A=indice
		if clave==_At:
			self.tabs.setCurrentIndex(TAB_TEX);t=self.textures_tab;i=t.izquierda.indexOf(t.pagina_objs)
			if i>=0:t.izquierda.setCurrentIndex(i)
			if A>=0:t.objs.seleccionar_objeto(A)
		elif clave=='nubes':self.tabs.setCurrentIndex(TAB_NUBES)
		elif clave=='agua':
			self.tabs.setCurrentIndex(TAB_AGUA)
			if A>=0:self.agua_tab.seleccionar([A])
	def _objetos_epck(self):
		if self.formato!=formato.BT3 or self.pck is _A or len(self.pck.entries)<=epck3.ENTRADA:return[]
		return epck3.objetos(self.pck.entries[epck3.ENTRADA].data)
	def _sync_objetos(self):
		bt3=self.formato==formato.BT3;A=self._objetos_epck()if bt3 else[];self.textures_tab.set_objetos(bt3 and bool(A))
		if not bt3:self.gl.set_objetos([]);self.gl.set_objetos_selection([]);self.gl.set_objetos_ocultos([]);self.textures_tab.objs.load([],_C);self.objetos_tab.load([],{},_C);self.tabs.setTabVisible(TAB_OBJ,_C);self._sync_virtuales();return
		B=[]
		for C in A:B.append({_Au:epck3.imagenes(C),'medidas':[(t.width,t.height,t.n_colors,t.pix_size)for t in epck3.texturas(C)],_V:epck3.color(C)})
		self.textures_tab.objs.load(B,not self.secondary_active());self._sync_virtuales();self.gl.set_objetos(self._objetos_visor(A));self._sync_objetos_tab(A,B)
	def _sync_objetos_tab(self,objs,datos):
		J='forma';B=objs;C=[];D={}
		for inst in self._instancias_objetos():
			A=inst[_F]
			if A>=len(B):continue
			E=D.get(A,0);D[A]=E+1;K,L,M=inst[_H];C.append({_F:A,'sitio':E,_k:inst[_k],_H:(K,-L,M),_e:inst[_e],_AT:epck3.duracion(B[A])})
		F=mobj3.presets();G=[p for p in F if p.get(_M)is not _A];N={p['firma']:p for p in G};O={p[J]:p for p in G if p.get(J)};H={}
		for(i,P)in enumerate(datos):I=N.get(mobj3.firma(B[i]))or O.get(mobj3.firma_suave(B[i]));H[i]=I[_M]if I else(P[_Au]or[_A])[0]
		editable=not self.secondary_active();self.objetos_tab.set_catalogo(F,editable,len(self.pck.raw)if self.pck else 0);self.objetos_tab.load(C,H,editable);self.tabs.setTabVisible(TAB_OBJ,self.formato==formato.BT3)
	def _piezas_de(self,origen):
		if isinstance(origen,int):B=self._objetos_epck();return(list(B[origen]),_A)if 0<=origen<len(B)else _A
		if origen is _A:
			A,D=QFileDialog.getOpenFileName(self,_tr('Abrir objeto'),rutas.inicial(_F),_Bg)
			if not A:return
			rutas.recordar(_F,A)
		else:A=os.path.join(mobj3.CARPETA,str(origen))
		try:C=mobj3.cargar(A);return C[_y],C.get('ficha')
		except Exception as exc:marca.error(self,_tr('No se pudo abrir el objeto'),str(exc));return
	def _plantilla_ficha(self,indice_objeto,ficha=_A):
		C=ficha;D=self._mapd_entry()
		for A in mapd.objects(D.data):
			if A[_F]-1==indice_objeto:return bytearray(D.data[A[_R]:A[_R]+64])
		if C:return bytearray(bytes(C)[:64].ljust(64,b'\x00'))
		B=bytearray(64);struct.pack_into(_x,B,4,1073741824);struct.pack_into(_x,B,12,-1);return B
	def _nueva_instancia(self,indice_objeto,pos,giro,ficha=_A):
		C=indice_objeto;B=self._mapd_entry()
		if B is _A:return
		A=self._plantilla_ficha(C,ficha);struct.pack_into('<2i',A,0,0,1073741824);struct.pack_into(_x,A,12,-1);struct.pack_into(_x,A,8,int(C)+1);struct.pack_into('<3f',A,32,float(pos[0]),float(pos[1]),-float(pos[2]));struct.pack_into('<f',A,44,_D);struct.pack_into('<f',A,52,float(giro));D=mapd.add_object(B.data,bytes(A),mapd.header(B.data)['objects']);self.pck.set_entry(B.index,D)
	def _on_objeto_add(self,origen):
		if self.formato!=formato.BT3 or self._block_edit():return
		A=self._piezas_de(origen)
		if not A or not A[0]:return
		piezas,E=A;antes=self._snap([epck3.ENTRADA,self._mapd_entry().index]);F=self._objetos_epck()
		if isinstance(origen,int):B=origen
		else:self.pck.set_entry(epck3.ENTRADA,epck3.agregar(self.pck.entries[epck3.ENTRADA].data,piezas));B=len(F)
		C=self.doc_scene();D=getattr(C,_Bh,(_D,_D,_D))if C else(0,0,0);self._nueva_instancia(B,(float(D[0]),_D,float(D[1])),_D,E);self._commit(_tr('añadir un objeto animado'),antes);self._load_destructibles(self.map,self.scene,mantener=_B);self._sync_objetos();self.objetos_tab.seleccionar(len(self.objetos_tab.instancias)-1);self.status.setText(_tr('Objeto añadido'))
	def _on_objeto_dup(self,fila):
		inst=self._instancia(fila)
		if inst is _A or self._block_edit():return
		antes=self._snap([self._mapd_entry().index]);A,B,C=inst[_H];self._nueva_instancia(inst[_F],(A+6e1,B,C),inst[_e]);self._commit(_tr('duplicar un objeto animado'),antes);self._load_destructibles(self.map,self.scene,mantener=_B);self._sync_objetos();self.objetos_tab.seleccionar(len(self.objetos_tab.instancias)-1)
	def _on_objeto_del(self,fila):
		inst=self._instancia(fila);A=self._mapd_entry()
		if inst is _A or A is _A or self._block_edit():return
		antes=self._snap([epck3.ENTRADA,A.index]);self.pck.set_entry(A.index,mapd.remove_object(A.data,inst[_k]));B=[i for i in self._instancias_objetos()if i[_F]==inst[_F]]
		if not B:C=self.pck.entries[epck3.ENTRADA].data;self.pck.set_entry(epck3.ENTRADA,epck3.quitar(C,inst[_F]));self._renumerar_objetos(inst[_F])
		self._commit(_tr('quitar un objeto animado'),antes);self._load_destructibles(self.map,self.scene,mantener=_B);self._sync_objetos();self.status.setText(_tr('Objeto quitado'))
	def _renumerar_objetos(self,borrado):
		C=self._mapd_entry();A=bytearray(C.data)
		for B in mapd.objects(bytes(A)):
			if B[_F]-1>borrado:struct.pack_into(_x,A,B[_R]+8,B[_F]-1)
		self.pck.set_entry(C.index,bytes(A))
	def _instancia(self,fila):A=self.objetos_tab.instancias;return A[fila]if 0<=fila<len(A)else _A
	def _on_objeto_export(self,fila):
		inst=self._instancia(fila);C=self._objetos_epck()
		if inst is _A or inst[_F]>=len(C):return
		F=_tr(_Bf).format(inst[_F]+1);A,G=QFileDialog.getSaveFileName(self,_tr('Guardar objeto'),rutas.inicial(_F,f"objeto{inst[_F]+1}.mobj"),_Bg)
		if not A:return
		rutas.recordar(_F,A);D=self._mapd_entry();E=_A
		for B in mapd.objects(D.data):
			if B[_q]==inst[_k]:E=D.data[B[_R]:B[_R]+64]
		try:mobj3.guardar(A,C[inst[_F]],F,E)
		except Exception as exc:marca.error(self,_tr(_A9),str(exc));return
		self.status.setText(_tr('Objeto guardado'))
	def _objeto_actual(self):
		inst=self._instancia(self.objetos_tab.lista.currentRow());A=self._objetos_epck()
		if inst is _A or inst[_F]>=len(A):return _A,_A,_A
		return A,inst[_F],inst
	def _guardar_animacion(self,canales,etiqueta):
		A,k,D=self._objeto_actual()
		if A is _A:return
		C=self.gl.hueso_sel;B=sorted(self.gl.obj_sels);A[k]=epck3.escribir_animacion(A[k],canales);self._guardar_objetos(A,etiqueta);self.gl.set_objetos_selection(B)
		if B:self.objetos_tab.seleccionar(B[0])
		self.gl.set_hueso(C);self._on_hueso(C)
	def _on_clave(self,con_tras,con_giro):
		F=con_giro;E=con_tras;G,k,I=self._objeto_actual();A=self.gl.hueso_sel
		if G is _A or A<0 or self._block_edit():return
		B=epck3.animacion(G[k])
		if A>=len(B):return
		C=float(int(round(self.gl.obj_frame_de(self.gl._ob_ref))));epck3.insertar_clave(B,A,C,E,F);D=self.gl.pose_viva(A)if self.gl.pose_sucia else _A
		if D is not _A:
			H=int(np.argmin(np.abs(B[A]['frames']-C)))
			if E:B[A]['tras'][H]=D[0]
			if F:B[A][_e][H]=D[1]
		self.gl.pose_sucia=_C;self._guardar_animacion(B,_tr('insertar una clave'));self.status.setText(_tr('Clave guardada en el fotograma {0}').format(int(C)+1))
	def _on_hueso_editado(self,hueso,tras,giro):
		A=hueso;C,k,E=self._objeto_actual()
		if C is _A or A<0 or self._block_edit():return
		B=epck3.animacion(C[k])
		if A>=len(B):return
		D=float(int(round(self.gl.obj_frame_de(self.gl._ob_ref))));epck3.insertar_clave(B,A,D);epck3.mover_clave(B[A],D,tras,giro);self._guardar_animacion(B,_tr('posar un hueso'))
	def _on_convertir_objeto(self,claves):
		F='convertir en objeto animado'
		if self.formato!=formato.BT3 or not claves or self._block_edit():return
		A=self.map;B=[A.groups[g].parts[i]for(g,i)in claves if g<len(A.groups)and i<len(A.groups[g].parts)]
		if not B:return
		if QMessageBox.question(self,_tr('Convertir en objeto animado'),_tr('Las partes elegidas salen del mapa y pasan a ser un objeto con un hueso por parte.\n\n¿Continuar?'),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		D=[_tr('De abajo hacia arriba'),_tr('De arriba hacia abajo'),_tr('De izquierda a derecha'),_tr('De derecha a izquierda')];E='abajo'
		if len(B)>1:
			G,H=QInputDialog.getItem(self,_tr('Jerarquía de huesos'),_tr('El primer hueso manda sobre los demás'),D,0,_C)
			if not H:return
			E=epck3.ORDENES[D.index(G)]
		try:obj,J=epck3.desde_partes(A,B,lambda p:p.tex_index,E)
		except Exception as exc:marca.error(self,_tr(_Aa),str(exc));return
		C=mapa=_A;aviso=''
		try:C,mapa=mpart3.delete(A,list(claves))
		except Exception as exc:aviso=str(exc)
		antes=self._snap([epck3.ENTRADA,self._mapd_entry().index,self.map_entry.index]);I=self._objetos_epck();self.pck.set_entry(epck3.ENTRADA,epck3.agregar(self.pck.entries[epck3.ENTRADA].data,obj));self._nueva_instancia(len(I),(_D,_D,_D),_D)
		if C is not _A:self._rebuild_map(C,_tr(F),seleccion=[],mapa=mapa)
		else:self._commit(_tr(F),antes)
		self._load_destructibles(self.map,self.scene,mantener=_B);self._sync_objetos();self.tabs.setCurrentIndex(TAB_OBJ);self.objetos_tab.seleccionar(len(self.objetos_tab.instancias)-1)
		if aviso:marca.aviso(self,_tr('Objeto creado'),_tr('El objeto ya está en el mapa, pero las partes originales siguen ahí: {0}').format(aviso))
		self.status.setText(_tr('Objeto animado creado con {0} huesos').format(len(B)))
	def _on_duracion(self,total):
		B,k,C=self._objeto_actual()
		if B is _A or self._block_edit():return
		A=epck3.animacion(B[k])
		if not A or int(A[0]['ultimo'])+1==int(total):return
		epck3.set_duracion(A,total);self._guardar_animacion(A,_tr('cambiar el largo de la animación'));self.status.setText(_tr('La animación dura {0} fotogramas').format(total))
	def _on_simplificar(self):
		B,k,E=self._objeto_actual();C=self.gl.hueso_sel
		if B is _A or self._block_edit():return
		A=epck3.animacion(B[k]);objetivo=[C]if C>=0 else range(len(A));D=sum(epck3.simplificar(A[i])for i in objetivo)
		if not D:self.status.setText(_tr('No había claves de más'));return
		self._guardar_animacion(A,_tr('simplificar la animación'));self.status.setText(_tr('{0} claves quitadas').format(D))
	def _on_linea_editada(self):
		C,k,E=self._objeto_actual();B=self.gl.hueso_sel;D=self.objetos_tab.linea.cam
		if C is _A or B<0 or D is _A or self._block_edit():return
		A=epck3.animacion(C[k])
		if B>=len(A):return
		A=epck3.canales_de_vista(A,B,D,A[B]['ultimo']);self._guardar_animacion(A,_tr('mover claves'))
	def _on_pose_mode(self,activo):A=activo;self._on_hueso(self.gl.hueso_sel if A else-1);self.status.setText(_tr('Modo pose')if A else _tr('Modo objetos'))
	def _on_hueso(self,hueso):
		A=hueso;B=_A
		if self.gl.pose_mode and A>=0:
			C=self._objetos_epck();inst=self._instancia(self.objetos_tab.lista.currentRow())
			if inst is not _A and inst[_F]<len(C):D=C[inst[_F]];B=epck3.CanalVista(epck3.animacion(D),A,epck3.duracion(D)-1)
		self.objetos_tab.set_pose(self.gl.pose_mode,A,B)
	def _on_objeto_sel_tab(self,fila):self.gl.set_objetos_selection([fila])
	def _on_objeto_sel_visor(self,indice):
		A=indice
		if self.tabs.currentIndex()==TAB_DEST:
			if A>=0 and self._sel_keys:self._set_selection([],push=_C)
			self.destruct_tab.set_selection(len(self._sel_keys)or len(self.gl.obj_sels));self._sync_destruct();return
		if A>=0:self.objetos_tab.seleccionar(A)
	def _escribir_objeto(self,registro,pos,giro,etiqueta):
		A=self._mapd_entry()
		if A is _A or self._block_edit():return _C
		D={A[_q]:A for A in mapd.objects(A.data)};B=D.get(registro)
		if B is _A:return _C
		antes=self._snap([A.index]);C=destructibles.set_trigger(A.data,B[_R],pos,B['radius']);C=mapd.set_objeto_giro(C,B[_R],giro);self.pck.set_entry(A.index,C);self._commit(etiqueta,antes);return _B
	def _on_objeto_tab_edit(self,fila,pos,giro):
		A=fila;inst=self.objetos_tab.instancias[A]if 0<=A<len(self.objetos_tab.instancias)else _A
		if inst is _A:return
		if self._escribir_objeto(inst[_k],pos,giro,_tr(_Bi)):self._load_destructibles(self.map,self.scene,mantener=_B);self._sync_objetos();self.objetos_tab.seleccionar(A);self.gl.set_objetos_selection([A])
	def _on_objeto_visor_edit(self,cambios):
		A=_C
		for(registro,B,giro)in cambios:pos=B[0],B[2],B[1];A=self._escribir_objeto(registro,pos,giro,_tr(_Bi))or A
		if A:
			C=sorted(self.gl.obj_sels);self._load_destructibles(self.map,self.scene,mantener=_B);self._sync_objetos();self.gl.set_objetos_selection(C)
			if C:self.objetos_tab.seleccionar(C[0])
	def _instancias_objetos(self):
		B=self._mapd_entry()
		if B is _A or not mapd.valid(B.data):return[]
		C=[]
		for A in mapd.objects(B.data):
			if A.get(_F,-1)>=1:D,E,F=A[_H];C.append({_F:A[_F]-1,_k:A[_q],'ex':A['ex'],_H:(D,-E,F),_e:A[_e]})
		return C
	def _objetos_visor(self,objs):
		A=[]
		for B in objs:
			try:A.append({_Ab:epck3.capas_esqueleto(B),'huesos':epck3.esqueleto(B),'canales':epck3.animacion(B),_AT:epck3.duracion(B)})
			except Exception:A.append(_A)
		C=[]
		for inst in self._instancias_objetos():
			base=A[inst[_F]]if inst[_F]<len(A)else _A
			if base is _A:continue
			pos=scene.conv_array(np.array([inst[_H]],dtype=np.float32))[0];C.append(dict(base,pos=pos,giro=inst[_e],registro=inst[_k]))
		if not C:
			D=self.doc_scene();E=np.asarray(getattr(D,_Bh,(_D,_D,_D))if D else(_D,_D,_D),dtype=np.float32);E[2]=_D
			for base in A:
				if base is not _A:C.append(dict(base,pos=E,giro=_D,registro=-1))
		return C
	def _guardar_objetos(self,objs,etiqueta):antes=self._snap([epck3.ENTRADA]);self.pck.set_entry(epck3.ENTRADA,epck3.construir(objs));self._commit(etiqueta,antes);self._sync_objetos()
	def _on_obj_export(self,obj,tex):
		C=self._objetos_epck()
		if not 0<=obj<len(C):return
		A=epck3.imagenes(C[obj])
		if not 0<=tex<len(A)or A[tex]is _A:return
		B,D=QFileDialog.getSaveFileName(self,_tr('Exportar PNG'),rutas.inicial(_i,f"objeto{obj+1}_textura{tex+1}.png"),'PNG (*.png)')
		if not B:return
		rutas.recordar(_i,B);A[tex].save(B);self.status.setText(_tr('Textura exportada'))
	def _on_obj_replace(self,obj,tex):
		A=self._objetos_epck()
		if not 0<=obj<len(A)or self._block_edit():return
		B,D=QFileDialog.getOpenFileName(self,_tr('Reemplazar textura'),rutas.inicial(_i),_BF)
		if not B:return
		rutas.recordar(_i,B)
		try:from PIL import Image;C=Image.open(B).convert(_c);A[obj]=epck3.reemplazar(A[obj],tex,C)
		except Exception as exc:marca.error(self,_tr(_j),str(exc));return
		self._guardar_objetos(A,_tr('reemplazar una textura del objeto'));self.status.setText(_tr('Textura reemplazada'))
	def _sync_animadas(self):
		bt3=self.formato==formato.BT3;self.textures_tab.set_animadas(bt3)
		if not bt3:return
		A,B=self.doc_map(),self.doc_scene();C={t.index:B.images[t.index]if t.index<len(B.images)else _A for t in A.textures};D={t.index:(t.width,t.height,t.n_colors)for t in A.textures};self._sync_objetos();self.textures_tab.anim.load(self._ciclos_mapa(),C,D,not self.secondary_active());self.gl.set_anim_tex(self._partes_animadas(),self._ciclos_mapa());self._sync_anim_seleccion()
	def _on_tex_subtab(self,_indice):
		A=self.textures_tab.en_animadas();self.gl.seleccion_simple=A
		if self.tabs.currentIndex()==TAB_TEX:self.gl.solo_vista=not A;self.gl.update()
	def _sync_anim_seleccion(self):
		if self.formato!=formato.BT3:return
		C=self.doc_map();A=self._subgrupos_seleccionados();D=[s.tex_index for s in A];E={s.utx_off for s in A};actual=_A
		if len(E)==1 and A and A[0].utx_off:
			for B in C.utx:
				if B.offset==A[0].utx_off:actual=B.index
		self.textures_tab.anim.set_seleccion(len(A)==1,actual,D)
	def _utx_en_sitio(self,ciclos,asigna_extra):
		A=ciclos;B=self.doc_map()
		if asigna_extra or len(A)!=len(B.utx):return _C
		for(C,D)in zip(B.utx,A):
			if D.get(_Y)!=C.index or len(D[_Z])!=C.n_refs:return _C
		return _B
	def _aplicar_utx(self,ciclos,asigna_extra=_A,etiqueta=''):
		F=asigna_extra;B=ciclos;A=self.doc_map()
		if A is _A or self._block_edit():return
		if self._utx_en_sitio(B,F):
			antes=self._snap([self.map_entry.index]);A.data=bma3.parchear_utx(A.data,A,B);self.pck.set_entry(self.map_entry.index,A.data)
			for(C,D)in zip(A.utx,B):C.kind,C.value,C.refs=int(D[_AF]),float(D[_AG]),list(D[_Z])
			self.gl.set_anim_tex(self._partes_animadas(),self._ciclos_mapa());self._commit(etiqueta or _tr(_Av),antes);return
		I={A.offset:A.index for A in A.utx};destino={A.get(_Y):k for(k,A)in enumerate(B)};E={}
		for s in A.subgroups:
			if s.utx_off:E[s.offset]=destino.get(I.get(s.utx_off))
		for(J,K)in(F or{}).items():E[J]=K
		L=[{_AF:A[_AF],_AG:A[_AG],_Z:A[_Z]}for A in B];antes=self._snap([self.map_entry.index]);G=self.textures_tab.anim.lista.currentRow()
		try:M=bma3.escribir_utx(A,L,E,aplicar=_B)
		except Exception as exc:marca.error(self,_tr('No se pudo cambiar la animación'),str(exc));return
		self.pck.set_entry(self.map_entry.index,M);self._commit(etiqueta or _tr(_Av),antes);self._sync_animadas();H=self.textures_tab.anim.lista
		if 0<=G<H.count():H.setCurrentRow(G)
	def _on_anim_edited(self,ciclos):self._aplicar_utx(ciclos,etiqueta=_tr(_Av))
	def _on_anim_assign(self,indice):
		A=self._subgrupos_seleccionados()
		if not A:return
		B=self.textures_tab.anim.ciclos;self._aplicar_utx(B,{s.offset:int(indice)for s in A},_tr(_BL));self.status.setText(_tr(_BM))
	def _on_anim_unassign(self):
		A=self._subgrupos_seleccionados()
		if not A:return
		self._aplicar_utx(self.textures_tab.anim.ciclos,{s.offset:_A for s in A},_tr('quitar una animación'));self.status.setText(_tr('La superficie seleccionada ya no se anima'))
	def _on_anim_create(self):
		C=self._subgrupos_seleccionados()
		if len(C)==1:base,A=C[0].tex_index,{C[0].offset:_A}
		else:
			base=self.textures_tab.anim.elegir_imagen()
			if base is _A:return
			A={}
		B=[dict(A)for A in self.textures_tab.anim.ciclos];B.append({_Y:_A,_AF:1,_AG:.5,_Z:[base]})
		if A:A={k:len(B)-1 for k in A}
		self._aplicar_utx(B,A,_tr('crear una animación'));self.textures_tab.anim.lista.setCurrentRow(len(B)-1);self.status.setText(_tr('Animación creada: añádele imágenes'))
	def _info_lluvia(self):
		if self.formato!=formato.TTT or self.map is _A:return
		A=lluvia.partes(self.map);return{_Q:bool(A),_r:lluvia.velocidad(self.map),_A5:len(A)}
	def _info_tormenta(self):
		if self.formato!=formato.BT3 or self.pck is _A or len(self.pck.entries)<=ENTRADA_TORMENTA:return
		A=self.pck.entries[ENTRADA_TORMENTA].data;return{_Q:tormenta3.activa(A),'rayos':tormenta3.con_rayos(A),_AZ:len(tormenta3.texturas(A))}
	def _texturas_tormenta(self):
		if self.formato!=formato.BT3 or self.pck is _A or len(self.pck.entries)<=ENTRADA_TORMENTA:return[]
		return tormenta3.imagenes(self.pck.entries[ENTRADA_TORMENTA].data)
	def _info_agua(self):
		m=self._agua;e=self._mapd_entry();B=[]
		for A in self._agua_capas:gris,alfa=agua3.tono(m,A[_l]);C=[agua3.vertices(m,m.superficies[i])[:,1]for i in A[_l]];D=float(np.median(np.concatenate(C)))if C else _A;B.append({_M:A[_M],_G:A[_G],_A3:A[_A3],_m:A[_m],'brillo':gris,'alfa':alfa,_l:A[_l],_O:D,'triangulos':sum(m.superficies[i].n_tri for i in A[_l])})
		return{_Ab:B,_AZ:self._agua_imgs,'relieve_disponible':bool(self._normales_agua()),_V:self._info_color_agua(),_O:mapd.height(e.data)if e is not _A else _D}
	def _on_salpicadura(self,datos):
		B=datos;e=self._mapd_entry()
		if e is _A or self._block_edit():return
		antes=self._snap([e.index]);A=mapd.set_ambient_bit(e.data,mapd.SPLASH_BIT,bool(B.get(_Q)));A=mapd.set_height(A,float(B.get(_O,_D)))
		if A==e.data:return
		self.pck.set_entry(e.index,A);self._commit(_tr('cambiar la salpicadura'),antes);self._agua_clave=_A;self._sync_agua();self._sync_particles();self._show_ambient()
	def _tintes_agua(self):
		col=self._info_color_agua()or{};A={}
		for clave in(_Ac,_m):
			B=col.get(clave)
			if B:A[clave]=tuple(v/255. for v in B[:3])
		return A
	def _info_color_agua(self):
		e=self._mapd_entry()
		if e is _A or self.formato!=formato.BT3:return
		A=mapd.luz_agua(e.data)or{};return{_Ac:A.get(_Ac),_m:A.get(_m)}
	def _on_agua_color(self,clave,rgba):
		e=self._mapd_entry()
		if e is _A or self._block_edit():return
		antes=self._snap([e.index])
		if clave==_v:A=mapd.set_filtro_agua(e.data,rgba)
		else:A=mapd.set_luz_agua(e.data,**{clave:rgba})
		if A==e.data:return
		self.pck.set_entry(e.index,A);self._commit(_tr('cambiar el color del agua'),antes);self._sync_agua();self._sync_particles()
	def _on_agua_edit(self,datos):
		D=datos
		if self._agua is _A or self._block_edit():self._sync_agua();return
		m,B=self._agua,D[_l];C,A=D['campo'],D[_AB];antes=self._snap([ENTRADA_AGUA])
		if C==_r:agua3.set_velocidad(m,B,A[0],A[1]);etiqueta=_tr('cambiar la velocidad del agua')
		elif C=='brillo':agua3.escalar_tono(m,B,gris=A);etiqueta=_tr('cambiar el brillo del agua')
		elif C=='alfa':agua3.escalar_tono(m,B,alfa=A);etiqueta=_tr('cambiar la opacidad del agua')
		elif C==_m:agua3.set_relieve(m,B,bool(A));etiqueta=_tr('cambiar el relieve del agua')
		elif C=='textura':agua3.set_textura(m,B,A);etiqueta=_tr('cambiar la textura del agua')
		else:return
		self.pck.set_entry(ENTRADA_AGUA,agua3.build(m));self._commit(etiqueta,antes);self._sync_agua()
	def _on_agua_sel(self,indices):
		self.gl.set_agua_selection(indices);n=len(indices)
		if n:self.status.setText(_tr('{0} capas de agua seleccionadas').format(n)if n>1 else _tr('Capa de agua {0}').format(indices[0]+1))
	def _delete_agua_capas(self):
		if self._agua is _A or self.formato!=formato.BT3 or self._block_edit():return
		C=self.agua_tab.capas_seleccionadas();A=sorted({i for A in C if 0<=A<len(self._agua_capas)for i in self._agua_capas[A][_l]})
		if not A:return
		A=set(A);E,F=agua3.desmontar(self._agua);B=[s for(i,s)in enumerate(F)if i not in A];e=self._mapd_entry();antes=self._snap([ENTRADA_AGUA]+([e.index]if e is not _A else[]))
		if B:
			D=sorted({s[_G]for s in B});mapa={B:A for(A,B)in enumerate(D)}
			for s in B:s[_G]=mapa[s[_G]]
			self.pck.set_entry(ENTRADA_AGUA,agua3.construir([E[i]for i in D],B))
		else:
			self.pck.set_entry(ENTRADA_AGUA,_L)
			if e is not _A and mapd.agua_activa(e.data):self.pck.set_entry(e.index,mapd.set_agua_activa(e.data,_C))
		self._commit(_tr('eliminar capas de agua'),antes);self._sync_agua();self.status.setText(_tr('{0} capas de agua eliminadas').format(len(C)))
	def _on_agua_click(self,x,y,suma):
		i=self.gl.agua_at(x,y);A=self.agua_tab.capas_seleccionadas()
		if i<0:B=A if suma else[]
		elif suma:B=[k for k in A if k!=i]if i in A else A+[i]
		else:B=[i]
		self.agua_tab.seleccionar(sorted(B));self._on_agua_sel(sorted(B))
	def _start_agua_transform(self,mode):
		A=self.agua_tab.capas_seleccionadas()
		if self._agua is _A or not A or self._block_edit():return
		base={i:self._agua_capas[i][_X][:,0:3].copy()for i in A if i<len(self._agua_capas)}
		if not base:return
		B=np.concatenate(list(base.values()));C=(B.min(axis=0)+B.max(axis=0))*.5;self._agua_geo={_N:base,_A4:tuple(float(v)for v in C),_K:_A,'mode':mode};self.gl.transform_pivot=self._agua_geo[_A4];self.gl.setFocus()
		if not self.gl.start_transform(mode):self._agua_geo=_A
	def _on_agua_transform(self,mode,value):
		A=self._agua_geo;B=geometry.matrix(mode,value,A[_A4]);A[_K]=B
		for(i,base)in A[_N].items():self._agua_capas[i][_X][:,0:3]=geometry.apply_view(base,B).astype(np.float32)
		self.gl.reload_agua();C=_A0[self.gl.taxis]if self.gl.taxis is not _A else _tr(_A1);etiqueta={_J:_A2,_W:_AD,_S:_AE}[mode];self.status.setText(_tr(_Bj).format(_tr(etiqueta),C,len(A[_N])))
	def _end_agua_transform(self,aplicado):
		A,self._agua_geo=self._agua_geo,_A
		if A is _A:return
		if not aplicado or A[_K]is _A:
			for(i,base)in A[_N].items():self._agua_capas[i][_X][:,0:3]=base
			self.gl.reload_agua();self.status.setText(_tr(_AX));return
		m,D=self._agua,A[_K];antes=self._snap([ENTRADA_AGUA])
		for i in A[_N]:
			for E in self._agua_capas[i][_l]:C=m.superficies[E];arr=agua3.vertices(m,C);B=geometry.apply_view(scene.conv_array(arr[:,0:3].astype(np.float64)),D);arr[:,0]=B[:,0];arr[:,1]=-B[:,2];arr[:,2]=B[:,1];agua3.set_vertices(m,C,arr)
		F={_J:_Ap,_W:'escalar',_S:'rotar'};self.pck.set_entry(ENTRADA_AGUA,agua3.build(m));self._commit(_tr('{0} {1} capas de agua').format(_tr(F.get(A['mode'],_Bk)),len(A[_N])),antes);self._sync_agua()
	def _on_domo(self,datos):
		A=datos;e=self.pck.entries[CLOUD_ENTRY]if self.pck is not _A and len(self.pck.entries)>CLOUD_ENTRY else _A
		if e is _A or not dbes.valid(e.data)or self._block_edit():return
		B=dbes.parse(e.data);dbes.set_preambulo(B,dbes.ESCALA,A[_f]);dbes.set_preambulo(B,dbes.VELOCIDAD,A[_r]);dbes.set_preambulo(B,dbes.DIRECCION,A[_Be]);dbes.set_color(B,A[_V]);dbes.set_nivel(B,A[_AY]);E=[CLOUD_ENTRY];C=self._mapd_entry();preset=dbes.preset_color(A.get('preset')or'')
		if preset is not _A and C is not _A:E.append(C.index)
		antes=self._snap(E);self.pck.set_entry(CLOUD_ENTRY,dbes.build(B))
		if preset is not _A and C is not _A:
			D=C.data
			for(i,F)in enumerate(preset['ambiente']):G=mapd.color(D,13,i);D=mapd.set_color(D,13,tuple(F)+(G[3],),i)
			self.pck.set_entry(C.index,D)
		self._commit(_tr('ajustar las nubes'),antes);self._show_ambient();self._sync_clouds();self._mark_dirty()
	def _banco_nubes(self,img,capa,banco):
		A=banco;B=ctex.parse(A,0)if A else[]
		if 0<=capa<len(B):t=B[capa];return ctex.replace(A,t,img.convert(_c).resize((t.width,t.height)))
		return ctex.banco([ctex.nueva(256,256,256,img)])
	def _partes_nube_ttt(self):
		A=self.doc_map()
		if A is _A:return[]
		C=clouds.marcar(A);B=A.groups[clouds.GRUPO_ANIM].parts;return[B[i]for(i,A)in C if i<len(B)]
	def _nubes_ttt(self):
		D,A=self.doc_map(),self.doc_scene()
		if D is _A or A is _A:return
		B=self._partes_nube_ttt();E=[A.images[p.tex_index]if 0<=p.tex_index<len(A.images)else _A for p in B];F=[(_signo(p.anim&255),_signo(p.anim>>8&255))for p in B];color=255,255,255;claves=[(clouds.GRUPO_ANIM,p.index)for p in B];C=vpaint.vertices_de(A,claves)if claves else[]
		if len(C):color=vpaint.color_en(A,C[0])
		return{'hay':bool(B),_AK:E,_V:color,_AH:F}
	def _on_cloud_anim(self,capa,u,v):
		A=self._partes_nube_ttt()
		if not 0<=capa<len(A):return
		self._on_part_anim([(clouds.GRUPO_ANIM,A[capa].index)],u,v);self._sync_clouds()
	def _on_cloud_texture(self,archivo,capa):
		E='cambiar la textura de las nubes';A=capa;B=clouds.imagen(archivo)
		if B is _A or self.pck is _A or self._block_edit():return
		if self.formato!=formato.BT3:
			C=self._partes_nube_ttt()
			if not 0<=A<len(C):return
			D=C[A].tex_index;t=self.map.textures[D];self._aplicar_textura(D,B.resize((t.width,t.height)),t.width,t.height,t.n_colors,_tr(E));self._sync_clouds();return
		F=self.pck.entries[CLOUD_TEX_ENTRY].data;antes=self._snap([CLOUD_TEX_ENTRY]);QApplication.setOverrideCursor(Qt.WaitCursor)
		try:G=self._banco_nubes(B,A,F)
		except Exception as exc:QApplication.restoreOverrideCursor();marca.error(self,_tr(_j),str(exc));return
		QApplication.restoreOverrideCursor();self.pck.set_entry(CLOUD_TEX_ENTRY,G);self._commit(_tr(E),antes);self.textures_tab.load_special(self._special_textures());self._sync_clouds();self._mark_dirty()
	def _on_add_clouds(self,domo,archivos):
		B=archivos
		if self.pck is _A or self._block_edit():return
		if self.formato!=formato.BT3:self._on_clouds(domo,B);return
		A=[clouds.imagen(a)for a in B]
		if not A or any(i is _A for i in A):return
		preset=dbes.preset_domo(domo)
		try:C=dbes.plantilla(preset['archivo'])
		except Exception as exc:marca.error(self,_tr(_s),str(exc));return
		antes=self._snap([CLOUD_TEX_ENTRY,CLOUD_ENTRY]);QApplication.setOverrideCursor(Qt.WaitCursor)
		try:D=[ctex.nueva(256,256,256,A)for A in A[:preset[_Ab]]];self.pck.set_entry(CLOUD_TEX_ENTRY,ctex.banco(D));self.pck.set_entry(CLOUD_ENTRY,dbes.build(C))
		finally:QApplication.restoreOverrideCursor()
		self._commit(_tr('añadir nubes'),antes);self.textures_tab.load_special(self._special_textures());self._sync_clouds();self._mark_dirty()
	def _quitar_nubes_ttt(self):
		B=self._partes_nube_ttt()
		if self.map is _A or not B:return
		C={(clouds.GRUPO_ANIM,p.index)for p in B};H={p.tex_index for p in B}
		try:
			D=builder.delete(self.map,list(C));m=bma7.parse(D);A=H-{p.tex_index for p in m.parts};E=[t.index for t in m.textures if t.index not in A]
			if A and E:F={A:i for(i,A)in enumerate(E)};F.update({A:0 for A in A});D=builder.set_texture_set(m,E,F)
		except Exception as exc:marca.error(self,_tr('No se pudieron eliminar las nubes'),str(exc));return
		mapa={}
		for(g,I)in enumerate(self.map.groups):
			G=0
			for i in range(len(I.parts)):
				if(g,i)in C:mapa[g,i]=_A;G+=1
				else:mapa[g,i]=g,i-G
		self._rebuild_map(D,_tr(_Bl),seleccion=[],mapa=mapa);self._sync_clouds();self.status.setText(_tr('{0} capas de nubes eliminadas · {1} texturas liberadas').format(len(C),len(A)))
	def _on_remove_clouds(self):
		if self.pck is _A or self._block_edit():return
		if self.formato!=formato.BT3:self._quitar_nubes_ttt();return
		antes=self._snap([CLOUD_TEX_ENTRY,CLOUD_ENTRY]);self.pck.set_entry(CLOUD_TEX_ENTRY,_L);self.pck.set_entry(CLOUD_ENTRY,_L);self._commit(_tr(_Bl),antes);self.textures_tab.load_special(self._special_textures());self._sync_clouds();self._mark_dirty()
	def _cargar_presets(self,fmt):self.part_tab.set_formato(fmt);self.part_tab.load_presets([self._presets_cache[p[_Y]]for p in partpreset.disponibles(fmt)])
	def _particle_texture(self):
		if self.pck is _A or len(self.pck.entries)<=PART_ENTRY:return
		A=self.pck.entries[PART_ENTRY].data;bt3=self.formato==formato.BT3;B=ctex.parse(A,0)if bt3 else atex.parse(A)
		if not B:return
		return(ctex.decode if bt3 else textures.decode)(A,B[0])[0]
	def _on_spawn_selection(self,hay):
		if hay and self._sel_keys:self._set_selection([])
	def _on_spawn_edited(self,cambios):
		B=cambios;e=self._mapd_entry()
		if e is _A or self._block_edit():self._sync_particles();self._sync_clouds();return
		antes=self._snap([e.index]);C=e.data
		for(A,pos,D)in B:C=mapd.set_spawn(C,A,geometry.to_game(pos),geometry.to_game(D))
		self.pck.set_entry(e.index,C);self._sync_spawns()
		if len(B)==1:A=B[0][0];E=_tr(mapd.NOMBRES_SPAWN[A])if A<len(mapd.NOMBRES_SPAWN)else _tr('punto {0}').format(A);self._commit(_tr('mover la aparición de {0}').format(E),antes)
		else:self._commit(_tr('mover {0} puntos de aparición').format(len(B)),antes)
	def _sync_ground(self,mp):
		A=[]
		if mp is not _A:
			for(B,tris)in collision.existing_by_flag(mp).items():A+=[tuple(scene.conv(*v)for v in t)for t in tris]
		self.gl.set_ground_soup(A)
	def _sync_spawns(self):
		e=self._mapd_entry();B=[]
		for A in mapd.spawns(e.data)if e is not _A else[]:B.append({_Ad:A[_Ad],_E:A[_E],_H:geometry.to_view(A[_H]),'mira':geometry.to_view(A['mira'])})
		self.gl.set_spawns(B)
	def _sync_particles(self):
		self._sync_spawns();bt3=self.formato==formato.BT3;e=self._mapd_entry();info=mapd.particles(e.data)if e is not _A else _A
		if info is not _A:info['rayos']=not bt3 and self._entry_size(13)>0;info['agua']=not bt3 and self._entry_size(17)>0;info[_O]=mapd.height(e.data)or _D
		self.tabs.setTabVisible(TAB_PART,info is not _A);self.part_tab.load(info,self._particle_texture(),not self.secondary_active());self.gl.set_particles(info,self._particle_texture());A=self._info_salpicadura()if bt3 else _A;B=self._texturas_salpicadura(bt3);self.part_tab.load_salpicadura(A,not self.secondary_active(),B[3]if len(B)>3 else _A);self.gl.splash_info=A;self.gl.inmersion=_A
		if A and A.get(_v):C=A[_v];self.gl.inmersion={_O:A.get(_O,_D),_V:tuple(v/255. for v in C[:3])}
		self.gl.set_splash_textures(B);self._sync_geiser(bt3,B);self._sync_tormenta(bt3);self._sync_lluvia(bt3);self._sync_sfx()
	def _sync_geiser(self,bt3,imgs):
		A=imgs;B=_L
		if bt3 and self.pck is not _A and len(self.pck.entries)>ENTRADA_MEF:B=self.pck.entries[ENTRADA_MEF].data
		self._mef=mef3.parse(B)if mef3.valid(B)else _A;C,D=[],[]
		if self._mef is not _A:
			for e in self._mef.emisores:C.append({'tipo':mef3.NOMBRES[e.seccion],'orden':e.index,_AV:e.radio,_O:e.altura,_r:e.velocidad,_H:e.pos,_V:e.color});D.append({_H:scene.conv(*e.pos),_AV:e.radio,_O:e.altura,_r:e.velocidad,'tipo':e.seccion,_V:mef3.color_rgba(e)})
		self.part_tab.load_geiser(C,not self.secondary_active(),A[1]if len(A)>1 else _A);self.gl.set_geiser(D,A)
	def _sync_lluvia(self,bt3):info=_A if bt3 else self._info_lluvia();self.part_tab.load_lluvia(info,not self.secondary_active(),self._presets_cache['Lluvia'][_AK][0]if info and info[_Q]else _A)
	def _on_lluvia_velocidad(self,valor):
		A=valor
		if self.map is _A or self._block_edit():return
		B=lluvia.partes(self.map)
		if not B:return
		antes=self._snap([self.map_entry.index]);C=lluvia.set_velocidad(self.map.data,B,A)
		if C==self.map.data:return
		self.map.data=C
		for p in B:p.anim=bma7.anim_word(A,A)
		self.pck.set_entry(self.map_entry.index,self.map.data);self.gl._anim_any=any(A.part.anim for A in self.scene.draws);self.gl.update();self._commit(_tr('velocidad de la lluvia'),antes);self.status.setText(_tr('La lluvia cae a velocidad {0}').format(A))
	def _on_remove_lluvia(self):
		if self.map is _A or self._block_edit():return
		A=lluvia.partes(self.map)
		if not A:return
		if QMessageBox.question(self,_tr('Quitar la lluvia'),_tr('Se borran los planos de lluvia del mapa.\n\n¿Continuar?'),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		claves=[(lluvia.GRUPO,p.index)for p in A]
		try:C=builder.delete(self.map,claves)
		except Exception as exc:marca.error(self,_tr(_A8),str(exc));return
		D=set(claves);mapa={}
		for(g,E)in enumerate(self.map.groups):
			B=0
			for i in range(len(E.parts)):
				if(g,i)in D:mapa[g,i]=_A;B+=1
				else:mapa[g,i]=g,i-B
		self._rebuild_map(C,_tr('quitar la lluvia'),seleccion=[],mapa=mapa);self.status.setText(_tr('Lluvia quitada'))
	def _sync_tormenta(self,bt3):info=self._info_tormenta()if bt3 else _A;A=self._texturas_tormenta()if info and info[_Q]else[];self.part_tab.load_tormenta(info,not self.secondary_active(),A[0]if A else _A);self.gl.set_tormenta(info,A)
	def _on_tormenta(self,rayos):
		A=rayos;info=self._info_tormenta()
		if info is _A or not info[_Q]or self._block_edit():return
		antes=self._snap([ENTRADA_TORMENTA])
		try:self.pck.set_entry(ENTRADA_TORMENTA,tormenta3.construir(bool(A)))
		except Exception as exc:marca.error(self,_tr('No se pudo cambiar la tormenta'),str(exc));self._sync_particles();return
		self._commit(_tr('encender los rayos')if A else _tr('apagar los rayos'),antes);self._reload_special();self._sync_particles();self.status.setText(_tr('Rayos encendidos')if A else _tr('Rayos apagados: solo cae lluvia'))
	def _add_tormenta_bt3(self):
		antes=self._snap([ENTRADA_TORMENTA])
		try:self.pck.set_entry(ENTRADA_TORMENTA,tormenta3.construir(_B))
		except Exception as exc:marca.error(self,_tr(_s),str(exc));return
		self._commit(_tr('añadir la tormenta'),antes);self._show_ambient();self._reload_special();self._sync_particles();self.status.setText(_tr('Tormenta añadida'))
	def _on_remove_tormenta(self):
		if self.pck is _A or self._block_edit():return
		if QMessageBox.question(self,_tr('Quitar la tormenta'),_tr(_Aw),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		antes=self._snap([ENTRADA_TORMENTA]);self.pck.set_entry(ENTRADA_TORMENTA,_L);self._commit(_tr('quitar la tormenta'),antes);self._show_ambient();self._reload_special();self._sync_particles();self.status.setText(_tr('Tormenta quitada'))
	def _on_geiser_edit(self,datos):
		A=datos
		if self._mef is _A or self._block_edit():return
		i=int(A[_Ad])
		if not 0<=i<len(self._mef.emisores):return
		e=self._mef.emisores[i];antes=self._snap([ENTRADA_MEF]);e.radio=float(A[_AV]);e.altura=float(A[_O]);e.velocidad=float(A[_r]);e.pos=tuple(float(v)for v in A[_H]);e.color=tuple(int(A)for A in A[_V]);self.pck.set_entry(ENTRADA_MEF,mef3.build(self._mef));self._commit(_tr('cambiar un géiser'),antes);self._sync_particles()
	def _on_part_capa(self,_fila):self.gl.geiser_pick=self.tabs.currentIndex()==TAB_PART and self.part_tab._pagina()==_AS;self.gl.update()
	def _on_geiser_click(self,x,y,suma):
		i=self.gl.geiser_at(x,y);A=self.part_tab.gei_seleccionados()
		if i<0:B=A if suma else[]
		elif suma:B=[k for k in A if k!=i]if i in A else A+[i]
		else:B=[i]
		self.part_tab.seleccionar_gei(sorted(B));self.gl.set_geiser_selection(sorted(B))
	def _start_geiser_transform(self):
		A=self.part_tab.gei_seleccionados()
		if self._mef is _A or not A or self._block_edit():return
		base={i:np.asarray(self.gl._geiser[i][_H],dtype=np.float64)for i in A if i<len(self.gl._geiser)}
		if not base:return
		B=np.asarray(list(base.values()));C=(B.min(axis=0)+B.max(axis=0))*.5;self._gei_geo={_N:base,_A4:tuple(float(v)for v in C),_K:_A};self.gl.transform_pivot=self._gei_geo[_A4];self.gl.setFocus()
		if not self.gl.start_transform(_J):self._gei_geo=_A
	def _on_geiser_transform(self,mode,value):
		A=self._gei_geo;B=geometry.matrix(mode,value,A[_A4]);A[_K]=B
		for(i,base)in A[_N].items():self.gl._geiser[i][_H]=tuple(geometry.apply_view(base[_A,:],B)[0])
		self.gl.update();C=_A0[self.gl.taxis]if self.gl.taxis is not _A else _tr(_A1);self.status.setText(_tr(_Bj).format(_tr(_A2),C,len(A[_N])))
	def _end_geiser_transform(self,aplicado):
		A,self._gei_geo=self._gei_geo,_A
		if A is _A:return
		if not aplicado or A[_K]is _A:
			for(i,base)in A[_N].items():self.gl._geiser[i][_H]=tuple(base)
			self.gl.update();self.status.setText(_tr(_AX));return
		antes=self._snap([ENTRADA_MEF])
		for i in A[_N]:
			if i<len(self._mef.emisores):self._mef.emisores[i].pos=tuple(float(v)for v in geometry.to_game(self.gl._geiser[i][_H]))
		self.pck.set_entry(ENTRADA_MEF,mef3.build(self._mef));self._commit(_tr('mover {0} emisores').format(len(A[_N])),antes);self._sync_particles()
	def _on_geiser_add(self,seccion):
		if self._mef is _A or self._block_edit():return
		antes=self._snap([ENTRADA_MEF]);B=self.scene.center if self.scene is not _A else(_D,_D,_D);A=list(self._mef.emisores);A.append(mef3.plantilla(int(seccion),tuple(geometry.to_game(B))));self.pck.set_entry(ENTRADA_MEF,mef3.reconstruir(A));self._commit(_tr('añadir un emisor'),antes);self._sync_particles()
	def _on_geiser_del(self,indice):
		if self._mef is _A or self._block_edit():return
		i=int(indice)
		if not 0<=i<len(self._mef.emisores)or len(self._mef.emisores)<2:return
		antes=self._snap([ENTRADA_MEF]);A=[e for(k,e)in enumerate(self._mef.emisores)if k!=i];self.pck.set_entry(ENTRADA_MEF,mef3.reconstruir(A));self._commit(_tr('quitar un emisor'),antes);self._sync_particles()
	def _on_remove_geiser(self):
		if self._mef is _A or self._block_edit():return
		if QMessageBox.question(self,_tr('Quitar los géiseres'),_tr(_Aw),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		antes=self._snap([ENTRADA_MEF,ENTRADA_EFECTO]);self.pck.set_entry(ENTRADA_MEF,mef3.vacio());self.pck.set_entry(ENTRADA_EFECTO,_L);self._commit(_tr('quitar los géiseres'),antes);self._reload_special();self._sync_particles();self.status.setText(_tr('Géiseres quitados'))
	def _add_geiser_bt3(self):
		e=self._mapd_entry();A=partpreset.ranuras_geiser()
		if A is _A:marca.error(self,_tr(_s),_tr(_Ae));return
		antes=self._snap([ENTRADA_MEF,ENTRADA_EFECTO,e.index])
		try:self.pck.set_entry(ENTRADA_EFECTO,ctex.banco([ctex.nueva(w,A,partpreset.COLORES_BT3,B.resize((w,A)))for(B,w,A)in A],acumular=_C,base=ctex.BASE_EFECTO));B=self.scene.center if self.scene is not _A else(0,0,0);radio=float(self.scene.radius)if self.scene is not _A else 5e2;pos=geometry.to_game(B);self.pck.set_entry(ENTRADA_MEF,mef3.nuevo([(0,pos,radio*.06,radio*.5,.1,(100,20,30),(255,180,134,120))]));self.pck.set_entry(e.index,mapd.set_ambient_bit(e.data,mapd.SPLASH_BIT,_C))
		except Exception as exc:marca.error(self,_tr(_s),str(exc));return
		self._commit(_tr('añadir los géiseres'),antes);self._reload_special();self._sync_particles();self._sync_agua();self.status.setText(_tr('Géiseres añadidos'))
	def _texturas_salpicadura(self,bt3):
		if not bt3:B=self._particle_texture();return[B]if B is not _A else[]
		A=self.pck.entries[ENTRADA_EFECTO].data if self.pck is not _A and len(self.pck.entries)>ENTRADA_EFECTO else _L
		if not A:return[]
		return[ctex.decode(A,t,sangrar=_C)[0]for t in ctex.parse(A,0)]
	def _sync_sfx(self):
		e=self._mapd_entry();info=mapd.ambient_sound(e.data,self.formato==formato.BT3)if e is not _A else _A
		if info is not _A and not info[_Q]:self._sfx_apagado=info[_Ad]
		self.tabs.setTabVisible(TAB_SFX,_B);self.sfx_tab.load(info,not self.secondary_active());self.sfx_tab.load_sfx(self.sfx,self._sfx_nombre(),self._sfx_sucio);self._sfx_vista()
	def _sfx_nivel(self):info=self.sfx_tab.info;return info[_AY]if info and info[_Q]else'alto'
	def _sfx_vista(self,_on=_A):
		A=self.tabs.currentIndex()==TAB_SFX and self.sfx_tab.vista_activa()and self.sfx is not _A
		if not A:self.audio.parar();return
		a=self.sfx.ambiente()
		try:self.audio.bucle(a[_X],a[_t],'amb',self._sfx_nivel())
		except Exception as exc:self.audio.parar();self.status.setText(_tr('No se pudo escuchar el ambiente: {0}').format(exc))
	def _dest_play(self,reproduciendo):
		if reproduciendo and self._dest_t>=_D:self._dest_sonido(_B)
	def _dest_sonido(self,reproduciendo):
		if self.sfx is _A or not reproduciendo:return
		a=self.sfx.audios[sfxpak.ROMPER]
		try:self.audio.una_vez(a[_X],a[_t],'romper',GOLPE)
		except Exception as exc:self.status.setText(_tr('No se pudo reproducir el sonido: {0}').format(exc))
	def _dest_reloj(self,t):
		A=self._dest_t<_D<=t;self._dest_t=t
		if A:self._dest_sonido(self.destruct_tab.clock.playing)
	def _sfx_nombre(self):return os.path.basename(self.sfx.path)if self.sfx is not _A else''
	def _sfx_modulo(self):return sfx3 if self.formato==formato.BT3 else sfxpak
	def _sfx_filtro(self):return _tr('SFX (*.PCK2 *.pck2);;Todos (*)')if self.formato==formato.BT3 else _tr('SFX (*.PCK1 *.pck1 *.pak *.PAK);;Todos (*)')
	def _port_destino(self):return formato.TTT if self.formato==formato.BT3 else formato.BT3
	def _port_abrir_receptor(self,ruta=''):
		C='receptor';A=ruta;destino=self._port_destino();B=destino==formato.BT3
		if not A:
			A,E=QFileDialog.getOpenFileName(self,_tr('Abrir mapa receptor de BT3')if B else _tr('Abrir mapa receptor de TTT'),rutas.inicial(C),_Ax if B else _Ay)
			if not A:return
		rutas.recordar(C,A)
		try:fmt,D,F,mapa=formato.abrir(A)
		except Exception as exc:marca.error(self,_tr('No se pudo abrir el receptor'),str(exc));return
		if fmt!=destino:marca.error(self,_tr('El receptor debe ser un mapa de BT3')if B else _tr('El receptor debe ser un mapa de TTT'),A);return
		self.receptor={'ruta':A,'pck':D,'mapa':mapa,_E:os.path.basename(A)};self.port_tab.set_receptor(self.receptor[_E]);self.status.setText(_tr('Receptor cargado: {0}').format(self.receptor[_E]));self._port_estimar(self.port_tab.ajustes())
	def _port_cerrar_receptor(self):self.receptor=_A;self.port_tab.set_receptor('');self.port_tab.set_presupuesto(_A)
	def _port_listo(self):return self.receptor is not _A and self.map is not _A and self.formato in(formato.BT3,formato.TTT)
	def _port_resaltar(self,indices):
		if self.map is _A or self.tabs.currentIndex()!=TAB_PORT:return
		B=set(indices or());claves=[k for A in getattr(self,_U,_A)or()if A.index in B for C in A.states for k in C.keys];self._set_selection([k for k in claves if k in self.scene.by_part])
	def _port_estimar(self,ajustes=_A):
		if not self._port_listo():self.port_tab.set_presupuesto(_A);return
		self._port_ultimo=_A
	def _port_paso(self,texto,n):A=texto;self.port_tab.set_progreso(n,A);self.status.setText(f"{n} %  {A}");QApplication.processEvents()
	def _port_ejecutar(self,ajustes):
		G='caras_estaticas';F='camaras'
		if not self._port_listo():marca.error(self,_tr(_Bm),'');return
		B=self._port_destino()==formato.BT3;destino,O=QFileDialog.getSaveFileName(self,_tr('Guardar mapa porteado'),rutas.inicial(_AI,self.receptor[_E]),_Ax if B else _Ay)
		if not destino:return
		rutas.recordar(_AI,destino);H=open(self.receptor['ruta'],'rb').read();I=Pck2 if B else Pck1;A=I.from_bytes(H,self.receptor[_E]);self.port_tab.set_progreso(0,_tr('preparando'));base=bma3.parse(A.find_map().data)if B else bma7.parse(A.find_map().data);J=porte.ejecutar_inverso if B else porte.ejecutar
		try:extra={'pck_destino':A};K,E,info=J(self.map,self.pck,base,A.entries[1].data,ajustes,self._port_paso,**extra)
		except Exception as exc:self.port_tab.set_progreso(_A);marca.error(self,_tr('No se pudo portear el mapa'),str(exc));return
		if E is not _A:A.set_entry(1,E)
		for(L,M)in(info.get('entradas')or{}).items():A.set_entry(int(L),M)
		A.set_entry(A.find_map().index,K);self._port_paso(_tr('guardando el archivo'),99);crudo=A.rebuild(firma=FIRMA_PCK1)
		with open(destino,'wb')as N:N.write(crudo)
		self.port_tab.set_progreso(_A);D=1e2*len(crudo)/float(formato.LIMITE[formato.BT3 if B else formato.TTT]);C=_tr('{0} partes, {1} texturas, {2} caras de colisión, {3} capas de agua, {4} objetos. {5:,} bytes.').format(info[_A5],info[_AZ],info['caras'],info['capas_agua'],info.get(_At,0),len(crudo))
		if info.get(_U):C+=' '+_tr('{0} destructibles con {1} caras propias.').format(info[_U],info.get('caras_destruct',0))
		if info.get(F):C+=' '+_tr('{0} cámaras.').format(info[F])
		if info.get(G):C+=' '+_tr('{0} caras de los objetos que no se destruyen.').format(info[G])
		self.port_tab.set_presupuesto({'porcentaje':D,'texto':C})
		if D>1e2:marca.aviso(self,_tr('El mapa porteado supera el límite'),_tr('{0:.1f} % del tope: baja texturas o colisión.').format(D))
		else:self.status.setText(_tr('Mapa porteado en {0}').format(destino));marca.info(self,_tr('Mapa porteado'),_tr('Guardado en {0}\n\n{1}\n\nOcupa el {2:.1f} % del tope del juego.').format(destino,C,D))
	CARPETA_LOTE='Mapas porteados'
	def _port_lote(self,ajustes):
		J='\n';C=ajustes
		if not self._port_listo():marca.error(self,_tr(_Bm),'');return
		B=self._port_destino()==formato.BT3;origen=formato.TTT if B else formato.BT3;F,Z=QFileDialog.getOpenFileNames(self,_tr('Elegir los mapas a portear'),rutas.inicial(_AI),_Ay if B else _Ax)
		if not F:return
		G=QFileDialog.getExistingDirectory(self,_tr('Elegir dónde guardar el lote'),rutas.inicial(_AI))
		if not G:return
		rutas.recordar(_AI,G);H=os.path.join(G,self.CARPETA_LOTE)
		try:os.makedirs(H,exist_ok=_B)
		except Exception as exc:marca.error(self,_tr('No se pudo crear la carpeta'),str(exc));return
		C=dict(C or{});C['destructibles_elegidos']=_A;ext='.PCK2'if B else'.PCK1';N=open(self.receptor['ruta'],'rb').read();O=Pck2 if B else Pck1;P=porte.ejecutar_inverso if B else porte.ejecutar;D,I=[],[];total=len(F)
		for(n,K)in enumerate(F):
			E=os.path.splitext(os.path.basename(K))[0];Q=1e2*n/total
			def R(_txt,pct,_b=Q,_n=E,_i=n+1):self._port_paso(_tr('Mapa {0} de {1}: {2}').format(_i,total,_n),int(_b+pct/float(total)))
			try:
				fmt,S,a,T=formato.abrir(K)
				if fmt!=origen:raise ValueError(_tr('no es un mapa del juego de origen'))
				A=O.from_bytes(N,self.receptor[_E]);base=bma3.parse(A.find_map().data)if B else bma7.parse(A.find_map().data);U,L,info=P(T,S,base,A.entries[1].data,C,R,pck_destino=A)
				if L is not _A:A.set_entry(1,L)
				for(V,W)in(info.get('entradas')or{}).items():A.set_entry(int(V),W)
				A.set_entry(A.find_map().index,U);crudo=A.rebuild(firma=FIRMA_PCK1)
				with open(os.path.join(H,E+ext),'wb')as X:X.write(crudo)
				Y=1e2*len(crudo)/float(formato.LIMITE[formato.BT3 if B else formato.TTT]);D.append(_tr('{0}: {1:,} bytes, {2:.0f} % del tope').format(E,len(crudo),Y))
			except Exception as exc:I.append(f"{E}: {exc}")
		self.port_tab.set_progreso(_A);M=J.join(D)
		if I:M+='\n\n'+_tr('No se pudieron portear:')+J+J.join(I)
		self.status.setText(_tr('Lote terminado: {0} de {1}').format(len(D),total));marca.info(self,_tr('Lote terminado'),_tr('{0} de {1} mapas en {2}\n\n{3}').format(len(D),total,H,M))
	def _sfx_abrir(self,ruta=''):
		A=ruta
		if not A:
			A,B=QFileDialog.getOpenFileName(self,_tr('Abrir SFX del mapa'),rutas.inicial('sfx'),self._sfx_filtro())
			if not A:return
		rutas.recordar('sfx',A)
		try:self.sfx=self._sfx_modulo().SfxPak.load(A)
		except Exception as exc:self.sfx=_A;marca.error(self,_tr('No se pudo abrir el SFX'),str(exc));self._sync_sfx();return
		self._sfx_sucio=_C;self._sync_sfx();self.status.setText(_tr('{0} · {1} audios').format(os.path.basename(A),len(self.sfx.audios)))
	def _sfx_cerrar(self):
		if self.sfx is not _A and self._sfx_sucio and QMessageBox.question(self,_tr('Cerrar el SFX'),_tr('Hay cambios sin guardar en el SFX.\n\n¿Cerrarlo igualmente?'),QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes:return
		self.sfx=_A;self._sfx_sucio=_C;self._sync_sfx();self.status.setText(_tr('SFX cerrado'))
	def _sfx_guardar(self,como=_C):
		if self.sfx is _A:return
		destino=self.sfx.path
		if como or not destino:
			destino,B=QFileDialog.getSaveFileName(self,_tr('Guardar el SFX'),rutas.inicial('sfx',self._sfx_nombre()),self._sfx_filtro())
			if not destino:return
			rutas.recordar('sfx',destino)
		try:A=self.sfx.save(destino)
		except Exception as exc:marca.error(self,_tr(_A9),str(exc));return
		self._sfx_sucio=_C;self._sync_sfx();self.status.setText(_tr('SFX guardado · {0:,} bytes').format(A))
	def _sfx_audio(self,indice):
		A=indice
		if self.sfx is _A or not 0<=A<len(self.sfx.audios):return
		return self.sfx.audios[A]
	def _sfx_reproducir(self,indice):
		A=indice;a=self._sfx_audio(A)
		if a is _A:return
		if not a[_X]:self.status.setText(_tr('{0} está vacío').format(a[_E]));return
		try:destino=os.path.join(tempfile.gettempdir(),f"bma7_sfx_{A+1}.wav");vagtool.a_wav(a[_X],a[_t],destino,f"{A+1}");self.audio.una_vez(a[_X],a[_t],f"{A+1}")
		except Exception as exc:marca.error(self,_tr('No se pudo reproducir'),str(exc));return
		self.status.setText(_tr('Reproduciendo {0}').format(a[_E]))
	def _sfx_exportar(self,indice):
		A=indice;a=self._sfx_audio(A)
		if a is _A:return
		base=f"{A+1}-{a[_E].lower().replace(" ","_")}.wav";destino,C=QFileDialog.getSaveFileName(self,'Exportar el audio',rutas.inicial(_Af,base),_tr('WAV (*.wav);;VAG (*.vag)'))
		if not destino:return
		rutas.recordar(_Af,destino)
		try:
			if destino.lower().endswith('.vag'):
				with open(destino,'wb')as B:B.write(vagtool.envolver(a[_X],a[_t],f"{A+1}"))
			else:vagtool.a_wav(a[_X],a[_t],destino,f"{A+1}")
		except Exception as exc:marca.error(self,_tr(_AQ),str(exc));return
		self.status.setText(_tr('{0} exportado').format(a[_E]))
	def _sfx_reemplazar(self,indice,ruta=''):
		B=indice;A=ruta;a=self._sfx_audio(B)
		if a is _A:return
		if not A:
			A,D=QFileDialog.getOpenFileName(self,f"Reemplazar {a[_E]}",rutas.inicial(_Af),_tr('Audio (*.wav *.vag);;Todos (*)'))
			if not A:return
			rutas.recordar(_Af,A)
		try:C,frecuencia=vagtool.importar(A,como_ambiente=B==sfxpak.AMBIENTE,frecuencia=a[_t]or _A);self.sfx.set_audio(B,C,frecuencia)
		except Exception as exc:marca.error(self,_tr(_j),str(exc));return
		self._sfx_sucio=_B;self._sync_sfx();self.status.setText(_tr('{0} reemplazado · {1:,} bytes').format(a[_E],len(C)))
	def _on_sfx(self,datos):
		A=datos;e=self._mapd_entry()
		if e is _A or self._block_edit():self._sync_sfx();return
		B=mapd.set_ambient_sound(e.data,A[_Q],A[_AY],self._sfx_apagado,self.formato==formato.BT3)
		if B==e.data:return
		self._write_mapd(B,'sonido ambiental');self._sync_sfx();self.status.setText(_tr('Sonido ambiental activado')if A[_Q]else _tr('Sonido ambiental desactivado'))
	def _on_add_particles(self,nombre,variante=0):
		J='bit';D=variante;A=nombre;e=self._mapd_entry()
		if e is _A or self._block_edit():return
		if self.formato==formato.BT3 and A=='Salpicadura':self._add_salpicadura_bt3(D);return
		if self.formato==formato.BT3 and A=='Géiseres':self._add_geiser_bt3();return
		if self.formato==formato.BT3 and A=='Tormenta':self._add_tormenta_bt3();return
		if self.formato==formato.TTT and A=='Lluvia':self._on_rain();return
		p=partpreset.preset(A);E=partpreset.imagen(A,D)
		if p is _A or E is _A:return
		bt3=self.formato==formato.BT3;w,G=E.size;H=partpreset.COLORES_BT3 if bt3 else partpreset.colores(A,D);F=partpreset.valores(A,D,self.formato);C=_A if bt3 else partpreset.sistema(A);I=[]if bt3 else partpreset.entradas_sistema();antes=self._snap([e.index,PART_ENTRY]+I)
		try:
			if bt3:self.pck.set_entry(PART_ENTRY,ctex.banco([ctex.nueva(w,G,H,E)]))
			else:self.pck.set_entry(PART_ENTRY,atex.build(w,G,H,E,0))
			B=mapd.set_particles(e.data,F[_A3],F['size'],_B,F[_Az])
			for K in I:self.pck.set_entry(K,_L)
			if not bt3:B=mapd.set_ambient_bit(B,mapd.SPLASH_BIT,_C)
			if C:
				self.pck.set_entry(C['entrada'],atex.blank(*C['medida'],16,0,C.get(_AU,0)))
				if _O in C:B=mapd.set_height(B,C[_O])
				if J in C:B=mapd.set_ambient_bit(B,mapd.SPLASH_VETO,_C);B=mapd.set_ambient_bit(B,C[J],_B)
			self.pck.set_entry(e.index,B)
		except Exception as exc:marca.error(self,_tr(_s),str(exc));return
		self._commit(_tr('añadir partículas de {0}').format(A.lower()),antes);self._show_ambient();self._reload_special();self._sync_particles();self._sync_clouds();self._sync_barrier();aviso=_tr(' · la barrera del mapa deja de verse en el juego')if self._rayos_activos()else'';self.status.setText(_tr('Partículas de {0} añadidas{1}').format(_tr(A),aviso))
	def _add_salpicadura_bt3(self,variante):
		e=self._mapd_entry();B=partpreset.ranuras_salpicadura(variante)
		if B is _A:marca.error(self,_tr(_s),_tr(_Ae));return
		antes=self._snap([e.index,ENTRADA_EFECTO])
		try:
			C=ctex.banco([ctex.nueva(w,A,partpreset.COLORES_EFECTO,B.resize((w,A)))for(B,w,A)in B],acumular=_C,base=ctex.BASE_EFECTO);self.pck.set_entry(ENTRADA_EFECTO,C);A=mapd.set_ambient_bit(e.data,mapd.SPLASH_BIT,_B)
			if not mapd.height(e.data):A=mapd.set_height(A,self._altura_agua_sugerida())
			self.pck.set_entry(e.index,A)
		except Exception as exc:marca.error(self,_tr(_s),str(exc));return
		self._commit(_tr('añadir la salpicadura'),antes);self._agua_clave=_A;self._show_ambient();self._reload_special();self._sync_particles();self._sync_agua();self.status.setText(_tr('Salpicadura añadida'))
	def _altura_agua_sugerida(self):return ALTURA_AGUA_DEFECTO
	def _on_remove_salpicadura(self):
		e=self._mapd_entry()
		if e is _A or self._block_edit():return
		if QMessageBox.question(self,_tr('Quitar la salpicadura'),_tr(_Aw),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		antes=self._snap([e.index,ENTRADA_EFECTO]);self.pck.set_entry(ENTRADA_EFECTO,_L);self.pck.set_entry(e.index,mapd.set_ambient_bit(e.data,mapd.SPLASH_BIT,_C));self._commit(_tr('quitar la salpicadura'),antes);self._agua_clave=_A;self._show_ambient();self._reload_special();self._sync_particles();self._sync_agua();self.status.setText(_tr('Salpicadura quitada'))
	def _on_remove_particles(self):
		e=self._mapd_entry()
		if e is _A or self._block_edit():return
		if QMessageBox.question(self,_tr('Quitar partículas'),_tr('Se apaga el efecto y se borra su textura del mapa.\n\n¿Continuar?'),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		bt3=self.formato==formato.BT3;info=mapd.particles(e.data);B=[]if bt3 else partpreset.entradas_sistema();antes=self._snap([e.index,PART_ENTRY]+B);self.pck.set_entry(PART_ENTRY,_L)
		for C in B:self.pck.set_entry(C,_L)
		A=mapd.set_particles(e.data,info[_A3],info['size'],_C,info[_Az])
		if not bt3:A=mapd.set_ambient_bit(A,mapd.SPLASH_BIT,_C)
		self.pck.set_entry(e.index,A);self._commit(_tr('quitar las partículas'),antes);self._show_ambient();self._reload_special();self._sync_particles();self._sync_clouds();self._sync_barrier();self.status.setText(_tr('Partículas quitadas'))
	def _entry_size(self,indice):
		A=indice
		if self.pck is _A or A>=len(self.pck.entries):return 0
		return self.pck.entries[A].size
	def _on_particles(self,info):
		e=self._mapd_entry()
		if e is _A or self._block_edit():return
		A=mapd.set_particles(e.data,info[_A3],info['size'],info[_Q],info[_Az])
		if _O in info:A=mapd.set_height(A,info[_O])
		if A==e.data:return
		self._write_mapd(A,'partículas de ambiente');self._show_ambient();self._sync_particles();self._sync_clouds();self.status.setText(_tr('Partículas de ambiente actualizadas'))
	def _write_mapd(self,nuevo,label='editar el ambiente'):
		e=self._mapd_entry()
		if e is _A:return
		antes=self._snap([e.index]);self.pck.set_entry(e.index,nuevo);self._commit(label,antes)
	def _sync_mapd_ui(self):e=self._mapd_entry();A=e.data if e is not _A else _A;bt3=self.formato==formato.BT3;self.props.show_destruction(mapd.destruction(A)if bt3 and A is not _A else _A,mapd.DESTINOS_BT3 if bt3 and A is not _A else());self.props.show_light(mapd.light_angles(A)if A is not _A else _A);self._sync_sun()
	def _sync_sun(self):e=self._mapd_entry();self.gl.set_sun(mapd.sun_view_dir(e.data)if e is not _A else _A)
	def _on_destruction(self,valor):
		A=valor;e=self._mapd_entry()
		if e is _A or self._block_edit():self._sync_mapd_ui();return
		B=mapd.set_destruction(e.data,A)
		if B==e.data:return
		self._write_mapd(B,_tr('cambiar la destrucción del mapa'));C=dict(mapd.DESTINOS_BT3).get(A);self.status.setText(_tr('Al destruirse: {0}').format(_tr(C)if C else A))
	def _on_light(self,giro,altura):
		e=self._mapd_entry()
		if e is _A or self._block_edit():self._sync_mapd_ui();return
		try:A=mapd.set_light_angles(e.data,giro,altura)
		except ValueError:return
		if A==e.data:return
		self._write_mapd(A,_tr('mover la luz del mapa'));self._sync_sun();self.status.setText(_tr('Luz del mapa actualizada'))
	def _sync_opacidad(self):
		A,C=self.doc_scene(),self.doc_map();D=A is not _A and C is not _A and self.formato!=formato.BT3 and bool(self._sel_keys)
		if not D:self.props.show_opacidad(_A,_C);return
		B=vpaint.vertices_de(A,self._sel_keys);self.props.show_opacidad(vpaint.alfa_en(A,B),bool(len(B)))
	def _on_opacidad(self,keys,alfa):
		if self.map is _A or self.scene is _A or self._block_edit():return
		if self.formato==formato.BT3:return
		claves=[k for k in keys or self._sel_keys];A=vpaint.vertices_de(self.scene,claves)
		if not len(A):return
		antes=self._snap([self.map_entry.index]);B=vpaint.opacidad(self.scene,A,alfa);self.map.data=self._codec().set_vertex_colors(self.map.data,B);self.pck.set_entry(self.map_entry.index,self.map.data);scene.refrescar_alpha(self.scene,[self.scene.by_part[k]for k in claves if k in self.scene.by_part]);self.gl.refresh_colors();self._commit(_tr('opacidad de las partes'),antes);self._sync_opacidad();self.status.setText(_tr('Opacidad aplicada a {0} vértices').format(len(A)))
	def _on_tint(self,slot,word,rgba):
		e=self._mapd_entry()
		if e is not _A:self._write_mapd(mapd.set_color(e.data,slot,rgba,word),'color de polvo');self._show_ambient();self.status.setText(_tr('Color de polvo actualizado'))
	def _on_limits(self,values):
		if self.map is _A or len(self.map.limits)<3 or self._block_edit():return
		antes=self._snap([self.map_entry.index])
		try:self.map.data=self._codec().set_limits(self.map.data,values)
		except Exception as exc:self.status.setText(str(exc));return
		self.map.limits=list(values);self.pck.set_entry(self.map_entry.index,self.map.data);scene.rebuild_limits(self.scene,self.map);self.gl.reload_lines();self._sync_barrier();self._commit(_tr('cambiar los límites'),antes)
	def _cargar_colision_del_mapa(self,mp,colisor=_A):
		B=dict((colisor or self._colisor()).SURFACES)
		for(A,tris)in sorted(collision.existing_by_flag(mp).items()):etiqueta=B.get(A,_tr('tipo {0}').format(f"{A:#04x}"));self.coll_tab.add_mesh(_tr('Colisión del mapa · {0}').format(_tr(etiqueta).lower()),[tuple(scene.conv(*v)for v in t)for t in tris],surface=A,numbered=_C,user=_C)
	def _colision_conservada(self,superficies):
		D=superficies
		if not D:return[],[],[],[]
		I,J,K,E=collision.existing_mesh(self.map);A=[i for(i,x)in enumerate(E)if x&255 in D]
		if not A:return[],[],[],[]
		F={};C,G=[],[]
		for i in A:
			H=[]
			for v in J[i]:
				B=F.get(v)
				if B is _A:B=len(C);F[v]=B;C.append(I[v])
				H.append(B)
			G.append(tuple(H))
		return C,G,[K[i]for i in A],[E[i]for i in A]
	def _sin_apoyo(self,verts,faces,planes,flags,marca):
		A=faces;ref=self._malla_referencia()
		if ref is _A:return A,planes,flags,0
		F,G=ref;B=[i for(i,x)in enumerate(marca)if x];D=[A[i]for i in B];H,K,L,I=collision.apoyadas(verts,D,[planes[i]for i in B],_A,F,G);J={id(x)for x in H};E={i for(i,x)in zip(B,D)if id(x)not in J}
		if not E:return A,planes,flags,0
		C=[i for i in range(len(A))if i not in E];return[A[i]for i in C],[planes[i]for i in C],[flags[i]for i in C],I
	def _malla_referencia(self):
		clave=id(self.map)
		if getattr(self,'_ref_clave',_A)==clave:return self._ref_malla
		A=[p for g in self.map.groups for p in g.parts]
		if not A:self._ref_clave,self._ref_malla=clave,_A;return
		tris=collision.triangles_from_parts(A);self._ref_malla=collision.weld(tris,collision.tolerancia(tris));self._ref_clave=clave;return self._ref_malla
	def _nota_reduccion(self,error,tope,auto):
		if error<=_D:return''
		if auto:return _tr('\nReducida automáticamente a {0} caras para que quepa en el mapa, con un desvío de hasta {1:.0f} unidades.').format(tope,error)
		return _tr('\nReducida al tope de caras, con un desvío de hasta {0:.0f} unidades.').format(error)
	def _nota_sueltas(self,sueltas):
		A=sueltas
		if not A:return''
		return _tr('\nSe descartan {0} caras que quedaban colgando sobre el vacío.').format(A)
	def _nota_conservada(self,conservadas,nuevas):
		A=conservadas
		if not A:return''
		return _tr('\nSe conservan {0} caras del mapa sin tocar y se añaden {1}.').format(A,nuevas)
	def _tope_automatico(self):
		limite=formato.LIMITE.get(self.formato,0);base=getattr(self,_BN,0)
		if not limite or not base or base>=limite:return 0
		return max(200,int((limite-base)/BYTES_POR_CARA))
	def _on_bake(self,slope,detail,flat,height,compensar,paredes,todo=_C,tope=0):
		g='faces';M=flat;L=detail
		if self.map is _A:return
		auto=not tope
		if auto:tope=self._tope_automatico()
		V,N,W,O=self.coll_tab.grupos_horneado(todo)
		if not V and not N and not W and not O:marca.aviso(self,_tr(_BS),_tr(_BT));return
		B,A,planes,flags=[],[],[],[];P,X=[],[];Q=[];H=[]
		for(Y,Z)in((V,L),(N,L),(W,_D)):
			for(R,h)in Y.items():
				tris=[tuple(_to_game(v)for v in t)for t in h];tol=collision.tolerancia(tris);F,D=collision.weld(tris,tol);D,E=collision.filter_faces(F,D,_A,min_area=max(1e-06,tol*tol*.5),orient=_C);j=len(P);P.extend(F);X.extend(tuple(i+j for i in f)for f in D)
				if Z:D,E=collision.simplify(F,D,E,Z,orient=_C)
				H.append([R,F,D,E,Y is N])
		error=_D;a=sum(len(b[2])for b in H)
		if tope and a>tope:
			QApplication.setOverrideCursor(Qt.WaitCursor)
			for b in H:
				objetivo=max(4,int(round(tope*len(b[2])/a)))
				if len(b[2])<=objetivo:continue
				b[1],b[2],err=collision.decimar(b[1],b[2],objetivo=objetivo);b[3]=[collision.plane_of(b[1],f)for f in b[2]];b[2]=[f for(f,A)in zip(b[2],b[3])if A is not _A];b[3]=[A for A in b[3]if A is not _A];error=max(error,err)
			QApplication.restoreOverrideCursor()
		for(R,F,D,E,i)in H:S=len(B);B.extend(F);A.extend(tuple(i+S for i in f)for f in D);planes.extend(E);flags.extend(collision.flag_for(R,A,paredes)for A in E);Q.extend([i]*len(E))
		c=0
		if any(Q):A,planes,flags,c=self._sin_apoyo(B,A,planes,flags,Q)
		if not A and not O:marca.aviso(self,_tr(_AW),_tr(_BU));return
		I=_A
		if M:B,I=collision.flatten(B,A)
		if height:B=collision.offset(B,height);I=I+height if I is not _A else _A
		G=J=_D
		if not M:
			G=collision.sag(B,A,P,X,limit=max(2.,L*1.5))
			if compensar and G>.5:J=G;B=collision.offset(B,-G)
		if M or height or J:planes=[collision.plane_of(B,f)for f in A];A=[f for(f,A)in zip(A,planes)if A is not _A];flags=[A for(A,B)in zip(flags,planes)if B is not _A];planes=[A for A in planes if A is not _A]
		K=len(A);d,T,k,l=self._colision_conservada(O)
		if T:S=len(d);B=list(d)+list(B);A=list(T)+[tuple(i+S for i in f)for f in A];planes=list(k)+list(planes);flags=list(l)+list(flags)
		col=self._colisor();C=col.grid_from_map(self.map)or col.build_grid(B,A);m=collision.mesh_reach(B,A);U=_A;n=not(self.formato==formato.BT3 and C and C[0].get('existing'))
		if n and m>collision.grid_reach(C):
			lado=int(round(len(C)**.5));lado=lado if lado*lado==len(C)else col.GRID;K,U=col.scaled_grid(B,A,lado)
			if K is not _A:C=K
		C,e=collision.assign(C,B,A);f=sum(1 for A in C if A[g]);total=sum(len(A[g])for A in C)
		if not total:marca.aviso(self,_tr('Fuera de la rejilla'),_tr('Las piezas quedan fuera de la rejilla del mapa (±{0:.0f} unidades).').format(collision.grid_reach(C)));return
		aviso=''
		if U is not _A:aviso=f"\nLas piezas llegan más lejos que el suelo original: las celdas de colisión pasan de {collision.STEP:.0f} a {U*2:.0f} unidades para cubrir ±{collision.grid_reach(C):.0f}."
		elif e:aviso=f"\nAviso: {e} caras quedan fuera del suelo de colisión del mapa y puede que el juego no las detecte."
		extra='.'
		if J:extra=f", subida {J:.0f} u para compensar la simplificación."
		elif G>.5:extra=f".\nLa simplificación la hunde hasta {G:.0f} u en las zonas curvas; baja el ángulo o marca Compensar si te molesta."
		o=', '.join(f"{sum(1 for x in flags if x&255==s)} en {n.lower()}"for(s,n)in col.SURFACES if any(x&255==s for x in flags))
		if QMessageBox.question(self,_tr('Aplicar colisión'),_tr('Se escribirá un suelo de {0} caras{1}{2}\nSuperficies: {3}.\nRepartidas en {4} celdas, {5} referencias.\n\nReemplaza la colisión actual del mapa. ¿Continuar?').format(len(A),extra,aviso+self._nota_conservada(len(T),K)+self._nota_sueltas(c)+self._nota_reduccion(error,tope,auto),o,f,total),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		antes=self._snap([self.map_entry.index])
		if self.formato==formato.BT3:self.map.data=colision3.write(self.map,C,B,A,planes,flags)
		else:self.map.data=collision.write(self.map.data,C,B,A,planes,flags)
		if self.coll_tab.edit_mode:self.coll_tab.edit_mode=_C;self.coll_tab._sync_mode()
		self.gl.edit_mode=_C;self._reload_collision();self._refresh_brushes();self._commit(_tr('aplicar colisión de {0} caras').format(len(A)),antes);self.status.setText(_tr('Colisión aplicada: {0} caras en {1} celdas').format(len(A),f))
	def _on_dest_picked(self,key):
		if self.tabs.currentIndex()!=TAB_DEST or key is _A:return
		for(B,A)in enumerate(getattr(self,_U,[])):
			if key in A.keys:self.destruct_tab.list.setCurrentRow(B);self._sync_destruct();self.status.setText(_tr('Destructible {0} seleccionado').format(A.index));return
		self.status.setText(_tr('Esa parte no pertenece a ningún destructible'))
	def _on_picked(self,key,additive=_C):
		A=additive
		if self.tabs.currentIndex()in SOLO_VISTA:return
		if key is not _A:self.gl.clear_spawn_selection()
		if key is _A:
			if A:return
			self._set_selection([]);return
		if A:
			claves=list(self._sel_keys)
			if key in claves:claves.remove(key)
			else:claves.append(key)
		else:claves=[key]
		self._set_selection(claves)
	def _update_clip_center(self):
		A=[self.scene.by_part[k].center for k in self._sel_keys if self.scene and k in self.scene.by_part]
		if not A:self.coll_tab.clip_center=_A;return
		arr=np.asarray(A,dtype=np.float64);self.coll_tab.clip_center=[float(arr[:,0].mean()),float(arr[:,1].mean()),_D]
	def _on_fly(self,on):self.chk_fly.blockSignals(_B);self.chk_fly.setChecked(bool(on));self.chk_fly.blockSignals(_C)
	def _sobre_vista(self):
		if not self.gl.isVisible():return _C
		return self.gl.rect().contains(self.gl.mapFromGlobal(QCursor.pos()))
	def _select_all_ctx(self):
		if self._a_timer.isActive():self._a_timer.stop();self._select_all_aplicar(self._a_ctx,_B);return
		self._a_ctx=self.tabs.currentIndex(),self._sobre_vista();self._a_timer.start(450)
	def _select_all_disparo(self):self._select_all_aplicar(self._a_ctx,_C)
	def _select_all_aplicar(self,ctx,doble):
		A=doble;B,C=ctx or(self.tabs.currentIndex(),self._sobre_vista())
		if B==TAB_CAM and not C:self.cman_tab.timeline.select_all(A)
		elif B==TAB_UV and not C:self.uv_tab.canvas.select_all(A)
		elif B==TAB_MAPA and self._vx is not _A:self._vx.seleccionar_todo(A);self._refresh_brushes()
		elif B==TAB_COL and(self.coll_tab.editing_vertices()or self.coll_tab.edit_mode and not C):self.coll_tab.select_all(A)
		elif B==TAB_PINTURA and self.paint_tab.painting():return
		elif B==TAB_AGUA:D=[]if A else list(range(len((self.agua_tab.info or{}).get(_Ab)or[])));self.agua_tab.seleccionar(D);self._on_agua_sel(D)
		elif B==TAB_PART and self.part_tab._pagina()==_AS:E=[]if A else list(range(len(self.part_tab.geiser)));self.part_tab.seleccionar_gei(E);self.gl.set_geiser_selection(E)
		else:self._on_select_all(A)
	def _on_select_all(self,deseleccionar=_C):
		if self.doc_map()is _A or self.tabs.currentIndex()in SOLO_VISTA or self.tabs.currentIndex()==TAB_OBJ:return
		if self.gl.objeto_pick and self.gl.obj_sels:self.gl.set_objetos_selection([]);self._sync_destruct()
		if self.gl.seleccion_simple:self._set_selection([]);return
		if deseleccionar:self._set_selection([]);return
		A={(A.part.group,A.part.index)for A in self.gl.visible_draws()};self._set_selection([k for k in self.outliner.all_keys()if k in A and k not in self.gl.hidden])
	def _set_selection(self,keys,push=_B):
		A=self.doc_map()
		if A is not _A:keys=[(g,i)for(g,i)in keys or()if 0<=g<len(A.groups)and 0<=i<len(A.groups[g].parts)]
		if keys:
			self.gl.clear_spawn_selection()
			if self.gl.objeto_pick and self.gl.obj_sels:self.gl.set_objetos_selection([])
		antes=list(self._sel_keys);self._sel_keys=list(keys)
		if push and antes!=self._sel_keys:
			if self.doc_history().push_selection(antes,self._sel_keys):self._sync_history()
		A,B=self.doc_map(),self.doc_scene();self.outliner.select_keys(self._sel_keys);self.gl.select_keys(self._sel_keys);self.prim_bar.btn_reducir.setEnabled(bool(self._sel_keys));self.prim_bar.btn_vertices.setEnabled(bool(self._sel_keys))
		if self._vx is not _A and not self._vx_en_curso:
			if self._sel_keys:
				if list(self._vx.claves)!=list(self._sel_keys):self._vx=EditorVertices(self.map,self.formato,self.scene,self._sel_keys)
			else:self.prim_bar.modo_vertices(_C);self._vx=_A;self.gl.edit_mode=_C
		if not self._sel_keys:self.props.clear_selection();self.props.show_opacidad(_A,_C);self.coll_tab.set_part(_A);self.uv_tab.clear()
		else:self.props.show_parts(A,B,self._sel_keys);self._sync_opacidad();C=self._sel_keys[-1];self.coll_tab.set_part(B.part_names.get(C)if len(self._sel_keys)==1 else _tr(_Bn).format(len(self._sel_keys)));self._load_uv(C)
		if self.secondary_active():self._sync_take()
		else:self._update_clip_center()
		if self.tabs.currentIndex()==TAB_PINTURA:self._sync_paint()
		self.destruct_tab.set_selection(len(self._sel_keys)or len(self.gl.obj_sels));self._sync_anim_seleccion();self.gl.update()
	def tree_clear_selection(self):self._set_selection([])
	def _on_hide(self,key):
		for k in self._sel_keys or[key]:self.outliner.hide_key(k)
		if self.secondary_active():self.sec[_A7]=set(self.gl.hidden)
		else:self._hidden_main=set(self.gl.hidden)
		self._set_selection([])
	def _on_isolate(self,key):
		if key is not _A:self.outliner.select_key(key)
		self.outliner.set_isolated(not self.outliner.btn_iso.isChecked());self.gl.isolated=self.outliner.isolated_key();self.gl.update()
	def _on_outliner(self,datos):
		B=datos;A,C=self.doc_map(),self.doc_scene()
		if A is _A:return
		claves=[(A[1],A[2])for A in B if A[0]=='part'];D=[A[1]for A in B if A[0]==_Al];self._sel_keys=claves;self.gl.select_keys(claves)
		if self.secondary_active():self.btn_take.setEnabled(bool(claves))
		if claves:self.props.show_parts(A,C,claves);E=claves[-1];self.coll_tab.set_part(C.part_names.get(E)if len(claves)==1 else _tr(_Bn).format(len(claves)));self._load_uv(E)
		elif D:self.props.show_group(A,D[0]);self.coll_tab.set_part(_A);self.uv_tab.clear()
		else:self.props.clear_selection();self.coll_tab.set_part(_A);self.uv_tab.clear()
		if not self.secondary_active():self._update_clip_center()
		self.gl.isolated=self.outliner.isolated_key();self.gl.update()
	def _on_visibility(self,groups,hidden):
		A=hidden
		if self.secondary_active():self.sec[_A7]=set(A)
		else:self._hidden_main=set(A)
		self.gl.groups=set(groups);self.gl.isolated=self.outliner.isolated_key();self.gl.set_hidden(A)
	def _on_option(self,key,value):self._apply_option(key,value);self.props.sync_options(self.gl)
	def _on_paint_option(self,key,value):self._apply_option(key,value);self.paint_tab.sync_options(self.gl)
	def _apply_option(self,key,value):
		setattr(self.gl,key,value)
		if key=='show_clouds'and self.formato!=formato.BT3:self._ocultar_nubes_ttt(not value)
		if key==_AJ and not value:self._set_selection([k for k in self._sel_keys if k[0]!=glview.GRUPO_FRAGMENTOS])
		self.gl.update()
	def _ocultar_nubes_ttt(self,ocultar):
		if self.map is _A:return
		claves={(clouds.GRUPO_ANIM,p.index)for p in self._partes_nube_ttt()}
		if not claves:return
		actual=set(self.gl.hidden);self.gl.set_hidden(actual|claves if ocultar else actual-claves);self._hidden_main=set(self.gl.hidden);self.outliner.apply_hidden(self.gl.hidden)
	def _switch_view(self,destino):
		claves=list(self.paint_tab._boxes);self._restore_layers()
		if self._coll_saved is not _A:
			for(k,v)in self._coll_saved.items():setattr(self.gl,k,v)
			self._coll_saved=_A
		actual=self._view_tab
		if actual==destino:return
		self._vistas[actual]={k:bool(getattr(self.gl,k))for k in claves};A=self._vistas.get(destino)
		if A is _A:
			A=dict(self._vistas.get(TAB_MAPA)or{k:bool(getattr(self.gl,k))for k in claves})
			for k in VISTA_PROPIA.get(destino,()):A[k]=_C
			for k in VISTA_ENCENDIDA.get(destino,()):A[k]=_B
		for(k,v)in A.items():setattr(self.gl,k,v)
		self._vistas[destino]=A;self._view_tab=destino;self.props.sync_options(self.gl);self.paint_tab.sync_options(self.gl)
	def closeEvent(self,ev):
		if not self._confirmar_descartar('Salir'):ev.ignore();return
		self.audio.parar();self._luz_timer.stop();self._luz_parar();app=QApplication.instance()
		if app is not _A:app.removeEventFilter(self)
		super().closeEvent(ev)
	def eventFilter(self,obj,ev):
		A=ev
		if A.type()==QEvent.Wheel and isinstance(obj,(QAbstractSpinBox,QComboBox,QSlider)):return _B
		if A.type()==QEvent.KeyRelease and A.key()==Qt.Key_Tab and not A.isAutoRepeat()and self.tabs.currentIndex()==TAB_PINTURA:self.gl.set_mesh_overlay(_C);return _B
		if A.type()==QEvent.KeyRelease and A.key()==Qt.Key_Tab and not A.isAutoRepeat()and self.tabs.currentIndex()==TAB_MAPA:self.gl.set_normal_mode(_C);self._aplicar_volteos();return _B
		if A.type()==QEvent.KeyRelease and A.key()==Qt.Key_Tab and not A.isAutoRepeat()and self.tabs.currentIndex()==TAB_DEST:self._preview_roto(_C);return _B
		if A.type()==QEvent.KeyPress and self.map is not _A:
			key=A.key()
			if self.tabs.currentIndex()==TAB_DEST:
				if key==Qt.Key_Space and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):self.destruct_tab.clock.toggle();return _B
			if self.tabs.currentIndex()==TAB_CAM:
				if self.gl._roll_mode:
					if key==Qt.Key_Escape:self.gl.end_roll(_C)
					elif key in(Qt.Key_Return,Qt.Key_Enter):self.gl.end_roll(_B)
					return _B
				if key==Qt.Key_R and self.gl.camera_view and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):self.gl.start_roll();return _B
				if key==Qt.Key_0 and A.modifiers()&Qt.KeypadModifier:self._toggle_camera_view();return _B
				if key==Qt.Key_Space and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):self.cman_tab.toggle_play();return _B
				if key in(Qt.Key_I,Qt.Key_A,Qt.Key_G,Qt.Key_Delete)and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
					if key==Qt.Key_A:self._select_all_ctx()
					elif key==Qt.Key_I:self.cman_tab.insert_menu()
					elif key==Qt.Key_G:self.cman_tab.timeline.start_move()
					else:self.cman_tab.timeline.delete_selected()
					return _B
			if self.tabs.currentIndex()==TAB_PINTURA and self.paint_tab.light_mode and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if key in(Qt.Key_Z,Qt.Key_Y)and A.modifiers()&Qt.ControlModifier:return _B
				if self.gl._lz_mode is not _A:
					if key==Qt.Key_Escape:self.gl.end_luz_edit(_C)
					elif key in(Qt.Key_Return,Qt.Key_Enter):self.gl.end_luz_edit(_B)
					elif key in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):self.gl.set_luz_eje({Qt.Key_X:'x',Qt.Key_Y:'y',Qt.Key_Z:'z'}[key])
					return _B
				if key in(Qt.Key_G,Qt.Key_R)and self.gl.luz_sels:self.gl.start_luz_edit(_J if key==Qt.Key_G else _S);return _B
				if key==Qt.Key_Delete and(self.gl.luz_sels or self.paint_tab.current_light()>=0):self._light_delete();return _B
				if key==Qt.Key_Escape and self.gl.luz_sels:self.gl.clear_luz_selection();self.paint_tab.select_light(_A);return _B
				if key in(Qt.Key_A,Qt.Key_S):return _B
			if key in(Qt.Key_Z,Qt.Key_Y)and A.modifiers()&Qt.ControlModifier and self.tabs.currentIndex()!=TAB_ZONAS and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if self.secondary_active()and self.tabs.currentIndex()==TAB_MAPA:return _B
				if key==Qt.Key_Z and not A.modifiers()&Qt.ShiftModifier and self.tabs.currentIndex()==TAB_COL and self.coll_tab.edit_mode:
					if self.coll_tab.undo_brushes():return _B
				if key==Qt.Key_Y or A.modifiers()&Qt.ShiftModifier:self._redo()
				else:self._undo()
				return _B
			if key==Qt.Key_H and self.tabs.currentIndex()in(TAB_MAPA,TAB_COL)and self.gl._tmode is _A and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if A.modifiers()&Qt.AltModifier:self.outliner.show_all()
				elif self._sel_keys:self._on_hide(self._sel_keys[-1])
				return _B
			if key==Qt.Key_A and self.tabs.currentIndex()in(TAB_MAPA,TAB_UV,TAB_PINTURA,TAB_COL,TAB_DEST,TAB_AGUA,TAB_PART)and not self.gl.fly_mode and self.gl._tmode is _A and not A.modifiers()and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):self._select_all_ctx();return _B
			if self.tabs.currentIndex()==TAB_MAPA and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if self.gl._sp_mode is not _A:
					if key==Qt.Key_Escape:self.gl.end_spawn_edit(_C)
					elif key in(Qt.Key_Return,Qt.Key_Enter):self.gl.end_spawn_edit(_B)
					return _B
				if self.gl.show_spawns and self.gl.spawn_sels and key in(Qt.Key_G,Qt.Key_R,Qt.Key_S):
					if key!=Qt.Key_S:self.gl.start_spawn_edit(_J if key==Qt.Key_G else _S)
					return _B
				if self.gl._tmode is not _A:
					if key in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):self.gl.set_axis({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[key]);return _B
					if key==Qt.Key_Escape:self.gl.cancel_transform(_C);return _B
					if key in(Qt.Key_Return,Qt.Key_Enter):self.gl.cancel_transform(_B);return _B
					if self.gl.teclado_transform(key,A.text()):return _B
				elif key==Qt.Key_Delete:
					if self._vx is not _A:self._borrar_vertices()
					else:self._delete_parts()
					return _B
				elif key==Qt.Key_D and A.modifiers()&Qt.ShiftModifier:self._duplicate_parts();return _B
				elif key in(Qt.Key_G,Qt.Key_S,Qt.Key_R)and not self.gl.fly_mode:
					B={Qt.Key_G:_J,Qt.Key_S:_W,Qt.Key_R:_S}[key]
					if self._vx is not _A:self._start_vertex_transform(B)
					elif A.modifiers()&Qt.AltModifier:self._reset_channel(B)
					else:self._start_part_transform(B)
					return _B
			if self.tabs.currentIndex()==TAB_AGUA and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if self.gl._tmode is not _A:
					if key in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):self.gl.set_axis({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[key]);return _B
					if key==Qt.Key_Escape:self.gl.cancel_transform(_C);return _B
					if key in(Qt.Key_Return,Qt.Key_Enter):self.gl.cancel_transform(_B);return _B
					if self.gl.teclado_transform(key,A.text()):return _B
				elif key in(Qt.Key_G,Qt.Key_S,Qt.Key_R)and not self.gl.fly_mode and not A.modifiers():self._start_agua_transform({Qt.Key_G:_J,Qt.Key_S:_W,Qt.Key_R:_S}[key]);return _B
			if self.tabs.currentIndex()==TAB_PART and self.part_tab._pagina()==_AS and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if self.gl._tmode is not _A:
					if key in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):self.gl.set_axis({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[key]);return _B
					if key==Qt.Key_Escape:self.gl.cancel_transform(_C);return _B
					if key in(Qt.Key_Return,Qt.Key_Enter):self.gl.cancel_transform(_B);return _B
					if self.gl.teclado_transform(key,A.text()):return _B
				elif key==Qt.Key_G and not self.gl.fly_mode and not A.modifiers():self._start_geiser_transform();return _B
			if self.tabs.currentIndex()==TAB_DEST and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if self.gl._tmode is not _A:
					if key in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):self.gl.set_axis({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[key]);return _B
					if key==Qt.Key_Escape:self.gl.cancel_transform(_C);return _B
					if key in(Qt.Key_Return,Qt.Key_Enter):self.gl.cancel_transform(_B);return _B
					if self.gl.teclado_transform(key,A.text()):return _B
				elif key==Qt.Key_G and not self.gl.fly_mode and not A.modifiers():self._start_part_transform(_J);return _B
			if key==Qt.Key_Delete and self.tabs.currentIndex()==TAB_DEST and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):self._delete_destruct(self.destruct_tab.current());return _B
			if key==Qt.Key_Delete and self.tabs.currentIndex()==TAB_AGUA and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):self._delete_agua_capas();return _B
			if key==Qt.Key_P and self.tabs.currentIndex()==TAB_MAPA and not A.modifiers()and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if not A.isAutoRepeat():self._toggle_primitivos()
				return _B
			if key==Qt.Key_Tab and self.tabs.currentIndex()==TAB_MAPA:
				if not A.isAutoRepeat()and not self.secondary_active():self.gl.set_normal_mode(_B);self.status.setText(_tr('Normales · azul correcta, roja invertida · clic derecho para voltear'))
				return _B
			if key==Qt.Key_Tab and self.tabs.currentIndex()==TAB_PINTURA:
				if not A.isAutoRepeat():self.gl.set_mesh_overlay(_B)
				return _B
			if key==Qt.Key_Tab and self.tabs.currentIndex()==TAB_DEST:
				if not A.isAutoRepeat():self._preview_roto(_B)
				return _B
			if self.tabs.currentIndex()==TAB_OBJ and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if key==Qt.Key_Tab:
					if not A.isAutoRepeat():self.gl.set_pose_mode(not self.gl.pose_mode)
					return _B
				if key==Qt.Key_Space:self.gl.set_obj_play(not self.gl.obj_play);return _B
				if key in(Qt.Key_G,Qt.Key_R)and not A.isAutoRepeat():self.gl.setFocus();self.gl.keyPressEvent(A);return _B
				if not self.objetos_tab.linea.underMouse():
					C=self.objetos_tab.lista.currentRow()
					if key==Qt.Key_Delete:self._on_objeto_del(C);return _B
					if key==Qt.Key_D and A.modifiers()&Qt.ShiftModifier:self._on_objeto_dup(C);return _B
			if key==Qt.Key_Tab and self.tabs.currentIndex()==TAB_COL:
				self.coll_tab.toggle_mode();self._refresh_brushes();self._sync_collision_overlay()
				if self.coll_tab.target==1:self.gl.set_marked([]if self.coll_tab.edit_mode else self._marcas_destruct());self.gl.update()
				return _B
			if self.tabs.currentIndex()==TAB_COL and self.coll_tab.edit_mode and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if self.gl._tmode is not _A:
					if key in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):self.gl.set_axis({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[key]);return _B
					if key==Qt.Key_Escape:self.gl.cancel_transform(_C);return _B
					if key in(Qt.Key_Return,Qt.Key_Enter):self.gl.cancel_transform(_B);return _B
					if self.gl.teclado_transform(key,A.text()):return _B
				elif key in(Qt.Key_G,Qt.Key_S,Qt.Key_R):
					if self.coll_tab.clip_mode and key==Qt.Key_R:return _B
					B={Qt.Key_G:_J,Qt.Key_S:_W,Qt.Key_R:_S}[key]
					if A.modifiers()&Qt.AltModifier and not self.coll_tab.editing_vertices():self.coll_tab.reset_channel(B);self._refresh_brushes()
					else:self._start_transform(B)
					return _B
				elif key==Qt.Key_Delete:
					if self.coll_tab.editing_vertices():
						n=self.coll_tab.delete_vertices()
						if n:self.status.setText(_tr(_Bb).format(n))
					else:self.coll_tab.delete_selected()
					self._refresh_brushes();return _B
				elif key==Qt.Key_D and A.modifiers()&Qt.ShiftModifier:self.coll_tab.duplicate_selected();return _B
		return super().eventFilter(obj,A)
	def _start_part_transform(self,mode):
		if self.secondary_active():0
		elif self._block_edit():return
		if not self._sel_keys:self.status.setText(_tr(_A_));return
		B=self.doc_scene();C=[]
		for k in self._sel_keys:
			A=B.by_part.get(k)
			if A is _A:continue
			C.extend(range(A.vert_start,A.vert_start+A.vert_count))
		if not C:return
		self._geo_scene=B;self._geo_rows=np.asarray(C,dtype=np.int64);self._geo_base=B.vertices[self._geo_rows,0:3].copy();D=(self._geo_base.min(axis=0)+self._geo_base.max(axis=0))*.5;self._geo_pivot=tuple(float(v)for v in D);self._geo_mat=_A;self._geo_mode=mode;self.gl.transform_pivot=self._geo_pivot;self.gl.setFocus()
		if not self.gl.start_transform(mode):self._geo_rows=_A
	def _on_rain(self):
		if self.map is _A or self._block_edit():return
		try:B=lluvia.paquete();A=lluvia.fusionar(B);actual,mapa,D=self._merge_textures(B);C,E=builder.add_parts(actual,[{_z:A[_z],_G:mapa.get(A[_G],0),'f00':A['f00'],'f10':A['f10'],'f18':A['f18'],_AH:A[_AH]}],lluvia.GRUPO)
		except Exception as exc:marca.error(self,_tr('No se pudo añadir la lluvia'),str(exc));return
		m=bma7.parse(C);F=lluvia.GRUPO,len(m.groups[lluvia.GRUPO].parts)-1;self._rebuild_map(C,_tr('añadir lluvia'),seleccion=[]);extra=' · 1 textura añadida'if D else'';self.status.setText(_tr('Lluvia añadida al grupo {0:02d} · {1} tiras en una sola parte{2}').format(lluvia.GRUPO,A['tiras'],extra))
	def _on_cloud_tint(self,rgb):
		C=self.doc_scene();A=self.doc_map()
		if C is _A or A is _A or self._block_edit():return
		claves=[(clouds.GRUPO_ANIM,p.index)for p in self._partes_nube_ttt()];B=vpaint.vertices_de(C,claves)if claves else[]
		if not len(B):marca.aviso(self,_tr('Sin nubes'),_tr('Este mapa no tiene nubes a las que aplicar el color.'));return
		antes=self._snap([self.map_entry.index]);color=np.tile(np.asarray(rgb,dtype=np.float32)/255.,(len(B),1));D=bytearray(A.data);vpaint.volcar(D,vpaint.escribir(C,B,color));A.data=bytes(D);self.pck.set_entry(self.map_entry.index,A.data);self._commit(_tr('pintar las nubes'),antes);self._refresh_map();self._mark_dirty();self.status.setText(_tr('{0} vértices de nubes pintados').format(len(B)))
	def _on_clouds(self,tipo,archivos):
		if self.map is _A or self._block_edit():return
		B=[]
		for(D,archivo)in zip(clouds.CAPAS[tipo],archivos):
			A=clouds.imagen(archivo)
			if A is _A:marca.error(self,_tr('Falta la textura'),_tr('No se encontró {0} en app/assets/nubes').format(archivo));return
			if not medida_valida(A.width,A.height,self.formato):marca.error(self,_tr('Medida no válida'),_tr('{0} mide {1}×{2} y no es una medida admitida por el formato').format(archivo,A.width,A.height));return
			B.append((D,A))
		try:E,C=clouds.add(self.map.data,B)
		except Exception as exc:marca.error(self,_tr('No se pudieron añadir las nubes'),str(exc));return
		self._rebuild_map(E,_tr('añadir nubes {0}').format(tipo.lower()),seleccion=C);self.status.setText(_tr('{0} capas de nubes añadidas al grupo {1:02d}').format(len(C),clouds.GRUPO_ANIM))
	def _rebuild_map(self,nuevo,label,seleccion=_A,mapa=_A,antes=_A):
		if antes is _A:antes=self._snap([self.map_entry.index])
		B=list(self._sel_keys);A=set(self.gl.hidden)
		if mapa is not _A:A={mapa[k]for k in A if mapa.get(k)is not _A}
		self.pck.set_entry(self.map_entry.index,nuevo);self._geo_state={};C=list(self._sel_keys);self._refresh_map();A={k for k in A if k in self.scene.by_part};self._hidden_main=A;self.outliner.apply_hidden(A);self._set_selection(seleccion if seleccion is not _A else[k for k in C if k in self.scene.by_part],push=_C);self._commit(label,antes,B)
	def _delete_parts(self):
		if self._block_edit():return
		if not self._sel_keys:self.status.setText(_tr(_A_));return
		n=len(self._sel_keys)
		if QMessageBox.question(self,_tr('Eliminar partes'),_tr('¿Seguro que quieres eliminar {0} parte{1}?').format(n,'s'if n!=1 else''),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		A=set(self._sel_keys)
		try:
			if self.formato==formato.BT3:B,mapa=mpart3.delete(self.map,list(A))
			else:B=builder.delete(self.map,list(A));mapa=_A
		except Exception as exc:marca.error(self,_tr(_A8),str(exc));return
		if mapa is _A:
			mapa={}
			for(g,D)in enumerate(self.map.groups):
				C=0
				for i in range(len(D.parts)):
					if(g,i)in A:mapa[g,i]=_A;C+=1
					else:mapa[g,i]=g,i-C
		self._rebuild_map(B,_tr('eliminar {0} partes').format(n),seleccion=[],mapa=mapa);self.status.setText(_tr('{0} partes eliminadas · quedan {1}').format(n,len(self.map.parts)))
	def _export_mpart(self):
		if not self._sel_keys:self.status.setText(_tr('Selecciona las partes que quieras exportar'));return
		base=os.path.splitext(os.path.basename(self.path or _A5))[0];A,B=QFileDialog.getSaveFileName(self,'Exportar partes',rutas.inicial(_Ag,base+mpart.EXT),_tr(_Bo).format(mpart.EXT))
		if not A:return
		rutas.recordar(_Ag,A)
		try:mpart.save(A,self.doc_map(),sorted(self._sel_keys),self.doc_scene().part_names,self._doc_formato())
		except Exception as exc:marca.error(self,_tr(_AQ),str(exc));return
		self.status.setText(_tr('{0} partes exportadas a {1}').format(len(self._sel_keys),os.path.basename(A)))
	def _import_mpart(self,destino):
		if self.map is _A or self._block_edit():return
		A,E=QFileDialog.getOpenFileName(self,'Importar partes',rutas.inicial(_Ag),_tr(_Bo).format(mpart.EXT))
		if not A:return
		rutas.recordar(_Ag,A)
		try:B=mpart.load(A);destino=self._destino_por_alfa(B,destino);D,n,C,claves=self._merge_parts(B,destino)
		except Exception as exc:marca.error(self,_tr(_h),str(exc));return
		base=len(self.map.groups[destino].parts)
		if claves is _A:claves=[(destino,base+i)for i in range(n)]
		self._rebuild_map(D,_tr('importar {0} partes').format(n),seleccion=claves);extra=f" · {C} texturas añadidas"if C else'';self.status.setText(_tr('{0} partes importadas en el grupo {1:02d}{2}').format(n,destino,extra))
	def _grupo_con_alfa(self,grupo,sc=_A):return scene.grupo_con_alfa(sc or self.doc_scene(),grupo)
	def _destino_por_alfa(self,paquete,destino):
		C='Grupo poco adecuado';B=paquete
		if self.formato!=formato.BT3:return destino
		A=mpart3.paquete_con_alfa(B);actual=self._grupo_con_alfa(destino)
		if actual is _A or actual==A:return destino
		origen=_A
		for p in B.get(_B0,[]):
			g=p.get(_Al)
			if g is not _A and 0<=g<len(self.map.groups)and self._grupo_con_alfa(g)==A:origen=g;break
		aviso=(_tr('El grupo {0:02d} dibuja los objetos con transparencia y estas partes son opacas: se verán translúcidas.')if not A else _tr('El grupo {0:02d} dibuja los objetos sin transparencia y estas partes la usan: se verán mal.')).format(destino)
		if origen is _A:marca.aviso(self,_tr(C),aviso);return destino
		if QMessageBox.question(self,_tr(C),aviso+'\n\n'+_tr('¿Prefieres importarlas en el grupo {0:02d}, que es de donde vienen?').format(origen),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)==QMessageBox.Yes:return origen
		return destino
	def _merge_parts(self,paquete,destino):
		A=paquete
		if A.get(_g,formato.TTT)!=self.formato:raise ValueError(_tr('ese paquete es de partes de {0} y este mapa es de {1}').format(A.get(_g,formato.TTT),self.formato))
		if self.formato==formato.BT3:return self._merge_parts_bt3(A,destino)
		actual,mapa,C=self._merge_textures(A);B=[{_z:p['dl_bytes'],_G:mapa.get(p[_G],0),'f00':p.get('f00',0),'f10':p.get('f10',0),'f18':p.get('f18',0),_AH:p.get(_AH,0)}for p in A.get(_B0,[])]
		if not B:raise ValueError(_Bp)
		D,n=builder.add_parts(actual,B,destino);return D,n,C,_A
	def _merge_parts_bt3(self,paquete,destino):
		A=paquete;C,mapa,D=mpart3.merge_textures(self.map,A.get(_Aq,[]));actual=bma3.parse(C);B=[{_z:p['dl_bytes'],_G:mapa.get(p[_G],0),_Ah:p.get(_Ah,0)}for p in A.get(_B0,[])]
		if not B:raise ValueError(_tr(_Bp))
		E,claves=mpart3.add_parts(actual,B,destino);return E,len(claves),D,claves
	def _reparent(self,destino):
		if self._block_edit():return
		claves=list(self._sel_keys)
		if not claves or self.map is _A:return
		if not 0<=destino<len(self.map.groups):return
		if self.formato==formato.BT3:self._reparent_bt3(claves,destino);return
		try:D,A=builder.reparent(self.map,claves,destino)
		except Exception as exc:marca.error(self,_tr(_Bq),str(exc));return
		if not A:self.status.setText(_tr(_Br));return
		base=len(self.map.groups[destino].parts);B=[k for k in claves if k[0]!=destino];mapa={}
		for(g,E)in enumerate(self.map.groups):
			C=0
			for i in range(len(E.parts)):
				if(g,i)in B:mapa[g,i]=destino,base+B.index((g,i));C+=1
				else:mapa[g,i]=g,i-C
		self._rebuild_map(D,_tr(_Bs).format(A,destino),seleccion=[(destino,base+i)for i in range(A)],mapa=mapa);self.status.setText(_tr(_Bt).format(A,destino))
	def _reparent_bt3(self,claves,destino):
		try:B,A,mapa=mpart3.reparent(self.map,claves,destino)
		except Exception as exc:marca.error(self,_tr(_Bq),str(exc));return
		if not A:self.status.setText(_tr(_Br));return
		self._rebuild_map(B,_tr(_Bs).format(len(A),destino),seleccion=A,mapa=mapa);self.status.setText(_tr(_Bt).format(len(A),destino))
	def _duplicate_parts(self):
		if self._block_edit():return
		if not self._sel_keys:self.status.setText(_tr(_A_));return
		claves=sorted(self._sel_keys)
		if self.formato==formato.BT3:self._duplicate_parts_bt3(claves);return
		try:D=builder.duplicate(self.map,claves)
		except Exception as exc:marca.error(self,_tr(_Bu),str(exc));return
		A=[]
		for E in sorted({g for(g,A)in claves}):
			B=0
			for(g,i)in[k for k in claves if k[0]==E]:A.append((g,i+B+1));B+=1
		mapa={};F=set(claves)
		for(g,G)in enumerate(self.map.groups):
			C=0
			for i in range(len(G.parts)):
				mapa[g,i]=g,i+C
				if(g,i)in F:C+=1
		self._rebuild_map(D,_tr(_Bv).format(len(claves)),seleccion=A,mapa=mapa);self.status.setText(_tr(_Bw).format(len(claves),len(self.map.parts)))
	def _on_convertir_agua(self,claves):
		claves=[tuple(k)for k in claves]
		if self.formato!=formato.BT3 or not claves or self._block_edit():return
		m=self.map;A=[]
		for(g,i)in claves:
			if 0<=g<len(m.groups)and 0<=i<len(m.groups[g].parts):
				p=m.groups[g].parts[i]
				if p.dl and p.dl.strips:A.append(p)
		if not A:return
		K=AguaDialog(self,len(A))
		if K.exec_()!=QDialog.Accepted:return
		I,B=K.valores();pre=agua3.preset(I);F=agua3.imagen_preset(I,_N if B else'orilla');G=agua3.imagen_preset(I,_m)if B else _A
		if pre is _A or F is _A or B and G is _A:marca.error(self,_tr(_Aa),_tr(_Ae));return
		L=self.pck.entries[ENTRADA_AGUA].data
		if agua3.valid(L):C,D=agua3.desmontar(agua3.parse(L))
		else:C,D=[],[]
		C.append(ctex.nueva(F.width,F.height,agua3.COLORES_PRESET,F));J=len(C)-1;M=J
		if B:C.append(ctex.nueva(G.width,G.height,agua3.COLORES_PRESET,G));M=len(C)-1
		for p in A:
			if B:D.append(agua3.desde_parte(p,J,(_D,_D),agua3.FLAG_NORMAL,agua3.GRIS_QUIETA,agua3.ALFA_QUIETA));D.append(agua3.desde_parte(p,M,(_D,_D),agua3.FLAG_RELIEVE,agua3.GRIS_QUIETA,agua3.ALFA_QUIETA))
			else:D.append(agua3.desde_parte(p,J,pre[_A3],pre[_AU]))
		relieve=B and not self._normales_agua()
		if relieve and not agua3.banco_relieve():marca.error(self,_tr(_Aa),_tr(_Ae));return
		antes=self._snap([self.map_entry.index,ENTRADA_AGUA,ENTRADA_NORMALES,self._mapd_entry().index])
		try:N=agua3.construir(C,D);O,mapa=mpart3.delete(m,sorted({(p.group,p.index)for p in A}))
		except Exception as exc:marca.error(self,_tr(_Aa),str(exc));return
		if relieve:self.pck.set_entry(ENTRADA_NORMALES,agua3.banco_relieve())
		self._norm_clave=_A;self.pck.set_entry(ENTRADA_AGUA,N);e=self._mapd_entry()
		if e is not _A and not mapd.agua_activa(e.data):H=pre['luz'];E=mapd.set_agua_activa(e.data,_B);E=mapd.set_filtro_agua(E,pre[_v]);E=mapd.set_luz_agua(E,dir=mapd.LUZ_AGUA_DEFECTO[0],on=_B,fuerza=H['fuerza'],dist=H['dist'],relieve=H[_m],superficie=H[_Ac]);self.pck.set_entry(e.index,E)
		self._rebuild_map(O,_tr('convertir {0} partes en agua').format(len(A)),seleccion=[],mapa=mapa,antes=antes);self._agua_clave=_A;self._reload_special();self._sync_agua();self.status.setText(_tr('{0} partes convertidas en agua').format(len(A)))
	def _duplicate_parts_bt3(self,claves):
		A,B=self.map.data,[]
		try:
			for D in sorted({g for(g,A)in claves}):
				m=bma3.parse(A);C=[]
				for(g,i)in sorted(k for k in claves if k[0]==D):
					if not 0<=i<len(m.groups[g].parts):continue
					p=m.groups[g].parts[i];C.append({_z:m.data[p.dl_off:p.dl_off+p.dl_size],_G:p.tex_index,_Ah:getattr(p,_Ah,0)})
				if not C:continue
				A,E=mpart3.add_parts(m,C,D);B+=E
		except Exception as exc:marca.error(self,_tr(_Bu),str(exc));return
		if not B:return
		self._rebuild_map(A,_tr(_Bv).format(len(claves)),seleccion=B);self.status.setText(_tr(_Bw).format(len(claves),len(self.map.parts)))
	def _sync_geo_state(self):
		if not self._geo_state:return
		C={}
		for(k,A)in self._geo_state.items():
			if k[0]>=len(self.map.groups):continue
			D=self.map.groups[k[0]]
			if k[1]>=len(D.parts):continue
			B=geometry.part_view_points(D.parts[k[1]]);E=geometry.apply_view(A['orig'],A[_K])
			if len(B)==len(E)and float(np.abs(B-E).max()if len(B)else _D)<=.6:C[k]=A
		self._geo_state=C
	def _geo_entry(self,key):
		A=self._geo_state.get(key)
		if A is _A:C=self.map.groups[key[0]].parts[key[1]];B=geometry.part_view_points(C);D=(B.min(axis=0)+B.max(axis=0))*.5 if len(B)else np.zeros(3);A={'orig':B,_K:np.eye(4),'center':D};self._geo_state[key]=A
		return A
	def _write_geo(self,claves,label):
		B=[]
		for k in claves:C=self._geo_state[k];B.append((self.map.groups[k[0]].parts[k[1]],geometry.apply_view(C['orig'],C[_K])))
		D=[p for(p,A)in B if geometry.points_out_of_range(A,self.formato==formato.BT3)]
		if D:marca.aviso(self,_tr('Fuera de rango'),_tr('{0} partes se salen del rango de coordenadas del formato (±16383 en X y Z, ±8191 en Y).\nNo se aplicó nada.').format(len(D)));return _C
		antes=self._snap([self.map_entry.index]);self.map.data,G=geometry.set_parts(self.map.data,self.map,B);self.pck.set_entry(self.map_entry.index,self.map.data);E=geometry.octree_escapes(self.map,[p for(p,A)in B])
		for k in claves:
			A=self.scene.by_part.get(k)
			if A is _A:continue
			F=self.map.groups[k[0]].parts[k[1]];H=geometry.part_view_points(F);self.scene.vertices[A.vert_start:A.vert_start+A.vert_count,0:3]=H[:A.vert_count].astype(np.float32);scene.refresh_part(self.scene,F,A)
		self.gl.reload_vertices();self.props.show_parts(self.map,self.scene,self._sel_keys);self._update_clip_center();self._commit(label,antes);aviso=f" · {E} esferas fuera de su nodo del octree"if E else'';self.status.setText(_tr('{0} · {1} esferas regeneradas{2}').format(label,G,aviso));return _B
	def _reset_channel(self,mode):
		if self._block_edit():return
		claves=[k for k in self._sel_keys if k in self._geo_state]
		if not claves:self.status.setText(_tr('Estas partes no se han transformado en esta sesión'));return
		B={k:self._geo_state[k][_K].copy()for k in claves}
		for k in claves:A=self._geo_state[k];A[_K]=geometry.reset_channel(A[_K],A['center'],mode)
		C=_tr({_J:'posición',_S:'rotación',_W:_f}[mode])
		if not self._write_geo(claves,_tr('restablecer {0} de {1} partes').format(C,len(claves))):
			for(k,m)in B.items():self._geo_state[k][_K]=m
	def _on_part_transform(self,mode,value):
		if self._geo_rows is _A:return
		A=geometry.matrix(mode,value,self._geo_pivot);self._geo_mat=A;B=getattr(self,_Bx,_A)or self.scene;B.vertices[self._geo_rows,0:3]=geometry.apply_view(self._geo_base,A).astype(np.float32);self.gl.reload_vertices();C=_A0[self.gl.taxis]if self.gl.taxis is not _A else _A1;etiqueta={_J:_A2,_W:_AD,_S:_AE}[mode];self.status.setText(_tr('{0} · eje {1} · {2} partes').format(_tr(etiqueta),C,len(self._sel_keys))+self._texto_num())
	def _end_part_transform(self,applied):
		A,base,D=self._geo_rows,self._geo_base,self._geo_mat;claves=list(self._sel_keys);B=getattr(self,_Bx,_A)or self.scene;self._geo_rows=_A;self._geo_scene=_A
		if A is _A:return
		if self.secondary_active():B.vertices[A,0:3]=base;self.gl.reload_vertices();self.status.setText(_tr('Vista previa del mapa secundario: los cambios no se aplican aquí'));return
		if self.tabs.currentIndex()==TAB_DEST:B.vertices[A,0:3]=base;self.gl.reload_vertices();self.status.setText(_tr('Solo es una vista previa: aquí el movimiento no se aplica'));return
		if not applied or D is _A:B.vertices[A,0:3]=base;self.gl.reload_vertices();self.status.setText(_tr(_AX));return
		E={}
		for k in claves:C=self._geo_entry(k);E[k]=C[_K].copy();C[_K]=D@C[_K]
		F={_J:_Ap,_W:'escalar',_S:'rotar'};etiqueta=_tr('{0} {1} partes').format(_tr(F.get(self._geo_mode,_Bk)),len(claves))
		if not self._write_geo(claves,etiqueta):
			for(k,m)in E.items():self._geo_state[k][_K]=m
			self.scene.vertices[A,0:3]=base;self.gl.reload_vertices()
	def _start_transform(self,mode):
		if self.coll_tab.editing_vertices():
			A=self.coll_tab.begin_vertex_transform()
			if A is _A:self.status.setText(_tr(_Ba));return
			self._vpivot=A;self.gl.transform_pivot=A;self.gl.setFocus()
			if not self.gl.start_transform(mode):self.coll_tab.end_vertex_transform(_C)
			return
		B=self.coll_tab.begin_transform()
		if B is _A:self.status.setText(_tr('Selecciona una pieza de colisión primero'));return
		self.gl.transform_pivot=B;self.gl.setFocus()
		if not self.gl.start_transform(mode):self.coll_tab.end_transform(_C)
	def _focus(self):self.gl.focus_selected();self.gl.setFocus()
