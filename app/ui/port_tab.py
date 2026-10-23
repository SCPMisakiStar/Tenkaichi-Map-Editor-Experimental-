_AA='sp_margen_nubes'
_A9='sp_rep_nubes'
_A8='sp_vel_nubes'
_A7='sp_opacidad'
_A6='sp_fusion'
_A5='ck_trozos_reales'
_A4='ck_tex_anim'
_A3='ck_paleta'
_A2='ck_camaras'
_A1='ck_spawns'
_A0='sp_caras_est'
_z='sp_caras'
_y='ck_salpica'
_x='ck_lluvia'
_w='ck_nubes'
_v='ck_particulas'
_u='ck_dobles'
_t='ck_agua'
_s='ck_objetos'
_r='sp_malla'
_q='ck_centro'
_p='sp_poda'
_o='ck_podar'
_n='ck_fondo'
_m='ninguno'
_l='Original'
_k='malla'
_j='auto'
_i='planos'
_h='opacidad_agua'
_g='margen_nubes'
_f='repeticiones_nubes'
_e='velocidad_nubes'
_d='origen'
_c='spawns'
_b='camaras'
_a='trozos_reales'
_Z='destructibles'
_Y='salpicadura'
_X='lluvia'
_W='nubes'
_V='particulas'
_U='quitar_dobles'
_T='agua'
_S='reducir_tex_anim'
_R='bajar_paleta'
_Q='objetos'
_P='podar'
_O='prioridad_centro'
_N='fusionar'
_M='fondo_opaco'
_L='caras_estaticos'
_K='caras'
_J='tex_kb'
_I='division'
_H='poda_tam'
_G='malla_kb'
_F='verts_parte'
_E='modo_agua'
_D='colision'
_C=None
_B=False
_A=True
from PyQt5.QtCore import Qt,pyqtSignal
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,QPushButton,QComboBox,QSpinBox,QCheckBox,QDoubleSpinBox,QSizePolicy,QSplitter,QScrollArea,QProgressBar,QListWidget,QListWidgetItem,QInputDialog
from.theme import DIM,GOLD
from.widgets import Section
from..core import formato
from..core.idioma import t as _tr
ANCHO_PANEL=360
def _fila(etiqueta,widget,tip=''):
	D=tip;C=widget;A=QHBoxLayout();A.setContentsMargins(0,0,0,0);B=QLabel(etiqueta);B.setStyleSheet(f"color: {DIM};")
	if D:B.setToolTip(D);C.setToolTip(D)
	A.addWidget(B);A.addWidget(C,1);C._etiqueta=B;return A
def _mostrar(widget,visible):
	B=visible;A=widget;C=getattr(A,'_etiqueta',_C)
	if C is not _C:C.setVisible(B)
	A.setVisible(B)
