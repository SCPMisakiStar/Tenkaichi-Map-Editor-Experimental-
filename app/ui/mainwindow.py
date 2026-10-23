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
_BZ='Modelos (*{0})'
_BY='Importar OBJ'
_BX='Destructible de mapa (*{0})'
_BW='Selecciona antes las partes en la pestaña Mapa'
_BV='Las piezas no producen ninguna cara válida.'
_BU='Añade al menos una pieza en el modo edición.'
_BT='Nada que aplicar'
_BS='fragmentos'
_BR='{0}\n\n{1:,} bytes escritos correctamente.{2}'
_BQ='Mapa guardado'
_BP='El mapa no se guardó y el archivo original no se ha tocado.\n\n{0}'
_BO='_tam_original'
_BN='La superficie elegida ya se anima'
_BM='aplicar una animación'
_BL='Textura {0} reemplazada'
_BK='No se pudo releer la textura'
_BJ='eliminar la textura {0}'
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
_AR='No se pudo eliminar'
_AQ='Tamaño no admitido'
_AP='No se pudo exportar'
_AO='total'
_AN='scene'
_AM='El mapa no tiene suelo de colisión'
_AL='abrir'
_AK='panel'
_AJ='imgs'
_AI='show_fragments'
_AH='port'
_AG='anim'
_AF='value'
_AE='kind'
_AD='Rotar'
_AC='Escalar'
_AB='destructible'
_AA='valor'
_A9='dest'
_A8='No se pudo guardar'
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
_r='superficies'
_q='velocidad'
_p='index'
_o='sub'
_n='show_sun'
_m='show_spawns'
_l='relieve'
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
_Z='destructibles'
_Y='refs'
_X='id'
_W='datos'
_V='scale'
_U='color'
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
_H='tex'
_G='pos'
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
VISTA_PROPIA={TAB_PINTURA:(_T,_a,_b,_m,_n),TAB_CAM:(_T,_a,_b,_m,_n),TAB_PART:(_T,_a,_b,_m,_n),TAB_NUBES:(_T,_a,_b,_m,_n),TAB_AGUA:(_T,_a,_b,_m,_n),TAB_SFX:(_T,_a,_b,_m,_n),TAB_OBJ:(_T,_a,_b,_m,_n),TAB_DEST:(),TAB_PORT:(_T,)}
VISTA_ENCENDIDA={TAB_PINTURA:(_AI,),TAB_DEST:(_AI,),TAB_PORT:(_AI,)}
def pck_entradas(pck):return pck.entries if pck is not _A else[]
def _to_game(v):return v[0],-v[2],v[1]
TAMANOS=8,16,32,64,128,256,512,1024
def tamanos_de(fmt=_A):
	if fmt==formato.TTT:return tuple(A for A in TAMANOS if A<=512)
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
class AguaDialog(QDialog):
	def __init__(A,parent=_A,n=1):
		super().__init__(parent);A.setWindowTitle(_tr('Convertir en agua/lava'));A.setMinimumWidth(360);B=QFormLayout(A);aviso=QLabel(_tr('{0} partes pasarán a ser agua').format(n));aviso.setWordWrap(_B);B.addRow(aviso);A.cb_preset=QComboBox()
		for p in agua3.PRESETS:A.cb_preset.addItem(_tr(p[_X]),p[_X])
		B.addRow(_tr('Tipo'),A.cb_preset);A.cb_modo=QComboBox();A.cb_modo.addItem(_tr('Quieta'),'quieta');A.cb_modo.addItem(_tr('Corriente'),'corriente');A.cb_modo.setToolTip(_tr('Quieta: lago o mar. Corriente: orilla o río'));B.addRow(_tr('Modo'),A.cb_modo);A.cb_preset.currentIndexChanged.connect(A._on_preset);C=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);C.accepted.connect(A.accept);C.rejected.connect(A.reject);B.addRow(C)
	def _on_preset(A,_i):
		B=A.cb_preset.currentData()=='Lava'
		if B:A.cb_modo.setCurrentIndex(1)
		A.cb_modo.setEnabled(not B)
	def valores(A):return A.cb_preset.currentData(),A.cb_modo.currentData()=='quieta'
class NewTextureDialog(QDialog):
	def __init__(A,parent=_A,titulo=_A,w=128,h=128,colores=256,pedir_medida=_B,pedir_color=_B,aviso='',paletas=_A,fmt=_A):
		F=colores;super().__init__(parent);A.setWindowTitle(titulo or _tr('Nueva textura'));A.setMinimumWidth(340);B=QFormLayout(A)
		if aviso:etiqueta=QLabel(aviso);etiqueta.setWordWrap(_B);B.addRow(etiqueta)
		A.fmt=fmt;A.tamanos=tamanos_de(fmt);A.cb_w=QComboBox();A.cb_h=QComboBox()
		for(D,G)in((A.cb_w,w),(A.cb_h,h)):
			for C in A.tamanos:D.addItem(f"{C} px",C)
			D.setCurrentIndex(A.tamanos.index(G)if G in A.tamanos else 4)
		A.cb_c=QComboBox();E=[A for A in builder.PALETAS if paletas is _A or A in paletas]
		for C in E:A.cb_c.addItem(_tr('{0} colores').format(C),C)
		A.cb_c.setCurrentIndex(E.index(F)if F in E else len(E)-1)
		if pedir_medida:B.addRow(_tr('Ancho'),A.cb_w);B.addRow(_tr('Alto'),A.cb_h)
		if pedir_color:B.addRow(_tr('Paleta'),A.cb_c)
		A.botones=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);A.botones.accepted.connect(A.accept);A.botones.rejected.connect(A.reject);B.addRow(A.botones)
		for D in(A.cb_w,A.cb_h):D.currentIndexChanged.connect(A._validar)
		A._validar()
	def _validar(A):B=medida_valida(A.cb_w.currentData(),A.cb_h.currentData(),A.fmt);A.botones.button(QDialogButtonBox.Ok).setEnabled(B)
	def values(A):return A.cb_w.currentData(),A.cb_h.currentData(),A.cb_c.currentData()
class TexturePicker(QDialog):
	def __init__(A,parent,m,sc,excluir,mensaje,ciclos=()):
		H=ciclos;super().__init__(parent);A.setWindowTitle(_tr('Elegir textura'));A.resize(520,460);E=QVBoxLayout(A);etiqueta=QLabel(mensaje);etiqueta.setWordWrap(_B);E.addWidget(etiqueta);A.list=QListWidget();A.list.setViewMode(QListWidget.IconMode);A.list.setIconSize(QSize(84,84));A.list.setGridSize(QSize(108,126));A.list.setResizeMode(QListWidget.Adjust);A.list.setMovement(QListWidget.Static);A.list.setUniformItemSizes(_B);A._indices=[]
		for C in m.textures:
			if C.index==excluir:continue
			B=QListWidgetItem(_tr('Textura {0}').format(C.index));D=sc.images[C.index]if C.index<len(sc.images)else _A
			if D is not _A:B.setIcon(QIcon(pil_to_pixmap(D,84)))
			B.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);A.list.addItem(B);A._indices.append(C.index)
		A.anim=_A
		if H:
			A.tabs=QTabWidget();A.tabs.tabBar().setObjectName(_o);A.tabs.addTab(A.list,_tr('Texturas'));A.anim=QListWidget();A.anim.setViewMode(QListWidget.IconMode);A.anim.setIconSize(QSize(84,84));A.anim.setGridSize(QSize(108,132));A.anim.setResizeMode(QListWidget.Adjust);A.anim.setMovement(QListWidget.Static)
			for(I,F)in enumerate(H):
				B=QListWidgetItem(_tr('Animación {0}\n{1} imágenes').format(I+1,len(F[_Y])));base=F[_Y][0]if F[_Y]else-1;D=sc.images[base]if 0<=base<len(sc.images)else _A
				if D is not _A:B.setIcon(QIcon(pil_to_pixmap(D,84)))
				B.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);A.anim.addItem(B)
			A.anim.itemDoubleClicked.connect(lambda _i:A.accept());A.tabs.addTab(A.anim,_tr('Animaciones'));E.addWidget(A.tabs,1)
		else:E.addWidget(A.list,1)
		G=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);G.accepted.connect(A.accept);G.rejected.connect(A.reject);E.addWidget(G);A.list.itemDoubleClicked.connect(lambda _i:A.accept())
		if A._indices:A.list.setCurrentRow(0)
	def es_animacion(A):return A.anim is not _A and A.tabs.currentIndex()==1 and A.anim.currentRow()>=0
	def chosen(A):
		if A.es_animacion():return A.anim.currentRow()
		B=A.list.currentRow();return A._indices[B]if 0<=B<len(A._indices)else _A
class SkyPicker(QDialog):
	def __init__(A,parent):
		super().__init__(parent);A.setWindowTitle(_tr('Cielos'));A.resize(620,520);E=QVBoxLayout(A);A.tabs=QTabWidget();A.tabs.tabBar().setUsesScrollButtons(_C);A._listas=[]
		for F in cielos.momentos():
			B=QListWidget();B.setViewMode(QListWidget.IconMode);B.setIconSize(QSize(110,110));B.setGridSize(QSize(134,152));B.setResizeMode(QListWidget.Adjust);B.setMovement(QListWidget.Static);B.setUniformItemSizes(_B)
			for archivo in cielos.texturas(F):
				G=cielos.imagen(archivo);C=QListWidgetItem(cielos.etiqueta(archivo))
				if G is not _A:C.setIcon(QIcon(pil_to_pixmap(G,110)))
				C.setData(Qt.UserRole,archivo);C.setTextAlignment(Qt.AlignHCenter|Qt.AlignBottom);B.addItem(C)
			B.itemDoubleClicked.connect(lambda _i:A.accept());A._listas.append(B);A.tabs.addTab(B,f"{_tr(F)} ({B.count()})")
		E.addWidget(A.tabs,1);D=QDialogButtonBox(QDialogButtonBox.Ok|QDialogButtonBox.Cancel);D.accepted.connect(A.accept);D.rejected.connect(A.reject);E.addWidget(D)
	def vacio(A):return all(A.count()==0 for A in A._listas)
	def chosen(A):C=A._listas[A.tabs.currentIndex()];B=C.currentItem();return B.data(Qt.UserRole)if B is not _A else _A
class _LuzWorker(QThread):
	resultado=pyqtSignal(object,str);terminado=pyqtSignal(object)
	def __init__(A,motor,lista,ajustes,sombras=_A,ao=_A,parent=_A):super().__init__(parent);A.motor=motor;A.luces=[luces.copiar(A)for A in lista];A.ajustes=luces.ajustes_de(ajustes);A.sombras=sombras;A.ao=ao;A.stop=_C;A._ultimo=_A
	def run(A):
		try:A.motor.trabajar(A.luces,A.ajustes,A._emitir,lambda:A.stop,A.sombras,A.ao)
		except Exception:0
		A.terminado.emit(A._ultimo)
	def _emitir(A,cols,texto):
		A._ultimo=cols
		if not A.stop:A.resultado.emit(cols,texto)
