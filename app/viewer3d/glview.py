_A0='Perspectiva'
_z='solo Y'
_y='solo X'
_x='duracion'
_w='nombre'
_v='focus_radius'
_u='bottom'
_t='top'
_s='left'
_r='right'
_q='back'
_p='front'
_o='ganancia'
_n='_obj_cache'
_m='img'
_l='color'
_k='uPointSize'
_j='uFade'
_i='uEye'
_h='relieve'
_g='tras'
_f='agua'
_e='tipo'
_d='rayos'
_c='on'
_b='RGBA'
_a='z0'
_Z='uUseFade'
_Y='scale'
_X='padre'
_W='altura'
_V='canales'
_U='uGanancia'
_T='rotate'
_S='giro'
_R='huesos'
_Q='datos'
_P='uUseAlpha'
_O='mira'
_N='uColor'
_M='uUseTex'
_L='move'
_K='uUV'
_J='uUseCol'
_I='uOffset'
_H='uTint'
_G='uMVP'
_F='pos'
_E=True
_D=False
_C=1.
_B=.0
_A=None
import math,time,random,numpy as np
from OpenGL import GL
from PyQt5.QtCore import Qt,QTimer,QPoint,pyqtSignal
from PyQt5.QtGui import QCursor,QPainter,QColor,QFont,QPen,QPainterPath
from PyQt5.QtWidgets import QOpenGLWidget
from..core.idioma import t as _tr
from..core.BT3 import epck_BT3 as epck3
VS_MESH='\n#version 330 core\nlayout(location=0) in vec3 aPos;\nlayout(location=1) in vec2 aUV;\nlayout(location=2) in vec4 aCol;\nuniform mat4 uMVP;\nuniform vec3 uOffset;\nuniform vec2 uUV;\nout vec2 vUV;\nout vec4 vCol;\nout vec3 vWorld;\nvoid main() {\n    vUV = aUV + uUV;\n    vCol = aCol;\n    vWorld = aPos + uOffset;\n    gl_Position = uMVP * vec4(aPos + uOffset, 1.0);\n}\n'
FS_MESH='\n#version 330 core\nin vec2 vUV;\nin vec4 vCol;\nin vec3 vWorld;\nuniform sampler2D uTex;\nuniform vec4 uTint;\nuniform int uUseTex;\nuniform int uUseCol;\nuniform int uUseAlpha;\nuniform float uGanancia;\nuniform int uUseFade;\nuniform vec3 uEye;\nuniform vec2 uFade;\nout vec4 oFrag;\nvoid main() {\n    vec4 c = uTint;\n    if (uUseTex == 1) c *= texture(uTex, vUV);\n    if (uUseCol == 1) c.rgb *= vCol.rgb * uGanancia;\n    if (uUseAlpha == 1) c.a *= vCol.a;\n    if (uUseFade == 1)\n        c.a *= smoothstep(uFade.x, uFade.y, distance(vWorld, uEye));\n    if (uUseFade == 2)\n        c.a *= 1.0 - smoothstep(uFade.x, uFade.y, distance(vWorld, uEye));\n    if (c.a < 0.02) discard;\n    oFrag = c;\n}\n'
VS_LINE='\n#version 330 core\nlayout(location=0) in vec3 aPos;\nuniform mat4 uMVP;\nuniform float uPointSize;\nvoid main() {\n    gl_Position = uMVP * vec4(aPos, 1.0);\n    gl_PointSize = uPointSize;\n}\n'
FS_LINE='\n#version 330 core\nuniform vec4 uColor;\nout vec4 oFrag;\nvoid main() { oFrag = uColor; }\n'
PASO_TECLA={_L:_C,_T:5.,_Y:.1}
def _leer_num(texto):
	A=texto
	try:return float(A)if A not in('','-','.','-.')else _B
	except ValueError:return _B