PRESETS_FIJOS={'Optimizado':{_M:_A,_N:_A,_F:640,_G:700,_O:_A,_P:_A,_H:25e1,_Q:_B,_I:4,_J:260,_R:_A,_S:_A,_D:_d,_K:3000,_L:24,_T:_A,_E:_i,_U:_A,_V:_B,_W:_B,_X:_B,_Y:_B,_Z:_A,_a:_B,_b:_A,_c:_A},'Moderado':{_M:_A,_N:_A,_F:640,_G:0,_O:_A,_P:_B,_H:25e1,_Q:_A,_I:2,_J:0,_R:_B,_S:_A,_D:_d,_K:0,_L:24,_T:_A,_E:_j,_U:_A,_V:_A,_W:_B,_X:_A,_Y:_A,_Z:_A,_a:_B,_b:_A,_c:_A},_l:{_M:_B,_N:_A,_F:4096,_G:0,_O:_B,_P:_B,_H:25e1,_Q:_A,_I:1,_J:0,_R:_B,_S:_A,_D:_d,_K:0,_L:0,_T:_A,_E:_k,_U:_B,_V:_A,_W:_B,_X:_A,_Y:_A,_Z:_A,_a:_A,_b:_A,_c:_A,_e:10,_f:8.,_g:1.,_h:100}}
class PortTab(QWidget):
	abrir_receptor=pyqtSignal();cerrar_receptor=pyqtSignal();resaltar_destruct=pyqtSignal(list);portear_lote=pyqtSignal(dict);portear=pyqtSignal(dict);ajustes_cambiados=pyqtSignal(dict)
	def __init__(A,parent=_C):
		T='todas';S=' KB';super().__init__(parent);A._cargando=_B;A.fmt=formato.TTT;A.receptor=_C;K=QHBoxLayout(A);K.setContentsMargins(0,8,0,0);K.setSpacing(8);A.split=QSplitter(Qt.Horizontal);L=QFrame();L.setObjectName('panel');M=QVBoxLayout(L);M.setContentsMargins(6,6,6,6);M.setSpacing(6);A.view_home=M;A.split.addWidget(L);G=QScrollArea();G.setWidgetResizable(_A);G.setFrameShape(QFrame.NoFrame);G.setFixedWidth(ANCHO_PANEL);Q=QWidget();D=QVBoxLayout(Q);D.setContentsMargins(6,6,6,6);D.setSpacing(8);G.setWidget(Q);A.split.addWidget(G);K.addWidget(A.split,1);A._catalogo=[];A._a_bt3=_B;A._antes_bt3=_C;A.cabecera=QLabel();A.cabecera.setWordWrap(_A);A.cabecera.setStyleSheet(f"color: {GOLD};");D.addWidget(A.cabecera);R=A.sec_pre=Section(_tr('Preajuste'));I=QHBoxLayout();A.cb_preset=QComboBox();A.cb_preset.currentIndexChanged.connect(A._preset_elegido);I.addWidget(A.cb_preset,1);A.btn_mas=QPushButton('+');A.btn_mas.setFixedWidth(44);A.btn_mas.setMinimumHeight(28);A.btn_mas.setToolTip(_tr('Guardar los ajustes actuales como preajuste'));A.btn_mas.clicked.connect(A._preset_guardar);I.addWidget(A.btn_mas);A.btn_menos=QPushButton('−');A.btn_menos.setFixedWidth(44);A.btn_menos.setMinimumHeight(28);A.btn_menos.setToolTip(_tr('Borrar el preajuste elegido'));A.btn_menos.clicked.connect(A._preset_borrar);I.addWidget(A.btn_menos);R.add_layout(I);D.addWidget(R);N=Section(_tr('Mapa receptor'));A.lbl_receptor=QLabel(_tr(_m));A.lbl_receptor.setWordWrap(_A);A.lbl_receptor.setStyleSheet(f"color: {DIM};");N.add(A.lbl_receptor);O=QHBoxLayout();A.btn_abrir=QPushButton(_tr('Abrir receptor…'));A.btn_abrir.clicked.connect(A.abrir_receptor.emit);A.btn_quitar=QPushButton(_tr('Quitar'));A.btn_quitar.clicked.connect(A.cerrar_receptor.emit);O.addWidget(A.btn_abrir,1);O.addWidget(A.btn_quitar);N.add_layout(O);D.addWidget(N);B=Section(_tr('Geometría'));A.ck_cielo=QCheckBox(_tr('Ajustar escala de cielo'));A.ck_cielo.setChecked(_A);B.add(A.ck_cielo);A.ck_fondo=QCheckBox(_tr('Fondo sólido'));A.ck_fondo.setChecked(_A);B.add(A.ck_fondo);A.ck_fusion=QCheckBox(_tr('Fusionar partes vecinas'));A.ck_fusion.setChecked(_A);B.add(A.ck_fusion);A.sp_fusion=QSpinBox();A.sp_fusion.setRange(64,4096);A.sp_fusion.setValue(640);B.add_layout(_fila(_tr('Vértices por parte'),A.sp_fusion,_tr('Menos partes ahorran bytes pero el juego descarta geometría con menos precisión')));A.sp_malla=QSpinBox();A.sp_malla.setRange(0,2000);A.sp_malla.setSingleStep(10);A.sp_malla.setSuffix(S);A.sp_malla.setSpecialValueText(_tr('sin recortar'));A.ck_podar=QCheckBox(_tr('Cielo simplificado'));A.ck_podar.setChecked(_A);A.ck_podar.setToolTip(_tr('Elimina las piezas pequeñas que quedan fuera de la barrera en vez de reducir la malla del escenario'));B.add(A.ck_podar);A.sp_poda=QSpinBox();A.sp_poda.setRange(50,2000);A.sp_poda.setSingleStep(50);A.sp_poda.setValue(250);B.add_layout(_fila(_tr('Tamaño máximo a quitar'),A.sp_poda,_tr('Solo se quitan piezas más chicas que esto; subirlo se lleva islas y montañas de fondo')));A.ck_centro=QCheckBox(_tr('Optimización de malla inteligente'));A.ck_centro.setChecked(_A);A.ck_centro.setToolTip(_tr('Reduce primero lo que queda fuera de la barrera y deja el centro casi intacto'));B.add(A.ck_centro);B.add_layout(_fila(_tr('Tope de malla'),A.sp_malla,_tr('Reducir la malla es lo que más se nota: déjalo sin recortar mientras quepa')));A.ck_objetos=QCheckBox(_tr('Objetos animados'));A.ck_objetos.setChecked(_A);A.ck_objetos.setToolTip(_tr('TTT no tiene objetos con huesos: se congelan en un fotograma y pasan a ser partes normales'));B.add(A.ck_objetos);A.sp_grupo_obj=QSpinBox();A.sp_grupo_obj.setRange(1,5);A.sp_grupo_obj.setValue(2);B.add_layout(_fila(_tr('Grupo de los objetos'),A.sp_grupo_obj,_tr('Los grupos altos dibujan con mezcla y vuelven translúcido lo que se meta en ellos')));A.sp_frame_obj=QSpinBox();A.sp_frame_obj.setRange(0,999);A.sp_frame_obj.setValue(0);B.add_layout(_fila(_tr('Fotograma congelado'),A.sp_frame_obj,_tr('Pose en la que quedan los objetos; si en el 0 se solapan, prueba otro')));A.ck_escalonar=QCheckBox(_tr('Repartir las poses entre copias'));A.ck_escalonar.setChecked(_A);A.ck_escalonar.setToolTip(_tr('Cada copia del mismo objeto se congela en un fotograma distinto para que no se vean clonadas'));B.add(A.ck_escalonar);A.ck_despegar=QCheckBox(_tr('Separar las capas del suelo'));A.ck_despegar.setChecked(_A);A.ck_despegar.setToolTip(_tr('Sombras y manchas de suelo quedan a una altura fija sobre el terreno en vez de pelearse con él'));B.add(A.ck_despegar);A.sp_hueco=QSpinBox();A.sp_hueco.setRange(1,8);A.sp_hueco.setValue(2);B.add_layout(_fila(_tr('Altura de separación'),A.sp_hueco,_tr('En pasos del juego; si alguna capa sigue parpadeando, súbelo')));D.addWidget(B);H=A.sec_t=Section(_tr('Texturas'));A.cb_division=QComboBox();A.cb_division.addItems([_tr('tamaño original'),_tr('la mitad'),_tr('un cuarto'),_tr('un octavo')]);A.cb_division.setCurrentIndex(0);H.add_layout(_fila(_tr('Reducción'),A.cb_division));A.sp_tex=QSpinBox();A.sp_tex.setRange(0,1000);A.sp_tex.setSingleStep(10);A.sp_tex.setSuffix(S);A.sp_tex.setSpecialValueText(_tr('sin tope'));H.add_layout(_fila(_tr('Tope de texturas'),A.sp_tex));A.ck_paleta=QCheckBox(_tr('Bajar paletas si no cabe'));A.ck_paleta.setChecked(_A);H.add(A.ck_paleta);A.ck_tex_anim=QCheckBox(_tr('Adaptar las texturas animadas'));A.ck_tex_anim.setChecked(_A);A.ck_tex_anim.setToolTip(_tr('Nubes y agua a 16 colores y 128 px, como las de los mapas del propio juego; al quitarlo se quedan como vienen del origen'));H.add(A.ck_tex_anim);D.addWidget(H);F=A.sec_c=Section(_tr('Colisión'));A.cb_colision=QComboBox();A.cb_colision.addItems([_tr('portear la del origen'),_tr('solo aéreo con suelo de rescate'),_tr('sin colisión')]);F.add_layout(_fila(_tr('Modo'),A.cb_colision));A.sp_caras=QSpinBox();A.sp_caras.setRange(0,20000);A.sp_caras.setSingleStep(100);A.sp_caras.setValue(0);A.sp_caras.setSpecialValueText(_tr(T));F.add_layout(_fila(_tr('Caras'),A.sp_caras,_tr('Menos caras abren huecos por los que se cae el personaje')));A.ck_recorte=QCheckBox(_tr('Recortar la colisión por la barrera'));A.ck_recorte.setChecked(_A);A.ck_recorte.setToolTip(_tr('La barrera del mapa es redonda y la colisión llega cuadrada hasta las esquinas: lo de fuera se paga y nadie lo pisa'));F.add(A.ck_recorte);A.sp_margen_col=QSpinBox();A.sp_margen_col.setRange(0,1000);A.sp_margen_col.setSingleStep(50);A.sp_margen_col.setValue(0);F.add_layout(_fila(_tr('Margen tras la barrera'),A.sp_margen_col,_tr('Suelo que se conserva más allá del límite; a cero el borde queda justo donde acaba la barrera')));A.ck_estaticos=QCheckBox(_tr('Dar colisión a los objetos que no se destruyen'));A.ck_estaticos.setChecked(_A);A.ck_estaticos.setToolTip(_tr('Un objeto rompible del origen que no se convierte sigue viéndose en el mapa: sin esto se le atraviesa'));F.add(A.ck_estaticos);A.sp_caras_est=QSpinBox();A.sp_caras_est.setRange(0,500);A.sp_caras_est.setSingleStep(8);A.sp_caras_est.setValue(24);A.sp_caras_est.setSpecialValueText(_tr(T));F.add_layout(_fila(_tr('Caras por objeto sin destruir'),A.sp_caras_est,_tr('Solo tiene que ser macizo, no exacto: con pocas caras ya no se le atraviesa')));A.sp_lado=QSpinBox();A.sp_lado.setRange(3,12);A.sp_lado.setValue(3);F.add_layout(_fila(_tr('Lado de la rejilla'),A.sp_lado,_tr('Celdas grandes reparten menos copias de cada cara y ocupan menos')));D.addWidget(F);C=A.sec_e=Section(_tr('Efectos'));A.ck_agua=QCheckBox(_tr('Portear agua y lava'));A.ck_agua.setChecked(_A);C.add(A.ck_agua);A.cb_agua=QComboBox();A.cb_agua.addItems([_tr('portear la malla'),_tr('sustituir el mar por planos'),_tr('automático')]);C.add_layout(_fila(_tr('Modo de agua'),A.cb_agua,_tr('Sustituir el mar por dos planos cruzados solo encaja en mapas de mar abierto')));A.sp_vel=QDoubleSpinBox();A.sp_vel.setRange(.0,2e2);A.sp_vel.setDecimals(1);A.sp_vel.setValue(4e1);C.add_layout(_fila(_tr('Velocidad del agua'),A.sp_vel));A.ck_dobles=QCheckBox(_tr('Quitar caras dobles del agua'));C.add(A.ck_dobles);A.sp_tol=QSpinBox();A.sp_tol.setRange(-1,3);A.sp_tol.setValue(2);C.add_layout(_fila(_tr('Tolerancia de coincidencia'),A.sp_tol,_tr('Decimales que se comparan al buscar caras repetidas')));A.ck_separar=QCheckBox(_tr('Separar capas coplanares'));C.add(A.ck_separar);A.ck_particulas=QCheckBox(_tr('Portear partículas'));A.ck_particulas.setChecked(_A);C.add(A.ck_particulas);A.ck_lluvia=QCheckBox(_tr('Lluvia'));C.add(A.ck_lluvia);A.ck_salpica=QCheckBox(_tr('Portear salpicadura'));A.ck_salpica.setChecked(_A);C.add(A.ck_salpica);A.sp_opacidad=QSpinBox();A.sp_opacidad.setRange(5,100);A.sp_opacidad.setValue(100);A.sp_opacidad.setSuffix(' %');C.add_layout(_fila(_tr('Opacidad del agua'),A.sp_opacidad));A.ck_nubes=QCheckBox(_tr('Portear nubes'));A.ck_nubes.setChecked(_B);C.add(A.ck_nubes);A.sp_vel_nubes=QSpinBox();A.sp_vel_nubes.setRange(0,127);A.sp_vel_nubes.setValue(10);C.add_layout(_fila(_tr('Velocidad de las nubes'),A.sp_vel_nubes));A.sp_rep_nubes=QDoubleSpinBox();A.sp_rep_nubes.setRange(1.,8.);A.sp_rep_nubes.setDecimals(1);A.sp_rep_nubes.setSingleStep(.5);A.sp_rep_nubes.setValue(4.);A.sp_margen_nubes=QDoubleSpinBox();A.sp_margen_nubes.setRange(.3,1.);A.sp_margen_nubes.setDecimals(2);A.sp_margen_nubes.setSingleStep(.05);A.sp_margen_nubes.setValue(.8);C.add_layout(_fila(_tr('Radio del domo de nubes'),A.sp_margen_nubes,_tr('Fracción del radio del fondo; a 1.00 los dos coinciden y pelean en profundidad')));C.add_layout(_fila(_tr('Repeticiones de la nube'),A.sp_rep_nubes,_tr('El domo de BT3 trae una sola pasada de textura; los domos de TTT usan tres')));D.addWidget(C);E=Section(_tr('Ajustes del mapa'));A.ck_barrera=QCheckBox(_tr('Portear la textura de la barrera'));A.ck_barrera.setChecked(_A);E.add(A.ck_barrera);A.ck_mapd=QCheckBox(_tr('Portear luz, ambiente y agua del MAPD'));A.ck_mapd.setChecked(_A);E.add(A.ck_mapd);A.ck_spawns=QCheckBox(_tr('Repartir los puntos de aparición'));A.ck_spawns.setChecked(_A);E.add(A.ck_spawns);A.ck_limites=QCheckBox(_tr('Portear límites de combate'));A.ck_limites.setChecked(_A);E.add(A.ck_limites);A.ck_destruct=QCheckBox(_tr('Portear destructibles'));A.ck_destruct.setChecked(_A);A.ck_destruct.toggled.connect(A._sync_destruct);E.add(A.ck_destruct);A.lst_destruct=QListWidget();A.lst_destruct.setMaximumHeight(150);A.lst_destruct.itemChanged.connect(A._destruct_marcado);E.add(A.lst_destruct);A.ck_trozos_reales=QCheckBox(_tr('Portear los trozos originales'));A.ck_trozos_reales.setToolTip(_tr('Lleva los trozos tal cual están en el mapa de origen en vez de generarlos. Ocupa mucho más espacio.'));E.add(A.ck_trozos_reales);A.ck_col_destruct=QCheckBox(_tr('Usar la colisión propia de cada destructible'));A.ck_col_destruct.setChecked(_A);A.ck_col_destruct.setToolTip(_tr('El objeto se golpea con su forma real en vez de con una caja; si el origen no la trae se usa la caja igual'));E.add(A.ck_col_destruct);A.ck_camaras=QCheckBox(_tr('Portear cámaras'));A.ck_camaras.setChecked(_A);A.ck_camaras.setToolTip(_tr('Las tres cámaras de presentación del mapa: se copian tal cual'));E.add(A.ck_camaras);D.addWidget(E);A.progreso=QProgressBar();A.progreso.setRange(0,100);A.progreso.setTextVisible(_A);A.progreso.setVisible(_B);D.addWidget(A.progreso);A.btn_portear=QPushButton(_tr('Portear mapa…'));A.btn_portear.setObjectName('primary');A.btn_portear.setMinimumHeight(46);J=A.btn_portear.font();J.setPointSize(J.pointSize()+2);J.setBold(_A);A.btn_portear.setFont(J);A.btn_portear.clicked.connect(lambda:A.portear.emit(A.ajustes()));D.addWidget(A.btn_portear);A.btn_lote=QPushButton(_tr('Por lote…'));A.btn_lote.setToolTip(_tr('Portea varios mapas de golpe con estos mismos ajustes y el mismo receptor'));A.btn_lote.clicked.connect(lambda:A.portear_lote.emit(A.ajustes()));D.addWidget(A.btn_lote);D.addStretch(1)
		for P in(A.ck_cielo,A.ck_fondo,A.ck_fusion,A.ck_paleta,A.ck_tex_anim,A.ck_objetos,A.ck_escalonar,A.ck_despegar,A.ck_centro,A.ck_podar,A.ck_agua,A.ck_dobles,A.ck_separar,A.ck_mapd,A.ck_spawns,A.ck_limites,A.ck_destruct,A.ck_col_destruct,A.ck_recorte,A.ck_estaticos,A.ck_camaras,A.ck_particulas,A.ck_nubes,A.ck_lluvia,A.ck_salpica,A.ck_barrera,A.ck_trozos_reales):P.toggled.connect(A._emitir)
		for P in(A.sp_fusion,A.sp_malla,A.sp_tex,A.sp_caras,A.sp_lado,A.sp_tol,A.sp_opacidad,A.sp_vel_nubes,A.sp_grupo_obj,A.sp_frame_obj,A.sp_hueco,A.sp_poda,A.sp_margen_col,A.sp_caras_est):P.valueChanged.connect(A._emitir)
		A.sp_vel.valueChanged.connect(A._emitir);A.sp_rep_nubes.valueChanged.connect(A._emitir);A.sp_margen_nubes.valueChanged.connect(A._emitir);A.cb_division.currentIndexChanged.connect(A._emitir);A.cb_agua.currentIndexChanged.connect(A._emitir);A.cb_colision.currentIndexChanged.connect(A._emitir);A._cargar_presets()
	def take_view(B,widget):A=widget;B.view_home.insertWidget(0,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def set_formato(A,fmt):
		A.fmt=fmt;B=fmt in(formato.BT3,formato.TTT);A.btn_portear.setEnabled(B and A.receptor is not _C);A.btn_lote.setEnabled(B and A.receptor is not _C)
		if fmt==formato.BT3:A.cabecera.setText(_tr('Mapa de BT3 abierto: se porteará a TTT. Hace falta un mapa receptor de TTT.'))
		elif fmt==formato.TTT:A.cabecera.setText(_tr('Mapa de TTT abierto: se porteará a BT3. Hace falta un mapa receptor de BT3.'))
		else:A.cabecera.setText(_tr('Abre un mapa para portearlo.'))
		for C in(A.ck_cielo,A.ck_fondo,A.ck_fusion,A.sp_fusion,A.sp_malla,A.cb_division,A.sp_tex,A.ck_paleta,A.ck_tex_anim,A.cb_colision,A.sp_caras,A.sp_lado,A.ck_agua,A.ck_recorte,A.sp_margen_col,A.ck_estaticos,A.sp_caras_est,A.sp_vel,A.ck_dobles,A.sp_tol,A.ck_separar,A.ck_mapd,A.ck_spawns,A.ck_limites,A.ck_destruct,A.ck_col_destruct,A.ck_barrera,A.ck_camaras,A.ck_particulas,A.ck_nubes,A.ck_lluvia,A.ck_salpica,A.cb_agua,A.sp_opacidad,A.sp_vel_nubes,A.sp_rep_nubes,A.sp_margen_nubes,A.ck_objetos,A.ck_escalonar,A.ck_despegar,A.ck_centro,A.ck_podar,A.sp_grupo_obj,A.sp_frame_obj,A.btn_abrir):C.setEnabled(B)
		A._aplicar_destino(fmt)
	SOLO_TTT=_n,_o,_p,_q,_r,_s,_t,_u,_v,_w,_x,_y,'cb_colision',_z,_A0,_A1,_A2,'cb_division','sp_tex',_A3,_A4,_A5;AVANZADO='ck_cielo',_A6,'sp_grupo_obj','sp_frame_obj','ck_escalonar','sp_hueco','sp_margen_col','sp_vel','cb_agua',_A7,'sp_tol','sp_lado',_A8,_A9,_AA,'ck_recorte','ck_estaticos','ck_barrera','ck_mapd','ck_limites','ck_col_destruct'
	def _aplicar_destino(A,fmt):
		B=fmt==formato.TTT;A.sec_pre.setVisible(not B)
		if B and not A._a_bt3:A._antes_bt3=A.ajustes();A.aplicar(PRESETS_FIJOS[_l])
		elif not B and A._a_bt3:A.aplicar(A._antes_bt3);A._antes_bt3=_C
		A._a_bt3=B
		for D in A.AVANZADO:
			C=getattr(A,D,_C)
			if C is not _C:_mostrar(C,_B)
		for D in A.SOLO_TTT:
			C=getattr(A,D,_C)
			if C is not _C:_mostrar(C,not B)
		for E in(A.sec_t,A.sec_e):
			if E is not _C:E.setVisible(not B)
		A.sec_c.setVisible(not B);A._sync_destruct()
	NUMEROS=_F,_G,_H,_J,_K,_L,_e,_f,_g,_h;CASILLAS={_M:_n,_N:'ck_fusion',_O:_q,_P:_o,_Q:_s,_R:_A3,_S:_A4,_T:_t,_U:_u,_V:_v,_W:_w,_X:_x,_Y:_y,_Z:'ck_destruct',_a:_A5,_b:_A2,_c:_A1};CAMPOS={_F:_A6,_G:_r,_H:_p,_J:'sp_tex',_K:_z,_L:_A0,_e:_A8,_f:_A9,_g:_AA,_h:_A7};CLAVE_PRESETS='port/presets'
	def _cargar_presets(A):
		import json;from PyQt5.QtCore import QSettings as C
		try:B=json.loads(C().value(A.CLAVE_PRESETS,'')or'{}')
		except Exception:B={}
		A._presets=dict(PRESETS_FIJOS);A._presets.update({A:B for(A,B)in B.items()if A not in PRESETS_FIJOS});A.cb_preset.blockSignals(_A);A.cb_preset.clear();A.cb_preset.addItems(list(A._presets));A.cb_preset.setCurrentIndex(1);A.cb_preset.blockSignals(_B);A._sync_preset()
	def presets_propios(A):return{A:B for(A,B)in getattr(A,'_presets',{}).items()if A not in PRESETS_FIJOS}
	def _guardar_presets(A):import json;from PyQt5.QtCore import QSettings as B;B().setValue(A.CLAVE_PRESETS,json.dumps(A.presets_propios()))
	def _sync_preset(A):A.btn_menos.setEnabled(A.cb_preset.currentText()not in PRESETS_FIJOS)
	def _preset_elegido(A,_i):A._sync_preset();A.aplicar(A._presets.get(A.cb_preset.currentText()))
	def _preset_guardar(A):
		B,C=QInputDialog.getText(A,_tr('Nuevo preajuste'),_tr('Nombre'));B=(B or'').strip()
		if not C or not B or B in PRESETS_FIJOS:return
		A._presets[B]=A.ajustes();A.cb_preset.blockSignals(_A)
		if A.cb_preset.findText(B)<0:A.cb_preset.addItem(B)
		A.cb_preset.setCurrentIndex(A.cb_preset.findText(B));A.cb_preset.blockSignals(_B);A._sync_preset();A._guardar_presets()
	def _preset_borrar(A):
		B=A.cb_preset.currentText()
		if B in PRESETS_FIJOS:return
		A._presets.pop(B,_C);A.cb_preset.removeItem(A.cb_preset.currentIndex());A._sync_preset();A._guardar_presets()
	def aplicar(B,ajustes):
		A=ajustes
		if not A:return
		for(clave,D)in B.CASILLAS.items():
			if clave in A:getattr(B,D).setChecked(bool(A[clave]))
		for(clave,D)in B.CAMPOS.items():
			if clave not in A:continue
			E=getattr(B,D);E.setValue(A[clave]if isinstance(E,QDoubleSpinBox)else int(A[clave]))
		if _I in A:B.cb_division.setCurrentIndex(max(0,int(A[_I]).bit_length()-1))
		if _D in A:
			C=_d,'aereo','ninguna'
			if A[_D]in C:B.cb_colision.setCurrentIndex(C.index(A[_D]))
		if _E in A:
			C=_k,_i,_j
			if A[_E]in C:B.cb_agua.setCurrentIndex(C.index(A[_E]))
		B._emitir()
	def set_destructibles(A,catalogo):
		D='index';A._catalogo=list(catalogo or());A.lst_destruct.blockSignals(_A);A.lst_destruct.clear()
		for B in A._catalogo:C=QListWidgetItem(_tr('Destructible {0} · {1} partes').format(B[D]+1,B.get('partes',0)));C.setCheckState(Qt.Checked);C.setData(Qt.UserRole,int(B[D]));A.lst_destruct.addItem(C)
		A.lst_destruct.blockSignals(_B);A._sync_destruct()
	def _sync_destruct(A):B=bool(getattr(A,'_catalogo',()));A.lst_destruct.setVisible(B and A.ck_destruct.isChecked());A.resaltar_destruct.emit(A.destructibles_elegidos())
	def destructibles_elegidos(A):
		if not A.ck_destruct.isChecked():return[]
		B=[]
		for D in range(A.lst_destruct.count()):
			C=A.lst_destruct.item(D)
			if C.checkState()==Qt.Checked:B.append(int(C.data(Qt.UserRole)))
		return B
	def _destruct_marcado(A,_item):A.resaltar_destruct.emit(A.destructibles_elegidos());A._emitir()
	def set_receptor(A,nombre,disponible=_A):B=nombre;A.receptor=B;A.lbl_receptor.setText(B or _tr(_m));A.btn_quitar.setEnabled(bool(B));C=bool(B)and disponible and A.fmt in(formato.BT3,formato.TTT);A.btn_portear.setEnabled(C);A.btn_lote.setEnabled(C)
	def set_progreso(A,n,texto=''):
		B=texto
		if n is _C:A.progreso.setVisible(_B);A.btn_portear.setEnabled(_A);A.btn_lote.setEnabled(_A);return
		A.progreso.setVisible(_A);A.progreso.setValue(max(0,min(100,int(n))));A.progreso.setFormat(f"{int(n)} %  {B}"if B else'%p %');A.btn_portear.setEnabled(_B);A.btn_lote.setEnabled(_B)
	def set_presupuesto(A,info):0
	def ajustes(A):B=_d,'aereo','ninguna';return{_M:A.ck_fondo.isChecked(),_N:A.ck_fusion.isChecked(),_F:A.sp_fusion.value(),_G:A.sp_malla.value(),_O:A.ck_centro.isChecked(),_P:A.ck_podar.isChecked(),_H:float(A.sp_poda.value()),_Q:A.ck_objetos.isChecked(),'grupo_objetos':A.sp_grupo_obj.value(),'frame_objetos':A.sp_frame_obj.value(),'escalonar_objetos':A.ck_escalonar.isChecked(),'despegar':A.ck_despegar.isChecked(),'hueco_calcos':A.sp_hueco.value(),_I:1<<A.cb_division.currentIndex(),_J:A.sp_tex.value(),_R:A.ck_paleta.isChecked(),_S:A.ck_tex_anim.isChecked(),_D:B[A.cb_colision.currentIndex()],_K:A.sp_caras.value(),'lado':A.sp_lado.value(),'recortar_colision':_A,'margen_colision':float(A.sp_margen_col.value()),'colision_estaticos':_A,_L:A.sp_caras_est.value(),_T:A.ck_agua.isChecked(),'velocidad_agua':A.sp_vel.value(),_E:(_k,_i,_j)[A.cb_agua.currentIndex()],_U:A.ck_dobles.isChecked(),'tolerancia':A.sp_tol.value(),'separar_capas':A.ck_separar.isChecked(),_V:A.ck_particulas.isChecked(),_W:A.ck_nubes.isChecked(),_e:A.sp_vel_nubes.value(),_f:A.sp_rep_nubes.value(),_g:A.sp_margen_nubes.value(),_h:A.sp_opacidad.value(),_X:A.ck_lluvia.isChecked(),_Y:A.ck_salpica.isChecked(),'mapd':_A,_c:A.ck_spawns.isChecked(),'limites':_A,_Z:A.ck_destruct.isChecked(),'colision_destruct':_A,_a:A.ck_trozos_reales.isChecked(),_b:A.ck_camaras.isChecked(),'barrera':_A,'destructibles_elegidos':A.destructibles_elegidos()}
	def _emitir(A):
		if not A._cargando:A.ajustes_cambiados.emit(A.ajustes())
