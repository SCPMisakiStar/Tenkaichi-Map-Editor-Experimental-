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
def perspective(fovy,aspect,near,far):B=far;A=near;f=_C/math.tan(math.radians(fovy)*.5);m=np.zeros((4,4),dtype=np.float32);m[0,0]=f/max(aspect,1e-06);m[1,1]=f;m[2,2]=(B+A)/(A-B);m[2,3]=2*B*A/(A-B);m[3,2]=-_C;return m
def ortho(half_h,aspect,near,far):C=half_h;B=far;A=near;w=C*max(aspect,1e-06);m=np.eye(4,dtype=np.float32);m[0,0]=_C/w;m[1,1]=_C/C;m[2,2]=-2./(B-A);m[2,3]=-(B+A)/(B-A);return m
def look_at(eye,target,up):A=eye;A=np.asarray(A,dtype=np.float32);target=np.asarray(target,dtype=np.float32);f=target-A;n=np.linalg.norm(f);f=f/n if n>1e-06 else np.array([0,1,0],dtype=np.float32);s=np.cross(f,np.asarray(up,dtype=np.float32));n=np.linalg.norm(s);s=s/n if n>1e-06 else np.array([1,0,0],dtype=np.float32);B=np.cross(s,f);m=np.eye(4,dtype=np.float32);m[0,:3],m[1,:3],m[2,:3]=s,B,-f;m[0,3]=-np.dot(s,A);m[1,3]=-np.dot(B,A);m[2,3]=np.dot(f,A);return m
class GLView(QOpenGLWidget):
	view_changed=pyqtSignal(str);part_picked=pyqtSignal(object,bool);select_all_requested=pyqtSignal();fly_changed=pyqtSignal(bool);edit_click=pyqtSignal(int,int,bool);box_select=pyqtSignal(int,int,int,int,bool);agua_click=pyqtSignal(int,int,bool);geiser_click=pyqtSignal(int,int,bool);transform_update=pyqtSignal(str,object);transform_done=pyqtSignal(bool);view_moved=pyqtSignal();paint_stroke=pyqtSignal(int,int,bool);paint_end=pyqtSignal();paint_pick=pyqtSignal(int,int);paint_radius_changed=pyqtSignal(int);hide_requested=pyqtSignal(object);isolate_requested=pyqtSignal(object);spawn_edited=pyqtSignal(list);objeto_selection=pyqtSignal(int);objeto_edited=pyqtSignal(list);objeto_frame=pyqtSignal(float);objeto_play=pyqtSignal(bool);pose_mode_changed=pyqtSignal(bool);hueso_selection=pyqtSignal(int);clave_requested=pyqtSignal();hueso_editado=pyqtSignal(int,object,object);spawn_selection=pyqtSignal(bool);luz_edited=pyqtSignal();luz_selection=pyqtSignal(int);luz_dragging=pyqtSignal();face_flip=pyqtSignal(int);unhide_requested=pyqtSignal();dest_picked=pyqtSignal(object)
	def __init__(self,parent=_A):super().__init__(parent);self.setFocusPolicy(Qt.StrongFocus);self.setMouseTracking(_E);self.scene=_A;self.error='';self._ready=_D;self._dirty=_D;self._vao=self._vbo=self._ibo=0;self._lvao=self._lvbo=0;self._cfvao=self._cfvbo=0;self._cf_count=0;self._gvao=self._gvbo=0;self._grid_count=0;self._line_ranges={};self._textures=[];self._rotas={};self._white=0;self.target=np.zeros(3,dtype=np.float32);self.dist=1e2;self.yaw=-.9;self.pitch=.45;self.ortho=_D;self._ortho_auto=_D;self.show_textures=_E;self.show_vcolor=_E;self.wireframe=_D;self.show_collision=_E;self.show_limits=_E;self.show_spheres=_D;self.show_grid=_E;self.backface_cull=_D;self.groups=set(range(8));self.hidden=set();self.isolated=_A;self.selected=_A;self.selection=[];self.fly_mode=_D;self._last=QPoint();self._keys=set();self._probe=_A;self._pan_ref=_A;self._rc_press=_A;self.dest_pick=_D;self._soup=_A;self._pick_last=_A;self.edit_mode=_D;self.transform_pivot=_A;self._brush_lines=_A;self._brush_sel=_A;self._brush_soup=_A;self._ground_soup=_A;self._ground_pisable=_A;self._ground_todo=_A;self._ground_top=_B;self.sun=_A;self.show_sun=_E;self._sol_vao=self._sol_vbo=0;self._sol_disco=0;self._hover=_A;self._vpts=_A;self._vsel=_A;self._vedges=_A;self._vvao=self._vvbo=0;self._vedge_count=0;self._barrier=_A;self._barrier_img=_A;self._part_info=_A;self._part_img=_A;self._fx_vao=self._fx_vbo=0;self._splash=[];self.spawns=[];self.show_spawns=_E;self.spawn_sels=set();self._sp_ref=-1;self._sp_mode=_A;self._sp_base=_A;self._sp_ancla=_B,_B;self._sp_vao=self._sp_vbo=0;self.normal_mode=_D;self._nm_datos=_A;self._nm_nrm=_A;self._nm_cen=_A;self._nm_ojo=_A;self._nm_vao=self._nm_vbo=0;self._nm_cap=0;self.light_mode=_D;self.light_lit=_D;self.luces=[];self.luz_sels=set();self._lz_ref=-1;self._lz_mode=_A;self._lz_base=_A;self._lz_eje=_A;self._lz_scr0=0,0;self._lz_ancla=_A;self._lz_dir0=np.array([_B,_B,-_C]),_C;self._lz_vao=self._lz_vbo=0;self._water_drag=_D;self.splash_info=_A;self._splash_imgs=[];self._splash_texs=[];self._salp_dirty=_E;self._geiser=[];self._geiser_imgs=[];self._geiser_texs=[];self._gei_dirty=_E;self._gei_sel=set();self.show_anim_tex=_E;self.show_objetos=_E;self._objetos=[];self._obj_vao=self._obj_vbo=0;self._obj_texs=[];self._obj_runs=[];self._obj_dirty=_D;self._obj_bloques=[];self._obj_frame=_A;self._obj_cache=_A;self.objeto_mode=_D;self.objeto_pick=_D;self.obj_play=_E;self.obj_tiempo=_B;self._obj_ultimo_aviso=-1;self.obj_sels=set();self.obj_ocultos=set();self._ob_ref=-1;self._ob_mode=_A;self._ob_base=_A;self._ob_ancla=_A;self._ob_eje=_A;self._ob_pixel=QPoint();self.pose_mode=_D;self.hueso_sel=-1;self._hs_mode=_A;self._hs_eje=_A;self._hs_orig=_A;self._hs_delta=np.zeros(3);self._hs_eje_giro=_A;self._hs_ancla=QPoint();self.pose_sucia=_D;self.cull_frustum=_E;self._cull_centros=_A;self._cull_radios=_A;self._cull_idx={};self._cull_escena=_A;self._tnum='';self._tvalor=_B;self._box_ini=_A;self._box_fin=_A;self._box_add=_D;self._box_kind=_A;self._anim_far=_A;self._anim_map={};self._anim_ciclos=[];self._tor_info=_A;self._tor_imgs=[];self._tor_texs=[];self._tor_dirty=_E;self.show_geiser=_E;self.geiser_pick=_D;self._water_last=_A;self._part_tex=0;self._part_vao=self._part_vbo=0;self._part_pos=_A;self._part_dirty=_E;self.show_particles=_D;self.force_particles=_D;self.solo_vista=_D;self.seleccion_simple=_D;self._barrier_tex=0;self._bar_vao=self._bar_vbo=0;self._bar_count=0;self._bar_dirty=_E;self._nubes=[];self._nubes_anim=4,20,0;self._nub_vao=self._nub_vbo=0;self._nub_runs=[];self._nub_texs=[];self._nub_dirty=_E;self.show_clouds=_E;self._agua=[];self._agua_norm=[];self._ag_vao=self._ag_vbo=0;self._ag_runs=[];self._ag_texs=[];self._ag_norm_texs=[];self._ag_dirty=_E;self.show_agua=_E;self._ag_sel=set();self._ag_nivel=_A;self._ag_tintes={};self.agua_pick=_D;self.inmersion=_A;self._vdirty=_E;self._brush_dirty=_D;self._bvao=self._bvbo=0;self._cvao=self._cvbo=0;self._brush_count=0;self._brush_sel_count=0;self._tmode=_A;self._tstart=_A;self.taxis=_A;self.brush_xray=_D;self.show_selection=_E;self.camera_view=_D;self.roll=_B;self._roll_mode=_D;self._roll_base=_B;self._roll_ang0=_B;self.part_offsets={};self.marked=[];self.focus_keys=_A;self.show_triggers=_D;self.show_dsub=_D;self.anim_preview=_E;self.anim_time=_B;self._anim_any=_D;self._cielo=_A;self.sky_fade=_E;self.show_fragments=_D;self.show_mesh=_D;self.paint_mode=_D;self.paint_radius=60;self._paint_pos=_A;self._anim_clock=time.monotonic();self._timer=QTimer(self);self._timer.timeout.connect(self._tick);self._timer.start(16)
	def set_scene(self,sc,keep_view=_D):
		A=sc;self.scene=A;self.invalidar_cull();self._soup=_A;self.edit_mode=_D;self.transform_pivot=_A;self._brush_lines=_A;self._brush_sel=_A;self._brush_dirty=_D;self._bvao=self._bvbo=0;self._brush_count=0;self._brush_sel_count=0;self._tmode=_A;self._tstart=_A;self.taxis=_A;self.brush_xray=_D;self.show_selection=_E;self.camera_view=_D;self.roll=_B;self._roll_mode=_D;self._roll_base=_B;self._roll_ang0=_B;self.part_offsets={};self.marked=[];self.focus_keys=_A;self.show_triggers=_D;self.show_dsub=_D;self.anim_time=_B;self._anim_any=bool(A is not _A and any(A.part.anim for A in A.draws));self._cielo=self._rango_cielo(A);self._dirty=_E;self.selected=_A;self.selection=[];self.hidden=set();self.isolated=_A
		if A is not _A and not keep_view:self.reset_view()
		self.update()
	def initializeGL(self):
		try:
			self.prog=self._program(VS_MESH,FS_MESH);self.lprog=self._program(VS_LINE,FS_LINE);self._u={n:GL.glGetUniformLocation(self.prog,n)for n in(_G,'uTex',_H,_M,_J,_I,_K,_Z,_i,_j,_U,_P)};self._lu={n:GL.glGetUniformLocation(self.lprog,n)for n in(_G,_N,_k)};self._white=self._make_white();A=self.context()
			if A is not _A:A.aboutToBeDestroyed.connect(self._forget_gl,Qt.UniqueConnection)
			self._ready=_E
		except Exception as exc:self.error=str(exc);self._ready=_D
		GL.glClearColor(.09,.095,.105,_C);GL.glEnable(GL.GL_DEPTH_TEST);GL.glDepthFunc(GL.GL_LEQUAL)
	def _program(self,vs_src,fs_src):
		C='replace';B='utf-8';prog=GL.glCreateProgram()
		for(src,kind)in((vs_src,GL.GL_VERTEX_SHADER),(fs_src,GL.GL_FRAGMENT_SHADER)):
			A=GL.glCreateShader(kind);GL.glShaderSource(A,src);GL.glCompileShader(A)
			if not GL.glGetShaderiv(A,GL.GL_COMPILE_STATUS):raise RuntimeError(GL.glGetShaderInfoLog(A).decode(B,C))
			GL.glAttachShader(prog,A);GL.glDeleteShader(A)
		GL.glLinkProgram(prog)
		if not GL.glGetProgramiv(prog,GL.GL_LINK_STATUS):raise RuntimeError(GL.glGetProgramInfoLog(prog).decode(B,C))
		return prog
	def _make_white(self):A=GL.glGenTextures(1);GL.glBindTexture(GL.GL_TEXTURE_2D,A);GL.glTexImage2D(GL.GL_TEXTURE_2D,0,GL.GL_RGBA,1,1,0,GL.GL_RGBA,GL.GL_UNSIGNED_BYTE,bytes([255,255,255,255]));GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MIN_FILTER,GL.GL_NEAREST);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MAG_FILTER,GL.GL_NEAREST);return A
	def _release(self):
		if self._vbo:GL.glDeleteBuffers(1,[self._vbo]);GL.glDeleteBuffers(1,[self._ibo]);GL.glDeleteVertexArrays(1,[self._vao]);self._vao=self._vbo=self._ibo=0
		for(B,A)in((self._lvao,self._lvbo),(self._gvao,self._gvbo),(self._cfvao,self._cfvbo)):
			if A:GL.glDeleteBuffers(1,[A]);GL.glDeleteVertexArrays(1,[B])
		self._lvao=self._lvbo=self._gvao=self._gvbo=0;self._cfvao=self._cfvbo=0;self._cf_count=0
		if self._textures:GL.glDeleteTextures(len(self._textures),self._textures);self._textures=[]
		self._rotas={}
	def _line_buffer(self,arrays):A=GL.glGenVertexArrays(1);GL.glBindVertexArray(A);B=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,B);data=np.concatenate(arrays).astype(np.float32);GL.glBufferData(GL.GL_ARRAY_BUFFER,data.nbytes,data,GL.GL_STATIC_DRAW);GL.glEnableVertexAttribArray(0);GL.glVertexAttribPointer(0,3,GL.GL_FLOAT,GL.GL_FALSE,12,GL.ctypes.c_void_p(0));GL.glBindVertexArray(0);return A,B
	def set_particles(self,info,img):self._part_info=info;self._part_img=img;self._part_dirty=_E;self._part_pos=_A;self.update()
	def _part_setup(self):
		info=self._part_info;n=max(0,min(400,int(info.get('count',0))));A=np.random.default_rng(7);self._part_pos=(A.random((n,3))-.5)*2.;self._part_jit=A.uniform(.75,1.25,n);self._part_esc=A.uniform(.7,1.35,n)
		if self._part_vbo:GL.glDeleteBuffers(1,[self._part_vbo]);GL.glDeleteVertexArrays(1,[self._part_vao]);self._part_vao=self._part_vbo=0
		if self._part_tex:GL.glDeleteTextures(1,[self._part_tex]);self._part_tex=0
		if n:
			self._part_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(self._part_vao);self._part_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._part_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,n*6*36,_A,GL.GL_DYNAMIC_DRAW)
			for(loc,size,C)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(loc);GL.glVertexAttribPointer(loc,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(C))
			GL.glBindVertexArray(0)
		if self._part_img is not _A:
			B=self._part_img.convert(_b);self._part_tex=GL.glGenTextures(1);GL.glBindTexture(GL.GL_TEXTURE_2D,self._part_tex);GL.glTexImage2D(GL.GL_TEXTURE_2D,0,GL.GL_RGBA,B.width,B.height,0,GL.GL_RGBA,GL.GL_UNSIGNED_BYTE,B.tobytes())
			for(k,v)in((GL.GL_TEXTURE_MIN_FILTER,GL.GL_LINEAR),(GL.GL_TEXTURE_MAG_FILTER,GL.GL_LINEAR),(GL.GL_TEXTURE_WRAP_S,GL.GL_CLAMP_TO_EDGE),(GL.GL_TEXTURE_WRAP_T,GL.GL_CLAMP_TO_EDGE)):GL.glTexParameteri(GL.GL_TEXTURE_2D,k,v)
		self._part_dirty=_D
	def _draw_particles(self,mvp):
		if not(self.show_particles or self.force_particles):return
		info=self._part_info
		if not info or not info.get(_c)or self._fx_mode()in(_d,_f):return
		if self._part_dirty:self._part_setup()
		if not self._part_vao or self._part_pos is _A or not len(self._part_pos):return
		D=np.asarray(info.get('vel',(_B,_B,_B)),dtype=np.float64);base=max(_C,float(info.get('size',12.)));F=base*PART_ESCALA;B=float(info.get('box',_B))or max(PART_CAJA_MIN,base*PART_CAJA);G=np.asarray(self.eye(),dtype=np.float64);E,right,C=self.basis();E=np.asarray(E,dtype=np.float64);right=np.asarray(right,dtype=np.float64);C=np.asarray(C,dtype=np.float64);H=np.array([-D[0],D[1],D[2]])*PART_FPS*self.anim_time;local=self._part_pos*B+H*self._part_jit[:,_A];local=np.mod(local+B,2.*B)-B;local[:,2]+=B*PART_FRENTE;pos=G+right*local[:,0:1]+C*local[:,1:2]+E*local[:,2:3];r=right*F*.5;I=C*F*.5;J=(-1,-1,_B,_C),(1,-1,_C,_C),(1,1,_C,_B),(-1,-1,_B,_C),(1,1,_C,_B),(-1,1,_B,_B);n=len(pos);K=self._part_esc[:,_A];A=np.zeros((n,6,9),dtype=np.float32)
		for(k,(L,M,N,O))in enumerate(J):A[:,k,0:3]=pos+(r*L+I*M)*K;A[:,k,3]=N;A[:,k,4]=O
		A[:,:,5:9]=_C;GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(self._u[_M],1 if self._part_tex else 0);GL.glUniform1i(self._u[_J],0);GL.glUniform1i(self._u[_P],0);GL.glUniform4f(self._u[_H],_C,_C,_C,PART_ALFA);GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glUniform2f(self._u[_K],_B,_B);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindTexture(GL.GL_TEXTURE_2D,self._part_tex or self._white);GL.glBindVertexArray(self._part_vao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._part_vbo);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,A.nbytes,A);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glDisable(GL.GL_CULL_FACE);GL.glDrawArrays(GL.GL_TRIANGLES,0,n*6)
		if self.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND);GL.glBindVertexArray(0)
	def _fx_buffer(self):
		if not self._fx_vao:
			self._fx_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(self._fx_vao);self._fx_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._fx_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,110592,_A,GL.GL_DYNAMIC_DRAW)
			for(loc,size,A)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(loc);GL.glVertexAttribPointer(loc,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(A))
			GL.glBindVertexArray(0)
		return self._fx_vao,self._fx_vbo
	def _tam_pantalla(self,puntos,fraccion):A=np.asarray(self.eye(),dtype=np.float64);dist=np.linalg.norm(np.asarray(puntos,dtype=np.float64)-A,axis=-1);return 2.*dist*math.tan(math.radians(FOV)*.5)*fraccion
	def set_sun(self,direccion):
		A=direccion
		if A is _A:self.sun=_A
		else:v=np.asarray(A,dtype=np.float64);n=float(np.linalg.norm(v));self.sun=_A if n<1e-06 else v/n
		self.update()
	def _sol_lineas(self,p,centro,g):
		L,right,B=self.basis();right=np.asarray(right,dtype=np.float64);B=np.asarray(B,dtype=np.float64);A=[];F=28
		for i in range(F):G=2*math.pi*i/F;H=2*math.pi*(i+1)/F;A.append(tuple(p+right*math.cos(G)*g+B*math.sin(G)*g));A.append(tuple(p+right*math.cos(H)*g+B*math.sin(H)*g))
		for i in range(8):a=2*math.pi*i/8;I=right*math.cos(a)+B*math.sin(a);A.append(tuple(p+I*g*1.35));A.append(tuple(p+I*g*2.))
		self._sol_disco=len(A);v=centro-p;D=float(np.linalg.norm(v))
		if D>1e-06:
			C=v/D;trozos=14;E=D/trozos
			for i in range(trozos):
				if i%2:continue
				A.append(tuple(p+C*(E*i)));A.append(tuple(p+C*(E*(i+.9))))
			lado=np.cross(C,np.array([_B,_B,_C]));n=float(np.linalg.norm(lado))
			if n>1e-06:
				lado=lado/n;J=p+C*D
				for K in(_C,-_C):A.append(tuple(J));A.append(tuple(J-C*E*.6+lado*K*E*.3))
		return A
	def _sombra_lineas(self,centro,largo):
		C=centro;B=largo;A=np.array([-self.sun[0],-self.sun[1],_B],dtype=np.float64);n=float(np.linalg.norm(A))
		if n<1e-06:return[]
		A=A/n;lado=np.cross(A,np.array([_B,_B,_C]));fin=C+A*B;D=[tuple(C),tuple(fin)]
		for E in(_C,-_C):D+=[tuple(fin),tuple(fin-A*B*.22+lado*E*B*.12)]
		return D
	def _draw_sun(self,mvp):
		if not self.show_sun or self.sun is _A or self.scene is _A:return
		A,radio=self._ancla();A=np.asarray(A,dtype=np.float64);p=A+self.sun*radio*1.15;g=float(self._tam_pantalla(p,SOL_PANTALLA))*.5;B=self._sol_lineas(p,A,max(g,.001));C=self._sombra_lineas(A,radio*.3);D=np.asarray(B+C,dtype=np.float32)
		if not len(D):return
		if not self._sol_vbo:self._sol_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(self._sol_vao);self._sol_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._sol_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,49152,_A,GL.GL_DYNAMIC_DRAW);GL.glEnableVertexAttribArray(0);GL.glVertexAttribPointer(0,3,GL.GL_FLOAT,GL.GL_FALSE,12,GL.ctypes.c_void_p(0))
		else:GL.glBindVertexArray(self._sol_vao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._sol_vbo)
		GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,D.nbytes,D);GL.glUseProgram(self.lprog);GL.glUniformMatrix4fv(self._lu[_G],1,GL.GL_FALSE,mvp);GL.glUniform4f(self._lu[_N],_C,.82,.3,_C);GL.glDrawArrays(GL.GL_LINES,0,len(B))
		if C:GL.glUniform4f(self._lu[_N],.35,.35,.42,_C);GL.glDrawArrays(GL.GL_LINES,len(B),len(C))
		GL.glBindVertexArray(0)
	def set_ground_soup(self,tris):
		if tris is _A or not len(tris):self._ground_soup=_A;self._ground_pisable=_A;self._ground_todo=_A;self._ground_top=_B
		else:arr=np.asarray(tris,dtype=np.float64).reshape(-1,3,3);self._ground_soup=arr[:,0],arr[:,1],arr[:,2];n=np.cross(arr[:,1]-arr[:,0],arr[:,2]-arr[:,0]);A=np.linalg.norm(n,axis=1);A[A<1e-09]=1e-09;self._ground_pisable=np.abs(n[:,2])/A>=COS_PISABLE;self._ground_todo=np.ones(len(arr),dtype=bool);self._ground_top=float(arr[:,:,2].max())
		if self.spawns:self._apoyar_spawns();self.update()
	def suelo_en(self,x,y,z_ref):
		C=z_ref;D=getattr(self,'_ground_soup',_A)
		if D is _A:return
		F=self._ground_top+SPAWN_ALCANCE;origen=np.array([x,y,F],dtype=np.float64);G=np.array([_B,_B,-_C],dtype=np.float64)
		for mask in(self._ground_pisable,self._ground_todo):
			if mask is _A or not mask.any():continue
			A=picking.intersect(_A,D,mask,origen,G)
			if A is not _A:return float(A[2][2])
		B=_A
		for E in(-_C,_C):
			origen=np.array([x,y,C-E*SPAWN_ALCANCE],dtype=np.float64);A=picking.intersect(_A,D,self._ground_todo,origen,np.array([_B,_B,E],dtype=np.float64))
			if A is _A:continue
			z=float(A[2][2])
			if B is _A or abs(z-C)<abs(B-C):B=z
		return B
	def _apoyar_spawns(self):
		for A in self.spawns:x,y=A[_F][0],A[_F][1];z=self.suelo_en(x,y,A[_a]);A[_F]=x,y,A[_a]if z is _A else z
	def set_spawns(self,lista):
		if self._sp_mode is not _A:self.end_spawn_edit(_D)
		self.spawns=[]
		for x in lista:A=dict(x);A[_a]=float(A[_F][2]);A['mz0']=float(A[_O][2]);self.spawns.append(A)
		self._apoyar_spawns();self.spawn_sels={k for k in self.spawn_sels if k<len(self.spawns)};self.update()
	def _radio_juego(self):
		r=float(getattr(self.scene,_v,_B)or _B)
		if r<=_C:return
		return max(_C,r-RADIO_MARGEN)
	def _recorte(self,delta):
		radio=self._radio_juego()
		if radio is _A:return delta
		A,K=self._ancla();t=_C
		for k in self.spawn_sels:
			B,L=self._sp_base[k];F=B[0]+delta[0]-A[0];G=B[1]+delta[1]-A[1];H=math.hypot(F,G)
			if H<=radio:continue
			C=B[0]-A[0];D=B[1]-A[1];a=delta[0]*delta[0]+delta[1]*delta[1]
			if a<1e-09:continue
			b=2.*(C*delta[0]+D*delta[1]);I=C*C+D*D-radio*radio;E=b*b-4.*a*I
			if E<_B:t=_B;continue
			J=(-b+math.sqrt(E))/(2.*a);t=min(t,max(_B,J))
		return delta[0]*t,delta[1]*t
	def clear_spawn_selection(self):
		if self._sp_mode is not _A:self.end_spawn_edit(_D)
		if self.spawn_sels:self.spawn_sels.clear();self.update()
	def _sp_lineas(self,punto,mira):
		J=punto;A,B,K=J;r=SPAWN_RADIO;Q=max(_C,SPAWN_ALTO-2.*r);G,H=K+r,K+r+Q;C=[];L=24
		for z in(G,H):
			for i in range(L):N=2*math.pi*i/L;O=2*math.pi*(i+1)/L;C.append((A+math.cos(N)*r,B+math.sin(N)*r,z));C.append((A+math.cos(O)*r,B+math.sin(O)*r,z))
		M=8
		for R in range(4):
			a=math.pi*.5*R;E,F=math.cos(a),math.sin(a);C+=[(A+E*r,B+F*r,G),(A+E*r,B+F*r,H)]
			for i in range(M):t0=math.pi*.5*i/M;t1=math.pi*.5*(i+1)/M;C+=[(A+E*r*math.cos(t0),B+F*r*math.cos(t0),H+r*math.sin(t0)),(A+E*r*math.cos(t1),B+F*r*math.cos(t1),H+r*math.sin(t1))];C+=[(A+E*r*math.cos(t0),B+F*r*math.cos(t0),G-r*math.sin(t0)),(A+E*r*math.cos(t1),B+F*r*math.cos(t1),G-r*math.sin(t1))]
		self._sp_cuerpo=len(C);dx,D=mira[0]-J[0],mira[1]-J[1];n=math.hypot(dx,D)
		if n>1e-06:
			dx,D=dx/n,D/n;S,T=-D,dx;P=r*3.;z=K+.6;U=A+dx*r*.2,B+D*r*.2,z;I=A+dx*P,B+D*P,z;C+=[U,I]
			for lado in(_C,-_C):C+=[I,(I[0]-dx*r*_C+S*lado*r*.7,I[1]-D*r*_C+T*lado*r*.7,z)]
		return C
	def _draw_spawns(self,mvp):
		if not self.show_spawns or not self.spawns:return
		for(k,B)in enumerate(self.spawns[:SPAWN_VISIBLES]):
			C=self._sp_lineas(B[_F],B[_O]);A=np.asarray(C,dtype=np.float32)
			if not self._sp_vbo:self._sp_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(self._sp_vao);self._sp_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._sp_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,49152,_A,GL.GL_DYNAMIC_DRAW);GL.glEnableVertexAttribArray(0);GL.glVertexAttribPointer(0,3,GL.GL_FLOAT,GL.GL_FALSE,12,GL.ctypes.c_void_p(0))
			else:GL.glBindVertexArray(self._sp_vao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._sp_vbo)
			GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,A.nbytes,A);GL.glUseProgram(self.lprog);GL.glUniformMatrix4fv(self._lu[_G],1,GL.GL_FALSE,mvp)
			if k in self.spawn_sels:color=_C,.63,_B,_C
			elif k<2:color=.35,.75,_C,.95
			else:color=_C,.45,.45,.95
			GL.glUniform4f(self._lu[_N],*color);GL.glDrawArrays(GL.GL_LINES,0,self._sp_cuerpo);GL.glUniform4f(self._lu[_N],.45,.85,_C,_C);GL.glDrawArrays(GL.GL_LINES,self._sp_cuerpo,len(A)-self._sp_cuerpo)
		GL.glBindVertexArray(0)
	def spawn_at(self,x,y):
		if not self.show_spawns or not self.spawns:return-1
		B,dist=-1,34.
		for(k,D)in enumerate(self.spawns[:SPAWN_VISIBLES]):
			E=np.asarray(D[_F],dtype=np.float64)+np.array([_B,_B,SPAWN_ALTO*.5]);A=self._project(E)
			if A is _A:continue
			C=float(np.hypot(A[0]-x,A[1]-y))
			if C<dist:B,dist=k,C
		return B
	def _suelo(self,x,y,z):
		origen,A=picking.ray_from_screen(self.mvp(),x,y,self.width(),self.height());origen=np.asarray(origen,dtype=np.float64);A=np.asarray(A,dtype=np.float64)
		if abs(A[2])<1e-08:return
		t=(z-origen[2])/A[2]
		if t<=0:return
		return origen+A*t
	def start_spawn_edit(self,modo):
		A=modo
		if not self.spawn_sels or self._sp_mode is not _A:return _D
		if A==_T and len(self.spawn_sels)>1:self._announce(_tr('Girar solo con una cápsula'));return _D
		self._sp_ref=min(self.spawn_sels)if self._sp_ref not in self.spawn_sels else self._sp_ref;pos=self.mapFromGlobal(QCursor.pos())
		if not self.rect().contains(pos):pos=self._last
		base=self.spawns[self._sp_ref][_F];B=self._suelo(pos.x(),pos.y(),base[2]);self._sp_ancla=(float(B[0]),float(B[1]))if B is not _A else(float(base[0]),float(base[1]));self._sp_mode=A;self._sp_base={k:(tuple(self.spawns[k][_F]),tuple(self.spawns[k][_O]))for k in self.spawn_sels};self._announce(_tr('Mover punto')if A==_L else _tr('Girar punto'));return _E
	def _spawn_drag(self,x,y):
		if self._sp_mode is _A:return
		A,C=self._sp_base[self._sp_ref];p=self._suelo(x,y,A[2])
		if p is _A:return
		if self._sp_mode==_L:
			dx,E=self._recorte((p[0]-self._sp_ancla[0],p[1]-self._sp_ancla[1]))
			for k in self.spawn_sels:F,D=self._sp_base[k];B=self.spawns[k];G,H=F[0]+dx,F[1]+E;z=self.suelo_en(G,H,B[_a]);B[_F]=G,H,B[_a]if z is _A else z;B[_O]=D[0]+dx,D[1]+E,D[2]
		else:I=math.atan2(p[1]-A[1],p[0]-A[0]);r=math.hypot(C[0]-A[0],C[1]-A[1])or _C;self.spawns[self._sp_ref][_O]=A[0]+math.cos(I)*r,A[1]+math.sin(I)*r,C[2]
		self.update()
	def end_spawn_edit(self,aplicar):
		if self._sp_mode is _A:return
		if aplicar:
			B=[]
			for k in sorted(self.spawn_sels):A=self.spawns[k];B.append((A['indice'],(A[_F][0],A[_F][1],A[_a]),(A[_O][0],A[_O][1],A['mz0'])))
		else:
			for(k,(C,D))in self._sp_base.items():self.spawns[k][_F],self.spawns[k][_O]=C,D
			B=_A
		self._sp_mode=_A;self._sp_base=_A;self.update()
		if B:self.spawn_edited.emit(B)
	def _ancla(self):
		A=self.scene;r=float(getattr(A,_v,_B)or _B);B=getattr(A,'focus_center',_A)
		if r>_C and B is not _A:return np.asarray(B,dtype=np.float64),r
		return np.asarray(A.center,dtype=np.float64),float(A.radius)*.3
	def set_normal_mode(self,on):
		on=bool(on)
		if on==self.normal_mode:return
		self.normal_mode=on
		if on:self.build_normales()
		else:self._nm_datos=self._nm_nrm=self._nm_cen=_A;self._nm_ojo=_A
		self.update()
	def build_normales(self):
		A=self.scene;self._nm_ojo=_A
		if A is _A or A.indices is _A:self._nm_datos=_A;return
		trozos=[A.indices[B.start:B.start+B.count]for B in self.visible_draws()if B.part.group!=GRUPO_CIELO]
		if not trozos:self._nm_datos=_A;return
		C=np.concatenate(trozos).reshape(-1,3);p=A.vertices[:,0:3][C].astype(np.float64);n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);D=np.linalg.norm(n,axis=1);E=D>1e-09;n[E]/=D[E,_A];self._nm_nrm=n;self._nm_cen=p.mean(axis=1);B=np.zeros((len(C)*3,9),dtype=np.float32);B[:,0:3]=p.reshape(-1,3).astype(np.float32);B[:,8]=_C;self._nm_datos=B
	def _draw_normales(self,mvp):
		if not self.normal_mode or self._nm_datos is _A:return
		B=np.asarray(self.eye(),dtype=np.float64)
		if self._nm_ojo is _A or float(np.linalg.norm(B-self._nm_ojo))>1e-06:self._nm_ojo=B;C=B[_A,:]-self._nm_cen;D=np.einsum('ij,ij->i',self._nm_nrm,C)>_B;col=np.where(D[:,_A],np.asarray(NM_AZUL),np.asarray(NM_ROJO));self._nm_datos[:,5:8]=np.repeat(col,3,axis=0).astype(np.float32);self._nm_sube=_E
		A=self._nm_datos
		if not self._nm_vbo or self._nm_cap<A.nbytes:
			if self._nm_vbo:GL.glDeleteBuffers(1,[self._nm_vbo]);GL.glDeleteVertexArrays(1,[self._nm_vao])
			self._nm_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(self._nm_vao);self._nm_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._nm_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,A.nbytes,_A,GL.GL_DYNAMIC_DRAW);self._nm_cap=A.nbytes
			for(loc,E,F)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(loc);GL.glVertexAttribPointer(loc,E,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(F))
			self._nm_sube=_E
		else:GL.glBindVertexArray(self._nm_vao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._nm_vbo)
		if getattr(self,'_nm_sube',_E):GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,A.nbytes,A);self._nm_sube=_D
		GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(self._u[_M],0);GL.glUniform1i(self._u[_J],1);GL.glUniform1i(self._u[_P],0);GL.glUniform1f(self._u[_U],_C);GL.glUniform4f(self._u[_H],_C,_C,_C,_C);GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glUniform2f(self._u[_K],_B,_B);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindTexture(GL.GL_TEXTURE_2D,self._white);GL.glDisable(GL.GL_CULL_FACE);GL.glDrawArrays(GL.GL_TRIANGLES,0,len(A));GL.glBindVertexArray(0)
	def tri_at(self,x,y):
		A=self.scene
		if A is _A or A.indices is _A:return-1
		if self._soup is _A:self._soup=picking.triangle_soup(A)
		B=picking.ray_from_screen(self.mvp(),x,y,self.width(),self.height())
		if B is _A:return-1
		C=picking.intersect(A,self._soup,picking.visible_mask(A,self.visible_draws()),B[0],B[1]);return-1 if C is _A else int(C[0])
	def set_light_mode(self,on):
		on=bool(on)
		if self._lz_mode is not _A:self.end_luz_edit(_D)
		self.light_mode=on
		if not on:self.light_lit=_D;self.luz_sels.clear();self._lz_ref=-1
		self.update()
	def set_luces(self,lista):
		A=lista
		if self._lz_mode is not _A:self.end_luz_edit(_D)
		self.luces=A;self.luz_sels={k for k in self.luz_sels if k<len(A)}
		if self._lz_ref not in self.luz_sels:self._lz_ref=min(self.luz_sels)if self.luz_sels else-1
		self.update()
	def set_luz_seleccion(self,filas):
		if self._lz_mode is not _A:self.end_luz_edit(_D)
		self.luz_sels={k for k in filas if 0<=k<len(self.luces)};self._lz_ref=min(self.luz_sels)if self.luz_sels else-1;self.update()
	def clear_luz_selection(self):
		if self._lz_mode is not _A:self.end_luz_edit(_D)
		if self.luz_sels:self.luz_sels.clear();self._lz_ref=-1;self.update()
	def luz_at(self,x,y):
		if not self.light_mode or not self.luces:return-1
		B,dist=-1,34.
		for(k,D)in enumerate(self.luces):
			A=self._project(np.asarray(D[_F],dtype=np.float64))
			if A is _A:continue
			C=float(np.hypot(A[0]-x,A[1]-y))
			if C<dist:B,dist=k,C
		return B
	def start_luz_edit(self,modo):
		A=modo
		if not self.luz_sels or self._lz_mode is not _A:return _D
		if A==_T:
			if len(self.luz_sels)>1:self._announce(_tr('Apuntar solo con una luz'));return _D
			if self.luces[min(self.luz_sels)][_e]=='punto':self._announce(_tr('La luz de punto no tiene dirección'));return _D
		self._lz_ref=min(self.luz_sels)if self._lz_ref not in self.luz_sels else self._lz_ref;self._lz_mode=A;self._lz_eje=_A;self._lz_scr0=self._last.x(),self._last.y();self._lz_base={k:(tuple(self.luces[k][_F]),tuple(self.luces[k][_O]))for k in self.luz_sels};ref=self.luces[self._lz_ref];self._lz_ancla=self._suelo(self._last.x(),self._last.y(),ref[_F][2]);C=np.asarray(ref[_O],dtype=np.float64)-np.asarray(ref[_F],dtype=np.float64);B=float(np.linalg.norm(C));self._lz_dir0=C/B if B>1e-06 else np.array([_B,_B,-_C]),max(B,_C);self._announce(_tr('Mover luz · X, Y o Z para fijar el eje')if A==_L else'Apuntar luz');return _E
	def set_luz_eje(self,eje):
		A=eje
		if self._lz_mode!=_L:return
		self._lz_eje=_A if self._lz_eje==A else A;self._lz_scr0=self._last.x(),self._last.y();ref=self.luces[self._lz_ref];self._lz_ancla=self._suelo(self._last.x(),self._last.y(),ref[_F][2])
		for(k,(B,C))in self._lz_base.items():self.luces[k][_F]=list(B);self.luces[k][_O]=list(C)
		D={'x':'Solo eje X','y':'Solo eje Y','z':'Subir y bajar'};self._announce(_tr(D[A])if self._lz_eje else _tr('Mover en el plano'));self.luz_dragging.emit();self.update()
	def toggle_luz_eje(self):self.set_luz_eje('z')
	def _luz_drag(self,x,y):
		if self._lz_mode is _A:return
		E,O=self._lz_base[self._lz_ref]
		if self._lz_mode==_T:D,K=self._lz_dir0;k=math.radians(.3);giro=(x-self._lz_scr0[0])*k;G=(self._lz_scr0[1]-y)*k;lado=np.cross(D,np.array([_B,_B,_C]));n=float(np.linalg.norm(lado));lado=lado/n if n>1e-06 else np.array([_C,_B,_B]);H,L=math.cos(G),math.sin(G);A=D*H+np.cross(lado,D)*L+lado*float(lado@D)*(_C-H);I,sz=math.cos(giro),math.sin(giro);A=np.array([A[0]*I-A[1]*sz,A[0]*sz+A[1]*I,A[2]]);A/=max(float(np.linalg.norm(A)),1e-09);self.luces[self._lz_ref][_O]=list(np.asarray(E,dtype=np.float64)+A*K);self.luz_dragging.emit();self.update();return
		if self._lz_eje=='z':
			M=self.eye();dist=float(np.linalg.norm(np.asarray(E)-M));N=2.*dist*math.tan(math.radians(FOV)*.5)/max(1,self.height());J=(self._lz_scr0[1]-y)*N
			for k in self.luz_sels:B,C=self._lz_base[k];self.luces[k][_F]=[B[0],B[1],B[2]+J];self.luces[k][_O]=[C[0],C[1],C[2]+J]
			self.luz_dragging.emit();self.update();return
		p=self._suelo(x,y,E[2])
		if p is _A or self._lz_ancla is _A:return
		dx=float(p[0]-self._lz_ancla[0]);F=float(p[1]-self._lz_ancla[1])
		if self._lz_eje=='x':F=_B
		elif self._lz_eje=='y':dx=_B
		for k in self.luz_sels:B,C=self._lz_base[k];self.luces[k][_F]=[B[0]+dx,B[1]+F,B[2]];self.luces[k][_O]=[C[0]+dx,C[1]+F,C[2]]
		self.luz_dragging.emit();self.update()
	def end_luz_edit(self,aplicar):
		if self._lz_mode is _A:return
		if not aplicar:
			for(k,(A,B))in self._lz_base.items():self.luces[k][_F]=list(A);self.luces[k][_O]=list(B)
		self._lz_mode=_A;self._lz_base=_A;self._lz_eje=_A;self.update()
		if aplicar:self.luz_edited.emit()
	def _lz_dir(self,luz):
		A=np.asarray(luz[_O],dtype=np.float64)-np.asarray(luz[_F],dtype=np.float64);n=float(np.linalg.norm(A))
		if n<1e-06:return np.array([_B,_B,-_C])
		return A/n
	@staticmethod
	def _lz_base_dir(d):B=np.array([_B,_B,_C])if abs(d[2])<.95 else np.array([_C,_B,_B]);A=np.cross(B,d);A/=max(np.linalg.norm(A),1e-09);return A,np.cross(d,A)
	@staticmethod
	def _lz_circulo(centro,u,v,r,pasos=24):
		C=centro;A=pasos;B=[]
		for i in range(A):D=2*math.pi*i/A;E=2*math.pi*(i+1)/A;B.append(tuple(C+u*(math.cos(D)*r)+v*(math.sin(D)*r)));B.append(tuple(C+u*(math.cos(E)*r)+v*(math.sin(E)*r)))
		return B
	def _lz_lineas(self,luz,g):
		Q='sol';K='foco';E=luz;A=np.asarray(E[_F],dtype=np.float64);F=E[_e];I=np.array([_C,_B,_B]);J=np.array([_B,_C,_B]);L=np.array([_B,_B,_C]);B=[]
		if F=='punto':
			B+=self._lz_circulo(A,I,J,g);B+=self._lz_circulo(A,I,L,g);B+=self._lz_circulo(A,J,L,g)
			for i in range(8):a=2*math.pi*i/8;D=I*math.cos(a)+J*math.sin(a);B+=[tuple(A+D*g*1.2),tuple(A+D*g*1.7)]
			return B
		D=self._lz_dir(E);C,v=self._lz_base_dir(D)
		if F==Q:
			B+=self._lz_circulo(A,C,v,g*.7)
			for i in range(8):a=2*math.pi*i/8;r=C*math.cos(a)+v*math.sin(a);B+=[tuple(A+r*g*.9),tuple(A+r*g*1.3)]
			M=g*.9
			for k in range(6):B+=[tuple(A+D*M*(1+2*k)*.5),tuple(A+D*M*(2+2*k)*.5)]
		elif F==K:
			N=g*3.2;r=N*math.tan(math.radians(max(5.,min(12e1,float(E['angulo'])))*.5));base=A+D*N;B+=self._lz_circulo(base,C,v,r)
			for i in range(4):a=2*math.pi*i/4;B+=[tuple(A),tuple(base+C*(math.cos(a)*r)+v*(math.sin(a)*r))]
			B+=self._lz_circulo(A,C,v,g*.25,12)
		else:
			G,H=float(E['ancho'])*.5,float(E['alto'])*.5;O=[A+C*G+v*H,A-C*G+v*H,A-C*G-v*H,A+C*G-v*H]
			for i in range(4):B+=[tuple(O[i]),tuple(O[(i+1)%4])]
			B+=[tuple(A),tuple(A+D*g*1.6)]
		P=A+D*g*(3.2 if F==K else 5.4 if F==Q else 1.6)
		if F!=K:
			for lado in(C,-C,v,-v):B+=[tuple(P),tuple(P-D*g*.5+lado*g*.25)]
		return B
	def _draw_luces(self,mvp):
		if not self.light_mode or not self.luces:return
		for(k,A)in enumerate(self.luces):
			g=float(self._tam_pantalla(A[_F],LUZ_PANTALLA))*.5;C=self._lz_lineas(A,max(g,.001))
			if not C:continue
			B=np.asarray(C,dtype=np.float32)
			if not self._lz_vbo:self._lz_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(self._lz_vao);self._lz_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._lz_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,98304,_A,GL.GL_DYNAMIC_DRAW);GL.glEnableVertexAttribArray(0);GL.glVertexAttribPointer(0,3,GL.GL_FLOAT,GL.GL_FALSE,12,GL.ctypes.c_void_p(0))
			else:GL.glBindVertexArray(self._lz_vao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._lz_vbo)
			GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,B.nbytes,B);GL.glUseProgram(self.lprog);GL.glUniformMatrix4fv(self._lu[_G],1,GL.GL_FALSE,mvp)
			if k in self.luz_sels:color=_C,.63,_B,_C
			else:col=A[_l];m=max(_C,float(max(col)));color=.25+.75*col[0]/m,.25+.75*col[1]/m,.25+.75*col[2]/m,_C if A.get('activa',_E)else .35
			GL.glUniform4f(self._lu[_N],*color);GL.glDrawArrays(GL.GL_LINES,0,len(B))
		GL.glBindVertexArray(0)
	def _draw_luz_labels(self):
		if not self.light_mode or not self.luces:return
		GL.glBindVertexArray(0);GL.glUseProgram(0);A=QPainter(self);A.setRenderHint(QPainter.Antialiasing);C=QFont(self.font());C.setPointSize(10);C.setBold(_E);A.setFont(C);G=A.fontMetrics()
		for(k,D)in enumerate(self.luces):
			base=np.asarray(D[_F],dtype=np.float64);g=float(self._tam_pantalla(D[_F],LUZ_PANTALLA))*.5;H=base+np.array([_B,_B,g*2.4]);B=self._project(H)
			if B is _A:continue
			if not(0<=B[0]<=self.width()and 0<=B[1]<=self.height()):continue
			F=D[_w];ancho=G.horizontalAdvance(F);E=QPainterPath();E.addText(B[0]-ancho*.5,B[1],C,F);A.setPen(QPen(QColor(0,0,0),3.));A.setBrush(Qt.NoBrush);A.drawPath(E);A.setPen(Qt.NoPen);A.setBrush(QColor(255,200,90)if k in self.luz_sels else QColor(240,240,240));A.drawPath(E)
		A.end()
	def _fx_draw(self,mvp,datos,tex,alfa,aditivo=_D,desliz=_B):
		A=datos;B,C=self._fx_buffer();GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(self._u[_M],1 if tex else 0);GL.glUniform1i(self._u[_J],1);GL.glUniform1i(self._u[_P],1);GL.glUniform1f(self._u[_U],_C);GL.glUniform4f(self._u[_H],_C,_C,_C,alfa);GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glUniform2f(self._u[_K],_B,desliz);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindTexture(GL.GL_TEXTURE_2D,tex or self._white);GL.glBindVertexArray(B);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,C);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,A.nbytes,A);GL.glEnable(GL.GL_BLEND)
		if aditivo:GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE)
		else:GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA)
		GL.glDepthMask(GL.GL_FALSE);GL.glDisable(GL.GL_CULL_FACE);GL.glDrawArrays(GL.GL_TRIANGLES,0,len(A)*6);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA)
		if self.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND);GL.glBindVertexArray(0)
	@staticmethod
	def _quads(centros,ejes_r,ejes_u,colores):
		B=centros;n=len(B);C=(-1,-1,_B,_C),(1,-1,_C,_C),(1,1,_C,_B),(-1,-1,_B,_C),(1,1,_C,_B),(-1,1,_B,_B);A=np.zeros((n,6,9),dtype=np.float32)
		for(k,(D,E,F,G))in enumerate(C):A[:,k,0:3]=B+ejes_r*D+ejes_u*E;A[:,k,3]=F;A[:,k,4]=G
		A[:,:,5:9]=colores[:,_A,:];return A
	def _fx_mode(self):
		info=self._part_info
		if not info or not info.get(_c)or not(self.show_particles or self.force_particles):return
		if info.get(_d):return _d
		if info.get(_f):return _f
	def _draw_rays(self,mvp):
		if self._fx_mode()!=_d or self.scene is _A:return
		if self._part_dirty:self._part_setup()
		D,E=self._ancla();radio=E*RAYO_RADIO;U=D[2]*RAYO_ALTURA if D[2]>_C else E*.35;F=self._part_img;V=F.width/F.height if F else .5;B,G,L=[],[],[]
		for H in range(RAYO_RANURAS):
			r=random.Random(H*7919);M=r.uniform(1.6,4.2);N=self.anim_time+H*1.3;O=int(N/M);P=N-O*M
			if P>RAYO_VIDA:continue
			C=random.Random(H*104729+O);W=C.uniform(_B,2.*np.pi);X=_C-P/RAYO_VIDA;Q=C.randint(1,3)
			for k in range(Q):Y=k-(Q-1)*.5;a=W+Y*C.uniform(.3,.55)+C.uniform(-.04,.04);Z=U+C.uniform(.05,.25)*E*(1 if k%2 else-1)*C.random();B.append([D[0]+np.cos(a)*radio,D[1]+np.sin(a)*radio,Z]);G.append(a);L.append((_C,_C,_C,X,_C if C.random()<.85 else V))
		if not B:return
		B=np.asarray(B,dtype=np.float64);R=self._tam_pantalla(B,RAYO_PANTALLA);S=np.asarray(L,dtype=np.float64);ancho=R*S[:,4];I=np.argsort(np.asarray(G));A=np.asarray(G,dtype=np.float64)
		for i in range(1,len(I)):
			J,K=I[i-1],I[i];T=(ancho[J]+ancho[K])*.55/radio;delta=A[K]-A[J]
			if 0<=delta<T:A[K]=A[J]+T
		B[:,0]=D[0]+np.cos(A)*radio;B[:,1]=D[1]+np.sin(A)*radio;b=np.stack([-np.sin(A)*ancho*.5,np.cos(A)*ancho*.5,np.zeros(len(A))],axis=1);c=np.stack([np.zeros(len(A)),np.zeros(len(A)),R*.5],axis=1);d=self._quads(B,b,c,np.asarray(S[:,:4],dtype=np.float32));self._fx_draw(mvp,d,self._part_tex,_C,aditivo=_E)
	def set_splash_textures(self,imagenes):self._splash_imgs=list(imagenes or[]);self._salp_dirty=_E;self.update()
	def _salp_setup(self):
		for t in self._splash_texs:
			if t:GL.glDeleteTextures(1,[t])
		self._splash_texs=[self._subir_tex(im)for im in self._splash_imgs if im is not _A];self._salp_dirty=_D
	def _agua_fx(self):
		if not self.force_particles or self.scene is _A:return
		if self.splash_info and self.splash_info.get(_c):return self.splash_info
		if self._fx_mode()==_f:return self._part_info
	def _draw_water(self,mvp):
		info=self._agua_fx()
		if info is _A:return
		A,C=self._ancla();radio=self._radio_agua();z=float(info.get(_W,_B));B=self._quads(np.array([[A[0],A[1],z]]),np.array([[radio,_B,_B]]),np.array([[_B,radio,_B]]),np.array([[.5,.85,_C,_C]],dtype=np.float32));self._fx_draw(mvp,B,0,.13);self._draw_malla_agua(mvp,A,radio,z)
	def _draw_malla_agua(self,mvp,centro,radio,z):
		A=centro;E=radio/9e3;col=np.array([[.62,.62,.62,_C]],dtype=np.float32)
		for G in(0,1):
			B,C,D=[],[],[]
			for i in range(MALLA_AGUA+1):
				F=-radio+2.*radio*i/MALLA_AGUA
				if G:B.append([A[0],A[1]+F,z]);C.append([radio,_B,_B]);D.append([_B,E,_B])
				else:B.append([A[0]+F,A[1],z]);C.append([E,_B,_B]);D.append([_B,radio,_B])
			H=self._quads(np.asarray(B),np.asarray(C),np.asarray(D),np.tile(col,(len(B),1)));self._fx_draw(mvp,H,0,.3)
	def set_geiser(self,emisores,imagenes=_A):
		A=imagenes;self._geiser=list(emisores or[])
		if A is not _A:self._geiser_imgs=list(A);self._gei_dirty=_E
		self.update()
	def set_geiser_selection(self,indices):self._gei_sel={int(i)for i in indices or[]};self.update()
	def geiser_at(self,x,y):
		if not self._geiser or not self.show_geiser:return-1
		A=picking.ray_from_screen(self.mvp(),x,y,self.width(),self.height())
		if A is _A:return-1
		D,B=(np.asarray(v,dtype=np.float64)for v in A);C,dist=-1,_A
		for(i,g)in enumerate(self._geiser):
			base=np.asarray(g[_F],dtype=np.float64);E,ancho=self._gei_medida(g)
			for k in range(6):
				p=base+np.array([_B,_B,E*k/5.]);w=p-D;t=float(np.dot(w,B))
				if t<=0:continue
				sep=float(np.linalg.norm(w-B*t))
				if sep<=ancho and(dist is _A or t<dist):C,dist=i,t
		return C
	def _gei_medida(self,g):
		if g.get(_e,0)==0:return float(g[_W]),float(g['radio'])*2.2
		A=float(g[_W])*GEISER_BRUMA;return A*.8,A*.5
	def _gei_setup(self):
		for t in self._geiser_texs:
			if t:GL.glDeleteTextures(1,[t])
		self._geiser_texs=[self._subir_tex(im)for im in self._geiser_imgs if im is not _A];self._gei_dirty=_D
	def _draw_geiser(self,mvp):
		P='llama';O='humo';E=mvp
		if not self._geiser or not self.show_geiser:return
		if self._gei_dirty:self._gei_setup()
		if len(self._geiser_texs)<3:return
		t=self.anim_time if self.anim_preview else _B;Q,right,H=self.basis();right=np.asarray(right,dtype=np.float64);H=np.asarray(H,dtype=np.float64);F=np.array([_B,_B,_C]);I=[(i,g)for(i,g)in enumerate(self._geiser)if g.get(_e,0)==0];L=[(i,g)for(i,g)in enumerate(self._geiser)if g.get(_e,0)!=0]
		def color(g):return list(g.get(_l,(_C,_C,_C,_C)))
		if I:
			M=float(I[0][1]['velocidad'])*GEISER_RITMO*t
			for N in(O,P):
				A,B,C,D=[],[],[],[]
				for(i,g)in I:
					pos=np.asarray(g[_F],dtype=np.float64);J=float(g[_W]);ancho=float(g['radio'])
					if N==O:ancho*=2.4;J*=GEISER_HUMO
					A.append(pos+F*J*.5);B.append(right*ancho);C.append(F*J*.5);D.append(color(g))
				G=self._quads(np.asarray(A),np.asarray(B),np.asarray(C),np.asarray(D,dtype=np.float32))
				if N==P:self._fx_draw(E,G,self._geiser_texs[1],PART_ALFA,_E,M)
				else:self._fx_draw(E,G,self._geiser_texs[2],_C,_D,M*.25)
		if L:
			A,B,C,D=[],[],[],[]
			for(i,g)in L:K=float(g[_W])*GEISER_BRUMA;A.append(np.asarray(g[_F],dtype=np.float64)+F*K*.4);B.append(right*K*.5);C.append(H*K*.5);D.append(color(g))
			G=self._quads(np.asarray(A),np.asarray(B),np.asarray(C),np.asarray(D,dtype=np.float32));self._fx_draw(E,G,self._geiser_texs[2],.9)
		self._draw_geiser_marco(E,right,F)
	def _draw_geiser_marco(self,mvp,right,arriba):
		A=arriba;B=[g for(i,g)in enumerate(self._geiser)if i in self._gei_sel]
		if not B:return
		C,D,E,F=[],[],[],[]
		for g in B:G,ancho=self._gei_medida(g);C.append(np.asarray(g[_F],dtype=np.float64)+A*G*.5);D.append(right*ancho);E.append(A*G*.5);F.append([.35,.9,_C,_C])
		H=self._quads(np.asarray(C),np.asarray(D),np.asarray(E),np.asarray(F,dtype=np.float32));GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE);GL.glDisable(GL.GL_DEPTH_TEST);self._fx_draw(mvp,H,0,_C);GL.glEnable(GL.GL_DEPTH_TEST);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL)
	def _draw_inmersion(self):
		info=self.inmersion
		if not info or not self.force_particles or self.scene is _A:return
		if float(self.eye()[2])>=float(info.get(_W,_B)):return
		col=info.get(_l)or(.4,.6,_C);A=np.eye(4,dtype=np.float32);B=np.array([[_B,_B,_B]]);C=np.array([[_C,_B,_B]]);D=np.array([[_B,_C,_B]]);GL.glDisable(GL.GL_DEPTH_TEST);E=self._quads(B,C,D,np.array([[col[0],col[1],col[2],INMERSION_ALFA]],dtype=np.float32));self._fx_draw(A,E,0,_C);GL.glEnable(GL.GL_DEPTH_TEST)
	def water_hit(self,x,y):
		if self._agua_fx()is _A or self.scene is _A:return
		origen,A=picking.ray_from_screen(self.mvp(),x,y,self.width(),self.height());origen=np.asarray(origen,dtype=np.float64);A=np.asarray(A,dtype=np.float64);z=float(self._agua_fx().get(_W,_B))
		if abs(A[2])<1e-08:return
		t=(z-origen[2])/A[2]
		if t<=0:return
		p=origen+A*t;B,C=self._ancla();radio=self._radio_agua()
		if(p[0]-B[0])**2+(p[1]-B[1])**2>radio*radio:return
		return p
	def _radio_agua(self):A,r=self._ancla();return max(r*AGUA_RADIO,float(self.scene.radius)*1.2)
	def _tam_gota(self):return max(.2,float(self.scene.radius)*.00073)
	def _salp_ranura(self,papel):
		n=len(self._splash_imgs)
		if n<=1:return 0
		return min(papel,n-1)
	def splash_burst(self,punto):
		if self._part_dirty:self._part_setup()
		A=self._tam_gota();r=random.Random(int(self.anim_time*997));base=np.asarray(punto,dtype=np.float64);C=np.zeros(3);self._splash.append((self.anim_time,base.copy(),C,A*.6,SALP_VIDA,self._salp_ranura(0),_E,A*SALP_ONDA*.8))
		for k in range(3):self._splash.append((self.anim_time+.35+.33*k,base.copy(),C,A*.5,SALP_VIDA*1.6,self._salp_ranura(2),_E,A*SALP_ONDA))
		for D in range(5):pos=base+np.array([r.uniform(-.3,.3)*A,r.uniform(-.3,.3)*A,_B]);B=np.array([r.uniform(-.2,.2)*A,r.uniform(-.2,.2)*A,A*SALP_SUBE*r.uniform(.5,.9)]);self._splash.append((self.anim_time,pos,B,A*SALP_BRUMA*r.uniform(.8,1.3),SALP_VIDA,self._salp_ranura(1),_D,_B))
		for k in range(18):a=2.*np.pi*k/18+r.uniform(-.15,.15);lado=A*SALP_LADO*r.uniform(.4,.9);pos=base+np.array([np.cos(a)*A*.3,np.sin(a)*A*.3,_B]);B=np.array([np.cos(a)*lado,np.sin(a)*lado,A*SALP_SUBE*r.uniform(.55,.9)]);self._splash.append((self.anim_time,pos,B,A*r.uniform(.6,1.1),SALP_VIDA,self._salp_ranura(3),_D,_B))
		for D in range(10):pos=base+np.array([r.uniform(-.2,.2)*A,r.uniform(-.2,.2)*A,_B]);B=np.array([r.uniform(-.3,.3)*A,r.uniform(-.3,.3)*A,A*SALP_SUBE*r.uniform(1.1,1.6)]);self._splash.append((self.anim_time,pos,B,A*r.uniform(.4,.8),SALP_VIDA,self._salp_ranura(4),_D,_B))
		del self._splash[:-320];self.update()
	def splash_trail(self,punto,avance=_A):
		D=avance
		if self._part_dirty:self._part_setup()
		A=self._tam_gota();r=random.Random(int(self.anim_time*4093));base=np.asarray(punto,dtype=np.float64)
		if D is _A or np.linalg.norm(D[:2])<1e-06:B=np.array([_C,_B])
		else:B=np.asarray(D[:2],dtype=np.float64);B=B/np.linalg.norm(B)
		lado=np.array([-B[1],B[0]])
		for G in range(6):E=r.uniform(-_C,_C);pos=base+np.array([lado[0]*E*A*.9,lado[1]*E*A*.9,-A*SALP_HUNDE]);F=lado*E*A*ESTELA_ABRE;C=-B*A*ESTELA_ATRAS*r.uniform(1.6,2.6);H=np.array([F[0]+C[0],F[1]+C[1],A*ESTELA_SUBE*r.uniform(.5,_C)]);self._splash.append((self.anim_time,pos,H,A*r.uniform(.75,1.28),ESTELA_VIDA,self._salp_ranura(4),_D,_B))
		for G in range(2):pos=base+np.array([r.uniform(-.4,.4)*A,r.uniform(-.4,.4)*A,-A*SALP_HUNDE]);C=-B*A*ESTELA_ATRAS*r.uniform(.8,1.4);self._splash.append((self.anim_time,pos,np.array([C[0],C[1],A*ESTELA_SUBE]),A*SALP_BRUMA*.6,ESTELA_VIDA,self._salp_ranura(1),_D,_B))
		del self._splash[:-320];self.update()
	def _draw_splash(self,mvp):
		if not self._splash:return
		if self._salp_dirty:self._salp_setup()
		G=self.anim_time;E=[g for g in self._splash if _B<=G-g[0]<g[4]];self._splash=E
		if not E:return
		P=self._tam_gota()*SALP_GRAV;U,right,F=self.basis();right=np.asarray(right,dtype=np.float64);F=np.asarray(F,dtype=np.float64);H={}
		for(t0,p,v,I,J,C,D,Q)in E:
			A=G-t0;alfa=max(_B,_C-(A/J)**2)
			if D:pos=p.copy();K=I+Q*(A/J);L=np.array([K,_B,_B]),np.array([_B,K,_B])
			else:pos=p+v*A;pos[2]-=.5*P*A*A;L=_A
			H.setdefault((C,D),[]).append((pos,I,alfa,L))
		for((C,D),B)in sorted(H.items()):
			tex=self._splash_texs[C]if C<len(self._splash_texs)else self._part_tex;R=np.asarray([g[0]for g in B],dtype=np.float64);S=np.asarray([(_C,_C,_C,g[2])for g in B],dtype=np.float32)
			if D:M=np.asarray([g[3][0]for g in B],dtype=np.float64);N=np.asarray([g[3][1]for g in B],dtype=np.float64)
			else:O=np.asarray([g[1]for g in B],dtype=np.float64)[:,_A];M=right*O*.5;N=F*O*.5
			T=self._quads(R,M,N,S);self._fx_draw(mvp,T,tex,PART_ALFA*.65)
	def set_anim_tex(self,mapa,ciclos):self._anim_map=dict(mapa or{});self._anim_ciclos=list(ciclos or[]);self.update()
	def _tex_de(self,d):
		if self._rotas and d.part.anim:
			C=self._rotas.get(d.tex)
			if C is not _A:return C
		if not self.show_anim_tex or not self._anim_map:return d.tex
		A=self._anim_map.get((d.part.group,d.part.index))
		if A is _A or A>=len(self._anim_ciclos):return d.tex
		if self._anim_lejos(d):return d.tex
		B=self._anim_ciclos[A];refs=B['refs'];n=len(refs)
		if n<2:return d.tex
		D=int(self.anim_time/max(.01,float(B['value'])*ANIM_ESCALA))
		if int(B['kind'])&1:k=D%n
		else:
			E=2*n-2;k=D%E
			if k>=n:k=E-k
		return refs[k]
	def _anim_lejos(self,d):
		if self._anim_far is _A:return _D
		clave=d.part.group,d.part.index
		if clave not in self._cull_idx:return _D
		return bool(self._anim_far[self._cull_idx[clave]])
	def set_objetos(self,objetos):self._objetos=list(objetos or[]);self._obj_dirty=_E;self.update()
	def _objetos_setup(self):
		if self._obj_vbo:GL.glDeleteBuffers(1,[self._obj_vbo]);GL.glDeleteVertexArrays(1,[self._obj_vao]);self._obj_vao=self._obj_vbo=0
		for t in self._obj_texs:
			if t:GL.glDeleteTextures(1,[t])
		self._obj_texs,self._obj_runs=[],[];self._obj_dirty=_D;self._obj_frame=_A;B=[]
		for D in self._objetos:
			for A in D['capas']:B.append((D,A))
		self._obj_bloques=B
		if not B:return
		C=self._obj_vertices(self.obj_tiempo);self._obj_cache=C;self._obj_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(self._obj_vao);self._obj_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._obj_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,C.nbytes,C,GL.GL_STATIC_DRAW)
		for(loc,size,G)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(loc);GL.glVertexAttribPointer(loc,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(G))
		GL.glBindVertexArray(0);E=0
		for(H,A)in B:F=A.get(_m);self._obj_texs.append(self._subir_tex(F)if F is not _A else 0);self._obj_runs.append((E,len(A[_Q])));E+=len(A[_Q])
	def _obj_vertices(self,t):
		trozos=[];indices={id(A):i for(i,A)in enumerate(self._objetos)}
		for(A,B)in self._obj_bloques:
			if indices.get(id(A),-1)in self.obj_ocultos:trozos.append(B[_Q][:0]);continue
			C=B[_Q].copy()
			if A.get(_R):D=self._frame_objeto(t,indices.get(id(A),0),A.get(_x,1));E,F=epck3.pose(_A,D,A[_V],A[_R]);local=epck3.deformar(B,A[_R],E,F)
			else:local=C[:,0:3]
			giro=-math.radians(float(A.get(_S,_B)or _B))
			if giro:B,s=math.cos(giro),math.sin(giro);x,z=local[:,0].copy(),local[:,2].copy();local=local.copy();local[:,0]=x*B-z*s;local[:,2]=x*s+z*B
			C[:,0:3]=scene.conv_array(local)+np.asarray(A.get(_F,(_B,_B,_B)),dtype=np.float32);trozos.append(C)
		return np.concatenate(trozos).astype(np.float32)
	def set_objeto_mode(self,on):
		self.objeto_mode=bool(on)
		if not on:self.end_obj_edit(_D);self.obj_sels.clear()
		self.update()
	def set_objetos_ocultos(self,indices):
		A={int(i)for i in indices or[]}
		if A==self.obj_ocultos:return
		self.obj_ocultos=A;self._obj_frame=_A;self.update()
	def set_objetos_selection(self,indices):
		self.obj_sels={int(i)for i in indices or[]if 0<=int(i)<len(self._objetos)};self._ob_ref=min(self.obj_sels)if self.obj_sels else-1
		if self.pose_mode and not self.obj_sels:self.set_pose_mode(_D)
		self.update()
	def _obj_esfera(self,o):
		cache=getattr(self,_n,_A);trozos=[]
		if cache is not _A:
			for(k,(D,E))in enumerate(self._obj_bloques):
				if D is o and k<len(self._obj_runs):B,n=self._obj_runs[k];trozos.append(cache[B:B+n,0:3])
		if trozos:A=np.concatenate(trozos).astype(np.float64)
		else:A=scene.conv_array(np.concatenate([A[_Q][:,0:3]for A in o['capas']])).astype(np.float64);A+=np.asarray(o.get(_F,(_B,_B,_B)),dtype=np.float64)
		C=A.mean(axis=0);radio=float(np.linalg.norm(A-C,axis=1).max());return C,max(radio,8.)
	def objeto_at(self,x,y):
		cache=getattr(self,_n,_A)
		if not self._objetos or not self.show_objetos or cache is _A:return-1
		B=picking.ray_from_screen(self.mvp(),x,y,self.width(),self.height())
		if B is _A:return-1
		E,F=(np.asarray(v,dtype=np.float64)for v in B);indices={id(obj):i for(i,obj)in enumerate(self._objetos)};C,dist=-1,_A
		for(k,(obj,G))in enumerate(self._obj_bloques):
			if k>=len(self._obj_runs):break
			D,n=self._obj_runs[k];n-=n%3
			if n<3:continue
			p=cache[D:D+n,0:3].astype(np.float64).reshape(-1,3,3);A=picking.intersect(_A,(p[:,0],p[:,1],p[:,2]),np.ones(len(p),dtype=bool),E,F)
			if A is _A:continue
			if dist is _A or float(A[1])<dist:C,dist=indices.get(id(obj),-1),float(A[1])
		return C
	def start_obj_edit(self,modo):
		if not self.obj_sels or self._ob_mode is not _A:return _D
		if self._ob_ref not in self.obj_sels:self._ob_ref=min(self.obj_sels)
		pos=self.mapFromGlobal(QCursor.pos())
		if not self.rect().contains(pos):pos=self._last
		base=self._objetos[self._ob_ref][_F];A=self._suelo(pos.x(),pos.y(),float(base[2]));self._ob_ancla=(float(A[0]),float(A[1]))if A is not _A else(float(base[0]),float(base[1]));self._ob_pixel=pos;self._ob_mode=modo;self._ob_eje=_A;self.pose_mode=_D;self.hueso_sel=-1;self._ob_base={k:(tuple(float(v)for v in self._objetos[k][_F]),float(self._objetos[k].get(_S,_B)))for k in self.obj_sels};self._announce(_tr('Mover objeto')if modo==_L else _tr('Girar objeto'));return _E
	def set_obj_eje(self,eje):self._ob_eje=_A if self._ob_eje==eje else eje;A={0:_tr(_y),1:_tr(_z),2:_tr('solo Z')};self._announce(A.get(self._ob_eje,_tr('libre')))
	def _obj_drag(self,x,y):
		if self._ob_mode is _A:return
		A,K=self._ob_base[self._ob_ref];dx=(x-self._ob_pixel.x())/max(1,self.width());D=(self._ob_pixel.y()-y)/max(1,self.height())
		if self._ob_mode==_L:
			L,right,F=(np.asarray(v,dtype=np.float64)for v in self.basis());B=max(_C,self._escala_hasta(A))
			if self._ob_eje is _A:E=right*(dx*B)+F*(D*B)
			else:C=np.zeros(3);C[self._ob_eje]=_C;E=C*self._avance_pantalla(A,C,dx,D)*B
			for(k,(G,M))in self._ob_base.items():self._objetos[k][_F]=np.array(G,np.float64)+E
		else:
			p=self._suelo(x,y,A[2])
			if p is _A:return
			H=math.degrees(math.atan2(p[1]-A[1],p[0]-A[0]));I=math.degrees(math.atan2(self._ob_ancla[1]-A[1],self._ob_ancla[0]-A[0]))
			for(k,(N,J))in self._ob_base.items():self._objetos[k][_S]=J-(H-I)
		self._obj_frame=_A;self.update()
	def _avance_pantalla(self,punto,eje,dx,dy):
		A=punto;B,G=self._a_pantalla(A);C,H=self._a_pantalla(np.asarray(A,dtype=np.float64)+eje*max(_C,self.dist*.02))
		if B is _A or C is _A:return dy
		D=C-B;E=float(np.linalg.norm(D))
		if E<1e-06:return dy
		F=np.array([dx*self.width(),-dy*self.height()]);return float(np.dot(F,D/E))/max(1,self.height())
	def _escala_hasta(self,punto):A=np.asarray(self.eye(),dtype=np.float64);B=np.asarray(self.basis()[0],dtype=np.float64);C=abs(float(np.dot(np.asarray(punto,dtype=np.float64)-A,B)));return max(_C,2.*math.tan(math.radians(25.))*C)
	def _suelo_vertical(self,x,y,base):
		A=picking.ray_from_screen(self.mvp(),x,y,self.width(),self.height())
		if A is _A:return
		B,C=(np.asarray(v,dtype=np.float64)for v in A);D=np.asarray(self.basis()[0],dtype=np.float64);n=np.array([D[0],D[1],_B])
		if np.linalg.norm(n)<1e-06:return
		n/=np.linalg.norm(n);E=float(np.dot(C,n))
		if abs(E)<1e-08:return
		t=float(np.dot(np.asarray(base,dtype=np.float64)-B,n))/E;return float((B+C*t)[2])if t>0 else _A
	def end_obj_edit(self,aplicar):
		if self._ob_mode is _A:return
		A=_A
		if aplicar:A=[(self._objetos[k].get('registro',-1),tuple(float(v)for v in self._objetos[k][_F]),float(self._objetos[k].get(_S,_B)))for k in sorted(self.obj_sels)]
		else:
			for(k,(B,C))in self._ob_base.items():self._objetos[k][_F]=np.array(B,np.float32);self._objetos[k][_S]=C
		self._ob_mode=_A;self._ob_base=_A;self._obj_frame=_A;self.update()
		if A:self.objeto_edited.emit(A)
	def set_pose_mode(self,on):
		A=bool(on)and bool(self.obj_sels)
		if A==self.pose_mode:return
		self.pose_mode=A;self.hueso_sel=-1 if not A else 0
		if A:self.set_obj_play(_D)
		self.pose_mode_changed.emit(self.pose_mode)
		if A:self.hueso_selection.emit(self.hueso_sel)
		self.update()
	def set_hueso(self,indice):self.hueso_sel=int(indice);self.update()
	def _pose_actual(self):
		if self._ob_ref<0 or self._ob_ref>=len(self._objetos):return
		A=self._objetos[self._ob_ref]
		if not A.get(_R):return
		E=self.obj_frame_de(self._ob_ref);G,F=epck3.pose(_A,E,A[_V],A[_R]);base=np.asarray(A.get(_F,(_B,_B,_B)),dtype=np.float64);giro=-math.radians(float(A.get(_S,_B)or _B));B,C=math.cos(giro),math.sin(giro);D=[]
		for(i,H)in enumerate(A[_R]):p=np.asarray(F[i],dtype=np.float64);p=np.array([p[0]*B-p[2]*C,p[1],p[0]*C+p[2]*B]);D.append(scene.conv_array(p.reshape(1,3).astype(np.float32))[0]+base)
		return A,D
	def _huesos_segmentos(self):
		G=self._pose_actual()
		if G is _A:return
		D,A=G;H={}
		for(i,B)in enumerate(D[_R]):
			if B[_X]>=0:H.setdefault(B[_X],[]).append(i)
		C=[float(np.linalg.norm(np.asarray(A[i])-np.asarray(A[B[_X]])))for(i,B)in enumerate(D[_R])if B[_X]>=0];C=[x for x in C if x>.001];base=sum(C)/len(C)if C else 2e1;radio=max(_C,base*.22);E=np.array([_B,_B,_C]);I=[]
		for(i,B)in enumerate(D[_R]):
			a=np.asarray(A[i],dtype=np.float64);J=H.get(i,[])
			if J:b=np.asarray(A[J[0]],dtype=np.float64)
			elif B[_X]>=0:p=np.asarray(A[B[_X]],dtype=np.float64);K=a-p;F=float(np.linalg.norm(K));b=a+K/F*min(F,base)if F>.001 else a+E*base
			else:b=a+E*base
			if float(np.linalg.norm(b-a))<.001:b=a+E*base*.6
			I.append((a,b))
		return D,I,radio
	def _octaedro(self,a,b,grosor):
		A=b-a;C=float(np.linalg.norm(A))
		if C<1e-06:return
		A=A/C;ref=np.array([_B,_B,_C])if abs(A[2])<.9 else np.array([_C,_B,_B]);B=np.cross(A,ref);B/=np.linalg.norm(B);v=np.cross(A,B);r=min(grosor,C*.18);D=a+A*C*.15;E=[D+B*r,D+v*r,D-B*r,D-v*r];tris=[]
		for k in range(4):p,q=E[k],E[(k+1)%4];tris+=[(a,p,q),(b,q,p)]
		return tris
	def _caras(self,tris,color):
		n=len(tris);B=_C,.86,.72,.6;A=np.zeros((n,6,9),dtype=np.float32);base=np.asarray(color,dtype=np.float32)
		for(k,(p,q,r))in enumerate(tris):
			for(C,D)in enumerate((p,q,r,p,r,r)):A[k,C,0:3]=D
			A[k,:,5:8]=base[:3]*B[k%len(B)];A[k,:,8]=base[3]
		return A
	def start_hueso_edit(self,modo):
		if self.hueso_sel<0 or self._hs_mode is not _A:return
		A=self._huesos_segmentos()
		if A is _A:return
		self._hs_mode=modo;self._hs_eje=_A;self._hs_base=_B,_B,_B;self._hs_ancla=self.mapFromGlobal(QCursor.pos());self._hs_delta=np.zeros(3,dtype=np.float64);self._hs_ejes=self._ejes_objeto();self._hs_escala=max(_C,self._escala_pantalla());self._hs_punto=np.asarray(A[1][self.hueso_sel][0],dtype=np.float64)if 0<=self.hueso_sel<len(A[1])else _A;self._announce(_tr('Mover hueso')if modo==_L else _tr('Girar hueso'))
	def set_hueso_eje(self,eje):self._hs_eje=_A if self._hs_eje==eje else eje;A={0:_tr(_y),1:_tr(_z),2:_tr('solo Z')};self._announce(A.get(self._hs_eje,_tr('libre')))
	def _ejes_objeto(self):
		B=self._objetos[self._ob_ref]if 0<=self._ob_ref<len(self._objetos)else _A;E,right,F=(np.asarray(v,dtype=np.float64)for v in self.basis());giro=math.radians(float(B.get(_S,_B)or _B))if B else _B;C,D=math.cos(giro),math.sin(giro)
		def A(v):x,y,z=float(v[0]),-float(v[2]),float(v[1]);return np.array([x*C-z*D,y,x*D+z*C])
		return A(E),A(right),A(F)
	def _eje_visor_a_objeto(self,k):v=np.zeros(3);v[k]=_C;A=self._objetos[self._ob_ref]if 0<=self._ob_ref<len(self._objetos)else _A;giro=math.radians(float(A.get(_S,_B)or _B))if A else _B;B,C=math.cos(giro),math.sin(giro);x,y,z=float(v[0]),-float(v[2]),float(v[1]);return np.array([x*B-z*C,y,x*C+z*B])
	def _hueso_drag(self,x,y):
		if self._hs_mode is _A:return
		dx=(x-self._hs_ancla.x())/max(1,self.width());B=(self._hs_ancla.y()-y)/max(1,self.height());E,right,F=self._hs_ejes
		if self._hs_mode==_L:
			C=self._hs_escala
			if self._hs_eje is _A:D=right*(dx*C)+F*(B*C)
			else:A=self._eje_visor_a_objeto(self._hs_eje);D=A*self._avance_en_eje(A,dx,B)*C
			self._hs_delta=D
		else:A=E if self._hs_eje is _A else self._eje_visor_a_objeto(self._hs_eje);self._hs_eje_giro=A;G=dx+B if self._hs_eje is _A else self._avance_en_eje(A,dx,B);self._hs_delta=np.array([G*math.pi,_B,_B])
		self._hueso_previo();self.update()
	def _avance_en_eje(self,eje,dx,dy):
		A=eje;base=getattr(self,'_hs_punto',_A)
		if base is _A:return dy
		H=self._objetos[self._ob_ref];giro=-math.radians(float(H.get(_S,_B)or _B));C,D=math.cos(giro),math.sin(giro);v=np.array([A[0]*C-A[2]*D,A[1],A[0]*D+A[2]*C]);v=np.array([v[0],v[2],-v[1]]);E,J=self._a_pantalla(base);F,K=self._a_pantalla(base+v*max(_C,self.dist*.02))
		if E is _A or F is _A:return dy
		B=F-E;G=float(np.linalg.norm(B))
		if G<1e-06:return dy
		B=B/G;I=np.array([dx*self.width(),-dy*self.height()]);return float(np.dot(I,B))/max(1,self.height())
	def _escala_pantalla(self):
		A=self._huesos_segmentos();B=_A
		if A is not _A and 0<=self.hueso_sel<len(A[1]):B=A[1][self.hueso_sel][0]
		if B is _A:return max(_C,self.dist)
		C=np.asarray(self.eye(),dtype=np.float64);D=np.asarray(self.basis()[0],dtype=np.float64);E=abs(float(np.dot(np.asarray(B,dtype=np.float64)-C,D)));return max(_C,2.*math.tan(math.radians(25.))*E)
	@staticmethod
	def _eje_angulo(eje,ang):
		n=float(np.linalg.norm(eje))
		if n<1e-09:return np.eye(3)
		k=eje/n;A=np.array([[_B,-k[2],k[1]],[k[2],_B,-k[0]],[-k[1],k[0],_B]]);return np.eye(3)+math.sin(ang)*A+(_C-math.cos(ang))*(A@A)
	@classmethod
	def _a_euler_inv(cls,m):a=cls._a_euler(m);return np.array([-a[0],a[1],-a[2]])
	@staticmethod
	def _a_euler(m):
		A=math.hypot(float(m[0,0]),float(m[1,0]))
		if A>1e-06:return np.array([math.atan2(m[2,1],m[2,2]),math.atan2(-m[2,0],A),math.atan2(m[1,0],m[0,0])])
		return np.array([math.atan2(-m[1,2],m[1,1]),math.atan2(-m[2,0],A),_B])
	def _hueso_previo(self):
		C=self._objetos[self._ob_ref]if 0<=self._ob_ref<len(self._objetos)else _A
		if C is _A or self.hueso_sel>=len(C[_V]):return
		B=C[_V][self.hueso_sel];D=round(self.obj_frame_de(self._ob_ref));A=int(np.argmin(np.abs(B['frames']-D)))
		if getattr(self,'_hs_orig',_A)is _A:self._hs_orig=B[_g][A].copy(),B[_S][A].copy(),A
		E,F,A=self._hs_orig
		if self._hs_mode==_L:B[_g][A]=E+self._tras_delta().astype(np.float32)
		else:B[_S][A]=self._giro_nuevo(F).astype(np.float32)
		self._obj_frame=_A
	def _tras_delta(self):
		A=self._objetos[self._ob_ref]if 0<=self._ob_ref<len(self._objetos)else _A
		if A is _A or self.hueso_sel>=len(A[_R]):return self._hs_delta
		B=A[_R][self.hueso_sel][_X]
		if B<0:return self._hs_delta
		C,D=epck3.pose(_A,self.obj_frame_de(self._ob_ref),A[_V],A[_R]);return np.asarray(C[B],dtype=np.float64).T@self._hs_delta
	def _giro_nuevo(self,base):
		A=getattr(self,'_hs_eje_giro',_A)
		if A is _A:return np.asarray(base,dtype=np.float64)
		B=epck3._rotacion(*[float(v)for v in base]);m=self._eje_angulo(A,float(self._hs_delta[0]))@B;return self._a_euler_inv(m)
	def end_hueso_edit(self,aplicar):
		if self._hs_mode is _A:return
		F,delta=self._hs_mode,self._tras_delta().copy();A=self._hs_orig[1].copy()if self._hs_orig is not _A else np.zeros(3);G=self._giro_nuevo(np.asarray(A,dtype=np.float64))
		if not aplicar and self._hs_orig is not _A and 0<=self._ob_ref<len(self._objetos):D=self._objetos[self._ob_ref];B=D[_V][self.hueso_sel];E,A,C=self._hs_orig;B[_g][C]=E;B[_S][C]=A
		if aplicar and self._hs_orig is not _A:self.pose_sucia=_E
		self._hs_mode=_A;self._hs_orig=_A;self._hs_delta=np.zeros(3);self._obj_frame=_A;self.update()
		if aplicar:self._announce(_tr('Pose cambiada · I para guardarla en una clave'))
	def _draw_esqueleto(self,mvp):
		A=self._huesos_segmentos()
		if A is _A:return
		C,B,radio=A;GL.glDisable(GL.GL_DEPTH_TEST)
		for(i,(a,b))in enumerate(B):
			tris=self._octaedro(a,b,radio)
			if not tris:continue
			color=(_C,.62,.06,_C)if i==self.hueso_sel else(.62,.64,.68,_C);self._fx_draw(mvp,self._caras(tris,color),0,_C)
		GL.glEnable(GL.GL_DEPTH_TEST)
	def _a_pantalla(self,punto):
		A=punto;m=np.asarray(self.mvp(),dtype=np.float64).T;p=m@np.array([A[0],A[1],A[2],_C])
		if p[3]<=1e-06:return _A,_A
		return np.array([(p[0]/p[3]*.5+.5)*self.width(),(_C-(p[1]/p[3]*.5+.5))*self.height()]),float(p[3])
	def hueso_at(self,x,y):
		D=self._huesos_segmentos()
		if D is _A:return-1
		N,K,O=D;E=np.array([float(x),float(y)]);F,C=-1,_A
		for(i,(a,b))in enumerate(K):
			A,G=self._a_pantalla(a);H,L=self._a_pantalla(b)
			if A is _A or H is _A:continue
			B=H-A;I=float(np.dot(B,B));t=_B if I<1e-09 else max(_B,min(_C,float(np.dot(E-A,B))/I));J=float(np.linalg.norm(E-(A+B*t)))
			if J>18.:continue
			M=G+(L-G)*t;clave=round(J/6.),M
			if C is _A or clave<C:F,C=i,clave
		return F
	def _distancia_segmento(self,o,d,a,b):
		A=b-a;F=o-a;C=float(np.dot(d,d));B=float(np.dot(d,A));G=float(np.dot(A,A));D=float(np.dot(d,F));H=float(np.dot(A,F));E=C*G-B*B
		if E<1e-09:return _A,_A
		t=(B*H-G*D)/E;s=(C*H-B*D)/E;s=max(_B,min(_C,s));t=max(_B,(B*s-D)/C)if C>1e-09 else _B;return t,float(np.linalg.norm(o+d*t-(a+A*s)))
	def _draw_obj_seleccion(self,mvp):
		if not self.obj_sels or not self._obj_vao:return
		GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(self._u[_M],0);GL.glUniform1i(self._u[_J],0);GL.glUniform1i(self._u[_P],0);GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glBindVertexArray(self._obj_vao);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE)
		if self.pose_mode:GL.glEnable(GL.GL_POLYGON_OFFSET_LINE);GL.glPolygonOffset(-_C,-2.)
		else:GL.glDisable(GL.GL_DEPTH_TEST)
		GL.glDisable(GL.GL_CULL_FACE);indices={id(A):i for(i,A)in enumerate(self._objetos)}
		for(k,(B,D))in enumerate(self._obj_bloques):
			A=indices.get(id(B),-1)
			if A not in self.obj_sels or k>=len(self._obj_runs):continue
			if self.pose_mode:GL.glUniform4f(self._u[_H],.25,.95,.65,_C)
			elif A==self._ob_ref:GL.glUniform4f(self._u[_H],_C,.78,.1,_C)
			else:GL.glUniform4f(self._u[_H],.87,.45,.05,_C)
			C,n=self._obj_runs[k];GL.glDrawArrays(GL.GL_TRIANGLES,C,n)
		GL.glEnable(GL.GL_DEPTH_TEST);GL.glPolygonOffset(_B,_B);GL.glDisable(GL.GL_POLYGON_OFFSET_LINE)
		if self.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL);GL.glUniform4f(self._u[_H],_C,_C,_C,_C);GL.glUniform1i(self._u[_P],1);GL.glBindVertexArray(0)
	def set_obj_play(self,on):self.obj_play=bool(on);self.objeto_play.emit(self.obj_play);self.update()
	def set_obj_frame(self,frame):self.obj_tiempo=float(frame)/OBJ_FPS;self._obj_frame=_A;self.update()
	def pose_viva(self,hueso):
		C=hueso;A=self._objetos[self._ob_ref]if 0<=self._ob_ref<len(self._objetos)else _A
		if A is _A or C>=len(A[_V]):return
		B=A[_V][C];E=round(self.obj_frame_de(self._ob_ref));D=int(np.argmin(np.abs(B['frames']-E)));return B[_g][D].copy(),B[_S][D].copy()
	def _frame_objeto(self,t,indice,duracion):
		A=indice;B=max(1,int(duracion));C=_B
		if A!=self._ob_ref:C=A*DESFASE_OBJ*OBJ_FPS%B
		return(t*OBJ_FPS+C)%B
	def obj_frame_de(self,indice):
		A=indice
		if not 0<=A<len(self._objetos):return _B
		return self._frame_objeto(self.obj_tiempo,A,self._objetos[A].get(_x,1))
	def _draw_objetos(self,mvp):
		A=mvp
		if self._obj_dirty:self._objetos_setup()
		if not self._obj_vao or not self.show_objetos:return
		t=self.obj_tiempo
		if self._obj_frame!=t and any(A.get(_R)for A in self._objetos):B=self._obj_vertices(t);self._obj_cache=B;GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._obj_vbo);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,B.nbytes,B);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,0);self._obj_frame=t
		GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,A);GL.glUniform1i(self._u[_M],1);GL.glUniform1i(self._u[_J],1);GL.glUniform1i(self._u[_P],1);GL.glUniform1f(self._u[_U],GANANCIA_COLOR);GL.glUniform4f(self._u[_H],_C,_C,_C,_C);GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glUniform2f(self._u[_K],_B,_B);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindVertexArray(self._obj_vao);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDisable(GL.GL_CULL_FACE)
		for(tex,(C,n))in zip(self._obj_texs,self._obj_runs):GL.glUniform1i(self._u[_M],1 if tex else 0);GL.glBindTexture(GL.GL_TEXTURE_2D,tex or self._white);GL.glDrawArrays(GL.GL_TRIANGLES,C,n)
		if self.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glDisable(GL.GL_BLEND);GL.glUniform1i(self._u[_J],0);GL.glUniform1f(self._u[_U],getattr(self.scene,_o,GANANCIA_COLOR));GL.glBindVertexArray(0)
		if self.objeto_mode or self.objeto_pick:
			self._draw_obj_seleccion(A)
			if self.pose_mode:self._draw_esqueleto(A)
	def set_tormenta(self,info,imagenes=_A):self._tor_info=info;self._tor_imgs=list(imagenes or[]);self._tor_dirty=_E;self.update()
	def _tor_setup(self):
		for t in self._tor_texs:
			if t:GL.glDeleteTextures(1,[t])
		self._tor_texs=[self._subir_tex(im)for im in self._tor_imgs if im is not _A];self._tor_dirty=_D
	def _draw_tormenta(self,mvp):
		info=self._tor_info
		if not info or not info.get(_c)or not self.force_particles or self.scene is _A:return
		if self._tor_dirty:self._tor_setup()
		A,radio=self._ancla();self._draw_lluvia(mvp,radio)
		if info.get(_d):self._draw_rayos_bt3(mvp)
	def _draw_lluvia(self,mvp,radio):A=max(12e1,radio*TOR_CAJA);C=np.random.default_rng(11);base=(C.random((TOR_GOTAS,3))-.5)*2.*A;F=C.uniform(.7,1.4,TOR_GOTAS);D=np.asarray(self.eye(),dtype=np.float64);B,right,J=self.basis();B=np.asarray(B,dtype=np.float64);right=np.asarray(right,dtype=np.float64);E=A*TOR_LARGO;base[:,2]-=self.anim_time*A*TOR_CAIDA*F;base[:,2]=np.mod(base[:,2]+A,2.*A)-A;pos=D+right*base[:,0:1]+B*(base[:,1:2]+A*.5);pos[:,2]=D[2]+base[:,2];G=np.tile(right*E*TOR_ANCHO,(TOR_GOTAS,1));H=np.tile(np.array([_B,_B,E*.5]),(TOR_GOTAS,1));I=np.tile(np.array(TOR_GRIS+(TOR_ALFA,),dtype=np.float32),(TOR_GOTAS,1));self._fx_draw(mvp,self._quads(pos,G,H,I),0,_C)
	def _draw_rayos_bt3(self,mvp):
		C,F=self._ancla();radio=F*RAYO_RADIO;L=C[2]*RAYO_ALTURA if C[2]>_C else F*.35
		for D in range(RAYO_RANURAS):
			r=random.Random(D*7919+13);G=r.uniform(*TOR_PERIODO);H=self.anim_time+D*2.7;I=int(H/G);J=H-I*G
			if J>TOR_VIDA:continue
			E=random.Random(D*104729+I);B=E.uniform(_B,2.*np.pi);M=_C-J/TOR_VIDA;pos=np.array([[C[0]+np.cos(B)*radio,C[1]+np.sin(B)*radio,L]]);A=self._tam_pantalla(pos,TOR_PANTALLA);N=np.array([[-np.sin(B)*A[0]*.25,np.cos(B)*A[0]*.25,_B]]);O=np.array([[_B,_B,A[0]*.5]]);col=np.array([[_C,_C,_C,M]],dtype=np.float32);K=pos.copy();K[0][2]+=A[0]*.75;P=np.array([[-np.sin(B)*A[0]*TOR_DESTELLO,np.cos(B)*A[0]*TOR_DESTELLO,_B]]);Q=np.array([[_B,_B,A[0]*TOR_DESTELLO*.45]]);self._fx_draw(mvp,self._quads(K,P,Q,col),self._tor_tex(3+E.randrange(3)),_C,aditivo=_E);self._fx_draw(mvp,self._quads(pos,N,O,col),self._tor_tex(E.randrange(RAYO_RANURAS)),_C,aditivo=_E)
	def _tor_tex(self,ranura):A=ranura;return self._tor_texs[A]if A<len(self._tor_texs)else 0
	def set_barrier(self,mesh,img):self._barrier=mesh;self._barrier_img=img;self._bar_dirty=_E;self.update()
	def _draw_barrier(self,mvp):
		if self._barrier is _A or not self.show_limits:return
		if self._bar_dirty:
			if self._bar_vbo:GL.glDeleteBuffers(1,[self._bar_vbo]);GL.glDeleteVertexArrays(1,[self._bar_vao]);self._bar_vao=self._bar_vbo=0
			if self._barrier_tex:GL.glDeleteTextures(1,[self._barrier_tex]);self._barrier_tex=0
			A=np.zeros((len(self._barrier),9),dtype=np.float32);A[:,0:3]=self._barrier[:,0:3];A[:,3:5]=self._barrier[:,3:5];A[:,5:9]=_C;self._bar_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(self._bar_vao);self._bar_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._bar_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,A.nbytes,A,GL.GL_STATIC_DRAW)
			for(loc,size,D)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(loc);GL.glVertexAttribPointer(loc,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(D))
			self._bar_count=len(A)
			if self._barrier_img is not _A:B=self._barrier_img.convert(_b);self._barrier_tex=GL.glGenTextures(1);GL.glBindTexture(GL.GL_TEXTURE_2D,self._barrier_tex);GL.glTexImage2D(GL.GL_TEXTURE_2D,0,GL.GL_RGBA,B.width,B.height,0,GL.GL_RGBA,GL.GL_UNSIGNED_BYTE,B.tobytes());GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MIN_FILTER,GL.GL_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MAG_FILTER,GL.GL_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_S,GL.GL_REPEAT);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_T,GL.GL_REPEAT)
			self._bar_dirty=_D
		if not self._bar_vao:return
		C=self.eye();GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(self._u[_M],1 if self._barrier_tex else 0);GL.glUniform1i(self._u[_J],0);GL.glUniform4f(self._u[_H],_C,_C,_C,.5);GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glUniform2f(self._u[_K],_B,_B);GL.glUniform1i(self._u[_Z],2);GL.glUniform3f(self._u[_i],float(C[0]),float(C[1]),float(C[2]));GL.glUniform2f(self._u[_j],BARRERA_CERCA,BARRERA_LEJOS);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindTexture(GL.GL_TEXTURE_2D,self._barrier_tex or self._white);GL.glBindVertexArray(self._bar_vao);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glDisable(GL.GL_CULL_FACE);GL.glDrawArrays(GL.GL_TRIANGLES,0,self._bar_count)
		if self.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND);GL.glUniform1i(self._u[_Z],0);GL.glBindVertexArray(0)
	def set_clouds(self,capas,anim=_A):
		self._nubes=list(capas or[])
		if anim is not _A:self._nubes_anim=tuple(anim)
		self._nub_dirty=_E;self.update()
	def _nubes_setup(self):
		if self._nub_vbo:GL.glDeleteBuffers(1,[self._nub_vbo]);GL.glDeleteVertexArrays(1,[self._nub_vao]);self._nub_vao=self._nub_vbo=0
		for t in self._nub_texs:
			if t:GL.glDeleteTextures(1,[t])
		self._nub_texs=[];self._nub_runs=[];self._nub_dirty=_D
		if not self._nubes:return
		B=np.concatenate([A[_Q]for A in self._nubes]);self._nub_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(self._nub_vao);self._nub_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._nub_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,B.nbytes,B,GL.GL_STATIC_DRAW)
		for(loc,size,E)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(loc);GL.glVertexAttribPointer(loc,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(E))
		GL.glBindVertexArray(0);C=0
		for D in self._nubes:
			n=len(D[_Q]);tex=0;A=D.get(_m)
			if A is not _A:A=A.convert(_b);tex=GL.glGenTextures(1);GL.glBindTexture(GL.GL_TEXTURE_2D,tex);GL.glTexImage2D(GL.GL_TEXTURE_2D,0,GL.GL_RGBA,A.width,A.height,0,GL.GL_RGBA,GL.GL_UNSIGNED_BYTE,A.tobytes());GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MIN_FILTER,GL.GL_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MAG_FILTER,GL.GL_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_S,GL.GL_REPEAT);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_T,GL.GL_REPEAT)
			self._nub_texs.append(tex);self._nub_runs.append((C,n));C+=n
	def _draw_clouds(self,mvp):
		if self._nub_dirty:self._nubes_setup()
		if not self._nub_vao or not self.show_clouds:return
		F,B,C,D=self._nubes_anim;t=self.anim_time if self.anim_preview else _B;A=B*NUBE_RITMO*t;GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(self._u[_J],1);GL.glUniform4f(self._u[_H],_C,_C,_C,_C);GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glUniform2f(self._u[_K],C*A,D*A);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindVertexArray(self._nub_vao);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glDisable(GL.GL_CULL_FACE)
		for(tex,(E,n))in zip(self._nub_texs,self._nub_runs):GL.glUniform1i(self._u[_M],1 if tex else 0);GL.glBindTexture(GL.GL_TEXTURE_2D,tex or self._white);GL.glDrawArrays(GL.GL_TRIANGLES,E,n)
		if self.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND);GL.glUniform2f(self._u[_K],_B,_B);GL.glUniform1i(self._u[_J],0);GL.glBindVertexArray(0)
	def set_agua(self,capas,normales=_A,tintes=_A):
		B=tintes;A=normales;self._agua=list(capas or[])
		if B is not _A:self._ag_tintes=dict(B)
		if A is not _A:self._agua_norm=list(A)
		self._ag_sel={i for i in self._ag_sel if i<len(self._agua)};self._ag_dirty=_E;self.update()
	def set_agua_tintes(self,tintes):self._ag_tintes=dict(tintes or{});self.update()
	def set_agua_selection(self,indices):self._ag_sel={int(i)for i in indices or[]if 0<=int(i)<len(self._agua)};self.update()
	def reload_agua(self):
		if not self._ag_vbo or not self._agua:return
		A=np.concatenate([A[_Q]for A in self._agua]);self.makeCurrent();GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._ag_vbo);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,A.nbytes,A);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,0);self.doneCurrent();self.update()
	def agua_at(self,x,y):
		if not self._agua or not self.show_agua:return-1
		A=picking.ray_from_screen(self.mvp(),x,y,self.width(),self.height())
		if A is _A:return-1
		origen,C=A;B,dist=-1,_A
		for(i,D)in enumerate(self._agua):
			p=D[_Q][:,0:3].astype(np.float64);n=len(p)//3
			if not n:continue
			E=p[0::3][:n],p[1::3][:n],p[2::3][:n];r=picking.intersect(_A,E,np.ones(n,dtype=bool),origen,C)
			if r is not _A and(dist is _A or r[1]<dist):B,dist=i,r[1]
		return B
	def _subir_tex(self,img):A=img;A=A.convert(_b);tex=GL.glGenTextures(1);GL.glBindTexture(GL.GL_TEXTURE_2D,tex);GL.glTexImage2D(GL.GL_TEXTURE_2D,0,GL.GL_RGBA,A.width,A.height,0,GL.GL_RGBA,GL.GL_UNSIGNED_BYTE,A.tobytes());GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MIN_FILTER,GL.GL_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MAG_FILTER,GL.GL_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_S,GL.GL_REPEAT);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_T,GL.GL_REPEAT);return tex
	def _agua_setup(self):
		if self._ag_vbo:GL.glDeleteBuffers(1,[self._ag_vbo]);GL.glDeleteVertexArrays(1,[self._ag_vao]);self._ag_vao=self._ag_vbo=0
		for t in self._ag_texs+self._ag_norm_texs:
			if t:GL.glDeleteTextures(1,[t])
		self._ag_texs=[];self._ag_norm_texs=[];self._ag_runs=[];self._ag_dirty=_D;self._ag_nivel=_A
		if not self._agua:return
		self._ag_nivel=max(float(A[_Q][:,1].max())for A in self._agua if len(A[_Q]));A=np.concatenate([A[_Q]for A in self._agua]);self._ag_vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(self._ag_vao);self._ag_vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._ag_vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,A.nbytes,A,GL.GL_STATIC_DRAW)
		for(loc,size,E)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(loc);GL.glVertexAttribPointer(loc,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(E))
		GL.glBindVertexArray(0);B=0
		for C in self._agua:n=len(C[_Q]);D=C.get(_m);self._ag_texs.append(self._subir_tex(D)if D is not _A else 0);self._ag_runs.append((B,n));B+=n
		if any(A.get(_h)for A in self._agua):self._ag_norm_texs=[self._subir_tex(im)for im in self._agua_norm]
	def _draw_agua(self,mvp):
		if self._ag_dirty:self._agua_setup()
		if not self._ag_vao or not self.show_agua:return
		t=self.anim_time if self.anim_preview else _B;GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(self._u[_M],1);GL.glUniform1i(self._u[_J],1);GL.glUniform1i(self._u[_P],1);GL.glUniform1f(self._u[_U],_C);GL.glUniform4f(self._u[_H],_C,_C,_C,_C);GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindVertexArray(self._ag_vao);GL.glEnable(GL.GL_BLEND);GL.glDepthMask(GL.GL_FALSE);GL.glDisable(GL.GL_CULL_FACE);D=self._ag_norm_texs[int(t*AGUA_FPS_NORMALES)%len(self._ag_norm_texs)]if self._ag_norm_texs else 0
		for(B,tex,(A,n))in zip(self._agua,self._ag_texs,self._ag_runs):
			E,F=B.get('vel',(_B,_B));GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glUniform2f(self._u[_K],E*AGUA_RITMO*t,F*AGUA_RITMO*t);GL.glUniform1i(self._u[_J],1);C=self._ag_tintes.get('superficie',(_C,_C,_C));GL.glUniform4f(self._u[_H],C[0],C[1],C[2],_C)
			if not B.get(_h):GL.glUniform1i(self._u[_M],1 if tex else 0);GL.glBindTexture(GL.GL_TEXTURE_2D,tex or self._white);GL.glDrawArrays(GL.GL_TRIANGLES,A,n)
			if B.get(_h)and D:k=AGUA_RELIEVE;rel=self._ag_tintes.get(_h,(_C,_C,_C));GL.glUniform2f(self._u[_K],_B,_B);GL.glUniform1i(self._u[_J],0);GL.glUniform1i(self._u[_M],1);GL.glUniform4f(self._u[_H],k*rel[0],k*rel[1],k*rel[2],_C);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE);GL.glBindTexture(GL.GL_TEXTURE_2D,D);GL.glDrawArrays(GL.GL_TRIANGLES,A,n)
		GL.glUniform2f(self._u[_K],_B,_B);GL.glUniform1i(self._u[_J],0);GL.glUniform1i(self._u[_P],0);GL.glUniform1i(self._u[_M],0)
		if self._ag_sel:
			GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE);GL.glUniform4f(self._u[_H],.85,.7,.3,_C);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE)
			for i in sorted(self._ag_sel):
				if i<len(self._ag_runs):A,n=self._ag_runs[i];GL.glDrawArrays(GL.GL_TRIANGLES,A,n)
			GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL)
		if self.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glUniform4f(self._u[_H],_C,_C,_C,_C);GL.glUniform1i(self._u[_P],1);GL.glUniform1f(self._u[_U],getattr(self.scene,_o,GANANCIA_COLOR));GL.glBindVertexArray(0)
	def set_vertex_overlay(self,puntos,seleccionados,aristas):
		A=aristas;self._vpts=puntos;self._vsel=seleccionados;self._vedges=_A;self._vedge_count=0
		if A:
			B=np.zeros((len(A),9),dtype=np.float32)
			for(i,(p,C))in enumerate(A):B[i,0:3]=p;B[i,5:8]=C;B[i,8]=_C
			self._vedges=B;self._vedge_count=len(A)
		self._vdirty=_E;self.update()
	def _draw_vertex_overlay(self,mvp):
		D=self._vpts is not _A and len(self._vpts)or self._vsel is not _A and len(self._vsel)
		if not D:return
		if self._vedges is not _A:
			if self._vvbo==0:
				self._vvao=GL.glGenVertexArrays(1);GL.glBindVertexArray(self._vvao);self._vvbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._vvbo)
				for(loc,size,E)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(loc);GL.glVertexAttribPointer(loc,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(E))
			else:GL.glBindVertexArray(self._vvao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._vvbo)
			if self._vdirty:GL.glBufferData(GL.GL_ARRAY_BUFFER,self._vedges.nbytes,self._vedges,GL.GL_DYNAMIC_DRAW);self._vdirty=_D
			GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(self._u[_M],0);GL.glUniform1i(self._u[_J],1);GL.glUniform1i(self._u[_P],0);GL.glUniform1f(self._u[_U],_C);GL.glUniform4f(self._u[_H],_C,_C,_C,_C);GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glUniform2f(self._u[_K],_B,_B);GL.glEnable(GL.GL_POLYGON_OFFSET_LINE);GL.glPolygonOffset(-2.,-2.);GL.glDrawArrays(GL.GL_LINES,0,self._vedge_count);GL.glDisable(GL.GL_POLYGON_OFFSET_LINE)
		GL.glUseProgram(self.lprog);GL.glUniformMatrix4fv(self._lu[_G],1,GL.GL_FALSE,mvp);GL.glEnable(GL.GL_PROGRAM_POINT_SIZE);GL.glDisable(GL.GL_DEPTH_TEST)
		for(A,B,color)in((self._vpts,7.,(.1,.11,.13,_C)),(self._vsel,1e1,(_C,.82,.1,_C))):
			if A is _A or not len(A):continue
			C,F=self._line_buffer([np.asarray(A,dtype=np.float32)]);GL.glBindVertexArray(C);GL.glPointSize(B);GL.glUniform1f(self._lu[_k],B);GL.glUniform4f(self._lu[_N],*color);GL.glDrawArrays(GL.GL_POINTS,0,len(A));GL.glDeleteBuffers(1,[F]);GL.glDeleteVertexArrays(1,[C])
		GL.glPointSize(_C);GL.glUniform1f(self._lu[_k],_C);GL.glDisable(GL.GL_PROGRAM_POINT_SIZE);GL.glEnable(GL.GL_DEPTH_TEST);GL.glBindVertexArray(0)
	def set_brush_soup(self,tris):
		if tris is _A or not len(tris):self._brush_soup=_A;return
		arr=np.asarray(tris,dtype=np.float64).reshape(-1,3,3);self._brush_soup=arr[:,0],arr[:,1],arr[:,2]
	def cursor_point(self,x=_A,y=_A):
		if x is _A or y is _A:
			if self._hover is _A:return
			x,y=self._hover.x(),self._hover.y()
		A=_A;D=[A for A in self.visible_draws()if A.part.group not in GRUPOS_SIN_NAV]
		if D and self.scene is not _A and self.scene.indices is not _A:
			if self._soup is _A:self._soup=picking.triangle_soup(self.scene)
			op=picking.candidates(self.scene,D,self.mvp(),x,y,self.width(),self.height(),self._soup)
			if op:A=op[0][1],np.asarray(op[0][2],dtype=np.float64)
		B=self._brush_hit(x,y)
		if B is not _A and(A is _A or B[0]<A[0]):A=B
		obj=self._objeto_hit(x,y)
		if obj is not _A and(A is _A or obj[0]<A[0]):A=obj
		if A is not _A:return A[1]
		C=picking.ray_from_screen(self.mvp(),x,y,self.width(),self.height())
		if C is _A:return
		return C[0]+C[1]*float(self.dist)
	def _objeto_hit(self,x,y):
		cache=getattr(self,_n,_A)
		if cache is _A or not self.show_objetos or not len(cache):return
		A=picking.ray_from_screen(self.mvp(),x,y,self.width(),self.height())
		if A is _A:return
		p=cache[:len(cache)//3*3,0:3].astype(np.float64).reshape(-1,3,3);C=p[:,0],p[:,1],p[:,2];mask=np.ones(len(p),dtype=bool);B=picking.intersect(_A,C,mask,A[0],A[1])
		if B is _A:return
		return float(B[1]),np.asarray(B[2],dtype=np.float64)
	def _brush_hit(self,x,y):
		if self._brush_soup is _A:return
		A=picking.ray_from_screen(self.mvp(),x,y,self.width(),self.height())
		if A is _A:return
		mask=np.ones(len(self._brush_soup[0]),dtype=bool);B=picking.intersect(_A,self._brush_soup,mask,A[0],A[1])
		if B is _A:return
		return float(B[1]),np.asarray(B[2],dtype=np.float64)
	def set_brush_lines(self,lines,selected):A=selected;self._brush_lines=_A if lines is _A or not len(lines)else np.asarray(lines,dtype=np.float32);self._brush_sel=_A if A is _A or not len(A)else np.asarray(A,dtype=np.float32);self._brush_dirty=_E;self.update()
	def _upload_brushes(self):
		if self._bvbo:GL.glDeleteBuffers(1,[self._bvbo]);GL.glDeleteVertexArrays(1,[self._bvao]);self._bvao=self._bvbo=0
		A=[];self._brush_count=self._brush_sel_count=0
		if self._brush_lines is not _A:A.append(self._brush_lines);self._brush_count=len(self._brush_lines)
		if self._brush_sel is not _A:A.append(self._brush_sel);self._brush_sel_count=len(self._brush_sel)
		if A:self._bvao,self._bvbo=self._line_buffer(A)
		self._brush_dirty=_D
	def _draw_brushes(self,mvp):
		if self._brush_dirty:self._upload_brushes()
		if not self._bvao:return
		GL.glUseProgram(self.lprog);GL.glUniformMatrix4fv(self._lu[_G],1,GL.GL_FALSE,mvp);GL.glBindVertexArray(self._bvao)
		if self.brush_xray:GL.glDisable(GL.GL_DEPTH_TEST)
		if self._brush_count:GL.glUniform4f(self._lu[_N],.25,.78,_C,_C);GL.glDrawArrays(GL.GL_LINES,0,self._brush_count)
		if self._brush_sel_count:GL.glUniform4f(self._lu[_N],_C,.2,.75,_C);GL.glDrawArrays(GL.GL_LINES,self._brush_count,self._brush_sel_count)
		if self.brush_xray:GL.glEnable(GL.GL_DEPTH_TEST)
		GL.glBindVertexArray(0)
	def reload_lines(self):
		if not self._ready or self.scene is _A:return
		self.makeCurrent()
		if self._lvbo:GL.glDeleteBuffers(1,[self._lvbo]);GL.glDeleteVertexArrays(1,[self._lvao]);self._lvao=self._lvbo=0
		if self._cfvao:GL.glDeleteBuffers(1,[self._cfvbo]);GL.glDeleteVertexArrays(1,[self._cfvao]);self._cfvao=self._cfvbo=0;self._cf_count=0
		self._build_lines();self.doneCurrent();self.update()
	def _build_lines(self):
		A=self.scene;B=[];self._line_ranges={}
		for(key,arr)in(('coll',A.coll_lines),('lim',A.limit_lines),('sph',A.sphere_lines),('trg',A.trigger_lines),('dsub',A.dsub_lines)):
			if arr is _A or not len(arr):continue
			start=sum(len(a)for(A,a)in B);B.append((key,arr));self._line_ranges[key]=start,len(arr)
		if B:self._lvao,self._lvbo=self._line_buffer([a for(A,a)in B])
		C=getattr(A,'coll_faces',_A)
		if C is not _A and len(C):self._cfvao,self._cfvbo=self._line_buffer([C]);self._cf_count=len(C)
	def _upload(self):
		self._release();A=self.scene
		if A is _A or A.vertices is _A:return
		self._vao=GL.glGenVertexArrays(1);GL.glBindVertexArray(self._vao);self._vbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._vbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,A.vertices.nbytes,A.vertices,GL.GL_STATIC_DRAW)
		for(loc,size,B)in((0,3,0),(1,2,12),(2,4,20)):GL.glEnableVertexAttribArray(loc);GL.glVertexAttribPointer(loc,size,GL.GL_FLOAT,GL.GL_FALSE,36,GL.ctypes.c_void_p(B))
		self._ibo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ELEMENT_ARRAY_BUFFER,self._ibo);GL.glBufferData(GL.GL_ELEMENT_ARRAY_BUFFER,A.indices.nbytes,A.indices,GL.GL_STATIC_DRAW);GL.glBindVertexArray(0);self._build_lines()
		if A.grid_lines is not _A and len(A.grid_lines):self._gvao,self._gvbo=self._line_buffer([A.grid_lines]);self._grid_count=len(A.grid_lines)
		else:self._grid_count=0
		for C in A.images:self._textures.append(self._upload_texture(C))
		self._subir_rotas(A);self._dirty=_D
	def _subir_rotas(self,sc):
		self._rotas={}
		for(tex,A)in getattr(sc,'tex_rota',{}).items():self._rotas[tex]=len(self._textures);self._textures.append(self._upload_texture(A))
	def _upload_texture(self,img):
		if img is _A:return self._white
		arr=np.asarray(img.convert(_b),dtype=np.uint8);B,w=arr.shape[0],arr.shape[1];A=GL.glGenTextures(1);GL.glBindTexture(GL.GL_TEXTURE_2D,A);GL.glPixelStorei(GL.GL_UNPACK_ALIGNMENT,1);GL.glTexImage2D(GL.GL_TEXTURE_2D,0,GL.GL_RGBA,w,B,0,GL.GL_RGBA,GL.GL_UNSIGNED_BYTE,arr.tobytes());GL.glGenerateMipmap(GL.GL_TEXTURE_2D);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_S,GL.GL_REPEAT);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_WRAP_T,GL.GL_REPEAT);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MIN_FILTER,GL.GL_LINEAR_MIPMAP_LINEAR);GL.glTexParameteri(GL.GL_TEXTURE_2D,GL.GL_TEXTURE_MAG_FILTER,GL.GL_LINEAR);return A
	def eye(self):A=math.cos(self.pitch);B=np.array([A*math.cos(self.yaw),A*math.sin(self.yaw),math.sin(self.pitch)],dtype=np.float32);return self.target+self.dist*B
	def basis(self):
		e=self.eye();A=self.target-e;A/=max(np.linalg.norm(A),1e-06);right=np.cross(A,UP);n=np.linalg.norm(right);right=right/n if n>1e-06 else np.array([1,0,0],dtype=np.float32);B=np.cross(right,A)
		if self.roll:C,D=math.cos(self.roll),math.sin(self.roll);right,B=right*C+B*D,B*C-right*D
		return A,right,B
	def mvp(self):
		w=max(1,self.width());D=max(1,self.height());C=w/D
		if self.camera_view:A=max(self.scene.radius*8. if self.scene else 1e5,1e4);B=perspective(56.,16/9,_C,A);return(B@look_at(self.eye(),self.target,UP)).T.copy()
		radio=self.scene.radius if self.scene else 1e4;A=max(self.dist+radio*2.2,1e2)
		if self.ortho:B=ortho(self.dist*.5,C,-A,A)
		else:E=max(.5,self.dist*.001,A/RATIO_Z);B=perspective(5e1,C,E,A)
		return(B@look_at(self.eye(),self.target,UP)).T.copy()
	def resizeGL(self,w,h):GL.glViewport(0,0,w,h)
	def invalidar_cull(self):self._cull_centros=_A;self._cull_escena=_A
	def _cull_cache(self):
		A=self.scene
		if self._cull_centros is not _A and self._cull_escena is A and len(self._cull_centros)==len(A.draws):return
		self._cull_centros=np.array([A.center for A in A.draws],dtype=np.float32).reshape(-1,3);self._cull_radios=np.array([getattr(A,'radius',_B)or _B for A in A.draws],dtype=np.float32);self._cull_idx={(A.part.group,A.part.index):i for(i,A)in enumerate(A.draws)};self._cull_escena=A
	def _cull(self,dibujos,mvp):
		B=dibujos
		if not self.cull_frustum or self.scene is _A or not B:return B
		self._cull_cache();m=np.asarray(mvp,dtype=np.float64).T;C=[]
		for E in(0,1,2):
			for F in(_C,-_C):
				A=m[3]+F*m[E];n=float(np.linalg.norm(A[:3]))
				if n>1e-09:C.append(A/n)
		if not C:return B
		A=np.array(C,dtype=np.float32)
		if self._anim_map:D=(self.scene.radius or _B)*ANIM_DISTANCIA;G=np.asarray(self.eye(),dtype=np.float32);self._anim_far=np.linalg.norm(self._cull_centros-G,axis=1)>D if D>_B else _A
		else:self._anim_far=_A
		dist=self._cull_centros@A[:,:3].T+A[:,3];H=np.all(dist>=-self._cull_radios[:,_A]-MARGEN_CULL,axis=1);I=self._cull_idx;return[A for A in B if any(self._offset_of(A))or H[I[A.part.group,A.part.index]]]
	def visible_draws(self):
		if self.scene is _A:return[]
		out=[]
		for A in self.scene.draws:
			key=A.part.group,A.part.index
			if self.isolated is not _A and key!=self.isolated:continue
			if self.focus_keys is not _A and key not in self.focus_keys:continue
			if A.part.group not in self.groups or key in self.hidden:continue
			if not self.show_fragments and A.part.group==GRUPO_FRAGMENTOS:continue
			out.append(A)
		return out
	def paintGL(self):
		GL.glViewport(0,0,self.width(),self.height());GL.glClearColor(.03,.03,.04,_C)if self.camera_view else _A;GL.glClear(GL.GL_COLOR_BUFFER_BIT|GL.GL_DEPTH_BUFFER_BIT)
		if self.camera_view:x,y,w,K=self.letterbox();GL.glViewport(x,y,w,K);GL.glClearColor(.09,.095,.105,_C);GL.glEnable(GL.GL_SCISSOR_TEST);GL.glScissor(x,y,w,K);GL.glClear(GL.GL_COLOR_BUFFER_BIT|GL.GL_DEPTH_BUFFER_BIT);GL.glDisable(GL.GL_SCISSOR_TEST)
		if not self._ready or self.scene is _A:return
		if self._dirty:self._upload()
		if not self._vao:return
		A=self.mvp();GL.glEnable(GL.GL_DEPTH_TEST);GL.glDepthMask(GL.GL_TRUE)
		if self.backface_cull:GL.glEnable(GL.GL_CULL_FACE)
		else:GL.glDisable(GL.GL_CULL_FACE)
		if self.show_grid:self._draw_grid(A)
		GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE if self.wireframe else GL.GL_FILL);GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,A);GL.glUniform1i(self._u['uTex'],0);GL.glUniform1i(self._u[_M],1 if self.show_textures else 0)
		if self.light_mode:G=1 if self.light_lit else 0;C=_C if self.light_lit else LUZ_APAGADO
		else:G=1 if self.show_vcolor else 0;C=_C
		GL.glUniform1i(self._u[_J],G);GL.glUniform1i(self._u[_P],1);GL.glUniform1f(self._u[_U],getattr(self.scene,_o,GANANCIA_COLOR));GL.glUniform4f(self._u[_H],C,C,C,_C);GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glUniform2f(self._u[_K],_B,_B);GL.glUniform1i(self._u[_Z],0);GL.glActiveTexture(GL.GL_TEXTURE0);GL.glBindVertexArray(self._vao);GL.glDisable(GL.GL_BLEND);F=self.visible_draws();H={id(A)for A in self._cull(F,A)}
		if self.normal_mode:self._draw_normales(A);self._draw_grid(A);return
		J=[]
		if self.sky_fade and self._cielo:
			J=[A for A in F if A.part.group==GRUPO_CIELO]
			if J:
				F=[A for A in F if A.part.group!=GRUPO_CIELO]
				if C!=_C:GL.glUniform4f(self._u[_H],_C,_C,_C,_C)
				self._draw_sky(J)
				if C!=_C:GL.glUniform4f(self._u[_H],C,C,C,_C)
		I,visible=[],[]
		for B in F:R=any(self._offset_of(B))or any(self._uv_of(B));(I if R else visible).append(B)
		E=[]
		for B in(x for x in visible if not x.alpha):
			L=id(B)in H
			if E and E[-1][0]==B.tex and E[-1][1]+E[-1][2]==B.start:D=E[-1];E[-1]=B.tex,D[1],D[2]+B.count,D[3]or L,D[4]+[B]
			else:E.append((B.tex,B.start,B.count,L,[B]))
		if getattr(self.scene,'fmt','TTT')=='BT3':
			GL.glEnable(GL.GL_POLYGON_OFFSET_FILL)
			for(i,D)in enumerate(E):
				if not D[3]:continue
				GL.glPolygonOffset(-_C,-float(i+1));self._draw_lote(D)
			GL.glPolygonOffset(_B,_B);GL.glDisable(GL.GL_POLYGON_OFFSET_FILL)
		else:
			for D in E:
				if D[3]:self._draw_lote(D)
		for B in(x for x in I if not x.alpha):
			if id(B)not in H:continue
			GL.glUniform3f(self._u[_I],*self._offset_of(B));GL.glUniform2f(self._u[_K],*self._uv_of(B));self._draw_run((self._tex_de(B),B.start,B.count))
		GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glUniform2f(self._u[_K],_B,_B);GL.glBindVertexArray(0);self._draw_clouds(A);GL.glBindVertexArray(self._vao);GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,A);GL.glUniform1i(self._u[_M],1 if self.show_textures else 0);GL.glUniform1i(self._u[_J],G);GL.glUniform4f(self._u[_H],C,C,C,_C);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glEnable(GL.GL_POLYGON_OFFSET_FILL);GL.glPolygonOffset(-_C,-_C);e=self.eye();M=[A for A in visible if A.alpha and id(A)in H]+[A for A in I if A.alpha and id(A)in H];M.sort(key=lambda d:-float(np.linalg.norm(np.asarray(d.center)-e)));N=self._ag_nivel;O,P=[],[]
		for B in M:(O if N is not _A and B.center[1]<N else P).append(B)
		def Q(lista):
			for A in lista:GL.glUniform3f(self._u[_I],*self._offset_of(A));GL.glUniform2f(self._u[_K],*self._uv_of(A));self._draw_run((self._tex_de(A),A.start,A.count))
		Q(O);GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glUniform2f(self._u[_K],_B,_B);GL.glDisable(GL.GL_POLYGON_OFFSET_FILL);GL.glBindVertexArray(0);self._draw_agua(A);self._draw_geiser(A);GL.glBindVertexArray(self._vao);GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,A);GL.glUniform1i(self._u[_M],1 if self.show_textures else 0);GL.glUniform1i(self._u[_J],G);GL.glUniform4f(self._u[_H],C,C,C,_C);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glEnable(GL.GL_POLYGON_OFFSET_FILL);GL.glPolygonOffset(-_C,-_C);Q(P);GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glUniform2f(self._u[_K],_B,_B);GL.glDisable(GL.GL_POLYGON_OFFSET_FILL);GL.glPolygonOffset(_B,_B);GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND);GL.glBindVertexArray(0);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL);self._draw_mesh_overlay(A,visible+I);self._draw_barrier(A);self._draw_particles(A);self._draw_spawns(A);self._draw_sun(A);self._draw_water(A);self._draw_rays(A);self._draw_objetos(A);self._draw_tormenta(A);self._draw_splash(A);self._draw_inmersion();self._draw_lines(A);self._draw_paint_cursor();self._draw_box();self._draw_marked(A)
		if not self.light_mode:self._draw_selection(A)
		self._draw_brushes(A);self._draw_vertex_overlay(A);self._draw_luces(A);self._draw_spawn_labels();self._draw_luz_labels()
	def _draw_spawn_labels(self):
		if not self.show_spawns or not self.spawns:return
		GL.glBindVertexArray(0);GL.glUseProgram(0);A=QPainter(self);A.setRenderHint(QPainter.Antialiasing);C=QFont(self.font());C.setPointSize(11);C.setBold(_E);A.setFont(C);H=A.fontMetrics()
		for E in self.spawns[:SPAWN_VISIBLES]:
			base=np.asarray(E[_F],dtype=np.float64);I=base+np.array([_B,_B,SPAWN_ALTO+2.]);B=self._project(I);F=self._project(base)
			if B is _A or F is _A:continue
			if abs(F[1]-B[1])<SPAWN_TEXTO_MIN:continue
			if not(0<=B[0]<=self.width()and 0<=B[1]<=self.height()):continue
			G=E[_w];ancho=H.horizontalAdvance(G);D=QPainterPath();D.addText(B[0]-ancho*.5,B[1],C,G);A.setPen(QPen(QColor(0,0,0),3.));A.setBrush(Qt.NoBrush);A.drawPath(D);A.setPen(Qt.NoPen);A.setBrush(QColor(255,255,255));A.drawPath(D)
		A.end()
	def caja_luces(self,x0,y0,x1,y1,aditivo=_D):
		if not self.luces:return
		pos=np.asarray([A[_F]for A in self.luces],dtype=np.float64);A=set(np.nonzero(self.dentro_de(pos,x0,y0,x1,y1))[0].tolist());self.luz_sels=self.luz_sels|A if aditivo else A;self._lz_ref=min(self.luz_sels)if self.luz_sels else-1;self.luz_selection.emit(self._lz_ref);self.update()
	def _pick_click(self,x,y,suma):
		A=self.pick_at(x,y)
		if A is _A:self.part_picked.emit(_A,suma)
		else:B=A[0];self.part_picked.emit((B.part.group,B.part.index),suma)
	def dentro_de(self,puntos,x0,y0,x1,y1):
		A=puntos
		if A is _A or not len(A):return np.zeros(0,dtype=bool)
		B=np.asarray(A,dtype=np.float64).reshape(-1,3);m=np.asarray(self.mvp(),dtype=np.float64).T;C=np.concatenate([B,np.ones((len(B),1))],axis=1)@m.T;w=C[:,3].copy();w[np.abs(w)<1e-09]=1e-09;D=C[:,:3]/w[:,_A];E=(D[:,0]*.5+.5)*max(1,self.width());F=(.5-D[:,1]*.5)*max(1,self.height());return(w>0)&(E>=x0)&(E<=x1)&(F>=y0)&(F<=y1)
	def _draw_box(self):
		if self._box_ini is _A or self._box_fin is _A:return
		w,B=max(1,self.width()),max(1,self.height());C=min(self._box_ini.x(),self._box_fin.x())/w*2.-_C;D=max(self._box_ini.x(),self._box_fin.x())/w*2.-_C;E=_C-min(self._box_ini.y(),self._box_fin.y())/B*2.;F=_C-max(self._box_ini.y(),self._box_fin.y())/B*2.;G=(C,E),(D,E),(D,F),(C,F);A=[]
		for i in range(4):A.append(G[i]+(_B,));A.append(G[(i+1)%4]+(_B,))
		H=np.asarray(A,dtype=np.float32);I,J=self._line_buffer([H]);GL.glUseProgram(self.lprog);GL.glUniformMatrix4fv(self._lu[_G],1,GL.GL_FALSE,np.eye(4,dtype=np.float32));GL.glUniform4f(self._lu[_N],_C,_C,_C,.9);GL.glDisable(GL.GL_DEPTH_TEST);GL.glBindVertexArray(I);GL.glDrawArrays(GL.GL_LINES,0,len(H));GL.glEnable(GL.GL_DEPTH_TEST);GL.glDeleteBuffers(1,[J]);GL.glDeleteVertexArrays(1,[I]);GL.glBindVertexArray(0)
	def _draw_paint_cursor(self):
		if not self.paint_mode or self._paint_pos is _A:return
		w,B=max(1,self.width()),max(1,self.height());D=self._paint_pos.x()/w*2.-_C;E=_C-self._paint_pos.y()/B*2.;rx,F=self.paint_radius*2./w,self.paint_radius*2./B;C=[]
		for i in range(48):
			for a in(2*math.pi*i/48,2*math.pi*(i+1)/48):C.append((D+math.cos(a)*rx,E+math.sin(a)*F,_B))
		A=np.asarray(C,dtype=np.float32)
		if self._cvbo==0:self._cvao=GL.glGenVertexArrays(1);GL.glBindVertexArray(self._cvao);self._cvbo=GL.glGenBuffers(1);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._cvbo);GL.glBufferData(GL.GL_ARRAY_BUFFER,A.nbytes,A,GL.GL_DYNAMIC_DRAW);GL.glEnableVertexAttribArray(0);GL.glVertexAttribPointer(0,3,GL.GL_FLOAT,GL.GL_FALSE,12,GL.ctypes.c_void_p(0))
		else:GL.glBindVertexArray(self._cvao);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._cvbo);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,A.nbytes,A)
		GL.glUseProgram(self.lprog);GL.glUniformMatrix4fv(self._lu[_G],1,GL.GL_FALSE,np.eye(4,dtype=np.float32));GL.glUniform4f(self._lu[_N],_C,_C,_C,.85);GL.glDisable(GL.GL_DEPTH_TEST);GL.glDrawArrays(GL.GL_LINES,0,len(A));GL.glEnable(GL.GL_DEPTH_TEST);GL.glBindVertexArray(0)
	def refresh_colors(self):
		if not self._ready or not self._vbo or self.scene is _A:return
		self.makeCurrent();GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._vbo);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,self.scene.vertices.nbytes,self.scene.vertices);GL.glBindBuffer(GL.GL_ARRAY_BUFFER,0);self.doneCurrent();self.update()
	def set_paint(self,on,radio=_A):
		self.paint_mode=bool(on)
		if radio:self.paint_radius=int(radio)
		if not self.paint_mode:self._paint_pos=_A
		self.setCursor(Qt.CrossCursor if self.paint_mode else Qt.ArrowCursor);self.update()
	def leaveEvent(self,ev):
		if self.paint_mode:self._paint_pos=_A;self.update()
		super().leaveEvent(ev)
	def _draw_sky(self,cielo):
		B=self.eye();GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glUniform1i(self._u[_Z],1);GL.glUniform3f(self._u[_i],float(B[0]),float(B[1]),float(B[2]));GL.glUniform2f(self._u[_j],*self._cielo)
		for A in cielo:GL.glUniform3f(self._u[_I],*self._offset_of(A));GL.glUniform2f(self._u[_K],*self._uv_of(A));self._draw_run((A.tex,A.start,A.count))
		GL.glUniform1i(self._u[_Z],0);GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glUniform2f(self._u[_K],_B,_B);GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND)
	def _draw_mesh_overlay(self,mvp,dibujos):
		B=dibujos
		if not self.show_mesh or not B or not self._vao:return
		GL.glUseProgram(self.lprog);GL.glUniformMatrix4fv(self._lu[_G],1,GL.GL_FALSE,mvp);GL.glBindVertexArray(self._vao);GL.glEnable(GL.GL_POLYGON_OFFSET_LINE);GL.glPolygonOffset(-_C,-_C);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE);GL.glUniform4f(self._lu[_N],.05,.05,.06,_C)
		for A in B:GL.glDrawElements(GL.GL_TRIANGLES,A.count,GL.GL_UNSIGNED_INT,GL.ctypes.c_void_p(A.start*4))
		GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL);GL.glDisable(GL.GL_POLYGON_OFFSET_LINE);GL.glEnable(GL.GL_POLYGON_OFFSET_POINT);GL.glPolygonOffset(-2.,-2.);GL.glPointSize(5.);GL.glUniform4f(self._lu[_N],.05,.05,.06,_C)
		for A in B:GL.glDrawArrays(GL.GL_POINTS,A.vert_start,A.vert_count)
		GL.glPolygonOffset(-3.,-3.);GL.glPointSize(3.);GL.glUniform4f(self._lu[_N],.95,.95,.97,_C)
		for A in B:GL.glDrawArrays(GL.GL_POINTS,A.vert_start,A.vert_count)
		GL.glPointSize(_C);GL.glDisable(GL.GL_POLYGON_OFFSET_POINT);GL.glPolygonOffset(_B,_B);GL.glBindVertexArray(0)
	def set_mesh_overlay(self,on):
		on=bool(on)
		if on!=self.show_mesh:self.show_mesh=on;self.update()
	def _draw_lote(self,lote):
		tex,C,n,D,B=lote
		if all(self._tex_de(A)==tex for A in B):self._draw_run((tex,C,n));return
		for A in B:self._draw_run((self._tex_de(A),A.start,A.count))
	def _draw_run(self,run):tex,start,count=run;A=self._textures[tex]if 0<=tex<len(self._textures)else self._white;GL.glBindTexture(GL.GL_TEXTURE_2D,A or self._white);GL.glDrawElements(GL.GL_TRIANGLES,count,GL.GL_UNSIGNED_INT,GL.ctypes.c_void_p(start*4))
	def _draw_grid(self,mvp):
		if not self._gvao:return
		GL.glUseProgram(self.lprog);GL.glUniformMatrix4fv(self._lu[_G],1,GL.GL_FALSE,mvp);GL.glUniform4f(self._lu[_N],.26,.27,.3,_C);GL.glBindVertexArray(self._gvao);GL.glDrawArrays(GL.GL_LINES,0,self._grid_count);GL.glBindVertexArray(0)
	def _draw_lines(self,mvp):
		if self._cfvao and self.show_collision and self._cf_count:GL.glUseProgram(self.lprog);GL.glUniformMatrix4fv(self._lu[_G],1,GL.GL_FALSE,mvp);GL.glUniform4f(self._lu[_N],.2,.95,.5,COLISION_ALFA);GL.glEnable(GL.GL_BLEND);GL.glBlendFunc(GL.GL_SRC_ALPHA,GL.GL_ONE_MINUS_SRC_ALPHA);GL.glDepthMask(GL.GL_FALSE);GL.glBindVertexArray(self._cfvao);GL.glDrawArrays(GL.GL_TRIANGLES,0,self._cf_count);GL.glBindVertexArray(0);GL.glDepthMask(GL.GL_TRUE);GL.glDisable(GL.GL_BLEND)
		if not self._lvao:return
		GL.glUseProgram(self.lprog);GL.glUniformMatrix4fv(self._lu[_G],1,GL.GL_FALSE,mvp);GL.glBindVertexArray(self._lvao)
		for(key,color,on)in(('coll',(.2,.95,.5,_C),self.show_collision),('lim',(.89,.37,.01,_C),self.show_limits),('sph',(.4,.55,_C,_C),self.show_spheres),('trg',(_C,.35,.85,_C),self.show_triggers),('dsub',(.3,_C,.55,_C),self.show_dsub)):
			A=self._line_ranges.get(key)
			if not on or not A:continue
			GL.glUniform4f(self._lu[_N],*color);GL.glDrawArrays(GL.GL_LINES,A[0],A[1])
		GL.glBindVertexArray(0)
	def _offset_of(self,draw):
		if not self.part_offsets:return _B,_B,_B
		return self.part_offsets.get((draw.part.group,draw.part.index),(_B,_B,_B))
	def _rango_cielo(self,sc):
		if sc is _A:return
		A=[A.radius for A in sc.draws if A.part.group==GRUPO_CIELO]
		if not A:return
		r=max(A);return r*CIELO_CERCA,r*CIELO_LEJOS
	def _uv_of(self,draw):
		if not self.anim_preview or not draw.part.anim:return _B,_B
		B,v=bma7.anim_speeds(draw.part.anim);A=UV_POR_PASO*FPS_JUEGO*self.anim_time;return SENTIDO_U*B*A,SENTIDO_V*v*A
	def _draw_marked(self,mvp):
		if not self.marked or self.scene is _A:return
		GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(self._u[_M],0);GL.glUniform1i(self._u[_J],0);GL.glUniform1i(self._u[_P],0);GL.glBindVertexArray(self._vao);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE);GL.glDisable(GL.GL_DEPTH_TEST);B=self.hidden
		for(k,color)in self.marked:
			A=self.scene.by_part.get(k)
			if A is _A or k in B:continue
			if self.focus_keys is not _A and k not in self.focus_keys:continue
			GL.glUniform4f(self._u[_H],*color);GL.glUniform3f(self._u[_I],*self._offset_of(A));GL.glDrawElements(GL.GL_TRIANGLES,A.count,GL.GL_UNSIGNED_INT,GL.ctypes.c_void_p(A.start*4))
		GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glEnable(GL.GL_DEPTH_TEST);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL);GL.glBindVertexArray(0)
	def set_marked(self,items):self.marked=list(items or[]);self.update()
	def set_part_offsets(self,mapping):self.part_offsets=dict(mapping or{});self._soup=_A;self._pick_last=_A;self.update()
	def set_focus_keys(self,keys):self.focus_keys=_A if keys is _A else set(keys);self._soup=_A;self._pick_last=_A;self.update()
	def _draw_selection(self,mvp):
		if not self.selection or not self.show_selection:return
		GL.glUseProgram(self.prog);GL.glUniformMatrix4fv(self._u[_G],1,GL.GL_FALSE,mvp);GL.glUniform1i(self._u[_M],0);GL.glUniform1i(self._u[_J],0);GL.glUniform1i(self._u[_P],0);GL.glBindVertexArray(self._vao);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_LINE);GL.glDisable(GL.GL_DEPTH_TEST)
		for A in self.selection:B=A is self.selected;GL.glUniform4f(self._u[_H],_C,.78,.1,_C)if B else GL.glUniform4f(self._u[_H],.87,.45,.05,_C);GL.glUniform3f(self._u[_I],*self._offset_of(A));GL.glDrawElements(GL.GL_TRIANGLES,A.count,GL.GL_UNSIGNED_INT,GL.ctypes.c_void_p(A.start*4))
		GL.glUniform3f(self._u[_I],_B,_B,_B);GL.glEnable(GL.GL_DEPTH_TEST);GL.glPolygonMode(GL.GL_FRONT_AND_BACK,GL.GL_FILL);GL.glBindVertexArray(0)
	def select(self,key):self.select_keys([]if key is _A else[key])
	def select_keys(self,keys):
		A=[]
		if self.scene:
			for k in keys:
				B=self.scene.by_part.get(k)
				if B is not _A:A.append(B)
		self.selection=A;self.selected=A[-1]if A else _A;self.update()
	def _forget_gl(self):self._vao=self._vbo=self._ibo=0;self._cvao=self._cvbo=0;self._vvao=self._vvbo=0;self._bar_vao=self._bar_vbo=0;self._barrier_tex=0;self._bar_dirty=_E;self._nub_vao=self._nub_vbo=0;self._nub_texs=[];self._nub_runs=[];self._nub_dirty=_E;self._part_vao=self._part_vbo=0;self._part_tex=0;self._part_dirty=_E;self._vdirty=_E;self._lvao=self._lvbo=self._gvao=self._gvbo=0;self._cfvao=self._cfvbo=0;self._cf_count=0;self._textures=[];self._rotas={};self._white=0;self._ready=_D;self._dirty=_E
	def reload_vertices(self):
		self._soup=_A;self._pick_last=_A;self.invalidar_cull()
		if not self._ready or self.scene is _A or not self._vbo:return
		self.makeCurrent();GL.glBindBuffer(GL.GL_ARRAY_BUFFER,self._vbo);GL.glBufferSubData(GL.GL_ARRAY_BUFFER,0,self.scene.vertices.nbytes,self.scene.vertices);self.doneCurrent();self.update()
	def reload_textures(self):
		if not self._ready or self.scene is _A:return
		self.makeCurrent()
		if self._textures:GL.glDeleteTextures(len(self._textures),self._textures)
		self._textures=[self._upload_texture(A)for A in self.scene.images];self._subir_rotas(self.scene);self.doneCurrent();self.update()
	def set_hidden(self,keys):self.hidden=set(keys);self.update()
	def focus_selected(self):
		if not self.selection:self.reset_view();return
		B=np.full(3,1e30,dtype=np.float64);A=np.full(3,-1e30,dtype=np.float64)
		for C in self.selection:D=np.asarray(C.center,dtype=np.float64);e=np.asarray(C.extent,dtype=np.float64)*.5;B=np.minimum(B,D-e);A=np.maximum(A,D+e)
		E=(B+A)*.5;self.target=E.astype(np.float32);self.dist=max(float(np.linalg.norm(A-E))*2.8,2e1);self._announce(_tr('Encuadrada la seleccion'));self.update()
	def reset_view(self):
		if self.scene is _A:return
		self.target=np.asarray(self.scene.focus_center,dtype=np.float32);self.dist=self.scene.focus_radius*3.;self.yaw,self.pitch=-.9,.35;self.ortho=_D;self._ortho_auto=_D;self._announce(_tr('Zona jugable'));self.update()
	def frame_all(self):
		if self.scene is _A:return
		self.target=np.asarray(self.scene.center,dtype=np.float32);self.dist=self.scene.radius*1.9;self.ortho=_D;self._ortho_auto=_D;self._announce(_tr('Escenario completo'));self.update()
	def set_view(self,name):
		A={_p:(-math.pi/2,_B),_q:(math.pi/2,_B),_r:(_B,_B),_s:(math.pi,_B),_t:(-math.pi/2,math.pi/2-.001),_u:(-math.pi/2,-math.pi/2+.001)}
		if name not in A:return
		self.yaw,self.pitch=A[name];self.ortho=_E;self._ortho_auto=_E;B={_p:'Frente',_q:'Detras',_r:'Derecha',_s:'Izquierda',_t:'Superior',_u:'Inferior'};self._announce(f"{_tr(B[name])} · {_tr("ortográfica")}");self.update()
	def _announce(self,txt):self.view_changed.emit(txt)
	def _pan(self,dx,dy):
		C,right,B=self.basis();A=max(1,self.height());ref=self._pan_ref if self._pan_ref else self.dist
		if self.ortho:k=self.dist/A
		else:k=2.*math.tan(math.radians(25.))*ref/A
		self.target=self.target-right*(dx*k)+B*(dy*k)
	def _orbit(self,dx,dy):
		if not dx and not dy:return
		self.yaw-=dx*.007;self.pitch=max(-1.55,min(1.55,self.pitch+dy*.007));self._salir_ortografica()
	def _salir_ortografica(self):
		if self.ortho and self._ortho_auto:self.ortho=_D;self._ortho_auto=_D;self._announce(_tr(_A0))
	def flip_view(self):self.yaw+=math.pi;self.pitch=-self.pitch;self._announce(_tr('Vista opuesta'));self.update()
	def _hit_at(self,x,y):A=self.pick_at(x,y);return _A if A is _A else np.asarray(A[2],dtype=np.float32)
	def _reach(self,x,y,fallback=_A):
		dist=_A
		if self.scene is not _A and self.scene.indices is not _A:
			if self._soup is _A:self._soup=picking.triangle_soup(self.scene)
			C=[A for A in self.visible_draws()if A.part.group not in GRUPOS_SIN_NAV];B=picking.candidates(self.scene,C,self.mvp(),x,y,self.width(),self.height(),self._soup);dist=float(B[0][1])if B else _A
		A=self._brush_hit(x,y)
		if A is not _A and(dist is _A or A[0]<dist):dist=A[0]
		obj=self._objeto_hit(x,y)
		if obj is not _A and(dist is _A or obj[0]<dist):dist=obj[0]
		if dist is _A:return fallback,_D
		return dist,_E
	def _ground_distance(self):A,B=self._reach(self.width()*.5,self.height()*.5);return A if B else _A
	def _cursor_ray(self,cursor):A=cursor;B,right,E=self.basis();w,C=max(1,self.width()),max(1,self.height());F=A.x()/w*2.-_C;G=_C-A.y()/C*2.;t=math.tan(math.radians(25.));D=B+right*(F*t*(w/C))+E*(G*t);n=np.linalg.norm(D);return D/n if n>1e-09 else B
	def _zoom(self,factor,cursor=_A):
		B=factor;A=cursor
		if A is _A or self.ortho:self._zoom_ortho(B,A);return
		C=self.eye();axis=C-self.target;n=np.linalg.norm(axis);axis=axis/n if n>1e-09 else np.array([0,0,1],dtype=np.float32);E=self._cursor_ray(A);D,F=self._reach(A.x(),A.y(),float(self.dist));G=C+E*(D*(_C-B));self.dist=max(.01,D*B if F else self.dist*B);self.target=G-axis*self.dist
	def _zoom_ortho(self,factor,cursor=_A):
		B=factor;A=cursor;old=self.dist;self.dist=max(.01,self.dist*B)
		if A is _A or not self.ortho:return
		I,right,E=self.basis();w,C=max(1,self.width()),max(1,self.height());F=A.x()/w*2.-_C;G=_C-A.y()/C*2.;D=old*.5;H=right*(F*D*(w/C))+E*(G*D);self.target=self.target+H*(_C-B)
	def pick_at(self,x,y):
		if self.scene is _A or self.scene.indices is _A:return
		if self._soup is _A:self._soup=picking.triangle_soup(self.scene)
		B=picking.candidates(self.scene,self.visible_draws(),self.mvp(),x,y,self.width(),self.height(),self._soup)
		if not B:self._pick_last=_A;return
		claves=[(A.part.group,A.part.index)for(A,B,C)in B];A=self._pick_last;C=0
		if A and abs(A[0]-x)<=6 and abs(A[1]-y)<=6 and A[2]in claves:C=(claves.index(A[2])+1)%len(claves)
		self._pick_last=x,y,claves[C];return B[C]
	def _moved_view(self):
		if self.camera_view:self.view_moved.emit()
		self.update()
	def camera_basis(self):A,right,B=self.basis();return self.eye(),A,B
	def look_from(self,eye,fwd,up,dist):
		C=eye;A=fwd;C=np.asarray(C,dtype=np.float32);A=np.asarray(A,dtype=np.float32);self.dist=float(max(dist,_C));self.target=C+A*self.dist;D=-A;self.pitch=math.asin(max(-_C,min(_C,float(D[2]))));self.yaw=math.atan2(float(D[1]),float(D[0]));self.roll=_B
		if up is not _A:
			base=np.cross(np.cross(A,UP),A);n=np.linalg.norm(base);B=np.asarray(up,dtype=np.float64);m=np.linalg.norm(B)
			if n>1e-06 and m>1e-06:base=base/n;B=B/m;self.roll=math.atan2(float(np.dot(np.cross(base,B),A)),float(np.dot(base,B)))
		self.update()
	def start_roll(self):
		if not self.camera_view or self._roll_mode:return _D
		self._roll_mode=_E;self._roll_base=self.roll;self._roll_ang0=self._angulo_cursor(self._last.x(),self._last.y());self._announce(_tr('Girar la vista'));return _E
	def _angulo_cursor(self,x,y):A,B=self.width()*.5,self.height()*.5;return math.atan2(y-B,x-A)
	def _roll_drag(self,x,y):
		if not self._roll_mode:return
		self.roll=self._roll_base+(self._angulo_cursor(x,y)-self._roll_ang0);self._moved_view()
	def end_roll(self,aplicar):
		if not self._roll_mode:return
		if not aplicar:self.roll=self._roll_base
		self._roll_mode=_D;self._moved_view()
	def letterbox(self):
		w,A=max(1,self.width()),max(1,self.height())
		if w/A>16/9:B=int(A*16/9);return(w-B)//2,0,B,A
		C=int(w*9/16);return 0,(A-C)//2,w,C
	def _project(self,p):
		m=self.mvp().T;v=np.append(np.asarray(p,dtype=np.float64),_C);q=m@v
		if abs(q[3])<1e-09:return
		A=q[:3]/q[3];return np.array([(A[0]*.5+.5)*self.width(),(.5-A[1]*.5)*self.height()])
	def start_transform(self,mode):
		if self.transform_pivot is _A or self._tmode is not _A:return _D
		A=self._project(self.transform_pivot)
		if A is _A:return _D
		pos=self.mapFromGlobal(QCursor.pos())
		if not self.rect().contains(pos):pos=self._last
		self._tmode=mode;self.taxis=_A;self._tnum='';self._tvalor=_B;self._tstart=np.array([pos.x(),pos.y()],dtype=np.float64),A;self.transform_update.emit(mode,self._delta(self._tstart[0]));return _E
	def set_axis(self,axis):
		if self._tmode is _A:return
		self.taxis=_A if self.taxis==axis else axis;self._emitir_transform()
	def teclado_transform(self,key,texto):
		A=texto
		if self._tmode is _A:return _D
		C=PASO_TECLA.get(self._tmode,_C)
		if key in(Qt.Key_Up,Qt.Key_Right,Qt.Key_Down,Qt.Key_Left):D=_C if key in(Qt.Key_Up,Qt.Key_Right)else-_C;self._tvalor=self._valor_actual()+D*C;self._tnum=_formato_num(self._tvalor);self._emitir_transform();return _E
		if key==Qt.Key_Backspace:self._tnum=self._tnum[:-1];self._tvalor=_leer_num(self._tnum);self._emitir_transform();return _E
		if key==Qt.Key_Minus:self._tnum=self._tnum[1:]if self._tnum.startswith('-')else'-'+self._tnum;self._tvalor=_leer_num(self._tnum);self._emitir_transform();return _E
		if A and(A.isdigit()or A in('.',',')):
			B='.'if A==','else A
			if B=='.'and'.'in self._tnum:return _E
			self._tnum+=B;self._tvalor=_leer_num(self._tnum);self._emitir_transform();return _E
		return _D
	def _valor_actual(self):
		if self._tnum:return self._tvalor
		if self._tmode==_Y:return _C
		return _B
	def texto_transform(self):
		if self._tmode is _A or not self._tnum:return''
		A={_L:' u',_T:'°',_Y:' x'}[self._tmode];return self._tnum+A
	def _emitir_transform(self):
		if self._tnum:self.transform_update.emit(self._tmode,self._valor_escrito())
		else:self.transform_update.emit(self._tmode,self._delta(self._last_np()))
	def _valor_escrito(self):
		v=self._tvalor;A=self.taxis
		if self._tmode==_L:out=[_B,_B,_B];out[0 if A is _A else A]=v;return tuple(out)
		if self._tmode==_Y:
			if A is _A:return v,v,v
			out=[_C,_C,_C];out[A]=v;return tuple(out)
		return v,2 if A is _A else A
	def _last_np(self):pos=self.mapFromGlobal(QCursor.pos());return np.array([pos.x(),pos.y()],dtype=np.float64)
	def _delta(self,now):
		B=now;start,A=self._tstart
		if self._tmode==_L:
			K,right,F=self.basis();G=self.eye();dist=float(np.linalg.norm(np.asarray(self.transform_pivot)-G));k=2.*math.tan(math.radians(25.))*max(dist,_C)/max(1,self.height());D=B-start;C=right*(D[0]*k)-F*(D[1]*k)
			if self.taxis is not _A:axis=np.zeros(3,dtype=np.float64);axis[self.taxis]=_C;C=axis*float(np.dot(C,axis))
			return tuple(float(x)for x in C)
		if self._tmode==_Y:
			E=np.linalg.norm(start-A);H=np.linalg.norm(B-A);f=max(.02,float(H/E))if E>4 else _C
			if self.taxis is _A:return f,f,f
			out=[_C,_C,_C];out[self.taxis]=f;return tuple(out)
		I=math.atan2(start[1]-A[1],start[0]-A[0]);J=math.atan2(B[1]-A[1],B[0]-A[0]);return math.degrees(I-J),2 if self.taxis is _A else self.taxis
	def cancel_transform(self,applied):
		if self._tmode is _A:return
		self._tmode=_A;self._tstart=_A;self.taxis=_A;self._tnum='';self._tvalor=_B;self.brush_xray=_D;self.show_selection=_E;self.camera_view=_D;self.transform_done.emit(applied)
	def mousePressEvent(self,ev):
		A=ev;self._last=A.pos();self.setFocus()
		if self._roll_mode:self.end_roll(A.button()==Qt.LeftButton);return
		if A.button()==Qt.RightButton:self._rc_press=A.pos()if self.dest_pick else _A
		if self.paint_mode and A.button()==Qt.LeftButton and not A.modifiers()&Qt.AltModifier and not A.modifiers()&Qt.ShiftModifier:
			if A.modifiers()&Qt.ControlModifier:self.paint_pick.emit(A.x(),A.y())
			else:self.paint_stroke.emit(A.x(),A.y(),_E)
			return
		if self._tmode is not _A:
			if A.button()==Qt.LeftButton:self.cancel_transform(_E)
			elif A.button()==Qt.RightButton:self.cancel_transform(_D)
			return
		if self.edit_mode and A.button()==Qt.LeftButton and not A.modifiers()&Qt.AltModifier:self._box_ini=A.pos();self._box_fin=_A;self._box_add=bool(A.modifiers()&Qt.ShiftModifier);self._box_kind='edit';return
		if self.agua_pick and A.button()==Qt.LeftButton and not A.modifiers()&Qt.AltModifier:self.agua_click.emit(A.x(),A.y(),bool(A.modifiers()&Qt.ShiftModifier));return
		if self.geiser_pick and A.button()==Qt.LeftButton and not A.modifiers()&Qt.AltModifier:self.geiser_click.emit(A.x(),A.y(),bool(A.modifiers()&Qt.ShiftModifier));return
		if self._sp_mode is not _A:
			if A.button()==Qt.LeftButton:self.end_spawn_edit(_E)
			elif A.button()==Qt.RightButton:self.end_spawn_edit(_D)
			return
		if self._ob_mode is not _A:
			if A.button()==Qt.LeftButton:self.end_obj_edit(_E)
			elif A.button()==Qt.RightButton:self.end_obj_edit(_D)
			return
		if self._hs_mode is not _A:self.end_hueso_edit(A.button()==Qt.LeftButton);return
		if self._lz_mode is not _A:
			if A.button()==Qt.LeftButton:self.end_luz_edit(_E)
			elif A.button()==Qt.RightButton:self.end_luz_edit(_D)
			return
		if self.normal_mode and A.button()==Qt.RightButton and not A.modifiers()&Qt.AltModifier:
			t=self.tri_at(A.x(),A.y())
			if t>=0:self.face_flip.emit(t)
			return
		if self.light_mode and A.button()==Qt.LeftButton and not A.modifiers()&Qt.AltModifier:
			if self.luz_at(A.x(),A.y())<0:self._box_ini=A.pos();self._box_fin=_A;self._box_add=bool(A.modifiers()&Qt.ShiftModifier);self._box_kind='luz';return
			k=self.luz_at(A.x(),A.y())
			if k>=0:
				if A.modifiers()&Qt.ShiftModifier:
					if k in self.luz_sels:self.luz_sels.discard(k)
					else:self.luz_sels.add(k)
				else:self.luz_sels={k}
				self._lz_ref=k if k in self.luz_sels else min(self.luz_sels)if self.luz_sels else-1;self.luz_selection.emit(self._lz_ref);self.update();return
			if self.luz_sels and not A.modifiers()&Qt.ShiftModifier:self.clear_luz_selection();self.luz_selection.emit(-1)
		if self.pose_mode and A.button()==Qt.LeftButton:
			B=self.hueso_at(A.x(),A.y())
			if B>=0:self.hueso_sel=B;self.hueso_selection.emit(B);self.update();return
		if self.objeto_pick and not self.objeto_mode and A.button()==Qt.LeftButton and not A.modifiers()&Qt.AltModifier:
			k=self.objeto_at(A.x(),A.y())
			if k>=0:self.obj_sels={k};self._ob_ref=k;self.objeto_selection.emit(k);self.update();return
			if self.obj_sels:self.obj_sels.clear();self._ob_ref=-1;self.objeto_selection.emit(-1);self.update()
		if self.objeto_mode and not self.pose_mode and A.button()==Qt.LeftButton and not A.modifiers()&Qt.AltModifier:
			k=self.objeto_at(A.x(),A.y())
			if k>=0:
				if A.modifiers()&Qt.ShiftModifier:
					if k in self.obj_sels:self.obj_sels.discard(k)
					else:self.obj_sels.add(k)
				else:self.obj_sels={k}
				self._ob_ref=k if k in self.obj_sels else min(self.obj_sels)if self.obj_sels else-1;self.objeto_selection.emit(self._ob_ref);self.update();return
			if self.obj_sels and not A.modifiers()&Qt.ShiftModifier:self.obj_sels.clear();self._ob_ref=-1;self.objeto_selection.emit(-1);self.update()
		if self.show_spawns and A.button()==Qt.LeftButton and not self.edit_mode and not A.modifiers()&Qt.AltModifier:
			k=self.spawn_at(A.x(),A.y())
			if k>=0:
				if A.modifiers()&Qt.ShiftModifier:
					if k in self.spawn_sels:self.spawn_sels.discard(k)
					else:self.spawn_sels.add(k)
				else:self.spawn_sels={k}
				self._sp_ref=k if k in self.spawn_sels else min(self.spawn_sels)if self.spawn_sels else-1;self.spawn_selection.emit(bool(self.spawn_sels));self.update();return
			if self.spawn_sels and not A.modifiers()&Qt.ShiftModifier:self.clear_spawn_selection()
		if self.force_particles and A.button()==Qt.LeftButton and not A.modifiers()&Qt.AltModifier:
			C=self.water_hit(A.x(),A.y())
			if C is not _A:self.splash_burst(C);self._water_drag=_E;self._water_last=C
			return
		if A.button()==Qt.LeftButton and not self.fly_mode and not self.light_mode and not self.solo_vista and not A.modifiers()&Qt.AltModifier:self._box_ini=A.pos();self._box_fin=_A;self._box_add=bool(A.modifiers()&Qt.ShiftModifier)and not self.seleccion_simple;self._box_kind='pick'
		if A.buttons()&(Qt.MiddleButton|Qt.RightButton)or A.buttons()&Qt.LeftButton and A.modifiers()&Qt.AltModifier:
			E,D=self._reach(A.x(),A.y())
			if not D:E,D=self._reach(self.width()*.5,self.height()*.5)
			self._pan_ref=E if D else _A
	def mouseReleaseEvent(self,ev):
		A=ev
		if A.button()==Qt.LeftButton and self._box_ini is not _A:
			B,fin,C,kind=self._box_ini,self._box_fin,self._box_add,self._box_kind;self._box_ini=self._box_fin=self._box_kind=_A;self.update()
			if fin is _A:
				if kind=='edit':self.edit_click.emit(B.x(),B.y(),C)
				elif kind=='pick':self._pick_click(B.x(),B.y(),C)
			else:self.box_select.emit(min(B.x(),fin.x()),min(B.y(),fin.y()),max(B.x(),fin.x()),max(B.y(),fin.y()),C)
			return
		if A.button()==Qt.RightButton and self._rc_press is not _A:
			E=abs(A.x()-self._rc_press.x())<=3 and abs(A.y()-self._rc_press.y())<=3;self._rc_press=_A
			if E:D=self.pick_at(A.x(),A.y());self.dest_picked.emit(_A if D is _A else(D[0].part.group,D[0].part.index))
		if A.button()==Qt.LeftButton:self._water_drag=_D;self._water_last=_A
		if self.paint_mode and A.button()==Qt.LeftButton:self.paint_end.emit()
		if not A.buttons():self._pan_ref=_A
	def mouseMoveEvent(self,ev):
		A=ev
		if self._roll_mode:self._roll_drag(A.x(),A.y());self._last=A.pos();return
		if self._tmode is not _A:
			if not self._tnum:self.transform_update.emit(self._tmode,self._delta(np.array([A.x(),A.y()],dtype=np.float64)))
			return
		B=A.buttons();self._hover=A.pos()
		if self._box_ini is not _A and B&Qt.LeftButton:
			if self._box_fin is not _A or abs(A.x()-self._box_ini.x())>4 or abs(A.y()-self._box_ini.y())>4:self._box_fin=A.pos();self.update()
			return
		if self._sp_mode is not _A:self._spawn_drag(A.x(),A.y());self._last=A.pos();return
		if self._ob_mode is not _A:self._obj_drag(A.x(),A.y());self._last=A.pos();return
		if self._hs_mode is not _A:self._hueso_drag(A.x(),A.y());self._last=A.pos();return
		if self._lz_mode is not _A:self._luz_drag(A.x(),A.y());self._last=A.pos();return
		if self._water_drag and B&Qt.LeftButton:
			C=self.water_hit(A.x(),A.y())
			if C is not _A:
				D=self._water_last;G=self._tam_gota()*.35
				if D is _A or np.linalg.norm(C-D)>G:self.splash_trail(C,_A if D is _A else C-D);self._water_last=C
			self._last=A.pos();return
		if self.paint_mode:
			self._paint_pos=A.pos();self.update()
			if B&Qt.LeftButton and not A.modifiers()&Qt.AltModifier and not A.modifiers()&Qt.ControlModifier and not A.modifiers()&Qt.ShiftModifier:self._last=A.pos();self.paint_stroke.emit(A.x(),A.y(),_D);return
		if not B:self._last=A.pos();return
		dx=A.x()-self._last.x();E=A.y()-self._last.y();self._last=A.pos();F=A.modifiers();H=bool(B&Qt.LeftButton)and bool(F&Qt.AltModifier)
		if B&Qt.MiddleButton or H:
			if F&Qt.ShiftModifier:self._pan(dx,E)
			elif F&Qt.ControlModifier:self._zoom(.99**-E)
			else:self._orbit(dx,E)
		elif B&Qt.RightButton:self._pan(dx,E)
		else:return
		self._moved_view()
	def wheelEvent(self,ev):
		step=ev.angleDelta().y()/12e1
		if self.paint_mode and ev.modifiers()&Qt.ControlModifier:self.paint_radius=int(max(6,min(400,self.paint_radius+step*6)));self.paint_radius_changed.emit(self.paint_radius);self.update();return
		self._zoom(.88**step,ev.pos());self._moved_view()
	def keyPressEvent(self,ev):
		A=ev;k=A.key()
		if self._lz_mode is not _A:
			if k==Qt.Key_Escape:self.end_luz_edit(_D)
			elif k in(Qt.Key_Return,Qt.Key_Enter):self.end_luz_edit(_E)
			elif k in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):self.set_luz_eje({Qt.Key_X:'x',Qt.Key_Y:'y',Qt.Key_Z:'z'}[k])
			return
		if self.light_mode:
			if k in(Qt.Key_G,Qt.Key_R)and self.luz_sels:self.start_luz_edit(_L if k==Qt.Key_G else _T);return
			if k==Qt.Key_Escape and self.luz_sels:self.clear_luz_selection();self.luz_selection.emit(-1);return
			if k in(Qt.Key_A,Qt.Key_S):return
		if self._sp_mode is not _A:
			if k==Qt.Key_Escape:self.end_spawn_edit(_D)
			elif k in(Qt.Key_Return,Qt.Key_Enter):self.end_spawn_edit(_E)
			return
		if self._hs_mode is not _A:
			if k==Qt.Key_Escape:self.end_hueso_edit(_D)
			elif k in(Qt.Key_Return,Qt.Key_Enter):self.end_hueso_edit(_E)
			elif k in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):self.set_hueso_eje({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[k])
			return
		if self._ob_mode is not _A:
			if k==Qt.Key_Escape:self.end_obj_edit(_D)
			elif k in(Qt.Key_Return,Qt.Key_Enter):self.end_obj_edit(_E)
			elif k in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z)and self._ob_mode==_L:self.set_obj_eje({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[k])
			return
		if self.objeto_mode and self.obj_sels and k in(Qt.Key_G,Qt.Key_R):
			if self.pose_mode:self.start_hueso_edit(_L if k==Qt.Key_G else _T)
			else:self.start_obj_edit(_L if k==Qt.Key_G else _T)
			return
		if self.pose_mode and k==Qt.Key_I:self.clave_requested.emit();return
		if self.objeto_mode and k==Qt.Key_Tab:self.set_pose_mode(not self.pose_mode);return
		if self.objeto_mode and k==Qt.Key_Space:self.set_obj_play(not self.obj_play);return
		if self.objeto_mode and k in(Qt.Key_A,Qt.Key_S,Qt.Key_H):return
		if self.objeto_mode and k==Qt.Key_Escape and self.obj_sels:self.obj_sels.clear();self._ob_ref=-1;self.objeto_selection.emit(-1);self.update();return
		if self.show_spawns and self.spawn_sels and not self.edit_mode and k in(Qt.Key_G,Qt.Key_R):self.start_spawn_edit(_L if k==Qt.Key_G else _T);return
		if self._tmode is not _A:
			if k==Qt.Key_Escape:self.cancel_transform(_D)
			elif k in(Qt.Key_Return,Qt.Key_Enter):self.cancel_transform(_E)
			elif k in(Qt.Key_X,Qt.Key_Y,Qt.Key_Z):self.set_axis({Qt.Key_X:0,Qt.Key_Y:1,Qt.Key_Z:2}[k])
			return
		if self.edit_mode and k in(Qt.Key_G,Qt.Key_S,Qt.Key_R):self.start_transform({Qt.Key_G:_L,Qt.Key_S:_Y,Qt.Key_R:_T}[k]);return
		D=bool(A.modifiers()&Qt.ControlModifier);B=bool(A.modifiers()&Qt.KeypadModifier);C={Qt.Key_1:(_p,_q),Qt.Key_3:(_r,_s),Qt.Key_7:(_t,_u)}
		if k in C and B:self.set_view(C[k][1 if D else 0])
		elif k==Qt.Key_5 and B:self.ortho=not self.ortho;self._ortho_auto=_D;self._announce(_tr('Ortográfica')if self.ortho else _tr(_A0));self.update()
		elif k==Qt.Key_9 and B:self.flip_view()
		elif k in(Qt.Key_Period,Qt.Key_Comma):self.focus_selected()
		elif k==Qt.Key_Home:
			if A.modifiers()&Qt.ShiftModifier:self.frame_all()
			else:self.reset_view()
		elif k==Qt.Key_V and not self.edit_mode:self.set_fly(not self.fly_mode)
		elif k==Qt.Key_A and not self.edit_mode and not self.fly_mode:self.select_all_requested.emit()
		elif k==Qt.Key_H:
			if A.modifiers()&Qt.AltModifier:self.unhide_requested.emit()
			elif self.selected is not _A:self.hide_requested.emit((self.selected.part.group,self.selected.part.index))
		elif k in(Qt.Key_Ccedilla,Qt.Key_Slash)or A.text()in('ç','Ç'):self.isolate_requested.emit(_A if self.selected is _A else(self.selected.part.group,self.selected.part.index))
		if self.fly_mode:self._keys.add(k)
	def keyReleaseEvent(self,ev):self._keys.discard(ev.key())
	def fly_speed(self):ref=self._probe if self._probe else self.dist;A=self.scene.radius if self.scene else 1e3;return max(min(ref*.02,A*.05),A*.0006)
	def set_fly(self,on):
		on=bool(on)and not self.edit_mode
		if on==self.fly_mode:return
		self.fly_mode=on;self._keys.clear();self._probe=_A;self._announce(_tr('Modo vuelo')if on else'Modo seleccion');self.fly_changed.emit(on);self.update()
	def _tick(self):
		B=time.monotonic();dt=min(.25,max(_B,B-self._anim_clock));self._anim_clock=B;D=bool(self._part_info and self._part_info.get(_c)and(self.show_particles or self.force_particles)or self._splash or self._nubes and self.show_clouds and self.anim_preview and self._nubes_anim[1]or self._agua and self.show_agua and self.anim_preview or self._geiser and self.show_geiser and self.anim_preview or self._anim_map and self.show_anim_tex or self._objetos and self.show_objetos and self.anim_preview)
		if(self._anim_any and self.anim_preview or D)and self.isVisible():
			self.anim_time+=dt
			if self._objetos and self.show_objetos and self.anim_preview and self.obj_play:
				self.obj_tiempo+=dt
				if self.objeto_mode and self._ob_ref>=0:self.objeto_frame.emit(self.obj_frame_de(self._ob_ref))
			self.update()
		if not self.fly_mode or not self._keys or not self.isVisible()or self.edit_mode:return
		A=np.zeros(3,dtype=np.float32);C,right,F=self.basis()
		for(key,E)in((Qt.Key_W,C),(Qt.Key_S,-C),(Qt.Key_D,right),(Qt.Key_A,-right),(Qt.Key_Space,UP),(Qt.Key_C,-UP)):
			if key in self._keys:A=A+E
		n=np.linalg.norm(A)
		if n<1e-06:self._probe=_A;return
		self._frames=getattr(self,'_frames',0)+1
		if self._frames%12==1:self._probe=self._ground_distance()
		speed=self.fly_speed()
		if Qt.Key_Shift in self._keys:speed*=3.5
		if Qt.Key_Control in self._keys:speed*=.25
		self.target=self.target+A/n*speed;self.update()