def _formato_num(v):return('%.3f'%v).rstrip('0').rstrip('.')or'0'
from.import picking,scene
from.scene import RADIO_MARGEN
from..core import bma7
UP=np.array([_B,_B,_C],dtype=np.float32)
UV_POR_PASO=96.00452/65536.
FPS_JUEGO=9.
SENTIDO_U=_C
SENTIDO_V=_C
CIELO_CERCA=.04
CIELO_LEJOS=.18
GRUPO_CIELO=0
GRUPO_FRAGMENTOS=6
GRUPOS_SIN_NAV=0,7
DESFASE_OBJ=.12
COS_PISABLE=.5
NUBE_RITMO=.00025
AGUA_RITMO=6e1
AGUA_FPS_NORMALES=2e1
AGUA_RELIEVE=.3
ANIM_ESCALA=.25
OBJ_FPS=6e1
ANIM_DISTANCIA=.55
TOR_GOTAS=420
TOR_CAJA=.55
TOR_LARGO=.075
TOR_ANCHO=.01
TOR_CAIDA=2.4
TOR_ALFA=.55
TOR_GRIS=.5,.51,.53
TOR_PERIODO=.7,2.6
TOR_VIDA=.45
TOR_PANTALLA=.3
TOR_DESTELLO=2.2
RAYO_RANURAS=3
RAYO_VIDA=1.3
RAYO_RADIO=3.
RAYO_ALTURA=2.
RAYO_PANTALLA=.315
SALP_PANTALLA=.1
FOV=5e1
SALP_VIDA=1.5
SALP_SUBE=5.
SALP_LADO=.8
SALP_GRAV=9.
ESTELA_VIDA=.75
ESTELA_SUBE=.45
ESTELA_ABRE=1.1
ESTELA_ATRAS=.9
AGUA_RADIO=4.
SALP_ONDA=3.
SALP_HUNDE=.33
GEISER_RITMO=5.
GEISER_HUMO=1.35
GEISER_BRUMA=1e2
INMERSION_ALFA=.55
COLISION_ALFA=.1
SALP_BRUMA=1.4
MALLA_AGUA=120
SPAWN_RADIO=4.
SPAWN_ALTO=13.
SPAWN_VISIBLES=4
SPAWN_ALCANCE=4e3
SOL_PANTALLA=.045
SPAWN_TEXTO_MIN=26.
PART_CAJA=3.5
PART_CAJA_MIN=4e1
PART_ESCALA=2.2
PART_FRENTE=.85
PART_ALFA=.82
PART_FPS=3e1
BARRERA_CERCA=2e2
BARRERA_LEJOS=475.
GANANCIA_COLOR=1.5
RATIO_Z=5e3
MARGEN_CULL=24.
NM_AZUL=.1,.34,.92
NM_ROJO=.92,.16,.13
LUZ_APAGADO=.34
LUZ_PANTALLA=.055
LUZ_TEXTO_PANTALLA=.02
def perspective(fovy,aspect,near,far):B=far;A=near;C=_C/math.tan(math.radians(fovy)*.5);m=np.zeros((4,4),dtype=np.float32);m[0,0]=C/max(aspect,1e-06);m[1,1]=C;m[2,2]=(B+A)/(A-B);m[2,3]=2*B*A/(A-B);m[3,2]=-_C;return m
def ortho(half_h,aspect,near,far):C=half_h;B=far;A=near;D=C*max(aspect,1e-06);m=np.eye(4,dtype=np.float32);m[0,0]=_C/D;m[1,1]=_C/C;m[2,2]=-2./(B-A);m[2,3]=-(B+A)/(B-A);return m
def look_at(eye,target,up):E=target;B=eye;B=np.asarray(B,dtype=np.float32);E=np.asarray(E,dtype=np.float32);A=E-B;D=np.linalg.norm(A);A=A/D if D>1e-06 else np.array([0,1,0],dtype=np.float32);C=np.cross(A,np.asarray(up,dtype=np.float32));D=np.linalg.norm(C);C=C/D if D>1e-06 else np.array([1,0,0],dtype=np.float32);F=np.cross(C,A);m=np.eye(4,dtype=np.float32);m[0,:3],m[1,:3],m[2,:3]=C,F,-A;m[0,3]=-np.dot(C,B);m[1,3]=-np.dot(F,B);m[2,3]=np.dot(A,B);return m
class GLView(QOpenGLWidget):
	view_changed=pyqtSignal(str);part_picked=pyqtSignal(object,bool);select_all_requested=pyqtSignal();fly_changed=pyqtSignal(bool);edit_click=pyqtSignal(int,int,bool);box_select=pyqtSignal(int,int,int,int,bool);agua_click=pyqtSignal(int,int,bool);geiser_click=pyqtSignal(int,int,bool);transform_update=pyqtSignal(str,object);transform_done=pyqtSignal(bool);view_moved=pyqtSignal();paint_stroke=pyqtSignal(int,int,bool);paint_end=pyqtSignal();paint_pick=pyqtSignal(int,int);paint_radius_changed=pyqtSignal(int);hide_requested=pyqtSignal(object);isolate_requested=pyqtSignal(object);spawn_edited=pyqtSignal(list);objeto_selection=pyqtSignal(int);objeto_edited=pyqtSignal(list);objeto_frame=pyqtSignal(float);objeto_play=pyqtSignal(bool);pose_mode_changed=pyqtSignal(bool);hueso_selection=pyqtSignal(int);clave_requested=pyqtSignal();hueso_editado=pyqtSignal(int,object,object);spawn_selection=pyqtSignal(bool);luz_edited=pyqtSignal();luz_selection=pyqtSignal(int);luz_dragging=pyqtSignal();face_flip=pyqtSignal(int);unhide_requested=pyqtSignal();dest_picked=pyqtSignal(object)
	def __init__(A,parent=_A):super().__init__(parent);A.setFocusPolicy(Qt.StrongFocus);A.setMouseTracking(_E);A.scene=_A;A.error='';A._ready=_D;A._dirty=_D;A._vao=A._vbo=A._ibo=0;A._lvao=A._lvbo=0;A._cfvao=A._cfvbo=0;A._cf_count=0;A._gvao=A._gvbo=0;A._grid_count=0;A._line_ranges={};A._textures=[];A._rotas={};A._white=0;A.target=np.zeros(3,dtype=np.float32);A.dist=1e2;A.yaw=-.9;A.pitch=.45;A.ortho=_D;A._ortho_auto=_D;A.show_textures=_E;A.show_vcolor=_E;A.wireframe=_D;A.show_collision=_E;A.show_limits=_E;A.show_spheres=_D;A.show_grid=_E;A.backface_cull=_D;A.groups=set(range(8));A.hidden=set();A.isolated=_A;A.selected=_A;A.selection=[];A.fly_mode=_D;A._last=QPoint();A._keys=set();A._probe=_A;A._pan_ref=_A;A._rc_press=_A;A.dest_pick=_D;A._soup=_A;A._pick_last=_A;A.edit_mode=_D;A.transform_pivot=_A;A._brush_lines=_A;A._brush_sel=_A;A._brush_soup=_A;A._ground_soup=_A;A._ground_pisable=_A;A._ground_todo=_A;A._ground_top=_B;A.sun=_A;A.show_sun=_E;A._sol_vao=A._sol_vbo=0;A._sol_disco=0;A._hover=_A;A._vpts=_A;A._vsel=_A;A._vedges=_A;A._vvao=A._vvbo=0;A._vedge_count=0;A._barrier=_A;A._barrier_img=_A;A._part_info=_A;A._part_img=_A;A._fx_vao=A._fx_vbo=0;A._splash=[];A.spawns=[];A.show_spawns=_E;A.spawn_sels=set();A._sp_ref=-1;A._sp_mode=_A;A._sp_base=_A;A._sp_ancla=_B,_B;A._sp_vao=A._sp_vbo=0;A.normal_mode=_D;A._nm_datos=_A;A._nm_nrm=_A;A._nm_cen=_A;A._nm_ojo=_A;A._nm_vao=A._nm_vbo=0;A._nm_cap=0;A.light_mode=_D;A.light_lit=_D;A.luces=[];A.luz_sels=set();A._lz_ref=-1;A._lz_mode=_A;A._lz_base=_A;A._lz_eje=_A;A._lz_scr0=0,0;A._lz_ancla=_A;A._lz_dir0=np.array([_B,_B,-_C]),_C;A._lz_vao=A._lz_vbo=0;A._water_drag=_D;A.splash_info=_A;A._splash_imgs=[];A._splash_texs=[];A._salp_dirty=_E;A._geiser=[];A._geiser_imgs=[];A._geiser_texs=[];A._gei_dirty=_E;A._gei_sel=set();A.show_anim_tex=_E;A.show_objetos=_E;A._objetos=[];A._obj_vao=A._obj_vbo=0;A._obj_texs=[];A._obj_runs=[];A._obj_dirty=_D;A._obj_bloques=[];A._obj_frame=_A;A._obj_cache=_A;A.objeto_mode=_D;A.objeto_pick=_D;A.obj_play=_E;A.obj_tiempo=_B;A._obj_ultimo_aviso=-1;A.obj_sels=set();A.obj_ocultos=set();A._ob_ref=-1;A._ob_mode=_A;A._ob_base=_A;A._ob_ancla=_A;A._ob_eje=_A;A._ob_pixel=QPoint();A.pose_mode=_D;A.hueso_sel=-1;A._hs_mode=_A;A._hs_eje=_A;A._hs_orig=_A;A._hs_delta=np.zeros(3);A._hs_eje_giro=_A;A._hs_ancla=QPoint();A.pose_sucia=_D;A.cull_frustum=_E;A._cull_centros=_A;A._cull_radios=_A;A._cull_idx={};A._cull_escena=_A;A._tnum='';A._tvalor=_B;A._box_ini=_A;A._box_fin=_A;A._box_add=_D;A._box_kind=_A;A._anim_far=_A;A._anim_map={};A._anim_ciclos=[];A._tor_info=_A;A._tor_imgs=[];A._tor_texs=[];A._tor_dirty=_E;A.show_geiser=_E;A.geiser_pick=_D;A._water_last=_A;A._part_tex=0;A._part_vao=A._part_vbo=0;A._part_pos=_A;A._part_dirty=_E;A.show_particles=_D;A.force_particles=_D;A.solo_vista=_D;A.seleccion_simple=_D;A._barrier_tex=0;A._bar_vao=A._bar_vbo=0;A._bar_count=0;A._bar_dirty=_E;A._nubes=[];A._nubes_anim=4,20,0;A._nub_vao=A._nub_vbo=0;A._nub_runs=[];A._nub_texs=[];A._nub_dirty=_E;A.show_clouds=_E;A._agua=[];A._agua_norm=[];A._ag_vao=A._ag_vbo=0;A._ag_runs=[];A._ag_texs=[];A._ag_norm_texs=[];A._ag_dirty=_E;A.show_agua=_E;A._ag_sel=set();A._ag_nivel=_A;A._ag_tintes={};A.agua_pick=_D;A.inmersion=_A;A._vdirty=_E;A._brush_dirty=_D;A._bvao=A._bvbo=0;A._cvao=A._cvbo=0;A._brush_count=0;A._brush_sel_count=0;A._tmode=_A;A._tstart=_A;A.taxis=_A;A.brush_xray=_D;A.show_selection=_E;A.camera_view=_D;A.roll=_B;A._roll_mode=_D;A._roll_base=_B;A._roll_ang0=_B;A.part_offsets={};A.marked=[];A.focus_keys=_A;A.show_triggers=_D;A.show_dsub=_D;A.anim_preview=_E;A.anim_time=_B;A._anim_any=_D;A._cielo=_A;A.sky_fade=_E;A.show_fragments=_D;A.show_mesh=_D;A.paint_mode=_D;A.paint_radius=60;A._paint_pos=_A;A._anim_clock=time.monotonic();A._timer=QTimer(A);A._timer.timeout.connect(A._tick);A._timer.start(16)
	def set_scene(A,sc,keep_view=_D):
		B=sc;A.scene=B;A.invalidar_cull();A._soup=_A;A.edit_mode=_D;A.transform_pivot=_A;A._brush_lines=_A;A._brush_sel=_A;A._brush_dirty=_D;A._bvao=A._bvbo=0;A._brush_count=0;A._brush_sel_count=0;A._tmode=_A;A._tstart=_A;A.taxis=_A;A.brush_xray=_D;A.show_selection=_E;A.camera_view=_D;A.roll=_B;A._roll_mode=_D;A._roll_base=_B;A._roll_ang0=_B;A.part_offsets={};A.marked=[];A.focus_keys=_A;A.show_triggers=_D;A.show_dsub=_D;A.anim_time=_B;A._anim_any=bool(B is not _A and any(A.part.anim for A in B.draws));A._cielo=A._rango_cielo(B);A._dirty=_E;A.selected=_A;A.selection=[];A.hidden=set();A.isolated=_A
		if B is not _A and not keep_view:A.reset_view()
		A.update()
	def initializeGL(A):
		try:
			A.prog=A._program(VS_MESH,FS_MESH);A.lprog=A._program(VS_LINE,FS_LINE);A._u={B:GL.glGetUniformLocation(A.prog,B)for B in(_G,'uTex',_H,_M,_J,_I,_K,_Z,_i,_j,_U,_P)};A._lu={B:GL.glGetUniformLocation(A.lprog,B)for B in(_G,_N,_k)};A._white=A._make_white();B=A.context()
			if B is not _A:B.aboutToBeDestroyed.connect(A._forget_gl,Qt.UniqueConnection)
			A._ready=_E
		except Exception as C:A.error=str(C);A._ready=_D
		GL.glClearColor(.09,.095,.105,_C);GL.glEnable(GL.GL_DEPTH_TEST);GL.glDepthFunc(GL.GL_LEQUAL)
	def _program(F,vs_src,fs_src):
		D='replace';C='utf-8';B=GL.glCreateProgram()
		for(E,kind)in((vs_src,GL.GL_VERTEX_SHADER),(fs_src,GL.GL_FRAGMENT_SHADER)):
			A=GL.glCreateShader(kind);GL.glShaderSource(A,E);GL.glCompileShader(A)
			if not GL.glGetShaderiv(A,GL.GL_COMPILE_STATUS):raise RuntimeError(GL.glGetShaderInfoLog(A).decode(C,D))
			GL.glAttachShader(B,A);GL.glDeleteShader(A)
		GL.glLinkProgram(B)
		if not GL.glGetProgramiv(B,GL.GL_LINK_STATUS):raise RuntimeError(GL.glGetProgramInfoLog(B).decode(C,D))
		return B
	def _make_white(B):A=GL.glGenTextures(1);GL.glBindTexture(GL.GL_TEXTURE_2D,A);GL.glTexImage2D(GL.GL_TEXTURE_2D,0,GL.GL_RGBA,1,1,0,GL.GL_RGBA,GL.GL_UNSIGNED_BYTE,bytes([255,255,255,255]));GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MIN_FILTER,GL.GL_NEAREST);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MAG_FILTER,GL.GL_NEAREST);return A
	def _release(A):
		if A._vbo:GL.glDeleteBuffers(1,[A._vbo]);GL.glDeleteBuffers(1,[A._ibo]);GL.glDeleteVertexArrays(1,[A._vao]);A._vao=A._vbo=A._ibo=0
		for(C,B)in((A._lvao,A._lvbo),(A._gvao,A._gvbo),(A._cfvao,A._cfvbo)):
			if B:GL.glDeleteBuffers(1,[B]);GL.glDeleteVertexArrays(1,[C])
		A._lvao=A._lvbo=A._gvao=A._gvbo=0;A._cfvao=A._cfvbo=0;A._cf_count=0
		if A._textures:GL.glDeleteTextures(len(A._textures),A._textures);A._textures=[]
		A._rotas={}
	def _line_buffer(C,arrays):A=GL.glGenVertexArrays(1);GL.glBindVertexArray(A);B=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,B);data=np.concatenate(arrays).astype(np.float32);GL.glBufferData(GL.GL_ARRAY_BUFFER,data.nbytes,data,GL.GL_STATIC_DRAW);GL.glEnableVertexAttribArray(0);GL.glVertexAttribPointer(0,3,GL.GL_FLOAT,GL.GL_FALSE,12,GL.ctypes.c_void_p(0));GL.glBindVertexArray(0);return A,B
	def set_particles(A,info,img):A._part_info=info;A._part_img=img;A._part_dirty=_E;A._part_pos=_A;A.update()
	def _part_setup(A):
		F=A._part_info;B=max(0,min(400,int(F.get('count',0))));C=np.random.default_rng(7);A._part_pos=(C.random((B,3))-.5)*2.;A._part_jit=C.uniform(.75,1.25,B);A._part_esc=C.uniform(.7,1.35,B)
		if A._part_vbo:GL.glDeleteBuffers(1,[A._part_vbo]);GL.glDeleteVertexArrays(1,[A._part_vao]);A._part_vao=A._part_vbo=0
		if A._part_tex:GL.glDeleteTextures(1,[A._part_tex]);A._part_tex=0
		if B:
			A._part_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(A._part_vao);A._part_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._part_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,B*6*36,_A,GL.GL_DYNAMIC_DRAW)
			for(E,size,G)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(E);GL.glVertexAttribPointer(E,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(G))
			GL.glBindVertexArray(0)
		if A._part_img is not _A:
			D=A._part_img.convert(_b);A._part_tex=GL.glGenTextures(1);GL.glBindTexture(GL.GL_TEXTURE_2D,A._part_tex);GL.glTexImage2D(GL.GL_TEXTURE_2D,0,GL.GL_RGBA,D.width,D.height,0,GL.GL_RGBA,GL.GL_UNSIGNED_BYTE,D.tobytes())
			for(H,I)in((GL.GL_TEXTURE_MIN_FILTER,GL.GL_LINEAR),(GL.GL_TEXTURE_MAG_FILTER,GL.GL_LINEAR),(GL.GL_TEXTURE_WRAP_S,GL.GL_CLAMP_TO_EDGE),(GL.GL_TEXTURE_WRAP_T,GL.GL_CLAMP_TO_EDGE)):GL.glTexParameteri(GL.GL_TEXTURE_2D,H,I)
		A._part_dirty=_D
	def _draw_particles(A,mvp):
		if not(A.show_particles or A.force_particles):return
		D=A._part_info
		if not D or not D.get(_c)or A._fx_mode()in(_d,_f):return
		if A._part_dirty:A._part_setup()
		if not A._part_vao or A._part_pos is _A or not len(A._part_pos):return
		H=np.asarray(D.get('vel',(_B,_B,_B)),dtype=np.float64);base=max(_C,float(D.get('size',12.)));K=base*PART_ESCALA;E=float(D.get('box',_B))or max(PART_CAJA_MIN,base*PART_CAJA);M=np.asarray(A.eye(),dtype=np.float64);I,F,G=A.basis();I=np.asarray(I,dtype=np.float64);F=np.asarray(F,dtype=np.float64);G=np.asarray(G,dtype=np.float64);N=np.array([-H[0],H[1],H[2]])*PART_FPS*A.anim_time;B=A._part_pos*E+N*A._part_jit[:,_A];B=np.mod(B+E,2.*E)-E;B[:,2]+=E*PART_FRENTE;pos=M+F*B[:,0:1]+G*B[:,1:2]+I*B[:,2:3];O=F*K*.5;P=G*K*.5;Q=(-1,-1,_B,_C),(1,-1,_C,_C),(1,1,_C,_B),(-1,-1,_B,_C),(1,1,_C,_B),(-1,1,_B,_B);L=len(pos);R=A._part_esc[:,_A];C=np.zeros((L,6,9),dtype=np.float32)
		for(J,(S,T,U,V))in enumerate(Q):C[:,J,0:3]=pos+(O*S+P*T)*R;C[:,J,3]=U;C[:,J,4]=V
		C[:,:,5:9]=_C;GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(A._u[_M],1 if A._part_tex else 0);GL.glUniform1i(A._u[_J],0);GL.glUniform1i(A._u[_P],0);GL.glUniform4f(A._u[_H],_C,_C,_C,PART_ALFA);GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glUniform2f(A._u[_K],_B,_B);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindTexture(GL.GL_TEXTURE_2D,A._part_tex or A._white);GL.glBindVertexArray(A._part_vao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._part_vbo);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,C.nbytes,C);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glDisable(GL.GL_CULL_FACE);GL.glDrawArrays(GL.GL_TRIANGLES,0,L*6)
		if A.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND);GL.glBindVertexArray(0)
	def _fx_buffer(A):
		if not A._fx_vao:
			A._fx_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(A._fx_vao);A._fx_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._fx_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,110592,_A,GL.GL_DYNAMIC_DRAW)
			for(B,size,C)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(B);GL.glVertexAttribPointer(B,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(C))
			GL.glBindVertexArray(0)
		return A._fx_vao,A._fx_vbo
	def _tam_pantalla(A,puntos,fraccion):B=np.asarray(A.eye(),dtype=np.float64);dist=np.linalg.norm(np.asarray(puntos,dtype=np.float64)-B,axis=-1);return 2.*dist*math.tan(math.radians(FOV)*.5)*fraccion
	def set_sun(A,direccion):
		B=direccion
		if B is _A:A.sun=_A
		else:C=np.asarray(B,dtype=np.float64);D=float(np.linalg.norm(C));A.sun=_A if D<1e-06 else C/D
		A.update()
	def _sol_lineas(I,p,centro,g):
		R,C,D=I.basis();C=np.asarray(C,dtype=np.float64);D=np.asarray(D,dtype=np.float64);A=[];H=28
		for B in range(H):J=2*math.pi*B/H;K=2*math.pi*(B+1)/H;A.append(tuple(p+C*math.cos(J)*g+D*math.sin(J)*g));A.append(tuple(p+C*math.cos(K)*g+D*math.sin(K)*g))
		for B in range(8):L=2*math.pi*B/8;M=C*math.cos(L)+D*math.sin(L);A.append(tuple(p+M*g*1.35));A.append(tuple(p+M*g*2.))
		I._sol_disco=len(A);N=centro-p;F=float(np.linalg.norm(N))
		if F>1e-06:
			E=N/F;trozos=14;G=F/trozos
			for B in range(trozos):
				if B%2:continue
				A.append(tuple(p+E*(G*B)));A.append(tuple(p+E*(G*(B+.9))))
			lado=np.cross(E,np.array([_B,_B,_C]));O=float(np.linalg.norm(lado))
			if O>1e-06:
				lado=lado/O;P=p+E*F
				for Q in(_C,-_C):A.append(tuple(P));A.append(tuple(P-E*G*.6+lado*Q*G*.3))
		return A
	def _sombra_lineas(D,centro,largo):
		E=centro;B=largo;A=np.array([-D.sun[0],-D.sun[1],_B],dtype=np.float64);F=float(np.linalg.norm(A))
		if F<1e-06:return[]
		A=A/F;lado=np.cross(A,np.array([_B,_B,_C]));C=E+A*B;G=[tuple(E),tuple(C)]
		for H in(_C,-_C):G+=[tuple(C),tuple(C-A*B*.22+lado*H*B*.12)]
		return G
	def _draw_sun(A,mvp):
		if not A.show_sun or A.sun is _A or A.scene is _A:return
		B,radio=A._ancla();B=np.asarray(B,dtype=np.float64);p=B+A.sun*radio*1.15;F=float(A._tam_pantalla(p,SOL_PANTALLA))*.5;C=A._sol_lineas(p,B,max(F,.001));D=A._sombra_lineas(B,radio*.3);E=np.asarray(C+D,dtype=np.float32)
		if not len(E):return
		if not A._sol_vbo:A._sol_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(A._sol_vao);A._sol_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._sol_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,49152,_A,GL.GL_DYNAMIC_DRAW);GL.glEnableVertexAttribArray(0);GL.glVertexAttribPointer(0,3,GL.GL_FLOAT,GL.GL_FALSE,12,GL.ctypes.c_void_p(0))
		else:GL.glBindVertexArray(A._sol_vao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._sol_vbo)
		GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,E.nbytes,E);GL.glUseProgram(A.lprog);GL.glUniformMatrix4fv(A._lu[_G],1,GL.GL_FALSE,mvp);GL.glUniform4f(A._lu[_N],_C,.82,.3,_C);GL.glDrawArrays(GL.GL_LINES,0,len(C))
		if D:GL.glUniform4f(A._lu[_N],.35,.35,.42,_C);GL.glDrawArrays(GL.GL_LINES,len(C),len(D))
		GL.glBindVertexArray(0)
	def set_ground_soup(A,tris):
		if tris is _A or not len(tris):A._ground_soup=_A;A._ground_pisable=_A;A._ground_todo=_A;A._ground_top=_B
		else:B=np.asarray(tris,dtype=np.float64).reshape(-1,3,3);A._ground_soup=B[:,0],B[:,1],B[:,2];D=np.cross(B[:,1]-B[:,0],B[:,2]-B[:,0]);C=np.linalg.norm(D,axis=1);C[C<1e-09]=1e-09;A._ground_pisable=np.abs(D[:,2])/C>=COS_PISABLE;A._ground_todo=np.ones(len(B),dtype=bool);A._ground_top=float(B[:,:,2].max())
		if A.spawns:A._apoyar_spawns();A.update()
	def suelo_en(A,x,y,z_ref):
		D=z_ref;E=getattr(A,'_ground_soup',_A)
		if E is _A:return
		I=A._ground_top+SPAWN_ALCANCE;origen=np.array([x,y,I],dtype=np.float64);J=np.array([_B,_B,-_C],dtype=np.float64)
		for F in(A._ground_pisable,A._ground_todo):
			if F is _A or not F.any():continue
			B=picking.intersect(_A,E,F,origen,J)
			if B is not _A:return float(B[2][2])
		C=_A
		for G in(-_C,_C):
			origen=np.array([x,y,D-G*SPAWN_ALCANCE],dtype=np.float64);B=picking.intersect(_A,E,A._ground_todo,origen,np.array([_B,_B,G],dtype=np.float64))
			if B is _A:continue
			H=float(B[2][2])
			if C is _A or abs(H-D)<abs(C-D):C=H
		return C
	def _apoyar_spawns(B):
		for A in B.spawns:C,D=A[_F][0],A[_F][1];E=B.suelo_en(C,D,A[_a]);A[_F]=C,D,A[_a]if E is _A else E
	def set_spawns(A,lista):
		if A._sp_mode is not _A:A.end_spawn_edit(_D)
		A.spawns=[]
		for C in lista:B=dict(C);B[_a]=float(B[_F][2]);B['mz0']=float(B[_O][2]);A.spawns.append(B)
		A._apoyar_spawns();A.spawn_sels={B for B in A.spawn_sels if B<len(A.spawns)};A.update()
	def _radio_juego(B):
		A=float(getattr(B.scene,_v,_B)or _B)
		if A<=_C:return
		return max(_C,A-RADIO_MARGEN)
	def _recorte(C,delta):
		A=delta;radio=C._radio_juego()
		if radio is _A:return A
		D,Q=C._ancla();B=_C
		for K in C.spawn_sels:
			E,R=C._sp_base[K];L=E[0]+A[0]-D[0];M=E[1]+A[1]-D[1];N=math.hypot(L,M)
			if N<=radio:continue
			F=E[0]-D[0];G=E[1]-D[1];H=A[0]*A[0]+A[1]*A[1]
			if H<1e-09:continue
			I=2.*(F*A[0]+G*A[1]);O=F*F+G*G-radio*radio;J=I*I-4.*H*O
			if J<_B:B=_B;continue
			P=(-I+math.sqrt(J))/(2.*H);B=min(B,max(_B,P))
		return A[0]*B,A[1]*B
	def clear_spawn_selection(A):
		if A._sp_mode is not _A:A.end_spawn_edit(_D)
		if A.spawn_sels:A.spawn_sels.clear();A.update()
	def _sp_lineas(Y,punto,mira):
		P=punto;B,C,Q=P;A=SPAWN_RADIO;Z=max(_C,SPAWN_ALTO-2.*A);M,N=Q+A,Q+A+Z;D=[];R=24
		for G in(M,N):
			for L in range(R):U=2*math.pi*L/R;V=2*math.pi*(L+1)/R;D.append((B+math.cos(U)*A,C+math.sin(U)*A,G));D.append((B+math.cos(V)*A,C+math.sin(V)*A,G))
		S=8
		for a in range(4):
			W=math.pi*.5*a;H,I=math.cos(W),math.sin(W);D+=[(B+H*A,C+I*A,M),(B+H*A,C+I*A,N)]
			for L in range(S):J=math.pi*.5*L/S;K=math.pi*.5*(L+1)/S;D+=[(B+H*A*math.cos(J),C+I*A*math.cos(J),N+A*math.sin(J)),(B+H*A*math.cos(K),C+I*A*math.cos(K),N+A*math.sin(K))];D+=[(B+H*A*math.cos(J),C+I*A*math.cos(J),M-A*math.sin(J)),(B+H*A*math.cos(K),C+I*A*math.cos(K),M-A*math.sin(K))]
		Y._sp_cuerpo=len(D);E,F=mira[0]-P[0],mira[1]-P[1];T=math.hypot(E,F)
		if T>1e-06:
			E,F=E/T,F/T;b,c=-F,E;X=A*3.;G=Q+.6;d=B+E*A*.2,C+F*A*.2,G;O=B+E*X,C+F*X,G;D+=[d,O]
			for lado in(_C,-_C):D+=[O,(O[0]-E*A*_C+b*lado*A*.7,O[1]-F*A*_C+c*lado*A*.7,G)]
		return D
	def _draw_spawns(A,mvp):
		if not A.show_spawns or not A.spawns:return
		for(D,E)in enumerate(A.spawns[:SPAWN_VISIBLES]):
			F=A._sp_lineas(E[_F],E[_O]);B=np.asarray(F,dtype=np.float32)
			if not A._sp_vbo:A._sp_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(A._sp_vao);A._sp_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._sp_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,49152,_A,GL.GL_DYNAMIC_DRAW);GL.glEnableVertexAttribArray(0);GL.glVertexAttribPointer(0,3,GL.GL_FLOAT,GL.GL_FALSE,12,GL.ctypes.c_void_p(0))
			else:GL.glBindVertexArray(A._sp_vao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._sp_vbo)
			GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,B.nbytes,B);GL.glUseProgram(A.lprog);GL.glUniformMatrix4fv(A._lu[_G],1,GL.GL_FALSE,mvp)
			if D in A.spawn_sels:C=_C,.63,_B,_C
			elif D<2:C=.35,.75,_C,.95
			else:C=_C,.45,.45,.95
			GL.glUniform4f(A._lu[_N],*C);GL.glDrawArrays(GL.GL_LINES,0,A._sp_cuerpo);GL.glUniform4f(A._lu[_N],.45,.85,_C,_C);GL.glDrawArrays(GL.GL_LINES,A._sp_cuerpo,len(B)-A._sp_cuerpo)
		GL.glBindVertexArray(0)
	def spawn_at(A,x,y):
		if not A.show_spawns or not A.spawns:return-1
		C,dist=-1,34.
		for(E,F)in enumerate(A.spawns[:SPAWN_VISIBLES]):
			G=np.asarray(F[_F],dtype=np.float64)+np.array([_B,_B,SPAWN_ALTO*.5]);B=A._project(G)
			if B is _A:continue
			D=float(np.hypot(B[0]-x,B[1]-y))
			if D<dist:C,dist=E,D
		return C
	def _suelo(B,x,y,z):
		origen,A=picking.ray_from_screen(B.mvp(),x,y,B.width(),B.height());origen=np.asarray(origen,dtype=np.float64);A=np.asarray(A,dtype=np.float64)
		if abs(A[2])<1e-08:return
		C=(z-origen[2])/A[2]
		if C<=0:return
		return origen+A*C
	def start_spawn_edit(A,modo):
		B=modo
		if not A.spawn_sels or A._sp_mode is not _A:return _D
		if B==_T and len(A.spawn_sels)>1:A._announce(_tr('Girar solo con una cápsula'));return _D
		A._sp_ref=min(A.spawn_sels)if A._sp_ref not in A.spawn_sels else A._sp_ref;pos=A.mapFromGlobal(QCursor.pos())
		if not A.rect().contains(pos):pos=A._last
		base=A.spawns[A._sp_ref][_F];C=A._suelo(pos.x(),pos.y(),base[2]);A._sp_ancla=(float(C[0]),float(C[1]))if C is not _A else(float(base[0]),float(base[1]));A._sp_mode=B;A._sp_base={B:(tuple(A.spawns[B][_F]),tuple(A.spawns[B][_O]))for B in A.spawn_sels};A._announce(_tr('Mover punto')if B==_L else _tr('Girar punto'));return _E
	def _spawn_drag(A,x,y):
		if A._sp_mode is _A:return
		B,D=A._sp_base[A._sp_ref];p=A._suelo(x,y,B[2])
		if p is _A:return
		if A._sp_mode==_L:
			F,G=A._recorte((p[0]-A._sp_ancla[0],p[1]-A._sp_ancla[1]))
			for H in A.spawn_sels:I,E=A._sp_base[H];C=A.spawns[H];J,K=I[0]+F,I[1]+G;L=A.suelo_en(J,K,C[_a]);C[_F]=J,K,C[_a]if L is _A else L;C[_O]=E[0]+F,E[1]+G,E[2]
		else:M=math.atan2(p[1]-B[1],p[0]-B[0]);N=math.hypot(D[0]-B[0],D[1]-B[1])or _C;A.spawns[A._sp_ref][_O]=B[0]+math.cos(M)*N,B[1]+math.sin(M)*N,D[2]
		A.update()
	def end_spawn_edit(A,aplicar):
		if A._sp_mode is _A:return
		if aplicar:
			C=[]
			for D in sorted(A.spawn_sels):B=A.spawns[D];C.append((B['indice'],(B[_F][0],B[_F][1],B[_a]),(B[_O][0],B[_O][1],B['mz0'])))
		else:
			for(D,(E,F))in A._sp_base.items():A.spawns[D][_F],A.spawns[D][_O]=E,F
			C=_A
		A._sp_mode=_A;A._sp_base=_A;A.update()
		if C:A.spawn_edited.emit(C)
	def _ancla(D):
		A=D.scene;B=float(getattr(A,_v,_B)or _B);C=getattr(A,'focus_center',_A)
		if B>_C and C is not _A:return np.asarray(C,dtype=np.float64),B
		return np.asarray(A.center,dtype=np.float64),float(A.radius)*.3
	def set_normal_mode(A,on):
		on=bool(on)
		if on==A.normal_mode:return
		A.normal_mode=on
		if on:A.build_normales()
		else:A._nm_datos=A._nm_nrm=A._nm_cen=_A;A._nm_ojo=_A
		A.update()
	def build_normales(A):
		B=A.scene;A._nm_ojo=_A
		if B is _A or B.indices is _A:A._nm_datos=_A;return
		trozos=[B.indices[A.start:A.start+A.count]for A in A.visible_draws()if A.part.group!=GRUPO_CIELO]
		if not trozos:A._nm_datos=_A;return
		E=np.concatenate(trozos).reshape(-1,3);p=B.vertices[:,0:3][E].astype(np.float64);C=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);F=np.linalg.norm(C,axis=1);G=F>1e-09;C[G]/=F[G,_A];A._nm_nrm=C;A._nm_cen=p.mean(axis=1);D=np.zeros((len(E)*3,9),dtype=np.float32);D[:,0:3]=p.reshape(-1,3).astype(np.float32);D[:,8]=_C;A._nm_datos=D
	def _draw_normales(A,mvp):
		if not A.normal_mode or A._nm_datos is _A:return
		C=np.asarray(A.eye(),dtype=np.float64)
		if A._nm_ojo is _A or float(np.linalg.norm(C-A._nm_ojo))>1e-06:A._nm_ojo=C;E=C[_A,:]-A._nm_cen;F=np.einsum('ij,ij->i',A._nm_nrm,E)>_B;G=np.where(F[:,_A],np.asarray(NM_AZUL),np.asarray(NM_ROJO));A._nm_datos[:,5:8]=np.repeat(G,3,axis=0).astype(np.float32);A._nm_sube=_E
		B=A._nm_datos
		if not A._nm_vbo or A._nm_cap<B.nbytes:
			if A._nm_vbo:GL.glDeleteBuffers(1,[A._nm_vbo]);GL.glDeleteVertexArrays(1,[A._nm_vao])
			A._nm_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(A._nm_vao);A._nm_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._nm_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,B.nbytes,_A,GL.GL_DYNAMIC_DRAW);A._nm_cap=B.nbytes
			for(D,H,I)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(D);GL.glVertexAttribPointer(D,H,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(I))
			A._nm_sube=_E
		else:GL.glBindVertexArray(A._nm_vao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._nm_vbo)
		if getattr(A,'_nm_sube',_E):GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,B.nbytes,B);A._nm_sube=_D
		GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(A._u[_M],0);GL.glUniform1i(A._u[_J],1);GL.glUniform1i(A._u[_P],0);GL.glUniform1f(A._u[_U],_C);GL.glUniform4f(A._u[_H],_C,_C,_C,_C);GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glUniform2f(A._u[_K],_B,_B);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindTexture(GL.GL_TEXTURE_2D,A._white);GL.glDisable(GL.GL_CULL_FACE);GL.glDrawArrays(GL.GL_TRIANGLES,0,len(B));GL.glBindVertexArray(0)
	def tri_at(A,x,y):
		B=A.scene
		if B is _A or B.indices is _A:return-1
		if A._soup is _A:A._soup=picking.triangle_soup(B)
		C=picking.ray_from_screen(A.mvp(),x,y,A.width(),A.height())
		if C is _A:return-1
		D=picking.intersect(B,A._soup,picking.visible_mask(B,A.visible_draws()),C[0],C[1]);return-1 if D is _A else int(D[0])
	def set_light_mode(A,on):
		on=bool(on)
		if A._lz_mode is not _A:A.end_luz_edit(_D)
		A.light_mode=on
		if not on:A.light_lit=_D;A.luz_sels.clear();A._lz_ref=-1
		A.update()
	def set_luces(A,lista):
		B=lista
		if A._lz_mode is not _A:A.end_luz_edit(_D)
		A.luces=B;A.luz_sels={A for A in A.luz_sels if A<len(B)}
		if A._lz_ref not in A.luz_sels:A._lz_ref=min(A.luz_sels)if A.luz_sels else-1
		A.update()
	def set_luz_seleccion(A,filas):
		if A._lz_mode is not _A:A.end_luz_edit(_D)
		A.luz_sels={B for B in filas if 0<=B<len(A.luces)};A._lz_ref=min(A.luz_sels)if A.luz_sels else-1;A.update()
	def clear_luz_selection(A):
		if A._lz_mode is not _A:A.end_luz_edit(_D)
		if A.luz_sels:A.luz_sels.clear();A._lz_ref=-1;A.update()
	def luz_at(A,x,y):
		if not A.light_mode or not A.luces:return-1
		C,dist=-1,34.
		for(E,F)in enumerate(A.luces):
			B=A._project(np.asarray(F[_F],dtype=np.float64))
			if B is _A:continue
			D=float(np.hypot(B[0]-x,B[1]-y))
			if D<dist:C,dist=E,D
		return C
	def start_luz_edit(A,modo):
		B=modo
		if not A.luz_sels or A._lz_mode is not _A:return _D
		if B==_T:
			if len(A.luz_sels)>1:A._announce(_tr('Apuntar solo con una luz'));return _D
			if A.luces[min(A.luz_sels)][_e]=='punto':A._announce(_tr('La luz de punto no tiene dirección'));return _D
		A._lz_ref=min(A.luz_sels)if A._lz_ref not in A.luz_sels else A._lz_ref;A._lz_mode=B;A._lz_eje=_A;A._lz_scr0=A._last.x(),A._last.y();A._lz_base={B:(tuple(A.luces[B][_F]),tuple(A.luces[B][_O]))for B in A.luz_sels};C=A.luces[A._lz_ref];A._lz_ancla=A._suelo(A._last.x(),A._last.y(),C[_F][2]);E=np.asarray(C[_O],dtype=np.float64)-np.asarray(C[_F],dtype=np.float64);D=float(np.linalg.norm(E));A._lz_dir0=E/D if D>1e-06 else np.array([_B,_B,-_C]),max(D,_C);A._announce(_tr('Mover luz · X, Y o Z para fijar el eje')if B==_L else'Apuntar luz');return _E
	def set_luz_eje(A,eje):
		B=eje
		if A._lz_mode!=_L:return
		A._lz_eje=_A if A._lz_eje==B else B;A._lz_scr0=A._last.x(),A._last.y();D=A.luces[A._lz_ref];A._lz_ancla=A._suelo(A._last.x(),A._last.y(),D[_F][2])
		for(C,(E,F))in A._lz_base.items():A.luces[C][_F]=list(E);A.luces[C][_O]=list(F)
		G={'x':'Solo eje X','y':'Solo eje Y','z':'Subir y bajar'};A._announce(_tr(G[B])if A._lz_eje else _tr('Mover en el plano'));A.luz_dragging.emit();A.update()
	def toggle_luz_eje(A):A.set_luz_eje('z')
	def _luz_drag(A,x,y):
		if A._lz_mode is _A:return
		G,T=A._lz_base[A._lz_ref]
		if A._lz_mode==_T:F,P=A._lz_dir0;B=math.radians(.3);giro=(x-A._lz_scr0[0])*B;J=(A._lz_scr0[1]-y)*B;lado=np.cross(F,np.array([_B,_B,_C]));K=float(np.linalg.norm(lado));lado=lado/K if K>1e-06 else np.array([_C,_B,_B]);L,Q=math.cos(J),math.sin(J);C=F*L+np.cross(lado,F)*Q+lado*float(lado@F)*(_C-L);M,N=math.cos(giro),math.sin(giro);C=np.array([C[0]*M-C[1]*N,C[0]*N+C[1]*M,C[2]]);C/=max(float(np.linalg.norm(C)),1e-09);A.luces[A._lz_ref][_O]=list(np.asarray(G,dtype=np.float64)+C*P);A.luz_dragging.emit();A.update();return
		if A._lz_eje=='z':
			R=A.eye();dist=float(np.linalg.norm(np.asarray(G)-R));S=2.*dist*math.tan(math.radians(FOV)*.5)/max(1,A.height());O=(A._lz_scr0[1]-y)*S
			for B in A.luz_sels:D,E=A._lz_base[B];A.luces[B][_F]=[D[0],D[1],D[2]+O];A.luces[B][_O]=[E[0],E[1],E[2]+O]
			A.luz_dragging.emit();A.update();return
		p=A._suelo(x,y,G[2])
		if p is _A or A._lz_ancla is _A:return
		H=float(p[0]-A._lz_ancla[0]);I=float(p[1]-A._lz_ancla[1])
		if A._lz_eje=='x':I=_B
		elif A._lz_eje=='y':H=_B
		for B in A.luz_sels:D,E=A._lz_base[B];A.luces[B][_F]=[D[0]+H,D[1]+I,D[2]];A.luces[B][_O]=[E[0]+H,E[1]+I,E[2]]
		A.luz_dragging.emit();A.update()
	def end_luz_edit(A,aplicar):
		if A._lz_mode is _A:return
		if not aplicar:
			for(B,(C,D))in A._lz_base.items():A.luces[B][_F]=list(C);A.luces[B][_O]=list(D)
		A._lz_mode=_A;A._lz_base=_A;A._lz_eje=_A;A.update()
		if aplicar:A.luz_edited.emit()
	def _lz_dir(C,luz):
		A=np.asarray(luz[_O],dtype=np.float64)-np.asarray(luz[_F],dtype=np.float64);B=float(np.linalg.norm(A))
		if B<1e-06:return np.array([_B,_B,-_C])
		return A/B
	@staticmethod
	def _lz_base_dir(d):B=np.array([_B,_B,_C])if abs(d[2])<.95 else np.array([_C,_B,_B]);A=np.cross(B,d);A/=max(np.linalg.norm(A),1e-09);return A,np.cross(d,A)
	@staticmethod
	def _lz_circulo(centro,u,v,r,pasos=24):
		C=centro;A=pasos;B=[]
		for D in range(A):E=2*math.pi*D/A;F=2*math.pi*(D+1)/A;B.append(tuple(C+u*(math.cos(E)*r)+v*(math.sin(E)*r)));B.append(tuple(C+u*(math.cos(F)*r)+v*(math.sin(F)*r)))
		return B
	def _lz_lineas(F,luz,g):
		W='sol';P='foco';I=luz;A=np.asarray(I[_F],dtype=np.float64);J=I[_e];N=np.array([_C,_B,_B]);O=np.array([_B,_C,_B]);Q=np.array([_B,_B,_C]);B=[]
		if J=='punto':
			B+=F._lz_circulo(A,N,O,g);B+=F._lz_circulo(A,N,Q,g);B+=F._lz_circulo(A,O,Q,g)
			for G in range(8):H=2*math.pi*G/8;E=N*math.cos(H)+O*math.sin(H);B+=[tuple(A+E*g*1.2),tuple(A+E*g*1.7)]
			return B
		E=F._lz_dir(I);C,D=F._lz_base_dir(E)
		if J==W:
			B+=F._lz_circulo(A,C,D,g*.7)
			for G in range(8):H=2*math.pi*G/8;K=C*math.cos(H)+D*math.sin(H);B+=[tuple(A+K*g*.9),tuple(A+K*g*1.3)]
			R=g*.9
			for S in range(6):B+=[tuple(A+E*R*(1+2*S)*.5),tuple(A+E*R*(2+2*S)*.5)]
		elif J==P:
			T=g*3.2;K=T*math.tan(math.radians(max(5.,min(12e1,float(I['angulo'])))*.5));base=A+E*T;B+=F._lz_circulo(base,C,D,K)
			for G in range(4):H=2*math.pi*G/4;B+=[tuple(A),tuple(base+C*(math.cos(H)*K)+D*(math.sin(H)*K))]
			B+=F._lz_circulo(A,C,D,g*.25,12)
		else:
			L,M=float(I['ancho'])*.5,float(I['alto'])*.5;U=[A+C*L+D*M,A-C*L+D*M,A-C*L-D*M,A+C*L-D*M]
			for G in range(4):B+=[tuple(U[G]),tuple(U[(G+1)%4])]
			B+=[tuple(A),tuple(A+E*g*1.6)]
		V=A+E*g*(3.2 if J==P else 5.4 if J==W else 1.6)
		if J!=P:
			for lado in(C,-C,D,-D):B+=[tuple(V),tuple(V-E*g*.5+lado*g*.25)]
		return B
	def _draw_luces(A,mvp):
		if not A.light_mode or not A.luces:return
		for(G,B)in enumerate(A.luces):
			H=float(A._tam_pantalla(B[_F],LUZ_PANTALLA))*.5;E=A._lz_lineas(B,max(H,.001))
			if not E:continue
			D=np.asarray(E,dtype=np.float32)
			if not A._lz_vbo:A._lz_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(A._lz_vao);A._lz_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._lz_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,98304,_A,GL.GL_DYNAMIC_DRAW);GL.glEnableVertexAttribArray(0);GL.glVertexAttribPointer(0,3,GL.GL_FLOAT,GL.GL_FALSE,12,GL.ctypes.c_void_p(0))
			else:GL.glBindVertexArray(A._lz_vao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._lz_vbo)
			GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,D.nbytes,D);GL.glUseProgram(A.lprog);GL.glUniformMatrix4fv(A._lu[_G],1,GL.GL_FALSE,mvp)
			if G in A.luz_sels:F=_C,.63,_B,_C
			else:C=B[_l];m=max(_C,float(max(C)));F=.25+.75*C[0]/m,.25+.75*C[1]/m,.25+.75*C[2]/m,_C if B.get('activa',_E)else .35
			GL.glUniform4f(A._lu[_N],*F);GL.glDrawArrays(GL.GL_LINES,0,len(D))
		GL.glBindVertexArray(0)
	def _draw_luz_labels(A):
		if not A.light_mode or not A.luces:return
		GL.glBindVertexArray(0);GL.glUseProgram(0);B=QPainter(A);B.setRenderHint(QPainter.Antialiasing);D=QFont(A.font());D.setPointSize(10);D.setBold(_E);B.setFont(D);H=B.fontMetrics()
		for(I,E)in enumerate(A.luces):
			base=np.asarray(E[_F],dtype=np.float64);J=float(A._tam_pantalla(E[_F],LUZ_PANTALLA))*.5;K=base+np.array([_B,_B,J*2.4]);C=A._project(K)
			if C is _A:continue
			if not(0<=C[0]<=A.width()and 0<=C[1]<=A.height()):continue
			G=E[_w];ancho=H.horizontalAdvance(G);F=QPainterPath();F.addText(C[0]-ancho*.5,C[1],D,G);B.setPen(QPen(QColor(0,0,0),3.));B.setBrush(Qt.NoBrush);B.drawPath(F);B.setPen(Qt.NoPen);B.setBrush(QColor(255,200,90)if I in A.luz_sels else QColor(240,240,240));B.drawPath(F)
		B.end()
	def _fx_draw(A,mvp,datos,tex,alfa,aditivo=_D,desliz=_B):
		B=datos;C,D=A._fx_buffer();GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(A._u[_M],1 if tex else 0);GL.glUniform1i(A._u[_J],1);GL.glUniform1i(A._u[_P],1);GL.glUniform1f(A._u[_U],_C);GL.glUniform4f(A._u[_H],_C,_C,_C,alfa);GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glUniform2f(A._u[_K],_B,desliz);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindTexture(GL.GL_TEXTURE_2D,tex or A._white);GL.glBindVertexArray(C);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,D);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,B.nbytes,B);GL.glEnable(GL.GL_BLEND)
		if aditivo:GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE)
		else:GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA)
		GL.glDepthMask(GL.GL_FALSE);GL.glDisable(GL.GL_CULL_FACE);GL.glDrawArrays(GL.GL_TRIANGLES,0,len(B)*6);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA)
		if A.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND);GL.glBindVertexArray(0)
	@staticmethod
	def _quads(centros,ejes_r,ejes_u,colores):
		C=centros;D=len(C);E=(-1,-1,_B,_C),(1,-1,_C,_C),(1,1,_C,_B),(-1,-1,_B,_C),(1,1,_C,_B),(-1,1,_B,_B);A=np.zeros((D,6,9),dtype=np.float32)
		for(B,(F,G,H,I))in enumerate(E):A[:,B,0:3]=C+ejes_r*F+ejes_u*G;A[:,B,3]=H;A[:,B,4]=I
		A[:,:,5:9]=colores[:,_A,:];return A
	def _fx_mode(B):
		A=B._part_info
		if not A or not A.get(_c)or not(B.show_particles or B.force_particles):return
		if A.get(_d):return _d
		if A.get(_f):return _f
	def _draw_rays(A,mvp):
		if A._fx_mode()!=_d or A.scene is _A:return
		if A._part_dirty:A._part_setup()
		E,F=A._ancla();radio=F*RAYO_RADIO;Y=E[2]*RAYO_ALTURA if E[2]>_C else F*.35;G=A._part_img;Z=G.width/G.height if G else .5;C,H,N=[],[],[]
		for I in range(RAYO_RANURAS):
			a=random.Random(I*7919);O=a.uniform(1.6,4.2);P=A.anim_time+I*1.3;Q=int(P/O);R=P-Q*O
			if R>RAYO_VIDA:continue
			D=random.Random(I*104729+Q);b=D.uniform(_B,2.*np.pi);c=_C-R/RAYO_VIDA;S=D.randint(1,3)
			for T in range(S):d=T-(S-1)*.5;J=b+d*D.uniform(.3,.55)+D.uniform(-.04,.04);e=Y+D.uniform(.05,.25)*F*(1 if T%2 else-1)*D.random();C.append([E[0]+np.cos(J)*radio,E[1]+np.sin(J)*radio,e]);H.append(J);N.append((_C,_C,_C,c,_C if D.random()<.85 else Z))
		if not C:return
		C=np.asarray(C,dtype=np.float64);U=A._tam_pantalla(C,RAYO_PANTALLA);V=np.asarray(N,dtype=np.float64);ancho=U*V[:,4];K=np.argsort(np.asarray(H));B=np.asarray(H,dtype=np.float64)
		for W in range(1,len(K)):
			L,M=K[W-1],K[W];X=(ancho[L]+ancho[M])*.55/radio;f=B[M]-B[L]
			if 0<=f<X:B[M]=B[L]+X
		C[:,0]=E[0]+np.cos(B)*radio;C[:,1]=E[1]+np.sin(B)*radio;g=np.stack([-np.sin(B)*ancho*.5,np.cos(B)*ancho*.5,np.zeros(len(B))],axis=1);h=np.stack([np.zeros(len(B)),np.zeros(len(B)),U*.5],axis=1);i=A._quads(C,g,h,np.asarray(V[:,:4],dtype=np.float32));A._fx_draw(mvp,i,A._part_tex,_C,aditivo=_E)
	def set_splash_textures(A,imagenes):A._splash_imgs=list(imagenes or[]);A._salp_dirty=_E;A.update()
	def _salp_setup(A):
		for B in A._splash_texs:
			if B:GL.glDeleteTextures(1,[B])
		A._splash_texs=[A._subir_tex(B)for B in A._splash_imgs if B is not _A];A._salp_dirty=_D
	def _agua_fx(A):
		if not A.force_particles or A.scene is _A:return
		if A.splash_info and A.splash_info.get(_c):return A.splash_info
		if A._fx_mode()==_f:return A._part_info
	def _draw_water(A,mvp):
		C=A._agua_fx()
		if C is _A:return
		B,F=A._ancla();radio=A._radio_agua();D=float(C.get(_W,_B));E=A._quads(np.array([[B[0],B[1],D]]),np.array([[radio,_B,_B]]),np.array([[_B,radio,_B]]),np.array([[.5,.85,_C,_C]],dtype=np.float32));A._fx_draw(mvp,E,0,.13);A._draw_malla_agua(mvp,B,radio,D)
	def _draw_malla_agua(E,mvp,centro,radio,z):
		A=centro;F=radio/9e3;H=np.array([[.62,.62,.62,_C]],dtype=np.float32)
		for I in(0,1):
			B,C,D=[],[],[]
			for J in range(MALLA_AGUA+1):
				G=-radio+2.*radio*J/MALLA_AGUA
				if I:B.append([A[0],A[1]+G,z]);C.append([radio,_B,_B]);D.append([_B,F,_B])
				else:B.append([A[0]+G,A[1],z]);C.append([F,_B,_B]);D.append([_B,radio,_B])
			K=E._quads(np.asarray(B),np.asarray(C),np.asarray(D),np.tile(H,(len(B),1)));E._fx_draw(mvp,K,0,.3)
	def set_geiser(A,emisores,imagenes=_A):
		B=imagenes;A._geiser=list(emisores or[])
		if B is not _A:A._geiser_imgs=list(B);A._gei_dirty=_E
		A.update()
	def set_geiser_selection(A,indices):A._gei_sel={int(A)for A in indices or[]};A.update()
	def geiser_at(A,x,y):
		if not A._geiser or not A.show_geiser:return-1
		C=picking.ray_from_screen(A.mvp(),x,y,A.width(),A.height())
		if C is _A:return-1
		H,D=(np.asarray(A,dtype=np.float64)for A in C);E,dist=-1,_A
		for(I,F)in enumerate(A._geiser):
			base=np.asarray(F[_F],dtype=np.float64);J,ancho=A._gei_medida(F)
			for K in range(6):
				p=base+np.array([_B,_B,J*K/5.]);G=p-H;B=float(np.dot(G,D))
				if B<=0:continue
				L=float(np.linalg.norm(G-D*B))
				if L<=ancho and(dist is _A or B<dist):E,dist=I,B
		return E
	def _gei_medida(B,g):
		if g.get(_e,0)==0:return float(g[_W]),float(g['radio'])*2.2
		A=float(g[_W])*GEISER_BRUMA;return A*.8,A*.5
	def _gei_setup(A):
		for B in A._geiser_texs:
			if B:GL.glDeleteTextures(1,[B])
		A._geiser_texs=[A._subir_tex(B)for B in A._geiser_imgs if B is not _A];A._gei_dirty=_D
	def _draw_geiser(A,mvp):
		T='llama';S='humo';H=mvp
		if not A._geiser or not A.show_geiser:return
		if A._gei_dirty:A._gei_setup()
		if len(A._geiser_texs)<3:return
		U=A.anim_time if A.anim_preview else _B;W,C,K=A.basis();C=np.asarray(C,dtype=np.float64);K=np.asarray(K,dtype=np.float64);I=np.array([_B,_B,_C]);L=[(B,A)for(B,A)in enumerate(A._geiser)if A.get(_e,0)==0];O=[(B,A)for(B,A)in enumerate(A._geiser)if A.get(_e,0)!=0]
		def P(g):return list(g.get(_l,(_C,_C,_C,_C)))
		if L:
			Q=float(L[0][1]['velocidad'])*GEISER_RITMO*U
			for R in(S,T):
				D,E,F,G=[],[],[],[]
				for(V,B)in L:
					pos=np.asarray(B[_F],dtype=np.float64);M=float(B[_W]);ancho=float(B['radio'])
					if R==S:ancho*=2.4;M*=GEISER_HUMO
					D.append(pos+I*M*.5);E.append(C*ancho);F.append(I*M*.5);G.append(P(B))
				J=A._quads(np.asarray(D),np.asarray(E),np.asarray(F),np.asarray(G,dtype=np.float32))
				if R==T:A._fx_draw(H,J,A._geiser_texs[1],PART_ALFA,_E,Q)
				else:A._fx_draw(H,J,A._geiser_texs[2],_C,_D,Q*.25)
		if O:
			D,E,F,G=[],[],[],[]
			for(V,B)in O:N=float(B[_W])*GEISER_BRUMA;D.append(np.asarray(B[_F],dtype=np.float64)+I*N*.4);E.append(C*N*.5);F.append(K*N*.5);G.append(P(B))
			J=A._quads(np.asarray(D),np.asarray(E),np.asarray(F),np.asarray(G,dtype=np.float32));A._fx_draw(H,J,A._geiser_texs[2],.9)
		A._draw_geiser_marco(H,C,I)
	def _draw_geiser_marco(A,mvp,right,arriba):
		B=arriba;C=[C for(B,C)in enumerate(A._geiser)if B in A._gei_sel]
		if not C:return
		D,E,F,G=[],[],[],[]
		for H in C:I,ancho=A._gei_medida(H);D.append(np.asarray(H[_F],dtype=np.float64)+B*I*.5);E.append(right*ancho);F.append(B*I*.5);G.append([.35,.9,_C,_C])
		J=A._quads(np.asarray(D),np.asarray(E),np.asarray(F),np.asarray(G,dtype=np.float32));GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE);GL.glDisable(GL.GL_DEPTH_TEST);A._fx_draw(mvp,J,0,_C);GL.glEnable(GL.GL_DEPTH_TEST);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL)
	def _draw_inmersion(A):
		B=A.inmersion
		if not B or not A.force_particles or A.scene is _A:return
		if float(A.eye()[2])>=float(B.get(_W,_B)):return
		C=B.get(_l)or(.4,.6,_C);D=np.eye(4,dtype=np.float32);E=np.array([[_B,_B,_B]]);F=np.array([[_C,_B,_B]]);G=np.array([[_B,_C,_B]]);GL.glDisable(GL.GL_DEPTH_TEST);H=A._quads(E,F,G,np.array([[C[0],C[1],C[2],INMERSION_ALFA]],dtype=np.float32));A._fx_draw(D,H,0,_C);GL.glEnable(GL.GL_DEPTH_TEST)
	def water_hit(A,x,y):
		if A._agua_fx()is _A or A.scene is _A:return
		origen,B=picking.ray_from_screen(A.mvp(),x,y,A.width(),A.height());origen=np.asarray(origen,dtype=np.float64);B=np.asarray(B,dtype=np.float64);E=float(A._agua_fx().get(_W,_B))
		if abs(B[2])<1e-08:return
		C=(E-origen[2])/B[2]
		if C<=0:return
		p=origen+B*C;D,F=A._ancla();radio=A._radio_agua()
		if(p[0]-D[0])**2+(p[1]-D[1])**2>radio*radio:return
		return p
	def _radio_agua(A):C,B=A._ancla();return max(B*AGUA_RADIO,float(A.scene.radius)*1.2)
	def _tam_gota(A):return max(.2,float(A.scene.radius)*.00073)
	def _salp_ranura(B,papel):
		A=len(B._splash_imgs)
		if A<=1:return 0
		return min(papel,A-1)
	def splash_burst(A,punto):
		if A._part_dirty:A._part_setup()
		B=A._tam_gota();C=random.Random(int(A.anim_time*997));base=np.asarray(punto,dtype=np.float64);G=np.zeros(3);A._splash.append((A.anim_time,base.copy(),G,B*.6,SALP_VIDA,A._salp_ranura(0),_E,B*SALP_ONDA*.8))
		for F in range(3):A._splash.append((A.anim_time+.35+.33*F,base.copy(),G,B*.5,SALP_VIDA*1.6,A._salp_ranura(2),_E,B*SALP_ONDA))
		for H in range(5):pos=base+np.array([C.uniform(-.3,.3)*B,C.uniform(-.3,.3)*B,_B]);D=np.array([C.uniform(-.2,.2)*B,C.uniform(-.2,.2)*B,B*SALP_SUBE*C.uniform(.5,.9)]);A._splash.append((A.anim_time,pos,D,B*SALP_BRUMA*C.uniform(.8,1.3),SALP_VIDA,A._salp_ranura(1),_D,_B))
		for F in range(18):E=2.*np.pi*F/18+C.uniform(-.15,.15);lado=B*SALP_LADO*C.uniform(.4,.9);pos=base+np.array([np.cos(E)*B*.3,np.sin(E)*B*.3,_B]);D=np.array([np.cos(E)*lado,np.sin(E)*lado,B*SALP_SUBE*C.uniform(.55,.9)]);A._splash.append((A.anim_time,pos,D,B*C.uniform(.6,1.1),SALP_VIDA,A._salp_ranura(3),_D,_B))
		for H in range(10):pos=base+np.array([C.uniform(-.2,.2)*B,C.uniform(-.2,.2)*B,_B]);D=np.array([C.uniform(-.3,.3)*B,C.uniform(-.3,.3)*B,B*SALP_SUBE*C.uniform(1.1,1.6)]);A._splash.append((A.anim_time,pos,D,B*C.uniform(.4,.8),SALP_VIDA,A._salp_ranura(4),_D,_B))
		del A._splash[:-320];A.update()
	def splash_trail(B,punto,avance=_A):
		F=avance
		if B._part_dirty:B._part_setup()
		A=B._tam_gota();D=random.Random(int(B.anim_time*4093));base=np.asarray(punto,dtype=np.float64)
		if F is _A or np.linalg.norm(F[:2])<1e-06:C=np.array([_C,_B])
		else:C=np.asarray(F[:2],dtype=np.float64);C=C/np.linalg.norm(C)
		lado=np.array([-C[1],C[0]])
		for I in range(6):G=D.uniform(-_C,_C);pos=base+np.array([lado[0]*G*A*.9,lado[1]*G*A*.9,-A*SALP_HUNDE]);H=lado*G*A*ESTELA_ABRE;E=-C*A*ESTELA_ATRAS*D.uniform(1.6,2.6);J=np.array([H[0]+E[0],H[1]+E[1],A*ESTELA_SUBE*D.uniform(.5,_C)]);B._splash.append((B.anim_time,pos,J,A*D.uniform(.75,1.28),ESTELA_VIDA,B._salp_ranura(4),_D,_B))
		for I in range(2):pos=base+np.array([D.uniform(-.4,.4)*A,D.uniform(-.4,.4)*A,-A*SALP_HUNDE]);E=-C*A*ESTELA_ATRAS*D.uniform(.8,1.4);B._splash.append((B.anim_time,pos,np.array([E[0],E[1],A*ESTELA_SUBE]),A*SALP_BRUMA*.6,ESTELA_VIDA,B._salp_ranura(1),_D,_B))
		del B._splash[:-320];B.update()
	def _draw_splash(A,mvp):
		if not A._splash:return
		if A._salp_dirty:A._salp_setup()
		I=A.anim_time;F=[A for A in A._splash if _B<=I-A[0]<A[4]];A._splash=F
		if not F:return
		R=A._tam_gota()*SALP_GRAV;Y,G,H=A.basis();G=np.asarray(G,dtype=np.float64);H=np.asarray(H,dtype=np.float64);J={}
		for(S,p,T,K,L,D,E,U)in F:
			B=I-S;alfa=max(_B,_C-(B/L)**2)
			if E:pos=p.copy();M=K+U*(B/L);N=np.array([M,_B,_B]),np.array([_B,M,_B])
			else:pos=p+T*B;pos[2]-=.5*R*B*B;N=_A
			J.setdefault((D,E),[]).append((pos,K,alfa,N))
		for((D,E),C)in sorted(J.items()):
			tex=A._splash_texs[D]if D<len(A._splash_texs)else A._part_tex;V=np.asarray([A[0]for A in C],dtype=np.float64);W=np.asarray([(_C,_C,_C,A[2])for A in C],dtype=np.float32)
			if E:O=np.asarray([A[3][0]for A in C],dtype=np.float64);P=np.asarray([A[3][1]for A in C],dtype=np.float64)
			else:Q=np.asarray([A[1]for A in C],dtype=np.float64)[:,_A];O=G*Q*.5;P=H*Q*.5
			X=A._quads(V,O,P,W);A._fx_draw(mvp,X,tex,PART_ALFA*.65)
	def set_anim_tex(A,mapa,ciclos):A._anim_map=dict(mapa or{});A._anim_ciclos=list(ciclos or[]);A.update()
	def _tex_de(A,d):
		if A._rotas and d.part.anim:
			F=A._rotas.get(d.tex)
			if F is not _A:return F
		if not A.show_anim_tex or not A._anim_map:return d.tex
		D=A._anim_map.get((d.part.group,d.part.index))
		if D is _A or D>=len(A._anim_ciclos):return d.tex
		if A._anim_lejos(d):return d.tex
		E=A._anim_ciclos[D];refs=E['refs'];C=len(refs)
		if C<2:return d.tex
		G=int(A.anim_time/max(.01,float(E['value'])*ANIM_ESCALA))
		if int(E['kind'])&1:B=G%C
		else:
			H=2*C-2;B=G%H
			if B>=C:B=H-B
		return refs[B]
	def _anim_lejos(A,d):
		if A._anim_far is _A:return _D
		clave=d.part.group,d.part.index
		if clave not in A._cull_idx:return _D
		return bool(A._anim_far[A._cull_idx[clave]])
	def set_objetos(A,objetos):A._objetos=list(objetos or[]);A._obj_dirty=_E;A.update()
	def _objetos_setup(A):
		if A._obj_vbo:GL.glDeleteBuffers(1,[A._obj_vbo]);GL.glDeleteVertexArrays(1,[A._obj_vao]);A._obj_vao=A._obj_vbo=0
		for E in A._obj_texs:
			if E:GL.glDeleteTextures(1,[E])
		A._obj_texs,A._obj_runs=[],[];A._obj_dirty=_D;A._obj_frame=_A;C=[]
		for F in A._objetos:
			for B in F['capas']:C.append((F,B))
		A._obj_bloques=C
		if not C:return
		D=A._obj_vertices(A.obj_tiempo);A._obj_cache=D;A._obj_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(A._obj_vao);A._obj_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._obj_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,D.nbytes,D,GL.GL_STATIC_DRAW)
		for(G,size,J)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(G);GL.glVertexAttribPointer(G,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(J))
		GL.glBindVertexArray(0);H=0
		for(K,B)in C:I=B.get(_m);A._obj_texs.append(A._subir_tex(I)if I is not _A else 0);A._obj_runs.append((H,len(B[_Q])));H+=len(B[_Q])
	def _obj_vertices(D,t):
		trozos=[];indices={id(B):A for(A,B)in enumerate(D._objetos)}
		for(A,C)in D._obj_bloques:
			if indices.get(id(A),-1)in D.obj_ocultos:trozos.append(C[_Q][:0]);continue
			E=C[_Q].copy()
			if A.get(_R):I=D._frame_objeto(t,indices.get(id(A),0),A.get(_x,1));J,K=epck3.pose(_A,I,A[_V],A[_R]);B=epck3.deformar(C,A[_R],J,K)
			else:B=E[:,0:3]
			giro=-math.radians(float(A.get(_S,_B)or _B))
			if giro:C,F=math.cos(giro),math.sin(giro);G,H=B[:,0].copy(),B[:,2].copy();B=B.copy();B[:,0]=G*C-H*F;B[:,2]=G*F+H*C
			E[:,0:3]=scene.conv_array(B)+np.asarray(A.get(_F,(_B,_B,_B)),dtype=np.float32);trozos.append(E)
		return np.concatenate(trozos).astype(np.float32)
	def set_objeto_mode(A,on):
		A.objeto_mode=bool(on)
		if not on:A.end_obj_edit(_D);A.obj_sels.clear()
		A.update()
	def set_objetos_ocultos(A,indices):
		B={int(A)for A in indices or[]}
		if B==A.obj_ocultos:return
		A.obj_ocultos=B;A._obj_frame=_A;A.update()
	def set_objetos_selection(A,indices):
		A.obj_sels={int(B)for B in indices or[]if 0<=int(B)<len(A._objetos)};A._ob_ref=min(A.obj_sels)if A.obj_sels else-1
		if A.pose_mode and not A.obj_sels:A.set_pose_mode(_D)
		A.update()
	def _obj_esfera(A,o):
		C=getattr(A,_n,_A);trozos=[]
		if C is not _A:
			for(D,(G,I))in enumerate(A._obj_bloques):
				if G is o and D<len(A._obj_runs):E,H=A._obj_runs[D];trozos.append(C[E:E+H,0:3])
		if trozos:B=np.concatenate(trozos).astype(np.float64)
		else:B=scene.conv_array(np.concatenate([A[_Q][:,0:3]for A in o['capas']])).astype(np.float64);B+=np.asarray(o.get(_F,(_B,_B,_B)),dtype=np.float64)
		F=B.mean(axis=0);radio=float(np.linalg.norm(B-F,axis=1).max());return F,max(radio,8.)
	def objeto_at(A,x,y):
		D=getattr(A,_n,_A)
		if not A._objetos or not A.show_objetos or D is _A:return-1
		E=picking.ray_from_screen(A.mvp(),x,y,A.width(),A.height())
		if E is _A:return-1
		I,J=(np.asarray(A,dtype=np.float64)for A in E);indices={id(B):A for(A,B)in enumerate(A._objetos)};F,dist=-1,_A
		for(G,(K,L))in enumerate(A._obj_bloques):
			if G>=len(A._obj_runs):break
			H,B=A._obj_runs[G];B-=B%3
			if B<3:continue
			p=D[H:H+B,0:3].astype(np.float64).reshape(-1,3,3);C=picking.intersect(_A,(p[:,0],p[:,1],p[:,2]),np.ones(len(p),dtype=bool),I,J)
			if C is _A:continue
			if dist is _A or float(C[1])<dist:F,dist=indices.get(id(K),-1),float(C[1])
		return F
	def start_obj_edit(A,modo):
		if not A.obj_sels or A._ob_mode is not _A:return _D
		if A._ob_ref not in A.obj_sels:A._ob_ref=min(A.obj_sels)
		pos=A.mapFromGlobal(QCursor.pos())
		if not A.rect().contains(pos):pos=A._last
		base=A._objetos[A._ob_ref][_F];B=A._suelo(pos.x(),pos.y(),float(base[2]));A._ob_ancla=(float(B[0]),float(B[1]))if B is not _A else(float(base[0]),float(base[1]));A._ob_pixel=pos;A._ob_mode=modo;A._ob_eje=_A;A.pose_mode=_D;A.hueso_sel=-1;A._ob_base={B:(tuple(float(A)for A in A._objetos[B][_F]),float(A._objetos[B].get(_S,_B)))for B in A.obj_sels};A._announce(_tr('Mover objeto')if modo==_L else _tr('Girar objeto'));return _E
	def set_obj_eje(A,eje):A._ob_eje=_A if A._ob_eje==eje else eje;B={0:_tr(_y),1:_tr(_z),2:_tr('solo Z')};A._announce(B.get(A._ob_eje,_tr('libre')))
	def _obj_drag(A,x,y):
		if A._ob_mode is _A:return
		B,O=A._ob_base[A._ob_ref];F=(x-A._ob_pixel.x())/max(1,A.width());G=(A._ob_pixel.y()-y)/max(1,A.height())
		if A._ob_mode==_L:
			P,I,J=(np.asarray(A,dtype=np.float64)for A in A.basis());C=max(_C,A._escala_hasta(B))
			if A._ob_eje is _A:H=I*(F*C)+J*(G*C)
			else:D=np.zeros(3);D[A._ob_eje]=_C;H=D*A._avance_pantalla(B,D,F,G)*C
			for(E,(K,Q))in A._ob_base.items():A._objetos[E][_F]=np.array(K,np.float64)+H
		else:
			p=A._suelo(x,y,B[2])
			if p is _A:return
			L=math.degrees(math.atan2(p[1]-B[1],p[0]-B[0]));M=math.degrees(math.atan2(A._ob_ancla[1]-B[1],A._ob_ancla[0]-B[0]))
			for(E,(R,N))in A._ob_base.items():A._objetos[E][_S]=N-(L-M)
		A._obj_frame=_A;A.update()
	def _avance_pantalla(A,punto,eje,dx,dy):
		B=punto;C,H=A._a_pantalla(B);D,I=A._a_pantalla(np.asarray(B,dtype=np.float64)+eje*max(_C,A.dist*.02))
		if C is _A or D is _A:return dy
		E=D-C;F=float(np.linalg.norm(E))
		if F<1e-06:return dy
		G=np.array([dx*A.width(),-dy*A.height()]);return float(np.dot(G,E/F))/max(1,A.height())
	def _escala_hasta(A,punto):B=np.asarray(A.eye(),dtype=np.float64);C=np.asarray(A.basis()[0],dtype=np.float64);D=abs(float(np.dot(np.asarray(punto,dtype=np.float64)-B,C)));return max(_C,2.*math.tan(math.radians(25.))*D)
	def _suelo_vertical(B,x,y,base):
		C=picking.ray_from_screen(B.mvp(),x,y,B.width(),B.height())
		if C is _A:return
		D,E=(np.asarray(A,dtype=np.float64)for A in C);F=np.asarray(B.basis()[0],dtype=np.float64);A=np.array([F[0],F[1],_B])
		if np.linalg.norm(A)<1e-06:return
		A/=np.linalg.norm(A);G=float(np.dot(E,A))
		if abs(G)<1e-08:return
		H=float(np.dot(np.asarray(base,dtype=np.float64)-D,A))/G;return float((D+E*H)[2])if H>0 else _A
	def end_obj_edit(A,aplicar):
		if A._ob_mode is _A:return
		B=_A
		if aplicar:B=[(A._objetos[B].get('registro',-1),tuple(float(A)for A in A._objetos[B][_F]),float(A._objetos[B].get(_S,_B)))for B in sorted(A.obj_sels)]
		else:
			for(C,(D,E))in A._ob_base.items():A._objetos[C][_F]=np.array(D,np.float32);A._objetos[C][_S]=E
		A._ob_mode=_A;A._ob_base=_A;A._obj_frame=_A;A.update()
		if B:A.objeto_edited.emit(B)
	def set_pose_mode(A,on):
		B=bool(on)and bool(A.obj_sels)
		if B==A.pose_mode:return
		A.pose_mode=B;A.hueso_sel=-1 if not B else 0
		if B:A.set_obj_play(_D)
		A.pose_mode_changed.emit(A.pose_mode)
		if B:A.hueso_selection.emit(A.hueso_sel)
		A.update()
	def set_hueso(A,indice):A.hueso_sel=int(indice);A.update()
	def _pose_actual(A):
		if A._ob_ref<0 or A._ob_ref>=len(A._objetos):return
		B=A._objetos[A._ob_ref]
		if not B.get(_R):return
		F=A.obj_frame_de(A._ob_ref);I,G=epck3.pose(_A,F,B[_V],B[_R]);base=np.asarray(B.get(_F,(_B,_B,_B)),dtype=np.float64);giro=-math.radians(float(B.get(_S,_B)or _B));C,D=math.cos(giro),math.sin(giro);E=[]
		for(H,J)in enumerate(B[_R]):p=np.asarray(G[H],dtype=np.float64);p=np.array([p[0]*C-p[2]*D,p[1],p[0]*D+p[2]*C]);E.append(scene.conv_array(p.reshape(1,3).astype(np.float32))[0]+base)
		return B,E
	def _huesos_segmentos(O):
		J=O._pose_actual()
		if J is _A:return
		F,B=J;K={}
		for(G,C)in enumerate(F[_R]):
			if C[_X]>=0:K.setdefault(C[_X],[]).append(G)
		D=[float(np.linalg.norm(np.asarray(B[C])-np.asarray(B[A[_X]])))for(C,A)in enumerate(F[_R])if A[_X]>=0];D=[A for A in D if A>.001];base=sum(D)/len(D)if D else 2e1;radio=max(_C,base*.22);H=np.array([_B,_B,_C]);L=[]
		for(G,C)in enumerate(F[_R]):
			A=np.asarray(B[G],dtype=np.float64);M=K.get(G,[])
			if M:E=np.asarray(B[M[0]],dtype=np.float64)
			elif C[_X]>=0:p=np.asarray(B[C[_X]],dtype=np.float64);N=A-p;I=float(np.linalg.norm(N));E=A+N/I*min(I,base)if I>.001 else A+H*base
			else:E=A+H*base
			if float(np.linalg.norm(E-A))<.001:E=A+H*base*.6
			L.append((A,E))
		return F,L,radio
	def _octaedro(K,a,b,grosor):
		A=b-a;C=float(np.linalg.norm(A))
		if C<1e-06:return
		A=A/C;J=np.array([_B,_B,_C])if abs(A[2])<.9 else np.array([_C,_B,_B]);B=np.cross(A,J);B/=np.linalg.norm(B);F=np.cross(A,B);D=min(grosor,C*.18);E=a+A*C*.15;G=[E+B*D,E+F*D,E-B*D,E-F*D];tris=[]
		for H in range(4):p,I=G[H],G[(H+1)%4];tris+=[(a,p,I),(b,I,p)]
		return tris
	def _caras(I,tris,color):
		E=len(tris);D=_C,.86,.72,.6;A=np.zeros((E,6,9),dtype=np.float32);base=np.asarray(color,dtype=np.float32)
		for(B,(p,F,C))in enumerate(tris):
			for(G,H)in enumerate((p,F,C,p,C,C)):A[B,G,0:3]=H
			A[B,:,5:8]=base[:3]*D[B%len(D)];A[B,:,8]=base[3]
		return A
	def start_hueso_edit(A,modo):
		if A.hueso_sel<0 or A._hs_mode is not _A:return
		B=A._huesos_segmentos()
		if B is _A:return
		A._hs_mode=modo;A._hs_eje=_A;A._hs_base=_B,_B,_B;A._hs_ancla=A.mapFromGlobal(QCursor.pos());A._hs_delta=np.zeros(3,dtype=np.float64);A._hs_ejes=A._ejes_objeto();A._hs_escala=max(_C,A._escala_pantalla());A._hs_punto=np.asarray(B[1][A.hueso_sel][0],dtype=np.float64)if 0<=A.hueso_sel<len(B[1])else _A;A._announce(_tr('Mover hueso')if modo==_L else _tr('Girar hueso'))
	def set_hueso_eje(A,eje):A._hs_eje=_A if A._hs_eje==eje else eje;B={0:_tr(_y),1:_tr(_z),2:_tr('solo Z')};A._announce(B.get(A._hs_eje,_tr('libre')))
	def _ejes_objeto(A):
		C=A._objetos[A._ob_ref]if 0<=A._ob_ref<len(A._objetos)else _A;F,G,H=(np.asarray(A,dtype=np.float64)for A in A.basis());giro=math.radians(float(C.get(_S,_B)or _B))if C else _B;D,E=math.cos(giro),math.sin(giro)
		def B(v):A,C,B=float(v[0]),-float(v[2]),float(v[1]);return np.array([A*D-B*E,C,A*E+B*D])
		return B(F),B(G),B(H)
	def _eje_visor_a_objeto(A,k):B=np.zeros(3);B[k]=_C;C=A._objetos[A._ob_ref]if 0<=A._ob_ref<len(A._objetos)else _A;giro=math.radians(float(C.get(_S,_B)or _B))if C else _B;D,E=math.cos(giro),math.sin(giro);F,H,G=float(B[0]),-float(B[2]),float(B[1]);return np.array([F*D-G*E,H,F*E+G*D])
	def _hueso_drag(A,x,y):
		if A._hs_mode is _A:return
		C=(x-A._hs_ancla.x())/max(1,A.width());D=(A._hs_ancla.y()-y)/max(1,A.height());G,H,I=A._hs_ejes
		if A._hs_mode==_L:
			E=A._hs_escala
			if A._hs_eje is _A:F=H*(C*E)+I*(D*E)
			else:B=A._eje_visor_a_objeto(A._hs_eje);F=B*A._avance_en_eje(B,C,D)*E
			A._hs_delta=F
		else:B=G if A._hs_eje is _A else A._eje_visor_a_objeto(A._hs_eje);A._hs_eje_giro=B;J=C+D if A._hs_eje is _A else A._avance_en_eje(B,C,D);A._hs_delta=np.array([J*math.pi,_B,_B])
		A._hueso_previo();A.update()
	def _avance_en_eje(A,eje,dx,dy):
		B=eje;base=getattr(A,'_hs_punto',_A)
		if base is _A:return dy
		J=A._objetos[A._ob_ref];giro=-math.radians(float(J.get(_S,_B)or _B));E,F=math.cos(giro),math.sin(giro);C=np.array([B[0]*E-B[2]*F,B[1],B[0]*F+B[2]*E]);C=np.array([C[0],C[2],-C[1]]);G,L=A._a_pantalla(base);H,M=A._a_pantalla(base+C*max(_C,A.dist*.02))
		if G is _A or H is _A:return dy
		D=H-G;I=float(np.linalg.norm(D))
		if I<1e-06:return dy
		D=D/I;K=np.array([dx*A.width(),-dy*A.height()]);return float(np.dot(K,D))/max(1,A.height())
	def _escala_pantalla(A):
		B=A._huesos_segmentos();C=_A
		if B is not _A and 0<=A.hueso_sel<len(B[1]):C=B[1][A.hueso_sel][0]
		if C is _A:return max(_C,A.dist)
		D=np.asarray(A.eye(),dtype=np.float64);E=np.asarray(A.basis()[0],dtype=np.float64);F=abs(float(np.dot(np.asarray(C,dtype=np.float64)-D,E)));return max(_C,2.*math.tan(math.radians(25.))*F)
	@staticmethod
	def _eje_angulo(eje,ang):
		C=float(np.linalg.norm(eje))
		if C<1e-09:return np.eye(3)
		A=eje/C;B=np.array([[_B,-A[2],A[1]],[A[2],_B,-A[0]],[-A[1],A[0],_B]]);return np.eye(3)+math.sin(ang)*B+(_C-math.cos(ang))*(B@B)
	@classmethod
	def _a_euler_inv(B,m):A=B._a_euler(m);return np.array([-A[0],A[1],-A[2]])
	@staticmethod
	def _a_euler(m):
		A=math.hypot(float(m[0,0]),float(m[1,0]))
		if A>1e-06:return np.array([math.atan2(m[2,1],m[2,2]),math.atan2(-m[2,0],A),math.atan2(m[1,0],m[0,0])])
		return np.array([math.atan2(-m[1,2],m[1,1]),math.atan2(-m[2,0],A),_B])
	def _hueso_previo(A):
		D=A._objetos[A._ob_ref]if 0<=A._ob_ref<len(A._objetos)else _A
		if D is _A or A.hueso_sel>=len(D[_V]):return
		C=D[_V][A.hueso_sel];E=round(A.obj_frame_de(A._ob_ref));B=int(np.argmin(np.abs(C['frames']-E)))
		if getattr(A,'_hs_orig',_A)is _A:A._hs_orig=C[_g][B].copy(),C[_S][B].copy(),B
		F,G,B=A._hs_orig
		if A._hs_mode==_L:C[_g][B]=F+A._tras_delta().astype(np.float32)
		else:C[_S][B]=A._giro_nuevo(G).astype(np.float32)
		A._obj_frame=_A
	def _tras_delta(A):
		B=A._objetos[A._ob_ref]if 0<=A._ob_ref<len(A._objetos)else _A
		if B is _A or A.hueso_sel>=len(B[_R]):return A._hs_delta
		C=B[_R][A.hueso_sel][_X]
		if C<0:return A._hs_delta
		D,E=epck3.pose(_A,A.obj_frame_de(A._ob_ref),B[_V],B[_R]);return np.asarray(D[C],dtype=np.float64).T@A._hs_delta
	def _giro_nuevo(A,base):
		B=getattr(A,'_hs_eje_giro',_A)
		if B is _A:return np.asarray(base,dtype=np.float64)
		C=epck3._rotacion(*[float(A)for A in base]);m=A._eje_angulo(B,float(A._hs_delta[0]))@C;return A._a_euler_inv(m)
	def end_hueso_edit(A,aplicar):
		if A._hs_mode is _A:return
		G,H=A._hs_mode,A._tras_delta().copy();B=A._hs_orig[1].copy()if A._hs_orig is not _A else np.zeros(3);I=A._giro_nuevo(np.asarray(B,dtype=np.float64))
		if not aplicar and A._hs_orig is not _A and 0<=A._ob_ref<len(A._objetos):E=A._objetos[A._ob_ref];C=E[_V][A.hueso_sel];F,B,D=A._hs_orig;C[_g][D]=F;C[_S][D]=B
		if aplicar and A._hs_orig is not _A:A.pose_sucia=_E
		A._hs_mode=_A;A._hs_orig=_A;A._hs_delta=np.zeros(3);A._obj_frame=_A;A.update()
		if aplicar:A._announce(_tr('Pose cambiada · I para guardarla en una clave'))
	def _draw_esqueleto(A,mvp):
		B=A._huesos_segmentos()
		if B is _A:return
		H,C,radio=B;GL.glDisable(GL.GL_DEPTH_TEST)
		for(D,(E,F))in enumerate(C):
			tris=A._octaedro(E,F,radio)
			if not tris:continue
			G=(_C,.62,.06,_C)if D==A.hueso_sel else(.62,.64,.68,_C);A._fx_draw(mvp,A._caras(tris,G),0,_C)
		GL.glEnable(GL.GL_DEPTH_TEST)
	def _a_pantalla(A,punto):
		B=punto;m=np.asarray(A.mvp(),dtype=np.float64).T;p=m@np.array([B[0],B[1],B[2],_C])
		if p[3]<=1e-06:return _A,_A
		return np.array([(p[0]/p[3]*.5+.5)*A.width(),(_C-(p[1]/p[3]*.5+.5))*A.height()]),float(p[3])
	def hueso_at(C,x,y):
		E=C._huesos_segmentos()
		if E is _A:return-1
		S,M,T=E;F=np.array([float(x),float(y)]);G,D=-1,_A
		for(N,(O,P))in enumerate(M):
			A,H=C._a_pantalla(O);I,Q=C._a_pantalla(P)
			if A is _A or I is _A:continue
			B=I-A;J=float(np.dot(B,B));K=_B if J<1e-09 else max(_B,min(_C,float(np.dot(F-A,B))/J));L=float(np.linalg.norm(F-(A+B*K)))
			if L>18.:continue
			R=H+(Q-H)*K;clave=round(L/6.),R
			if D is _A or clave<D:G,D=N,clave
		return G
	def _distancia_segmento(K,o,d,a,b):
		A=b-a;H=o-a;C=float(np.dot(d,d));B=float(np.dot(d,A));I=float(np.dot(A,A));E=float(np.dot(d,H));J=float(np.dot(A,H));F=C*I-B*B
		if F<1e-09:return _A,_A
		G=(B*J-I*E)/F;D=(C*J-B*E)/F;D=max(_B,min(_C,D));G=max(_B,(B*D-E)/C)if C>1e-09 else _B;return G,float(np.linalg.norm(o+d*G-(a+A*D)))
	def _draw_obj_seleccion(A,mvp):
		if not A.obj_sels or not A._obj_vao:return
		GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(A._u[_M],0);GL.glUniform1i(A._u[_J],0);GL.glUniform1i(A._u[_P],0);GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glBindVertexArray(A._obj_vao);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE)
		if A.pose_mode:GL.glEnable(GL.GL_POLYGON_OFFSET_LINE);GL.glPolygonOffset(-_C,-2.)
		else:GL.glDisable(GL.GL_DEPTH_TEST)
		GL.glDisable(GL.GL_CULL_FACE);indices={id(B):A for(A,B)in enumerate(A._objetos)}
		for(B,(D,G))in enumerate(A._obj_bloques):
			C=indices.get(id(D),-1)
			if C not in A.obj_sels or B>=len(A._obj_runs):continue
			if A.pose_mode:GL.glUniform4f(A._u[_H],.25,.95,.65,_C)
			elif C==A._ob_ref:GL.glUniform4f(A._u[_H],_C,.78,.1,_C)
			else:GL.glUniform4f(A._u[_H],.87,.45,.05,_C)
			E,F=A._obj_runs[B];GL.glDrawArrays(GL.GL_TRIANGLES,E,F)
		GL.glEnable(GL.GL_DEPTH_TEST);GL.glPolygonOffset(_B,_B);GL.glDisable(GL.GL_POLYGON_OFFSET_LINE)
		if A.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL);GL.glUniform4f(A._u[_H],_C,_C,_C,_C);GL.glUniform1i(A._u[_P],1);GL.glBindVertexArray(0)
	def set_obj_play(A,on):A.obj_play=bool(on);A.objeto_play.emit(A.obj_play);A.update()
	def set_obj_frame(A,frame):A.obj_tiempo=float(frame)/OBJ_FPS;A._obj_frame=_A;A.update()
	def pose_viva(A,hueso):
		D=hueso;B=A._objetos[A._ob_ref]if 0<=A._ob_ref<len(A._objetos)else _A
		if B is _A or D>=len(B[_V]):return
		C=B[_V][D];F=round(A.obj_frame_de(A._ob_ref));E=int(np.argmin(np.abs(C['frames']-F)));return C[_g][E].copy(),C[_S][E].copy()
	def _frame_objeto(D,t,indice,duracion):
		A=indice;B=max(1,int(duracion));C=_B
		if A!=D._ob_ref:C=A*DESFASE_OBJ*OBJ_FPS%B
		return(t*OBJ_FPS+C)%B
	def obj_frame_de(A,indice):
		B=indice
		if not 0<=B<len(A._objetos):return _B
		return A._frame_objeto(A.obj_tiempo,B,A._objetos[B].get(_x,1))
	def _draw_objetos(A,mvp):
		B=mvp
		if A._obj_dirty:A._objetos_setup()
		if not A._obj_vao or not A.show_objetos:return
		C=A.obj_tiempo
		if A._obj_frame!=C and any(A.get(_R)for A in A._objetos):D=A._obj_vertices(C);A._obj_cache=D;GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._obj_vbo);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,D.nbytes,D);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,0);A._obj_frame=C
		GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,B);GL.glUniform1i(A._u[_M],1);GL.glUniform1i(A._u[_J],1);GL.glUniform1i(A._u[_P],1);GL.glUniform1f(A._u[_U],GANANCIA_COLOR);GL.glUniform4f(A._u[_H],_C,_C,_C,_C);GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glUniform2f(A._u[_K],_B,_B);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindVertexArray(A._obj_vao);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDisable(GL.GL_CULL_FACE)
		for(tex,(E,F))in zip(A._obj_texs,A._obj_runs):GL.glUniform1i(A._u[_M],1 if tex else 0);GL.glBindTexture(GL.GL_TEXTURE_2D,tex or A._white);GL.glDrawArrays(GL.GL_TRIANGLES,E,F)
		if A.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glDisable(GL.GL_BLEND);GL.glUniform1i(A._u[_J],0);GL.glUniform1f(A._u[_U],getattr(A.scene,_o,GANANCIA_COLOR));GL.glBindVertexArray(0)
		if A.objeto_mode or A.objeto_pick:
			A._draw_obj_seleccion(B)
			if A.pose_mode:A._draw_esqueleto(B)
	def set_tormenta(A,info,imagenes=_A):A._tor_info=info;A._tor_imgs=list(imagenes or[]);A._tor_dirty=_E;A.update()
	def _tor_setup(A):
		for B in A._tor_texs:
			if B:GL.glDeleteTextures(1,[B])
		A._tor_texs=[A._subir_tex(B)for B in A._tor_imgs if B is not _A];A._tor_dirty=_D
	def _draw_tormenta(A,mvp):
		B=A._tor_info
		if not B or not B.get(_c)or not A.force_particles or A.scene is _A:return
		if A._tor_dirty:A._tor_setup()
		C,radio=A._ancla();A._draw_lluvia(mvp,radio)
		if B.get(_d):A._draw_rayos_bt3(mvp)
	def _draw_lluvia(B,mvp,radio):A=max(12e1,radio*TOR_CAJA);E=np.random.default_rng(11);base=(E.random((TOR_GOTAS,3))-.5)*2.*A;H=E.uniform(.7,1.4,TOR_GOTAS);F=np.asarray(B.eye(),dtype=np.float64);D,C,L=B.basis();D=np.asarray(D,dtype=np.float64);C=np.asarray(C,dtype=np.float64);G=A*TOR_LARGO;base[:,2]-=B.anim_time*A*TOR_CAIDA*H;base[:,2]=np.mod(base[:,2]+A,2.*A)-A;pos=F+C*base[:,0:1]+D*(base[:,1:2]+A*.5);pos[:,2]=F[2]+base[:,2];I=np.tile(C*G*TOR_ANCHO,(TOR_GOTAS,1));J=np.tile(np.array([_B,_B,G*.5]),(TOR_GOTAS,1));K=np.tile(np.array(TOR_GRIS+(TOR_ALFA,),dtype=np.float32),(TOR_GOTAS,1));B._fx_draw(mvp,B._quads(pos,I,J,K),0,_C)
	def _draw_rayos_bt3(A,mvp):
		D,G=A._ancla();radio=G*RAYO_RADIO;N=D[2]*RAYO_ALTURA if D[2]>_C else G*.35
		for E in range(RAYO_RANURAS):
			O=random.Random(E*7919+13);H=O.uniform(*TOR_PERIODO);I=A.anim_time+E*2.7;J=int(I/H);K=I-J*H
			if K>TOR_VIDA:continue
			F=random.Random(E*104729+J);C=F.uniform(_B,2.*np.pi);P=_C-K/TOR_VIDA;pos=np.array([[D[0]+np.cos(C)*radio,D[1]+np.sin(C)*radio,N]]);B=A._tam_pantalla(pos,TOR_PANTALLA);Q=np.array([[-np.sin(C)*B[0]*.25,np.cos(C)*B[0]*.25,_B]]);R=np.array([[_B,_B,B[0]*.5]]);L=np.array([[_C,_C,_C,P]],dtype=np.float32);M=pos.copy();M[0][2]+=B[0]*.75;S=np.array([[-np.sin(C)*B[0]*TOR_DESTELLO,np.cos(C)*B[0]*TOR_DESTELLO,_B]]);T=np.array([[_B,_B,B[0]*TOR_DESTELLO*.45]]);A._fx_draw(mvp,A._quads(M,S,T,L),A._tor_tex(3+F.randrange(3)),_C,aditivo=_E);A._fx_draw(mvp,A._quads(pos,Q,R,L),A._tor_tex(F.randrange(RAYO_RANURAS)),_C,aditivo=_E)
	def _tor_tex(A,ranura):B=ranura;return A._tor_texs[B]if B<len(A._tor_texs)else 0
	def set_barrier(A,mesh,img):A._barrier=mesh;A._barrier_img=img;A._bar_dirty=_E;A.update()
	def _draw_barrier(A,mvp):
		if A._barrier is _A or not A.show_limits:return
		if A._bar_dirty:
			if A._bar_vbo:GL.glDeleteBuffers(1,[A._bar_vbo]);GL.glDeleteVertexArrays(1,[A._bar_vao]);A._bar_vao=A._bar_vbo=0
			if A._barrier_tex:GL.glDeleteTextures(1,[A._barrier_tex]);A._barrier_tex=0
			B=np.zeros((len(A._barrier),9),dtype=np.float32);B[:,0:3]=A._barrier[:,0:3];B[:,3:5]=A._barrier[:,3:5];B[:,5:9]=_C;A._bar_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(A._bar_vao);A._bar_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._bar_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,B.nbytes,B,GL.GL_STATIC_DRAW)
			for(E,size,F)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(E);GL.glVertexAttribPointer(E,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(F))
			A._bar_count=len(B)
			if A._barrier_img is not _A:C=A._barrier_img.convert(_b);A._barrier_tex=GL.glGenTextures(1);GL.glBindTexture(GL.GL_TEXTURE_2D,A._barrier_tex);GL.glTexImage2D(GL.GL_TEXTURE_2D,0,GL.GL_RGBA,C.width,C.height,0,GL.GL_RGBA,GL.GL_UNSIGNED_BYTE,C.tobytes());GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MIN_FILTER,GL.GL_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MAG_FILTER,GL.GL_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_S,GL.GL_REPEAT);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_T,GL.GL_REPEAT)
			A._bar_dirty=_D
		if not A._bar_vao:return
		D=A.eye();GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(A._u[_M],1 if A._barrier_tex else 0);GL.glUniform1i(A._u[_J],0);GL.glUniform4f(A._u[_H],_C,_C,_C,.5);GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glUniform2f(A._u[_K],_B,_B);GL.glUniform1i(A._u[_Z],2);GL.glUniform3f(A._u[_i],float(D[0]),float(D[1]),float(D[2]));GL.glUniform2f(A._u[_j],BARRERA_CERCA,BARRERA_LEJOS);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindTexture(GL.GL_TEXTURE_2D,A._barrier_tex or A._white);GL.glBindVertexArray(A._bar_vao);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glDisable(GL.GL_CULL_FACE);GL.glDrawArrays(GL.GL_TRIANGLES,0,A._bar_count)
		if A.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND);GL.glUniform1i(A._u[_Z],0);GL.glBindVertexArray(0)
	def set_clouds(A,capas,anim=_A):
		A._nubes=list(capas or[])
		if anim is not _A:A._nubes_anim=tuple(anim)
		A._nub_dirty=_E;A.update()
	def _nubes_setup(A):
		if A._nub_vbo:GL.glDeleteBuffers(1,[A._nub_vbo]);GL.glDeleteVertexArrays(1,[A._nub_vao]);A._nub_vao=A._nub_vbo=0
		for C in A._nub_texs:
			if C:GL.glDeleteTextures(1,[C])
		A._nub_texs=[];A._nub_runs=[];A._nub_dirty=_D
		if not A._nubes:return
		D=np.concatenate([A[_Q]for A in A._nubes]);A._nub_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(A._nub_vao);A._nub_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._nub_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,D.nbytes,D,GL.GL_STATIC_DRAW)
		for(E,size,I)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(E);GL.glVertexAttribPointer(E,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(I))
		GL.glBindVertexArray(0);F=0
		for G in A._nubes:
			H=len(G[_Q]);tex=0;B=G.get(_m)
			if B is not _A:B=B.convert(_b);tex=GL.glGenTextures(1);GL.glBindTexture(GL.GL_TEXTURE_2D,tex);GL.glTexImage2D(GL.GL_TEXTURE_2D,0,GL.GL_RGBA,B.width,B.height,0,GL.GL_RGBA,GL.GL_UNSIGNED_BYTE,B.tobytes());GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MIN_FILTER,GL.GL_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MAG_FILTER,GL.GL_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_S,GL.GL_REPEAT);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_T,GL.GL_REPEAT)
			A._nub_texs.append(tex);A._nub_runs.append((F,H));F+=H
	def _draw_clouds(A,mvp):
		if A._nub_dirty:A._nubes_setup()
		if not A._nub_vao or not A.show_clouds:return
		I,C,D,E=A._nubes_anim;F=A.anim_time if A.anim_preview else _B;B=C*NUBE_RITMO*F;GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(A._u[_J],1);GL.glUniform4f(A._u[_H],_C,_C,_C,_C);GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glUniform2f(A._u[_K],D*B,E*B);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindVertexArray(A._nub_vao);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glDisable(GL.GL_CULL_FACE)
		for(tex,(G,H))in zip(A._nub_texs,A._nub_runs):GL.glUniform1i(A._u[_M],1 if tex else 0);GL.glBindTexture(GL.GL_TEXTURE_2D,tex or A._white);GL.glDrawArrays(GL.GL_TRIANGLES,G,H)
		if A.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND);GL.glUniform2f(A._u[_K],_B,_B);GL.glUniform1i(A._u[_J],0);GL.glBindVertexArray(0)
	def set_agua(A,capas,normales=_A,tintes=_A):
		C=tintes;B=normales;A._agua=list(capas or[])
		if C is not _A:A._ag_tintes=dict(C)
		if B is not _A:A._agua_norm=list(B)
		A._ag_sel={B for B in A._ag_sel if B<len(A._agua)};A._ag_dirty=_E;A.update()
	def set_agua_tintes(A,tintes):A._ag_tintes=dict(tintes or{});A.update()
	def set_agua_selection(A,indices):A._ag_sel={int(B)for B in indices or[]if 0<=int(B)<len(A._agua)};A.update()
	def reload_agua(A):
		if not A._ag_vbo or not A._agua:return
		B=np.concatenate([A[_Q]for A in A._agua]);A.makeCurrent();GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._ag_vbo);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,B.nbytes,B);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,0);A.doneCurrent();A.update()
	def agua_at(A,x,y):
		if not A._agua or not A.show_agua:return-1
		D=picking.ray_from_screen(A.mvp(),x,y,A.width(),A.height())
		if D is _A:return-1
		origen,F=D;E,dist=-1,_A
		for(G,H)in enumerate(A._agua):
			p=H[_Q][:,0:3].astype(np.float64);B=len(p)//3
			if not B:continue
			I=p[0::3][:B],p[1::3][:B],p[2::3][:B];C=picking.intersect(_A,I,np.ones(B,dtype=bool),origen,F)
			if C is not _A and(dist is _A or C[1]<dist):E,dist=G,C[1]
		return E
	def _subir_tex(B,img):A=img;A=A.convert(_b);tex=GL.glGenTextures(1);GL.glBindTexture(GL.GL_TEXTURE_2D,tex);GL.glTexImage2D(GL.GL_TEXTURE_2D,0,GL.GL_RGBA,A.width,A.height,0,GL.GL_RGBA,GL.GL_UNSIGNED_BYTE,A.tobytes());GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MIN_FILTER,GL.GL_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MAG_FILTER,GL.GL_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_S,GL.GL_REPEAT);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_T,GL.GL_REPEAT);return tex
	def _agua_setup(A):
		if A._ag_vbo:GL.glDeleteBuffers(1,[A._ag_vbo]);GL.glDeleteVertexArrays(1,[A._ag_vao]);A._ag_vao=A._ag_vbo=0
		for B in A._ag_texs+A._ag_norm_texs:
			if B:GL.glDeleteTextures(1,[B])
		A._ag_texs=[];A._ag_norm_texs=[];A._ag_runs=[];A._ag_dirty=_D;A._ag_nivel=_A
		if not A._agua:return
		A._ag_nivel=max(float(A[_Q][:,1].max())for A in A._agua if len(A[_Q]));C=np.concatenate([A[_Q]for A in A._agua]);A._ag_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(A._ag_vao);A._ag_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._ag_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,C.nbytes,C,GL.GL_STATIC_DRAW)
		for(D,size,I)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(D);GL.glVertexAttribPointer(D,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(I))
		GL.glBindVertexArray(0);E=0
		for F in A._agua:G=len(F[_Q]);H=F.get(_m);A._ag_texs.append(A._subir_tex(H)if H is not _A else 0);A._ag_runs.append((E,G));E+=G
		if any(A.get(_h)for A in A._agua):A._ag_norm_texs=[A._subir_tex(B)for B in A._agua_norm]
	def _draw_agua(A,mvp):
		if A._ag_dirty:A._agua_setup()
		if not A._ag_vao or not A.show_agua:return
		D=A.anim_time if A.anim_preview else _B;GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(A._u[_M],1);GL.glUniform1i(A._u[_J],1);GL.glUniform1i(A._u[_P],1);GL.glUniform1f(A._u[_U],_C);GL.glUniform4f(A._u[_H],_C,_C,_C,_C);GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindVertexArray(A._ag_vao);GL.glEnable(GL.GL_BLEND);GL.glDepthMask(GL.GL_FALSE);GL.glDisable(GL.GL_CULL_FACE);H=A._ag_norm_texs[int(D*AGUA_FPS_NORMALES)%len(A._ag_norm_texs)]if A._ag_norm_texs else 0
		for(E,tex,(B,C))in zip(A._agua,A._ag_texs,A._ag_runs):
			J,K=E.get('vel',(_B,_B));GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glUniform2f(A._u[_K],J*AGUA_RITMO*D,K*AGUA_RITMO*D);GL.glUniform1i(A._u[_J],1);F=A._ag_tintes.get('superficie',(_C,_C,_C));GL.glUniform4f(A._u[_H],F[0],F[1],F[2],_C)
			if not E.get(_h):GL.glUniform1i(A._u[_M],1 if tex else 0);GL.glBindTexture(GL.GL_TEXTURE_2D,tex or A._white);GL.glDrawArrays(GL.GL_TRIANGLES,B,C)
			if E.get(_h)and H:G=AGUA_RELIEVE;rel=A._ag_tintes.get(_h,(_C,_C,_C));GL.glUniform2f(A._u[_K],_B,_B);GL.glUniform1i(A._u[_J],0);GL.glUniform1i(A._u[_M],1);GL.glUniform4f(A._u[_H],G*rel[0],G*rel[1],G*rel[2],_C);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE);GL.glBindTexture(GL.GL_TEXTURE_2D,H);GL.glDrawArrays(GL.GL_TRIANGLES,B,C)
		GL.glUniform2f(A._u[_K],_B,_B);GL.glUniform1i(A._u[_J],0);GL.glUniform1i(A._u[_P],0);GL.glUniform1i(A._u[_M],0)
		if A._ag_sel:
			GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE);GL.glUniform4f(A._u[_H],.85,.7,.3,_C);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE)
			for I in sorted(A._ag_sel):
				if I<len(A._ag_runs):B,C=A._ag_runs[I];GL.glDrawArrays(GL.GL_TRIANGLES,B,C)
			GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL)
		if A.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glUniform4f(A._u[_H],_C,_C,_C,_C);GL.glUniform1i(A._u[_P],1);GL.glUniform1f(A._u[_U],getattr(A.scene,_o,GANANCIA_COLOR));GL.glBindVertexArray(0)
	def set_vertex_overlay(A,puntos,seleccionados,aristas):
		B=aristas;A._vpts=puntos;A._vsel=seleccionados;A._vedges=_A;A._vedge_count=0
		if B:
			C=np.zeros((len(B),9),dtype=np.float32)
			for(D,(p,E))in enumerate(B):C[D,0:3]=p;C[D,5:8]=E;C[D,8]=_C
			A._vedges=C;A._vedge_count=len(B)
		A._vdirty=_E;A.update()
	def _draw_vertex_overlay(A,mvp):
		F=A._vpts is not _A and len(A._vpts)or A._vsel is not _A and len(A._vsel)
		if not F:return
		if A._vedges is not _A:
			if A._vvbo==0:
				A._vvao=GL.glGenVertexArrays(1);GL.glBindVertexArray(A._vvao);A._vvbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._vvbo)
				for(C,size,G)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(C);GL.glVertexAttribPointer(C,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(G))
			else:GL.glBindVertexArray(A._vvao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._vvbo)
			if A._vdirty:GL.glBufferData(GL.GL_ARRAY_BUFFER,A._vedges.nbytes,A._vedges,GL.GL_DYNAMIC_DRAW);A._vdirty=_D
			GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(A._u[_M],0);GL.glUniform1i(A._u[_J],1);GL.glUniform1i(A._u[_P],0);GL.glUniform1f(A._u[_U],_C);GL.glUniform4f(A._u[_H],_C,_C,_C,_C);GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glUniform2f(A._u[_K],_B,_B);GL.glEnable(GL.GL_POLYGON_OFFSET_LINE);GL.glPolygonOffset(-2.,-2.);GL.glDrawArrays(GL.GL_LINES,0,A._vedge_count);GL.glDisable(GL.GL_POLYGON_OFFSET_LINE)
		GL.glUseProgram(A.lprog);GL.glUniformMatrix4fv(A._lu[_G],1,GL.GL_FALSE,mvp);GL.glEnable(GL.GL_PROGRAM_POINT_SIZE);GL.glDisable(GL.GL_DEPTH_TEST)
		for(B,D,H)in((A._vpts,7.,(.1,.11,.13,_C)),(A._vsel,1e1,(_C,.82,.1,_C))):
			if B is _A or not len(B):continue
			E,I=A._line_buffer([np.asarray(B,dtype=np.float32)]);GL.glBindVertexArray(E);GL.glPointSize(D);GL.glUniform1f(A._lu[_k],D);GL.glUniform4f(A._lu[_N],*H);GL.glDrawArrays(GL.GL_POINTS,0,len(B));GL.glDeleteBuffers(1,[I]);GL.glDeleteVertexArrays(1,[E])
		GL.glPointSize(_C);GL.glUniform1f(A._lu[_k],_C);GL.glDisable(GL.GL_PROGRAM_POINT_SIZE);GL.glEnable(GL.GL_DEPTH_TEST);GL.glBindVertexArray(0)
	def set_brush_soup(B,tris):
		if tris is _A or not len(tris):B._brush_soup=_A;return
		A=np.asarray(tris,dtype=np.float64).reshape(-1,3,3);B._brush_soup=A[:,0],A[:,1],A[:,2]
	def cursor_point(A,x=_A,y=_A):
		if x is _A or y is _A:
			if A._hover is _A:return
			x,y=A._hover.x(),A._hover.y()
		B=_A;G=[A for A in A.visible_draws()if A.part.group not in GRUPOS_SIN_NAV]
		if G and A.scene is not _A and A.scene.indices is not _A:
			if A._soup is _A:A._soup=picking.triangle_soup(A.scene)
			C=picking.candidates(A.scene,G,A.mvp(),x,y,A.width(),A.height(),A._soup)
			if C:B=C[0][1],np.asarray(C[0][2],dtype=np.float64)
		D=A._brush_hit(x,y)
		if D is not _A and(B is _A or D[0]<B[0]):B=D
		E=A._objeto_hit(x,y)
		if E is not _A and(B is _A or E[0]<B[0]):B=E
		if B is not _A:return B[1]
		F=picking.ray_from_screen(A.mvp(),x,y,A.width(),A.height())
		if F is _A:return
		return F[0]+F[1]*float(A.dist)
	def _objeto_hit(A,x,y):
		B=getattr(A,_n,_A)
		if B is _A or not A.show_objetos or not len(B):return
		C=picking.ray_from_screen(A.mvp(),x,y,A.width(),A.height())
		if C is _A:return
		p=B[:len(B)//3*3,0:3].astype(np.float64).reshape(-1,3,3);E=p[:,0],p[:,1],p[:,2];F=np.ones(len(p),dtype=bool);D=picking.intersect(_A,E,F,C[0],C[1])
		if D is _A:return
		return float(D[1]),np.asarray(D[2],dtype=np.float64)
	def _brush_hit(A,x,y):
		if A._brush_soup is _A:return
		B=picking.ray_from_screen(A.mvp(),x,y,A.width(),A.height())
		if B is _A:return
		D=np.ones(len(A._brush_soup[0]),dtype=bool);C=picking.intersect(_A,A._brush_soup,D,B[0],B[1])
		if C is _A:return
		return float(C[1]),np.asarray(C[2],dtype=np.float64)
	def set_brush_lines(A,lines,selected):C=selected;B=lines;A._brush_lines=_A if B is _A or not len(B)else np.asarray(B,dtype=np.float32);A._brush_sel=_A if C is _A or not len(C)else np.asarray(C,dtype=np.float32);A._brush_dirty=_E;A.update()
	def _upload_brushes(A):
		if A._bvbo:GL.glDeleteBuffers(1,[A._bvbo]);GL.glDeleteVertexArrays(1,[A._bvao]);A._bvao=A._bvbo=0
		B=[];A._brush_count=A._brush_sel_count=0
		if A._brush_lines is not _A:B.append(A._brush_lines);A._brush_count=len(A._brush_lines)
		if A._brush_sel is not _A:B.append(A._brush_sel);A._brush_sel_count=len(A._brush_sel)
		if B:A._bvao,A._bvbo=A._line_buffer(B)
		A._brush_dirty=_D
	def _draw_brushes(A,mvp):
		if A._brush_dirty:A._upload_brushes()
		if not A._bvao:return
		GL.glUseProgram(A.lprog);GL.glUniformMatrix4fv(A._lu[_G],1,GL.GL_FALSE,mvp);GL.glBindVertexArray(A._bvao)
		if A.brush_xray:GL.glDisable(GL.GL_DEPTH_TEST)
		if A._brush_count:GL.glUniform4f(A._lu[_N],.25,.78,_C,_C);GL.glDrawArrays(GL.GL_LINES,0,A._brush_count)
		if A._brush_sel_count:GL.glUniform4f(A._lu[_N],_C,.2,.75,_C);GL.glDrawArrays(GL.GL_LINES,A._brush_count,A._brush_sel_count)
		if A.brush_xray:GL.glEnable(GL.GL_DEPTH_TEST)
		GL.glBindVertexArray(0)
	def reload_lines(A):
		if not A._ready or A.scene is _A:return
		A.makeCurrent()
		if A._lvbo:GL.glDeleteBuffers(1,[A._lvbo]);GL.glDeleteVertexArrays(1,[A._lvao]);A._lvao=A._lvbo=0
		if A._cfvao:GL.glDeleteBuffers(1,[A._cfvbo]);GL.glDeleteVertexArrays(1,[A._cfvao]);A._cfvao=A._cfvbo=0;A._cf_count=0
		A._build_lines();A.doneCurrent();A.update()
	def _build_lines(A):
		B=A.scene;C=[];A._line_ranges={}
		for(key,D)in(('coll',B.coll_lines),('lim',B.limit_lines),('sph',B.sphere_lines),('trg',B.trigger_lines),('dsub',B.dsub_lines)):
			if D is _A or not len(D):continue
			F=sum(len(A)for(B,A)in C);C.append((key,D));A._line_ranges[key]=F,len(D)
		if C:A._lvao,A._lvbo=A._line_buffer([A for(B,A)in C])
		E=getattr(B,'coll_faces',_A)
		if E is not _A and len(E):A._cfvao,A._cfvbo=A._line_buffer([E]);A._cf_count=len(E)
	def _upload(A):
		A._release();B=A.scene
		if B is _A or B.vertices is _A:return
		A._vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(A._vao);A._vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,B.vertices.nbytes,B.vertices,GL.GL_STATIC_DRAW)
		for(C,size,D)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(C);GL.glVertexAttribPointer(C,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(D))
		A._ibo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ELEMENT_ARRAY_BUFFER,A._ibo);GL.glBufferData(GL.GL_ELEMENT_ARRAY_BUFFER,B.indices.nbytes,B.indices,GL.GL_STATIC_DRAW);GL.glBindVertexArray(0);A._build_lines()
		if B.grid_lines is not _A and len(B.grid_lines):A._gvao,A._gvbo=A._line_buffer([B.grid_lines]);A._grid_count=len(B.grid_lines)
		else:A._grid_count=0
		for E in B.images:A._textures.append(A._upload_texture(E))
		A._subir_rotas(B);A._dirty=_D
	def _subir_rotas(A,sc):
		A._rotas={}
		for(tex,B)in getattr(sc,'tex_rota',{}).items():A._rotas[tex]=len(A._textures);A._textures.append(A._upload_texture(B))
	def _upload_texture(C,img):
		if img is _A:return C._white
		A=np.asarray(img.convert(_b),dtype=np.uint8);D,E=A.shape[0],A.shape[1];B=GL.glGenTextures(1);GL.glBindTexture(GL.GL_TEXTURE_2D,B);GL.glPixelStorei(GL.GL_UNPACK_ALIGNMENT,1);GL.glTexImage2D(GL.GL_TEXTURE_2D,0,GL.GL_RGBA,E,D,0,GL.GL_RGBA,GL.GL_UNSIGNED_BYTE,A.tobytes());GL.glGenerateMipmap(GL.GL_TEXTURE_2D);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_S,GL.GL_REPEAT);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_T,GL.GL_REPEAT);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MIN_FILTER,GL.GL_LINEAR_MIPMAP_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MAG_FILTER,GL.GL_LINEAR);return B
	def eye(A):B=math.cos(A.pitch);C=np.array([B*math.cos(A.yaw),B*math.sin(A.yaw),math.sin(A.pitch)],dtype=np.float32);return A.target+A.dist*C
	def basis(B):
		H=B.eye();C=B.target-H;C/=max(np.linalg.norm(C),1e-06);A=np.cross(C,UP);E=np.linalg.norm(A);A=A/E if E>1e-06 else np.array([1,0,0],dtype=np.float32);D=np.cross(A,C)
		if B.roll:F,G=math.cos(B.roll),math.sin(B.roll);A,D=A*F+D*G,D*F-A*G
		return C,A,D
	def mvp(A):
		E=max(1,A.width());F=max(1,A.height());D=E/F
		if A.camera_view:B=max(A.scene.radius*8. if A.scene else 1e5,1e4);C=perspective(56.,16/9,_C,B);return(C@look_at(A.eye(),A.target,UP)).T.copy()
		radio=A.scene.radius if A.scene else 1e4;B=max(A.dist+radio*2.2,1e2)
		if A.ortho:C=ortho(A.dist*.5,D,-B,B)
		else:G=max(.5,A.dist*.001,B/RATIO_Z);C=perspective(5e1,D,G,B)
		return(C@look_at(A.eye(),A.target,UP)).T.copy()
	def resizeGL(A,w,h):GL.glViewport(0,0,w,h)
	def invalidar_cull(A):A._cull_centros=_A;A._cull_escena=_A
	def _cull_cache(A):
		B=A.scene
		if A._cull_centros is not _A and A._cull_escena is B and len(A._cull_centros)==len(B.draws):return
		A._cull_centros=np.array([A.center for A in B.draws],dtype=np.float32).reshape(-1,3);A._cull_radios=np.array([getattr(A,'radius',_B)or _B for A in B.draws],dtype=np.float32);A._cull_idx={(A.part.group,A.part.index):B for(B,A)in enumerate(B.draws)};A._cull_escena=B
	def _cull(A,dibujos,mvp):
		C=dibujos
		if not A.cull_frustum or A.scene is _A or not C:return C
		A._cull_cache();m=np.asarray(mvp,dtype=np.float64).T;D=[]
		for G in(0,1,2):
			for H in(_C,-_C):
				B=m[3]+H*m[G];E=float(np.linalg.norm(B[:3]))
				if E>1e-09:D.append(B/E)
		if not D:return C
		B=np.array(D,dtype=np.float32)
		if A._anim_map:F=(A.scene.radius or _B)*ANIM_DISTANCIA;I=np.asarray(A.eye(),dtype=np.float32);A._anim_far=np.linalg.norm(A._cull_centros-I,axis=1)>F if F>_B else _A
		else:A._anim_far=_A
		dist=A._cull_centros@B[:,:3].T+B[:,3];J=np.all(dist>=-A._cull_radios[:,_A]-MARGEN_CULL,axis=1);K=A._cull_idx;return[B for B in C if any(A._offset_of(B))or J[K[B.part.group,B.part.index]]]
	def visible_draws(A):
		if A.scene is _A:return[]
		out=[]
		for B in A.scene.draws:
			key=B.part.group,B.part.index
			if A.isolated is not _A and key!=A.isolated:continue
			if A.focus_keys is not _A and key not in A.focus_keys:continue
			if B.part.group not in A.groups or key in A.hidden:continue
			if not A.show_fragments and B.part.group==GRUPO_FRAGMENTOS:continue
			out.append(B)
		return out
	def paintGL(A):
		GL.glViewport(0,0,A.width(),A.height());GL.glClearColor(.03,.03,.04,_C)if A.camera_view else _A;GL.glClear(GL.GL_COLOR_BUFFER_BIT|GL.GL_DEPTH_BUFFER_BIT)
		if A.camera_view:M,N,O,P=A.letterbox();GL.glViewport(M,N,O,P);GL.glClearColor(.09,.095,.105,_C);GL.glEnable(GL.GL_SCISSOR_TEST);GL.glScissor(M,N,O,P);GL.glClear(GL.GL_COLOR_BUFFER_BIT|GL.GL_DEPTH_BUFFER_BIT);GL.glDisable(GL.GL_SCISSOR_TEST)
		if not A._ready or A.scene is _A:return
		if A._dirty:A._upload()
		if not A._vao:return
		B=A.mvp();GL.glEnable(GL.GL_DEPTH_TEST);GL.glDepthMask(GL.GL_TRUE)
		if A.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		else:GL.glDisable(GL.GL_CULL_FACE)
		if A.show_grid:A._draw_grid(B)
		GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE if A.wireframe else GL.GL_FILL);GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,B);GL.glUniform1i(A._u['uTex'],0);GL.glUniform1i(A._u[_M],1 if A.show_textures else 0)
		if A.light_mode:H=1 if A.light_lit else 0;D=_C if A.light_lit else LUZ_APAGADO
		else:H=1 if A.show_vcolor else 0;D=_C
		GL.glUniform1i(A._u[_J],H);GL.glUniform1i(A._u[_P],1);GL.glUniform1f(A._u[_U],getattr(A.scene,_o,GANANCIA_COLOR));GL.glUniform4f(A._u[_H],D,D,D,_C);GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glUniform2f(A._u[_K],_B,_B);GL.glUniform1i(A._u[_Z],0);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindVertexArray(A._vao);GL.glDisable(GL.GL_BLEND);G=A.visible_draws();I={id(A)for A in A._cull(G,B)}
		if A.normal_mode:A._draw_normales(B);A._draw_grid(B);return
		L=[]
		if A.sky_fade and A._cielo:
			L=[A for A in G if A.part.group==GRUPO_CIELO]
			if L:
				G=[A for A in G if A.part.group!=GRUPO_CIELO]
				if D!=_C:GL.glUniform4f(A._u[_H],_C,_C,_C,_C)
				A._draw_sky(L)
				if D!=_C:GL.glUniform4f(A._u[_H],D,D,D,_C)
		J,K=[],[]
		for C in G:W=any(A._offset_of(C))or any(A._uv_of(C));(J if W else K).append(C)
		F=[]
		for C in(A for A in K if not A.alpha):
			Q=id(C)in I
			if F and F[-1][0]==C.tex and F[-1][1]+F[-1][2]==C.start:E=F[-1];F[-1]=C.tex,E[1],E[2]+C.count,E[3]or Q,E[4]+[C]
			else:F.append((C.tex,C.start,C.count,Q,[C]))
		if getattr(A.scene,'fmt','TTT')=='BT3':
			GL.glEnable(GL.GL_POLYGON_OFFSET_FILL)
			for(X,E)in enumerate(F):
				if not E[3]:continue
				GL.glPolygonOffset(-_C,-float(X+1));A._draw_lote(E)
			GL.glPolygonOffset(_B,_B);GL.glDisable(GL.GL_POLYGON_OFFSET_FILL)
		else:
			for E in F:
				if E[3]:A._draw_lote(E)
		for C in(A for A in J if not A.alpha):
			if id(C)not in I:continue
			GL.glUniform3f(A._u[_I],*A._offset_of(C));GL.glUniform2f(A._u[_K],*A._uv_of(C));A._draw_run((A._tex_de(C),C.start,C.count))
		GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glUniform2f(A._u[_K],_B,_B);GL.glBindVertexArray(0);A._draw_clouds(B);GL.glBindVertexArray(A._vao);GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,B);GL.glUniform1i(A._u[_M],1 if A.show_textures else 0);GL.glUniform1i(A._u[_J],H);GL.glUniform4f(A._u[_H],D,D,D,_C);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glEnable(GL.GL_POLYGON_OFFSET_FILL);GL.glPolygonOffset(-_C,-_C);Y=A.eye();R=[A for A in K if A.alpha and id(A)in I]+[A for A in J if A.alpha and id(A)in I];R.sort(key=lambda d:-float(np.linalg.norm(np.asarray(d.center)-Y)));S=A._ag_nivel;T,U=[],[]
		for C in R:(T if S is not _A and C.center[1]<S else U).append(C)
		def V(lista):
			for B in lista:GL.glUniform3f(A._u[_I],*A._offset_of(B));GL.glUniform2f(A._u[_K],*A._uv_of(B));A._draw_run((A._tex_de(B),B.start,B.count))
		V(T);GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glUniform2f(A._u[_K],_B,_B);GL.glDisable(GL.GL_POLYGON_OFFSET_FILL);GL.glBindVertexArray(0);A._draw_agua(B);A._draw_geiser(B);GL.glBindVertexArray(A._vao);GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,B);GL.glUniform1i(A._u[_M],1 if A.show_textures else 0);GL.glUniform1i(A._u[_J],H);GL.glUniform4f(A._u[_H],D,D,D,_C);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glEnable(GL.GL_POLYGON_OFFSET_FILL);GL.glPolygonOffset(-_C,-_C);V(U);GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glUniform2f(A._u[_K],_B,_B);GL.glDisable(GL.GL_POLYGON_OFFSET_FILL);GL.glPolygonOffset(_B,_B);GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND);GL.glBindVertexArray(0);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL);A._draw_mesh_overlay(B,K+J);A._draw_barrier(B);A._draw_particles(B);A._draw_spawns(B);A._draw_sun(B);A._draw_water(B);A._draw_rays(B);A._draw_objetos(B);A._draw_tormenta(B);A._draw_splash(B);A._draw_inmersion();A._draw_lines(B);A._draw_paint_cursor();A._draw_box();A._draw_marked(B)
		if not A.light_mode:A._draw_selection(B)
		A._draw_brushes(B);A._draw_vertex_overlay(B);A._draw_luces(B);A._draw_spawn_labels();A._draw_luz_labels()
	def _draw_spawn_labels(B):
		if not B.show_spawns or not B.spawns:return
		GL.glBindVertexArray(0);GL.glUseProgram(0);A=QPainter(B);A.setRenderHint(QPainter.Antialiasing);D=QFont(B.font());D.setPointSize(11);D.setBold(_E);A.setFont(D);I=A.fontMetrics()
		for F in B.spawns[:SPAWN_VISIBLES]:
			base=np.asarray(F[_F],dtype=np.float64);J=base+np.array([_B,_B,SPAWN_ALTO+2.]);C=B._project(J);G=B._project(base)
			if C is _A or G is _A:continue
			if abs(G[1]-C[1])<SPAWN_TEXTO_MIN:continue
			if not(0<=C[0]<=B.width()and 0<=C[1]<=B.height()):continue
			H=F[_w];ancho=I.horizontalAdvance(H);E=QPainterPath();E.addText(C[0]-ancho*.5,C[1],D,H);A.setPen(QPen(QColor(0,0,0),3.));A.setBrush(Qt.NoBrush);A.drawPath(E);A.setPen(Qt.NoPen);A.setBrush(QColor(255,255,255));A.drawPath(E)
		A.end()
	def caja_luces(A,x0,y0,x1,y1,aditivo=_D):
		if not A.luces:return
		pos=np.asarray([A[_F]for A in A.luces],dtype=np.float64);B=set(np.nonzero(A.dentro_de(pos,x0,y0,x1,y1))[0].tolist());A.luz_sels=A.luz_sels|B if aditivo else B;A._lz_ref=min(A.luz_sels)if A.luz_sels else-1;A.luz_selection.emit(A._lz_ref);A.update()
	def _pick_click(A,x,y,suma):
		B=A.pick_at(x,y)
		if B is _A:A.part_picked.emit(_A,suma)
		else:C=B[0];A.part_picked.emit((C.part.group,C.part.index),suma)
	def dentro_de(B,puntos,x0,y0,x1,y1):
		C=puntos
		if C is _A or not len(C):return np.zeros(0,dtype=bool)
		D=np.asarray(C,dtype=np.float64).reshape(-1,3);m=np.asarray(B.mvp(),dtype=np.float64).T;E=np.concatenate([D,np.ones((len(D),1))],axis=1)@m.T;A=E[:,3].copy();A[np.abs(A)<1e-09]=1e-09;F=E[:,:3]/A[:,_A];G=(F[:,0]*.5+.5)*max(1,B.width());H=(.5-F[:,1]*.5)*max(1,B.height());return(A>0)&(G>=x0)&(G<=x1)&(H>=y0)&(H<=y1)
	def _draw_box(A):
		if A._box_ini is _A or A._box_fin is _A:return
		C,D=max(1,A.width()),max(1,A.height());E=min(A._box_ini.x(),A._box_fin.x())/C*2.-_C;F=max(A._box_ini.x(),A._box_fin.x())/C*2.-_C;G=_C-min(A._box_ini.y(),A._box_fin.y())/D*2.;H=_C-max(A._box_ini.y(),A._box_fin.y())/D*2.;I=(E,G),(F,G),(F,H),(E,H);B=[]
		for J in range(4):B.append(I[J]+(_B,));B.append(I[(J+1)%4]+(_B,))
		K=np.asarray(B,dtype=np.float32);L,M=A._line_buffer([K]);GL.glUseProgram(A.lprog);GL.glUniformMatrix4fv(A._lu[_G],1,GL.GL_FALSE,np.eye(4,dtype=np.float32));GL.glUniform4f(A._lu[_N],_C,_C,_C,.9);GL.glDisable(GL.GL_DEPTH_TEST);GL.glBindVertexArray(L);GL.glDrawArrays(GL.GL_LINES,0,len(K));GL.glEnable(GL.GL_DEPTH_TEST);GL.glDeleteBuffers(1,[M]);GL.glDeleteVertexArrays(1,[L]);GL.glBindVertexArray(0)
	def _draw_paint_cursor(A):
		if not A.paint_mode or A._paint_pos is _A:return
		C,D=max(1,A.width()),max(1,A.height());H=A._paint_pos.x()/C*2.-_C;I=_C-A._paint_pos.y()/D*2.;J,K=A.paint_radius*2./C,A.paint_radius*2./D;E=[]
		for F in range(48):
			for G in(2*math.pi*F/48,2*math.pi*(F+1)/48):E.append((H+math.cos(G)*J,I+math.sin(G)*K,_B))
		B=np.asarray(E,dtype=np.float32)
		if A._cvbo==0:A._cvao=GL.glGenVertexArrays(1);GL.glBindVertexArray(A._cvao);A._cvbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._cvbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,B.nbytes,B,GL.GL_DYNAMIC_DRAW);GL.glEnableVertexAttribArray(0);GL.glVertexAttribPointer(0,3,GL.GL_FLOAT,GL.GL_FALSE,12,GL.ctypes.c_void_p(0))
		else:GL.glBindVertexArray(A._cvao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._cvbo);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,B.nbytes,B)
		GL.glUseProgram(A.lprog);GL.glUniformMatrix4fv(A._lu[_G],1,GL.GL_FALSE,np.eye(4,dtype=np.float32));GL.glUniform4f(A._lu[_N],_C,_C,_C,.85);GL.glDisable(GL.GL_DEPTH_TEST);GL.glDrawArrays(GL.GL_LINES,0,len(B));GL.glEnable(GL.GL_DEPTH_TEST);GL.glBindVertexArray(0)
	def refresh_colors(A):
		if not A._ready or not A._vbo or A.scene is _A:return
		A.makeCurrent();GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._vbo);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,A.scene.vertices.nbytes,A.scene.vertices);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,0);A.doneCurrent();A.update()
	def set_paint(A,on,radio=_A):
		A.paint_mode=bool(on)
		if radio:A.paint_radius=int(radio)
		if not A.paint_mode:A._paint_pos=_A
		A.setCursor(Qt.CrossCursor if A.paint_mode else Qt.ArrowCursor);A.update()
	def leaveEvent(A,ev):
		if A.paint_mode:A._paint_pos=_A;A.update()
		super().leaveEvent(ev)
	def _draw_sky(A,cielo):
		C=A.eye();GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glUniform1i(A._u[_Z],1);GL.glUniform3f(A._u[_i],float(C[0]),float(C[1]),float(C[2]));GL.glUniform2f(A._u[_j],*A._cielo)
		for B in cielo:GL.glUniform3f(A._u[_I],*A._offset_of(B));GL.glUniform2f(A._u[_K],*A._uv_of(B));A._draw_run((B.tex,B.start,B.count))
		GL.glUniform1i(A._u[_Z],0);GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glUniform2f(A._u[_K],_B,_B);GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND)
	def _draw_mesh_overlay(A,mvp,dibujos):
		C=dibujos
		if not A.show_mesh or not C or not A._vao:return
		GL.glUseProgram(A.lprog);GL.glUniformMatrix4fv(A._lu[_G],1,GL.GL_FALSE,mvp);GL.glBindVertexArray(A._vao);GL.glEnable(GL.GL_POLYGON_OFFSET_LINE);GL.glPolygonOffset(-_C,-_C);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE);GL.glUniform4f(A._lu[_N],.05,.05,.06,_C)
		for B in C:GL.glDrawElements(GL.GL_TRIANGLES,B.count,GL.GL_UNSIGNED_INT,GL.ctypes.c_void_p(B.start*4))
		GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL);GL.glDisable(GL.GL_POLYGON_OFFSET_LINE);GL.glEnable(GL.GL_POLYGON_OFFSET_POINT);GL.glPolygonOffset(-2.,-2.);GL.glPointSize(5.);GL.glUniform4f(A._lu[_N],.05,.05,.06,_C)
		for B in C:GL.glDrawArrays(GL.GL_POINTS,B.vert_start,B.vert_count)
		GL.glPolygonOffset(-3.,-3.);GL.glPointSize(3.);GL.glUniform4f(A._lu[_N],.95,.95,.97,_C)
		for B in C:GL.glDrawArrays(GL.GL_POINTS,B.vert_start,B.vert_count)
		GL.glPointSize(_C);GL.glDisable(GL.GL_POLYGON_OFFSET_POINT);GL.glPolygonOffset(_B,_B);GL.glBindVertexArray(0)
	def set_mesh_overlay(A,on):
		on=bool(on)
		if on!=A.show_mesh:A.show_mesh=on;A.update()
	def _draw_lote(A,lote):
		tex,D,E,F,C=lote
		if all(A._tex_de(B)==tex for B in C):A._draw_run((tex,D,E));return
		for B in C:A._draw_run((A._tex_de(B),B.start,B.count))
	def _draw_run(A,run):tex,B,count=run;C=A._textures[tex]if 0<=tex<len(A._textures)else A._white;GL.glBindTexture(GL.GL_TEXTURE_2D,C or A._white);GL.glDrawElements(GL.GL_TRIANGLES,count,GL.GL_UNSIGNED_INT,GL.ctypes.c_void_p(B*4))
	def _draw_grid(A,mvp):
		if not A._gvao:return
		GL.glUseProgram(A.lprog);GL.glUniformMatrix4fv(A._lu[_G],1,GL.GL_FALSE,mvp);GL.glUniform4f(A._lu[_N],.26,.27,.3,_C);GL.glBindVertexArray(A._gvao);GL.glDrawArrays(GL.GL_LINES,0,A._grid_count);GL.glBindVertexArray(0)
	def _draw_lines(A,mvp):
		if A._cfvao and A.show_collision and A._cf_count:GL.glUseProgram(A.lprog);GL.glUniformMatrix4fv(A._lu[_G],1,GL.GL_FALSE,mvp);GL.glUniform4f(A._lu[_N],.2,.95,.5,COLISION_ALFA);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glBindVertexArray(A._cfvao);GL.glDrawArrays(GL.GL_TRIANGLES,0,A._cf_count);GL.glBindVertexArray(0);GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND)
		if not A._lvao:return
		GL.glUseProgram(A.lprog);GL.glUniformMatrix4fv(A._lu[_G],1,GL.GL_FALSE,mvp);GL.glBindVertexArray(A._lvao)
		for(key,C,on)in(('coll',(.2,.95,.5,_C),A.show_collision),('lim',(.89,.37,.01,_C),A.show_limits),('sph',(.4,.55,_C,_C),A.show_spheres),('trg',(_C,.35,.85,_C),A.show_triggers),('dsub',(.3,_C,.55,_C),A.show_dsub)):
			B=A._line_ranges.get(key)
			if not on or not B:continue
			GL.glUniform4f(A._lu[_N],*C);GL.glDrawArrays(GL.GL_LINES,B[0],B[1])
		GL.glBindVertexArray(0)
	def _offset_of(A,draw):
		if not A.part_offsets:return _B,_B,_B
		return A.part_offsets.get((draw.part.group,draw.part.index),(_B,_B,_B))
	def _rango_cielo(C,sc):
		if sc is _A:return
		A=[A.radius for A in sc.draws if A.part.group==GRUPO_CIELO]
		if not A:return
		B=max(A);return B*CIELO_CERCA,B*CIELO_LEJOS
	def _uv_of(A,draw):
		if not A.anim_preview or not draw.part.anim:return _B,_B
		C,D=bma7.anim_speeds(draw.part.anim);B=UV_POR_PASO*FPS_JUEGO*A.anim_time;return SENTIDO_U*C*B,SENTIDO_V*D*B
	def _draw_marked(A,mvp):
		if not A.marked or A.scene is _A:return
		GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(A._u[_M],0);GL.glUniform1i(A._u[_J],0);GL.glUniform1i(A._u[_P],0);GL.glBindVertexArray(A._vao);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE);GL.glDisable(GL.GL_DEPTH_TEST);D=A.hidden
		for(C,E)in A.marked:
			B=A.scene.by_part.get(C)
			if B is _A or C in D:continue
			if A.focus_keys is not _A and C not in A.focus_keys:continue
			GL.glUniform4f(A._u[_H],*E);GL.glUniform3f(A._u[_I],*A._offset_of(B));GL.glDrawElements(GL.GL_TRIANGLES,B.count,GL.GL_UNSIGNED_INT,GL.ctypes.c_void_p(B.start*4))
		GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glEnable(GL.GL_DEPTH_TEST);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL);GL.glBindVertexArray(0)
	def set_marked(A,items):A.marked=list(items or[]);A.update()
	def set_part_offsets(A,mapping):A.part_offsets=dict(mapping or{});A._soup=_A;A._pick_last=_A;A.update()
	def set_focus_keys(A,keys):A.focus_keys=_A if keys is _A else set(keys);A._soup=_A;A._pick_last=_A;A.update()
	def _draw_selection(A,mvp):
		if not A.selection or not A.show_selection:return
		GL.glUseProgram(A.prog);GL.glUniformMatrix4fv(A._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(A._u[_M],0);GL.glUniform1i(A._u[_J],0);GL.glUniform1i(A._u[_P],0);GL.glBindVertexArray(A._vao);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE);GL.glDisable(GL.GL_DEPTH_TEST)
		for B in A.selection:C=B is A.selected;GL.glUniform4f(A._u[_H],_C,.78,.1,_C)if C else GL.glUniform4f(A._u[_H],.87,.45,.05,_C);GL.glUniform3f(A._u[_I],*A._offset_of(B));GL.glDrawElements(GL.GL_TRIANGLES,B.count,GL.GL_UNSIGNED_INT,GL.ctypes.c_void_p(B.start*4))
		GL.glUniform3f(A._u[_I],_B,_B,_B);GL.glEnable(GL.GL_DEPTH_TEST);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL);GL.glBindVertexArray(0)
	def select(A,key):A.select_keys([]if key is _A else[key])
	def select_keys(A,keys):
		B=[]
		if A.scene:
			for D in keys:
				C=A.scene.by_part.get(D)
				if C is not _A:B.append(C)
		A.selection=B;A.selected=B[-1]if B else _A;A.update()
	def _forget_gl(A):A._vao=A._vbo=A._ibo=0;A._cvao=A._cvbo=0;A._vvao=A._vvbo=0;A._bar_vao=A._bar_vbo=0;A._barrier_tex=0;A._bar_dirty=_E;A._nub_vao=A._nub_vbo=0;A._nub_texs=[];A._nub_runs=[];A._nub_dirty=_E;A._part_vao=A._part_vbo=0;A._part_tex=0;A._part_dirty=_E;A._vdirty=_E;A._lvao=A._lvbo=A._gvao=A._gvbo=0;A._cfvao=A._cfvbo=0;A._cf_count=0;A._textures=[];A._rotas={};A._white=0;A._ready=_D;A._dirty=_E
	def reload_vertices(A):
		A._soup=_A;A._pick_last=_A;A.invalidar_cull()
		if not A._ready or A.scene is _A or not A._vbo:return
		A.makeCurrent();GL.glBindBuffer(GL.GL_ARRAY_BUFFER,A._vbo);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,A.scene.vertices.nbytes,A.scene.vertices);A.doneCurrent();A.update()
	def reload_textures(A):
		if not A._ready or A.scene is _A:return
		A.makeCurrent()
		if A._textures:GL.glDeleteTextures(len(A._textures),A._textures)
		A._textures=[A._upload_texture(B)for B in A.scene.images];A._subir_rotas(A.scene);A.doneCurrent();A.update()
	def set_hidden(A,keys):A.hidden=set(keys);A.update()
	def focus_selected(A):
		if not A.selection:A.reset_view();return
		C=np.full(3,1e30,dtype=np.float64);B=np.full(3,-1e30,dtype=np.float64)
		for D in A.selection:E=np.asarray(D.center,dtype=np.float64);F=np.asarray(D.extent,dtype=np.float64)*.5;C=np.minimum(C,E-F);B=np.maximum(B,E+F)
		G=(C+B)*.5;A.target=G.astype(np.float32);A.dist=max(float(np.linalg.norm(B-G))*2.8,2e1);A._announce(_tr('Encuadrada la seleccion'));A.update()
	def reset_view(A):
		if A.scene is _A:return
		A.target=np.asarray(A.scene.focus_center,dtype=np.float32);A.dist=A.scene.focus_radius*3.;A.yaw,A.pitch=-.9,.35;A.ortho=_D;A._ortho_auto=_D;A._announce(_tr('Zona jugable'));A.update()
	def frame_all(A):
		if A.scene is _A:return
		A.target=np.asarray(A.scene.center,dtype=np.float32);A.dist=A.scene.radius*1.9;A.ortho=_D;A._ortho_auto=_D;A._announce(_tr('Escenario completo'));A.update()
	def set_view(A,name):
		B=name;C={_p:(-math.pi/2,_B),_q:(math.pi/2,_B),_r:(_B,_B),_s:(math.pi,_B),_t:(-math.pi/2,math.pi/2-.001),_u:(-math.pi/2,-math.pi/2+.001)}
		if B not in C:return
		A.yaw,A.pitch=C[B];A.ortho=_E;A._ortho_auto=_E;D={_p:'Frente',_q:'Detras',_r:'Derecha',_s:'Izquierda',_t:'Superior',_u:'Inferior'};A._announce(f"{_tr(D[B])} · {_tr("ortográfica")}");A.update()
	def _announce(A,txt):A.view_changed.emit(txt)
	def _pan(A,dx,dy):
		G,D,E=A.basis();C=max(1,A.height());F=A._pan_ref if A._pan_ref else A.dist
		if A.ortho:B=A.dist/C
		else:B=2.*math.tan(math.radians(25.))*F/C
		A.target=A.target-D*(dx*B)+E*(dy*B)
	def _orbit(A,dx,dy):
		if not dx and not dy:return
		A.yaw-=dx*.007;A.pitch=max(-1.55,min(1.55,A.pitch+dy*.007));A._salir_ortografica()
	def _salir_ortografica(A):
		if A.ortho and A._ortho_auto:A.ortho=_D;A._ortho_auto=_D;A._announce(_tr(_A0))
	def flip_view(A):A.yaw+=math.pi;A.pitch=-A.pitch;A._announce(_tr('Vista opuesta'));A.update()
	def _hit_at(B,x,y):A=B.pick_at(x,y);return _A if A is _A else np.asarray(A[2],dtype=np.float32)
	def _reach(A,x,y,fallback=_A):
		dist=_A
		if A.scene is not _A and A.scene.indices is not _A:
			if A._soup is _A:A._soup=picking.triangle_soup(A.scene)
			E=[A for A in A.visible_draws()if A.part.group not in GRUPOS_SIN_NAV];D=picking.candidates(A.scene,E,A.mvp(),x,y,A.width(),A.height(),A._soup);dist=float(D[0][1])if D else _A
		B=A._brush_hit(x,y)
		if B is not _A and(dist is _A or B[0]<dist):dist=B[0]
		C=A._objeto_hit(x,y)
		if C is not _A and(dist is _A or C[0]<dist):dist=C[0]
		if dist is _A:return fallback,_D
		return dist,_E
	def _ground_distance(A):B,C=A._reach(A.width()*.5,A.height()*.5);return B if C else _A
	def _cursor_ray(A,cursor):B=cursor;C,I,J=A.basis();D,E=max(1,A.width()),max(1,A.height());K=B.x()/D*2.-_C;L=_C-B.y()/E*2.;F=math.tan(math.radians(25.));G=C+I*(K*F*(D/E))+J*(L*F);H=np.linalg.norm(G);return G/H if H>1e-09 else C
	def _zoom(A,factor,cursor=_A):
		C=factor;B=cursor
		if B is _A or A.ortho:A._zoom_ortho(C,B);return
		D=A.eye();axis=D-A.target;E=np.linalg.norm(axis);axis=axis/E if E>1e-09 else np.array([0,0,1],dtype=np.float32);G=A._cursor_ray(B);F,H=A._reach(B.x(),B.y(),float(A.dist));I=D+G*(F*(_C-C));A.dist=max(.01,F*C if H else A.dist*C);A.target=I-axis*A.dist
	def _zoom_ortho(A,factor,cursor=_A):
		C=factor;B=cursor;G=A.dist;A.dist=max(.01,A.dist*C)
		if B is _A or not A.ortho:return
		M,H,I=A.basis();D,E=max(1,A.width()),max(1,A.height());J=B.x()/D*2.-_C;K=_C-B.y()/E*2.;F=G*.5;L=H*(J*F*(D/E))+I*(K*F);A.target=A.target+L*(_C-C)
	def pick_at(A,x,y):
		if A.scene is _A or A.scene.indices is _A:return
		if A._soup is _A:A._soup=picking.triangle_soup(A.scene)
		C=picking.candidates(A.scene,A.visible_draws(),A.mvp(),x,y,A.width(),A.height(),A._soup)
		if not C:A._pick_last=_A;return
		claves=[(A.part.group,A.part.index)for(A,B,C)in C];B=A._pick_last;D=0
		if B and abs(B[0]-x)<=6 and abs(B[1]-y)<=6 and B[2]in claves:D=(claves.index(B[2])+1)%len(claves)
		A._pick_last=x,y,claves[D];return C[D]
	def _moved_view(A):
		if A.camera_view:A.view_moved.emit()
		A.update()
	def camera_basis(A):B,D,C=A.basis();return A.eye(),B,C
	def look_from(A,eye,fwd,up,dist):
		D=eye;B=fwd;D=np.asarray(D,dtype=np.float32);B=np.asarray(B,dtype=np.float32);A.dist=float(max(dist,_C));A.target=D+B*A.dist;E=-B;A.pitch=math.asin(max(-_C,min(_C,float(E[2]))));A.yaw=math.atan2(float(E[1]),float(E[0]));A.roll=_B
		if up is not _A:
			base=np.cross(np.cross(B,UP),B);F=np.linalg.norm(base);C=np.asarray(up,dtype=np.float64);m=np.linalg.norm(C)
			if F>1e-06 and m>1e-06:base=base/F;C=C/m;A.roll=math.atan2(float(np.dot(np.cross(base,C),B)),float(np.dot(base,C)))
		A.update()
	def start_roll(A):
		if not A.camera_view or A._roll_mode:return _D
		A._roll_mode=_E;A._roll_base=A.roll;A._roll_ang0=A._angulo_cursor(A._last.x(),A._last.y());A._announce(_tr('Girar la vista'));return _E
	def _angulo_cursor(A,x,y):B,C=A.width()*.5,A.height()*.5;return math.atan2(y-C,x-B)
	def _roll_drag(A,x,y):
		if not A._roll_mode:return
		A.roll=A._roll_base+(A._angulo_cursor(x,y)-A._roll_ang0);A._moved_view()
	def end_roll(A,aplicar):
		if not A._roll_mode:return
		if not aplicar:A.roll=A._roll_base
		A._roll_mode=_D;A._moved_view()
	def letterbox(C):
		A,B=max(1,C.width()),max(1,C.height())
		if A/B>16/9:D=int(B*16/9);return(A-D)//2,0,D,B
		E=int(A*9/16);return 0,(B-E)//2,A,E
	def _project(A,p):
		m=A.mvp().T;D=np.append(np.asarray(p,dtype=np.float64),_C);B=m@D
		if abs(B[3])<1e-09:return
		C=B[:3]/B[3];return np.array([(C[0]*.5+.5)*A.width(),(.5-C[1]*.5)*A.height()])
	def start_transform(A,mode):
		if A.transform_pivot is _A or A._tmode is not _A:return _D
		B=A._project(A.transform_pivot)
		if B is _A:return _D
		pos=A.mapFromGlobal(QCursor.pos())
		if not A.rect().contains(pos):pos=A._last
		A._tmode=mode;A.taxis=_A;A._tnum='';A._tvalor=_B;A._tstart=np.array([pos.x(),pos.y()],dtype=np.float64),B;A.transform_update.emit(mode,A._delta(A._tstart[0]));return _E
	def set_axis(A,axis):
		if A._tmode is _A:return
		A.taxis=_A if A.taxis==axis else axis;A._emitir_transform()
	def teclado_transform(A,key,texto):
		B=texto
		if A._tmode is _A:return _D
		D=PASO_TECLA.get(A._tmode,_C)
		if key in(Qt.Key_Up,Qt.Key_Right,Qt.Key_Down,Qt.Key_Left):E=_C if key in(Qt.Key_Up,Qt.Key_Right)else-_C;A._tvalor=A._valor_actual()+E*D;A._tnum=_formato_num(A._tvalor);A._emitir_transform();return _E
		if key==Qt.Key_Backspace:A._tnum=A._tnum[:-1];A._tvalor=_leer_num(A._tnum);A._emitir_transform();return _E
		if key==Qt.Key_Minus:A._tnum=A._tnum[1:]if A._tnum.startswith('-')else'-'+A._tnum;A._tvalor=_leer_num(A._tnum);A._emitir_transform();return _E
		if B and(B.isdigit()or B in('.',',')):
			C='.'if B==','else B
			if C=='.'and'.'in A._tnum:return _E
			A._tnum+=C;A._tvalor=_leer_num(A._tnum);A._emitir_transform();return _E
		return _D
	def _valor_actual(A):
		if A._tnum:return A._tvalor
		if A._tmode==_Y:return _C
		return _B
	def texto_transform(A):
		if A._tmode is _A or not A._tnum:return''
		B={_L:' u',_T:'°',_Y:' x'}[A._tmode];return A._tnum+B
	def _emitir_transform(A):
		if A._tnum:A.transform_update.emit(A._tmode,A._valor_escrito())
		else:A.transform_update.emit(A._tmode,A._delta(A._last_np()))
	def _valor_escrito(C):
		A=C._tvalor;B=C.taxis
		if C._tmode==_L:out=[_B,_B,_B];out[0 if B is _A else B]=A;return tuple(out)
		if C._tmode==_Y:
			if B is _A:return A,A,A
			out=[_C,_C,_C];out[B]=A;return tuple(out)
		return A,2 if B is _A else B
	def _last_np(A):pos=A.mapFromGlobal(QCursor.pos());return np.array([pos.x(),pos.y()],dtype=np.float64)
	def _delta(A,now):
		C=now;D,B=A._tstart
		if A._tmode==_L:
			P,J,K=A.basis();L=A.eye();dist=float(np.linalg.norm(np.asarray(A.transform_pivot)-L));G=2.*math.tan(math.radians(25.))*max(dist,_C)/max(1,A.height());H=C-D;F=J*(H[0]*G)-K*(H[1]*G)
			if A.taxis is not _A:axis=np.zeros(3,dtype=np.float64);axis[A.taxis]=_C;F=axis*float(np.dot(F,axis))
			return tuple(float(A)for A in F)
		if A._tmode==_Y:
			I=np.linalg.norm(D-B);M=np.linalg.norm(C-B);E=max(.02,float(M/I))if I>4 else _C
			if A.taxis is _A:return E,E,E
			out=[_C,_C,_C];out[A.taxis]=E;return tuple(out)
		N=math.atan2(D[1]-B[1],D[0]-B[0]);O=math.atan2(C[1]-B[1],C[0]-B[0]);return math.degrees(N-O),2 if A.taxis is _A else A.taxis
	def cancel_transform(A,applied):
		if A._tmode is _A:return
		A._tmode=_A;A._tstart=_A;A.taxis=_A;A._tnum='';A._tvalor=_B;A.brush_xray=_D;A.show_selection=_E;A.camera_view=_D;A.transform_done.emit(applied)
	def mousePressEvent(A,ev):
		B=ev;A._last=B.pos();A.setFocus()
		if A._roll_mode:A.end_roll(B.button()==Qt.LeftButton);return
		if B.button()==Qt.RightButton:A._rc_press=B.pos()if A.dest_pick else _A
		if A.paint_mode and B.button()==Qt.LeftButton and not B.modifiers()&Qt.AltModifier and not B.modifiers()&Qt.ShiftModifier:
			if B.modifiers()&Qt.ControlModifier:A.paint_pick.emit(B.x(),B.y())
			else:A.paint_stroke.emit(B.x(),B.y(),_E)
			return
		if A._tmode is not _A:
			if B.button()==Qt.LeftButton:A.cancel_transform(_E)
			elif B.button()==Qt.RightButton:A.cancel_transform(_D)
			return
		if A.edit_mode and B.button()==Qt.LeftButton and not B.modifiers()&Qt.AltModifier:A._box_ini=B.pos();A._box_fin=_A;A._box_add=bool(B.modifiers()&Qt.ShiftModifier);A._box_kind='edit';return
		if A.agua_pick and B.button()==Qt.LeftButton and not B.modifiers()&Qt.AltModifier:A.agua_click.emit(B.x(),B.y(),bool(B.modifiers()&Qt.ShiftModifier));return
		if A.geiser_pick and B.button()==Qt.LeftButton and not B.modifiers()&Qt.AltModifier:A.geiser_click.emit(B.x(),B.y(),bool(B.modifiers()&Qt.ShiftModifier));return
		if A._sp_mode is not _A:
			if B.button()==Qt.LeftButton:A.end_spawn_edit(_E)
			elif B.button()==Qt.RightButton:A.end_spawn_edit(_D)
			return
		if A._ob_mode is not _A:
			if B.button()==Qt.LeftButton:A.end_obj_edit(_E)
			elif B.button()==Qt.RightButton:A.end_obj_edit(_D)
			return
		if A._hs_mode is not _A:A.end_hueso_edit(B.button()==Qt.LeftButton);return
		if A._lz_mode is not _A:
			if B.button()==Qt.LeftButton:A.end_luz_edit(_E)
			elif B.button()==Qt.RightButton:A.end_luz_edit(_D)
			return
		if A.normal_mode and B.button()==Qt.RightButton and not B.modifiers()&Qt.AltModifier:
			G=A.tri_at(B.x(),B.y())
			if G>=0:A.face_flip.emit(G)
			return
		if A.light_mode and B.button()==Qt.LeftButton and not B.modifiers()&Qt.AltModifier:
			if A.luz_at(B.x(),B.y())<0:A._box_ini=B.pos();A._box_fin=_A;A._box_add=bool(B.modifiers()&Qt.ShiftModifier);A._box_kind='luz';return
			C=A.luz_at(B.x(),B.y())
			if C>=0:
				if B.modifiers()&Qt.ShiftModifier:
					if C in A.luz_sels:A.luz_sels.discard(C)
					else:A.luz_sels.add(C)
				else:A.luz_sels={C}
				A._lz_ref=C if C in A.luz_sels else min(A.luz_sels)if A.luz_sels else-1;A.luz_selection.emit(A._lz_ref);A.update();return
			if A.luz_sels and not B.modifiers()&Qt.ShiftModifier:A.clear_luz_selection();A.luz_selection.emit(-1)
		if A.pose_mode and B.button()==Qt.LeftButton:
			D=A.hueso_at(B.x(),B.y())
			if D>=0:A.hueso_sel=D;A.hueso_selection.emit(D);A.update();return
		if A.objeto_pick and not A.objeto_mode and B.button()==Qt.LeftButton and not B.modifiers()&Qt.AltModifier:
			C=A.objeto_at(B.x(),B.y())
			if C>=0:A.obj_sels={C};A._ob_ref=C;A.objeto_selection.emit(C);A.update();return
			if A.obj_sels:A.obj_sels.clear();A._ob_ref=-1;A.objeto_selection.emit(-1);A.update()
		if A.objeto_mode and not A.pose_mode and B.button()==Qt.LeftButton and not B.modifiers()&Qt.AltModifier:
			C=A.objeto_at(B.x(),B.y())
			if C>=0:
				if B.modifiers()&Qt.ShiftModifier:
					if C in A.obj_sels:A.obj_sels.discard(C)
					else:A.obj_sels.add(C)
				else:A.obj_sels={C}
				A._ob_ref=C if C in A.obj_sels else min(A.obj_sels)if A.obj_sels else-1;A.objeto_selection.emit(A._ob_ref);A.update();return
			if A.obj_sels and not B.modifiers()&Qt.ShiftModifier:A.obj_sels.clear();A._ob_ref=-1;A.objeto_selection.emit(-1);A.update()
		if A.show_spawns and B.button()==Qt.LeftButton and not A.edit_mode and not B.modifiers()&Qt.AltModifier:
			C=A.spawn_at(B.x(),B.y())
			if C>=0:
				if B.modifiers()&Qt.ShiftModifier:
					if C in A.spawn_sels:A.spawn_sels.discard(C)
					else:A.spawn_sels.add(C)
				else:A.spawn_sels={C}
				A._sp_ref=C if C in A.spawn_sels else min(A.spawn_sels)if A.spawn_sels else-1;A.spawn_selection.emit(bool(A.spawn_sels));A.update();return
			if A.spawn_sels and not B.modifiers()&Qt.ShiftModifier:A.clear_spawn_selection()
		if A.force_particles and B.button()==Qt.LeftButton and not B.modifiers()&Qt.AltModifier:
			E=A.water_hit(B.x(),B.y())
			if E is not _A:A.splash_burst(E);A._water_drag=_E;A._water_last=E
			return
		if B.button()==Qt.LeftButton and not A.fly_mode and not A.light_mode and not A.solo_vista and not B.modifiers()&Qt.AltModifier:A._box_ini=B.pos();A._box_fin=_A;A._box_add=bool(B.modifiers()&Qt.ShiftModifier)and not A.seleccion_simple;A._box_kind='pick'
		if B.buttons()&(Qt.MiddleButton|Qt.RightButton)or B.buttons()&Qt.LeftButton and B.modifiers()&Qt.AltModifier:
			H,F=A._reach(B.x(),B.y())
			if not F:H,F=A._reach(A.width()*.5,A.height()*.5)
			A._pan_ref=H if F else _A
	def mouseReleaseEvent(A,ev):
		B=ev
		if B.button()==Qt.LeftButton and A._box_ini is not _A:
			C,D,E,kind=A._box_ini,A._box_fin,A._box_add,A._box_kind;A._box_ini=A._box_fin=A._box_kind=_A;A.update()
			if D is _A:
				if kind=='edit':A.edit_click.emit(C.x(),C.y(),E)
				elif kind=='pick':A._pick_click(C.x(),C.y(),E)
			else:A.box_select.emit(min(C.x(),D.x()),min(C.y(),D.y()),max(C.x(),D.x()),max(C.y(),D.y()),E)
			return
		if B.button()==Qt.RightButton and A._rc_press is not _A:
			G=abs(B.x()-A._rc_press.x())<=3 and abs(B.y()-A._rc_press.y())<=3;A._rc_press=_A
			if G:F=A.pick_at(B.x(),B.y());A.dest_picked.emit(_A if F is _A else(F[0].part.group,F[0].part.index))
		if B.button()==Qt.LeftButton:A._water_drag=_D;A._water_last=_A
		if A.paint_mode and B.button()==Qt.LeftButton:A.paint_end.emit()
		if not B.buttons():A._pan_ref=_A
	def mouseMoveEvent(A,ev):
		B=ev
		if A._roll_mode:A._roll_drag(B.x(),B.y());A._last=B.pos();return
		if A._tmode is not _A:
			if not A._tnum:A.transform_update.emit(A._tmode,A._delta(np.array([B.x(),B.y()],dtype=np.float64)))
			return
		C=B.buttons();A._hover=B.pos()
		if A._box_ini is not _A and C&Qt.LeftButton:
			if A._box_fin is not _A or abs(B.x()-A._box_ini.x())>4 or abs(B.y()-A._box_ini.y())>4:A._box_fin=B.pos();A.update()
			return
		if A._sp_mode is not _A:A._spawn_drag(B.x(),B.y());A._last=B.pos();return
		if A._ob_mode is not _A:A._obj_drag(B.x(),B.y());A._last=B.pos();return
		if A._hs_mode is not _A:A._hueso_drag(B.x(),B.y());A._last=B.pos();return
		if A._lz_mode is not _A:A._luz_drag(B.x(),B.y());A._last=B.pos();return
		if A._water_drag and C&Qt.LeftButton:
			D=A.water_hit(B.x(),B.y())
			if D is not _A:
				E=A._water_last;I=A._tam_gota()*.35
				if E is _A or np.linalg.norm(D-E)>I:A.splash_trail(D,_A if E is _A else D-E);A._water_last=D
			A._last=B.pos();return
		if A.paint_mode:
			A._paint_pos=B.pos();A.update()
			if C&Qt.LeftButton and not B.modifiers()&Qt.AltModifier and not B.modifiers()&Qt.ControlModifier and not B.modifiers()&Qt.ShiftModifier:A._last=B.pos();A.paint_stroke.emit(B.x(),B.y(),_D);return
		if not C:A._last=B.pos();return
		G=B.x()-A._last.x();F=B.y()-A._last.y();A._last=B.pos();H=B.modifiers();J=bool(C&Qt.LeftButton)and bool(H&Qt.AltModifier)
		if C&Qt.MiddleButton or J:
			if H&Qt.ShiftModifier:A._pan(G,F)
			elif H&Qt.ControlModifier:A._zoom(.99**-F)
			else:A._orbit(G,F)
		elif C&Qt.RightButton:A._pan(G,F)
		else:return
		A._moved_view()
	def wheelEvent(A,ev):
		B=ev.angleDelta().y()/12e1
		if A.paint_mode and ev.modifiers()&Qt.ControlModifier:A.paint_radius=int(max(6,min(400,A.paint_radius+B*6)));A.paint_radius_changed.emit(A.paint_radius);A.update();return
		A._zoom(.88**B,ev.pos());A._moved_view()
	def keyPressEvent(A,ev):
		C=ev;B=C.key()
		if A._lz_mode is not _A:
			if B==Qt.Key_Escape:A.end_luz_edit(_D)
			elif B in(Qt.Key_Return,Qt.Key_Enter):A.end_luz_edit(_E)
			elif B in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):A.set_luz_eje({Qt.Key_X:'x',Qt.Key_Y:'y',Qt.Key_Z:'z'}[B])
			return
		if A.light_mode:
			if B in(Qt.Key_G,Qt.Key_R)and A.luz_sels:A.start_luz_edit(_L if B==Qt.Key_G else _T);return
			if B==Qt.Key_Escape and A.luz_sels:A.clear_luz_selection();A.luz_selection.emit(-1);return
			if B in(Qt.Key_A,Qt.Key_S):return
		if A._sp_mode is not _A:
			if B==Qt.Key_Escape:A.end_spawn_edit(_D)
			elif B in(Qt.Key_Return,Qt.Key_Enter):A.end_spawn_edit(_E)
			return
		if A._hs_mode is not _A:
			if B==Qt.Key_Escape:A.end_hueso_edit(_D)
			elif B in(Qt.Key_Return,Qt.Key_Enter):A.end_hueso_edit(_E)
			elif B in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):A.set_hueso_eje({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[B])
			return
		if A._ob_mode is not _A:
			if B==Qt.Key_Escape:A.end_obj_edit(_D)
			elif B in(Qt.Key_Return,Qt.Key_Enter):A.end_obj_edit(_E)
			elif B in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z)and A._ob_mode==_L:A.set_obj_eje({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[B])
			return
		if A.objeto_mode and A.obj_sels and B in(Qt.Key_G,Qt.Key_R):
			if A.pose_mode:A.start_hueso_edit(_L if B==Qt.Key_G else _T)
			else:A.start_obj_edit(_L if B==Qt.Key_G else _T)
			return
		if A.pose_mode and B==Qt.Key_I:A.clave_requested.emit();return
		if A.objeto_mode and B==Qt.Key_Tab:A.set_pose_mode(not A.pose_mode);return
		if A.objeto_mode and B==Qt.Key_Space:A.set_obj_play(not A.obj_play);return
		if A.objeto_mode and B in(Qt.Key_A,Qt.Key_S,Qt.Key_H):return
		if A.objeto_mode and B==Qt.Key_Escape and A.obj_sels:A.obj_sels.clear();A._ob_ref=-1;A.objeto_selection.emit(-1);A.update();return
		if A.show_spawns and A.spawn_sels and not A.edit_mode and B in(Qt.Key_G,Qt.Key_R):A.start_spawn_edit(_L if B==Qt.Key_G else _T);return
		if A._tmode is not _A:
			if B==Qt.Key_Escape:A.cancel_transform(_D)
			elif B in(Qt.Key_Return,Qt.Key_Enter):A.cancel_transform(_E)
			elif B in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):A.set_axis({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[B])
			return
		if A.edit_mode and B in(Qt.Key_G,Qt.Key_S,Qt.Key_R):A.start_transform({Qt.Key_G:_L,Qt.Key_S:_Y,Qt.Key_R:_T}[B]);return
		F=bool(C.modifiers()&Qt.ControlModifier);D=bool(C.modifiers()&Qt.KeypadModifier);E={Qt.Key_1:(_p,_q),Qt.Key_3:(_r,_s),Qt.Key_7:(_t,_u)}
		if B in E and D:A.set_view(E[B][1 if F else 0])
		elif B==Qt.Key_5 and D:A.ortho=not A.ortho;A._ortho_auto=_D;A._announce(_tr('Ortográfica')if A.ortho else _tr(_A0));A.update()
		elif B==Qt.Key_9 and D:A.flip_view()
		elif B in(Qt.Key_Period,Qt.Key_Comma):A.focus_selected()
		elif B==Qt.Key_Home:
			if C.modifiers()&Qt.ShiftModifier:A.frame_all()
			else:A.reset_view()
		elif B==Qt.Key_V and not A.edit_mode:A.set_fly(not A.fly_mode)
		elif B==Qt.Key_A and not A.edit_mode and not A.fly_mode:A.select_all_requested.emit()
		elif B==Qt.Key_H:
			if C.modifiers()&Qt.AltModifier:A.unhide_requested.emit()
			elif A.selected is not _A:A.hide_requested.emit((A.selected.part.group,A.selected.part.index))
		elif B in(Qt.Key_Ccedilla,Qt.Key_Slash)or C.text()in('ç','Ç'):A.isolate_requested.emit(_A if A.selected is _A else(A.selected.part.group,A.selected.part.index))
		if A.fly_mode:A._keys.add(B)
	def keyReleaseEvent(A,ev):A._keys.discard(ev.key())
	def fly_speed(A):C=A._probe if A._probe else A.dist;B=A.scene.radius if A.scene else 1e3;return max(min(C*.02,B*.05),B*.0006)
	def set_fly(A,on):
		on=bool(on)and not A.edit_mode
		if on==A.fly_mode:return
		A.fly_mode=on;A._keys.clear();A._probe=_A;A._announce(_tr('Modo vuelo')if on else'Modo seleccion');A.fly_changed.emit(on);A.update()
	def _tick(A):
		D=time.monotonic();E=min(.25,max(_B,D-A._anim_clock));A._anim_clock=D;I=bool(A._part_info and A._part_info.get(_c)and(A.show_particles or A.force_particles)or A._splash or A._nubes and A.show_clouds and A.anim_preview and A._nubes_anim[1]or A._agua and A.show_agua and A.anim_preview or A._geiser and A.show_geiser and A.anim_preview or A._anim_map and A.show_anim_tex or A._objetos and A.show_objetos and A.anim_preview)
		if(A._anim_any and A.anim_preview or I)and A.isVisible():
			A.anim_time+=E
			if A._objetos and A.show_objetos and A.anim_preview and A.obj_play:
				A.obj_tiempo+=E
				if A.objeto_mode and A._ob_ref>=0:A.objeto_frame.emit(A.obj_frame_de(A._ob_ref))
			A.update()
		if not A.fly_mode or not A._keys or not A.isVisible()or A.edit_mode:return
		B=np.zeros(3,dtype=np.float32);F,G,K=A.basis()
		for(key,J)in((Qt.Key_W,F),(Qt.Key_S,-F),(Qt.Key_D,G),(Qt.Key_A,-G),(Qt.Key_Space,UP),(Qt.Key_C,-UP)):
			if key in A._keys:B=B+J
		H=np.linalg.norm(B)
		if H<1e-06:A._probe=_A;return
		A._frames=getattr(A,'_frames',0)+1
		if A._frames%12==1:A._probe=A._ground_distance()
		C=A.fly_speed()
		if Qt.Key_Shift in A._keys:C*=3.5
		if Qt.Key_Control in A._keys:C*=.25
		A.target=A.target+B/H*C;A.update()