class MainWindow(QMainWindow):
	def __init__(A):
		I='Créditos';H='nota';E='variantes';super().__init__();A.setWindowTitle(TITULO);A.setAcceptDrops(_B);A._sel_rapida=SeleccionRapida(A);QApplication.instance().installEventFilter(A._sel_rapida);A.resize(1420,860);A._assets=tempfile.TemporaryDirectory(prefix='bma7_ui_');QApplication.instance().setPalette(palette());estilo_sliders(QApplication.instance());A.setStyleSheet(STYLE+build_arrows(A._assets.name));A.pck=_A;A.map=_A;A.formato=formato.TTT;A.map_entry=_A;A.scene=_A;A._agua=_A;A._agua_clave=_A;A._agua_capas=[];A._agua_imgs=[];A._agua_geo=_A;A._gei_geo=_A;A._prim={_H:0,_u:_A,_Ai:1,_f:_A,_d:'Y'};A._reducir_pct=50;A._vx=_A;A._vx_en_curso=_C;A._iman=_C;A._norm_clave=_A;A._norm_cache=[];A._mef=_A;A.path='';A.dirty=_C
		if os.path.isfile(recursos.icono()):A.setWindowIcon(QIcon(recursos.icono()))
		A._coll_saved=_A;A._sel_keys=[];A._geo_rows=_A;A._geo_base=_A;A._geo_pivot=_D,_D,_D;A._geo_mat=_A;A._geo_mode=_J;A._geo_state={};A._hidden_main=set();A.sec=_A;A.history=history.History();A._paint_buf=_A;A._paint_antes=_A;A._paint_n=0;A.luces=[];A.luz_ajustes=luces.ajustes_de(_A);A.luz_excluidas=set();A.normales_pend=set();A.luces_touched=_C;A._luz_snap=_A;A._luz_backup=_A;A._luz_mask=_A;A._luz_motor=_A;A._luz_worker=_A;A._luz_timer=QTimer(A);A._luz_timer.setSingleShot(_B);A._luz_timer.setInterval(240);A._luz_timer.timeout.connect(A._luz_lanzar);A._a_timer=QTimer(A);A._a_timer.setSingleShot(_B);A._a_timer.timeout.connect(A._select_all_disparo);A._a_ctx=_A;A._roto_activo=_C;A._roto_previo=_A;A._vistas={};A._view_tab=TAB_MAPA;A._vpivot=_A;A._sfx_apagado=0;A.sfx=_A;A.receptor=_A;A._port_ultimo=_A;A._sfx_sucio=_C;A.audio=Player(A);A._dest_t=_D;F=QWidget();B=QVBoxLayout(F);B.setContentsMargins(10,10,10,8);B.setSpacing(8);B.addWidget(A._build_topbar());A.tabs=QTabWidget();A.tabs.tabBar().setUsesScrollButtons(_C);G=A.tabs.tabBar().font();G.setBold(_B);A.tabs.tabBar().setFont(G);A._tab_mapa=A._build_map_tab();A.tabs.addTab(A._tab_mapa,_tr('Mapa'));A.textures_tab=TexturesTab();A.textures_tab.replace_requested.connect(A._on_replace_texture);A.textures_tab.replace_special_requested.connect(A._on_replace_special);A.textures_tab.delete_requested.connect(A._on_delete_texture);A.textures_tab.seleccion_pedida.connect(A._on_sel_textura);A.textures_tab.delete_special_requested.connect(A._on_delete_special);A.textures_tab.create_requested.connect(A._on_create_texture);A.textures_tab.export_all_requested.connect(A._on_export_all);A.textures_tab.edit_requested.connect(A._on_edit_texture);A.textures_tab.sky_requested.connect(A._on_sky_preset);A.textures_tab.anim.edited.connect(A._on_anim_edited);A.textures_tab.anim.assign_requested.connect(A._on_anim_assign);A.textures_tab.anim.unassign_requested.connect(A._on_anim_unassign);A.textures_tab.anim.create_requested.connect(A._on_anim_create);A.textures_tab.subtab_changed.connect(A._on_tex_subtab);A.textures_tab.obj_export_requested.connect(A._on_obj_export);A.textures_tab.obj_replace_requested.connect(A._on_obj_replace);A.tabs.addTab(A.textures_tab,_tr('Texturas'));A.uv_tab=UVTab();A.uv_tab.uv_edited.connect(A._on_uv_edited);A.tabs.addTab(A.uv_tab,_tr('UVs'));A.paint_tab=PaintTab();A.paint_tab.fill_requested.connect(A._on_paint_fill);A.paint_tab.settings_changed.connect(A._sync_paint);A.paint_tab.tool_changed.connect(A._sync_paint);A.paint_tab.clear_selection.connect(A.tree_clear_selection);A.paint_tab.option_changed.connect(A._on_paint_option);A.gl.paint_stroke.connect(A._on_paint_stroke);A.gl.paint_end.connect(A._on_paint_end);A.gl.paint_pick.connect(A._on_paint_pick);A.gl.paint_radius_changed.connect(A.paint_tab.set_radius);A.paint_tab.light_enter.connect(A._light_enter);A.paint_tab.light_apply.connect(lambda:A._light_exit(_B));A.paint_tab.light_cancel.connect(lambda:A._light_exit(_C));A.paint_tab.light_add.connect(A._light_add);A.paint_tab.light_delete.connect(A._light_delete);A.paint_tab.light_selected.connect(A._on_light_row);A.paint_tab.lights_changed.connect(A._on_lights_changed);A.paint_tab.exclusion_changed.connect(A._luz_excluir);A.paint_tab.light_exclude_clear.connect(A._luz_excluir_vaciar);A.paint_tab.light_preset.connect(A._luz_preset);A.gl.luz_selection.connect(A._on_luz_pick);A.gl.luz_edited.connect(A._on_luz_edited);A.gl.luz_dragging.connect(A._luz_recalc);A.tabs.addTab(A.paint_tab,_tr('Pintura de vértices'));A.part_tab=ParticlesTab();A.part_tab.changed.connect(A._on_particles);A.part_tab.add_requested.connect(A._on_add_particles);A.part_tab.remove_requested.connect(A._on_remove_particles);A.part_tab.salpicadura.connect(A._on_salpicadura);A.part_tab.salp_remove.connect(A._on_remove_salpicadura);A.part_tab.filtro_changed.connect(lambda rgba:A._on_agua_color(_v,rgba));A.part_tab.gei_edited.connect(A._on_geiser_edit);A.part_tab.gei_remove.connect(A._on_remove_geiser);A.part_tab.gei_seleccion.connect(A.gl.set_geiser_selection);A.part_tab.gei_add.connect(A._on_geiser_add);A.part_tab.gei_del.connect(A._on_geiser_del);A.part_tab.tor_changed.connect(A._on_tormenta);A.part_tab.tor_remove.connect(A._on_remove_tormenta);A.part_tab.lluvia_changed.connect(A._on_lluvia_velocidad);A.part_tab.lluvia_remove.connect(A._on_remove_lluvia);A.part_tab.capa_changed.connect(A._on_part_capa);A._presets_cache={A[_X]:{_E:A[_X],_AJ:[partpreset.imagen(A[_X],B)for B in range(len(A[E]))],E:[A[0]for A in A[E]],H:A.get(H,'')}for A in partpreset.PRESETS};A._cargar_presets(formato.TTT);A.clouds_tab=CloudsTab();A.clouds_tab.changed.connect(A._on_domo);A.clouds_tab.add_requested.connect(A._on_add_clouds);A.clouds_tab.remove_requested.connect(A._on_remove_clouds);A.clouds_tab.texture_requested.connect(A._on_cloud_texture);A.clouds_tab.tint_requested.connect(A._on_cloud_tint);A.clouds_tab.anim_requested.connect(A._on_cloud_anim);A.tabs.addTab(A.part_tab,_tr('Partículas'));A.agua_tab=AguaTab();A.agua_tab.edited.connect(A._on_agua_edit);A.agua_tab.seleccion.connect(A._on_agua_sel);A.agua_tab.color_changed.connect(A._on_agua_color);A.tabs.addTab(A.agua_tab,_tr('Agua/Lava'));A.tabs.addTab(A.clouds_tab,_tr('Nubes'));A.cman_tab=CmanTab();A.cman_tab.pose_changed.connect(A._refresh_cameras);A.cman_tab.camera_dirty.connect(A._mark_dirty);A.cman_tab.btn_view.clicked.connect(A._toggle_camera_view);A.tabs.addTab(A.cman_tab,_tr('Cámaras'));A.coll_tab=CollisionTab();A.coll_tab.bake_requested.connect(A._on_bake);A.coll_tab.clear_requested.connect(A._on_clear_collision);A.coll_tab.capture_requested.connect(A._on_capture_mesh);A.coll_tab.obj_requested.connect(A._on_obj_colision);A.coll_tab.reducir_requested.connect(A._on_reducir_piezas);A.coll_tab.clip_requested.connect(A._on_clip_mesh);A.coll_tab.brushes_changed.connect(A._refresh_brushes);A.coll_tab.xray_changed.connect(A._on_xray);A.coll_tab.aviso_estado.connect(lambda t:A.status.setText(t));A.tabs.addTab(A.coll_tab,_tr('Colisiones'));A.zones_tab=ZonesTab();A.zones_tab.changed.connect(A._mark_dirty);A._capas_previas=_A;A.destruct_tab=DestructTab();A.destruct_tab.view_changed.connect(A._sync_destruct);A.destruct_tab.hover_changed.connect(A._on_hover_destruct);A.destruct_tab.layers_changed.connect(A._sync_destruct_layers);A.destruct_tab.export_requested.connect(A._export_destruct);A.destruct_tab.import_requested.connect(A._import_destruct);A.destruct_tab.focus_requested.connect(A._focus_destruct);A.destruct_tab.select_requested.connect(A._select_destruct);A.destruct_tab.edited.connect(A._on_destruct_edit);A.destruct_tab.clock.playing_changed.connect(A._dest_play);A.destruct_tab.clock.time_changed.connect(A._dest_reloj);A.coll_tab.bake_destruct_requested.connect(A._on_bake_destruct);A.coll_tab.destruct_clear_requested.connect(A._on_clear_destruct_sub);A.coll_tab.destruct_load_requested.connect(A._on_load_destruct_sub);A.coll_tab.destruct_target_changed.connect(A._on_destruct_target);A.coll_tab.mode_cancelled.connect(A._on_mode_cancelled);A.coll_tab.mode_entered.connect(A._on_coll_mode_entered);A.coll_tab.spawn_requested.connect(A._on_spawn_brush);A.coll_tab.tool_changed.connect(A._refresh_brushes);A.tabs.addTab(A.destruct_tab,_tr('Destructibles'));A.objetos_tab=ObjetosTab();A.objetos_tab.seleccion.connect(A._on_objeto_sel_tab);A.objetos_tab.edited.connect(A._on_objeto_tab_edit);A.objetos_tab.play_toggled.connect(A.gl.set_obj_play);A.objetos_tab.frame_changed.connect(A.gl.set_obj_frame);A.objetos_tab.add_requested.connect(A._on_objeto_add);A.objetos_tab.dup_requested.connect(A._on_objeto_dup);A.objetos_tab.del_requested.connect(A._on_objeto_del);A.objetos_tab.export_requested.connect(A._on_objeto_export);A.objetos_tab.import_requested.connect(lambda:A._on_objeto_add(_A));A.gl.objeto_frame.connect(A.objetos_tab.set_frame);A.gl.objeto_play.connect(A.objetos_tab.set_play);A.gl.pose_mode_changed.connect(A._on_pose_mode);A.gl.hueso_selection.connect(A._on_hueso);A.gl.clave_requested.connect(A.objetos_tab.menu_clave);A.gl.hueso_editado.connect(A._on_hueso_editado);A.objetos_tab.simplificar.connect(A._on_simplificar);A.objetos_tab.duracion.connect(A._on_duracion);A.props.objeto_requested.connect(A._on_convertir_objeto);A.objetos_tab.pose_toggle.connect(lambda:A.gl.set_pose_mode(not A.gl.pose_mode));A.objetos_tab.clave.connect(A._on_clave);A.objetos_tab.linea_editada.connect(A._on_linea_editada);A.tabs.addTab(A.objetos_tab,_tr(_B1));A.sfx_tab=SfxTab();A.sfx_tab.changed.connect(A._on_sfx);A.sfx_tab.abrir_sfx.connect(A._sfx_abrir);A.sfx_tab.vista_cambiada.connect(A._sfx_vista);A.sfx_tab.cerrar_sfx.connect(A._sfx_cerrar);A.sfx_tab.guardar_sfx.connect(A._sfx_guardar);A.sfx_tab.reproducir.connect(A._sfx_reproducir);A.sfx_tab.exportar.connect(A._sfx_exportar);A.sfx_tab.reemplazar.connect(A._sfx_reemplazar);A.tabs.addTab(A.sfx_tab,_tr('SFX'));A.port_tab=PortTab();A.port_tab.abrir_receptor.connect(A._port_abrir_receptor);A.port_tab.cerrar_receptor.connect(A._port_cerrar_receptor);A.port_tab.portear.connect(A._port_ejecutar);A.port_tab.portear_lote.connect(A._port_lote);A.port_tab.ajustes_cambiados.connect(A._port_estimar);A.port_tab.resaltar_destruct.connect(A._port_resaltar);A.tabs.addTab(A.port_tab,_tr('Port'));A.tabs.addTab(A.zones_tab,_tr('Zonas'));A.credits_tab=CreditsTab();A.tabs.addTab(A.credits_tab,_tr(I))
		for(destino,J)in enumerate((A._tab_mapa,A.objetos_tab,A.textures_tab,A.uv_tab,A.paint_tab,A.part_tab,A.agua_tab,A.clouds_tab,A.coll_tab,A.destruct_tab,A.cman_tab,A.zones_tab,A.sfx_tab,A.port_tab,A.credits_tab)):
			D=A.tabs.indexOf(J)
			if D>=0 and D!=destino:A.tabs.tabBar().moveTab(D,destino)
		A._tabs_vacias();A.btn_cred=QToolButton();A.btn_cred.setText(_tr(I));A.btn_cred.setCheckable(_B);A.btn_cred.setCursor(Qt.PointingHandCursor);A.btn_cred.setStyleSheet(f"QToolButton {{ background: transparent; border: 0; border-bottom: 2px solid transparent; color: {DIM}; padding: 6px 12px; }}QToolButton:hover {{ color: {GOLD}; }}QToolButton:checked {{ color: {GOLD}; border-bottom: 2px solid {GOLD}; }}");A.btn_cred.clicked.connect(lambda:A.tabs.setCurrentIndex(TAB_CRED));A.tabs.setCornerWidget(A.btn_cred,Qt.TopRightCorner);A.tabs.currentChanged.connect(A._on_tab);B.addWidget(A.tabs,1);C=QHBoxLayout();C.setContentsMargins(0,0,0,0);A.status=QLabel(_tr('Abre un mapa para empezar'));A.status.setStyleSheet(f"color: {DIM};");C.addWidget(A.status,1);firma=QLabel(FIRMA);firma.setStyleSheet(f"color: {DIM};");C.addWidget(firma);B.addLayout(C);A.setCentralWidget(F);QApplication.instance().installEventFilter(A)
	def _build_topbar(A):
		D=QFrame();D.setObjectName(_AK);B=QHBoxLayout(D);B.setContentsMargins(10,8,10,8);B.setSpacing(10);F=QPushButton(_tr(_B2));F.clicked.connect(A.open_file);B.addWidget(F);A.btn_save=QPushButton(_tr('Guardar'));A.btn_save.setObjectName('primary');A.btn_save.clicked.connect(A.save);A.btn_save.setEnabled(_C);B.addWidget(A.btn_save);A.btn_save_as=QPushButton(_tr('Guardar como'));A.btn_save_as.clicked.connect(A.save_as);A.btn_save_as.setEnabled(_C);B.addWidget(A.btn_save_as);G=A.style();A.btn_undo=QPushButton();A.btn_undo.setIcon(G.standardIcon(QStyle.SP_ArrowBack));A.btn_undo.setFixedWidth(38);A.btn_undo.setEnabled(_C);A.btn_undo.clicked.connect(A._undo);B.addWidget(A.btn_undo);A.btn_redo=QPushButton();A.btn_redo.setIcon(G.standardIcon(QStyle.SP_ArrowForward));A.btn_redo.setFixedWidth(38);A.btn_redo.setEnabled(_C);A.btn_redo.clicked.connect(A._redo);B.addWidget(A.btn_redo);A.lbl_file=QLabel(_tr('ningún mapa cargado'));A.lbl_file.setObjectName('h1');B.addWidget(A.lbl_file);B.addStretch(1);A.chk_fly=QCheckBox(_tr('Modo vuelo  (V)'));A.chk_fly.setToolTip(_tr('Navegación WASD; mientras está activo no se puede seleccionar geometría'));A.chk_fly.stateChanged.connect(lambda st:A.gl.set_fly(bool(st)));B.addWidget(A.chk_fly);A.btn_fix=QPushButton(_tr(_B3));A.btn_fix.setToolTip(_tr('Limpia referencias rotas que dejan otras herramientas y que impiden dibujar partes'));A.btn_fix.clicked.connect(A._repair_map);A.btn_fix.setVisible(_C);B.addWidget(A.btn_fix);A.btn_lang=QToolButton();A.btn_lang.setObjectName('lang');A.btn_lang.setPopupMode(QToolButton.InstantPopup);A.btn_lang.setToolButtonStyle(Qt.ToolButtonTextOnly);A.btn_lang.setCursor(Qt.PointingHandCursor);A.btn_lang.setToolTip(_tr('Idioma de la herramienta'));A.btn_lang.setStyleSheet(f"QToolButton#lang {{ background: transparent; border: 1px solid {LINE}; border-radius: 5px; color: {DIM}; padding: 4px 22px 4px 10px; }}QToolButton#lang:hover {{ color: {GOLD}; border-color: {GOLD}; }}QToolButton#lang::menu-indicator {{ subcontrol-origin: padding; subcontrol-position: center right; right: 7px; }}");E=QMenu(A.btn_lang);H=QActionGroup(E);H.setExclusive(_B)
		for(I,etiqueta)in idioma.disponibles():C=E.addAction(etiqueta);C.setCheckable(_B);C.setChecked(I==idioma.actual());C.triggered.connect(lambda _c,k=I:A._cambiar_idioma(k));H.addAction(C)
		A.btn_lang.setMenu(E);A.btn_lang.setText(idioma.nombre(idioma.actual()));B.addWidget(A.btn_lang);return D
	def _cambiar_idioma(A,codigo):
		B=codigo
		if B==idioma.actual():return
		if A._hay_cambios():
			C=QMessageBox.question(A,_tr(_B4),_tr('Hay cambios sin guardar.\n\n¿Guardarlos antes de cambiar el idioma?'),QMessageBox.Save|QMessageBox.Discard|QMessageBox.Cancel,QMessageBox.Save)
			if C==QMessageBox.Cancel:A.btn_lang.setText(idioma.nombre(idioma.actual()));return
			if C==QMessageBox.Save:
				if A.dirty:A.save()
				if A._sfx_sucio:A._sfx_guardar()
				if A._hay_cambios():A.btn_lang.setText(idioma.nombre(idioma.actual()));return
		idioma.establecer(B);A.btn_lang.setText(idioma.nombre(B));A._reiniciar()
	def _reiniciar(A):
		A.dirty=_C;A._sfx_sucio=_C;B=list(sys.argv[1:])
		if A.path:B=[A.path]
		if getattr(sys,'frozen',_C):QProcess.startDetached(sys.executable,B)
		else:QProcess.startDetached(sys.executable,[os.path.abspath(sys.argv[0])]+B)
		A.close()
	def _build_map_tab(A):I=QWidget();D=QHBoxLayout(I);D.setContentsMargins(0,8,0,0);D.setSpacing(8);A.split=QSplitter(Qt.Horizontal);E=QFrame();E.setObjectName(_AK);F=QVBoxLayout(E);F.setContentsMargins(10,10,10,10);A.outliner=Outliner();A.outliner.selected.connect(A._on_outliner);A.outliner.visibility_changed.connect(A._on_visibility);A.outliner.focus_requested.connect(A._focus);A.outliner.reparent_requested.connect(A._reparent);A.outliner.export_requested.connect(A._export_mpart);A.outliner.import_requested.connect(A._import_mpart);A.outliner.virtual_selected.connect(A._on_virtual);F.addWidget(A.outliner);A.btn_normales=QPushButton(_tr(_Aj));A.btn_normales.setToolTip(_tr('Analiza la malla y voltea las tiras cuyas caras quedaron invertidas al portar el mapa; la iluminación y el pintado dependen de ellas'));A.btn_normales.setToolTipDuration(7000);A.btn_normales.clicked.connect(A._fix_normales);F.addWidget(A.btn_normales);A.split.addWidget(E);G=QFrame();G.setObjectName(_AK);B=QVBoxLayout(G);B.setContentsMargins(1,1,1,1);A.docbar_host=QWidget();A.docbar_host.setSizePolicy(QSizePolicy.Preferred,QSizePolicy.Fixed);C=QHBoxLayout(A.docbar_host);C.setContentsMargins(4,0,4,0);A.doc_bar=QTabBar();A.doc_bar.setObjectName(_o);A.doc_bar.addTab(_tr('Mapa principal'));A.doc_bar.setTabsClosable(_B);A.doc_bar.setTabButton(0,QTabBar.RightSide,_A);A.doc_bar.currentChanged.connect(A._on_doc_tab);A.doc_bar.tabCloseRequested.connect(lambda i:A._close_secondary());C.addWidget(A.doc_bar);C.addStretch(1);A.btn_sec=BotonSuelta(_tr(_B5),EXT_MAPA);A.btn_sec.setToolTip(_tr('También puedes soltar aquí el mapa'));A.btn_sec.clicked.connect(A._open_secondary);A.btn_sec.soltado.connect(A._open_secondary);A.btn_sec.setEnabled(_C);C.addWidget(A.btn_sec);A.btn_take=QPushButton(_tr(_B6));A.btn_take.setObjectName('primary');A.btn_take.setVisible(_C);A.btn_take.clicked.connect(A._take_from_secondary);C.addWidget(A.btn_take);B.addWidget(A.docbar_host);A.gl=GLView();A.view_home=B;A.gl.part_picked.connect(A._on_picked);A.gl.dest_picked.connect(A._on_dest_picked);A.gl.face_flip.connect(A._on_face_flip);A.gl.select_all_requested.connect(A._select_all_ctx);A.gl.fly_changed.connect(A._on_fly);A.gl.edit_click.connect(A._on_edit_click);A.gl.box_select.connect(A._on_box_select);A.gl.agua_click.connect(A._on_agua_click);A.gl.geiser_click.connect(A._on_geiser_click);A.gl.spawn_edited.connect(A._on_spawn_edited);A.gl.objeto_selection.connect(A._on_objeto_sel_visor);A.gl.objeto_edited.connect(A._on_objeto_visor_edit);A.gl.spawn_selection.connect(A._on_spawn_selection);A.gl.transform_update.connect(A._on_transform);A.gl.transform_done.connect(A._on_transform_done);A.gl.view_moved.connect(A._on_view_moved);A.gl.hide_requested.connect(A._on_hide);A.gl.isolate_requested.connect(A._on_isolate);A.gl.unhide_requested.connect(A.outliner.show_all);B.addWidget(A.gl);A.prim_bar=BarraPrimitivos();A.prim_bar.pedido.connect(A._on_primitivo);A.prim_bar.importar.connect(A._on_importar_obj);A.prim_bar.reducir.connect(A._on_reducir_partes);A.prim_bar.vertices.connect(A._on_vertices_tool);A.prim_bar.iman.connect(A._on_iman);A.prim_bar.setVisible(_C);B.addWidget(A.prim_bar);A.split.addWidget(G);H=QFrame();H.setObjectName(_AK);J=QVBoxLayout(H);J.setContentsMargins(10,10,6,10);A.props=Props();A.props.option_changed.connect(A._on_option);A.props.focus_requested.connect(A._focus);A.props.texture_changed.connect(A._on_part_texture);A.props.agua_requested.connect(A._on_convertir_agua);A.props.texture_pick_requested.connect(A._on_pick_texture);A.props.limits_changed.connect(A._on_limits);A.props.opacity_changed.connect(A._on_opacidad);A.props.destruction_changed.connect(A._on_destruction);A.props.light_changed.connect(A._on_light);A.props.tint_changed.connect(A._on_tint);A.props.anim_changed.connect(A._on_part_anim);A.props.moon_changed.connect(A._on_moon);J.addWidget(A.props);A.split.addWidget(H);A.split.setStretchFactor(0,0);A.split.setStretchFactor(1,1);A.split.setStretchFactor(2,0);A.split.setSizes([195,940,300]);A.split.setCollapsible(1,_C);D.addWidget(A.split);return I
	def _hay_cambios(A):return bool(A.dirty or A._sfx_sucio)
	def _confirmar_descartar(A,accion):
		if not A._hay_cambios():return _B
		return QMessageBox.question(A,_tr(_B4),_tr('El mapa tiene cambios sin guardar.\n\n¿{0} sin guardar?').format(accion),QMessageBox.Yes|QMessageBox.No,QMessageBox.No)==QMessageBox.Yes
	def _modo_aislado(A):
		if A.paint_tab.light_mode:A.status.setText(_tr('Aplica o cancela el modo luz antes de hacer otra cosa'));return _B
		if A.coll_tab.edit_mode:A.status.setText(_tr('Aplica o cancela el modo edición antes de hacer otra cosa'));return _B
		return _C
	def open_file(A):
		if A._modo_aislado():return
		if not A._confirmar_descartar(_B7):return
		B,C=QFileDialog.getOpenFileName(A,_tr(_B2),rutas.inicial(_AL),_tr(_B8))
		if B:A.abrir_ruta(B,confirmar=_C)
	def abrir_ruta(A,ruta,confirmar=_B):
		if A._modo_aislado():return
		if confirmar and not A._confirmar_descartar(_B7):return
		rutas.recordar(_AL,ruta);A.load(ruta)
	def dragEnterEvent(A,ev):
		if ruta_soltada(ev.mimeData(),EXT_MAPA):ev.acceptProposedAction()
	dragMoveEvent=dragEnterEvent
	def dropEvent(B,ev):
		A=ruta_soltada(ev.mimeData(),EXT_MAPA)
		if A:ev.acceptProposedAction();B.abrir_ruta(A)
	def _doc_formato(A):
		if A.secondary_active()and A.sec:return A.sec.get(_g,A.formato)
		return A.formato
	def _codec(A):return bma3 if A.formato==formato.BT3 else bma7
	def _colisor(A):return colision3 if A.formato==formato.BT3 else collision
	VISIBLES_SIN_MAPA=TAB_MAPA,TAB_SFX
	def _tabs_vacias(A):
		for B in range(A.tabs.count()):A.tabs.setTabVisible(B,B in A.VISIBLES_SIN_MAPA)
		A.tabs.setCurrentIndex(TAB_MAPA)
	def _modo(A,fmt):
		A.formato=fmt;bt3=fmt==formato.BT3;A.prim_bar.setVisible(_C);A.prim_bar.modo_vertices(_C);A._vx=_A;A.tabs.setTabVisible(TAB_OBJ,bt3);A.tabs.setTabVisible(TAB_UV,_B);A.tabs.setTabVisible(TAB_PINTURA,_B);A.tabs.setTabVisible(TAB_COL,_B);A.coll_tab.set_surfaces(A._colisor().SURFACES);A.coll_tab.set_formato(fmt);A.tabs.setTabVisible(TAB_TEX,_B);A.textures_tab.set_capacidades();B=A.tabs.currentIndex();A.part_tab.set_limites(partpreset.cantidad_max(fmt));A.clouds_tab.set_formato(fmt);A.port_tab.set_formato(fmt);A.port_tab.set_destructibles([{_p:A.index,_A5:sum(len(A.keys)for A in A.states)}for A in getattr(A,_Z,_A)or()]);A.port_tab.set_receptor(A.receptor[_E]if A.receptor else'');A.tabs.setTabVisible(TAB_PORT,_B);A.tabs.setTabVisible(TAB_CAM,_B);A.agua_tab.set_formato(fmt);A.tabs.setTabVisible(TAB_AGUA,bt3);A._cargar_presets(fmt)
		if bt3:A.tabs.setTabVisible(TAB_ZONAS,_C)
		A.sfx_tab.set_formato(fmt);A.destruct_tab.set_capacidades()
		if not A.tabs.isTabVisible(B):A.tabs.setCurrentIndex(TAB_MAPA)
		A.btn_save.setEnabled(_B);A.btn_save_as.setEnabled(_B);A.btn_sec.setEnabled(_B);A.btn_take.setVisible(_C);A.props.set_formato(fmt);A.props.set_read_only(_C);A.outliner.set_read_only(_C)
	def _load_bt3(A,path,pck,entry,mp):
		F=pck;B=mp;QApplication.setOverrideCursor(Qt.WaitCursor)
		try:C=scene.build(B)
		except Exception as G:QApplication.restoreOverrideCursor();marca.error(A,_tr(_B9),str(G));return
		QApplication.restoreOverrideCursor();A.sec=_A
		while A.doc_bar.count()>1:A.doc_bar.removeTab(1)
		A.pck,A.map,A.map_entry,A.scene=F,B,entry,C;A._tam_original=len(F.raw);A.path=path;A.dirty=_C;A.sfx=_A;A._sfx_sucio=_C;A._hidden_main=set();A._sel_keys=[];A._geo_state={};D=session.load(path);A.luces=(D or{}).get('luces')or[];A.luz_ajustes=luces.ajustes_de((D or{}).get(_BA));A.luz_excluidas=set((D or{}).get(_BB)or());A.luces_touched=_C;A.coll_tab.clear_brushes_all();A.coll_tab.scale_hint=max(5e1,C.focus_radius*.25);H=C.bbox[1][2]-C.bbox[0][2]if C.bbox else _D;A.coll_tab.clip_height=max(2e3,H*4.);A._cargar_colision_del_mapa(B,colision3)
		if D is not _A:A.coll_tab.apply_settings(D['settings']);A.coll_tab.load_brushes(D['brushes'],anadir=_B)
		A.coll_tab.selected=-1;A.coll_tab.list.setCurrentRow(-1);I=[A for A in B.sp2 if A.mesh];J=sum(len(A.mesh.faces)for A in I);A.coll_tab.set_stats(''if J else _tr(_AM));A.history.clear();A._sync_history();A._modo(formato.BT3);A._update_title();A.gl.set_luces(A.luces);A.paint_tab.load_lights(A.luces,A.luz_ajustes);A.gl.set_scene(C);A.outliner.load(B,C);A.props.sync_options(A.gl);A.props.show_limits(B.limits);A.props.clear_selection();A._show_ambient();A._sync_mapd_ui();A._sync_ground(B);A._sync_particles();A._sync_clouds();A.paint_tab.load_palette(vpaint.paleta(C));A.textures_tab.load(B,C);A.textures_tab.load_special(A._special_textures());A._sync_animadas();A._sync_sky_index();A._load_destructibles(B,C);A.uv_tab.clear();A.cman_tab.load(A._camaras(F),C.focus_radius*.12);tris=len(C.indices)//3;E=_tr(_BC).format(len(B.parts),len(C.vertices),tris,len(B.textures))
		if B.anomalies:E+=_tr(_BD).format(len(B.anomalies))
		E+=_tr(' · mapa de BT3')
		if A.gl.error:E=_tr(_BE).format(A.gl.error)
		A.status.setText(E)
	def _guardar_sesion(A,path):
		try:
			C=[A for A in A.coll_tab.brushes if getattr(A,'user',_B)];F=bool(C)or bool(A.luces)or bool(A.luz_excluidas);D=A.coll_tab.touched or A.luces_touched
			if F:
				destino=session.save(path,A.coll_tab.brushes,A.coll_tab.settings(),A.luces,A.luz_ajustes,A.luz_excluidas);A.luces_touched=_C
				if not D:return''
				B=[]
				if C:B.append(_tr('colisión'))
				if A.luces:B.append((_tr('{0} luz')if len(A.luces)==1 else _tr('{0} luces')).format(len(A.luces)))
				return _tr('\nSesión ({0}) en {1}').format(' y '.join(B),os.path.basename(destino))
			if D:
				E=session.path_for(path)
				if os.path.isfile(E):os.remove(E)
				A.luces_touched=_C
		except OSError as G:return _tr('\nNo se pudo guardar la sesión del mapa: {0}').format(G)
		return''
	def _camaras(C,pck):
		out=[]
		for A in pck.entries:
			if A.size>=80 and A.data[:3]==b'CMA':
				B=cman.parse(A.data,f"{_tr("Cámara")} {len(out)+1}")
				if B is not _A:B.entry=A.index;out.append(B)
		return out
	def load(A,path):
		F=path
		if A.paint_tab.light_mode:A._light_exit(_C)
		try:fmt,E,I,C=formato.abrir(F)
		except Exception as H:marca.error(A,_tr('No se pudo abrir'),str(H));return
		if fmt==formato.BT3:A._load_bt3(F,E,I,C);return
		QApplication.setOverrideCursor(Qt.WaitCursor)
		try:B=scene.build(C)
		except Exception as H:QApplication.restoreOverrideCursor();marca.error(A,_tr(_B9),str(H));return
		QApplication.restoreOverrideCursor();A.sec=_A
		while A.doc_bar.count()>1:A.doc_bar.removeTab(1)
		A.pck,A.map,A.map_entry,A.scene=E,C,I,B;A._tam_original=len(E.raw);A.path=F;A.dirty=_C;A._hidden_main=set();A.history.clear();A._sync_history();A.btn_save.setEnabled(_B);A.btn_save_as.setEnabled(_B);A.btn_sec.setEnabled(_B);A._modo(formato.TTT);A.props.set_read_only(_C);A.outliner.set_read_only(_C);A._update_title();A.gl.set_scene(B);A.outliner.load(C,B);A.props.sync_options(A.gl);A.props.show_limits(C.limits);A.paint_tab.load_palette(vpaint.paleta(B));A._sync_paint();A._sync_barrier();A._sync_repair();A.destruct_tab.set_selection(len(A._sel_keys)or len(A.gl.obj_sels));A._show_ambient();A._sync_mapd_ui();A.sfx=_A;A._sfx_sucio=_C;A._sync_ground(C);A._sync_particles();A._sync_clouds();A.cman_tab.load(A._camaras(E),B.focus_radius*.12);A.coll_tab.clear_brushes_all();A.coll_tab.scale_hint=max(5e1,B.focus_radius*.25);J=B.bbox[1][2]-B.bbox[0][2]if B.bbox else _D;A.coll_tab.clip_height=max(2e3,J*4.);D=session.load(F);A.luces=(D or{}).get('luces')or[];A.luz_ajustes=luces.ajustes_de((D or{}).get(_BA));A.luz_excluidas=set((D or{}).get(_BB)or());A.luces_touched=_C;A.gl.set_luces(A.luces);A.paint_tab.load_lights(A.luces,A.luz_ajustes);A._cargar_colision_del_mapa(C)
		if D is not _A:A.coll_tab.apply_settings(D['settings']);A.coll_tab.load_brushes(D['brushes'],anadir=_B)
		A.coll_tab.selected=-1;A.coll_tab.list.setCurrentRow(-1);K=[A for A in C.sp2 if A.mesh];L=sum(len(A.mesh.faces)for A in K);A.coll_tab.set_stats(''if L else _tr(_AM));A._sel_keys=[];A._geo_state={};A._hidden_main=set();A.props.clear_selection();A.paint_tab.load_palette(vpaint.paleta(B));A.textures_tab.load(C,B);A._sync_sky_index();A.textures_tab.load_special(A._special_textures());A._sync_animadas();A._sync_objetos();A.uv_tab.clear();A._load_zones(B);A._load_destructibles(C,B);tris=len(B.indices)//3;G=_tr(_BC).format(len(C.parts),len(B.vertices),tris,len(C.textures))
		if C.anomalies:G+=_tr(_BD).format(len(C.anomalies))
		M,N=E.round_trip();G+=_tr(' · reconstrucción verificada')if M else _tr(' · reconstrucción CON DIFERENCIAS ({0})').format(N)
		if A.gl.error:G=_tr(_BE).format(A.gl.error)
		A.status.setText(G)
	def doc_map(A):return A.sec[_A6]if A.sec and A.sec[_w]else A.map
	def doc_scene(A):return A.sec[_AN]if A.sec and A.sec[_w]else A.scene
	def secondary_active(A):return bool(A.sec and A.sec[_w])
	def _block_edit(A):
		if A.secondary_active():A.status.setText(_tr('El mapa secundario es solo de consulta'));return _B
		return _C
	def _open_secondary(A,ruta=''):
		B=ruta
		if A.map is _A or A._modo_aislado():return
		if not isinstance(B,str):B=''
		if not B:B,H=QFileDialog.getOpenFileName(A,_tr(_B5),rutas.inicial(_AL),_tr('Mapas (*.PCK1 *.pck1 *.PCK2 *.pck2 *.pak *.PAK);;Todos (*)'))
		if not B:return
		rutas.recordar(_AL,B)
		try:
			E,I,J,C=formato.abrir(B);QApplication.setOverrideCursor(Qt.WaitCursor)
			try:F=scene.build(C)
			finally:QApplication.restoreOverrideCursor()
		except Exception as G:marca.error(A,_tr('No se pudo abrir el secundario'),str(G));return
		A._close_secondary(silencioso=_B);D=os.path.splitext(os.path.basename(B))[0];A.sec={_A6:C,_AN:F,'name':D,'path':B,_g:E,_w:_C,_A7:set(),'history':history.History()};A.doc_bar.addTab(D);A.doc_bar.setCurrentIndex(1);A.status.setText(_tr('Secundario: {0} partes · {1} texturas').format(len(C.parts),len(C.textures)))
	def _close_secondary(A,silencioso=_C):
		if A.sec is _A:return
		A.sec=_A
		if A.doc_bar.count()>1:A.doc_bar.blockSignals(_B);A.doc_bar.removeTab(1);A.doc_bar.setCurrentIndex(0);A.doc_bar.blockSignals(_C)
		A._show_document(_C)
		if not silencioso:A.status.setText(_tr('Mapa secundario cerrado'))
	def _on_doc_tab(A,index):
		if A.sec is _A:return
		A._show_document(index==1)
	def _show_document(A,secundario):
		I='cam';H='sel';B=secundario
		if A.gl._tmode is not _A:A.gl.cancel_transform(_C)
		F=set(A.gl.hidden);G=np.array(A.gl.target),A.gl.dist,A.gl.yaw,A.gl.pitch
		if A.sec is not _A:
			if A.sec[_w]:A.sec[_A7]=F;A.sec[H]=list(A._sel_keys);A.sec[I]=G
			else:A._hidden_main=F;A._sel_main=list(A._sel_keys);A._cam_main=G
			A.sec[_w]=bool(B)
		D=A.doc_map();C=A.doc_scene()
		if D is _A:return
		A.gl.set_scene(C);E=A.sec.get(I)if B else getattr(A,'_cam_main',_A)
		if E is not _A:A.gl.target=np.array(E[0]);A.gl.dist,A.gl.yaw,A.gl.pitch=E[1:]
		A.gl.edit_mode=_C;A.outliner.load(D,C);A.props.sync_options(A.gl);A.props.show_limits(D.limits);A.props.clear_selection();J=A.sec[_A7]if B else getattr(A,'_hidden_main',set());A.outliner.apply_hidden({A for A in J if A in C.by_part});A.props.set_read_only(B);A.outliner.set_read_only(B);A.destruct_tab.set_read_only(B);A._load_destructibles(A.doc_map(),C);A._sync_barrier();K=(A.sec.get(H)if B else getattr(A,'_sel_main',_A))or[];A._set_selection([A for A in K if A in C.by_part],push=_C);A._sync_history();A._sync_take();A.uv_tab.clear();A._refresh_brushes();A.gl.update()
	def _take_from_secondary(A):
		if not A.secondary_active():return
		if A.tabs.currentIndex()==TAB_DEST:A._take_destruct();return
		if not A._sel_keys:return
		D=A.map.groups;B=QMenu(A)
		for C in range(len(D)):E=B.addAction(_tr('Añadir a Grupo {0:02d}').format(C));E.triggered.connect(lambda _c=_C,x=C:A._take_into(x))
		B.exec_(A.btn_take.mapToGlobal(A.btn_take.rect().bottomLeft()))
	def _take_destruct(A):
		B=A.destruct_tab.current()
		if B is _A or A.sec is _A:return
		try:C=mdest.inline(A.sec[_A6],B,f"secundario_{B.index}",A.sec.get(_g,A.formato))
		except Exception as D:marca.error(A,_tr('No se pudo traer'),str(D));return
		A._merge_destruct(C,'el secundario')
	def _take_into(A,destino):
		claves=sorted(A._sel_keys)
		if not claves:return
		try:D=mpart.inline(A.sec[_A6],claves,A.sec[_AN].part_names,A.sec.get(_g,A.formato));destino=A._destino_por_alfa(D,destino);F,B,E,C=A._merge_parts(D,destino)
		except Exception as G:marca.error(A,_tr(_h),str(G));return
		base=len(A.map.groups[destino].parts)
		if C is _A:C=[(destino,base+A)for A in range(B)]
		A.doc_bar.setCurrentIndex(0);A._rebuild_map(F,_tr('importar {0} partes del secundario').format(B),seleccion=C);extra=f" · {E} texturas añadidas"if E else'';A.status.setText(_tr('{0} partes traídas del secundario al grupo {1:02d}{2}').format(B,destino,extra))
	def _snap(B,indices):return{int(A):bytes(B.pck.entries[int(A)].data)for A in indices}
	def doc_history(A):
		if A.secondary_active():return A.sec['history']
		return A.history
	def _commit(A,label,before,sel_antes=_A):
		B=before;C={B:bytes(A.pck.entries[B].data)for B in B}
		if A.history.push(label,B,C,sel_antes,list(A._sel_keys)):A._sync_history();A._mark_dirty()
	def _sync_history(B):A=B.doc_history();B.btn_undo.setEnabled(A.can_undo());B.btn_redo.setEnabled(A.can_redo());B.btn_undo.setToolTip(_tr('Deshacer: {0}').format(A.undo_label())if A.can_undo()else _tr('Nada que deshacer'));B.btn_redo.setToolTip(_tr('Rehacer: {0}').format(A.redo_label())if A.can_redo()else _tr('Nada que rehacer'))
	def _undo(A):
		B=A.doc_history().undo()
		if B is _A:return
		A._restore(*B,verbo='Deshecho')
	def _redo(A):
		B=A.doc_history().redo()
		if B is _A:return
		A._restore(*B,verbo='Rehecho')
	def _restore(A,label,entries,seleccion,verbo='Deshecho'):
		B=entries
		if B:
			for(D,E)in B.items():A.pck.set_entry(D,E)
			if A.map_entry is not _A and A.map_entry.index in B:A._refresh_map()
			A._show_ambient();A._sync_mapd_ui();A.textures_tab.load_special(A._special_textures());A._sync_barrier();A._sync_particles();A._sync_clouds()
			if A.formato==formato.BT3:A._load_destructibles(A.map,A.scene,mantener=_B);A._sync_objetos()
			A._mark_dirty()
		C=A.doc_scene()
		if C is not _A:A._set_selection([A for A in seleccion if A in C.by_part],push=_C)
		A._sync_history();A.status.setText(_tr('{0}: {1}').format(verbo,label))
	def _refresh_map(A):
		D=A.pck.entries[A.map_entry.index];E=set(A.gl.hidden);seleccion=list(A._sel_keys);B=A._codec().parse(D.data);C=scene.build(B);A.map,A.map_entry,A.scene=B,D,C;A.gl.set_scene(C,keep_view=_B);A.gl.hidden=E;A.outliner.load(B,C);A.props.sync_options(A.gl);A.props.show_limits(B.limits);A.textures_tab.load(B,C);A.textures_tab.load_special(A._special_textures());A.uv_tab.clear();A.paint_tab.load_palette(vpaint.paleta(C))
		if A.formato==formato.BT3:A._sync_animadas();A._sync_sky_index();A._sync_ground(B);A._sync_particles();A._sync_clouds();A._load_destructibles(B,C);A._sel_keys=[];A._set_selection([A for A in seleccion if A in C.by_part],push=_C);return
		A._sync_sky_index();A._sync_barrier();A._sync_repair();A.destruct_tab.set_selection(len(A._sel_keys)or len(A.gl.obj_sels));A._sync_ground(B);A._sync_particles();A._sync_clouds();A._load_destructibles(B,C,mantener=_B);F=[A for A in B.sp2 if A.mesh];G=sum(len(A.mesh.faces)for A in F);A.coll_tab.set_stats(''if G else _tr(_AM));A._sync_geo_state();A._sel_keys=[];A._set_selection([A for A in seleccion if A in C.by_part],push=_C);A._refresh_brushes()
	def _update_title(A):B=os.path.splitext(os.path.basename(A.path))[0]if A.path else'';A.lbl_file.setText(B+(' *'if A.dirty else''));A.setWindowTitle(f"{B}{" *"if A.dirty else""} — {TITULO}"if A.path else TITULO)
	def _mark_dirty(A):A.dirty=_B;A._update_title()
	def _load_zones(A,sc):
		B=-1
		for C in pck_entradas(A.pck):
			if zones.valid(C.data):B=C.index;break
		if B<0:A.tabs.setTabVisible(TAB_ZONAS,_C);A.zones_tab.entry=-1;return
		A.zones_tab.load(B,A.pck.entries[B].data,top_view(sc));A.tabs.setTabVisible(TAB_ZONAS,_B)
	def _special_textures(F):
		bt3=F.formato==formato.BT3;out=[]
		for(C,H)in ESPECIALES_BT3 if bt3 else ESPECIALES:
			if C>=len(F.pck.entries):continue
			E=F.pck.entries[C].data
			if bt3 and C==ENTRADA_AGUA:A=agua3.parse(E).texturas
			elif bt3:A=ctex.parse(E,0)
			else:A=atex.parse(E)
			if bt3 and C==ENTRADA_NORMALES:A=[A for A in A if A.width>=agua3.LADO_MINIMO]
			D=_A
			if bt3 and C==ENTRADA_TORMENTA and len(A)==len(NOMBRES_TORMENTA):D=NOMBRES_TORMENTA
			if bt3 and C==ENTRADA_EFECTO:
				if len(A)==len(NOMBRES_SALPICADURA):D=NOMBRES_SALPICADURA
				elif len(A)==len(NOMBRES_GEISER):D=NOMBRES_GEISER
			J=ctex.decode if bt3 else textures.decode
			if not A:out.append({_P:C,_E:H,_H:_A,_M:_A,_o:0,_AO:0});continue
			for tex in A:K=D[tex.index]if D else H;out.append({_P:C,_E:K,_H:tex,_M:J(E,tex)[0],_o:0,_AO:0})
		G={}
		for B in out:G[B[_E]]=G.get(B[_E],0)+1
		I={}
		for B in out:B[_o]=I.get(B[_E],0);I[B[_E]]=B[_o]+1;B[_AO]=G[B[_E]]
		return out
	def _voltear(A,tiras):
		B=tiras
		if A.formato==formato.BT3:return bma3.flip_strips(A.map,B)
		return lightbake.voltear_tiras(A.map,B)
	def _on_export_all(A):
		if A.map is _A or not A.map.textures:return
		D=QFileDialog.getExistingDirectory(A,_tr('Carpeta donde exportar'),rutas.inicial(_i))
		if not D:return
		rutas.recordar(_i,D);base=os.path.join(D,os.path.splitext(os.path.basename(A.path or'mapa'))[0]);G=os.path.join(base,'especiales');QApplication.setOverrideCursor(Qt.WaitCursor);B=E=0
		try:
			os.makedirs(base,exist_ok=_B)
			for F in A.map.textures:
				H=A.scene.images[F.index]if F.index<len(A.scene.images)else _A
				if H is _A:E+=1;continue
				H.save(os.path.join(base,f"textura_{F.index:02d}.png"));B+=1
			for C in A.textures_tab.especiales:
				if C[_M]is _A:continue
				os.makedirs(G,exist_ok=_B);I=_tr(C[_E]).replace(' ','_').lower();C[_M].save(os.path.join(G,f"{C[_P]:02d}_{I}.png"));B+=1
		except OSError as J:QApplication.restoreOverrideCursor();marca.error(A,_tr(_AP),str(J));return
		QApplication.restoreOverrideCursor();aviso=_tr(' · {0} no se pudieron decodificar').format(E)if E else'';A.status.setText(_tr('{0} texturas exportadas en {1}{2}').format(B,os.path.basename(base),aviso));marca.info(A,_tr('Texturas exportadas'),_tr('{0} imágenes guardadas en:\n{1}').format(B,base))
	def _reload_special(A):A.textures_tab.load_special(A._special_textures())
	def _pick_image(B,ancho,alto):
		A,D=QFileDialog.getOpenFileName(B,f"Imagen de {ancho}×{alto}",rutas.inicial(_i),_tr(_BF))
		if not A:return
		rutas.recordar(_i,A);from PIL import Image
		try:return Image.open(A).convert(_c)
		except Exception as C:marca.error(B,_tr('No se pudo abrir la imagen'),str(C));return
	def _tabla_bt3(A):return ctex.tabla(A.map.data,A.map.textures)
	def _aplicar_tabla_bt3(A,tabla,etiqueta,mapa=_A):
		try:B=compactor3.compact(A.map,tex=tabla)
		except Exception as C:marca.error(A,_tr('No se pudo reconstruir la tabla de texturas'),str(C));return _C
		A._rebuild_map(B,etiqueta,mapa=mapa);return _B
	def _crear_textura_bt3(A):
		E=NewTextureDialog(A,paletas=(16,256),fmt=A.formato)
		if E.exec_()!=QDialog.Accepted:return
		ancho,B,F=E.values()
		if ancho<32 or B<32:marca.aviso(A,_tr(_AQ),_tr(_BG));return
		G=A._pick_image(ancho,B)
		if G is _A:return
		QApplication.setOverrideCursor(Qt.WaitCursor)
		try:C=A._tabla_bt3();C.append(ctex.nueva(ancho,B,F,G))
		finally:QApplication.restoreOverrideCursor()
		D=len(C)-1
		if A._aplicar_tabla_bt3(C,_tr(_BH).format(D)):A.textures_tab.list.setCurrentRow(D);A.status.setText(_tr(_BI).format(D,ancho,B,F))
	def _borrar_textura_bt3(A,index,sustituta):
		B=sustituta;QApplication.setOverrideCursor(Qt.WaitCursor)
		try:
			E=A._tabla_bt3();E.pop(index);G=B-1 if B>index else B;C=bytearray(A.map.data)
			for D in A.map.subgroups:tex=D.tex_index;F=G if tex==index else tex-1 if tex>index else tex;struct.pack_into('<H',C,D.offset,F);struct.pack_into('<H',C,D.offset+12,F)
			A.map.data=bytes(C)
		finally:QApplication.restoreOverrideCursor()
		A._aplicar_tabla_bt3(E,_tr(_BJ).format(index))
	def _medida_textura_bt3(A,indice,img,ancho,alto,colores):
		C=colores;B=indice;QApplication.setOverrideCursor(Qt.WaitCursor)
		try:D=A._tabla_bt3();D[B]=ctex.nueva(ancho,alto,C,img)
		finally:QApplication.restoreOverrideCursor()
		if A._aplicar_tabla_bt3(D,_tr('cambiar la textura {0}').format(B)):A.textures_tab.list.setCurrentRow(B);A.status.setText(_tr(_Ak).format(B,ancho,alto,C))
	def _on_create_texture(A):
		if A.map is _A or A._block_edit():return
		if A.formato==formato.BT3:A._crear_textura_bt3();return
		D=NewTextureDialog(A,fmt=A.formato)
		if D.exec_()!=QDialog.Accepted:return
		ancho,B,E=D.values();F=A._pick_image(ancho,B)
		if F is _A:return
		antes=A._snap([A.map_entry.index])
		try:G,C=builder.new_texture(A.map,ancho,B,E,F)
		except Exception as H:marca.error(A,_tr('No se pudo crear la textura'),str(H));return
		A.pck.set_entry(A.map_entry.index,G);A._refresh_map();A._commit(_tr(_BH).format(C),antes);A.textures_tab.list.setCurrentRow(C);A.status.setText(_tr(_BI).format(C,ancho,B,E))
	def _on_delete_texture(A,index):
		E='Textura {0} eliminada{1}'
		if A.map is _A or A._block_edit():return
		if len(A.map.textures)<=1:A.status.setText(_tr('El mapa debe conservar al menos una textura'));return
		B=[p for p in A.map.parts if p.tex_index==index];C=0
		if B:
			D=TexturePicker(A,A.map,A.scene,index,_tr('{0} partes usan la textura {1}. Elige con cuál sustituirla:').format(len(B),index))
			if D.exec_()!=QDialog.Accepted or D.chosen()is _A:return
			C=D.chosen()
		elif QMessageBox.question(A,_tr('Eliminar textura'),_tr('¿Seguro que quieres eliminar la textura {0}?').format(index),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		if A.formato==formato.BT3:A._borrar_textura_bt3(index,C);A.textures_tab.list.setCurrentRow(min(index,len(A.map.textures)-1));A.status.setText(_tr(E).format(index,_tr(' · {0} partes pasan a la {1}').format(len(B),C)if B else''));return
		try:F=builder.drop_texture(A.map,index,C)
		except Exception as G:marca.error(A,_tr(_AR),str(G));return
		A._rebuild_map(F,_tr(_BJ).format(index),seleccion=[]);A.textures_tab.list.setCurrentRow(min(index,len(A.map.textures)-1));extra=f" · {len(B)} partes pasan a la {C}"if B else'';A.status.setText(_tr(E).format(index,extra))
	def _on_delete_special(A,index):
		B=A.textures_tab.especiales[index]
		if B[_P]==ENTRADA_NORMALES and A._agua is not _A and any(A.relieve for A in A._agua.superficies):marca.error(A,_tr('No se puede eliminar'),_tr('Hay capas de agua con relieve que usan estas texturas. Quita primero el relieve de esas capas.'));return
		if B[_P]!=ENTRADA_BARRERA and QMessageBox.question(A,_tr('Eliminar textura especial'),_tr('¿Seguro que quieres eliminar {0}?').format(_tr(B[_E])),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		C=A.pck.entries[B[_P]];antes=A._snap([C.index]);A.pck.set_entry(C.index,_L);A._commit(_tr('eliminar {0}').format(B[_E]),antes);A.textures_tab.load_special(A._special_textures());A.status.setText(_tr('{0} eliminada').format(B[_E]))
	def _on_sel_textura(A,clase,indice):
		B=indice
		if A.map is _A:return
		if clase==_F:
			if A.formato!=formato.BT3:return
			A.tabs.setCurrentIndex(TAB_OBJ);A.objetos_tab.seleccionar(B);A.status.setText(_tr('Objeto {0} seleccionado').format(B+1));return
		claves=[(p.group,p.index)for p in A.map.parts if p.tex_index==B]
		if not claves:A.status.setText(_tr('Ninguna parte usa esta textura'));return
		A.tabs.setCurrentIndex(TAB_MAPA);A._set_selection(claves);A.gl.focus_selected();A.status.setText(_tr('{0} partes usan la textura {1}').format(len(claves),B))
	def _purge_textures(A):
		if A.map is _A:return 0
		C,B=builder.purge_textures(A.map)
		if not B:return 0
		A.pck.set_entry(A.map_entry.index,C);A._refresh_map();return len(B)
	def _compact(A):
		if A.map is _A:return 0
		C=len(A.map.data)
		try:B=compactor.compact(A.map);E=bma7.parse(B);D=compactor.verify(A.map,E)
		except Exception as F:A.status.setText(_tr('Compactación omitida: {0}').format(F));return 0
		if D:A.status.setText(_tr('Compactación omitida: ')+', '.join(D));return 0
		if len(B)>=C:return 0
		A.pck.set_entry(A.map_entry.index,B);A._refresh_map();return C-len(B)
	def _on_replace_special(A,index,img,medida=_A,colores=_A):
		F=colores;D=medida;C=img
		if A._block_edit():return
		if A.formato==formato.BT3:A._reemplazar_bt3(-1,C,especial=index);return
		B=A.textures_tab.especiales[index]
		if B.get(_AO,1)>1:marca.aviso(A,_tr(_j),_tr('Esta entrada guarda varias texturas y todavía no se pueden reemplazar por separado en TTT.'));return
		H=A.pck.entries[B[_P]];I=REGLAS.get(B[_P],{});E=B[_H]
		if D is _A:
			if E is _A:
				D,F=A._pedir_especial(B,C.size)
				if D is _A:return
			else:D,F=(E.width,E.height),E.n_colors
		ancho,G=D
		if C.size!=(ancho,G):C=C.convert(_c).resize((ancho,G))
		try:J=atex.build(ancho,G,F,C,I.get('marca',0))
		except Exception as K:marca.error(A,_tr(_j),str(K));return
		antes=A._snap([H.index]);A.pck.set_entry(H.index,J);verbo='crear'if E is _A else'reemplazar';A._commit(_tr('{0} {1}').format(verbo,B[_E]),antes);A.textures_tab.load_special(A._special_textures());A.textures_tab.list_esp.setCurrentRow(index);A._sync_barrier();A._sync_particles();A._sync_clouds();A._mark_dirty();A.status.setText(_tr('{0} · {1}×{2}, {3} colores').format(B[_E],ancho,G,F))
	def _pedir_especial(D,datos,tamano,colores=_A):
		B=datos;E=REGLAS.get(B[_P],{});A=E.get('medida');paletas=E.get('paletas');base=A or tamano;aviso=f"{B[_E]} debe ser de {A[0]}×{A[1]}."if A else f"{B[_E]}: elige tamaño y paleta."
		if paletas and len(paletas)==1:aviso+=_tr(' Solo admite {0} colores.').format(paletas[0])
		F=NewTextureDialog(D,B[_E],base[0],base[1],colores or(paletas[0]if paletas else 256),fmt=D.formato,pedir_medida=A is _A,pedir_color=not(paletas and len(paletas)==1),aviso=aviso,paletas=paletas)
		if F.exec_()!=QDialog.Accepted:return _A,_A
		ancho,G,C=F.values()
		if A:ancho,G=A
		if paletas:C=C if C in paletas else paletas[0]
		return(ancho,G),C
	def _on_edit_texture(A):
		if A.map is _A or A._block_edit():return
		H=A.textures_tab.current_special
		if H>=0:
			I=A.textures_tab.especiales[H];B,F=I[_H],I[_M]
			if B is _A or F is _A:return
			G,D=A._pedir_especial(I,(B.width,B.height),B.n_colors)
			if G is _A:return
			if(G[0],G[1],D)==(B.width,B.height,B.n_colors):return
			A._on_replace_special(H,F.convert(_c).resize(G),G,D);return
		C=A.textures_tab.current_index()
		if C<0 or C>=len(A.map.textures):return
		B=A.map.textures[C];F=A.scene.images[C]if C<len(A.scene.images)else _A
		if F is _A:return
		bt3=A.formato==formato.BT3;D=B.n_colors if B.n_colors in builder.PALETAS else 256;J=NewTextureDialog(A,_tr('Editar la textura {0}').format(C),B.width,B.height,D,fmt=A.formato,paletas=(16,256)if bt3 else _A)
		if J.exec_()!=QDialog.Accepted:return
		ancho,E,D=J.values()
		if(ancho,E,D)==(B.width,B.height,B.n_colors):return
		if bt3:
			if ancho<32 or E<32:marca.aviso(A,_tr(_AQ),_tr(_BG));return
			A._medida_textura_bt3(C,F.convert(_c).resize((ancho,E)),ancho,E,D);return
		antes=A._snap([A.map_entry.index])
		try:K=builder.replace_texture(A.map,C,F.convert(_c).resize((ancho,E)),ancho,E,D)
		except Exception as L:marca.error(A,_tr('No se pudo editar'),str(L));return
		A.pck.set_entry(A.map_entry.index,K);A._refresh_map();A._commit(_tr('editar la textura {0}').format(C),antes);A.textures_tab.list.setCurrentRow(C);A.status.setText(_tr(_Ak).format(C,ancho,E,D))
	def _reemplazar_bt3(A,index,img,especial=-1):
		C=img
		if especial>=0:E=A.textures_tab.especiales[especial];B,base=E[_H],A.pck.entries[E[_P]].data
		else:B,base=A.map.textures[index],A.map.data
		if B is _A:marca.aviso(A,_tr('Ranura vacía'),_tr('Todavía no se pueden crear texturas nuevas en un mapa de BT3.'));return
		if C.size!=(B.width,B.height):
			if not marca.pregunta(A,_tr('Ajustar la imagen'),_tr('La imagen es de {0}×{1} y la textura de {2}×{3}.\n\n¿Ajustarla a la medida de la textura?').format(C.size[0],C.size[1],B.width,B.height)):return
			C=C.resize((B.width,B.height))
		antes=A._snap([A.map_entry.index if especial<0 else A.textures_tab.especiales[especial][_P]]);QApplication.setOverrideCursor(Qt.WaitCursor)
		try:D=ctex.replace(base,B,C)
		except Exception as G:QApplication.restoreOverrideCursor();marca.error(A,_tr(_j),str(G));return
		QApplication.restoreOverrideCursor()
		if especial>=0:A.pck.set_entry(A.textures_tab.especiales[especial][_P],D);A._commit(_tr('reemplazar una textura especial'),antes);A.textures_tab.load_special(A._special_textures());A._sync_barrier();A._sync_particles();A._sync_clouds();A.status.setText(_tr('Textura especial reemplazada'));return
		A.map.data=D;A.pck.set_entry(A.map_entry.index,D);H,F=ctex.decode(D,B)
		if F:marca.error(A,_tr(_BK),F);return
		A.scene.images[index]=H;A._sync_tex_rota();A.gl.reload_textures();A.textures_tab.refresh_current();A.textures_tab.refresh_icon(index);A.outliner.refresh_icons(A.scene);A._commit(_tr('reemplazar la textura {0}').format(index),antes);A.status.setText(_tr(_BL).format(index))
	def _aviso_medida(A,ancho,alto):B=', '.join(str(A)for A in tamanos_de(A.formato));return _tr('Se admiten lados de {0}, con una proporción de 1:1, 1:2 o 1:4 en cualquier sentido.').format(B)
	def _on_replace_texture(A,index,img):
		C=img
		if A.formato==formato.BT3:A._reemplazar_bt3(index,C);return
		F=A.map.textures[index];D=C.size;C,ancho,B=ajustar_medida(C,A.formato)
		if not medida_valida(ancho,B,A.formato):marca.aviso(A,_tr(_AQ),A._aviso_medida(ancho,B));return
		if(ancho,B)!=D:A.status.setText(_tr('La imagen se redujo de {0}×{1} a {2}×{3} para este juego').format(D[0],D[1],ancho,B))
		E=F.n_colors if F.n_colors in builder.PALETAS else 256;G=NewTextureDialog(A,_tr('Paleta de la textura'),ancho,B,E,fmt=A.formato,pedir_medida=_C,aviso=_tr('Imagen de {0}×{1}. Elige la paleta.').format(ancho,B))
		if G.exec_()!=QDialog.Accepted:return
		E=G.values()[2];A._aplicar_textura(index,C,ancho,B,E,f"reemplazar la textura {index}")
	def _aplicar_textura(A,index,img,ancho,alto,colores,etiqueta):
		E=img;D=colores;C=alto;B=A.map.textures[index]
		if A.formato==formato.BT3:
			if(ancho,C,D)==(B.width,B.height,B.n_colors):A._reemplazar_bt3(index,E);return
			A._medida_textura_bt3(index,E,ancho,C,D);return
		antes=A._snap([A.map_entry.index])
		if(ancho,C,D)!=(B.width,B.height,B.n_colors):
			QApplication.setOverrideCursor(Qt.WaitCursor)
			try:I=builder.replace_texture(A.map,index,E,ancho,C,D)
			except Exception as F:QApplication.restoreOverrideCursor();marca.error(A,_tr(_j),str(F));return
			QApplication.restoreOverrideCursor();A.pck.set_entry(A.map_entry.index,I);A._refresh_map();A._commit(etiqueta,antes);A.textures_tab.list.setCurrentRow(index);A.status.setText(_tr(_Ak).format(index,ancho,C,D));return
		QApplication.setOverrideCursor(Qt.WaitCursor)
		try:G=textures.replace(A.map.data,A.map.textures[index],E)
		except Exception as F:QApplication.restoreOverrideCursor();marca.error(A,_tr(_j),str(F));return
		QApplication.restoreOverrideCursor();A.map.data=G;J,H=textures.decode(G,A.map.textures[index])
		if H:marca.error(A,_tr(_BK),H);return
		A.scene.images[index]=J;A.pck.set_entry(A.map_entry.index,G);A._sync_tex_rota();A.gl.reload_textures();A.textures_tab.refresh_current();A.textures_tab.refresh_icon(index);A.outliner.refresh_icons(A.scene);A._commit(etiqueta,antes);A.status.setText(_tr(_BL).format(index))
	def _selected_parts(A):
		if A.map is _A:return[]
		if A._sel_keys:return[A.map.groups[B].parts[C]for(B,C)in A._sel_keys]
		B=A.outliner.tree.currentItem();data=B.data(0,Qt.UserRole)if B else _A
		if data and data[0]==_Al:return list(A.map.groups[data[1]].parts)
		return[]
	def _shrink(E,tris,detail):
		if not tris:return tris
		C=[tuple((A[0],-A[2],A[1])for A in A)for A in tris];B,A=collision.weld(C);A,D=collision.filter_faces(B,A,_A,orient=_C);A,F=collision.simplify(B,A,D,detail,orient=_C);return[tuple(scene.conv(*B[A])for A in A)for A in A]
	def _solid_parts(A):
		B=[p for p in A._selected_parts()if(p.group,p.index)not in A.gl.hidden]
		if not A.coll_tab.skip_alpha.isChecked()or A.scene is _A:return B,0
		C=[]
		for p in B:
			tex=p.tex_index
			if 0<=tex<len(A.scene.tex_alpha)and A.scene.tex_alpha[tex]:continue
			C.append(p)
		return C,len(B)-len(C)
	def _on_clear_collision(A):
		if A.map is _A:return
		if QMessageBox.question(A,_tr('Borrar colisión'),_tr('Se quitará todo el suelo de colisión del mapa. ¿Continuar?'),QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes:return
		antes=A._snap([A.map_entry.index])
		if A.formato==formato.BT3:A.map.data=colision3.clear(A.map)
		else:A.map.data=collision.clear(A.map.data)
		A._reload_collision();A._commit(_tr('borrar la colisión'),antes);A.status.setText(_tr('Colisión eliminada'))
	def _reload_collision(A):C=A.map_entry;A.pck.set_entry(C.index,A.map.data);B=A._codec().parse(A.map.data,load_vertices=_C);A.map.sp2=B.sp2;A.map.header=B.header;scene.rebuild_collision(A.scene,A.map);A.gl.reload_lines();D=[A for A in A.map.sp2 if A.mesh];E=sum(len(A.mesh.faces)for A in D);A.coll_tab.set_stats(''if E else _tr(_AM));A._mark_dirty()
	def _on_pick_texture(A,keys):
		if A.map is _A or A._block_edit():return
		claves=list(keys)
		if not claves:return
		E={A.map.groups[B].parts[C].tex_index for(B,C)in claves};D=E.pop()if len(E)==1 else-1;F=A._ciclos_mapa();B=TexturePicker(A,A.map,A.scene,-1,_tr('Elige la textura para la selección'),F);B.list.setCurrentRow(D if 0<=D<B.list.count()else 0)
		if B.exec_()!=QDialog.Accepted:return
		C=B.chosen()
		if C is _A:return
		if B.es_animacion():A._asignar_animacion(claves,C)
		elif C!=D or len(claves)>1:A._on_part_texture(claves,C)
	def _asignar_animacion(A,claves,indice):
		D=indice;E=A._ciclos_mapa()
		if not 0<=D<len(E):return
		base=E[D][_Y][0];C=A.map;B,H=[],[]
		for(I,J)in claves:
			K=C.groups[I].parts[J];F=C.groups[I].subgroups[K.subgroup]
			if F not in B:B.append(F);H+=[(p.group,p.index)for p in F.parts]
		if not B:return
		if any(A.tex_index!=base for A in B):
			A._on_part_texture(H,base)
			for G in B:C.data=bma3.set_sub_textura(C.data,G,base);G.tex_index=G.tex_copy=base
			A.pck.set_entry(A.map_entry.index,C.data)
		A._aplicar_utx(E,{A.offset:D for A in B},_tr(_BM));A.status.setText(_tr(_BN))
	def _sync_sky_index(A):
		indices=[]
		if A.map is not _A and A.map.parts:
			fondo=[p for p in A.map.parts if p.group==GRUPO_CIELO]
			if not fondo:fondo=[A.map.parts[0]]
			B=len(A.map.textures);indices=sorted({p.tex_index for p in fondo if 0<=p.tex_index<B})
		A.textures_tab.set_sky_index(indices)
	def _on_sky_preset(A):
		if A.map is _A or A._block_edit():return
		E=A.textures_tab.current_index()
		if E<0 or E>=len(A.map.textures):return
		F=SkyPicker(A)
		if F.vacio():marca.info(A,_tr('Sin cielos'),_tr('No hay imágenes en la carpeta de cielos de la herramienta.'));return
		if F.exec_()!=QDialog.Accepted:return
		archivo=F.chosen()
		if not archivo:return
		B=cielos.imagen(archivo)
		if B is _A:marca.error(A,_tr('No se pudo abrir el cielo'),archivo);return
		D=B.size;B,ancho,C=ajustar_medida(B,A.formato)
		if not medida_valida(ancho,C,A.formato):marca.aviso(A,_tr(_AQ),_tr('{0} es de {1}×{2}.').format(archivo,*D)+'\n\n'+A._aviso_medida(ancho,C));return
		G=256 if A.formato==formato.BT3 else cielos.COLORES;A._aplicar_textura(E,B,ancho,C,G,_tr('aplicar el cielo {0}').format(archivo))
		if(ancho,C)!=D:A.status.setText(_tr('{0} se redujo de {1}×{2} a {3}×{4} para este juego').format(archivo,D[0],D[1],ancho,C))
	def _on_part_texture(A,keys,tex_index):
		B=tex_index
		if A.map is _A or A._block_edit():return
		antes=A._snap([A.map_entry.index]);claves=[keys]if isinstance(keys,tuple)else list(keys);C=[]
		for key in claves:
			D=A.map.groups[key[0]].parts[key[1]]
			if D.tex_index==B:continue
			A.map.data=bma7.set_part_texture(A.map.data,D,B);D.tex_index=B;E=A.scene.by_part.get(key)
			if E is not _A:
				E.tex=B;F=A.scene.images[B]if B<len(A.scene.images)else _A
				if F is not _A:E.alpha=bool(A.scene.tex_alpha[B])
			A.outliner.set_part_texture(key,B,A.scene);C.append(key)
		if not C:return
		A.pck.set_entry(A.map_entry.index,A.map.data);A.props.show_parts(A.map,A.scene,claves);A._load_uv(claves[-1])
		if any(A[0]==bma7.ANIM_GROUP for A in C):A._sync_tex_rota();A.gl.reload_textures()
		A.gl.update();A._commit(_tr('textura {0} en {1} partes').format(B,len(C)),antes);A.status.setText(f"{A.scene.part_names[C[0]]} usa ahora la textura {B}"if len(C)==1 else f"{len(C)} partes usan ahora la textura {B}")
	def _sync_tex_rota(A):
		if A.map is _A or A.scene is _A:return
		A.scene.tex_rota=scene.texturas_rotas(A.map)
	def _anim_paleta_ok(A,keys):
		B=[]
		for key in keys:
			D=A.map.groups[key[0]].parts[key[1]];C=D.tex_index
			if 0<=C<len(A.map.textures)and A.map.textures[C].n_colors>16:B.append(C)
		if not B:return _B
		return marca.pregunta(A,_tr('La textura no admite animación'),_tr('Las texturas {0} tienen más de 16 colores y TTT solo lee 4 bits por píxel en las partes animadas: en el juego saldrán a bandas. Reduce la paleta a 16 colores antes de animarlas.\n\n¿Animar de todas formas?').format(', '.join(str(A)for A in sorted(set(B)))))
	def _on_part_anim(A,keys,u,v):
		if A.map is _A or A._block_edit():return
		if(u or v)and A.formato==formato.TTT and not A._anim_paleta_ok(keys):A.props.show_anim(A.map,keys,getattr(A.scene,'cloud_parts',()));return
		antes=A._snap([A.map_entry.index]);C=bma7.anim_word(u,v);B=[]
		for key in keys:
			D=A.map.groups[key[0]].parts[key[1]]
			if D.anim==C:continue
			A.map.data=bma7.set_part_anim(A.map.data,D,u,v);D.anim=C;B.append(key)
		if not B:return
		A.pck.set_entry(A.map_entry.index,A.map.data);A.gl._anim_any=any(A.part.anim for A in A.scene.draws);A.gl.update();A._commit(_tr('animación en {0} partes').format(len(B)),antes);A.status.setText(f"{len(B)} partes sin animación"if not C else f"{len(B)} partes se mueven a velocidad {max(abs(u),abs(v))}")
	def _sync_take(A):
		if not A.secondary_active():A.btn_take.setVisible(_C);return
		B=A.tabs.currentIndex()==TAB_DEST;A.btn_take.setVisible(_B);A.btn_take.setText(_tr('Traer destructible')if B else _tr(_B6));A.btn_take.setEnabled(A.destruct_tab.current()is not _A if B else bool(A._sel_keys))
	def _pendientes_reparar(A):
		if A.map is _A:return 0,0,0,0
		B=compactor.dead_refs(A.map)
		if A.formato==formato.BT3:return B,0,0,0
		return(B,)+tuple(destruct_build.pendientes(A.map))
	def _sync_repair(A):B=sum(A._pendientes_reparar());A.btn_fix.setVisible(bool(B)and not A.secondary_active());A.btn_fix.setText(_tr('Reparar mapa  ({0})').format(B))
	def _repair_map(A):
		if A.map is _A or A._block_edit():return
		E,B,C,D=A._pendientes_reparar()
		if not(E or B or C or D):A.status.setText(_tr('El mapa no tiene referencias rotas'));return
		if QMessageBox.question(A,_tr(_B3),_tr('El mapa arrastra {0} referencias sueltas en el octree, {1} sub-objetos de destructibles sin dueño, {2} pistas de animación incompletas y {3} esferas envolventes en cero. Son restos de altas y bajas anteriores y dejan el sistema de destrucción sin responder en el juego.\n\n¿Repararlo?').format(E,B,C,D),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		antes=A._snap([A.map_entry.index]);F,G=compactor.repair_octree(A.map)if E else(A.map.data,0)
		if B or C or D:F,B,C,D=destruct_build.reparar(bma7.parse(F))
		A.pck.set_entry(A.map_entry.index,F);A._refresh_map();A._commit(_tr('reparar el mapa'),antes);A.status.setText(_tr('Reparado: {0} referencias, {1} sub-objetos, {2} pistas y {3} esferas').format(G,B,C,D))
	def _rayos_activos(A):
		B=A._mapd_entry()
		if B is _A or A.pck is _A or A.formato==formato.BT3:return _C
		C=mapd.particles(B.data);return partpreset.tapa_barrera(A._entry_size(partpreset.ENTRADA_RAYOS),C and C[_Q])
	def _sync_barrier(A):
		C=A.doc_map()
		if C is _A:A.gl.set_barrier(_A,_A);return
		if A._rayos_activos():A.gl.set_barrier(_A,_A);A.props.set_barrier_note(_B);return
		D=_A
		for B in A._special_textures():
			if B[_P]==20 and B.get(_o,0)==0:D=B[_M]
		A.gl.set_barrier(scene.barrier_mesh(C),D);A.props.set_barrier_note(_C)
	def _light_enter(A):
		if A.map is _A:A.status.setText(_tr('Abre un mapa antes de entrar en el modo luz'));return
		if A.secondary_active():A.status.setText(_tr('Vuelve al mapa principal para usar el modo luz'));return
		A._luz_snap=[luces.copiar(A)for A in A.luces],dict(A.luz_ajustes,ambiente=list(A.luz_ajustes['ambiente']));A._luz_backup=A.scene.vertices[:,5:8].copy();A._luz_mask=A._luz_mascara();A._luz_motor=lightbake.Motor(A.scene);A.paint_tab.load_parts(A.map,A.scene);A.paint_tab.set_light_mode(_B);A.gl.set_light_mode(_B);A.gl.set_luces(A.luces);A._sync_paint();A._sync_excluidas();A._luz_recalc();A.status.setText(_tr('Modo luz · coloca luces y sal con Aplicar o Cancelar'))
	def _tira_de_triangulo(E,tri):
		B,C=E.scene,E.map
		if B is _A or C is _A:return
		for A in B.draws:
			if not A.start//3<=tri<(A.start+A.count)//3:continue
			p=C.groups[A.part.group].parts[A.part.index]if A.part.group<len(C.groups)else _A
			if p is _A:return
			G=int(B.indices[tri*3])-A.vert_start;D=0
			for(H,I)in enumerate(p.dl.strips):
				F=len(I.vertices)
				if D<=G<D+F:return A.part.group,A.part.index,H,A
				D+=F
			return
	def _on_face_flip(A,tri):
		if A.tabs.currentIndex()!=TAB_MAPA or not A.gl.normal_mode:return
		C=A._tira_de_triangulo(int(tri))
		if C is _A:return
		D,E,F,H=C;clave=D,E,F
		if clave in A.normales_pend:A.normales_pend.discard(clave)
		else:A.normales_pend.add(clave)
		p=A.map.groups[D].parts[E];base=H.start
		for(I,J)in enumerate(p.dl.strips):
			G=len(J.triangles())
			if I==F:
				for B in range(base//3,(base+G*3)//3):K=A.scene.indices[B*3+1];A.scene.indices[B*3+1]=A.scene.indices[B*3+2];A.scene.indices[B*3+2]=K
				break
			base+=G*3
		A.gl.build_normales();A.gl.update();A.status.setText(_tr('{0} tiras marcadas para voltear · suelta Tab para aplicarlas').format(len(A.normales_pend))if A.normales_pend else _tr('Sin tiras marcadas'))
	def _aplicar_volteos(A):
		if not A.normales_pend or A.map is _A:A.normales_pend.clear();return
		C=sorted(A.normales_pend);A.normales_pend.clear();QApplication.setOverrideCursor(Qt.WaitCursor)
		try:antes=A._snap([A.map_entry.index]);D,B=A._voltear(C);A.pck.set_entry(A.map_entry.index,D);A._refresh_map()
		finally:QApplication.restoreOverrideCursor()
		A._commit(_tr('voltear caras ({0} tiras)').format(B),antes);A.status.setText(_tr('{0} tiras volteadas en el mapa').format(B))
	def _fix_normales(A):
		if A.map is _A or A._block_edit():return
		if A.paint_tab.light_mode:A.status.setText(_tr('Aplica o cancela el modo luz antes de corregir'));return
		B=QProgressDialog('Analizando la orientación de la malla…','Cancelar',0,0,A);B.setWindowTitle(_tr(_Aj));B.setWindowModality(Qt.ApplicationModal);B.setMinimumDuration(0);B.show()
		def E():QApplication.processEvents();return B.wasCanceled()
		try:C,G=lightbake.tiras_invertidas(A.map,A.scene,E)
		finally:B.reset()
		if C is _A:A.status.setText(_tr('Análisis cancelado, el mapa no se ha tocado'));return
		if not C:A.status.setText(_tr('Las caras de este mapa ya están bien orientadas'));return
		if QMessageBox.question(A,_tr(_Aj),_tr('{0} tiras del mapa tienen las caras invertidas.\n\nSe reescribirán con el orden de vértices correcto. La forma y las texturas no cambian, y podrás deshacerlo.\n\n¿Continuar?').format(len(C)),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		QApplication.setOverrideCursor(Qt.WaitCursor)
		try:antes=A._snap([A.map_entry.index]);F,D=A._voltear(C);A.pck.set_entry(A.map_entry.index,F);A._refresh_map()
		finally:QApplication.restoreOverrideCursor()
		A._commit(_tr('corregir normales ({0} tiras)').format(D),antes);A.status.setText(_tr('{0} tiras reescritas con las caras bien orientadas').format(D))
	def _luz_mascara(B):
		m=np.ones(len(B.scene.vertices),dtype=bool)
		for A in B.scene.draws:
			if A.part.group==0 or(A.part.group,A.part.index)in B.luz_excluidas:m[A.vert_start:A.vert_start+A.vert_count]=_C
		return m
	def _sync_excluidas(A):
		A.paint_tab.set_excluded(A.luz_excluidas)
		if A.paint_tab.light_mode:A.gl.set_marked([(A,(.95,.3,.3,_I))for A in A.luz_excluidas])
	def _luz_excluir(A,claves,fuera):
		if not A.paint_tab.light_mode:return
		claves={tuple(A)for A in claves};antes=set(A.luz_excluidas)
		if fuera:A.luz_excluidas|=claves
		else:A.luz_excluidas-=claves
		if A.luz_excluidas==antes:return
		A.luces_touched=_B;A._luz_repintar()
	def _luz_preset(A,clave):
		H='original'
		if not A.paint_tab.light_mode or A.scene is _A:return
		base=luces.ajustes_de(_A)
		if A.luces or A.luz_ajustes!=base:
			I=QMessageBox.question(A,_tr('Aplicar ambiente'),_tr('Se reemplazarán las luces y los ajustes actuales por los del ambiente elegido. ¿Quieres continuar?'),QMessageBox.Yes|QMessageBox.No,QMessageBox.No)
			if I!=QMessageBox.Yes:return
		A._luz_timer.stop();A._luz_parar();D,radio=A.scene.focus_center,A.scene.focus_radius
		if radio<=_I:D,radio=A.scene.center,A.scene.radius*.4
		if clave==H:
			QApplication.setOverrideCursor(Qt.WaitCursor)
			try:B,J=lightbake.ajustar_original(A._luz_motor,A._luz_backup,lambda:_C)
			finally:QApplication.restoreOverrideCursor()
			if B is _A:A.status.setText(_tr('No se pudo analizar el mapa original'));return
			E=[]
			for(K,L,M)in J:C=luces.nueva(luces.SOL,D,radio,len(E)+1);C[_E]='Sol del original';C[_U]=list(L);C['energia']=M;C[_G]=[float(D[A]+K[A]*radio*1.4)for A in range(3)];C['mira']=[float(A)for A in D];E.append(C)
		else:
			B=luces.ajustes_de_preset(clave);E=luces.luces_de_preset(clave,D,radio)
			if B is _A:return
		for F in('sesgo','sombra_lejana'):B[F]=A.luz_ajustes.get(F,B.get(F))
		A.luces[:]=E;A.luz_ajustes.clear();A.luz_ajustes.update(B);A.luces_touched=_B;A._luz_motor.caches.clear();A._luz_motor.rebote_arr=_A;A._luz_motor._reb_clave=_A;A.gl.set_luces(A.luces);A.gl.clear_luz_selection()
		if clave==H and A.luces:
			QApplication.setOverrideCursor(Qt.WaitCursor)
			try:
				A._luz_motor.trabajar(A.luces,A.luz_ajustes,lambda _c,_t:_A,lambda:_C,4,A._luz_motor.ao_n);G=A._luz_motor.calibrar(A._luz_backup,A.luces,A.luz_ajustes)
				if G:A.luz_ajustes['exposicion']=round(G,3)
			finally:QApplication.restoreOverrideCursor()
		A.paint_tab.load_lights(A.luces,A.luz_ajustes);A.paint_tab.select_light(0 if A.luces else _A);A._luz_recalc();A.status.setText(f"Ambiente aplicado: {luces.NOMBRES_PRESET.get(clave,clave)} · {len(A.luces)} luces")
	def _luz_excluir_vaciar(A):
		if not A.luz_excluidas:return
		A.luz_excluidas=set();A.normales_pend=set();A.luces_touched=_B;A._luz_repintar()
	def _luz_repintar(A):
		if A._luz_backup is not _A:A.scene.vertices[:,5:8]=A._luz_backup
		A._luz_mask=A._luz_mascara();A._sync_excluidas();A._luz_recalc()
	def _luz_recalc(A):
		if not A.paint_tab.light_mode or A.scene is _A or A._luz_motor is _A:return
		if A._luz_worker is not _A:A._luz_worker.stop=_B
		B=A.scene;C=lightbake.a_colores(A._luz_motor.compuesto(A.luces,A.luz_ajustes));m=A._luz_mask;B.vertices[m,5:8]=C[m];A.gl.light_lit=_B;A.gl.refresh_colors();A._luz_timer.start()
	def _luz_parar(B):
		A,B._luz_worker=B._luz_worker,_A
		if A is not _A:A.stop=_B;A.wait(3000)
	def _luz_lanzar(A):
		if not A.paint_tab.light_mode or A._luz_motor is _A:return
		if A.gl._lz_mode is not _A:A._luz_timer.start();return
		A._luz_parar()
		if not A._luz_motor.pendientes(A.luces)and A._luz_motor.ao_n>=lightbake.AO_MUESTRAS and not A.luz_ajustes.get('rebote',_B):return
		B=_LuzWorker(A._luz_motor,A.luces,A.luz_ajustes,parent=A);B.resultado.connect(A._on_luz_resultado);A._luz_worker=B;B.start()
	def _on_luz_resultado(A,compuesto,texto):
		if not A.paint_tab.light_mode or A.scene is _A:return
		B=lightbake.a_colores(compuesto);m=A._luz_mask;A.scene.vertices[m,5:8]=B[m];A.gl.light_lit=_B;A.gl.refresh_colors();A.status.setText(texto)
	def _light_exit(A,aplicar):
		if not A.paint_tab.light_mode:return
		if aplicar and A.luces and A.map is not _A:
			if not A._luz_hornear():return
		if not aplicar and A._luz_snap is not _A:antes,B=A._luz_snap;A.luces[:]=antes;A.luz_ajustes.clear();A.luz_ajustes.update(B);A.paint_tab.load_lights(A.luces,A.luz_ajustes)
		elif A._luz_snap is not _A:
			antes,B=A._luz_snap
			if A.luces!=antes or A.luz_ajustes!=B:A.luces_touched=_B
		A._luz_snap=_A;A._luz_timer.stop();A._luz_parar();A._luz_motor=_A
		if A._luz_backup is not _A and A.scene is not _A:A.scene.vertices[:,5:8]=A._luz_backup
		A._luz_backup=_A;A._luz_mask=_A;A.paint_tab.set_light_mode(_C);A.gl.set_light_mode(_C);A.gl.set_marked([]);A.gl.refresh_colors();A._sync_paint();C=len(A.luces)
		if aplicar:return
		A.status.setText(_tr('Modo luz cancelado'))
	def _luz_objetivo(B):
		C=len(B.scene.vertices);m=np.ones(C,dtype=bool)
		for A in B.scene.draws:
			clave=A.part.group,A.part.index;D=clave in B.luz_excluidas or A.part.group==0 and not B.paint_tab.bake_sky()
			if D:m[A.vert_start:A.vert_start+A.vert_count]=_C
		return np.nonzero(m)[0]
	def _luz_hornear(A):
		E='cols';D=A._luz_objetivo()
		if not len(D):A.status.setText(_tr('No hay vértices que pintar con este alcance'));return _C
		A._luz_timer.stop();A._luz_parar();B=QProgressDialog('Calculando la iluminación final…','Cancelar',0,0,A);B.setWindowTitle(_tr('Horneando la iluminación'));B.setWindowModality(Qt.ApplicationModal);B.setMinimumDuration(0);F={E:_A};C=_LuzWorker(A._luz_motor,A.luces,A.luz_ajustes,lightbake.SOMBRA_FINAL,lightbake.AO_FINAL,parent=A);C.resultado.connect(lambda c,t:(B.setLabelText(t),F.__setitem__(E,c)));C.terminado.connect(lambda _c:B.reset());A._luz_worker=C;C.start();B.exec_()
		if B.wasCanceled():C.stop=_B
		C.wait(10000);A._luz_worker=_A;G=F[E]
		if G is _A:A.status.setText(_tr('Horneado cancelado, el mapa no se ha tocado'));return _C
		if A._luz_backup is not _A:A.scene.vertices[:,5:8]=A._luz_backup
		H=lightbake.hornear(G[D]);antes=A._snap([A.map_entry.index]);I=vpaint.escribir(A.scene,D,H.astype(np.float32)/255.);A.map.data=A._codec().set_vertex_colors(A.map.data,I);A.pck.set_entry(A.map_entry.index,A.map.data);A._luz_backup=A.scene.vertices[:,5:8].copy();A.paint_tab.load_palette(vpaint.paleta(A.scene));A._commit(_tr('iluminación horneada'),antes);A.status.setText(_tr('{0:,} vértices pintados con la iluminación').format(len(D)));return _B
	def _light_add(A,tipo):
		if A.scene is _A:return
		E=sum(1 for A in A.luces if A['tipo']==tipo)+1;B,radio=A.scene.focus_center,A.scene.focus_radius
		if radio<=_I:B,radio=A.scene.center,A.scene.radius*.4
		C=luces.nueva(tipo,B,radio,E);A.luces.append(C);D=len(A.luces)-1;A.gl.set_luces(A.luces);A.gl.set_luz_seleccion({D});A.paint_tab.refresh_lights(D);A._luz_recalc();A.status.setText(_tr('{0} añadida · G para moverla').format(C[_E]))
	def _light_delete(A):
		B=set(A.gl.luz_sels);C=A.paint_tab.current_light()
		if not B and C>=0:B={C}
		if not B:return
		for D in sorted(B,reverse=_B):
			if 0<=D<len(A.luces):del A.luces[D]
		A.gl.clear_luz_selection();A.gl.set_luces(A.luces);A.paint_tab.refresh_lights(-1);A._luz_recalc();A.status.setText(_tr('Luz eliminada')if len(B)==1 else _tr('{0} luces eliminadas').format(len(B)))
	def _on_light_row(A,fila):A.gl.set_luz_seleccion({fila}if fila>=0 else set())
	def _on_luz_pick(A,fila):A.paint_tab.select_light(fila if fila>=0 else _A)
	def _on_luz_edited(A):A._luz_recalc()
	def _on_lights_changed(A):A._luz_recalc()
	def _sync_paint(A):
		C=A.tabs.currentIndex()==TAB_PINTURA and A.map is not _A and not A.secondary_active()
		if A.paint_tab.light_mode:A.gl.set_paint(_C);A.gl.set_fly(_C);return
		D=C and A.paint_tab.painting();A.gl.set_paint(D,A.paint_tab.radius())
		if not C:return
		A.gl.set_fly(_C);B=len(A._sel_keys)
		if D:A.paint_tab.set_info(_tr('Se pinta solo la selección')if A.paint_tab.only_selection()and B else'')
		else:A.paint_tab.set_info(_tr('{0} partes seleccionadas').format(B)if B else _tr(_Am))
	def _paint_draws(A):
		B=A.gl.visible_draws()
		if A.paint_tab.only_selection()and A._sel_keys:claves=set(A._sel_keys);B=[A for A in B if(A.part.group,A.part.index)in claves]
		return B
	def _paint_hit(A,x,y,dibujos):
		B=dibujos
		if not B or A.scene is _A or A.scene.indices is _A:return
		if A.gl._soup is _A:A.gl._soup=picking.triangle_soup(A.scene)
		C=picking.candidates(A.scene,B,A.gl.mvp(),x,y,A.gl.width(),A.gl.height(),A.gl._soup);return _A if not C else np.asarray(C[0][2],dtype=np.float32)
	def _paint_world_radius(A,punto):
		C=max(1,A.gl.height());D=float(np.linalg.norm(punto-A.gl.eye()));B=A.paint_tab.radius()/C
		if A.gl.ortho:return B*A.gl.dist
		return B*2.*math.tan(math.radians(25.))*D
	def _on_paint_stroke(A,x,y,primero):
		if A.map is _A or A.scene is _A or A._block_edit():return
		C=A._paint_draws();D=A._paint_hit(x,y,C)
		if D is _A:return
		if primero or A._paint_buf is _A:A._paint_antes=A._snap([A.map_entry.index]);A._paint_buf=bytearray(A.map.data);A._paint_n=0
		B,E=vpaint.pincel(A.scene,vpaint.mascara(A.scene,C),D,A._paint_world_radius(D),A.gl.eye(),A.paint_tab.only_facing())
		if B is _A:return
		G=vpaint.aplicar(A.scene,B,E,A.paint_tab.color,A.paint_tab.mode(),A.paint_tab.force());alfa=A.paint_tab.opacidad();F=_A if alfa is _A else vpaint.aplicar_alfa(A.scene,B,E,alfa,A.paint_tab.force());vpaint.volcar(A._paint_buf,vpaint.escribir(A.scene,B,G,F));A._paint_n+=len(B)
		if F is not _A:scene.refrescar_alpha(A.scene,C)
		A.gl.refresh_colors()
	def _on_paint_end(A):
		if A._paint_buf is _A:return
		B,antes,C=bytes(A._paint_buf),A._paint_antes,A._paint_n;A._paint_buf=_A;A._paint_antes=_A
		if not C:return
		A.map.data=B;A.pck.set_entry(A.map_entry.index,B);A._commit(_tr('pintura de vértices'),antes);A.status.setText(_tr('{0} vértices pintados').format(C))
	def _on_paint_pick(A,x,y):
		if A.scene is _A:return
		B=A._paint_draws();C=A._paint_hit(x,y,B)
		if C is _A:return
		D=vpaint.mascara(A.scene,B).nonzero()[0];pos=A.scene.vertices[D,0:3];E=int(D[int(np.argmin(np.linalg.norm(pos-C,axis=1)))]);A.paint_tab.set_color(vpaint.color_en(A.scene,E));A.status.setText(_tr('Color tomado del mapa'))
	def _on_paint_fill(A,color):
		if A.map is _A or A.scene is _A or A._block_edit():return
		if not A._sel_keys:A.status.setText(_tr('Selecciona antes las partes que quieres rellenar'));return
		B=vpaint.vertices_de(A.scene,A._sel_keys)
		if not len(B):return
		antes=A._snap([A.map_entry.index]);C=np.ones(len(B),dtype=np.float32);D=vpaint.aplicar(A.scene,B,C,color,'mezclar',_I);alfa=A.paint_tab.opacidad();E=vpaint.escribir(A.scene,B,D,alfa);A.map.data=A._codec().set_vertex_colors(A.map.data,E);A.pck.set_entry(A.map_entry.index,A.map.data)
		if alfa is not _A:scene.refrescar_alpha(A.scene,[A.scene.by_part[B]for B in A._sel_keys if B in A.scene.by_part])
		A.gl.refresh_colors();A._commit(_tr('relleno de color'),antes);A.status.setText(_tr('{0} vértices rellenados').format(len(B)))
	def save(A):
		if A.pck is _A or A._modo_aislado():return
		A._write(A.path)
	def save_as(A):
		C='guardar'
		if A.pck is _A or A._modo_aislado():return
		D=A.path or rutas.inicial(C,os.path.basename(A.path or''));B,E=QFileDialog.getSaveFileName(A,_tr('Guardar mapa'),D,_tr(_B8))
		if B:rutas.recordar(C,B);A.path=B;A._write(B)
	def _aviso_tamano(B,size):
		base=getattr(B,_BO,0);A=''
		if base:A=_tr('\n\n{0:+.0f} % respecto al archivo original ({1:,} bytes).').format(1e2*size/base-1e2,base)
		limite=formato.LIMITE.get(B.formato,0)
		if limite:A+=_tr('\n{0:.0f} % del límite.').format(1e2*size/limite)
		return A
	def _write_bt3(A,path):
		C=path;D=compactor3.compact(A.map);F=bma3.parse(D);E=compactor3.verify(A.map,F)
		if E:marca.error(A,_tr(_A8),_tr('La reconstrucción no superó la verificación: {0}').format(', '.join(E)));A.status.setText(_tr(_An));return
		A.pck.set_entry(A.map_entry.index,D)
		for B in getattr(A.cman_tab,'cameras',[]):
			if not B.dirty:continue
			B.signature=cman.SIGNATURE;A.pck.set_entry(B.entry,cman.build(B));B.dirty=_C
		try:size=A.pck.save(C)
		except Exception as G:marca.error(A,_tr(_A8),_tr(_BP).format(G));A.status.setText(_tr(_An));return
		H=A._guardar_sesion(C);A.dirty=_C;A._update_title();A.status.setText(_tr('Guardado en {0} · {1:,} bytes').format(os.path.basename(C),size));marca.info(A,_tr(_BQ),_tr(_BR).format(os.path.basename(C),size,H)+A._aviso_tamano(size))
	def _write(A,path):
		B=path
		if A.formato==formato.BT3:A._write_bt3(B);return
		D=A._purge_textures();E=A._compact()
		if A.zones_tab.entry>=0:
			F=A.zones_tab.result()
			if F is not _A:A.pck.set_entry(A.zones_tab.entry,F)
		for C in getattr(A.cman_tab,'cameras',[]):
			if not C.dirty:continue
			C.signature=cman.SIGNATURE;A.pck.set_entry(C.entry,cman.build(C));C.dirty=_C
		try:size=A.pck.save(B)
		except Exception as G:marca.error(A,_tr(_A8),_tr(_BP).format(G));A.status.setText(_tr(_An));return
		H=A._guardar_sesion(B);A.dirty=_C;A._update_title();extra=''
		if D:extra+=f" · {D} texturas sin usar eliminadas"
		if E:extra+=f" · {E/1024:.0f} KB recuperados al compactar"
		A.status.setText(f"Guardado en {os.path.basename(B)} · {size:,} bytes{extra}");marca.info(A,_tr(_BQ),_tr(_BR).format(os.path.basename(B),size,H)+A._aviso_tamano(size))
	def _on_tab(A,index):
		if A.paint_tab.light_mode and index!=TAB_PINTURA:A.status.setText(_tr('Aplica o cancela el modo luz antes de salir'));A.tabs.blockSignals(_B);A.tabs.setCurrentIndex(TAB_PINTURA);A.tabs.blockSignals(_C);return
		if A.coll_tab.edit_mode and index!=TAB_COL:A.status.setText(_tr('Aplica o cancela el modo edición antes de salir'));A.tabs.blockSignals(_B);A.tabs.setCurrentIndex(TAB_COL);A.tabs.blockSignals(_C);return
		A.btn_cred.setChecked(index==TAB_CRED);A.gl.force_particles=index in SOLO_VISTA;A._sfx_vista()
		if index not in(TAB_MAPA,TAB_DEST)and A.secondary_active():A.doc_bar.setCurrentIndex(0)
		destino={TAB_TEX:A.textures_tab,TAB_UV:A.uv_tab,TAB_COL:A.coll_tab,TAB_CAM:A.cman_tab,TAB_DEST:A.destruct_tab,TAB_PINTURA:A.paint_tab,TAB_PART:A.part_tab,TAB_SFX:A.sfx_tab,TAB_PORT:A.port_tab,TAB_NUBES:A.clouds_tab,TAB_AGUA:A.agua_tab,TAB_OBJ:A.objetos_tab};A._switch_view(index if index in VISTA_PROPIA else TAB_MAPA)
		if index!=TAB_PINTURA:A.gl.set_mesh_overlay(_C)
		if index in destino:destino[index].take_view(A.gl)
		else:A.view_home.insertWidget(A.view_home.indexOf(A.prim_bar),A.gl)
		if index!=TAB_MAPA:A.prim_bar.setVisible(_C);A.prim_bar.modo_vertices(_C);A._vx=_A
		if index==TAB_DEST:A.destruct_tab.take_docbar(A.docbar_host)
		else:A.view_home.insertWidget(0,A.docbar_host)
		if index!=TAB_CAM:A._set_camera_view(_C)
		if index==TAB_COL:A._refresh_brushes()
		elif index==TAB_CAM:A._refresh_cameras()
		else:A.gl.set_brush_lines(_A,_A);A._sync_collision_overlay()
		if index==TAB_DEST:A._sync_destruct_layers();A._sync_destruct();A.destruct_tab.set_selection(len(A._sel_keys)or len(A.gl.obj_sels))
		else:A._clear_destruct()
		A._sync_take()
		if index==TAB_COL:A._on_destruct_target()
		A.gl.show_selection=index==TAB_PORT or index not in SOLO_VISTA and index not in(TAB_AGUA,TAB_TEX,TAB_OBJ);A.gl.solo_vista=index in(TAB_AGUA,TAB_TEX,TAB_OBJ)or index in SOLO_VISTA;A.gl.seleccion_simple=_C
		if index==TAB_TEX and A.textures_tab.en_animadas():A.gl.solo_vista=_C;A.gl.seleccion_simple=_B
		A.gl.agua_pick=index==TAB_AGUA;A.gl.set_objeto_mode(index==TAB_OBJ)
		if index==TAB_OBJ:B=A.objetos_tab.lista.currentRow();A.gl.set_objetos_selection([B]if B>=0 else[])
		A.gl.objeto_pick=index==TAB_DEST
		if index!=TAB_DEST and not A.gl.objeto_mode and A.gl.obj_sels:A.gl.set_objetos_selection([])
		A.gl.geiser_pick=index==TAB_PART and A.part_tab._pagina()==_AS
		if index==TAB_PORT:A._port_resaltar(A.port_tab.destructibles_elegidos())
		if index==TAB_AGUA:A._set_selection([])
		else:A.gl.set_agua_selection([]);A.agua_tab.seleccionar([])
		A.outliner.setEnabled(index not in(TAB_AGUA,TAB_OBJ));A.gl.dest_pick=index==TAB_DEST;A.gl.edit_mode=index==TAB_COL and A.coll_tab.edit_mode or index==TAB_MAPA and A._vx is not _A
		if A.gl.edit_mode:A.gl.set_fly(_C)
		A._sync_paint();A._sync_collision_overlay();A.gl.update()
	def _load_destructibles(A,mp,sc,mantener=_C):C=A._mapd_entry();B=destructibles.collect(mp,C.data if C is not _A else _A,sc);A.destructibles=B;D=A.destruct_tab.list.currentRow()if mantener else _A;frag=A.destruct_tab.frags.currentRow()if mantener else _A;sc.trigger_lines=scene.trigger_lines([A.trigger for A in B if A.trigger]);A.gl.reload_lines();A.destruct_tab.load(B,sc,D,frag);A.destruct_tab.set_warnings(destructibles.check(mp));A.port_tab.set_destructibles([{_p:A.index,_A5:sum(len(A.keys)for A in A.states)}for A in B]);A.coll_tab.set_destructibles(B);A.tabs.setTabVisible(TAB_DEST,mp is not _A)
	def _on_destruct_edit(A,tipo,datos):
		J='submalla';I='disparador';C=tipo;B=datos
		if A.map is _A or A._block_edit():return
		E=B[_A9];F=A._mapd_entry();indices=[A.map_entry.index]
		if C==I and F is not _A:indices=[F.index]
		antes=A._snap(indices)
		try:
			if C==_AT:K=A.map.ex[E.index];D=destructibles.set_duration(A.map.data,K.offset,B[_AA]);etiqueta=f"duración del destructible {E.index}"
			elif C=='fragmento':H=B['frag'];claves=[(B[_G],A.time)for A in H.rel.keys];D=destructibles.set_track(A.map.data,H.rel,claves,B[_AT]);etiqueta=f"pista REL {H.track}"
			elif C==J:G=B[J];L=A.map.sp2[G.zone];D=destructibles.set_submesh(A.map.data,L,G.index,B[_AU],G.ex);etiqueta=f"colisión de la zona {G.zone}"
			elif C==I and F is not _A:D=destructibles.set_trigger(F.data,E.trigger[_R],B[_G],B[_AV]);A.pck.set_entry(F.index,D);A._show_ambient();A._load_destructibles(A.map,A.scene,mantener=_B);A._commit(_tr('disparador del destructible {0}').format(E.index),antes);A._sync_destruct();return
			elif C in('anadir',_Ao):A._assign_state(C,B);return
			elif C==_Ap:A._move_state(B);return
			elif C=='colision':A._destruct_collision(B);return
			elif C=='crear':A._create_destruct(B[_A9],B[_AA]);return
			elif C=='borrar':A._delete_destruct(E);return
			else:return
		except Exception as M:A.status.setText(str(M));return
		A.pck.set_entry(A.map_entry.index,D);A.map=A._codec().parse(D);A.map_entry=A.pck.entries[A.map_entry.index];A._load_destructibles(A.map,A.scene,mantener=_B);A._commit(_tr('editar {0}').format(etiqueta),antes);A._sync_destruct()
	def _clear_destruct(A):A._ocultar_objetos([]);A.destruct_tab.clock.pause();A._restore_layers();A.gl.set_marked([]);A.gl.set_part_offsets({});A.gl.set_focus_keys(_A)
	def _sync_destruct(A):
		Q='volumen'
		if A.tabs.currentIndex()!=TAB_DEST or A.doc_map()is _A:return
		if A._roto_activo:return
		E=A.destruct_tab;B=E.current();C=E.playback();A._ocultar_objetos([B.index]if C is not _A and B is not _A else[]);E.sync_phase();A._sync_take();I=E.hover_zone();G=[]
		if I and B is not _A:G=A._marcas_zona(B,I)
		elif C is _A:
			L={B for A in B.states if A.role==Q for B in A.keys}if B is not _A else set();R={C for B in getattr(A,_Z,[])for A in B.states if A.role==Q for C in A.keys}
			for F in sorted(R-L):G.append((F,COLOR_OTROS))
			for F in sorted(L):G.append((F,COLOR_ACTUAL))
		J={}
		for S in getattr(A,_Z,[]):
			for D in S.fragments:
				K=scene.conv(*D.pos)
				for F in D.keys:J[F]=K
		M=set()
		if C is not _A and B is not _A:
			for D in B.fragments:
				if C['fisica']:
					pos,T=destructibles.simulate(B,D,C['t'],C['span'])
					if not T:M|=set(D.keys)
				else:pos=destructibles.sample(D.rel,C['t'])if D.rel is not _A else D.pos
				K=scene.conv(*pos)
				for F in D.keys:J[F]=K
		N=_A
		if B is not _A:
			O=A.doc_scene();base=set(B.keys)if E.chk_solo.isChecked()else set(O.by_part if O is not _A else())
			if C is not _A:claves=C['claves']
			else:P=E.current_state();claves=set(P.keys)if P is not _A else set()
			H={B for A in B.states for B in A.keys}-claves
			if C is not _A and not C[_BS]:H|=set(B.fragment_keys)
			H|=M
			if I:H-={A for(A,B)in G}
			if E.chk_solo.isChecked()or H:N=base-H
		A.gl.set_marked(G);A.gl.set_part_offsets(J);A.gl.set_focus_keys(N)
	def _marcas_zona(A,_d,zona):B={_BS:COLOR_FRAG,'despues':COLOR_DESPUES}.get(zona,COLOR_ANTES);return[(A,B)for A in A.destruct_tab.claves_zona(zona)]
	def _on_hover_destruct(A,_zona):
		if A.tabs.currentIndex()!=TAB_DEST:return
		A._sync_destruct();A._sync_collision_overlay()
	def _on_bake_destruct(A,ex_i,flag,detail,paredes):
		I=flag;C=ex_i
		if A.map is _A or not 0<=C<len(A.map.ex):return
		P=A.coll_tab.triangles_by_surface()
		if not P:marca.aviso(A,_tr(_BT),_tr(_BU));return
		D,B,Q,flags=[],[],[],[]
		for(R,S)in P.items():tris=[tuple(_to_game(A)for A in A)for A in S];J,E=collision.weld(tris);E,G=collision.filter_faces(J,E,_A,orient=_C);E,G=collision.simplify(J,E,G,detail,orient=_C);T=len(D);D.extend(J);B.extend(tuple(A+T for A in A)for A in E);Q.extend(G);flags.extend(collision.flag_for(R,A,paredes)for A in G)
		if not B:marca.aviso(A,_tr(_AW),_tr(_BV));return
		F=next((A for A in A.destructibles if A.index==C),_A)
		if F is _A:return
		K=[D[B]for A in B for B in A]
		if F.state_keys:
			for(U,V)in F.state_keys:W=A.map.groups[U].parts[V];K.extend((A.x,A.y,A.z)for B in W.dl.strips for A in B.vertices)
		X=tuple(min(p[A]for p in K)for A in range(3));Y=tuple(max(p[A]for p in K)for A in range(3));Z=collision.zones_for_box(A.map,X,Y);L=_tr('en pie')if I==0 else _tr('roto');aviso=''
		if I==0 and F.trigger is not _A:
			a,M,b=F.trigger[_G];M=-M;m=12.;N=tuple(min(D[C][A]for B in B for C in B)for A in range(3));O=tuple(max(D[C][A]for B in B for C in B)for A in range(3))
			if not(N[0]-m<=a<=O[0]+m and N[1]-m<=M<=O[1]+m and N[2]-m<=b<=O[2]+m):aviso='\n\nAVISO: la colisión no cubre el disparador (la esfera magenta). Sin eso el objeto podría no romperse al golpearlo.'
		if QMessageBox.question(A,_tr('Aplicar colisión del destructible'),_tr('Se escribirá la colisión del destructible {0} en estado {1} ({2} caras).\nReemplaza la que tuviera para ese estado.{3}\n¿Continuar?').format(C,L,len(B),aviso),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		antes=A._snap([A.map_entry.index]);H=A.map.data
		for c in Z:d=A._codec().parse(H,_C);H=A._colisor().write_submesh(H,d.sp2[c],C,I,D,B,Q,flags)
		A.pck.set_entry(A.map_entry.index,H);A._refresh_map();A._load_destructibles(A.map,A.scene,mantener=_B);A._on_destruct_target();A._commit(_tr('colisión del destructible {0} ({1})').format(C,L),antes);A.status.setText(_tr('Colisión del destructible {0} ({1}) aplicada: {2} caras').format(C,L,len(B)))
		if A.coll_tab.edit_mode:A.coll_tab.clear_brushes();A.coll_tab.edit_mode=_C;A.coll_tab._sync_mode();A._sync_collision_overlay();A.gl.set_marked(A._marcas_destruct());A.gl.update()
	def _submeshes_of(C,ex_i,flag):
		B=[]
		if C.map is _A:return B
		for D in C.map.sp2:
			for A in D.submeshes:
				if A.ex_ref==ex_i and A.flag==flag and A.mesh:B.append((D,A))
		return B
	def _on_destruct_target(A):
		if A.map is _A or A.scene is _A:return
		B,D=A.coll_tab.destruct_target()
		if B is _A or A.coll_tab.target!=1:
			A.coll_tab.set_submesh_state(_C,'')
			if A.tabs.currentIndex()==TAB_COL:A.gl.set_marked([])
			return
		I=_tr('en pie')if D==0 else _tr('roto');piezas=A._submeshes_of(B,D);A.coll_tab.set_submesh_state(bool(piezas),_tr('Destructible {0} · {1}').format(B,I));E=next((A for A in A.destructibles if A.index==B),_A);F=[]
		if E is not _A:
			for J in E.state_keys:F.append((J,(.2,.85,.95,_I)))
		A.gl.set_marked(F);C=[]
		for(N,G)in piezas:
			for K in G.mesh.faces:
				H=[scene.conv(*G.mesh.vertices[A])for A in K.idx]
				for(L,M)in((0,1),(1,2),(2,0)):C.append(H[L]);C.append(H[M])
		A.scene.dsub_lines=np.asarray(C,dtype=np.float32)if C else _A;A.gl.reload_lines();A._sync_collision_overlay();A.gl.update()
	def _on_coll_mode_entered(A):
		if A.coll_tab.target!=1:return
		A.gl.set_marked([]);A._sync_collision_overlay();A.gl.update()
		if A.coll_tab.brushes:return
		B,C=A.coll_tab.destruct_target()
		if B is not _A and A._submeshes_of(B,C):A._on_load_destruct_sub(B,C)
	def _marcas_destruct(A):
		C,D=A.coll_tab.destruct_target();B=next((A for A in A.destructibles if A.index==C),_A)
		if B is _A:return[]
		return[(A,(.2,.85,.95,_I))for A in B.state_keys]
	def _on_load_destruct_sub(A,ex_i,flag):
		piezas=A._submeshes_of(ex_i,flag)
		if not piezas:A.status.setText(_tr('Este destructible no tiene colisión en ese estado'));return
		if not A.coll_tab.edit_mode:A.coll_tab.toggle_mode()
		A.coll_tab.clear_brushes();tris=[]
		for(C,B)in piezas:tris.extend(tuple(scene.conv(*B.mesh.vertices[A])for A in A.idx)for A in B.mesh.faces)
		if tris:A.coll_tab.add_mesh(_tr('Colisión actual'),tris,numbered=_C)
		A.status.setText(_tr('{0} caras cargadas al editor').format(len(tris)))
	def _on_clear_destruct_sub(A,ex_i,flag):
		B=ex_i
		if A.map is _A:return
		D,C=A._colisor().remove_submeshes(A.map.data,A.map,B,flag)
		if not C:A.status.setText(_tr('Ese destructible no tiene colisión en ese estado'));return
		antes=A._snap([A.map_entry.index]);A.pck.set_entry(A.map_entry.index,D);A._refresh_map();A._load_destructibles(A.map,A.scene,mantener=_B);A._on_destruct_target();A._commit(_tr('quitar la colisión del destructible {0}').format(B),antes);A.status.setText(_tr('{0} colisiones del destructible {1} eliminadas').format(C,B))
	def _nodo_escenario(B,grupo):
		D=grupo
		if B.formato==formato.BT3:return destruct3.nodo_escenario(D)
		A={}
		for C in B.map.sp1:
			if C.index in(7,8):continue
			for E in C.subs:
				for F in E.refs:
					p=B.map.part_by_offset(F)
					if p is not _A and p.group==D:A[C.index]=A.get(C.index,0)+1
		if A:return max(A,key=A.get)
		return builder.node_for(B.map,D)
	def _assign_state(A,tipo,datos):
		B=datos;D=B[_A9]
		if tipo==_Ao:clave=B['clave'];E=A._nodo_escenario(clave[0]);claves,C=[clave],_A;etiqueta=f"sacar la parte {clave[0]:02d}/{clave[1]} del destructible"
		else:
			F=D.states[B[_AA]]if 0<=B[_AA]<len(D.states)else _A;claves=[B for B in A._sel_keys if B in A.scene.by_part]
			if F is _A or not claves:A.status.setText(_tr(_BW));return
			E,C=F.node,F.index;etiqueta=f"añadir {len(claves)} partes al destructible {D.index}"
		try:
			if A.formato==formato.BT3:G,H=destruct3.set_membership(A.map,claves,_A if C is _A else E,C)
			else:G,H=builder.assign_sub(A.map,claves,E,C)
		except Exception as I:A.status.setText(str(I));return
		A._rebuild_map(G,etiqueta);A._load_destructibles(A.map,A.scene,mantener=_B);A._sync_destruct();A.status.setText(_tr('{0} · {1} partes').format(etiqueta,H))
	def _move_state(A,datos):
		F='origen';B=datos;C=B[_A9];origen=C.states[B[F]]if 0<=B[F]<len(C.states)else _A
		if origen is _A or not origen.keys:A.status.setText(_tr('Esa malla no tiene partes'));return
		destino=next((A for A in C.states if A.role==B['papel']and A is not origen),_A)
		if destino is _A:A.status.setText(_tr('Este destructible no tiene una malla de destino: crea antes una con partes'));return
		try:
			if A.formato==formato.BT3:D,E=destruct3.set_membership(A.map,list(origen.keys),destino.node,destino.index)
			else:D,E=builder.assign_sub(A.map,list(origen.keys),destino.node,destino.index)
		except Exception as G:A.status.setText(str(G));return
		etiqueta=_tr('mover {0} partes del destructible {1}').format(E,C.index);A._rebuild_map(D,etiqueta);A._load_destructibles(A.map,A.scene,mantener=_B);A._sync_destruct();A.status.setText(etiqueta)
	def _destruct_collision(A,datos):
		B=datos;C=B[_A9];D=int(B[_AU])
		if B['accion']==_Ao:A._on_clear_destruct_sub(C.index,D);return
		A.coll_tab.apuntar_destructible(C.index,D);A.tabs.setCurrentIndex(TAB_COL);A._on_load_destruct_sub(C.index,D)
	def _export_destruct(A):
		B=A.destruct_tab.current()
		if B is _A or A.doc_map()is _A:return
		base=os.path.splitext(os.path.basename(A.path or _AB))[0];C,E=QFileDialog.getSaveFileName(A,'Exportar destructible',rutas.inicial(_AB,f"{base}_{B.index}{mdest.EXT}"),_tr(_BX).format(mdest.EXT))
		if not C:return
		rutas.recordar(_AB,C)
		try:mdest.save(C,A.doc_map(),B,f"{base}_{B.index}",A._doc_formato())
		except Exception as D:marca.error(A,_tr(_AP),str(D));return
		A.status.setText(_tr('Destructible {0} exportado a {1}').format(B.index,os.path.basename(C)))
	def _import_destruct(A):
		if A.map is _A or A._block_edit():return
		B,E=QFileDialog.getOpenFileName(A,'Importar destructible',rutas.inicial(_AB),_tr(_BX).format(mdest.EXT))
		if not B:return
		rutas.recordar(_AB,B)
		try:C=mdest.load(B)
		except Exception as D:marca.error(A,_tr(_h),str(D));return
		A._merge_destruct(C,os.path.basename(B))
	def _merge_destruct(A,paquete,origen):
		C=paquete;D=A._mapd_entry();antes=A._snap([A.map_entry.index]+([D.index]if D is not _A else[]));B=A._progreso('Importando destructible')
		try:
			B.setValue(10);QApplication.processEvents()
			if C.get(_g,formato.TTT)!=A.formato:raise ValueError(_tr('ese paquete es de un destructible de {0} y este mapa es de {1}').format(C.get(_g,formato.TTT),A.formato))
			bt3=A.formato==formato.BT3
			if bt3:H,tex,E=mdest3.merge_textures(A.map,C.get(_Aq,[]));F=bma3.parse(H)
			else:F,tex,E=A._merge_textures(C)
			B.setValue(30);QApplication.processEvents();I=mdest3 if bt3 else destruct_build;J,G=I.import_package(F,C,D.data if D is not _A else _A,tex,aviso=lambda v:A._avance(B,30+int(v*55)))
		except Exception as K:B.close();marca.error(A,_tr(_h),str(K));return
		A.pck.set_entry(A.map_entry.index,J)
		if G is not _A and D is not _A:A.pck.set_entry(D.index,G)
		A._geo_state={};A._avance(B,90);A.doc_bar.setCurrentIndex(0);A._refresh_map();A._show_ambient();A._load_destructibles(A.map,A.scene);A._commit(_tr('importar destructible de {0}').format(origen),antes);A.tabs.setCurrentIndex(TAB_DEST);A.destruct_tab.list.setCurrentRow(len(A.destructibles)-1);A._sync_destruct();A._avance(B,100);B.close();extra=f" · {E} texturas añadidas"if E else'';A.status.setText(f"Destructible importado: {mdest.resumen(C)}{extra}")
	def _progreso(C,titulo):B=titulo;A=QProgressDialog(B,'',0,100,C);A.setWindowTitle(B);A.setCancelButton(_A);A.setWindowModality(Qt.ApplicationModal);A.setMinimumDuration(0);A.setAutoClose(_C);A.setValue(0);QApplication.processEvents();return A
	def _avance(B,barra,valor):A=barra;A.setValue(max(A.value(),min(100,int(valor))));QApplication.processEvents()
	def _merge_textures(D,paquete):
		H='clut_bytes';G='pix_bytes';E=D.map.data;B=D.map;mapa={};F=0
		for(I,A)in enumerate(paquete.get(_Aq,[])):
			C=builder.same_texture(B,A,A[G],A[H])
			if C is _A:E,C=builder.add_texture(B,A,A[G],A[H]);B=bma7.parse(E);F+=1
			mapa[I]=C
		return B,mapa,F
	def _delete_destruct(A,d):
		if d is _A or A.map is _A or A._block_edit():return
		if QMessageBox.question(A,_tr('Eliminar destructible'),_tr('Se elimina el destructible {0}: desaparecen la versión rota, los {1} trozos, su colisión y el disparador.\nEl objeto seguirá visible en el mapa, pero ya no se romperá.\n\n¿Continuar?').format(d.index,len(d.fragments)),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		B=A._mapd_entry();antes=A._snap([A.map_entry.index]+([B.index]if B is not _A else[]))
		try:
			if A.formato==formato.BT3:D,C=destruct3.remove(A.map,d.index,B.data if B is not _A else _A)
			else:D,C=destruct_build.remove(A.map,d.index,B.data if B is not _A else _A)
		except Exception as E:marca.error(A,_tr(_AR),str(E));return
		A.pck.set_entry(A.map_entry.index,D)
		if C is not _A and B is not _A:A.pck.set_entry(B.index,C)
		A._geo_state={};A._refresh_map();A._show_ambient();A._load_destructibles(A.map,A.scene);A._commit(_tr('eliminar el destructible {0}').format(d.index),antes);A._sync_destruct();A.status.setText(_tr('Destructible {0} eliminado').format(d.index))
	def _create_destruct_objeto(A,trozos=4):
		G=A._objetos_epck();H=A._instancias_objetos();E=sorted(A.gl.obj_sels);B=H[E[0]]if E and E[0]<len(H)else _A
		if B is _A or not 0<=B[_F]<len(G):return
		D=A._mapd_entry()
		if D is _A:return
		antes=A._snap([A.map_entry.index,D.index]);I=G[B[_F]]
		try:
			C,mapa_tex,L=mpart3.merge_textures(A.map,epck3.texturas_crudas(I));m=A._codec().parse(C);J=epck3.entradas_mapa(I,mapa_tex,B[_G],B[_e])
			if not J:raise ValueError(_tr('el objeto no tiene malla'))
			C,claves=mpart3.add_parts(m,J,GRUPO_OBJ_DESTRUCT);m=A._codec().parse(C);C,F=destruct3.create(m,_A,claves,D.data,trozos=trozos)
		except Exception as K:marca.error(A,_tr(_Ar),str(K));return
		m=A._codec().parse(C);F=A._unir_ficha(F,B,len(m.ex)-1);A.pck.set_entry(A.map_entry.index,C);A.pck.set_entry(D.index,F);A._geo_state={};A._refresh_map();A._show_ambient();A._load_destructibles(A.map,A.scene);A._set_selection([],push=_C);A.gl.set_objetos_selection([]);A.destruct_tab.list.setCurrentRow(len(A.destructibles)-1);A._commit(_tr('crear un destructible con un objeto animado'),antes);A._sync_objetos();A._sync_destruct();A.status.setText(_tr('Destructible {0} creado con el objeto animado').format(len(m.ex)-1))
	def _unir_ficha(G,md,inst,ex):
		B=inst;A=md;F=mapd.objects(A);C=next((A for A in F if A['ex']==ex and A.get(_F,-1)<1),_A)
		if C is _A:return A
		D=bytearray(A);struct.pack_into('<2i',D,C[_R],1,292);struct.pack_into(_x,D,C[_R]+8,int(B[_F])+1);struct.pack_into('<3f',D,C[_R]+32,float(B[_G][0]),-float(B[_G][1]),float(B[_G][2]));struct.pack_into('<f',D,C[_R]+44,_I);struct.pack_into('<f',D,C[_R]+52,float(B[_e]));A=bytes(D);E=next((A for A in mapd.objects(A)if A[_p]==B[_k]),_A);return mapd.remove_object(A,E[_p])if E else A
	def _create_destruct(A,plantilla,trozos=4):
		C=plantilla;claves=[B for B in A._sel_keys if B in A.scene.by_part]
		if not claves and A.formato==formato.BT3 and A.gl.obj_sels:A._create_destruct_objeto(trozos);return
		if not claves:A.status.setText(_tr(_BW));return
		F={B for A in getattr(A,_Z,[])for B in A.keys};G=[A for A in claves if A in F]
		if G:marca.aviso(A,_tr('Partes ya usadas'),_tr('Algunas partes ya pertenecen a otro destructible. Quítalas antes de continuar.'));return
		B=A._mapd_entry();antes=A._snap([A.map_entry.index]+([B.index]if B is not _A else[]));H=list(A._sel_keys)
		try:
			if A.formato==formato.BT3:E,D=destruct3.create(A.map,C.index if C is not _A else _A,claves,B.data if B is not _A else _A,trozos=trozos)
			else:E,D=destruct_build.create(A.map,C.index if C is not _A else _A,claves,B.data if B is not _A else _A,trozos=trozos)
		except Exception as I:marca.error(A,_tr(_Ar),str(I));return
		A.pck.set_entry(A.map_entry.index,E)
		if D is not _A and B is not _A:A.pck.set_entry(B.index,D)
		A._geo_state={};A._refresh_map();A._show_ambient();A._load_destructibles(A.map,A.scene);A._set_selection([],push=_C);A.destruct_tab.list.setCurrentRow(len(A.destructibles)-1);A._commit(_tr('crear un destructible con {0} partes').format(len(claves)),antes,H);A._sync_destruct();A.status.setText(_tr('Destructible {0} creado con {1} partes').format(len(A.map.ex)-1,len(claves)))
	def _lista_destruct_doc(A):
		B='destruct'
		if not A.secondary_active():return getattr(A,_Z,[])
		if A.sec.get(B)is _A:A.sec[B]=destructibles.collect(A.sec[_A6],_A,A.sec[_AN])
		return A.sec[B]
	def _claves_rotas(B):
		C=B.doc_scene()
		if C is _A:return
		A=set()
		for D in B._lista_destruct_doc():
			for E in D.states:
				if E.role!=_N:A|=set(E.keys)
			for F in D.fragments:A|=set(F.keys)
		if not A:return
		return set(C.by_part)-A
	def _objetos_de_destructible(A,indices):B=set(indices or());return{A for(A,C)in enumerate(A._instancias_objetos())if C.get('ex',-1)in B}
	def _ocultar_objetos(A,indices):A.gl.set_objetos_ocultos(A._objetos_de_destructible(indices))
	def _preview_roto(A,on):
		if on and A.destruct_tab.playing():A.status.setText(_tr('Para ver todo roto, detén antes la reproducción'));return
		if on==bool(A._roto_activo):return
		if on:
			claves=A._claves_rotas()
			if claves is _A:return
			A._roto_previo=A.gl.focus_keys;A._roto_activo=_B;A._ocultar_objetos([A.index for A in getattr(A,_Z,[])]);A.gl.set_marked([]);A.gl.show_selection=_C;A.gl.set_focus_keys(claves);A.status.setText(_tr('Vista con todo destruido · suelta el tabulador para volver'))
		else:A._roto_activo=_C;A._roto_previo=_A;A.gl.show_selection=_B;A._ocultar_objetos([]);A._sync_destruct()
		A.gl.update()
	def _sync_destruct_layers(A):
		B=A.destruct_tab
		if A._capas_previas is _A:A._capas_previas=A.gl.show_collision,A.gl.show_limits,A.gl.show_grid
		A.gl.show_collision=B.chk_coll.isChecked();A.gl.show_limits=B.chk_lim.isChecked();A.gl.show_grid=B.chk_grid.isChecked();A.gl.show_triggers=B.chk_trg.isChecked();A._coll_saved=_A;A.gl.update()
	def _restore_layers(A):
		if A._capas_previas is _A:return
		A.gl.show_collision,A.gl.show_limits,A.gl.show_grid=A._capas_previas;A._capas_previas=_A;A.gl.show_triggers=_C;A.props.sync_options(A.gl);A.gl.update()
	def _focus_destruct(A):
		B=A.destruct_tab.current()
		if B is _A or A.scene is _A:return
		claves=[B for B in B.state_keys if B in A.scene.by_part]
		if not claves:claves=[B for B in B.keys if B in A.scene.by_part]
		if not claves:return
		C=list(A._sel_keys);A.gl.select_keys(claves);A.gl.focus_selected();A.gl.select_keys(C)
	def _select_destruct(A,claves):A.tabs.setCurrentIndex(TAB_MAPA);A._set_selection([B for B in claves if B in A.scene.by_part])
	def _on_mode_cancelled(A):A._refresh_brushes();A._sync_collision_overlay();A.status.setText(_tr('Modo edición cancelado: nada se aplicó'))
	def _on_xray(A,on):A.gl.brush_xray=on;A.gl.update()
	CLAVES_CAPAS=_T,_a,_b,'show_selection'
	def _sync_collision_overlay(A):
		B=A.tabs.currentIndex();F=B==TAB_COL and A.coll_tab.edit_mode;E=B==TAB_COL and A.coll_tab.target==1;A.gl.show_dsub=E and not A.coll_tab.edit_mode;A.gl.show_triggers=E or B==TAB_DEST and A.destruct_tab.chk_trg.isChecked()and not A.destruct_tab.hover_zone();C={}
		if B==TAB_TEX:C={A:_C for A in A.CLAVES_CAPAS}
		elif B==TAB_UV:C={_T:_C,_a:_C,_b:_C}
		elif E or F:C={_T:_C}
		elif B==TAB_COL:C={_T:_B}
		if C:
			if A._coll_saved is _A:A._coll_saved={B:getattr(A.gl,B)for B in A.CLAVES_CAPAS}
			for D in A.CLAVES_CAPAS:setattr(A.gl,D,C.get(D,A._coll_saved[D]))
		elif A._coll_saved is not _A:
			for(D,G)in A._coll_saved.items():setattr(A.gl,D,G)
			A._coll_saved=_A
		A.props.sync_options(A.gl)
	def _refresh_cameras(A):
		if A.tabs.currentIndex()!=TAB_CAM or A.map is _A:return
		if A.gl.camera_view:A.gl.set_brush_lines(_A,_A)
		else:C,D=A.cman_tab.gizmo_arrays();A.gl.set_brush_lines(C,D)
		if A.gl.camera_view:
			B=A.cman_tab.view_pose()
			if B is not _A:A.gl.look_from(B[0],B[1],B[2],A.cman_tab.scale)
		A.gl.update()
	def _set_camera_view(A,on):
		A.gl.end_roll(_C);A.gl.camera_view=bool(on);A.cman_tab.btn_view.setChecked(bool(on))
		if not on:A.gl.roll=_D
		if on:
			B=A.cman_tab.view_pose()
			if B is not _A:A.gl.look_from(B[0],B[1],B[2],A.cman_tab.scale)
		A._refresh_cameras();A.gl.update()
	def _toggle_camera_view(A):A._set_camera_view(not A.gl.camera_view)
	def _on_view_moved(A):
		if not A.gl.camera_view or A.tabs.currentIndex()!=TAB_CAM:return
		B,C,D=A.gl.camera_basis();pos,E=cman.from_view(B,C,D);A.cman_tab.set_override(pos,E)
	def _refresh_brushes(A):
		A._sync_collision_overlay();B=A.tabs.currentIndex()==TAB_COL and A.coll_tab.edit_mode;D,E=A.coll_tab.wire_arrays()if B else(_A,_A);A.gl.set_brush_lines(D,E);A.gl.edit_mode=A.tabs.currentIndex()==TAB_COL and A.coll_tab.edit_mode or A.tabs.currentIndex()==TAB_MAPA and A._vx is not _A
		if A.gl.edit_mode:A.gl.set_fly(_C)
		C=A.coll_tab.current()
		if A.gl._tmode is _A and not A._vx_en_curso:A.gl.transform_pivot=C.center()if C is not _A else _A
		H=len(A.coll_tab.brushes);F=[A for A in A.coll_tab.brushes if A.visible];G=[B for A in F if A.kind!=brushes.CLIP for B in A.triangles()]if B else[];A.gl.set_brush_soup(G)
		if B and A.coll_tab.editing_vertices():A.gl.set_vertex_overlay(*A.coll_tab.vertex_arrays())
		elif A._vx is not _A and A.tabs.currentIndex()==TAB_MAPA:A.gl.set_vertex_overlay(*A._vx.capas())
		else:A.gl.set_vertex_overlay(_A,_A,_A)
	def _toggle_primitivos(A):
		if A.map is _A or A.secondary_active():return
		A.prim_bar.setVisible(not A.prim_bar.isVisible())
	def _grupos_primitivo(B):
		m=B.map
		if m is _A:return[]
		bt3=B.formato==formato.BT3;C=destruct3.NODO_FRAGMENTOS if bt3 else destruct_build.NODO_FRAGMENTOS;out=[]
		for A in range(len(m.groups)):
			D=destruct3.nodo_escenario(A)if bt3 else builder.node_for(m,A)
			if D!=C:out.append((A,group_name(A)))
		return out
	def _grupo_sugerido(A,grupos):
		B=grupos
		if A._prim[_u]is not _A and any(B==A._prim[_u]for(B,C)in B):return A._prim[_u]
		for(C,D)in sorted(B,key=lambda x:-len(A.map.groups[x[0]].parts)):return C
		return B[0][0]
	def _on_primitivo(A,kind):
		if A.map is _A or A._block_edit():return
		B=A._grupos_primitivo()
		if not B:return
		D=DialogoPrimitivo(A,kind,A.scene.images,B,A._prim[_H],A._grupo_sugerido(B),A._prim[_Ai])
		if D.exec_()!=QDialog.Accepted:return
		tex,C,E=D.valores();A._prim.update({_H:tex,_u:C,_Ai:E});F=A.gl.cursor_point();G=list(F)if F is not _A else[_D,_D,_D];H=max(2e1,A.scene.focus_radius*.05);I=malla.COLOR_BT3 if A.formato==formato.BT3 else malla.COLOR_TTT;antes=A._snap([A.map_entry.index])
		try:tris=malla.desde_pieza(brushes.make(kind,G,H),I,E);J,claves=malla.insertar(A.map,A.formato,tris,tex,C)
		except Exception as K:marca.error(A,_tr(_Ar),str(K));return
		etiqueta=_tr(brushes.LABELS[kind]);A._rebuild_map(J,_tr('añadir {0}').format(etiqueta.lower()),seleccion=claves,antes=antes);A.status.setText(_tr('{0} añadido al grupo {1:02d}').format(etiqueta,C))
	def _texturas_obj(A,materiales,reserva):
		J=materiales;from PIL import Image;mapa={};F={};bt3=A.formato==formato.BT3;G=A._tabla_bt3()if bt3 else _A
		for(H,K)in J.items():
			C=K.get('imagen')
			if not C:continue
			if C in F:mapa[H]=F[C];continue
			try:B=Image.open(C).convert(_c)
			except Exception:continue
			B,ancho,D=ajustar_medida(B,A.formato);ancho,D=A._medida_obj(ancho,D);B=B.resize((ancho,D))
			if bt3:G.append(ctex.nueva(ancho,D,256,B));I=len(G)-1
			else:E,I=builder.new_texture(A.map,ancho,D,256,B);A.pck.set_entry(A.map_entry.index,E);A.map=bma7.parse(E)
			mapa[H]=I;F[C]=I
		if bt3 and len(G)>len(A.map.textures):E=compactor3.compact(A.map,tex=G);A.pck.set_entry(A.map_entry.index,E);A.map=bma3.parse(E)
		for H in J:mapa.setdefault(H,reserva)
		return mapa,len(F)
	def _medida_obj(C,ancho,alto):
		A=alto;D=tamanos_de(C.formato);B=lambda v:min(D,key=lambda x:abs(x-v));ancho,A=B(ancho),B(A)
		while max(ancho,A)//min(ancho,A)>4:
			if ancho>A:A*=2
			else:ancho*=2
		return ancho,A
	def _on_importar_obj(A):
		L='materiales'
		if A.map is _A or A._block_edit():return
		B,T=QFileDialog.getOpenFileName(A,_tr(_BY),rutas.inicial('obj'),_tr(_BZ).format(objfile.EXT))
		if not B:return
		rutas.recordar('obj',B);D=A._grupos_primitivo()
		if not D:return
		try:base=objfile.leer(B,_I,A._prim[_d])
		except Exception as E:marca.error(A,_tr(_h),str(E));return
		M=sum(1 for p in base[_y]if not base[L].get(p[_As],{}).get('imagen'));G=objfile.medida(base[_y]);C=A._prim[_f]or A._escala_sugerida(G);N=5e1 if A.formato!=formato.BT3 else _D;H=DialogoObj(A,base[_E],G,A.scene.images,D,M,A._prim[_H],A._grupo_sugerido(D),C,A._prim[_d],N,base.get(_U))
		if H.exec_()!=QDialog.Accepted:return
		tex,F,C,I,O,U=H.valores();A._prim.update({_H:tex,_u:F,_f:C,_d:I});J=A.gl.cursor_point();destino=list(J)if J is not _A else[_D,_D,_D];antes=A._snap([A.map_entry.index]);QApplication.setOverrideCursor(Qt.WaitCursor)
		try:K=objfile.leer(B,C,I);piezas=objfile.apoyar(K[_y],destino);P={A[_As]for A in piezas};Q,R=A._texturas_obj({A:B for(A,B)in K[L].items()if A in P},tex);claves=A._meter_obj(piezas,Q,tex,F,O)
		except Exception as E:
			QApplication.restoreOverrideCursor();marca.error(A,_tr(_h),str(E))
			for(S,crudo)in antes.items():A.pck.set_entry(S,crudo)
			A._refresh_map();return
		QApplication.restoreOverrideCursor();A._rebuild_map(A.map.data,_tr('importar {0}').format(base[_E]),seleccion=claves,antes=antes);A.status.setText(_tr('{0} partes importadas en el grupo {1:02d} · {2} texturas').format(len(claves),F,R))
	def _escala_sugerida(A,medida):B=max(medida)or _I;objetivo=max(6e1,A.scene.focus_radius*.12);return max(.001,round(objetivo/B,3))
	def _meter_obj(A,piezas,texturas,reserva,grupo,usar_color=_C):
		E=malla.COLOR_BT3 if A.formato==formato.BT3 else malla.COLOR_TTT;tope=malla.TOPE_VERTICES.get(A.formato,1024);C=[]
		for D in piezas:
			tex=texturas.get(D[_As],reserva)
			for F in malla.partir(D['tris'],tope):C.append((malla.desde_triangulos(F,E,usar_color),tex))
		B,claves=malla.insertar_varias(A.map,A.formato,C,grupo);A.pck.set_entry(A.map_entry.index,B);A.map=bma3.parse(B)if A.formato==formato.BT3 else bma7.parse(B);return claves
	def _on_box_select(A,x0,y0,x1,y1,aditivo):
		F=y1;E=x1;D=y0;C=x0;H=A.tabs.currentIndex()
		if H==TAB_MAPA and A._vx is not _A:A._vx.caja(A.gl,C,D,E,F,aditivo);A._refresh_brushes();return
		if H==TAB_COL and A.coll_tab.edit_mode:
			if A.coll_tab.editing_vertices():A.coll_tab.vertex_box(A.gl,C,D,E,F,aditivo)
			else:A.coll_tab.caja_piezas(A.gl,C,D,E,F,aditivo)
			A._refresh_brushes();return
		if H==TAB_PINTURA and A.paint_tab.light_mode:A.gl.caja_luces(C,D,E,F,aditivo);return
		I=A.doc_scene()
		if I is _A or A.gl.solo_vista:return
		B=[]
		for G in A.gl.visible_draws():
			J=I.vertices[G.vert_start:G.vert_start+G.vert_count,0:3]
			if A.gl.dentro_de(J,C,D,E,F).any():B.append((G.part.group,G.part.index))
		if aditivo and not A.gl.seleccion_simple:B=list(dict.fromkeys(list(A._sel_keys)+B))
		elif A.gl.seleccion_simple:B=B[:1]
		A._set_selection(B)
	def _on_iman(A,on):A._iman=bool(on);A.coll_tab.iman=A._iman
	def _on_vertices_tool(A,on):
		if on and(A.map is _A or not A._sel_keys):A.prim_bar.modo_vertices(_C);return
		A._vx=EditorVertices(A.map,A.formato,A.scene,A._sel_keys)if on else _A;A._vx_en_curso=_C;A.gl.edit_mode=on
		if on:A.gl.set_fly(_C)
		A._refresh_brushes();A.gl.update()
	def _refresh_map_vertices(A):
		if A._vx is _A:return
		for B in range(len(A._vx.puntos)):
			C=A._vx.filas[B]
			if len(C):A.scene.vertices[C,0:3]=np.asarray(A._vx.puntos[B],dtype=np.float32)
		A.gl.reload_vertices();A._refresh_brushes()
	def _start_vertex_transform(A,mode):
		if A._vx is _A or A._block_edit():return
		B=A._vx.pivote()
		if B is _A:A.status.setText(_tr(_Ba));return
		A._vx.empezar();A._vx_pivote=B;A._vx_candidatos=A._vx.candidatos_iman()if A._iman else _A;A._vx_en_curso=_B;A.gl.transform_pivot=B;A.gl.setFocus()
		if not A.gl.start_transform(mode):A._vx_en_curso=_C;A._vx.cancelar()
	def _escribir_vertices(A,etiqueta,borrar=_C):
		if A._vx is _A:return
		antes=A._snap([A.map_entry.index]);B=A._vx.resultado(borrar=borrar);claves=list(A._vx.claves)
		if any(not tris for tris in B.values()):marca.aviso(A,_tr('Parte vacía'),_tr('Una parte se quedaría sin triángulos. Borra la parte entera en su lugar.'));A._vx.cancelar();A._refresh_map_vertices();return
		try:C=A._sustituir_geometria(B)
		except Exception as D:marca.error(A,_tr('No se pudo escribir la geometría'),str(D));A._vx.cancelar();A._refresh_map_vertices();return
		E=[tuple(round(float(A),3)for A in A._vx.puntos[B])for B in sorted(A._vx.sel)];A._rebuild_map(C,etiqueta,seleccion=claves,antes=antes);A._vx=EditorVertices(A.map,A.formato,A.scene,claves);A._vx.restaurar(E);A.gl.edit_mode=_B;A._refresh_brushes()
	def _borrar_vertices(A):
		if A._vx is _A or not A._vx.sel or A._block_edit():return
		B=len(A._vx.sel);A._escribir_vertices(_tr('borrar vértices'),borrar=_B);A.status.setText(_tr(_Bb).format(B))
	def _sustituir_geometria(A,cambios):
		C=cambios
		if A.formato==formato.BT3:
			D={}
			for(clave,tris)in C.items():E=A.map.groups[clave[0]].parts[clave[1]];D[E.record_off]=malla.geometria('BT3',tris,ext=E.dl.ext)
			return compactor3.compact(A.map,D)
		F=builder.plan_from(A.map)
		for((H,I),tris)in C.items():F[H][I][_z]=malla.geometria('TTT',tris)
		B=builder.build(A.map,F);G=compactor.compact(bma7.parse(B))
		if not compactor.verify(bma7.parse(B),bma7.parse(G)):B=G
		return B
	def _on_reducir_partes(A):
		if A.map is _A or A._block_edit():return
		claves=[B for B in A._sel_keys if B in A.scene.by_part]
		if not claves:return
		F={};C=0
		for B in claves:
			tris=malla.leer_parte(A.map,A.formato,A.map.groups[B[0]].parts[B[1]])
			if tris:F[B]=tris;C+=len(tris)
		if not C:return
		G=DialogoReducir(A,_tr('Reducir'),C,A._reducir_pct)
		if G.exec_()!=QDialog.Accepted:return
		A._reducir_pct=G.valor();antes=A._snap([A.map_entry.index]);QApplication.setOverrideCursor(Qt.WaitCursor);D,H={},0
		try:
			for(B,tris)in F.items():
				objetivo=max(4,len(tris)*A._reducir_pct//100);E=malla.reducir(tris,objetivo)
				if not E:continue
				D[B]=E;H+=len(E)
			I=A._sustituir_geometria(D)if D else _A
		except Exception as J:QApplication.restoreOverrideCursor();marca.error(A,_tr('No se pudo reducir'),str(J));return
		QApplication.restoreOverrideCursor()
		if I is _A:return
		A._rebuild_map(I,_tr('reducir la geometría'),seleccion=claves,antes=antes);A.status.setText(_tr('{0} partes reducidas · {1} triángulos pasan a {2}').format(len(D),C,H))
	def _on_reducir_piezas(A):
		if A.map is _A or A._block_edit():return
		piezas=[A.coll_tab.brushes[B]for B in A.coll_tab.selected_rows()if 0<=B<len(A.coll_tab.brushes)];piezas=[A for A in piezas if A.kind==brushes.MESH and A.tris is not _A]
		if not piezas:return
		D=sum(len(A.tris)for A in piezas);E=DialogoReducir(A,_tr('Reducir'),D,A._reducir_pct)
		if E.exec_()!=QDialog.Accepted:return
		A._reducir_pct=E.valor();QApplication.setOverrideCursor(Qt.WaitCursor);F=0
		for B in piezas:
			tris=[tuple(tuple(float(A)for A in A)+(_D,_D,0)for A in A)for A in B.tris];objetivo=max(4,len(tris)*A._reducir_pct//100);C=malla.reducir(tris,objetivo)
			if not C:continue
			B.tris=np.asarray([[A[:3]for A in A]for A in C],dtype=np.float32);B.firma=_A;B._clave=_A;B._hclave=_A;F+=len(C)
		QApplication.restoreOverrideCursor();A.coll_tab.touched=_B;A.coll_tab.brushes_changed.emit();A._refresh_brushes();A.status.setText(_tr('{0} piezas reducidas · {1} triángulos pasan a {2}').format(len(piezas),D,F))
	def _on_spawn_brush(A,kind):B=A.gl.cursor_point();A.coll_tab.add_preset(kind,_A if B is _A else list(B));A._refresh_brushes()
	def _on_edit_click(A,x,y,additive=_C):
		C=additive
		if A._vx is not _A and A.tabs.currentIndex()==TAB_MAPA:A._vx.pick(A.gl.mvp(),x,y,A.gl.width(),A.gl.height(),C);A._refresh_brushes();return
		if A.coll_tab.editing_vertices():
			if not A.coll_tab.vertex_pick(A.gl.mvp(),x,y,A.gl.width(),A.gl.height(),C):
				B=A.coll_tab.pick(A.gl.mvp(),x,y,A.gl.width(),A.gl.height())
				if B>=0 and B!=A.coll_tab.selected:A.coll_tab.selected=B;A.coll_tab.list.setCurrentRow(B);A.coll_tab.vsel=set()
			A._refresh_brushes();return
		B=A.coll_tab.pick(A.gl.mvp(),x,y,A.gl.width(),A.gl.height())
		if B>=0:A.coll_tab.selected=B;A.coll_tab.list.setCurrentRow(B);A._refresh_brushes();return
		D=A.gl.pick_at(x,y);A._on_picked(_A if D is _A else(D[0].part.group,D[0].part.index),C);A._refresh_brushes()
	def _texto_num(B):A=B.gl.texto_transform();return f" · {A}"if A else''
	def _on_transform(A,mode,value):
		I='vértices';C=value;B=mode
		if A._vx_en_curso:
			J=geometry.matrix(B,C,A._vx_pivote);D=_A
			if A._iman and B==_J:D=A.gl.mvp(),A.gl.width(),A.gl.height(),A._vx_candidatos
			for(G,K)in A._vx.transformar(J,D):
				if len(G):A.scene.vertices[G,0:3]=np.asarray(K,dtype=np.float32)
			A.gl.reload_vertices();A._refresh_brushes();E=_A0[A.gl.taxis]if A.gl.taxis is not _A else _A1;etiqueta={_J:_A2,_V:_AC,_S:_AD}[B];A.status.setText(f"{_tr(etiqueta)} {len(A._vx.sel)} {_tr(I)} · {_tr(_d)} {E}{A._texto_num()}");return
		if A._gei_geo is not _A:A._on_geiser_transform(B,C);return
		if A._agua_geo is not _A:A._on_agua_transform(B,C);return
		if A._geo_rows is not _A:A._on_part_transform(B,C);return
		if A.coll_tab.editing_vertices():
			if A.coll_tab._vbase is _A:
				F=A.coll_tab.begin_vertex_transform()
				if F is _A:A.gl.cancel_transform(_C);return
				A._vpivot=F;A.gl.transform_pivot=F
			D=_A
			if A._iman and B==_J:D=A.gl.mvp(),A.gl.width(),A.gl.height()
			A.coll_tab.apply_vertex_transform(B,C,A._vpivot,D);E=_A0[A.gl.taxis]if A.gl.taxis is not _A else _A1;etiqueta={_J:_A2,_V:_AC,_S:_AD}[B];A.status.setText(f"{_tr(etiqueta)} {len(A.coll_tab.vsel)} {_tr(I)} · {_tr(_d)} {E}{A._texto_num()}");A._refresh_brushes();return
		if A.coll_tab._base is _A:
			H=A.coll_tab.begin_transform()
			if H is _A:A.gl.cancel_transform(_C);return
			A.gl.transform_pivot=H
		A.coll_tab.apply_transform(B,C);E=_A0[A.gl.taxis]if A.gl.taxis is not _A else _A1;etiqueta={_J:_A2,_V:_AC,_S:_AD}[B];A.status.setText(_tr('{0} · eje {1}').format(_tr(etiqueta),E)+A._texto_num())
	def _on_transform_done(A,applied):
		B=applied
		if A._vx_en_curso:
			A._vx_en_curso=_C
			if not B:A._vx.cancelar();A._refresh_map_vertices();A.status.setText(_tr(_AX));return
			A._vx.terminar();A._escribir_vertices(_tr('mover vértices'));return
		if A._gei_geo is not _A:A._end_geiser_transform(B);return
		if A._agua_geo is not _A:A._end_agua_transform(B);return
		if A._geo_rows is not _A:A._end_part_transform(B);return
		if A.coll_tab.editing_vertices():A.coll_tab.end_vertex_transform(B);A._refresh_brushes();return
		A.coll_tab.end_transform(B);A._refresh_brushes()
	def _on_clip_mesh(A,slope):
		H=slope;B=A.coll_tab.clip
		if B is _A:return
		I,E=A._solid_parts()
		if not I:marca.aviso(A,_tr(_Am),_tr('Selecciona una o varias partes en la pestaña Mapa.')if not E else _tr(_Bc).format(E));return
		tris=collision.triangles_from_parts(I);J,F=collision.weld(tris);F,M=collision.filter_faces(J,F,_A if H>=90 else H)
		if not F:marca.aviso(A,_tr(_AW),_tr(_Bd));return
		K=[tuple(scene.conv(*J[A])for A in A)for A in F];radio=abs(B.size[0])*.5;C=collision.clip_to_cylinder(K,B.pos,radio);L=len(C);G=_A
		if A.map.limits and len(A.map.limits)>=2:G=max(abs(float(A.map.limits[1]))*2.,6e2)+2e2
		if G is not _A:C=[A for A in C if min(A[2]for A in A)<=G]or C
		D=collision.drape(C,B.pos,radio);D=A._shrink(D,A.coll_tab.detail.value())
		if not D:marca.aviso(A,_tr('Recorte vacío'),_tr('El cilindro no toca ningún triángulo de la selección.\nMuévelo o aumenta su radio.'));return
		A.coll_tab.end_clip();A.coll_tab.add_mesh('Recorte',D,surface=B.surface,pegada=_B);extra=f" · {E} partes con alfa descartadas"if E else'';A.status.setText(f"Recorte: {len(D)} caras a partir de {L} recortadas de {len(K)}, radio {radio:.0f} u{extra}")
	def _on_capture_mesh(A,slope):
		D=slope;E,B=A._solid_parts()
		if not E:marca.aviso(A,_tr(_Am),_tr('Selecciona una parte del mapa en la pestaña Mapa.')if not B else _tr(_Bc).format(B));return
		tris=collision.triangles_from_parts(E);F,C=collision.weld(tris);C,H=collision.filter_faces(F,C,_A if D>=90 else D)
		if not C:marca.aviso(A,_tr(_AW),_tr(_Bd));return
		G=A._shrink([tuple(scene.conv(*F[A])for A in A)for A in C],A.coll_tab.detail.value());A.coll_tab.add_mesh(brushes.LABELS[brushes.MESH],G,pegada=_B);A.status.setText(f"{len(G)} caras añadidas al editor de colisión"+(f" · {B} partes con alfa descartadas"if B else''))
	def _on_obj_colision(A):
		if A.map is _A or A._block_edit():return
		B,K=QFileDialog.getOpenFileName(A,_tr(_BY),rutas.inicial('obj'),_tr(_BZ).format(objfile.EXT))
		if not B:return
		rutas.recordar('obj',B)
		try:base=objfile.leer(B,_I,A._prim[_d])
		except Exception as D:marca.error(A,_tr(_h),str(D));return
		E=objfile.medida(base[_y]);C=A._prim[_f]or A._escala_sugerida(E);F=DialogoObj(A,base[_E],E,[],[],0,0,_A,C,A._prim[_d],_D,_C,solo_forma=_B)
		if F.exec_()!=QDialog.Accepted:return
		L,M,C,G,N,I=F.valores();A._prim.update({_f:C,_d:G});H=A.gl.cursor_point();destino=list(H)if H is not _A else[_D,_D,_D]
		try:J=objfile.leer(B,C,G)
		except Exception as D:marca.error(A,_tr(_h),str(D));return
		piezas=objfile.apoyar(J[_y],destino);tris=[tuple(tuple(A[:3])for A in A)for p in piezas for A in p['tris']]
		if not tris:return
		A.coll_tab.add_mesh(base[_E],tris,crudo=not I);A._refresh_brushes();A.status.setText(_tr('{0} caras añadidas al editor de colisión').format(len(tris)))
	def _load_uv(A,key):
		if key is _A or A.map is _A or A.secondary_active()or not(0<=key[0]<len(A.map.groups)and 0<=key[1]<len(A.map.groups[key[0]].parts)):A.uv_tab.clear();return
		B=A.map.groups[key[0]].parts[key[1]];C=A.scene.images[B.tex_index]if 0<=B.tex_index<len(A.scene.images)else _A;tex=A.map.textures[B.tex_index]if 0<=B.tex_index<len(A.map.textures)else _A;size=(tex.width,tex.height)if tex else(128,128);D=pil_to_qimage(C)if C is not _A else _A;A.uv_tab.load_part(A.scene.part_names[key],B,D,size,A.formato==formato.BT3)
	def _on_uv_edited(A,edits):
		B=edits
		if A.map is _A or not B:return
		antes=A._snap([A.map_entry.index]);bt3=A.formato==formato.BT3;F=bma3 if bt3 else bma7;A.map.data=F.set_vertex_uvs(A.map.data,B);A.pck.set_entry(A.map_entry.index,A.map.data);G=A.scene.vert_offsets
		for(H,C,D)in B:
			I,J=(float(C),float(D))if bt3 else(raw_to_unit(C),raw_to_unit(D))
			for E in np.flatnonzero(G==H):A.scene.vertices[E,3]=I;A.scene.vertices[E,4]=J
		A.gl.reload_vertices();A._commit(_tr('editar UV de {0} vértices').format(len(B)),antes)
	def _mapd_entry(A):
		if A.pck is _A:return
		for B in A.pck.entries:
			if mapd.valid(B.data):return B
	def _show_ambient(A):
		B=A._mapd_entry()
		if B is _A:A.props.show_ambient({});A.props.show_moon(_A);return
		A.props.show_ambient({(13,0):mapd.color(B.data,13,0)});A.props.show_moon(mapd.moon(B.data))
	def _on_moon(A,on):
		B=A._mapd_entry()
		if B is _A or A._block_edit():return
		antes=A._snap([B.index]);A.pck.set_entry(B.index,mapd.set_moon(B.data,on));A._commit(_tr('encender la luna')if on else _tr('apagar la luna'),antes);A._show_ambient();A._mark_dirty()
	def _sync_clouds(A):
		A._sync_agua()
		if A.pck is _A:A.gl.set_clouds([],(4,0,_I,_D));A.tabs.setTabVisible(TAB_NUBES,_C);A.clouds_tab.load(_A);return
		if A.formato!=formato.BT3:A.gl.set_clouds([],(4,0,_I,_D));A.tabs.setTabVisible(TAB_NUBES,_B);A.clouds_tab.load(A._nubes_ttt(),not A.secondary_active());return
		D=A.pck.entries[CLOUD_ENTRY].data if len(A.pck.entries)>CLOUD_ENTRY else _L;C=A.pck.entries[CLOUD_TEX_ENTRY].data if len(A.pck.entries)>CLOUD_TEX_ENTRY else _L;A.tabs.setTabVisible(TAB_NUBES,_B)
		if not dbes.valid(D):A.gl.set_clouds([],(4,0,_I,_D));A.clouds_tab.load({'hay':_C},not A.secondary_active());return
		B=dbes.parse(D);E=ctex.parse(C,0)if C else[];F,G=[],[];H=max(1,dbes.preambulo(B,dbes.ESCALA))
		for(I,J)in dbes.mallas(B,scene.conv_array).items():J[:,3:5]*=H;K=ctex.decode(C,E[I])[0]if 0<=I<len(E)else _A;F.append({_W:J,_M:K});G.append(K)
		L,M=dbes.direccion_uv(dbes.preambulo(B,dbes.DIRECCION));A.gl.set_clouds(F,(H,dbes.preambulo(B,dbes.VELOCIDAD),L,M));A._sync_virtuales();A.clouds_tab.load({'hay':_B,_AJ:G,_f:dbes.preambulo(B,dbes.ESCALA),_q:dbes.preambulo(B,dbes.VELOCIDAD),_Be:dbes.preambulo(B,dbes.DIRECCION),_U:dbes.color_medio(B),_AY:dbes.nivel(B)},not A.secondary_active())
	def _sync_agua(A):
		B=_L
		if A.pck is not _A and A.formato==formato.BT3 and len(A.pck.entries)>ENTRADA_AGUA:B=A.pck.entries[ENTRADA_AGUA].data
		if not agua3.valid(B):A._agua=_A;A._agua_clave=_A;A._agua_capas=[];A.gl.set_agua([],[]);A.textures_tab.set_reparto(_C);A.agua_tab.load({},not A.secondary_active());return
		clave=hash(B)
		if A._agua_clave!=clave:
			m=agua3.parse(B);C=agua3.imagenes(m);D=agua3.mallas(m,scene.conv_array)
			for E in D:E[_M]=C[E[_H]]if 0<=E[_H]<len(C)else _A
			A._agua=m;A._agua_capas=D;A._agua_imgs=C;A._agua_clave=clave;A.gl.set_agua(D,A._normales_agua(),A._tintes_agua())
		A.textures_tab.set_reparto(_B);A.gl.set_agua_tintes(A._tintes_agua());A.agua_tab.load(A._info_agua(),not A.secondary_active());A._sync_virtuales()
	def _normales_agua(A):
		B=_L
		if A.pck is not _A and len(A.pck.entries)>ENTRADA_NORMALES:B=A.pck.entries[ENTRADA_NORMALES].data
		clave=hash(B)
		if A._norm_clave!=clave:A._norm_clave=clave;A._norm_cache=agua3.relieve(B)
		return A._norm_cache
	def _info_salpicadura(A):
		B=A._mapd_entry()
		if B is _A or A.formato!=formato.BT3:return
		C=A.pck.entries[ENTRADA_EFECTO].data if len(A.pck.entries)>ENTRADA_EFECTO else _L;return{_Q:bool(mapd.ambient_flags(B.data)&mapd.SPLASH_BIT),_O:mapd.height(B.data),_v:mapd.filtro_agua(B.data),_AZ:len(ctex.parse(C,0))if C else 0}
	def _subgrupos_seleccionados(C):
		A=C.doc_map()
		if A is _A or C.formato!=formato.BT3:return[]
		D=[]
		for(B,E)in C._sel_keys:
			if B>=len(A.groups)or E>=len(A.groups[B].parts):continue
			G=A.groups[B].parts[E];F=A.groups[B].subgroups[G.subgroup]
			if F not in D:D.append(F)
		return D
	def _partes_animadas(C):
		A=C.doc_map()
		if A is _A or C.formato!=formato.BT3:return{}
		indices={A.offset:A.index for A in A.utx};D={}
		for B in A.subgroups:
			E=indices.get(B.utx_off)if B.utx_off else _A
			if E is _A:continue
			for p in B.parts:D[p.group,p.index]=E
		return D
	def _ciclos_mapa(A):
		B=A.doc_map()
		if B is _A or A.formato!=formato.BT3:return[]
		return[{_X:A.index,_AE:A.kind,_AF:A.value,_Y:list(A.refs)}for A in B.utx]
	def _sync_virtuales(A):
		G='Capa {0}';B=[];C=A._objetos_epck()
		if C:D=A.textures_tab.objs.objetos;B.append((_At,_B1,[(_tr(_Bf).format(A+1),(D[A][_Au]or[_A])[0]if A<len(D)else _A)for A in range(len(C))]))
		E=getattr(A.gl,'_nubes',[])or[]
		if E:B.append(('nubes','Nubes',[(_tr(G).format(A+1),B.get(_M))for(A,B)in enumerate(E)]))
		F=[(_tr(G).format(A+1),B.get(_M))for(A,B)in enumerate(getattr(A,'_agua_capas',[])or[])]
		if F:B.append(('agua','Agua y lava',F))
		A.outliner.set_virtuales(B)
	def _on_virtual(A,clave,indice):
		B=indice
		if clave==_At:
			A.tabs.setCurrentIndex(TAB_TEX);C=A.textures_tab;D=C.izquierda.indexOf(C.pagina_objs)
			if D>=0:C.izquierda.setCurrentIndex(D)
			if B>=0:C.objs.seleccionar_objeto(B)
		elif clave=='nubes':A.tabs.setCurrentIndex(TAB_NUBES)
		elif clave=='agua':
			A.tabs.setCurrentIndex(TAB_AGUA)
			if B>=0:A.agua_tab.seleccionar([B])
	def _objetos_epck(A):
		if A.formato!=formato.BT3 or A.pck is _A or len(A.pck.entries)<=epck3.ENTRADA:return[]
		return epck3.objetos(A.pck.entries[epck3.ENTRADA].data)
	def _sync_objetos(A):
		bt3=A.formato==formato.BT3;B=A._objetos_epck()if bt3 else[];A.textures_tab.set_objetos(bt3 and bool(B))
		if not bt3:A.gl.set_objetos([]);A.gl.set_objetos_selection([]);A.gl.set_objetos_ocultos([]);A.textures_tab.objs.load([],_C);A.objetos_tab.load([],{},_C);A.tabs.setTabVisible(TAB_OBJ,_C);A._sync_virtuales();return
		C=[]
		for D in B:C.append({_Au:epck3.imagenes(D),'medidas':[(A.width,A.height,A.n_colors,A.pix_size)for A in epck3.texturas(D)],_U:epck3.color(D)})
		A.textures_tab.objs.load(C,not A.secondary_active());A._sync_virtuales();A.gl.set_objetos(A._objetos_visor(B));A._sync_objetos_tab(B,C)
	def _sync_objetos_tab(A,objs,datos):
		N='forma';C=objs;F=[];G={}
		for D in A._instancias_objetos():
			B=D[_F]
			if B>=len(C):continue
			H=G.get(B,0);G[B]=H+1;O,P,Q=D[_G];F.append({_F:B,'sitio':H,_k:D[_k],_G:(O,-P,Q),_e:D[_e],_AT:epck3.duracion(C[B])})
		I=mobj3.presets();J=[p for p in I if p.get(_M)is not _A];R={p['firma']:p for p in J};S={p[N]:p for p in J if p.get(N)};K={}
		for(E,T)in enumerate(datos):L=R.get(mobj3.firma(C[E]))or S.get(mobj3.firma_suave(C[E]));K[E]=L[_M]if L else(T[_Au]or[_A])[0]
		M=not A.secondary_active();A.objetos_tab.set_catalogo(I,M,len(A.pck.raw)if A.pck else 0);A.objetos_tab.load(F,K,M);A.tabs.setTabVisible(TAB_OBJ,A.formato==formato.BT3)
	def _piezas_de(B,origen):
		if isinstance(origen,int):C=B._objetos_epck();return(list(C[origen]),_A)if 0<=origen<len(C)else _A
		if origen is _A:
			A,F=QFileDialog.getOpenFileName(B,_tr('Abrir objeto'),rutas.inicial(_F),_Bg)
			if not A:return
			rutas.recordar(_F,A)
		else:A=os.path.join(mobj3.CARPETA,str(origen))
		try:D=mobj3.cargar(A);return D[_y],D.get('ficha')
		except Exception as E:marca.error(B,_tr('No se pudo abrir el objeto'),str(E));return
	def _plantilla_ficha(E,indice_objeto,ficha=_A):
		C=ficha;D=E._mapd_entry()
		for A in mapd.objects(D.data):
			if A[_F]-1==indice_objeto:return bytearray(D.data[A[_R]:A[_R]+64])
		if C:return bytearray(bytes(C)[:64].ljust(64,b'\x00'))
		B=bytearray(64);struct.pack_into(_x,B,4,1073741824);struct.pack_into(_x,B,12,-1);return B
	def _nueva_instancia(C,indice_objeto,pos,giro,ficha=_A):
		D=indice_objeto;B=C._mapd_entry()
		if B is _A:return
		A=C._plantilla_ficha(D,ficha);struct.pack_into('<2i',A,0,0,1073741824);struct.pack_into(_x,A,12,-1);struct.pack_into(_x,A,8,int(D)+1);struct.pack_into('<3f',A,32,float(pos[0]),float(pos[1]),-float(pos[2]));struct.pack_into('<f',A,44,_D);struct.pack_into('<f',A,52,float(giro));E=mapd.add_object(B.data,bytes(A),mapd.header(B.data)['objects']);C.pck.set_entry(B.index,E)
	def _on_objeto_add(A,origen):
		if A.formato!=formato.BT3 or A._block_edit():return
		B=A._piezas_de(origen)
		if not B or not B[0]:return
		piezas,F=B;antes=A._snap([epck3.ENTRADA,A._mapd_entry().index]);G=A._objetos_epck()
		if isinstance(origen,int):C=origen
		else:A.pck.set_entry(epck3.ENTRADA,epck3.agregar(A.pck.entries[epck3.ENTRADA].data,piezas));C=len(G)
		D=A.doc_scene();E=getattr(D,_Bh,(_D,_D,_D))if D else(0,0,0);A._nueva_instancia(C,(float(E[0]),_D,float(E[1])),_D,F);A._commit(_tr('añadir un objeto animado'),antes);A._load_destructibles(A.map,A.scene,mantener=_B);A._sync_objetos();A.objetos_tab.seleccionar(len(A.objetos_tab.instancias)-1);A.status.setText(_tr('Objeto añadido'))
	def _on_objeto_dup(A,fila):
		B=A._instancia(fila)
		if B is _A or A._block_edit():return
		antes=A._snap([A._mapd_entry().index]);C,D,E=B[_G];A._nueva_instancia(B[_F],(C+6e1,D,E),B[_e]);A._commit(_tr('duplicar un objeto animado'),antes);A._load_destructibles(A.map,A.scene,mantener=_B);A._sync_objetos();A.objetos_tab.seleccionar(len(A.objetos_tab.instancias)-1)
	def _on_objeto_del(A,fila):
		B=A._instancia(fila);C=A._mapd_entry()
		if B is _A or C is _A or A._block_edit():return
		antes=A._snap([epck3.ENTRADA,C.index]);A.pck.set_entry(C.index,mapd.remove_object(C.data,B[_k]));D=[A for A in A._instancias_objetos()if A[_F]==B[_F]]
		if not D:E=A.pck.entries[epck3.ENTRADA].data;A.pck.set_entry(epck3.ENTRADA,epck3.quitar(E,B[_F]));A._renumerar_objetos(B[_F])
		A._commit(_tr('quitar un objeto animado'),antes);A._load_destructibles(A.map,A.scene,mantener=_B);A._sync_objetos();A.status.setText(_tr('Objeto quitado'))
	def _renumerar_objetos(C,borrado):
		D=C._mapd_entry();A=bytearray(D.data)
		for B in mapd.objects(bytes(A)):
			if B[_F]-1>borrado:struct.pack_into(_x,A,B[_R]+8,B[_F]-1)
		C.pck.set_entry(D.index,bytes(A))
	def _instancia(B,fila):A=B.objetos_tab.instancias;return A[fila]if 0<=fila<len(A)else _A
	def _on_objeto_export(A,fila):
		B=A._instancia(fila);E=A._objetos_epck()
		if B is _A or B[_F]>=len(E):return
		H=_tr(_Bf).format(B[_F]+1);C,J=QFileDialog.getSaveFileName(A,_tr('Guardar objeto'),rutas.inicial(_F,f"objeto{B[_F]+1}.mobj"),_Bg)
		if not C:return
		rutas.recordar(_F,C);F=A._mapd_entry();G=_A
		for D in mapd.objects(F.data):
			if D[_p]==B[_k]:G=F.data[D[_R]:D[_R]+64]
		try:mobj3.guardar(C,E[B[_F]],H,G)
		except Exception as I:marca.error(A,_tr(_A8),str(I));return
		A.status.setText(_tr('Objeto guardado'))
	def _objeto_actual(B):
		A=B._instancia(B.objetos_tab.lista.currentRow());C=B._objetos_epck()
		if A is _A or A[_F]>=len(C):return _A,_A,_A
		return C,A[_F],A
	def _guardar_animacion(A,canales,etiqueta):
		B,D,F=A._objeto_actual()
		if B is _A:return
		E=A.gl.hueso_sel;C=sorted(A.gl.obj_sels);B[D]=epck3.escribir_animacion(B[D],canales);A._guardar_objetos(B,etiqueta);A.gl.set_objetos_selection(C)
		if C:A.objetos_tab.seleccionar(C[0])
		A.gl.set_hueso(E);A._on_hueso(E)
	def _on_clave(A,con_tras,con_giro):
		G=con_giro;F=con_tras;H,J,K=A._objeto_actual();B=A.gl.hueso_sel
		if H is _A or B<0 or A._block_edit():return
		C=epck3.animacion(H[J])
		if B>=len(C):return
		D=float(int(round(A.gl.obj_frame_de(A.gl._ob_ref))));epck3.insertar_clave(C,B,D,F,G);E=A.gl.pose_viva(B)if A.gl.pose_sucia else _A
		if E is not _A:
			I=int(np.argmin(np.abs(C[B]['frames']-D)))
			if F:C[B]['tras'][I]=E[0]
			if G:C[B][_e][I]=E[1]
		A.gl.pose_sucia=_C;A._guardar_animacion(C,_tr('insertar una clave'));A.status.setText(_tr('Clave guardada en el fotograma {0}').format(int(D)+1))
	def _on_hueso_editado(A,hueso,tras,giro):
		B=hueso;D,F,G=A._objeto_actual()
		if D is _A or B<0 or A._block_edit():return
		C=epck3.animacion(D[F])
		if B>=len(C):return
		E=float(int(round(A.gl.obj_frame_de(A.gl._ob_ref))));epck3.insertar_clave(C,B,E);epck3.mover_clave(C[B],E,tras,giro);A._guardar_animacion(C,_tr('posar un hueso'))
	def _on_convertir_objeto(A,claves):
		H='convertir en objeto animado'
		if A.formato!=formato.BT3 or not claves or A._block_edit():return
		B=A.map;C=[B.groups[A].parts[C]for(A,C)in claves if A<len(B.groups)and C<len(B.groups[A].parts)]
		if not C:return
		if QMessageBox.question(A,_tr('Convertir en objeto animado'),_tr('Las partes elegidas salen del mapa y pasan a ser un objeto con un hueso por parte.\n\n¿Continuar?'),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		F=[_tr('De abajo hacia arriba'),_tr('De arriba hacia abajo'),_tr('De izquierda a derecha'),_tr('De derecha a izquierda')];G='abajo'
		if len(C)>1:
			I,J=QInputDialog.getItem(A,_tr('Jerarquía de huesos'),_tr('El primer hueso manda sobre los demás'),F,0,_C)
			if not J:return
			G=epck3.ORDENES[F.index(I)]
		try:K,M=epck3.desde_partes(B,C,lambda p:p.tex_index,G)
		except Exception as D:marca.error(A,_tr(_Aa),str(D));return
		E=mapa=_A;aviso=''
		try:E,mapa=mpart3.delete(B,list(claves))
		except Exception as D:aviso=str(D)
		antes=A._snap([epck3.ENTRADA,A._mapd_entry().index,A.map_entry.index]);L=A._objetos_epck();A.pck.set_entry(epck3.ENTRADA,epck3.agregar(A.pck.entries[epck3.ENTRADA].data,K));A._nueva_instancia(len(L),(_D,_D,_D),_D)
		if E is not _A:A._rebuild_map(E,_tr(H),seleccion=[],mapa=mapa)
		else:A._commit(_tr(H),antes)
		A._load_destructibles(A.map,A.scene,mantener=_B);A._sync_objetos();A.tabs.setCurrentIndex(TAB_OBJ);A.objetos_tab.seleccionar(len(A.objetos_tab.instancias)-1)
		if aviso:marca.aviso(A,_tr('Objeto creado'),_tr('El objeto ya está en el mapa, pero las partes originales siguen ahí: {0}').format(aviso))
		A.status.setText(_tr('Objeto animado creado con {0} huesos').format(len(C)))
	def _on_duracion(A,total):
		C=total;D,E,F=A._objeto_actual()
		if D is _A or A._block_edit():return
		B=epck3.animacion(D[E])
		if not B or int(B[0]['ultimo'])+1==int(C):return
		epck3.set_duracion(B,C);A._guardar_animacion(B,_tr('cambiar el largo de la animación'));A.status.setText(_tr('La animación dura {0} fotogramas').format(C))
	def _on_simplificar(A):
		C,F,G=A._objeto_actual();D=A.gl.hueso_sel
		if C is _A or A._block_edit():return
		B=epck3.animacion(C[F]);objetivo=[D]if D>=0 else range(len(B));E=sum(epck3.simplificar(B[A])for A in objetivo)
		if not E:A.status.setText(_tr('No había claves de más'));return
		A._guardar_animacion(B,_tr('simplificar la animación'));A.status.setText(_tr('{0} claves quitadas').format(E))
	def _on_linea_editada(A):
		D,F,G=A._objeto_actual();C=A.gl.hueso_sel;E=A.objetos_tab.linea.cam
		if D is _A or C<0 or E is _A or A._block_edit():return
		B=epck3.animacion(D[F])
		if C>=len(B):return
		B=epck3.canales_de_vista(B,C,E,B[C]['ultimo']);A._guardar_animacion(B,_tr('mover claves'))
	def _on_pose_mode(A,activo):B=activo;A._on_hueso(A.gl.hueso_sel if B else-1);A.status.setText(_tr('Modo pose')if B else _tr('Modo objetos'))
	def _on_hueso(A,hueso):
		B=hueso;D=_A
		if A.gl.pose_mode and B>=0:
			E=A._objetos_epck();C=A._instancia(A.objetos_tab.lista.currentRow())
			if C is not _A and C[_F]<len(E):F=E[C[_F]];D=epck3.CanalVista(epck3.animacion(F),B,epck3.duracion(F)-1)
		A.objetos_tab.set_pose(A.gl.pose_mode,B,D)
	def _on_objeto_sel_tab(A,fila):A.gl.set_objetos_selection([fila])
	def _on_objeto_sel_visor(A,indice):
		B=indice
		if A.tabs.currentIndex()==TAB_DEST:
			if B>=0 and A._sel_keys:A._set_selection([],push=_C)
			A.destruct_tab.set_selection(len(A._sel_keys)or len(A.gl.obj_sels));A._sync_destruct();return
		if B>=0:A.objetos_tab.seleccionar(B)
	def _escribir_objeto(A,registro,pos,giro,etiqueta):
		B=A._mapd_entry()
		if B is _A or A._block_edit():return _C
		E={A[_p]:A for A in mapd.objects(B.data)};C=E.get(registro)
		if C is _A:return _C
		antes=A._snap([B.index]);D=destructibles.set_trigger(B.data,C[_R],pos,C['radius']);D=mapd.set_objeto_giro(D,C[_R],giro);A.pck.set_entry(B.index,D);A._commit(etiqueta,antes);return _B
	def _on_objeto_tab_edit(A,fila,pos,giro):
		B=fila;C=A.objetos_tab.instancias[B]if 0<=B<len(A.objetos_tab.instancias)else _A
		if C is _A:return
		if A._escribir_objeto(C[_k],pos,giro,_tr(_Bi)):A._load_destructibles(A.map,A.scene,mantener=_B);A._sync_objetos();A.objetos_tab.seleccionar(B);A.gl.set_objetos_selection([B])
	def _on_objeto_visor_edit(A,cambios):
		B=_C
		for(registro,C,giro)in cambios:pos=C[0],C[2],C[1];B=A._escribir_objeto(registro,pos,giro,_tr(_Bi))or B
		if B:
			D=sorted(A.gl.obj_sels);A._load_destructibles(A.map,A.scene,mantener=_B);A._sync_objetos();A.gl.set_objetos_selection(D)
			if D:A.objetos_tab.seleccionar(D[0])
	def _instancias_objetos(D):
		B=D._mapd_entry()
		if B is _A or not mapd.valid(B.data):return[]
		C=[]
		for A in mapd.objects(B.data):
			if A.get(_F,-1)>=1:E,F,G=A[_G];C.append({_F:A[_F]-1,_k:A[_p],'ex':A['ex'],_G:(E,-F,G),_e:A[_e]})
		return C
	def _objetos_visor(E,objs):
		A=[]
		for C in objs:
			try:A.append({_Ab:epck3.capas_esqueleto(C),'huesos':epck3.esqueleto(C),'canales':epck3.animacion(C),_AT:epck3.duracion(C)})
			except Exception:A.append(_A)
		D=[]
		for B in E._instancias_objetos():
			base=A[B[_F]]if B[_F]<len(A)else _A
			if base is _A:continue
			pos=scene.conv_array(np.array([B[_G]],dtype=np.float32))[0];D.append(dict(base,pos=pos,giro=B[_e],registro=B[_k]))
		if not D:
			F=E.doc_scene();G=np.asarray(getattr(F,_Bh,(_D,_D,_D))if F else(_D,_D,_D),dtype=np.float32);G[2]=_D
			for base in A:
				if base is not _A:D.append(dict(base,pos=G,giro=_D,registro=-1))
		return D
	def _guardar_objetos(A,objs,etiqueta):antes=A._snap([epck3.ENTRADA]);A.pck.set_entry(epck3.ENTRADA,epck3.construir(objs));A._commit(etiqueta,antes);A._sync_objetos()
	def _on_obj_export(A,obj,tex):
		B=obj;E=A._objetos_epck()
		if not 0<=B<len(E):return
		C=epck3.imagenes(E[B])
		if not 0<=tex<len(C)or C[tex]is _A:return
		D,F=QFileDialog.getSaveFileName(A,_tr('Exportar PNG'),rutas.inicial(_i,f"objeto{B+1}_textura{tex+1}.png"),'PNG (*.png)')
		if not D:return
		rutas.recordar(_i,D);C[tex].save(D);A.status.setText(_tr('Textura exportada'))
	def _on_obj_replace(A,obj,tex):
		C=obj;B=A._objetos_epck()
		if not 0<=C<len(B)or A._block_edit():return
		D,G=QFileDialog.getOpenFileName(A,_tr('Reemplazar textura'),rutas.inicial(_i),_BF)
		if not D:return
		rutas.recordar(_i,D)
		try:from PIL import Image;E=Image.open(D).convert(_c);B[C]=epck3.reemplazar(B[C],tex,E)
		except Exception as F:marca.error(A,_tr(_j),str(F));return
		A._guardar_objetos(B,_tr('reemplazar una textura del objeto'));A.status.setText(_tr('Textura reemplazada'))
	def _sync_animadas(A):
		bt3=A.formato==formato.BT3;A.textures_tab.set_animadas(bt3)
		if not bt3:return
		B,C=A.doc_map(),A.doc_scene();D={A.index:C.images[A.index]if A.index<len(C.images)else _A for A in B.textures};E={A.index:(A.width,A.height,A.n_colors)for A in B.textures};A._sync_objetos();A.textures_tab.anim.load(A._ciclos_mapa(),D,E,not A.secondary_active());A.gl.set_anim_tex(A._partes_animadas(),A._ciclos_mapa());A._sync_anim_seleccion()
	def _on_tex_subtab(A,_indice):
		B=A.textures_tab.en_animadas();A.gl.seleccion_simple=B
		if A.tabs.currentIndex()==TAB_TEX:A.gl.solo_vista=not B;A.gl.update()
	def _sync_anim_seleccion(B):
		if B.formato!=formato.BT3:return
		E=B.doc_map();A=B._subgrupos_seleccionados();F=[A.tex_index for A in A];G={A.utx_off for A in A};C=_A
		if len(G)==1 and A and A[0].utx_off:
			for D in E.utx:
				if D.offset==A[0].utx_off:C=D.index
		B.textures_tab.anim.set_seleccion(len(A)==1,C,F)
	def _utx_en_sitio(E,ciclos,asigna_extra):
		A=ciclos;B=E.doc_map()
		if asigna_extra or len(A)!=len(B.utx):return _C
		for(C,D)in zip(B.utx,A):
			if D.get(_X)!=C.index or len(D[_Y])!=C.n_refs:return _C
		return _B
	def _aplicar_utx(A,ciclos,asigna_extra=_A,etiqueta=''):
		H=asigna_extra;C=ciclos;B=A.doc_map()
		if B is _A or A._block_edit():return
		if A._utx_en_sitio(C,H):
			antes=A._snap([A.map_entry.index]);B.data=bma3.parchear_utx(B.data,B,C);A.pck.set_entry(A.map_entry.index,B.data)
			for(D,E)in zip(B.utx,C):D.kind,D.value,D.refs=int(E[_AE]),float(E[_AF]),list(E[_Y])
			A.gl.set_anim_tex(A._partes_animadas(),A._ciclos_mapa());A._commit(etiqueta or _tr(_Av),antes);return
		K={A.offset:A.index for A in B.utx};destino={B.get(_X):A for(A,B)in enumerate(C)};F={}
		for G in B.subgroups:
			if G.utx_off:F[G.offset]=destino.get(K.get(G.utx_off))
		for(L,M)in(H or{}).items():F[L]=M
		N=[{_AE:A[_AE],_AF:A[_AF],_Y:A[_Y]}for A in C];antes=A._snap([A.map_entry.index]);I=A.textures_tab.anim.lista.currentRow()
		try:O=bma3.escribir_utx(B,N,F,aplicar=_B)
		except Exception as P:marca.error(A,_tr('No se pudo cambiar la animación'),str(P));return
		A.pck.set_entry(A.map_entry.index,O);A._commit(etiqueta or _tr(_Av),antes);A._sync_animadas();J=A.textures_tab.anim.lista
		if 0<=I<J.count():J.setCurrentRow(I)
	def _on_anim_edited(A,ciclos):A._aplicar_utx(ciclos,etiqueta=_tr(_Av))
	def _on_anim_assign(A,indice):
		B=A._subgrupos_seleccionados()
		if not B:return
		C=A.textures_tab.anim.ciclos;A._aplicar_utx(C,{A.offset:int(indice)for A in B},_tr(_BM));A.status.setText(_tr(_BN))
	def _on_anim_unassign(A):
		B=A._subgrupos_seleccionados()
		if not B:return
		A._aplicar_utx(A.textures_tab.anim.ciclos,{A.offset:_A for A in B},_tr('quitar una animación'));A.status.setText(_tr('La superficie seleccionada ya no se anima'))
	def _on_anim_create(A):
		D=A._subgrupos_seleccionados()
		if len(D)==1:base,B=D[0].tex_index,{D[0].offset:_A}
		else:
			base=A.textures_tab.anim.elegir_imagen()
			if base is _A:return
			B={}
		C=[dict(A)for A in A.textures_tab.anim.ciclos];C.append({_X:_A,_AE:1,_AF:.5,_Y:[base]})
		if B:B={A:len(C)-1 for A in B}
		A._aplicar_utx(C,B,_tr('crear una animación'));A.textures_tab.anim.lista.setCurrentRow(len(C)-1);A.status.setText(_tr('Animación creada: añádele imágenes'))
	def _info_lluvia(A):
		if A.formato!=formato.TTT or A.map is _A:return
		B=lluvia.partes(A.map);return{_Q:bool(B),_q:lluvia.velocidad(A.map),_A5:len(B)}
	def _info_tormenta(A):
		if A.formato!=formato.BT3 or A.pck is _A or len(A.pck.entries)<=ENTRADA_TORMENTA:return
		B=A.pck.entries[ENTRADA_TORMENTA].data;return{_Q:tormenta3.activa(B),'rayos':tormenta3.con_rayos(B),_AZ:len(tormenta3.texturas(B))}
	def _texturas_tormenta(A):
		if A.formato!=formato.BT3 or A.pck is _A or len(A.pck.entries)<=ENTRADA_TORMENTA:return[]
		return tormenta3.imagenes(A.pck.entries[ENTRADA_TORMENTA].data)
	def _info_agua(B):
		m=B._agua;C=B._mapd_entry();D=[]
		for A in B._agua_capas:gris,alfa=agua3.tono(m,A[_r]);E=[agua3.vertices(m,m.superficies[A])[:,1]for A in A[_r]];F=float(np.median(np.concatenate(E)))if E else _A;D.append({_M:A[_M],_H:A[_H],_A3:A[_A3],_l:A[_l],'brillo':gris,'alfa':alfa,_r:A[_r],_O:F,'triangulos':sum(m.superficies[A].n_tri for A in A[_r])})
		return{_Ab:D,_AZ:B._agua_imgs,'relieve_disponible':bool(B._normales_agua()),_U:B._info_color_agua(),_O:mapd.height(C.data)if C is not _A else _D}
	def _on_salpicadura(A,datos):
		D=datos;B=A._mapd_entry()
		if B is _A or A._block_edit():return
		antes=A._snap([B.index]);C=mapd.set_ambient_bit(B.data,mapd.SPLASH_BIT,bool(D.get(_Q)));C=mapd.set_height(C,float(D.get(_O,_D)))
		if C==B.data:return
		A.pck.set_entry(B.index,C);A._commit(_tr('cambiar la salpicadura'),antes);A._agua_clave=_A;A._sync_agua();A._sync_particles();A._show_ambient()
	def _tintes_agua(C):
		D=C._info_color_agua()or{};A={}
		for clave in(_Ac,_l):
			B=D.get(clave)
			if B:A[clave]=tuple(A/255. for A in B[:3])
		return A
	def _info_color_agua(A):
		B=A._mapd_entry()
		if B is _A or A.formato!=formato.BT3:return
		C=mapd.luz_agua(B.data)or{};return{_Ac:C.get(_Ac),_l:C.get(_l)}
	def _on_agua_color(A,clave,rgba):
		B=A._mapd_entry()
		if B is _A or A._block_edit():return
		antes=A._snap([B.index])
		if clave==_v:C=mapd.set_filtro_agua(B.data,rgba)
		else:C=mapd.set_luz_agua(B.data,**{clave:rgba})
		if C==B.data:return
		A.pck.set_entry(B.index,C);A._commit(_tr('cambiar el color del agua'),antes);A._sync_agua();A._sync_particles()
	def _on_agua_edit(A,datos):
		E=datos
		if A._agua is _A or A._block_edit():A._sync_agua();return
		m,C=A._agua,E[_r];D,B=E['campo'],E[_AA];antes=A._snap([ENTRADA_AGUA])
		if D==_q:agua3.set_velocidad(m,C,B[0],B[1]);etiqueta=_tr('cambiar la velocidad del agua')
		elif D=='brillo':agua3.escalar_tono(m,C,gris=B);etiqueta=_tr('cambiar el brillo del agua')
		elif D=='alfa':agua3.escalar_tono(m,C,alfa=B);etiqueta=_tr('cambiar la opacidad del agua')
		elif D==_l:agua3.set_relieve(m,C,bool(B));etiqueta=_tr('cambiar el relieve del agua')
		elif D=='textura':agua3.set_textura(m,C,B);etiqueta=_tr('cambiar la textura del agua')
		else:return
		A.pck.set_entry(ENTRADA_AGUA,agua3.build(m));A._commit(etiqueta,antes);A._sync_agua()
	def _on_agua_sel(B,indices):
		B.gl.set_agua_selection(indices);A=len(indices)
		if A:B.status.setText(_tr('{0} capas de agua seleccionadas').format(A)if A>1 else _tr('Capa de agua {0}').format(indices[0]+1))
	def _on_agua_click(B,x,y,suma):
		A=B.gl.agua_at(x,y);C=B.agua_tab.capas_seleccionadas()
		if A<0:D=C if suma else[]
		elif suma:D=[B for B in C if B!=A]if A in C else C+[A]
		else:D=[A]
		B.agua_tab.seleccionar(sorted(D));B._on_agua_sel(sorted(D))
	def _start_agua_transform(A,mode):
		B=A.agua_tab.capas_seleccionadas()
		if A._agua is _A or not B or A._block_edit():return
		base={B:A._agua_capas[B][_W][:,0:3].copy()for B in B if B<len(A._agua_capas)}
		if not base:return
		C=np.concatenate(list(base.values()));D=(C.min(axis=0)+C.max(axis=0))*.5;A._agua_geo={_N:base,_A4:tuple(float(A)for A in D),_K:_A,'mode':mode};A.gl.transform_pivot=A._agua_geo[_A4];A.gl.setFocus()
		if not A.gl.start_transform(mode):A._agua_geo=_A
	def _on_agua_transform(A,mode,value):
		B=A._agua_geo;C=geometry.matrix(mode,value,B[_A4]);B[_K]=C
		for(D,base)in B[_N].items():A._agua_capas[D][_W][:,0:3]=geometry.apply_view(base,C).astype(np.float32)
		A.gl.reload_agua();E=_A0[A.gl.taxis]if A.gl.taxis is not _A else _tr(_A1);etiqueta={_J:_A2,_V:_AC,_S:_AD}[mode];A.status.setText(_tr(_Bj).format(_tr(etiqueta),E,len(B[_N])))
	def _end_agua_transform(A,aplicado):
		B,A._agua_geo=A._agua_geo,_A
		if B is _A:return
		if not aplicado or B[_K]is _A:
			for(D,base)in B[_N].items():A._agua_capas[D][_W][:,0:3]=base
			A.gl.reload_agua();A.status.setText(_tr(_AX));return
		m,G=A._agua,B[_K];antes=A._snap([ENTRADA_AGUA])
		for D in B[_N]:
			for H in A._agua_capas[D][_r]:F=m.superficies[H];C=agua3.vertices(m,F);E=geometry.apply_view(scene.conv_array(C[:,0:3].astype(np.float64)),G);C[:,0]=E[:,0];C[:,1]=-E[:,2];C[:,2]=E[:,1];agua3.set_vertices(m,F,C)
		I={_J:_Ap,_V:'escalar',_S:'rotar'};A.pck.set_entry(ENTRADA_AGUA,agua3.build(m));A._commit(_tr('{0} {1} capas de agua').format(_tr(I.get(B['mode'],_Bk)),len(B[_N])),antes);A._sync_agua()
	def _on_domo(A,datos):
		B=datos;F=A.pck.entries[CLOUD_ENTRY]if A.pck is not _A and len(A.pck.entries)>CLOUD_ENTRY else _A
		if F is _A or not dbes.valid(F.data)or A._block_edit():return
		C=dbes.parse(F.data);dbes.set_preambulo(C,dbes.ESCALA,B[_f]);dbes.set_preambulo(C,dbes.VELOCIDAD,B[_q]);dbes.set_preambulo(C,dbes.DIRECCION,B[_Be]);dbes.set_color(C,B[_U]);dbes.set_nivel(C,B[_AY]);G=[CLOUD_ENTRY];D=A._mapd_entry();preset=dbes.preset_color(B.get('preset')or'')
		if preset is not _A and D is not _A:G.append(D.index)
		antes=A._snap(G);A.pck.set_entry(CLOUD_ENTRY,dbes.build(C))
		if preset is not _A and D is not _A:
			E=D.data
			for(H,I)in enumerate(preset['ambiente']):J=mapd.color(E,13,H);E=mapd.set_color(E,13,tuple(I)+(J[3],),H)
			A.pck.set_entry(D.index,E)
		A._commit(_tr('ajustar las nubes'),antes);A._show_ambient();A._sync_clouds();A._mark_dirty()
	def _banco_nubes(D,img,capa,banco):
		A=banco;C=ctex.parse(A,0)if A else[]
		if 0<=capa<len(C):B=C[capa];return ctex.replace(A,B,img.convert(_c).resize((B.width,B.height)))
		return ctex.banco([ctex.nueva(256,256,256,img)])
	def _partes_nube_ttt(C):
		A=C.doc_map()
		if A is _A:return[]
		D=clouds.marcar(A);B=A.groups[clouds.GRUPO_ANIM].parts;return[B[A]for(A,C)in D if A<len(B)]
	def _nubes_ttt(C):
		F,A=C.doc_map(),C.doc_scene()
		if F is _A or A is _A:return
		B=C._partes_nube_ttt();G=[A.images[p.tex_index]if 0<=p.tex_index<len(A.images)else _A for p in B];H=[(_signo(p.anim&255),_signo(p.anim>>8&255))for p in B];D=255,255,255;claves=[(clouds.GRUPO_ANIM,p.index)for p in B];E=vpaint.vertices_de(A,claves)if claves else[]
		if len(E):D=vpaint.color_en(A,E[0])
		return{'hay':bool(B),_AJ:G,_U:D,_AG:H}
	def _on_cloud_anim(A,capa,u,v):
		B=A._partes_nube_ttt()
		if not 0<=capa<len(B):return
		A._on_part_anim([(clouds.GRUPO_ANIM,B[capa].index)],u,v);A._sync_clouds()
	def _on_cloud_texture(A,archivo,capa):
		G='cambiar la textura de las nubes';C=capa;D=clouds.imagen(archivo)
		if D is _A or A.pck is _A or A._block_edit():return
		if A.formato!=formato.BT3:
			E=A._partes_nube_ttt()
			if not 0<=C<len(E):return
			F=E[C].tex_index;B=A.map.textures[F];A._aplicar_textura(F,D.resize((B.width,B.height)),B.width,B.height,B.n_colors,_tr(G));A._sync_clouds();return
		H=A.pck.entries[CLOUD_TEX_ENTRY].data;antes=A._snap([CLOUD_TEX_ENTRY]);QApplication.setOverrideCursor(Qt.WaitCursor)
		try:I=A._banco_nubes(D,C,H)
		except Exception as J:QApplication.restoreOverrideCursor();marca.error(A,_tr(_j),str(J));return
		QApplication.restoreOverrideCursor();A.pck.set_entry(CLOUD_TEX_ENTRY,I);A._commit(_tr(G),antes);A.textures_tab.load_special(A._special_textures());A._sync_clouds();A._mark_dirty()
	def _on_add_clouds(A,domo,archivos):
		C=archivos
		if A.pck is _A or A._block_edit():return
		if A.formato!=formato.BT3:A._on_clouds(domo,C);return
		B=[clouds.imagen(A)for A in C]
		if not B or any(A is _A for A in B):return
		preset=dbes.preset_domo(domo)
		try:D=dbes.plantilla(preset['archivo'])
		except Exception as E:marca.error(A,_tr(_s),str(E));return
		antes=A._snap([CLOUD_TEX_ENTRY,CLOUD_ENTRY]);QApplication.setOverrideCursor(Qt.WaitCursor)
		try:F=[ctex.nueva(256,256,256,A)for A in B[:preset[_Ab]]];A.pck.set_entry(CLOUD_TEX_ENTRY,ctex.banco(F));A.pck.set_entry(CLOUD_ENTRY,dbes.build(D))
		finally:QApplication.restoreOverrideCursor()
		A._commit(_tr('añadir nubes'),antes);A.textures_tab.load_special(A._special_textures());A._sync_clouds();A._mark_dirty()
	def _quitar_nubes_ttt(A):
		E=A._partes_nube_ttt()
		if A.map is _A or not E:return
		F={(clouds.GRUPO_ANIM,p.index)for p in E};K={p.tex_index for p in E}
		try:
			G=builder.delete(A.map,list(F));m=bma7.parse(G);B=K-{p.tex_index for p in m.parts};H=[A.index for A in m.textures if A.index not in B]
			if B and H:I={B:A for(A,B)in enumerate(H)};I.update({A:0 for A in B});G=builder.set_texture_set(m,H,I)
		except Exception as L:marca.error(A,_tr('No se pudieron eliminar las nubes'),str(L));return
		mapa={}
		for(C,M)in enumerate(A.map.groups):
			J=0
			for D in range(len(M.parts)):
				if(C,D)in F:mapa[C,D]=_A;J+=1
				else:mapa[C,D]=C,D-J
		A._rebuild_map(G,_tr(_Bl),seleccion=[],mapa=mapa);A._sync_clouds();A.status.setText(_tr('{0} capas de nubes eliminadas · {1} texturas liberadas').format(len(F),len(B)))
	def _on_remove_clouds(A):
		if A.pck is _A or A._block_edit():return
		if A.formato!=formato.BT3:A._quitar_nubes_ttt();return
		antes=A._snap([CLOUD_TEX_ENTRY,CLOUD_ENTRY]);A.pck.set_entry(CLOUD_TEX_ENTRY,_L);A.pck.set_entry(CLOUD_ENTRY,_L);A._commit(_tr(_Bl),antes);A.textures_tab.load_special(A._special_textures());A._sync_clouds();A._mark_dirty()
	def _cargar_presets(A,fmt):A.part_tab.set_formato(fmt);A.part_tab.load_presets([A._presets_cache[p[_X]]for p in partpreset.disponibles(fmt)])
	def _particle_texture(A):
		if A.pck is _A or len(A.pck.entries)<=PART_ENTRY:return
		B=A.pck.entries[PART_ENTRY].data;bt3=A.formato==formato.BT3;C=ctex.parse(B,0)if bt3 else atex.parse(B)
		if not C:return
		return(ctex.decode if bt3 else textures.decode)(B,C[0])[0]
	def _on_spawn_selection(A,hay):
		if hay and A._sel_keys:A._set_selection([])
	def _on_spawn_edited(A,cambios):
		C=cambios;D=A._mapd_entry()
		if D is _A or A._block_edit():A._sync_particles();A._sync_clouds();return
		antes=A._snap([D.index]);E=D.data
		for(B,pos,F)in C:E=mapd.set_spawn(E,B,geometry.to_game(pos),geometry.to_game(F))
		A.pck.set_entry(D.index,E);A._sync_spawns()
		if len(C)==1:B=C[0][0];G=_tr(mapd.NOMBRES_SPAWN[B])if B<len(mapd.NOMBRES_SPAWN)else _tr('punto {0}').format(B);A._commit(_tr('mover la aparición de {0}').format(G),antes)
		else:A._commit(_tr('mover {0} puntos de aparición').format(len(C)),antes)
	def _sync_ground(B,mp):
		A=[]
		if mp is not _A:
			for(C,tris)in collision.existing_by_flag(mp).items():A+=[tuple(scene.conv(*A)for A in A)for A in tris]
		B.gl.set_ground_soup(A)
	def _sync_spawns(B):
		C=B._mapd_entry();D=[]
		for A in mapd.spawns(C.data)if C is not _A else[]:D.append({_Ad:A[_Ad],_E:A[_E],_G:geometry.to_view(A[_G]),'mira':geometry.to_view(A['mira'])})
		B.gl.set_spawns(D)
	def _sync_particles(A):
		A._sync_spawns();bt3=A.formato==formato.BT3;E=A._mapd_entry();B=mapd.particles(E.data)if E is not _A else _A
		if B is not _A:B['rayos']=not bt3 and A._entry_size(13)>0;B['agua']=not bt3 and A._entry_size(17)>0;B[_O]=mapd.height(E.data)or _D
		A.tabs.setTabVisible(TAB_PART,B is not _A);A.part_tab.load(B,A._particle_texture(),not A.secondary_active());A.gl.set_particles(B,A._particle_texture());C=A._info_salpicadura()if bt3 else _A;D=A._texturas_salpicadura(bt3);A.part_tab.load_salpicadura(C,not A.secondary_active(),D[3]if len(D)>3 else _A);A.gl.splash_info=C;A.gl.inmersion=_A
		if C and C.get(_v):F=C[_v];A.gl.inmersion={_O:C.get(_O,_D),_U:tuple(A/255. for A in F[:3])}
		A.gl.set_splash_textures(D);A._sync_geiser(bt3,D);A._sync_tormenta(bt3);A._sync_lluvia(bt3);A._sync_sfx()
	def _sync_geiser(B,bt3,imgs):
		C=imgs;D=_L
		if bt3 and B.pck is not _A and len(B.pck.entries)>ENTRADA_MEF:D=B.pck.entries[ENTRADA_MEF].data
		B._mef=mef3.parse(D)if mef3.valid(D)else _A;E,F=[],[]
		if B._mef is not _A:
			for A in B._mef.emisores:E.append({'tipo':mef3.NOMBRES[A.seccion],'orden':A.index,_AV:A.radio,_O:A.altura,_q:A.velocidad,_G:A.pos,_U:A.color});F.append({_G:scene.conv(*A.pos),_AV:A.radio,_O:A.altura,_q:A.velocidad,'tipo':A.seccion,_U:mef3.color_rgba(A)})
		B.part_tab.load_geiser(E,not B.secondary_active(),C[1]if len(C)>1 else _A);B.gl.set_geiser(F,C)
	def _sync_lluvia(A,bt3):B=_A if bt3 else A._info_lluvia();A.part_tab.load_lluvia(B,not A.secondary_active(),A._presets_cache['Lluvia'][_AJ][0]if B and B[_Q]else _A)
	def _on_lluvia_velocidad(A,valor):
		B=valor
		if A.map is _A or A._block_edit():return
		C=lluvia.partes(A.map)
		if not C:return
		antes=A._snap([A.map_entry.index]);D=lluvia.set_velocidad(A.map.data,C,B)
		if D==A.map.data:return
		A.map.data=D
		for p in C:p.anim=bma7.anim_word(B,B)
		A.pck.set_entry(A.map_entry.index,A.map.data);A.gl._anim_any=any(A.part.anim for A in A.scene.draws);A.gl.update();A._commit(_tr('velocidad de la lluvia'),antes);A.status.setText(_tr('La lluvia cae a velocidad {0}').format(B))
	def _on_remove_lluvia(A):
		if A.map is _A or A._block_edit():return
		D=lluvia.partes(A.map)
		if not D:return
		if QMessageBox.question(A,_tr('Quitar la lluvia'),_tr('Se borran los planos de lluvia del mapa.\n\n¿Continuar?'),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		claves=[(lluvia.GRUPO,p.index)for p in D]
		try:F=builder.delete(A.map,claves)
		except Exception as G:marca.error(A,_tr(_AR),str(G));return
		H=set(claves);mapa={}
		for(B,I)in enumerate(A.map.groups):
			E=0
			for C in range(len(I.parts)):
				if(B,C)in H:mapa[B,C]=_A;E+=1
				else:mapa[B,C]=B,C-E
		A._rebuild_map(F,_tr('quitar la lluvia'),seleccion=[],mapa=mapa);A.status.setText(_tr('Lluvia quitada'))
	def _sync_tormenta(A,bt3):B=A._info_tormenta()if bt3 else _A;C=A._texturas_tormenta()if B and B[_Q]else[];A.part_tab.load_tormenta(B,not A.secondary_active(),C[0]if C else _A);A.gl.set_tormenta(B,C)
	def _on_tormenta(A,rayos):
		B=rayos;C=A._info_tormenta()
		if C is _A or not C[_Q]or A._block_edit():return
		antes=A._snap([ENTRADA_TORMENTA])
		try:A.pck.set_entry(ENTRADA_TORMENTA,tormenta3.construir(bool(B)))
		except Exception as D:marca.error(A,_tr('No se pudo cambiar la tormenta'),str(D));A._sync_particles();return
		A._commit(_tr('encender los rayos')if B else _tr('apagar los rayos'),antes);A._reload_special();A._sync_particles();A.status.setText(_tr('Rayos encendidos')if B else _tr('Rayos apagados: solo cae lluvia'))
	def _add_tormenta_bt3(A):
		antes=A._snap([ENTRADA_TORMENTA])
		try:A.pck.set_entry(ENTRADA_TORMENTA,tormenta3.construir(_B))
		except Exception as B:marca.error(A,_tr(_s),str(B));return
		A._commit(_tr('añadir la tormenta'),antes);A._show_ambient();A._reload_special();A._sync_particles();A.status.setText(_tr('Tormenta añadida'))
	def _on_remove_tormenta(A):
		if A.pck is _A or A._block_edit():return
		if QMessageBox.question(A,_tr('Quitar la tormenta'),_tr(_Aw),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		antes=A._snap([ENTRADA_TORMENTA]);A.pck.set_entry(ENTRADA_TORMENTA,_L);A._commit(_tr('quitar la tormenta'),antes);A._show_ambient();A._reload_special();A._sync_particles();A.status.setText(_tr('Tormenta quitada'))
	def _on_geiser_edit(A,datos):
		B=datos
		if A._mef is _A or A._block_edit():return
		D=int(B[_Ad])
		if not 0<=D<len(A._mef.emisores):return
		C=A._mef.emisores[D];antes=A._snap([ENTRADA_MEF]);C.radio=float(B[_AV]);C.altura=float(B[_O]);C.velocidad=float(B[_q]);C.pos=tuple(float(A)for A in B[_G]);C.color=tuple(int(A)for A in B[_U]);A.pck.set_entry(ENTRADA_MEF,mef3.build(A._mef));A._commit(_tr('cambiar un géiser'),antes);A._sync_particles()
	def _on_part_capa(A,_fila):A.gl.geiser_pick=A.tabs.currentIndex()==TAB_PART and A.part_tab._pagina()==_AS;A.gl.update()
	def _on_geiser_click(B,x,y,suma):
		A=B.gl.geiser_at(x,y);C=B.part_tab.gei_seleccionados()
		if A<0:D=C if suma else[]
		elif suma:D=[B for B in C if B!=A]if A in C else C+[A]
		else:D=[A]
		B.part_tab.seleccionar_gei(sorted(D));B.gl.set_geiser_selection(sorted(D))
	def _start_geiser_transform(A):
		B=A.part_tab.gei_seleccionados()
		if A._mef is _A or not B or A._block_edit():return
		base={B:np.asarray(A.gl._geiser[B][_G],dtype=np.float64)for B in B if B<len(A.gl._geiser)}
		if not base:return
		C=np.asarray(list(base.values()));D=(C.min(axis=0)+C.max(axis=0))*.5;A._gei_geo={_N:base,_A4:tuple(float(A)for A in D),_K:_A};A.gl.transform_pivot=A._gei_geo[_A4];A.gl.setFocus()
		if not A.gl.start_transform(_J):A._gei_geo=_A
	def _on_geiser_transform(A,mode,value):
		B=A._gei_geo;C=geometry.matrix(mode,value,B[_A4]);B[_K]=C
		for(D,base)in B[_N].items():A.gl._geiser[D][_G]=tuple(geometry.apply_view(base[_A,:],C)[0])
		A.gl.update();E=_A0[A.gl.taxis]if A.gl.taxis is not _A else _tr(_A1);A.status.setText(_tr(_Bj).format(_tr(_A2),E,len(B[_N])))
	def _end_geiser_transform(A,aplicado):
		B,A._gei_geo=A._gei_geo,_A
		if B is _A:return
		if not aplicado or B[_K]is _A:
			for(C,base)in B[_N].items():A.gl._geiser[C][_G]=tuple(base)
			A.gl.update();A.status.setText(_tr(_AX));return
		antes=A._snap([ENTRADA_MEF])
		for C in B[_N]:
			if C<len(A._mef.emisores):A._mef.emisores[C].pos=tuple(float(A)for A in geometry.to_game(A.gl._geiser[C][_G]))
		A.pck.set_entry(ENTRADA_MEF,mef3.build(A._mef));A._commit(_tr('mover {0} emisores').format(len(B[_N])),antes);A._sync_particles()
	def _on_geiser_add(A,seccion):
		if A._mef is _A or A._block_edit():return
		antes=A._snap([ENTRADA_MEF]);C=A.scene.center if A.scene is not _A else(_D,_D,_D);B=list(A._mef.emisores);B.append(mef3.plantilla(int(seccion),tuple(geometry.to_game(C))));A.pck.set_entry(ENTRADA_MEF,mef3.reconstruir(B));A._commit(_tr('añadir un emisor'),antes);A._sync_particles()
	def _on_geiser_del(A,indice):
		if A._mef is _A or A._block_edit():return
		B=int(indice)
		if not 0<=B<len(A._mef.emisores)or len(A._mef.emisores)<2:return
		antes=A._snap([ENTRADA_MEF]);C=[C for(A,C)in enumerate(A._mef.emisores)if A!=B];A.pck.set_entry(ENTRADA_MEF,mef3.reconstruir(C));A._commit(_tr('quitar un emisor'),antes);A._sync_particles()
	def _on_remove_geiser(A):
		if A._mef is _A or A._block_edit():return
		if QMessageBox.question(A,_tr('Quitar los géiseres'),_tr(_Aw),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		antes=A._snap([ENTRADA_MEF,ENTRADA_EFECTO]);A.pck.set_entry(ENTRADA_MEF,mef3.vacio());A.pck.set_entry(ENTRADA_EFECTO,_L);A._commit(_tr('quitar los géiseres'),antes);A._reload_special();A._sync_particles();A.status.setText(_tr('Géiseres quitados'))
	def _add_geiser_bt3(A):
		B=A._mapd_entry();C=partpreset.ranuras_geiser()
		if C is _A:marca.error(A,_tr(_s),_tr(_Ae));return
		antes=A._snap([ENTRADA_MEF,ENTRADA_EFECTO,B.index])
		try:A.pck.set_entry(ENTRADA_EFECTO,ctex.banco([ctex.nueva(A,B,partpreset.COLORES_BT3,C.resize((A,B)))for(C,A,B)in C],acumular=_C,base=ctex.BASE_EFECTO));D=A.scene.center if A.scene is not _A else(0,0,0);radio=float(A.scene.radius)if A.scene is not _A else 5e2;pos=geometry.to_game(D);A.pck.set_entry(ENTRADA_MEF,mef3.nuevo([(0,pos,radio*.06,radio*.5,.1,(100,20,30),(255,180,134,120))]));A.pck.set_entry(B.index,mapd.set_ambient_bit(B.data,mapd.SPLASH_BIT,_C))
		except Exception as E:marca.error(A,_tr(_s),str(E));return
		A._commit(_tr('añadir los géiseres'),antes);A._reload_special();A._sync_particles();A._sync_agua();A.status.setText(_tr('Géiseres añadidos'))
	def _texturas_salpicadura(A,bt3):
		if not bt3:C=A._particle_texture();return[C]if C is not _A else[]
		B=A.pck.entries[ENTRADA_EFECTO].data if A.pck is not _A and len(A.pck.entries)>ENTRADA_EFECTO else _L
		if not B:return[]
		return[ctex.decode(B,A,sangrar=_C)[0]for A in ctex.parse(B,0)]
	def _sync_sfx(A):
		C=A._mapd_entry();B=mapd.ambient_sound(C.data,A.formato==formato.BT3)if C is not _A else _A
		if B is not _A and not B[_Q]:A._sfx_apagado=B[_Ad]
		A.tabs.setTabVisible(TAB_SFX,_B);A.sfx_tab.load(B,not A.secondary_active());A.sfx_tab.load_sfx(A.sfx,A._sfx_nombre(),A._sfx_sucio);A._sfx_vista()
	def _sfx_nivel(B):A=B.sfx_tab.info;return A[_AY]if A and A[_Q]else'alto'
	def _sfx_vista(A,_on=_A):
		C=A.tabs.currentIndex()==TAB_SFX and A.sfx_tab.vista_activa()and A.sfx is not _A
		if not C:A.audio.parar();return
		B=A.sfx.ambiente()
		try:A.audio.bucle(B[_W],B[_t],'amb',A._sfx_nivel())
		except Exception as D:A.audio.parar();A.status.setText(_tr('No se pudo escuchar el ambiente: {0}').format(D))
	def _dest_play(A,reproduciendo):
		if reproduciendo and A._dest_t>=_D:A._dest_sonido(_B)
	def _dest_sonido(A,reproduciendo):
		if A.sfx is _A or not reproduciendo:return
		B=A.sfx.audios[sfxpak.ROMPER]
		try:A.audio.una_vez(B[_W],B[_t],'romper',GOLPE)
		except Exception as C:A.status.setText(_tr('No se pudo reproducir el sonido: {0}').format(C))
	def _dest_reloj(A,t):
		B=A._dest_t<_D<=t;A._dest_t=t
		if B:A._dest_sonido(A.destruct_tab.clock.playing)
	def _sfx_nombre(A):return os.path.basename(A.sfx.path)if A.sfx is not _A else''
	def _sfx_modulo(A):return sfx3 if A.formato==formato.BT3 else sfxpak
	def _sfx_filtro(A):return _tr('SFX (*.PCK2 *.pck2);;Todos (*)')if A.formato==formato.BT3 else _tr('SFX (*.PCK1 *.pck1 *.pak *.PAK);;Todos (*)')
	def _port_destino(A):return formato.TTT if A.formato==formato.BT3 else formato.BT3
	def _port_abrir_receptor(A,ruta=''):
		D='receptor';B=ruta;destino=A._port_destino();C=destino==formato.BT3
		if not B:
			B,G=QFileDialog.getOpenFileName(A,_tr('Abrir mapa receptor de BT3')if C else _tr('Abrir mapa receptor de TTT'),rutas.inicial(D),_Ax if C else _Ay)
			if not B:return
		rutas.recordar(D,B)
		try:fmt,E,H,mapa=formato.abrir(B)
		except Exception as F:marca.error(A,_tr('No se pudo abrir el receptor'),str(F));return
		if fmt!=destino:marca.error(A,_tr('El receptor debe ser un mapa de BT3')if C else _tr('El receptor debe ser un mapa de TTT'),B);return
		A.receptor={'ruta':B,'pck':E,'mapa':mapa,_E:os.path.basename(B)};A.port_tab.set_receptor(A.receptor[_E]);A.status.setText(_tr('Receptor cargado: {0}').format(A.receptor[_E]));A._port_estimar(A.port_tab.ajustes())
	def _port_cerrar_receptor(A):A.receptor=_A;A.port_tab.set_receptor('');A.port_tab.set_presupuesto(_A)
	def _port_listo(A):return A.receptor is not _A and A.map is not _A and A.formato in(formato.BT3,formato.TTT)
	def _port_resaltar(A,indices):
		if A.map is _A or A.tabs.currentIndex()!=TAB_PORT:return
		B=set(indices or());claves=[D for A in getattr(A,_Z,_A)or()if A.index in B for C in A.states for D in C.keys];A._set_selection([B for B in claves if B in A.scene.by_part])
	def _port_estimar(A,ajustes=_A):
		if not A._port_listo():A.port_tab.set_presupuesto(_A);return
		A._port_ultimo=_A
	def _port_paso(A,texto,n):B=texto;A.port_tab.set_progreso(n,B);A.status.setText(f"{n} %  {B}");QApplication.processEvents()
	def _port_ejecutar(A,ajustes):
		I='caras_estaticas';H='camaras'
		if not A._port_listo():marca.error(A,_tr(_Bm),'');return
		D=A._port_destino()==formato.BT3;destino,R=QFileDialog.getSaveFileName(A,_tr('Guardar mapa porteado'),rutas.inicial(_AH,A.receptor[_E]),_Ax if D else _Ay)
		if not destino:return
		rutas.recordar(_AH,destino);J=open(A.receptor['ruta'],'rb').read();K=Pck2 if D else Pck1;C=K.from_bytes(J,A.receptor[_E]);A.port_tab.set_progreso(0,_tr('preparando'));base=bma3.parse(C.find_map().data)if D else bma7.parse(C.find_map().data);L=porte.ejecutar_inverso if D else porte.ejecutar
		try:extra={'pck_destino':C};M,G,B=L(A.map,A.pck,base,C.entries[1].data,ajustes,A._port_paso,**extra)
		except Exception as N:A.port_tab.set_progreso(_A);marca.error(A,_tr('No se pudo portear el mapa'),str(N));return
		if G is not _A:C.set_entry(1,G)
		for(O,P)in(B.get('entradas')or{}).items():C.set_entry(int(O),P)
		C.set_entry(C.find_map().index,M);A._port_paso(_tr('guardando el archivo'),99);crudo=C.rebuild(firma=FIRMA_PCK1)
		with open(destino,'wb')as Q:Q.write(crudo)
		A.port_tab.set_progreso(_A);F=1e2*len(crudo)/float(formato.LIMITE[formato.BT3 if D else formato.TTT]);E=_tr('{0} partes, {1} texturas, {2} caras de colisión, {3} capas de agua, {4} objetos. {5:,} bytes.').format(B[_A5],B[_AZ],B['caras'],B['capas_agua'],B.get(_At,0),len(crudo))
		if B.get(_Z):E+=' '+_tr('{0} destructibles con {1} caras propias.').format(B[_Z],B.get('caras_destruct',0))
		if B.get(H):E+=' '+_tr('{0} cámaras.').format(B[H])
		if B.get(I):E+=' '+_tr('{0} caras de los objetos que no se destruyen.').format(B[I])
		A.port_tab.set_presupuesto({'porcentaje':F,'texto':E})
		if F>1e2:marca.aviso(A,_tr('El mapa porteado supera el límite'),_tr('{0:.1f} % del tope: baja texturas o colisión.').format(F))
		else:A.status.setText(_tr('Mapa porteado en {0}').format(destino));marca.info(A,_tr('Mapa porteado'),_tr('Guardado en {0}\n\n{1}\n\nOcupa el {2:.1f} % del tope del juego.').format(destino,E,F))
	CARPETA_LOTE='Mapas porteados'
	def _port_lote(A,ajustes):
		M='\n';E=ajustes
		if not A._port_listo():marca.error(A,_tr(_Bm),'');return
		C=A._port_destino()==formato.BT3;origen=formato.TTT if C else formato.BT3;H,e=QFileDialog.getOpenFileNames(A,_tr('Elegir los mapas a portear'),rutas.inicial(_AH),_Ay if C else _Ax)
		if not H:return
		I=QFileDialog.getExistingDirectory(A,_tr('Elegir dónde guardar el lote'),rutas.inicial(_AH))
		if not I:return
		rutas.recordar(_AH,I);J=os.path.join(I,A.CARPETA_LOTE)
		try:os.makedirs(J,exist_ok=_B)
		except Exception as K:marca.error(A,_tr('No se pudo crear la carpeta'),str(K));return
		E=dict(E or{});E['destructibles_elegidos']=_A;ext='.PCK2'if C else'.PCK1';R=open(A.receptor['ruta'],'rb').read();S=Pck2 if C else Pck1;T=porte.ejecutar_inverso if C else porte.ejecutar;F,L=[],[];D=len(H)
		for(N,O)in enumerate(H):
			G=os.path.splitext(os.path.basename(O))[0];U=1e2*N/D
			def V(_txt,pct,_b=U,_n=G,_i=N+1):A._port_paso(_tr('Mapa {0} de {1}: {2}').format(_i,D,_n),int(_b+pct/float(D)))
			try:
				fmt,W,f,X=formato.abrir(O)
				if fmt!=origen:raise ValueError(_tr('no es un mapa del juego de origen'))
				B=S.from_bytes(R,A.receptor[_E]);base=bma3.parse(B.find_map().data)if C else bma7.parse(B.find_map().data);Y,P,Z=T(X,W,base,B.entries[1].data,E,V,pck_destino=B)
				if P is not _A:B.set_entry(1,P)
				for(a,b)in(Z.get('entradas')or{}).items():B.set_entry(int(a),b)
				B.set_entry(B.find_map().index,Y);crudo=B.rebuild(firma=FIRMA_PCK1)
				with open(os.path.join(J,G+ext),'wb')as c:c.write(crudo)
				d=1e2*len(crudo)/float(formato.LIMITE[formato.BT3 if C else formato.TTT]);F.append(_tr('{0}: {1:,} bytes, {2:.0f} % del tope').format(G,len(crudo),d))
			except Exception as K:L.append(f"{G}: {K}")
		A.port_tab.set_progreso(_A);Q=M.join(F)
		if L:Q+='\n\n'+_tr('No se pudieron portear:')+M+M.join(L)
		A.status.setText(_tr('Lote terminado: {0} de {1}').format(len(F),D));marca.info(A,_tr('Lote terminado'),_tr('{0} de {1} mapas en {2}\n\n{3}').format(len(F),D,J,Q))
	def _sfx_abrir(A,ruta=''):
		B=ruta
		if not B:
			B,D=QFileDialog.getOpenFileName(A,_tr('Abrir SFX del mapa'),rutas.inicial('sfx'),A._sfx_filtro())
			if not B:return
		rutas.recordar('sfx',B)
		try:A.sfx=A._sfx_modulo().SfxPak.load(B)
		except Exception as C:A.sfx=_A;marca.error(A,_tr('No se pudo abrir el SFX'),str(C));A._sync_sfx();return
		A._sfx_sucio=_C;A._sync_sfx();A.status.setText(_tr('{0} · {1} audios').format(os.path.basename(B),len(A.sfx.audios)))
	def _sfx_cerrar(A):
		if A.sfx is not _A and A._sfx_sucio and QMessageBox.question(A,_tr('Cerrar el SFX'),_tr('Hay cambios sin guardar en el SFX.\n\n¿Cerrarlo igualmente?'),QMessageBox.Yes|QMessageBox.No,QMessageBox.No)!=QMessageBox.Yes:return
		A.sfx=_A;A._sfx_sucio=_C;A._sync_sfx();A.status.setText(_tr('SFX cerrado'))
	def _sfx_guardar(A,como=_C):
		if A.sfx is _A:return
		destino=A.sfx.path
		if como or not destino:
			destino,D=QFileDialog.getSaveFileName(A,_tr('Guardar el SFX'),rutas.inicial('sfx',A._sfx_nombre()),A._sfx_filtro())
			if not destino:return
			rutas.recordar('sfx',destino)
		try:B=A.sfx.save(destino)
		except Exception as C:marca.error(A,_tr(_A8),str(C));return
		A._sfx_sucio=_C;A._sync_sfx();A.status.setText(_tr('SFX guardado · {0:,} bytes').format(B))
	def _sfx_audio(A,indice):
		B=indice
		if A.sfx is _A or not 0<=B<len(A.sfx.audios):return
		return A.sfx.audios[B]
	def _sfx_reproducir(B,indice):
		C=indice;A=B._sfx_audio(C)
		if A is _A:return
		if not A[_W]:B.status.setText(_tr('{0} está vacío').format(A[_E]));return
		try:destino=os.path.join(tempfile.gettempdir(),f"bma7_sfx_{C+1}.wav");vagtool.a_wav(A[_W],A[_t],destino,f"{C+1}");B.audio.una_vez(A[_W],A[_t],f"{C+1}")
		except Exception as D:marca.error(B,_tr('No se pudo reproducir'),str(D));return
		B.status.setText(_tr('Reproduciendo {0}').format(A[_E]))
	def _sfx_exportar(B,indice):
		C=indice;A=B._sfx_audio(C)
		if A is _A:return
		base=f"{C+1}-{A[_E].lower().replace(" ","_")}.wav";destino,F=QFileDialog.getSaveFileName(B,'Exportar el audio',rutas.inicial(_Af,base),_tr('WAV (*.wav);;VAG (*.vag)'))
		if not destino:return
		rutas.recordar(_Af,destino)
		try:
			if destino.lower().endswith('.vag'):
				with open(destino,'wb')as D:D.write(vagtool.envolver(A[_W],A[_t],f"{C+1}"))
			else:vagtool.a_wav(A[_W],A[_t],destino,f"{C+1}")
		except Exception as E:marca.error(B,_tr(_AP),str(E));return
		B.status.setText(_tr('{0} exportado').format(A[_E]))
	def _sfx_reemplazar(A,indice,ruta=''):
		D=indice;B=ruta;C=A._sfx_audio(D)
		if C is _A:return
		if not B:
			B,G=QFileDialog.getOpenFileName(A,f"Reemplazar {C[_E]}",rutas.inicial(_Af),_tr('Audio (*.wav *.vag);;Todos (*)'))
			if not B:return
			rutas.recordar(_Af,B)
		try:E,frecuencia=vagtool.importar(B,como_ambiente=D==sfxpak.AMBIENTE,frecuencia=C[_t]or _A);A.sfx.set_audio(D,E,frecuencia)
		except Exception as F:marca.error(A,_tr(_j),str(F));return
		A._sfx_sucio=_B;A._sync_sfx();A.status.setText(_tr('{0} reemplazado · {1:,} bytes').format(C[_E],len(E)))
	def _on_sfx(A,datos):
		B=datos;C=A._mapd_entry()
		if C is _A or A._block_edit():A._sync_sfx();return
		D=mapd.set_ambient_sound(C.data,B[_Q],B[_AY],A._sfx_apagado,A.formato==formato.BT3)
		if D==C.data:return
		A._write_mapd(D,'sonido ambiental');A._sync_sfx();A.status.setText(_tr('Sonido ambiental activado')if B[_Q]else _tr('Sonido ambiental desactivado'))
	def _on_add_particles(A,nombre,variante=0):
		M='bit';E=variante;B=nombre;F=A._mapd_entry()
		if F is _A or A._block_edit():return
		if A.formato==formato.BT3 and B=='Salpicadura':A._add_salpicadura_bt3(E);return
		if A.formato==formato.BT3 and B=='Géiseres':A._add_geiser_bt3();return
		if A.formato==formato.BT3 and B=='Tormenta':A._add_tormenta_bt3();return
		if A.formato==formato.TTT and B=='Lluvia':A._on_rain();return
		p=partpreset.preset(B);G=partpreset.imagen(B,E)
		if p is _A or G is _A:return
		bt3=A.formato==formato.BT3;I,J=G.size;K=partpreset.COLORES_BT3 if bt3 else partpreset.colores(B,E);H=partpreset.valores(B,E,A.formato);D=_A if bt3 else partpreset.sistema(B);L=[]if bt3 else partpreset.entradas_sistema();antes=A._snap([F.index,PART_ENTRY]+L)
		try:
			if bt3:A.pck.set_entry(PART_ENTRY,ctex.banco([ctex.nueva(I,J,K,G)]))
			else:A.pck.set_entry(PART_ENTRY,atex.build(I,J,K,G,0))
			C=mapd.set_particles(F.data,H[_A3],H['size'],_B,H[_Az])
			for N in L:A.pck.set_entry(N,_L)
			if not bt3:C=mapd.set_ambient_bit(C,mapd.SPLASH_BIT,_C)
			if D:
				A.pck.set_entry(D['entrada'],atex.blank(*D['medida'],16,0,D.get(_AU,0)))
				if _O in D:C=mapd.set_height(C,D[_O])
				if M in D:C=mapd.set_ambient_bit(C,mapd.SPLASH_VETO,_C);C=mapd.set_ambient_bit(C,D[M],_B)
			A.pck.set_entry(F.index,C)
		except Exception as O:marca.error(A,_tr(_s),str(O));return
		A._commit(_tr('añadir partículas de {0}').format(B.lower()),antes);A._show_ambient();A._reload_special();A._sync_particles();A._sync_clouds();A._sync_barrier();aviso=_tr(' · la barrera del mapa deja de verse en el juego')if A._rayos_activos()else'';A.status.setText(_tr('Partículas de {0} añadidas{1}').format(_tr(B),aviso))
	def _add_salpicadura_bt3(A,variante):
		B=A._mapd_entry();D=partpreset.ranuras_salpicadura(variante)
		if D is _A:marca.error(A,_tr(_s),_tr(_Ae));return
		antes=A._snap([B.index,ENTRADA_EFECTO])
		try:
			E=ctex.banco([ctex.nueva(A,B,partpreset.COLORES_EFECTO,C.resize((A,B)))for(C,A,B)in D],acumular=_C,base=ctex.BASE_EFECTO);A.pck.set_entry(ENTRADA_EFECTO,E);C=mapd.set_ambient_bit(B.data,mapd.SPLASH_BIT,_B)
			if not mapd.height(B.data):C=mapd.set_height(C,A._altura_agua_sugerida())
			A.pck.set_entry(B.index,C)
		except Exception as F:marca.error(A,_tr(_s),str(F));return
		A._commit(_tr('añadir la salpicadura'),antes);A._agua_clave=_A;A._show_ambient();A._reload_special();A._sync_particles();A._sync_agua();A.status.setText(_tr('Salpicadura añadida'))
	def _altura_agua_sugerida(A):return ALTURA_AGUA_DEFECTO
	def _on_remove_salpicadura(A):
		B=A._mapd_entry()
		if B is _A or A._block_edit():return
		if QMessageBox.question(A,_tr('Quitar la salpicadura'),_tr(_Aw),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		antes=A._snap([B.index,ENTRADA_EFECTO]);A.pck.set_entry(ENTRADA_EFECTO,_L);A.pck.set_entry(B.index,mapd.set_ambient_bit(B.data,mapd.SPLASH_BIT,_C));A._commit(_tr('quitar la salpicadura'),antes);A._agua_clave=_A;A._show_ambient();A._reload_special();A._sync_particles();A._sync_agua();A.status.setText(_tr('Salpicadura quitada'))
	def _on_remove_particles(A):
		B=A._mapd_entry()
		if B is _A or A._block_edit():return
		if QMessageBox.question(A,_tr('Quitar partículas'),_tr('Se apaga el efecto y se borra su textura del mapa.\n\n¿Continuar?'),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		bt3=A.formato==formato.BT3;C=mapd.particles(B.data);E=[]if bt3 else partpreset.entradas_sistema();antes=A._snap([B.index,PART_ENTRY]+E);A.pck.set_entry(PART_ENTRY,_L)
		for F in E:A.pck.set_entry(F,_L)
		D=mapd.set_particles(B.data,C[_A3],C['size'],_C,C[_Az])
		if not bt3:D=mapd.set_ambient_bit(D,mapd.SPLASH_BIT,_C)
		A.pck.set_entry(B.index,D);A._commit(_tr('quitar las partículas'),antes);A._show_ambient();A._reload_special();A._sync_particles();A._sync_clouds();A._sync_barrier();A.status.setText(_tr('Partículas quitadas'))
	def _entry_size(A,indice):
		B=indice
		if A.pck is _A or B>=len(A.pck.entries):return 0
		return A.pck.entries[B].size
	def _on_particles(A,info):
		B=info;D=A._mapd_entry()
		if D is _A or A._block_edit():return
		C=mapd.set_particles(D.data,B[_A3],B['size'],B[_Q],B[_Az])
		if _O in B:C=mapd.set_height(C,B[_O])
		if C==D.data:return
		A._write_mapd(C,'partículas de ambiente');A._show_ambient();A._sync_particles();A._sync_clouds();A.status.setText(_tr('Partículas de ambiente actualizadas'))
	def _write_mapd(A,nuevo,label='editar el ambiente'):
		B=A._mapd_entry()
		if B is _A:return
		antes=A._snap([B.index]);A.pck.set_entry(B.index,nuevo);A._commit(label,antes)
	def _sync_mapd_ui(A):C=A._mapd_entry();B=C.data if C is not _A else _A;bt3=A.formato==formato.BT3;A.props.show_destruction(mapd.destruction(B)if bt3 and B is not _A else _A,mapd.DESTINOS_BT3 if bt3 and B is not _A else());A.props.show_light(mapd.light_angles(B)if B is not _A else _A);A._sync_sun()
	def _sync_sun(A):B=A._mapd_entry();A.gl.set_sun(mapd.sun_view_dir(B.data)if B is not _A else _A)
	def _on_destruction(A,valor):
		B=valor;C=A._mapd_entry()
		if C is _A or A._block_edit():A._sync_mapd_ui();return
		D=mapd.set_destruction(C.data,B)
		if D==C.data:return
		A._write_mapd(D,_tr('cambiar la destrucción del mapa'));E=dict(mapd.DESTINOS_BT3).get(B);A.status.setText(_tr('Al destruirse: {0}').format(_tr(E)if E else B))
	def _on_light(A,giro,altura):
		B=A._mapd_entry()
		if B is _A or A._block_edit():A._sync_mapd_ui();return
		try:C=mapd.set_light_angles(B.data,giro,altura)
		except ValueError:return
		if C==B.data:return
		A._write_mapd(C,_tr('mover la luz del mapa'));A._sync_sun();A.status.setText(_tr('Luz del mapa actualizada'))
	def _sync_opacidad(A):
		B,D=A.doc_scene(),A.doc_map();E=B is not _A and D is not _A and A.formato!=formato.BT3 and bool(A._sel_keys)
		if not E:A.props.show_opacidad(_A,_C);return
		C=vpaint.vertices_de(B,A._sel_keys);A.props.show_opacidad(vpaint.alfa_en(B,C),bool(len(C)))
	def _on_opacidad(A,keys,alfa):
		if A.map is _A or A.scene is _A or A._block_edit():return
		if A.formato==formato.BT3:return
		claves=[A for A in keys or A._sel_keys];B=vpaint.vertices_de(A.scene,claves)
		if not len(B):return
		antes=A._snap([A.map_entry.index]);C=vpaint.opacidad(A.scene,B,alfa);A.map.data=A._codec().set_vertex_colors(A.map.data,C);A.pck.set_entry(A.map_entry.index,A.map.data);scene.refrescar_alpha(A.scene,[A.scene.by_part[B]for B in claves if B in A.scene.by_part]);A.gl.refresh_colors();A._commit(_tr('opacidad de las partes'),antes);A._sync_opacidad();A.status.setText(_tr('Opacidad aplicada a {0} vértices').format(len(B)))
	def _on_tint(A,slot,word,rgba):
		B=A._mapd_entry()
		if B is not _A:A._write_mapd(mapd.set_color(B.data,slot,rgba,word),'color de polvo');A._show_ambient();A.status.setText(_tr('Color de polvo actualizado'))
	def _on_limits(A,values):
		B=values
		if A.map is _A or len(A.map.limits)<3 or A._block_edit():return
		antes=A._snap([A.map_entry.index])
		try:A.map.data=A._codec().set_limits(A.map.data,B)
		except Exception as C:A.status.setText(str(C));return
		A.map.limits=list(B);A.pck.set_entry(A.map_entry.index,A.map.data);scene.rebuild_limits(A.scene,A.map);A.gl.reload_lines();A._sync_barrier();A._commit(_tr('cambiar los límites'),antes)
	def _cargar_colision_del_mapa(B,mp,colisor=_A):
		C=dict((colisor or B._colisor()).SURFACES)
		for(A,tris)in sorted(collision.existing_by_flag(mp).items()):etiqueta=C.get(A,_tr('tipo {0}').format(f"{A:#04x}"));B.coll_tab.add_mesh(_tr('Colisión del mapa · {0}').format(_tr(etiqueta).lower()),[tuple(scene.conv(*A)for A in A)for A in tris],surface=A,numbered=_C,user=_C)
	def _colision_conservada(J,superficies):
		E=superficies
		if not E:return[],[],[],[]
		K,L,M,F=collision.existing_mesh(J.map);A=[A for(A,B)in enumerate(F)if B&255 in E]
		if not A:return[],[],[],[]
		G={};C,H=[],[]
		for N in A:
			I=[]
			for D in L[N]:
				B=G.get(D)
				if B is _A:B=len(C);G[D]=B;C.append(K[D])
				I.append(B)
			H.append(tuple(I))
		return C,H,[M[A]for A in A],[F[A]for A in A]
	def _sin_apoyo(H,verts,faces,planes,flags,marca):
		B=planes;A=faces;E=H._malla_referencia()
		if E is _A:return A,B,flags,0
		I,J=E;C=[A for(A,B)in enumerate(marca)if B];F=[A[B]for B in C];K,N,O,L=collision.apoyadas(verts,F,[B[A]for A in C],_A,I,J);M={id(A)for A in K};G={A for(A,B)in zip(C,F)if id(B)not in M}
		if not G:return A,B,flags,0
		D=[A for A in range(len(A))if A not in G];return[A[B]for B in D],[B[A]for A in D],[flags[A]for A in D],L
	def _malla_referencia(A):
		clave=id(A.map)
		if getattr(A,'_ref_clave',_A)==clave:return A._ref_malla
		B=[p for A in A.map.groups for p in A.parts]
		if not B:A._ref_clave,A._ref_malla=clave,_A;return
		tris=collision.triangles_from_parts(B);A._ref_malla=collision.weld(tris,collision.tolerancia(tris));A._ref_clave=clave;return A._ref_malla
	def _nota_reduccion(B,error,tope,auto):
		A=error
		if A<=_D:return''
		if auto:return _tr('\nReducida automáticamente a {0} caras para que quepa en el mapa, con un desvío de hasta {1:.0f} unidades.').format(tope,A)
		return _tr('\nReducida al tope de caras, con un desvío de hasta {0:.0f} unidades.').format(A)
	def _nota_sueltas(B,sueltas):
		A=sueltas
		if not A:return''
		return _tr('\nSe descartan {0} caras que quedaban colgando sobre el vacío.').format(A)
	def _nota_conservada(B,conservadas,nuevas):
		A=conservadas
		if not A:return''
		return _tr('\nSe conservan {0} caras del mapa sin tocar y se añaden {1}.').format(A,nuevas)
	def _tope_automatico(A):
		limite=formato.LIMITE.get(A.formato,0);base=getattr(A,_BO,0)
		if not limite or not base or base>=limite:return 0
		return max(200,int((limite-base)/BYTES_POR_CARA))
	def _on_bake(A,slope,detail,flat,height,compensar,paredes,todo=_C,tope=0):
		n='faces';R=flat;Q=detail;L=height
		if A.map is _A:return
		auto=not tope
		if auto:tope=A._tope_automatico()
		c,S,d,T=A.coll_tab.grupos_horneado(todo)
		if not c and not S and not d and not T:marca.aviso(A,_tr(_BT),_tr(_BU));return
		C,B,F,flags=[],[],[],[];U,e=[],[];V=[];M=[]
		for(f,g)in((c,Q),(S,Q),(d,_D)):
			for(W,o)in f.items():
				tris=[tuple(_to_game(A)for A in A)for A in o];X=collision.tolerancia(tris);I,G=collision.weld(tris,X);G,H=collision.filter_faces(I,G,_A,min_area=max(1e-06,X*X*.5),orient=_C);p=len(U);U.extend(I);e.extend(tuple(A+p for A in A)for A in G)
				if g:G,H=collision.simplify(I,G,H,g,orient=_C)
				M.append([W,I,G,H,f is S])
		Y=_D;h=sum(len(A[2])for A in M)
		if tope and h>tope:
			QApplication.setOverrideCursor(Qt.WaitCursor)
			for D in M:
				objetivo=max(4,int(round(tope*len(D[2])/h)))
				if len(D[2])<=objetivo:continue
				D[1],D[2],q=collision.decimar(D[1],D[2],objetivo=objetivo);D[3]=[collision.plane_of(D[1],A)for A in D[2]];D[2]=[A for(A,B)in zip(D[2],D[3])if B is not _A];D[3]=[A for A in D[3]if A is not _A];Y=max(Y,q)
			QApplication.restoreOverrideCursor()
		for(W,I,G,H,r)in M:Z=len(C);C.extend(I);B.extend(tuple(A+Z for A in A)for A in G);F.extend(H);flags.extend(collision.flag_for(W,A,paredes)for A in H);V.extend([r]*len(H))
		i=0
		if any(V):B,F,flags,i=A._sin_apoyo(C,B,F,flags,V)
		if not B and not T:marca.aviso(A,_tr(_AW),_tr(_BV));return
		N=_A
		if R:C,N=collision.flatten(C,B)
		if L:C=collision.offset(C,L);N=N+L if N is not _A else _A
		J=O=_D
		if not R:
			J=collision.sag(C,B,U,e,limit=max(2.,Q*1.5))
			if compensar and J>.5:O=J;C=collision.offset(C,-J)
		if R or L or O:F=[collision.plane_of(C,A)for A in B];B=[A for(A,B)in zip(B,F)if B is not _A];flags=[A for(A,B)in zip(flags,F)if B is not _A];F=[A for A in F if A is not _A]
		P=len(B);j,a,s,t=A._colision_conservada(T)
		if a:Z=len(j);C=list(j)+list(C);B=list(a)+[tuple(A+Z for A in A)for A in B];F=list(s)+list(F);flags=list(t)+list(flags)
		K=A._colisor();E=K.grid_from_map(A.map)or K.build_grid(C,B);u=collision.mesh_reach(C,B);b=_A;v=not(A.formato==formato.BT3 and E and E[0].get('existing'))
		if v and u>collision.grid_reach(E):
			lado=int(round(len(E)**.5));lado=lado if lado*lado==len(E)else K.GRID;P,b=K.scaled_grid(C,B,lado)
			if P is not _A:E=P
		E,k=collision.assign(E,C,B);l=sum(1 for A in E if A[n]);m=sum(len(A[n])for A in E)
		if not m:marca.aviso(A,_tr('Fuera de la rejilla'),_tr('Las piezas quedan fuera de la rejilla del mapa (±{0:.0f} unidades).').format(collision.grid_reach(E)));return
		aviso=''
		if b is not _A:aviso=f"\nLas piezas llegan más lejos que el suelo original: las celdas de colisión pasan de {collision.STEP:.0f} a {b*2:.0f} unidades para cubrir ±{collision.grid_reach(E):.0f}."
		elif k:aviso=f"\nAviso: {k} caras quedan fuera del suelo de colisión del mapa y puede que el juego no las detecte."
		extra='.'
		if O:extra=f", subida {O:.0f} u para compensar la simplificación."
		elif J>.5:extra=f".\nLa simplificación la hunde hasta {J:.0f} u en las zonas curvas; baja el ángulo o marca Compensar si te molesta."
		w=', '.join(f"{sum(1 for B in flags if B&255==A)} en {B.lower()}"for(A,B)in K.SURFACES if any(B&255==A for B in flags))
		if QMessageBox.question(A,_tr('Aplicar colisión'),_tr('Se escribirá un suelo de {0} caras{1}{2}\nSuperficies: {3}.\nRepartidas en {4} celdas, {5} referencias.\n\nReemplaza la colisión actual del mapa. ¿Continuar?').format(len(B),extra,aviso+A._nota_conservada(len(a),P)+A._nota_sueltas(i)+A._nota_reduccion(Y,tope,auto),w,l,m),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		antes=A._snap([A.map_entry.index])
		if A.formato==formato.BT3:A.map.data=colision3.write(A.map,E,C,B,F,flags)
		else:A.map.data=collision.write(A.map.data,E,C,B,F,flags)
		if A.coll_tab.edit_mode:A.coll_tab.edit_mode=_C;A.coll_tab._sync_mode()
		A.gl.edit_mode=_C;A._reload_collision();A._refresh_brushes();A._commit(_tr('aplicar colisión de {0} caras').format(len(B)),antes);A.status.setText(_tr('Colisión aplicada: {0} caras en {1} celdas').format(len(B),l))
	def _on_dest_picked(A,key):
		if A.tabs.currentIndex()!=TAB_DEST or key is _A:return
		for(C,B)in enumerate(getattr(A,_Z,[])):
			if key in B.keys:A.destruct_tab.list.setCurrentRow(C);A._sync_destruct();A.status.setText(_tr('Destructible {0} seleccionado').format(B.index));return
		A.status.setText(_tr('Esa parte no pertenece a ningún destructible'))
	def _on_picked(A,key,additive=_C):
		B=additive
		if A.tabs.currentIndex()in SOLO_VISTA:return
		if key is not _A:A.gl.clear_spawn_selection()
		if key is _A:
			if B:return
			A._set_selection([]);return
		if B:
			claves=list(A._sel_keys)
			if key in claves:claves.remove(key)
			else:claves.append(key)
		else:claves=[key]
		A._set_selection(claves)
	def _update_clip_center(A):
		B=[A.scene.by_part[B].center for B in A._sel_keys if A.scene and B in A.scene.by_part]
		if not B:A.coll_tab.clip_center=_A;return
		C=np.asarray(B,dtype=np.float64);A.coll_tab.clip_center=[float(C[:,0].mean()),float(C[:,1].mean()),_D]
	def _on_fly(A,on):A.chk_fly.blockSignals(_B);A.chk_fly.setChecked(bool(on));A.chk_fly.blockSignals(_C)
	def _sobre_vista(A):
		if not A.gl.isVisible():return _C
		return A.gl.rect().contains(A.gl.mapFromGlobal(QCursor.pos()))
	def _select_all_ctx(A):
		if A._a_timer.isActive():A._a_timer.stop();A._select_all_aplicar(A._a_ctx,_B);return
		A._a_ctx=A.tabs.currentIndex(),A._sobre_vista();A._a_timer.start(450)
	def _select_all_disparo(A):A._select_all_aplicar(A._a_ctx,_C)
	def _select_all_aplicar(A,ctx,doble):
		B=doble;C,D=ctx or(A.tabs.currentIndex(),A._sobre_vista())
		if C==TAB_CAM and not D:A.cman_tab.timeline.select_all(B)
		elif C==TAB_UV and not D:A.uv_tab.canvas.select_all(B)
		elif C==TAB_MAPA and A._vx is not _A:A._vx.seleccionar_todo(B);A._refresh_brushes()
		elif C==TAB_COL and(A.coll_tab.editing_vertices()or A.coll_tab.edit_mode and not D):A.coll_tab.select_all(B)
		elif C==TAB_PINTURA and A.paint_tab.painting():return
		elif C==TAB_AGUA:E=[]if B else list(range(len((A.agua_tab.info or{}).get(_Ab)or[])));A.agua_tab.seleccionar(E);A._on_agua_sel(E)
		elif C==TAB_PART and A.part_tab._pagina()==_AS:F=[]if B else list(range(len(A.part_tab.geiser)));A.part_tab.seleccionar_gei(F);A.gl.set_geiser_selection(F)
		else:A._on_select_all(B)
	def _on_select_all(A,deseleccionar=_C):
		if A.doc_map()is _A or A.tabs.currentIndex()in SOLO_VISTA or A.tabs.currentIndex()==TAB_OBJ:return
		if A.gl.objeto_pick and A.gl.obj_sels:A.gl.set_objetos_selection([]);A._sync_destruct()
		if A.gl.seleccion_simple:A._set_selection([]);return
		if deseleccionar:A._set_selection([]);return
		C={(A.part.group,A.part.index)for A in A.gl.visible_draws()};A._set_selection([B for B in A.outliner.all_keys()if B in C and B not in A.gl.hidden])
	def _set_selection(A,keys,push=_B):
		B=A.doc_map()
		if B is not _A:keys=[(A,C)for(A,C)in keys or()if 0<=A<len(B.groups)and 0<=C<len(B.groups[A].parts)]
		if keys:
			A.gl.clear_spawn_selection()
			if A.gl.objeto_pick and A.gl.obj_sels:A.gl.set_objetos_selection([])
		antes=list(A._sel_keys);A._sel_keys=list(keys)
		if push and antes!=A._sel_keys:
			if A.doc_history().push_selection(antes,A._sel_keys):A._sync_history()
		B,C=A.doc_map(),A.doc_scene();A.outliner.select_keys(A._sel_keys);A.gl.select_keys(A._sel_keys);A.prim_bar.btn_reducir.setEnabled(bool(A._sel_keys));A.prim_bar.btn_vertices.setEnabled(bool(A._sel_keys))
		if A._vx is not _A and not A._vx_en_curso:
			if A._sel_keys:
				if list(A._vx.claves)!=list(A._sel_keys):A._vx=EditorVertices(A.map,A.formato,A.scene,A._sel_keys)
			else:A.prim_bar.modo_vertices(_C);A._vx=_A;A.gl.edit_mode=_C
		if not A._sel_keys:A.props.clear_selection();A.props.show_opacidad(_A,_C);A.coll_tab.set_part(_A);A.uv_tab.clear()
		else:A.props.show_parts(B,C,A._sel_keys);A._sync_opacidad();D=A._sel_keys[-1];A.coll_tab.set_part(C.part_names.get(D)if len(A._sel_keys)==1 else _tr(_Bn).format(len(A._sel_keys)));A._load_uv(D)
		if A.secondary_active():A._sync_take()
		else:A._update_clip_center()
		if A.tabs.currentIndex()==TAB_PINTURA:A._sync_paint()
		A.destruct_tab.set_selection(len(A._sel_keys)or len(A.gl.obj_sels));A._sync_anim_seleccion();A.gl.update()
	def tree_clear_selection(A):A._set_selection([])
	def _on_hide(A,key):
		for B in A._sel_keys or[key]:A.outliner.hide_key(B)
		if A.secondary_active():A.sec[_A7]=set(A.gl.hidden)
		else:A._hidden_main=set(A.gl.hidden)
		A._set_selection([])
	def _on_isolate(A,key):
		if key is not _A:A.outliner.select_key(key)
		A.outliner.set_isolated(not A.outliner.btn_iso.isChecked());A.gl.isolated=A.outliner.isolated_key();A.gl.update()
	def _on_outliner(A,datos):
		C=datos;B,D=A.doc_map(),A.doc_scene()
		if B is _A:return
		claves=[(A[1],A[2])for A in C if A[0]=='part'];E=[A[1]for A in C if A[0]==_Al];A._sel_keys=claves;A.gl.select_keys(claves)
		if A.secondary_active():A.btn_take.setEnabled(bool(claves))
		if claves:A.props.show_parts(B,D,claves);F=claves[-1];A.coll_tab.set_part(D.part_names.get(F)if len(claves)==1 else _tr(_Bn).format(len(claves)));A._load_uv(F)
		elif E:A.props.show_group(B,E[0]);A.coll_tab.set_part(_A);A.uv_tab.clear()
		else:A.props.clear_selection();A.coll_tab.set_part(_A);A.uv_tab.clear()
		if not A.secondary_active():A._update_clip_center()
		A.gl.isolated=A.outliner.isolated_key();A.gl.update()
	def _on_visibility(A,groups,hidden):
		B=hidden
		if A.secondary_active():A.sec[_A7]=set(B)
		else:A._hidden_main=set(B)
		A.gl.groups=set(groups);A.gl.isolated=A.outliner.isolated_key();A.gl.set_hidden(B)
	def _on_option(A,key,value):A._apply_option(key,value);A.props.sync_options(A.gl)
	def _on_paint_option(A,key,value):A._apply_option(key,value);A.paint_tab.sync_options(A.gl)
	def _apply_option(A,key,value):
		B=value;setattr(A.gl,key,B)
		if key=='show_clouds'and A.formato!=formato.BT3:A._ocultar_nubes_ttt(not B)
		if key==_AI and not B:A._set_selection([A for A in A._sel_keys if A[0]!=glview.GRUPO_FRAGMENTOS])
		A.gl.update()
	def _ocultar_nubes_ttt(A,ocultar):
		if A.map is _A:return
		claves={(clouds.GRUPO_ANIM,p.index)for p in A._partes_nube_ttt()}
		if not claves:return
		B=set(A.gl.hidden);A.gl.set_hidden(B|claves if ocultar else B-claves);A._hidden_main=set(A.gl.hidden);A.outliner.apply_hidden(A.gl.hidden)
	def _switch_view(A,destino):
		claves=list(A.paint_tab._boxes);A._restore_layers()
		if A._coll_saved is not _A:
			for(B,D)in A._coll_saved.items():setattr(A.gl,B,D)
			A._coll_saved=_A
		E=A._view_tab
		if E==destino:return
		A._vistas[E]={B:bool(getattr(A.gl,B))for B in claves};C=A._vistas.get(destino)
		if C is _A:
			C=dict(A._vistas.get(TAB_MAPA)or{B:bool(getattr(A.gl,B))for B in claves})
			for B in VISTA_PROPIA.get(destino,()):C[B]=_C
			for B in VISTA_ENCENDIDA.get(destino,()):C[B]=_B
		for(B,D)in C.items():setattr(A.gl,B,D)
		A._vistas[destino]=C;A._view_tab=destino;A.props.sync_options(A.gl);A.paint_tab.sync_options(A.gl)
	def closeEvent(A,ev):
		if not A._confirmar_descartar('Salir'):ev.ignore();return
		A.audio.parar();A._luz_timer.stop();A._luz_parar();B=QApplication.instance()
		if B is not _A:B.removeEventFilter(A)
		super().closeEvent(ev)
	def eventFilter(A,obj,ev):
		B=ev
		if B.type()==QEvent.Wheel and isinstance(obj,(QAbstractSpinBox,QComboBox,QSlider)):return _B
		if B.type()==QEvent.KeyRelease and B.key()==Qt.Key_Tab and not B.isAutoRepeat()and A.tabs.currentIndex()==TAB_PINTURA:A.gl.set_mesh_overlay(_C);return _B
		if B.type()==QEvent.KeyRelease and B.key()==Qt.Key_Tab and not B.isAutoRepeat()and A.tabs.currentIndex()==TAB_MAPA:A.gl.set_normal_mode(_C);A._aplicar_volteos();return _B
		if B.type()==QEvent.KeyRelease and B.key()==Qt.Key_Tab and not B.isAutoRepeat()and A.tabs.currentIndex()==TAB_DEST:A._preview_roto(_C);return _B
		if B.type()==QEvent.KeyPress and A.map is not _A:
			key=B.key()
			if A.tabs.currentIndex()==TAB_DEST:
				if key==Qt.Key_Space and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):A.destruct_tab.clock.toggle();return _B
			if A.tabs.currentIndex()==TAB_CAM:
				if A.gl._roll_mode:
					if key==Qt.Key_Escape:A.gl.end_roll(_C)
					elif key in(Qt.Key_Return,Qt.Key_Enter):A.gl.end_roll(_B)
					return _B
				if key==Qt.Key_R and A.gl.camera_view and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):A.gl.start_roll();return _B
				if key==Qt.Key_0 and B.modifiers()&Qt.KeypadModifier:A._toggle_camera_view();return _B
				if key==Qt.Key_Space and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):A.cman_tab.toggle_play();return _B
				if key in(Qt.Key_I,Qt.Key_A,Qt.Key_G,Qt.Key_Delete)and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
					if key==Qt.Key_A:A._select_all_ctx()
					elif key==Qt.Key_I:A.cman_tab.insert_menu()
					elif key==Qt.Key_G:A.cman_tab.timeline.start_move()
					else:A.cman_tab.timeline.delete_selected()
					return _B
			if A.tabs.currentIndex()==TAB_PINTURA and A.paint_tab.light_mode and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if key in(Qt.Key_Z,Qt.Key_Y)and B.modifiers()&Qt.ControlModifier:return _B
				if A.gl._lz_mode is not _A:
					if key==Qt.Key_Escape:A.gl.end_luz_edit(_C)
					elif key in(Qt.Key_Return,Qt.Key_Enter):A.gl.end_luz_edit(_B)
					elif key in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):A.gl.set_luz_eje({Qt.Key_X:'x',Qt.Key_Y:'y',Qt.Key_Z:'z'}[key])
					return _B
				if key in(Qt.Key_G,Qt.Key_R)and A.gl.luz_sels:A.gl.start_luz_edit(_J if key==Qt.Key_G else _S);return _B
				if key==Qt.Key_Delete and(A.gl.luz_sels or A.paint_tab.current_light()>=0):A._light_delete();return _B
				if key==Qt.Key_Escape and A.gl.luz_sels:A.gl.clear_luz_selection();A.paint_tab.select_light(_A);return _B
				if key in(Qt.Key_A,Qt.Key_S):return _B
			if key in(Qt.Key_Z,Qt.Key_Y)and B.modifiers()&Qt.ControlModifier and A.tabs.currentIndex()!=TAB_ZONAS and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if A.secondary_active()and A.tabs.currentIndex()==TAB_MAPA:return _B
				if key==Qt.Key_Z and not B.modifiers()&Qt.ShiftModifier and A.tabs.currentIndex()==TAB_COL and A.coll_tab.edit_mode:
					if A.coll_tab.undo_brushes():return _B
				if key==Qt.Key_Y or B.modifiers()&Qt.ShiftModifier:A._redo()
				else:A._undo()
				return _B
			if key==Qt.Key_H and A.tabs.currentIndex()in(TAB_MAPA,TAB_COL)and A.gl._tmode is _A and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if B.modifiers()&Qt.AltModifier:A.outliner.show_all()
				elif A._sel_keys:A._on_hide(A._sel_keys[-1])
				return _B
			if key==Qt.Key_A and A.tabs.currentIndex()in(TAB_MAPA,TAB_UV,TAB_PINTURA,TAB_COL,TAB_DEST,TAB_AGUA,TAB_PART)and not A.gl.fly_mode and A.gl._tmode is _A and not B.modifiers()and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):A._select_all_ctx();return _B
			if A.tabs.currentIndex()==TAB_MAPA and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if A.gl._sp_mode is not _A:
					if key==Qt.Key_Escape:A.gl.end_spawn_edit(_C)
					elif key in(Qt.Key_Return,Qt.Key_Enter):A.gl.end_spawn_edit(_B)
					return _B
				if A.gl.show_spawns and A.gl.spawn_sels and key in(Qt.Key_G,Qt.Key_R,Qt.Key_S):
					if key!=Qt.Key_S:A.gl.start_spawn_edit(_J if key==Qt.Key_G else _S)
					return _B
				if A.gl._tmode is not _A:
					if key in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):A.gl.set_axis({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[key]);return _B
					if key==Qt.Key_Escape:A.gl.cancel_transform(_C);return _B
					if key in(Qt.Key_Return,Qt.Key_Enter):A.gl.cancel_transform(_B);return _B
					if A.gl.teclado_transform(key,B.text()):return _B
				elif key==Qt.Key_Delete:
					if A._vx is not _A:A._borrar_vertices()
					else:A._delete_parts()
					return _B
				elif key==Qt.Key_D and B.modifiers()&Qt.ShiftModifier:A._duplicate_parts();return _B
				elif key in(Qt.Key_G,Qt.Key_S,Qt.Key_R)and not A.gl.fly_mode:
					C={Qt.Key_G:_J,Qt.Key_S:_V,Qt.Key_R:_S}[key]
					if A._vx is not _A:A._start_vertex_transform(C)
					elif B.modifiers()&Qt.AltModifier:A._reset_channel(C)
					else:A._start_part_transform(C)
					return _B
			if A.tabs.currentIndex()==TAB_AGUA and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if A.gl._tmode is not _A:
					if key in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):A.gl.set_axis({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[key]);return _B
					if key==Qt.Key_Escape:A.gl.cancel_transform(_C);return _B
					if key in(Qt.Key_Return,Qt.Key_Enter):A.gl.cancel_transform(_B);return _B
					if A.gl.teclado_transform(key,B.text()):return _B
				elif key in(Qt.Key_G,Qt.Key_S,Qt.Key_R)and not A.gl.fly_mode and not B.modifiers():A._start_agua_transform({Qt.Key_G:_J,Qt.Key_S:_V,Qt.Key_R:_S}[key]);return _B
			if A.tabs.currentIndex()==TAB_PART and A.part_tab._pagina()==_AS and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if A.gl._tmode is not _A:
					if key in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):A.gl.set_axis({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[key]);return _B
					if key==Qt.Key_Escape:A.gl.cancel_transform(_C);return _B
					if key in(Qt.Key_Return,Qt.Key_Enter):A.gl.cancel_transform(_B);return _B
					if A.gl.teclado_transform(key,B.text()):return _B
				elif key==Qt.Key_G and not A.gl.fly_mode and not B.modifiers():A._start_geiser_transform();return _B
			if A.tabs.currentIndex()==TAB_DEST and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if A.gl._tmode is not _A:
					if key in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):A.gl.set_axis({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[key]);return _B
					if key==Qt.Key_Escape:A.gl.cancel_transform(_C);return _B
					if key in(Qt.Key_Return,Qt.Key_Enter):A.gl.cancel_transform(_B);return _B
					if A.gl.teclado_transform(key,B.text()):return _B
				elif key==Qt.Key_G and not A.gl.fly_mode and not B.modifiers():A._start_part_transform(_J);return _B
			if key==Qt.Key_Delete and A.tabs.currentIndex()==TAB_DEST and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):A._delete_destruct(A.destruct_tab.current());return _B
			if key==Qt.Key_P and A.tabs.currentIndex()==TAB_MAPA and not B.modifiers()and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if not B.isAutoRepeat():A._toggle_primitivos()
				return _B
			if key==Qt.Key_Tab and A.tabs.currentIndex()==TAB_MAPA:
				if not B.isAutoRepeat()and not A.secondary_active():A.gl.set_normal_mode(_B);A.status.setText(_tr('Normales · azul correcta, roja invertida · clic derecho para voltear'))
				return _B
			if key==Qt.Key_Tab and A.tabs.currentIndex()==TAB_PINTURA:
				if not B.isAutoRepeat():A.gl.set_mesh_overlay(_B)
				return _B
			if key==Qt.Key_Tab and A.tabs.currentIndex()==TAB_DEST:
				if not B.isAutoRepeat():A._preview_roto(_B)
				return _B
			if A.tabs.currentIndex()==TAB_OBJ and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if key==Qt.Key_Tab:
					if not B.isAutoRepeat():A.gl.set_pose_mode(not A.gl.pose_mode)
					return _B
				if key==Qt.Key_Space:A.gl.set_obj_play(not A.gl.obj_play);return _B
				if key in(Qt.Key_G,Qt.Key_R)and not B.isAutoRepeat():A.gl.setFocus();A.gl.keyPressEvent(B);return _B
				if not A.objetos_tab.linea.underMouse():
					D=A.objetos_tab.lista.currentRow()
					if key==Qt.Key_Delete:A._on_objeto_del(D);return _B
					if key==Qt.Key_D and B.modifiers()&Qt.ShiftModifier:A._on_objeto_dup(D);return _B
			if key==Qt.Key_Tab and A.tabs.currentIndex()==TAB_COL:
				A.coll_tab.toggle_mode();A._refresh_brushes();A._sync_collision_overlay()
				if A.coll_tab.target==1:A.gl.set_marked([]if A.coll_tab.edit_mode else A._marcas_destruct());A.gl.update()
				return _B
			if A.tabs.currentIndex()==TAB_COL and A.coll_tab.edit_mode and not isinstance(QApplication.focusWidget(),(QAbstractSpinBox,QLineEdit)):
				if A.gl._tmode is not _A:
					if key in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):A.gl.set_axis({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[key]);return _B
					if key==Qt.Key_Escape:A.gl.cancel_transform(_C);return _B
					if key in(Qt.Key_Return,Qt.Key_Enter):A.gl.cancel_transform(_B);return _B
					if A.gl.teclado_transform(key,B.text()):return _B
				elif key in(Qt.Key_G,Qt.Key_S,Qt.Key_R):
					if A.coll_tab.clip_mode and key==Qt.Key_R:return _B
					C={Qt.Key_G:_J,Qt.Key_S:_V,Qt.Key_R:_S}[key]
					if B.modifiers()&Qt.AltModifier and not A.coll_tab.editing_vertices():A.coll_tab.reset_channel(C);A._refresh_brushes()
					else:A._start_transform(C)
					return _B
				elif key==Qt.Key_Delete:
					if A.coll_tab.editing_vertices():
						E=A.coll_tab.delete_vertices()
						if E:A.status.setText(_tr(_Bb).format(E))
					else:A.coll_tab.delete_selected()
					A._refresh_brushes();return _B
				elif key==Qt.Key_D and B.modifiers()&Qt.ShiftModifier:A.coll_tab.duplicate_selected();return _B
		return super().eventFilter(obj,B)
	def _start_part_transform(A,mode):
		if A.secondary_active():0
		elif A._block_edit():return
		if not A._sel_keys:A.status.setText(_tr(_A_));return
		C=A.doc_scene();D=[]
		for E in A._sel_keys:
			B=C.by_part.get(E)
			if B is _A:continue
			D.extend(range(B.vert_start,B.vert_start+B.vert_count))
		if not D:return
		A._geo_scene=C;A._geo_rows=np.asarray(D,dtype=np.int64);A._geo_base=C.vertices[A._geo_rows,0:3].copy();F=(A._geo_base.min(axis=0)+A._geo_base.max(axis=0))*.5;A._geo_pivot=tuple(float(A)for A in F);A._geo_mat=_A;A._geo_mode=mode;A.gl.transform_pivot=A._geo_pivot;A.gl.setFocus()
		if not A.gl.start_transform(mode):A._geo_rows=_A
	def _on_rain(B):
		if B.map is _A or B._block_edit():return
		try:C=lluvia.paquete();A=lluvia.fusionar(C);E,mapa,F=B._merge_textures(C);D,H=builder.add_parts(E,[{_z:A[_z],_H:mapa.get(A[_H],0),'f00':A['f00'],'f10':A['f10'],'f18':A['f18'],_AG:A[_AG]}],lluvia.GRUPO)
		except Exception as G:marca.error(B,_tr('No se pudo añadir la lluvia'),str(G));return
		m=bma7.parse(D);I=lluvia.GRUPO,len(m.groups[lluvia.GRUPO].parts)-1;B._rebuild_map(D,_tr('añadir lluvia'),seleccion=[]);extra=' · 1 textura añadida'if F else'';B.status.setText(_tr('Lluvia añadida al grupo {0:02d} · {1} tiras en una sola parte{2}').format(lluvia.GRUPO,A['tiras'],extra))
	def _on_cloud_tint(A,rgb):
		D=A.doc_scene();B=A.doc_map()
		if D is _A or B is _A or A._block_edit():return
		claves=[(clouds.GRUPO_ANIM,p.index)for p in A._partes_nube_ttt()];C=vpaint.vertices_de(D,claves)if claves else[]
		if not len(C):marca.aviso(A,_tr('Sin nubes'),_tr('Este mapa no tiene nubes a las que aplicar el color.'));return
		antes=A._snap([A.map_entry.index]);F=np.tile(np.asarray(rgb,dtype=np.float32)/255.,(len(C),1));E=bytearray(B.data);vpaint.volcar(E,vpaint.escribir(D,C,F));B.data=bytes(E);A.pck.set_entry(A.map_entry.index,B.data);A._commit(_tr('pintar las nubes'),antes);A._refresh_map();A._mark_dirty();A.status.setText(_tr('{0} vértices de nubes pintados').format(len(C)))
	def _on_clouds(A,tipo,archivos):
		if A.map is _A or A._block_edit():return
		C=[]
		for(E,archivo)in zip(clouds.CAPAS[tipo],archivos):
			B=clouds.imagen(archivo)
			if B is _A:marca.error(A,_tr('Falta la textura'),_tr('No se encontró {0} en app/assets/nubes').format(archivo));return
			if not medida_valida(B.width,B.height,A.formato):marca.error(A,_tr('Medida no válida'),_tr('{0} mide {1}×{2} y no es una medida admitida por el formato').format(archivo,B.width,B.height));return
			C.append((E,B))
		try:F,D=clouds.add(A.map.data,C)
		except Exception as G:marca.error(A,_tr('No se pudieron añadir las nubes'),str(G));return
		A._rebuild_map(F,_tr('añadir nubes {0}').format(tipo.lower()),seleccion=D);A.status.setText(_tr('{0} capas de nubes añadidas al grupo {1:02d}').format(len(D),clouds.GRUPO_ANIM))
	def _rebuild_map(A,nuevo,label,seleccion=_A,mapa=_A,antes=_A):
		if antes is _A:antes=A._snap([A.map_entry.index])
		C=list(A._sel_keys);B=set(A.gl.hidden)
		if mapa is not _A:B={mapa[A]for A in B if mapa.get(A)is not _A}
		A.pck.set_entry(A.map_entry.index,nuevo);A._geo_state={};D=list(A._sel_keys);A._refresh_map();B={B for B in B if B in A.scene.by_part};A._hidden_main=B;A.outliner.apply_hidden(B);A._set_selection(seleccion if seleccion is not _A else[B for B in D if B in A.scene.by_part],push=_C);A._commit(label,antes,C)
	def _delete_parts(A):
		if A._block_edit():return
		if not A._sel_keys:A.status.setText(_tr(_A_));return
		B=len(A._sel_keys)
		if QMessageBox.question(A,_tr('Eliminar partes'),_tr('¿Seguro que quieres eliminar {0} parte{1}?').format(B,'s'if B!=1 else''),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)!=QMessageBox.Yes:return
		E=set(A._sel_keys)
		try:
			if A.formato==formato.BT3:F,mapa=mpart3.delete(A.map,list(E))
			else:F=builder.delete(A.map,list(E));mapa=_A
		except Exception as H:marca.error(A,_tr(_AR),str(H));return
		if mapa is _A:
			mapa={}
			for(C,I)in enumerate(A.map.groups):
				G=0
				for D in range(len(I.parts)):
					if(C,D)in E:mapa[C,D]=_A;G+=1
					else:mapa[C,D]=C,D-G
		A._rebuild_map(F,_tr('eliminar {0} partes').format(B),seleccion=[],mapa=mapa);A.status.setText(_tr('{0} partes eliminadas · quedan {1}').format(B,len(A.map.parts)))
	def _export_mpart(A):
		if not A._sel_keys:A.status.setText(_tr('Selecciona las partes que quieras exportar'));return
		base=os.path.splitext(os.path.basename(A.path or _A5))[0];B,D=QFileDialog.getSaveFileName(A,'Exportar partes',rutas.inicial(_Ag,base+mpart.EXT),_tr(_Bo).format(mpart.EXT))
		if not B:return
		rutas.recordar(_Ag,B)
		try:mpart.save(B,A.doc_map(),sorted(A._sel_keys),A.doc_scene().part_names,A._doc_formato())
		except Exception as C:marca.error(A,_tr(_AP),str(C));return
		A.status.setText(_tr('{0} partes exportadas a {1}').format(len(A._sel_keys),os.path.basename(B)))
	def _import_mpart(A,destino):
		if A.map is _A or A._block_edit():return
		B,H=QFileDialog.getOpenFileName(A,'Importar partes',rutas.inicial(_Ag),_tr(_Bo).format(mpart.EXT))
		if not B:return
		rutas.recordar(_Ag,B)
		try:D=mpart.load(B);destino=A._destino_por_alfa(D,destino);F,C,E,claves=A._merge_parts(D,destino)
		except Exception as G:marca.error(A,_tr(_h),str(G));return
		base=len(A.map.groups[destino].parts)
		if claves is _A:claves=[(destino,base+A)for A in range(C)]
		A._rebuild_map(F,_tr('importar {0} partes').format(C),seleccion=claves);extra=f" · {E} texturas añadidas"if E else'';A.status.setText(_tr('{0} partes importadas en el grupo {1:02d}{2}').format(C,destino,extra))
	def _grupo_con_alfa(A,grupo,sc=_A):return scene.grupo_con_alfa(sc or A.doc_scene(),grupo)
	def _destino_por_alfa(A,paquete,destino):
		F='Grupo poco adecuado';D=paquete
		if A.formato!=formato.BT3:return destino
		C=mpart3.paquete_con_alfa(D);E=A._grupo_con_alfa(destino)
		if E is _A or E==C:return destino
		origen=_A
		for p in D.get(_B0,[]):
			B=p.get(_Al)
			if B is not _A and 0<=B<len(A.map.groups)and A._grupo_con_alfa(B)==C:origen=B;break
		aviso=(_tr('El grupo {0:02d} dibuja los objetos con transparencia y estas partes son opacas: se verán translúcidas.')if not C else _tr('El grupo {0:02d} dibuja los objetos sin transparencia y estas partes la usan: se verán mal.')).format(destino)
		if origen is _A:marca.aviso(A,_tr(F),aviso);return destino
		if QMessageBox.question(A,_tr(F),aviso+'\n\n'+_tr('¿Prefieres importarlas en el grupo {0:02d}, que es de donde vienen?').format(origen),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)==QMessageBox.Yes:return origen
		return destino
	def _merge_parts(A,paquete,destino):
		B=paquete
		if B.get(_g,formato.TTT)!=A.formato:raise ValueError(_tr('ese paquete es de partes de {0} y este mapa es de {1}').format(B.get(_g,formato.TTT),A.formato))
		if A.formato==formato.BT3:return A._merge_parts_bt3(B,destino)
		D,mapa,E=A._merge_textures(B);C=[{_z:p['dl_bytes'],_H:mapa.get(p[_H],0),'f00':p.get('f00',0),'f10':p.get('f10',0),'f18':p.get('f18',0),_AG:p.get(_AG,0)}for p in B.get(_B0,[])]
		if not C:raise ValueError(_Bp)
		F,G=builder.add_parts(D,C,destino);return F,G,E,_A
	def _merge_parts_bt3(C,paquete,destino):
		A=paquete;D,mapa,E=mpart3.merge_textures(C.map,A.get(_Aq,[]));F=bma3.parse(D);B=[{_z:p['dl_bytes'],_H:mapa.get(p[_H],0),_Ah:p.get(_Ah,0)}for p in A.get(_B0,[])]
		if not B:raise ValueError(_tr(_Bp))
		G,claves=mpart3.add_parts(F,B,destino);return G,len(claves),E,claves
	def _reparent(A,destino):
		if A._block_edit():return
		claves=list(A._sel_keys)
		if not claves or A.map is _A:return
		if not 0<=destino<len(A.map.groups):return
		if A.formato==formato.BT3:A._reparent_bt3(claves,destino);return
		try:G,D=builder.reparent(A.map,claves,destino)
		except Exception as H:marca.error(A,_tr(_Bq),str(H));return
		if not D:A.status.setText(_tr(_Br));return
		base=len(A.map.groups[destino].parts);E=[A for A in claves if A[0]!=destino];mapa={}
		for(B,I)in enumerate(A.map.groups):
			F=0
			for C in range(len(I.parts)):
				if(B,C)in E:mapa[B,C]=destino,base+E.index((B,C));F+=1
				else:mapa[B,C]=B,C-F
		A._rebuild_map(G,_tr(_Bs).format(D,destino),seleccion=[(destino,base+A)for A in range(D)],mapa=mapa);A.status.setText(_tr(_Bt).format(D,destino))
	def _reparent_bt3(A,claves,destino):
		try:C,B,mapa=mpart3.reparent(A.map,claves,destino)
		except Exception as D:marca.error(A,_tr(_Bq),str(D));return
		if not B:A.status.setText(_tr(_Br));return
		A._rebuild_map(C,_tr(_Bs).format(len(B),destino),seleccion=B,mapa=mapa);A.status.setText(_tr(_Bt).format(len(B),destino))
	def _duplicate_parts(A):
		if A._block_edit():return
		if not A._sel_keys:A.status.setText(_tr(_A_));return
		claves=sorted(A._sel_keys)
		if A.formato==formato.BT3:A._duplicate_parts_bt3(claves);return
		try:G=builder.duplicate(A.map,claves)
		except Exception as H:marca.error(A,_tr(_Bu),str(H));return
		D=[]
		for I in sorted({A for(A,B)in claves}):
			E=0
			for(B,C)in[A for A in claves if A[0]==I]:D.append((B,C+E+1));E+=1
		mapa={};J=set(claves)
		for(B,K)in enumerate(A.map.groups):
			F=0
			for C in range(len(K.parts)):
				mapa[B,C]=B,C+F
				if(B,C)in J:F+=1
		A._rebuild_map(G,_tr(_Bv).format(len(claves)),seleccion=D,mapa=mapa);A.status.setText(_tr(_Bw).format(len(claves),len(A.map.parts)))
	def _on_convertir_agua(A,claves):
		claves=[tuple(A)for A in claves]
		if A.formato!=formato.BT3 or not claves or A._block_edit():return
		m=A.map;B=[]
		for(L,O)in claves:
			if 0<=L<len(m.groups)and 0<=O<len(m.groups[L].parts):
				p=m.groups[L].parts[O]
				if p.dl and p.dl.strips:B.append(p)
		if not B:return
		P=AguaDialog(A,len(B))
		if P.exec_()!=QDialog.Accepted:return
		M,C=P.valores();E=agua3.preset(M);H=agua3.imagen_preset(M,_N if C else'orilla');I=agua3.imagen_preset(M,_l)if C else _A
		if E is _A or H is _A or C and I is _A:marca.error(A,_tr(_Aa),_tr(_Ae));return
		Q=A.pck.entries[ENTRADA_AGUA].data
		if agua3.valid(Q):D,F=agua3.desmontar(agua3.parse(Q))
		else:D,F=[],[]
		D.append(ctex.nueva(H.width,H.height,agua3.COLORES_PRESET,H));N=len(D)-1;R=N
		if C:D.append(ctex.nueva(I.width,I.height,agua3.COLORES_PRESET,I));R=len(D)-1
		for p in B:
			if C:F.append(agua3.desde_parte(p,N,(_D,_D),agua3.FLAG_NORMAL,agua3.GRIS_QUIETA,agua3.ALFA_QUIETA));F.append(agua3.desde_parte(p,R,(_D,_D),agua3.FLAG_RELIEVE,agua3.GRIS_QUIETA,agua3.ALFA_QUIETA))
			else:F.append(agua3.desde_parte(p,N,E[_A3],E[_AU]))
		relieve=C and not A._normales_agua()
		if relieve and not agua3.banco_relieve():marca.error(A,_tr(_Aa),_tr(_Ae));return
		antes=A._snap([A.map_entry.index,ENTRADA_AGUA,ENTRADA_NORMALES,A._mapd_entry().index])
		try:S=agua3.construir(D,F);T,mapa=mpart3.delete(m,sorted({(p.group,p.index)for p in B}))
		except Exception as U:marca.error(A,_tr(_Aa),str(U));return
		if relieve:A.pck.set_entry(ENTRADA_NORMALES,agua3.banco_relieve())
		A._norm_clave=_A;A.pck.set_entry(ENTRADA_AGUA,S);J=A._mapd_entry()
		if J is not _A and not mapd.agua_activa(J.data):K=E['luz'];G=mapd.set_agua_activa(J.data,_B);G=mapd.set_filtro_agua(G,E[_v]);G=mapd.set_luz_agua(G,dir=mapd.LUZ_AGUA_DEFECTO[0],on=_B,fuerza=K['fuerza'],dist=K['dist'],relieve=K[_l],superficie=K[_Ac]);A.pck.set_entry(J.index,G)
		A._rebuild_map(T,_tr('convertir {0} partes en agua').format(len(B)),seleccion=[],mapa=mapa,antes=antes);A._agua_clave=_A;A._reload_special();A._sync_agua();A.status.setText(_tr('{0} partes convertidas en agua').format(len(B)))
	def _duplicate_parts_bt3(A,claves):
		B,C=A.map.data,[]
		try:
			for E in sorted({A for(A,B)in claves}):
				m=bma3.parse(B);D=[]
				for(F,G)in sorted(A for A in claves if A[0]==E):
					if not 0<=G<len(m.groups[F].parts):continue
					p=m.groups[F].parts[G];D.append({_z:m.data[p.dl_off:p.dl_off+p.dl_size],_H:p.tex_index,_Ah:getattr(p,_Ah,0)})
				if not D:continue
				B,H=mpart3.add_parts(m,D,E);C+=H
		except Exception as I:marca.error(A,_tr(_Bu),str(I));return
		if not C:return
		A._rebuild_map(B,_tr(_Bv).format(len(claves)),seleccion=C);A.status.setText(_tr(_Bw).format(len(claves),len(A.map.parts)))
	def _sync_geo_state(A):
		if not A._geo_state:return
		E={}
		for(B,C)in A._geo_state.items():
			if B[0]>=len(A.map.groups):continue
			F=A.map.groups[B[0]]
			if B[1]>=len(F.parts):continue
			D=geometry.part_view_points(F.parts[B[1]]);G=geometry.apply_view(C['orig'],C[_K])
			if len(D)==len(G)and float(np.abs(D-G).max()if len(D)else _D)<=.6:E[B]=C
		A._geo_state=E
	def _geo_entry(C,key):
		A=C._geo_state.get(key)
		if A is _A:D=C.map.groups[key[0]].parts[key[1]];B=geometry.part_view_points(D);E=(B.min(axis=0)+B.max(axis=0))*.5 if len(B)else np.zeros(3);A={'orig':B,_K:np.eye(4),'center':E};C._geo_state[key]=A
		return A
	def _write_geo(A,claves,label):
		E=label;D=[]
		for B in claves:F=A._geo_state[B];D.append((A.map.groups[B[0]].parts[B[1]],geometry.apply_view(F['orig'],F[_K])))
		G=[p for(p,B)in D if geometry.points_out_of_range(B,A.formato==formato.BT3)]
		if G:marca.aviso(A,_tr('Fuera de rango'),_tr('{0} partes se salen del rango de coordenadas del formato (±16383 en X y Z, ±8191 en Y).\nNo se aplicó nada.').format(len(G)));return _C
		antes=A._snap([A.map_entry.index]);A.map.data,J=geometry.set_parts(A.map.data,A.map,D);A.pck.set_entry(A.map_entry.index,A.map.data);H=geometry.octree_escapes(A.map,[p for(p,A)in D])
		for B in claves:
			C=A.scene.by_part.get(B)
			if C is _A:continue
			I=A.map.groups[B[0]].parts[B[1]];K=geometry.part_view_points(I);A.scene.vertices[C.vert_start:C.vert_start+C.vert_count,0:3]=K[:C.vert_count].astype(np.float32);scene.refresh_part(A.scene,I,C)
		A.gl.reload_vertices();A.props.show_parts(A.map,A.scene,A._sel_keys);A._update_clip_center();A._commit(E,antes);aviso=f" · {H} esferas fuera de su nodo del octree"if H else'';A.status.setText(_tr('{0} · {1} esferas regeneradas{2}').format(E,J,aviso));return _B
	def _reset_channel(A,mode):
		if A._block_edit():return
		claves=[B for B in A._sel_keys if B in A._geo_state]
		if not claves:A.status.setText(_tr('Estas partes no se han transformado en esta sesión'));return
		D={B:A._geo_state[B][_K].copy()for B in claves}
		for B in claves:C=A._geo_state[B];C[_K]=geometry.reset_channel(C[_K],C['center'],mode)
		E=_tr({_J:'posición',_S:'rotación',_V:_f}[mode])
		if not A._write_geo(claves,_tr('restablecer {0} de {1} partes').format(E,len(claves))):
			for(B,m)in D.items():A._geo_state[B][_K]=m
	def _on_part_transform(A,mode,value):
		if A._geo_rows is _A:return
		B=geometry.matrix(mode,value,A._geo_pivot);A._geo_mat=B;C=getattr(A,_Bx,_A)or A.scene;C.vertices[A._geo_rows,0:3]=geometry.apply_view(A._geo_base,B).astype(np.float32);A.gl.reload_vertices();D=_A0[A.gl.taxis]if A.gl.taxis is not _A else _A1;etiqueta={_J:_A2,_V:_AC,_S:_AD}[mode];A.status.setText(_tr('{0} · eje {1} · {2} partes').format(_tr(etiqueta),D,len(A._sel_keys))+A._texto_num())
	def _end_part_transform(A,applied):
		B,base,F=A._geo_rows,A._geo_base,A._geo_mat;claves=list(A._sel_keys);D=getattr(A,_Bx,_A)or A.scene;A._geo_rows=_A;A._geo_scene=_A
		if B is _A:return
		if A.secondary_active():D.vertices[B,0:3]=base;A.gl.reload_vertices();A.status.setText(_tr('Vista previa del mapa secundario: los cambios no se aplican aquí'));return
		if A.tabs.currentIndex()==TAB_DEST:D.vertices[B,0:3]=base;A.gl.reload_vertices();A.status.setText(_tr('Solo es una vista previa: aquí el movimiento no se aplica'));return
		if not applied or F is _A:D.vertices[B,0:3]=base;A.gl.reload_vertices();A.status.setText(_tr(_AX));return
		G={}
		for C in claves:E=A._geo_entry(C);G[C]=E[_K].copy();E[_K]=F@E[_K]
		H={_J:_Ap,_V:'escalar',_S:'rotar'};etiqueta=_tr('{0} {1} partes').format(_tr(H.get(A._geo_mode,_Bk)),len(claves))
		if not A._write_geo(claves,etiqueta):
			for(C,m)in G.items():A._geo_state[C][_K]=m
			A.scene.vertices[B,0:3]=base;A.gl.reload_vertices()
	def _start_transform(A,mode):
		if A.coll_tab.editing_vertices():
			B=A.coll_tab.begin_vertex_transform()
			if B is _A:A.status.setText(_tr(_Ba));return
			A._vpivot=B;A.gl.transform_pivot=B;A.gl.setFocus()
			if not A.gl.start_transform(mode):A.coll_tab.end_vertex_transform(_C)
			return
		C=A.coll_tab.begin_transform()
		if C is _A:A.status.setText(_tr('Selecciona una pieza de colisión primero'));return
		A.gl.transform_pivot=C;A.gl.setFocus()
		if not A.gl.start_transform(mode):A.coll_tab.end_transform(_C)
	def _focus(A):A.gl.focus_selected();A.gl.setFocus()
