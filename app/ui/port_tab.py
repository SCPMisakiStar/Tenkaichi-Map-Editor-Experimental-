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
	B=tip;A=widget;row=QHBoxLayout();row.setContentsMargins(0,0,0,0);lab=QLabel(etiqueta);lab.setStyleSheet(f"color: {DIM};")
	if B:lab.setToolTip(B);A.setToolTip(B)
	row.addWidget(lab);row.addWidget(A,1);A._etiqueta=lab;return row
def _mostrar(widget,visible):
	A=widget;lab=getattr(A,'_etiqueta',_C)
	if lab is not _C:lab.setVisible(visible)
	A.setVisible(visible)
PRESETS_FIJOS={'Optimizado':{_M:_A,_N:_A,_F:640,_G:700,_O:_A,_P:_A,_H:25e1,_Q:_B,_I:4,_J:260,_R:_A,_S:_A,_D:_d,_K:3000,_L:24,_T:_A,_E:_i,_U:_A,_V:_B,_W:_B,_X:_B,_Y:_B,_Z:_A,_a:_B,_b:_A,_c:_A},'Moderado':{_M:_A,_N:_A,_F:640,_G:0,_O:_A,_P:_B,_H:25e1,_Q:_A,_I:2,_J:0,_R:_B,_S:_A,_D:_d,_K:0,_L:24,_T:_A,_E:_j,_U:_A,_V:_A,_W:_B,_X:_A,_Y:_A,_Z:_A,_a:_B,_b:_A,_c:_A},_l:{_M:_B,_N:_A,_F:4096,_G:0,_O:_B,_P:_B,_H:25e1,_Q:_A,_I:1,_J:0,_R:_B,_S:_A,_D:_d,_K:0,_L:0,_T:_A,_E:_k,_U:_B,_V:_A,_W:_B,_X:_A,_Y:_A,_Z:_A,_a:_A,_b:_A,_c:_A,_e:10,_f:8.,_g:1.,_h:100}}
class PortTab(QWidget):
	abrir_receptor=pyqtSignal();cerrar_receptor=pyqtSignal();resaltar_destruct=pyqtSignal(list);portear_lote=pyqtSignal(dict);portear=pyqtSignal(dict);ajustes_cambiados=pyqtSignal(dict)
	def __init__(self,parent=_C):
		Q='todas';P=' KB';super().__init__(parent);self._cargando=_B;self.fmt=formato.TTT;self.receptor=_C;I=QHBoxLayout(self);I.setContentsMargins(0,8,0,0);I.setSpacing(8);self.split=QSplitter(Qt.Horizontal);J=QFrame();J.setObjectName('panel');K=QVBoxLayout(J);K.setContentsMargins(6,6,6,6);K.setSpacing(6);self.view_home=K;self.split.addWidget(J);F=QScrollArea();F.setWidgetResizable(_A);F.setFrameShape(QFrame.NoFrame);F.setFixedWidth(ANCHO_PANEL);N=QWidget();C=QVBoxLayout(N);C.setContentsMargins(6,6,6,6);C.setSpacing(8);F.setWidget(N);self.split.addWidget(F);I.addWidget(self.split,1);self._catalogo=[];self._a_bt3=_B;self._antes_bt3=_C;self.cabecera=QLabel();self.cabecera.setWordWrap(_A);self.cabecera.setStyleSheet(f"color: {GOLD};");C.addWidget(self.cabecera);O=self.sec_pre=Section(_tr('Preajuste'));H=QHBoxLayout();self.cb_preset=QComboBox();self.cb_preset.currentIndexChanged.connect(self._preset_elegido);H.addWidget(self.cb_preset,1);self.btn_mas=QPushButton('+');self.btn_mas.setFixedWidth(44);self.btn_mas.setMinimumHeight(28);self.btn_mas.setToolTip(_tr('Guardar los ajustes actuales como preajuste'));self.btn_mas.clicked.connect(self._preset_guardar);H.addWidget(self.btn_mas);self.btn_menos=QPushButton('−');self.btn_menos.setFixedWidth(44);self.btn_menos.setMinimumHeight(28);self.btn_menos.setToolTip(_tr('Borrar el preajuste elegido'));self.btn_menos.clicked.connect(self._preset_borrar);H.addWidget(self.btn_menos);O.add_layout(H);C.addWidget(O);L=Section(_tr('Mapa receptor'));self.lbl_receptor=QLabel(_tr(_m));self.lbl_receptor.setWordWrap(_A);self.lbl_receptor.setStyleSheet(f"color: {DIM};");L.add(self.lbl_receptor);M=QHBoxLayout();self.btn_abrir=QPushButton(_tr('Abrir receptor…'));self.btn_abrir.clicked.connect(self.abrir_receptor.emit);self.btn_quitar=QPushButton(_tr('Quitar'));self.btn_quitar.clicked.connect(self.cerrar_receptor.emit);M.addWidget(self.btn_abrir,1);M.addWidget(self.btn_quitar);L.add_layout(M);C.addWidget(L);A=Section(_tr('Geometría'));self.ck_cielo=QCheckBox(_tr('Ajustar escala de cielo'));self.ck_cielo.setChecked(_A);A.add(self.ck_cielo);self.ck_fondo=QCheckBox(_tr('Fondo sólido'));self.ck_fondo.setChecked(_A);A.add(self.ck_fondo);self.ck_fusion=QCheckBox(_tr('Fusionar partes vecinas'));self.ck_fusion.setChecked(_A);A.add(self.ck_fusion);self.sp_fusion=QSpinBox();self.sp_fusion.setRange(64,4096);self.sp_fusion.setValue(640);A.add_layout(_fila(_tr('Vértices por parte'),self.sp_fusion,_tr('Menos partes ahorran bytes pero el juego descarta geometría con menos precisión')));self.sp_malla=QSpinBox();self.sp_malla.setRange(0,2000);self.sp_malla.setSingleStep(10);self.sp_malla.setSuffix(P);self.sp_malla.setSpecialValueText(_tr('sin recortar'));self.ck_podar=QCheckBox(_tr('Cielo simplificado'));self.ck_podar.setChecked(_A);self.ck_podar.setToolTip(_tr('Elimina las piezas pequeñas que quedan fuera de la barrera en vez de reducir la malla del escenario'));A.add(self.ck_podar);self.sp_poda=QSpinBox();self.sp_poda.setRange(50,2000);self.sp_poda.setSingleStep(50);self.sp_poda.setValue(250);A.add_layout(_fila(_tr('Tamaño máximo a quitar'),self.sp_poda,_tr('Solo se quitan piezas más chicas que esto; subirlo se lleva islas y montañas de fondo')));self.ck_centro=QCheckBox(_tr('Optimización de malla inteligente'));self.ck_centro.setChecked(_A);self.ck_centro.setToolTip(_tr('Reduce primero lo que queda fuera de la barrera y deja el centro casi intacto'));A.add(self.ck_centro);A.add_layout(_fila(_tr('Tope de malla'),self.sp_malla,_tr('Reducir la malla es lo que más se nota: déjalo sin recortar mientras quepa')));self.ck_objetos=QCheckBox(_tr('Objetos animados'));self.ck_objetos.setChecked(_A);self.ck_objetos.setToolTip(_tr('TTT no tiene objetos con huesos: se congelan en un fotograma y pasan a ser partes normales'));A.add(self.ck_objetos);self.sp_grupo_obj=QSpinBox();self.sp_grupo_obj.setRange(1,5);self.sp_grupo_obj.setValue(2);A.add_layout(_fila(_tr('Grupo de los objetos'),self.sp_grupo_obj,_tr('Los grupos altos dibujan con mezcla y vuelven translúcido lo que se meta en ellos')));self.sp_frame_obj=QSpinBox();self.sp_frame_obj.setRange(0,999);self.sp_frame_obj.setValue(0);A.add_layout(_fila(_tr('Fotograma congelado'),self.sp_frame_obj,_tr('Pose en la que quedan los objetos; si en el 0 se solapan, prueba otro')));self.ck_escalonar=QCheckBox(_tr('Repartir las poses entre copias'));self.ck_escalonar.setChecked(_A);self.ck_escalonar.setToolTip(_tr('Cada copia del mismo objeto se congela en un fotograma distinto para que no se vean clonadas'));A.add(self.ck_escalonar);self.ck_despegar=QCheckBox(_tr('Separar las capas del suelo'));self.ck_despegar.setChecked(_A);self.ck_despegar.setToolTip(_tr('Sombras y manchas de suelo quedan a una altura fija sobre el terreno en vez de pelearse con él'));A.add(self.ck_despegar);self.sp_hueco=QSpinBox();self.sp_hueco.setRange(1,8);self.sp_hueco.setValue(2);A.add_layout(_fila(_tr('Altura de separación'),self.sp_hueco,_tr('En pasos del juego; si alguna capa sigue parpadeando, súbelo')));C.addWidget(A);G=self.sec_t=Section(_tr('Texturas'));self.cb_division=QComboBox();self.cb_division.addItems([_tr('tamaño original'),_tr('la mitad'),_tr('un cuarto'),_tr('un octavo')]);self.cb_division.setCurrentIndex(0);G.add_layout(_fila(_tr('Reducción'),self.cb_division));self.sp_tex=QSpinBox();self.sp_tex.setRange(0,1000);self.sp_tex.setSingleStep(10);self.sp_tex.setSuffix(P);self.sp_tex.setSpecialValueText(_tr('sin tope'));G.add_layout(_fila(_tr('Tope de texturas'),self.sp_tex));self.ck_paleta=QCheckBox(_tr('Bajar paletas si no cabe'));self.ck_paleta.setChecked(_A);G.add(self.ck_paleta);self.ck_tex_anim=QCheckBox(_tr('Adaptar las texturas animadas'));self.ck_tex_anim.setChecked(_A);self.ck_tex_anim.setToolTip(_tr('Nubes y agua a 16 colores y 128 px, como las de los mapas del propio juego; al quitarlo se quedan como vienen del origen'));G.add(self.ck_tex_anim);C.addWidget(G);E=self.sec_c=Section(_tr('Colisión'));self.cb_colision=QComboBox();self.cb_colision.addItems([_tr('portear la del origen'),_tr('solo aéreo con suelo de rescate'),_tr('sin colisión')]);E.add_layout(_fila(_tr('Modo'),self.cb_colision));self.sp_caras=QSpinBox();self.sp_caras.setRange(0,20000);self.sp_caras.setSingleStep(100);self.sp_caras.setValue(0);self.sp_caras.setSpecialValueText(_tr(Q));E.add_layout(_fila(_tr('Caras'),self.sp_caras,_tr('Menos caras abren huecos por los que se cae el personaje')));self.ck_recorte=QCheckBox(_tr('Recortar la colisión por la barrera'));self.ck_recorte.setChecked(_A);self.ck_recorte.setToolTip(_tr('La barrera del mapa es redonda y la colisión llega cuadrada hasta las esquinas: lo de fuera se paga y nadie lo pisa'));E.add(self.ck_recorte);self.sp_margen_col=QSpinBox();self.sp_margen_col.setRange(0,1000);self.sp_margen_col.setSingleStep(50);self.sp_margen_col.setValue(0);E.add_layout(_fila(_tr('Margen tras la barrera'),self.sp_margen_col,_tr('Suelo que se conserva más allá del límite; a cero el borde queda justo donde acaba la barrera')));self.ck_estaticos=QCheckBox(_tr('Dar colisión a los objetos que no se destruyen'));self.ck_estaticos.setChecked(_A);self.ck_estaticos.setToolTip(_tr('Un objeto rompible del origen que no se convierte sigue viéndose en el mapa: sin esto se le atraviesa'));E.add(self.ck_estaticos);self.sp_caras_est=QSpinBox();self.sp_caras_est.setRange(0,500);self.sp_caras_est.setSingleStep(8);self.sp_caras_est.setValue(24);self.sp_caras_est.setSpecialValueText(_tr(Q));E.add_layout(_fila(_tr('Caras por objeto sin destruir'),self.sp_caras_est,_tr('Solo tiene que ser macizo, no exacto: con pocas caras ya no se le atraviesa')));self.sp_lado=QSpinBox();self.sp_lado.setRange(3,12);self.sp_lado.setValue(3);E.add_layout(_fila(_tr('Lado de la rejilla'),self.sp_lado,_tr('Celdas grandes reparten menos copias de cada cara y ocupan menos')));C.addWidget(E);B=self.sec_e=Section(_tr('Efectos'));self.ck_agua=QCheckBox(_tr('Portear agua y lava'));self.ck_agua.setChecked(_A);B.add(self.ck_agua);self.cb_agua=QComboBox();self.cb_agua.addItems([_tr('portear la malla'),_tr('sustituir el mar por planos'),_tr('automático')]);B.add_layout(_fila(_tr('Modo de agua'),self.cb_agua,_tr('Sustituir el mar por dos planos cruzados solo encaja en mapas de mar abierto')));self.sp_vel=QDoubleSpinBox();self.sp_vel.setRange(.0,2e2);self.sp_vel.setDecimals(1);self.sp_vel.setValue(4e1);B.add_layout(_fila(_tr('Velocidad del agua'),self.sp_vel));self.ck_dobles=QCheckBox(_tr('Quitar caras dobles del agua'));B.add(self.ck_dobles);self.sp_tol=QSpinBox();self.sp_tol.setRange(-1,3);self.sp_tol.setValue(2);B.add_layout(_fila(_tr('Tolerancia de coincidencia'),self.sp_tol,_tr('Decimales que se comparan al buscar caras repetidas')));self.ck_separar=QCheckBox(_tr('Separar capas coplanares'));B.add(self.ck_separar);self.ck_particulas=QCheckBox(_tr('Portear partículas'));self.ck_particulas.setChecked(_A);B.add(self.ck_particulas);self.ck_lluvia=QCheckBox(_tr('Lluvia'));B.add(self.ck_lluvia);self.ck_salpica=QCheckBox(_tr('Portear salpicadura'));self.ck_salpica.setChecked(_A);B.add(self.ck_salpica);self.sp_opacidad=QSpinBox();self.sp_opacidad.setRange(5,100);self.sp_opacidad.setValue(100);self.sp_opacidad.setSuffix(' %');B.add_layout(_fila(_tr('Opacidad del agua'),self.sp_opacidad));self.ck_nubes=QCheckBox(_tr('Portear nubes'));self.ck_nubes.setChecked(_B);B.add(self.ck_nubes);self.sp_vel_nubes=QSpinBox();self.sp_vel_nubes.setRange(0,127);self.sp_vel_nubes.setValue(10);B.add_layout(_fila(_tr('Velocidad de las nubes'),self.sp_vel_nubes));self.sp_rep_nubes=QDoubleSpinBox();self.sp_rep_nubes.setRange(1.,8.);self.sp_rep_nubes.setDecimals(1);self.sp_rep_nubes.setSingleStep(.5);self.sp_rep_nubes.setValue(4.);self.sp_margen_nubes=QDoubleSpinBox();self.sp_margen_nubes.setRange(.3,1.);self.sp_margen_nubes.setDecimals(2);self.sp_margen_nubes.setSingleStep(.05);self.sp_margen_nubes.setValue(.8);B.add_layout(_fila(_tr('Radio del domo de nubes'),self.sp_margen_nubes,_tr('Fracción del radio del fondo; a 1.00 los dos coinciden y pelean en profundidad')));B.add_layout(_fila(_tr('Repeticiones de la nube'),self.sp_rep_nubes,_tr('El domo de BT3 trae una sola pasada de textura; los domos de TTT usan tres')));C.addWidget(B);D=Section(_tr('Ajustes del mapa'));self.ck_barrera=QCheckBox(_tr('Portear la textura de la barrera'));self.ck_barrera.setChecked(_A);D.add(self.ck_barrera);self.ck_mapd=QCheckBox(_tr('Portear luz, ambiente y agua del MAPD'));self.ck_mapd.setChecked(_A);D.add(self.ck_mapd);self.ck_spawns=QCheckBox(_tr('Repartir los puntos de aparición'));self.ck_spawns.setChecked(_A);D.add(self.ck_spawns);self.ck_limites=QCheckBox(_tr('Portear límites de combate'));self.ck_limites.setChecked(_A);D.add(self.ck_limites);self.ck_destruct=QCheckBox(_tr('Portear destructibles'));self.ck_destruct.setChecked(_A);self.ck_destruct.toggled.connect(self._sync_destruct);D.add(self.ck_destruct);self.lst_destruct=QListWidget();self.lst_destruct.setMaximumHeight(150);self.lst_destruct.itemChanged.connect(self._destruct_marcado);D.add(self.lst_destruct);self.ck_trozos_reales=QCheckBox(_tr('Portear los trozos originales'));self.ck_trozos_reales.setToolTip(_tr('Lleva los trozos tal cual están en el mapa de origen en vez de generarlos. Ocupa mucho más espacio.'));D.add(self.ck_trozos_reales);self.ck_col_destruct=QCheckBox(_tr('Usar la colisión propia de cada destructible'));self.ck_col_destruct.setChecked(_A);self.ck_col_destruct.setToolTip(_tr('El objeto se golpea con su forma real en vez de con una caja; si el origen no la trae se usa la caja igual'));D.add(self.ck_col_destruct);self.ck_camaras=QCheckBox(_tr('Portear cámaras'));self.ck_camaras.setChecked(_A);self.ck_camaras.setToolTip(_tr('Las tres cámaras de presentación del mapa: se copian tal cual'));D.add(self.ck_camaras);C.addWidget(D);self.progreso=QProgressBar();self.progreso.setRange(0,100);self.progreso.setTextVisible(_A);self.progreso.setVisible(_B);C.addWidget(self.progreso);self.btn_portear=QPushButton(_tr('Portear mapa…'));self.btn_portear.setObjectName('primary');self.btn_portear.setMinimumHeight(46);f=self.btn_portear.font();f.setPointSize(f.pointSize()+2);f.setBold(_A);self.btn_portear.setFont(f);self.btn_portear.clicked.connect(lambda:self.portear.emit(self.ajustes()));C.addWidget(self.btn_portear);self.btn_lote=QPushButton(_tr('Por lote…'));self.btn_lote.setToolTip(_tr('Portea varios mapas de golpe con estos mismos ajustes y el mismo receptor'));self.btn_lote.clicked.connect(lambda:self.portear_lote.emit(self.ajustes()));C.addWidget(self.btn_lote);C.addStretch(1)
		for w in(self.ck_cielo,self.ck_fondo,self.ck_fusion,self.ck_paleta,self.ck_tex_anim,self.ck_objetos,self.ck_escalonar,self.ck_despegar,self.ck_centro,self.ck_podar,self.ck_agua,self.ck_dobles,self.ck_separar,self.ck_mapd,self.ck_spawns,self.ck_limites,self.ck_destruct,self.ck_col_destruct,self.ck_recorte,self.ck_estaticos,self.ck_camaras,self.ck_particulas,self.ck_nubes,self.ck_lluvia,self.ck_salpica,self.ck_barrera,self.ck_trozos_reales):w.toggled.connect(self._emitir)
		for w in(self.sp_fusion,self.sp_malla,self.sp_tex,self.sp_caras,self.sp_lado,self.sp_tol,self.sp_opacidad,self.sp_vel_nubes,self.sp_grupo_obj,self.sp_frame_obj,self.sp_hueco,self.sp_poda,self.sp_margen_col,self.sp_caras_est):w.valueChanged.connect(self._emitir)
		self.sp_vel.valueChanged.connect(self._emitir);self.sp_rep_nubes.valueChanged.connect(self._emitir);self.sp_margen_nubes.valueChanged.connect(self._emitir);self.cb_division.currentIndexChanged.connect(self._emitir);self.cb_agua.currentIndexChanged.connect(self._emitir);self.cb_colision.currentIndexChanged.connect(self._emitir);self._cargar_presets()
	def take_view(self,widget):A=widget;self.view_home.insertWidget(0,A);A.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Expanding)
	def set_formato(self,fmt):
		self.fmt=fmt;A=fmt in(formato.BT3,formato.TTT);self.btn_portear.setEnabled(A and self.receptor is not _C);self.btn_lote.setEnabled(A and self.receptor is not _C)
		if fmt==formato.BT3:self.cabecera.setText(_tr('Mapa de BT3 abierto: se porteará a TTT. Hace falta un mapa receptor de TTT.'))
		elif fmt==formato.TTT:self.cabecera.setText(_tr('Mapa de TTT abierto: se porteará a BT3. Hace falta un mapa receptor de BT3.'))
		else:self.cabecera.setText(_tr('Abre un mapa para portearlo.'))
		for w in(self.ck_cielo,self.ck_fondo,self.ck_fusion,self.sp_fusion,self.sp_malla,self.cb_division,self.sp_tex,self.ck_paleta,self.ck_tex_anim,self.cb_colision,self.sp_caras,self.sp_lado,self.ck_agua,self.ck_recorte,self.sp_margen_col,self.ck_estaticos,self.sp_caras_est,self.sp_vel,self.ck_dobles,self.sp_tol,self.ck_separar,self.ck_mapd,self.ck_spawns,self.ck_limites,self.ck_destruct,self.ck_col_destruct,self.ck_barrera,self.ck_camaras,self.ck_particulas,self.ck_nubes,self.ck_lluvia,self.ck_salpica,self.cb_agua,self.sp_opacidad,self.sp_vel_nubes,self.sp_rep_nubes,self.sp_margen_nubes,self.ck_objetos,self.ck_escalonar,self.ck_despegar,self.ck_centro,self.ck_podar,self.sp_grupo_obj,self.sp_frame_obj,self.btn_abrir):w.setEnabled(A)
		self._aplicar_destino(fmt)
	SOLO_TTT=_n,_o,_p,_q,_r,_s,_t,_u,_v,_w,_x,_y,'cb_colision',_z,_A0,_A1,_A2,'cb_division','sp_tex',_A3,_A4,_A5;AVANZADO='ck_cielo',_A6,'sp_grupo_obj','sp_frame_obj','ck_escalonar','sp_hueco','sp_margen_col','sp_vel','cb_agua',_A7,'sp_tol','sp_lado',_A8,_A9,_AA,'ck_recorte','ck_estaticos','ck_barrera','ck_mapd','ck_limites','ck_col_destruct'
	def _aplicar_destino(self,fmt):
		A=fmt==formato.TTT;self.sec_pre.setVisible(not A)
		if A and not self._a_bt3:self._antes_bt3=self.ajustes();self.aplicar(PRESETS_FIJOS[_l])
		elif not A and self._a_bt3:self.aplicar(self._antes_bt3);self._antes_bt3=_C
		self._a_bt3=A
		for n in self.AVANZADO:
			w=getattr(self,n,_C)
			if w is not _C:_mostrar(w,_B)
		for n in self.SOLO_TTT:
			w=getattr(self,n,_C)
			if w is not _C:_mostrar(w,not A)
		for B in(self.sec_t,self.sec_e):
			if B is not _C:B.setVisible(not A)
		self.sec_c.setVisible(not A);self._sync_destruct()
	NUMEROS=_F,_G,_H,_J,_K,_L,_e,_f,_g,_h;CASILLAS={_M:_n,_N:'ck_fusion',_O:_q,_P:_o,_Q:_s,_R:_A3,_S:_A4,_T:_t,_U:_u,_V:_v,_W:_w,_X:_x,_Y:_y,_Z:'ck_destruct',_a:_A5,_b:_A2,_c:_A1};CAMPOS={_F:_A6,_G:_r,_H:_p,_J:'sp_tex',_K:_z,_L:_A0,_e:_A8,_f:_A9,_g:_AA,_h:_A7};CLAVE_PRESETS='port/presets'
	def _cargar_presets(self):
		import json;from PyQt5.QtCore import QSettings as B
		try:A=json.loads(B().value(self.CLAVE_PRESETS,'')or'{}')
		except Exception:A={}
		self._presets=dict(PRESETS_FIJOS);self._presets.update({k:v for(k,v)in A.items()if k not in PRESETS_FIJOS});self.cb_preset.blockSignals(_A);self.cb_preset.clear();self.cb_preset.addItems(list(self._presets));self.cb_preset.setCurrentIndex(1);self.cb_preset.blockSignals(_B);self._sync_preset()
	def presets_propios(self):return{k:v for(k,v)in getattr(self,'_presets',{}).items()if k not in PRESETS_FIJOS}
	def _guardar_presets(self):import json;from PyQt5.QtCore import QSettings as A;A().setValue(self.CLAVE_PRESETS,json.dumps(self.presets_propios()))
	def _sync_preset(self):self.btn_menos.setEnabled(self.cb_preset.currentText()not in PRESETS_FIJOS)
	def _preset_elegido(self,_i):self._sync_preset();self.aplicar(self._presets.get(self.cb_preset.currentText()))
	def _preset_guardar(self):
		A,B=QInputDialog.getText(self,_tr('Nuevo preajuste'),_tr('Nombre'));A=(A or'').strip()
		if not B or not A or A in PRESETS_FIJOS:return
		self._presets[A]=self.ajustes();self.cb_preset.blockSignals(_A)
		if self.cb_preset.findText(A)<0:self.cb_preset.addItem(A)
		self.cb_preset.setCurrentIndex(self.cb_preset.findText(A));self.cb_preset.blockSignals(_B);self._sync_preset();self._guardar_presets()
	def _preset_borrar(self):
		A=self.cb_preset.currentText()
		if A in PRESETS_FIJOS:return
		self._presets.pop(A,_C);self.cb_preset.removeItem(self.cb_preset.currentIndex());self._sync_preset();self._guardar_presets()
	def aplicar(self,ajustes):
		A=ajustes
		if not A:return
		for(clave,C)in self.CASILLAS.items():
			if clave in A:getattr(self,C).setChecked(bool(A[clave]))
		for(clave,C)in self.CAMPOS.items():
			if clave not in A:continue
			w=getattr(self,C);w.setValue(A[clave]if isinstance(w,QDoubleSpinBox)else int(A[clave]))
		if _I in A:self.cb_division.setCurrentIndex(max(0,int(A[_I]).bit_length()-1))
		if _D in A:
			B=_d,'aereo','ninguna'
			if A[_D]in B:self.cb_colision.setCurrentIndex(B.index(A[_D]))
		if _E in A:
			B=_k,_i,_j
			if A[_E]in B:self.cb_agua.setCurrentIndex(B.index(A[_E]))
		self._emitir()
	def set_destructibles(self,catalogo):
		B='index';self._catalogo=list(catalogo or());self.lst_destruct.blockSignals(_A);self.lst_destruct.clear()
		for A in self._catalogo:it=QListWidgetItem(_tr('Destructible {0} · {1} partes').format(A[B]+1,A.get('partes',0)));it.setCheckState(Qt.Checked);it.setData(Qt.UserRole,int(A[B]));self.lst_destruct.addItem(it)
		self.lst_destruct.blockSignals(_B);self._sync_destruct()
	def _sync_destruct(self):A=bool(getattr(self,'_catalogo',()));self.lst_destruct.setVisible(A and self.ck_destruct.isChecked());self.resaltar_destruct.emit(self.destructibles_elegidos())
	def destructibles_elegidos(self):
		if not self.ck_destruct.isChecked():return[]
		A=[]
		for i in range(self.lst_destruct.count()):
			it=self.lst_destruct.item(i)
			if it.checkState()==Qt.Checked:A.append(int(it.data(Qt.UserRole)))
		return A
	def _destruct_marcado(self,_item):self.resaltar_destruct.emit(self.destructibles_elegidos());self._emitir()
	def set_receptor(self,nombre,disponible=_A):A=nombre;self.receptor=A;self.lbl_receptor.setText(A or _tr(_m));self.btn_quitar.setEnabled(bool(A));B=bool(A)and disponible and self.fmt in(formato.BT3,formato.TTT);self.btn_portear.setEnabled(B);self.btn_lote.setEnabled(B)
	def set_progreso(self,n,texto=''):
		A=texto
		if n is _C:self.progreso.setVisible(_B);self.btn_portear.setEnabled(_A);self.btn_lote.setEnabled(_A);return
		self.progreso.setVisible(_A);self.progreso.setValue(max(0,min(100,int(n))));self.progreso.setFormat(f"{int(n)} %  {A}"if A else'%p %');self.btn_portear.setEnabled(_B);self.btn_lote.setEnabled(_B)
	def set_presupuesto(self,info):0
	def ajustes(self):A=_d,'aereo','ninguna';return{_M:self.ck_fondo.isChecked(),_N:self.ck_fusion.isChecked(),_F:self.sp_fusion.value(),_G:self.sp_malla.value(),_O:self.ck_centro.isChecked(),_P:self.ck_podar.isChecked(),_H:float(self.sp_poda.value()),_Q:self.ck_objetos.isChecked(),'grupo_objetos':self.sp_grupo_obj.value(),'frame_objetos':self.sp_frame_obj.value(),'escalonar_objetos':self.ck_escalonar.isChecked(),'despegar':self.ck_despegar.isChecked(),'hueco_calcos':self.sp_hueco.value(),_I:1<<self.cb_division.currentIndex(),_J:self.sp_tex.value(),_R:self.ck_paleta.isChecked(),_S:self.ck_tex_anim.isChecked(),_D:A[self.cb_colision.currentIndex()],_K:self.sp_caras.value(),'lado':self.sp_lado.value(),'recortar_colision':_A,'margen_colision':float(self.sp_margen_col.value()),'colision_estaticos':_A,_L:self.sp_caras_est.value(),_T:self.ck_agua.isChecked(),'velocidad_agua':self.sp_vel.value(),_E:(_k,_i,_j)[self.cb_agua.currentIndex()],_U:self.ck_dobles.isChecked(),'tolerancia':self.sp_tol.value(),'separar_capas':self.ck_separar.isChecked(),_V:self.ck_particulas.isChecked(),_W:self.ck_nubes.isChecked(),_e:self.sp_vel_nubes.value(),_f:self.sp_rep_nubes.value(),_g:self.sp_margen_nubes.value(),_h:self.sp_opacidad.value(),_X:self.ck_lluvia.isChecked(),_Y:self.ck_salpica.isChecked(),'mapd':_A,_c:self.ck_spawns.isChecked(),'limites':_A,_Z:self.ck_destruct.isChecked(),'colision_destruct':_A,_a:self.ck_trozos_reales.isChecked(),_b:self.ck_camaras.isChecked(),'barrera':_A,'destructibles_elegidos':self.destructibles_elegidos()}
	def _emitir(self):
		if not self._cargando:self.ajustes_cambiados.emit(self.ajustes())
