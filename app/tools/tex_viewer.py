_a='Importar PNG'
_Z='<IIIIII'
_Y='texture index out of range'
_X='width and height must be powers of two'
_W='PNG (*.png)'
_V='<IIII'
_U='<II'
_T='idx_sz'
_S='idx'
_R='error'
_Q='pal'
_P='RGBA'
_O='pal_off'
_N='idx_off'
_M='.atex'
_L='png'
_K='bpp'
_J='.rhg'
_I='pal_sz'
_H='index'
_G='h'
_F=True
_E='<I'
_D='img'
_C=False
_B='w'
_A=None
import os,struct
from PIL import Image,ImageDraw,ImageFont
from PyQt5.QtCore import Qt,QSize,QThread,pyqtSignal
from PyQt5.QtGui import QIcon,QImage,QPixmap,QPainter,QColor,QFont
from PyQt5.QtWidgets import QDialog,QFileDialog,QHBoxLayout,QInputDialog,QLabel,QMessageBox,QPushButton,QScrollArea,QVBoxLayout,QWidget
try:from..ui import rutas
except ImportError:
	class rutas:
		_last={}
		@staticmethod
		def inicial(kind,name=''):A=rutas._last.get(kind,'');return os.path.join(A,name)if name else A
		@staticmethod
		def recordar(kind,path):A=path;rutas._last[kind]=A if os.path.isdir(A)else os.path.dirname(A)
try:from..core.idioma import t as _tr
except ImportError:
	def _tr(s):return s
_THUMB=52
_TEX_EXTS={_M,_J}
def _pil_to_qpixmap(img):A=img.convert(_P);data=A.tobytes('raw',_P);B=QImage(data,A.width,A.height,QImage.Format_RGBA8888);return QPixmap.fromImage(B)
def _checker(size):
	B,C=8,Image.new(_P,(size,size))
	for D in range(size):
		for E in range(size):A=200 if(E//B+D//B)%2==0 else 160;C.putpixel((E,D),(A,A,A,255))
	return C
def _thumbnail(img,index,size=_THUMB):
	E=_checker(size);A=img.copy();F=min(size/A.width,size/A.height);H=max(1,round(A.width*F));I=max(1,round(A.height*F));A=A.resize((H,I),Image.NEAREST);E.paste(A,((size-A.width)//2,(size-A.height)//2),A);J=_pil_to_qpixmap(E);C=QPixmap(size,size);C.fill(Qt.transparent);B=QPainter(C);B.drawPixmap(0,0,J);D=QFont();D.setPointSize(8);D.setBold(_F);B.setFont(D);G=str(index)
	for(K,L)in[(-1,0),(1,0),(0,-1),(0,1)]:B.setPen(QColor(0,0,0,220));B.drawText(size-14+K,0+L,14,12,Qt.AlignRight|Qt.AlignTop,G)
	B.setPen(QColor(255,255,255,255));B.drawText(size-14,0,14,12,Qt.AlignRight|Qt.AlignTop,G);B.end();return C
def _render(index_bytes,pal_bytes,w,h,psp_alpha,bpp=8):
	E=index_bytes;B=pal_bytes;K=2 if psp_alpha else 1;C=[(B[A*4],B[A*4+1],B[A*4+2],min(255,B[A*4+3]*K))for A in range(len(B)//4)]
	if not C:raise ValueError('empty palette')
	A=w//2 if bpp==4 else w
	if A==0 or h==0:raise ValueError(f"invalid dimensions {w}x{h}")
	if len(E)<A*h:raise ValueError(f"index too short: {len(E)} < {A*h}")
	D=[(0,0,0,0)]*(w*h)
	def F(n,y,xb):
		A=E[n]
		if bpp==4:B=xb*2;D[y*w+B]=C[A&15];D[y*w+B+1]=C[A>>4&15]
		else:D[y*w+xb]=C[A%len(C)]
	if A%16!=0 or h%8!=0:
		for G in range(h):
			for H in range(A):F(G*A+H,G,H)
	else:
		I=0
		for L in range(0,h,8):
			for M in range(0,A,16):
				for N in range(8):
					for O in range(16):F(I,L+N,M+O);I+=1
	J=Image.new(_P,(w,h));J.putdata(D);return J
def _encode(img_rgba,n_colors,bpp,psp_alpha):
	B=n_colors;A=img_rgba
	try:from..core.textures import encode as C
	except ImportError:return _encode_local(A,B,bpp,psp_alpha)
	return C(A,B,bpp,psp_alpha)
def _encode_local(img_rgba,n_colors,bpp,psp_alpha):
	E=img_rgba;B=n_colors;K,O=E.size;L=E.quantize(colors=B,method=Image.Quantize.FASTOCTREE,dither=0);P=L.getpalette();D=list(L.getdata());M,F=[0]*B,[0]*B
	for(G,A)in zip(D,E.getdata()):
		if G<B:M[G]+=A[3]*128//255 if psp_alpha else A[3];F[G]+=1
	N=bytearray()
	for C in range(B):N+=bytes((P[C*3:C*3+3]+[0,0,0])[:3]+[M[C]//F[C]if F[C]else 0])
	H=32 if bpp==4 else 16;I=bytearray()
	for Q in range(0,O,8):
		for R in range(0,K,H):
			for S in range(8):
				J=(Q+S)*K+R
				if bpp==4:
					for A in range(0,H,2):I.append(D[J+A]&15|(D[J+A+1]&15)<<4)
				else:
					for A in range(H):I.append(D[J+A]%B)
	return bytes(I),bytes(N)
def _is_swizzled(w,h,bpp):A=w//2 if bpp==4 else w;return A%16==0 and h%8==0
def _inject_atex(file_data,tex_meta,img_rgba):
	B=img_rgba;A=tex_meta;C,D=A[_B],A[_G]
	if B.size!=(C,D):raise ValueError(f"Size mismatch: expected {C}×{D}, got {B.size[0]}×{B.size[1]}")
	E=A[_I]//4;F=A.get(_K)or(4 if 0<E<=16 else 8)
	if not _is_swizzled(C,D,F):raise ValueError(f"{C}×{D} is stored unswizzled; writing it back is not supported yet")
	G,H=_encode(B,E,F,psp_alpha=_F);data=bytearray(file_data);I=A[_N];J=A[_O];data[I:I+len(G)]=G;data[J:J+len(H)]=H;return bytes(data)
def _append_atex_texture(file_data,img_rgba,n_colors):
	I=img_rgba;E=n_colors;A,B=I.size;F=4 if E<=16 else 8
	if A&A-1 or B&B-1:raise ValueError(_X)
	if not _is_swizzled(A,B,F):raise ValueError(f"minimum texture size is {32 if F==4 else 16}x8 for {E} colors")
	P,Q=A.bit_length()-1,B.bit_length()-1;data=bytearray(file_data);count=struct.unpack_from(_E,data,0)[0];C=struct.unpack_from(_E,data,4)[0]*4
	if count==0 or C>=len(data):raise ValueError('invalid atex file')
	G,J=_encode(I,E,F,psp_alpha=_F);H=96
	for R in range(count):K=C+R*96;S,T=struct.unpack_from(_U,data,K);struct.pack_into(_U,data,K,S+H//4,T+H//4)
	L=C+(count-1)*96;D=bytearray(data[L:L+96]);M=len(data)+H;U=M+len(G);struct.pack_into(_V,D,0,M//4,U//4,len(G),len(J));D[40]=Q;D[41]=P;N=C+count*96;O=bytearray(data[:N])+D+bytearray(data[N:])+G+J;struct.pack_into(_E,O,0,count+1);return bytes(O)
def _replace_atex_texture(file_data,index,img_rgba,n_colors):
	M=img_rgba;I=n_colors;D,E=M.size;J=4 if I<=16 else 8
	if D&D-1 or E&E-1:raise ValueError(_X)
	if not _is_swizzled(D,E,J):raise ValueError(f"minimum texture size is {32 if J==4 else 16}x8 for {I} colors")
	P,Q=D.bit_length()-1,E.bit_length()-1;data=bytearray(file_data);count=struct.unpack_from(_E,data,0)[0];A=struct.unpack_from(_E,data,4)[0]*4
	if not 0<=index<count:raise ValueError(_Y)
	F=[]
	for K in range(count):L=A+K*96;R,S,T,U=struct.unpack_from(_V,data,L);B,C=R*4,S*4;F.append((bytes(data[B:B+T]),bytes(data[C:C+U])))
	V,W=_encode(M,I,J,psp_alpha=_F);F[index]=V,W;N=A+count*96
	for(K,(G,H))in enumerate(F):L=A+K*96;B=N;C=B+len(G);N=C+len(H);struct.pack_into(_V,data,L,B//4,C//4,len(G),len(H))
	data[A+index*96+40]=Q;data[A+index*96+41]=P;O=bytearray(data[:A+count*96])
	for(G,H)in F:O+=G+H
	return bytes(O)
def _inject_rhg(file_data,tex_meta,img_rgba):
	B=img_rgba;A=tex_meta;C,D=A[_B],A[_G]
	if B.size!=(C,D):raise ValueError(f"Size mismatch: expected {C}×{D}, got {B.size[0]}×{B.size[1]}")
	E=A[_I]//4;F=4 if E<=16 else 8
	if not _is_swizzled(C,D,F):raise ValueError(f"{C}×{D} is stored unswizzled; writing it back is not supported yet")
	G,H=_encode(B,E,F,psp_alpha=_C);data=bytearray(file_data);I=A[_N];J=A[_O];data[I:I+len(G)]=G;data[J:J+len(H)]=H;return bytes(data)
def _rhg_entries(file_data):
	B=file_data;C=parse_rhg(B)
	if not C:raise ValueError('invalid or unsupported rhg file')
	D=[]
	for A in C:D.append({_B:A[_B],_G:A[_G],_K:4 if A[_I]//4<=16 else 8,_S:B[A[_N]:A[_N]+A[_T]],_Q:B[A[_O]:A[_O]+A[_I]]})
	return D
def _build_rhg(header_src,entries):
	D=b'\x00';B=entries;count=len(B);E=bytearray()
	for(C,A)in enumerate(B):E+=struct.pack('<10I',0,C,C,0,0,0,1,C+1,C+1,0)
	while len(E)%16:E+=D*4
	F=bytearray()
	for A in B:fmt=17 if A[_K]==8 else 18;K=A[_B]if A[_K]==8 else A[_B]//2;F+=struct.pack('<9I',2,fmt,A[_B],A[_G],0,len(A[_S]),K,0,0)
	while len(F)%16:F+=D*4
	H=bytearray()
	for A in B:L=len(A[_Q])//4;H+=struct.pack('<6I',20,0,len(A[_Q]),L,2,0);H+=D*8
	M=b''.join(A[_S]for A in B);I=bytearray()
	for(C,A)in enumerate(B):
		I+=A[_Q]
		if A[_K]==4 and C<count-1:I+=D*64
	G=bytearray(header_src[:48]);struct.pack_into(_E,G,20,count);struct.pack_into(_E,G,28,count);struct.pack_into(_E,G,36,count);J=bytearray(G)+E+F+H
	while len(J)%128:J+=D*16
	return bytes(J)+M+bytes(I)
def _rhg_check_dims(w,h,n_colors):
	A=4 if n_colors<=16 else 8;B=32 if A==4 else 16
	if w%B!=0 or h%8!=0:raise ValueError(f"width must be a multiple of {B} and height a multiple of 8")
	return A
def _append_rhg_texture(file_data,img_rgba,n_colors):C=n_colors;B=img_rgba;A=file_data;D,E=B.size;F=_rhg_check_dims(D,E,C);G=_rhg_entries(A);H,I=_encode(B,C,F,psp_alpha=_C);G.append({_B:D,_G:E,_K:F,_S:H,_Q:I});return _build_rhg(A,G)
def _replace_rhg_texture(file_data,index,img_rgba,n_colors):
	D=n_colors;C=img_rgba;B=file_data;E,F=C.size;G=_rhg_check_dims(E,F,D);A=_rhg_entries(B)
	if not 0<=index<len(A):raise ValueError(_Y)
	H,I=_encode(C,D,G,psp_alpha=_C);A[index]={_B:E,_G:F,_K:G,_S:H,_Q:I};return _build_rhg(B,A)
def parse_atex(data):
	if len(data)<8:return[]
	count=struct.unpack_from(_E,data,0)[0];K=struct.unpack_from(_E,data,4)[0]*4
	if count==0 or count>512 or K>=len(data):return[]
	L=[]
	for M in range(count):
		A=K+M*96
		if A+48>len(data):break
		B=struct.unpack_from(_Z,data,A);G,H,C,D=B[0]*4,B[1]*4,B[2],B[3];N=data[A+40];O=data[A+41];E,F=1<<O,1<<N;P=D//4;I=4 if 0<P<=16 else 8
		if E*F and C*8==E*F:I=8
		J={_H:M,_B:E,_G:F,_K:I,_T:C,_I:D,_N:G,_O:H,_D:_A,_R:_A}
		try:
			if C==0 or D==0:raise ValueError('entry has no pixel or palette data')
			J[_D]=_render(data[G:G+C],data[H:H+D],E,F,_F,I)
		except Exception as Q:J[_R]=str(Q)
		L.append(J)
	return L
def _rhg_align(n,a):return(n+a-1)//a*a
def parse_rhg(data):
	if len(data)<48 or data[:4]!=b'RHG\x00':return[]
	try:F=struct.unpack_from(_E,data,20)[0];G=struct.unpack_from(_E,data,28)[0];K=struct.unpack_from(_E,data,36)[0]
	except struct.error:return[]
	Q=F+G+K
	if F==0 or Q>65535:return[]
	R=48;S=[]
	for A in range(F):
		B=R+A*40
		if B+12>len(data):return[]
		C,D=struct.unpack_from(_U,data,B+4);S.append((C,D))
	T=R+_rhg_align(F*40,16);U=[];V=[];E=0
	for A in range(G):
		B=T+A*36
		if B+24>len(data):return[]
		g,h,I,J,i,W=struct.unpack_from(_Z,data,B);U.append((I,J,W));V.append(E);E+=W
	b=T+_rhg_align(G*36,16);X=[];Y=[]
	for A in range(K):
		B=b+A*32
		if B+16>len(data):return[]
		c,H=struct.unpack_from(_U,data,B+8);X.append(H);Y.append(E);d=A+F+G==Q-1
		if H==16 and not d:E+=128
		else:E+=c
	L=len(data)-E
	if L<0:return[]
	M=[]
	for(A,(C,D))in enumerate(S):
		if not 0<=C<G or not 0<=D<K:M.append({_H:A,_B:0,_G:0,_T:0,_I:0,_N:0,_O:0,_D:_A,_R:'invalid dat/pal index'});continue
		I,J,Z=U[C];H=X[D];a=H*4;e=4 if H<=16 else 8;N=L+V[C];O=L+Y[D];P={_H:A,_B:I,_G:J,_T:Z,_I:a,_N:N,_O:O,_D:_A,_R:_A,'dat_idx':C,'pal_idx':D}
		try:P[_D]=_render(data[N:N+Z],data[O:O+a],I,J,_C,e)
		except Exception as f:P[_R]=str(f)
		M.append(P)
	return M
class _LoadWorker(QThread):
	finished=pyqtSignal(list,str)
	def __init__(A,path):super().__init__();A.path=path
	def run(A):
		try:data=open(A.path,'rb').read();ext=os.path.splitext(A.path)[1].lower();B=parse_rhg(data)if ext==_J else parse_atex(data);A.finished.emit(B,'')
		except Exception as C:A.finished.emit([],str(C))
class _ThumbBtn(QPushButton):
	def __init__(A,px,index,parent=_A):super().__init__(parent);A.setCheckable(_F);A.setFixedSize(_THUMB+8,_THUMB+8);A.setIconSize(QSize(_THUMB,_THUMB));A.setIcon(QIcon(px));A.setStyleSheet('\n            QPushButton { border: 2px solid transparent; border-radius: 4px; padding: 1px; background: transparent; }\n            QPushButton:hover { border-color: #6699ff; }\n            QPushButton:checked { border-color: #ffffff; background: rgba(100,150,255,40); }\n        ')
class TexViewer(QDialog):
	def __init__(A,path=_A,parent=_A):
		super().__init__(parent);A.setWindowFlags(A.windowFlags()&~Qt.WindowContextHelpButtonHint);A.setWindowTitle(_tr('Visor de texturas'));A.setFixedWidth(430);A.setMinimumHeight(520);A._textures=[];A._current=-1;A._worker=_A;A._file_path=_A;A._file_data=_A;A._file_ext=_A;A._thumb_btns=[];A._pil_px=_A;A._build_ui();A.setAcceptDrops(_F);from PyQt5.QtWidgets import QApplication as B;B.instance().installEventFilter(A)
		if path:A._load(path)
	def resizeEvent(A,event):
		super().resizeEvent(event)
		if A._pil_px and not A._pil_px.isNull():B=A._preview_container.size();C=max(B.width()-8,100);D=max(B.height()-8,100);A._preview.setPixmap(A._pil_px.scaled(C,D,Qt.KeepAspectRatio,Qt.FastTransformation))
	def dragEnterEvent(B,event):
		A=event
		if A.mimeData().hasUrls():
			C=A.mimeData().urls()[0].toLocalFile();ext=os.path.splitext(C)[1].lower()
			if ext in(_M,_J):A.acceptProposedAction();return
			if ext=='.png'and B._current>=0:A.acceptProposedAction();return
		A.ignore()
	def dropEvent(A,event):
		B=event.mimeData().urls()[0].toLocalFile();ext=os.path.splitext(B)[1].lower()
		if ext in(_M,_J):A._load(B)
		elif ext=='.png'and A._current>=0:A._do_import(B)
	def eventFilter(A,obj,event):
		B=event;from PyQt5.QtCore import QEvent as C
		if B.type()==C.KeyPress and A._textures and A.isVisible():
			if B.key()==Qt.Key_Left:A._select(max(0,A._current-1));return _F
			elif B.key()==Qt.Key_Right:A._select(min(len(A._textures)-1,A._current+1));return _F
		return super().eventFilter(obj,B)
	def closeEvent(A,event):from PyQt5.QtWidgets import QApplication as B;B.instance().removeEventFilter(A);super().closeEvent(event)
	def _build_ui(A):B=QVBoxLayout(A);B.setContentsMargins(8,8,8,8);B.setSpacing(6);A._file_lbl=QLabel(_tr('Ningún archivo cargado'));A._file_lbl.setAlignment(Qt.AlignCenter);B.addWidget(A._file_lbl);C=QScrollArea();C.setFixedHeight(_THUMB+40);C.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded);C.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff);C.setWidgetResizable(_F);E=QWidget();A._thumb_row=QHBoxLayout(E);A._thumb_row.setContentsMargins(4,2,4,2);A._thumb_row.setSpacing(3);A._thumb_row.setAlignment(Qt.AlignLeft|Qt.AlignVCenter);C.setWidget(E);B.addWidget(C);from PyQt5.QtWidgets import QSizePolicy as F;A._preview_container=QWidget();A._preview_container.setMinimumHeight(200);G=QVBoxLayout(A._preview_container);G.setContentsMargins(0,0,0,0);A._preview=QLabel(_tr('Suelta aquí un archivo .atex o .rhg'));A._preview.setAlignment(Qt.AlignCenter);A._preview.setSizePolicy(F.Ignored,F.Ignored);G.addWidget(A._preview);B.addWidget(A._preview_container,1);A._info_lbl=QLabel();A._info_lbl.setAlignment(Qt.AlignCenter);B.addWidget(A._info_lbl);D=QHBoxLayout();A._btn_export=QPushButton(_tr('Exportar PNG'));A._btn_export.setEnabled(_C);A._btn_export.clicked.connect(A._export_current);A._btn_export_all=QPushButton(_tr('Exportar todo'));A._btn_export_all.setEnabled(_C);A._btn_export_all.clicked.connect(A._export_all);A._btn_import=QPushButton(_tr(_a));A._btn_import.setEnabled(_C);A._btn_import.clicked.connect(A._import_dialog);A._btn_add=QPushButton(_tr('Añadir textura'));A._btn_add.setEnabled(_C);A._btn_add.clicked.connect(A._add_texture_dialog);D.addWidget(A._btn_export);D.addWidget(A._btn_export_all);D.addWidget(A._btn_import);D.addWidget(A._btn_add);B.addLayout(D)
	def _load(A,path):
		B=path;A._file_path=B;A._file_ext=os.path.splitext(B)[1].lower();A._file_data=open(B,'rb').read();A._textures=[];A._current=-1;A._thumb_btns=[];A._btn_export.setEnabled(_C);A._btn_export_all.setEnabled(_C);A._btn_import.setEnabled(_C);A._btn_add.setEnabled(_C);A._preview.setPixmap(QPixmap());A._preview.setText(_tr('Cargando…'));A._info_lbl.setText('');A._file_lbl.setText(os.path.basename(B))
		while A._thumb_row.count():
			C=A._thumb_row.takeAt(0).widget()
			if C:C.deleteLater()
		A._worker=_LoadWorker(B);A._worker.finished.connect(A._on_loaded);A._worker.start()
	def _on_loaded(A,textures,error):
		E=error;D=textures
		if E:A._preview.setText(_tr('Error: {0}').format(E));return
		if not D:A._preview.setText(_tr('No se encontraron texturas.'));return
		A._textures=D
		for(F,B)in enumerate(D):
			if B[_D]:G=_thumbnail(B[_D],B[_H]);C=_ThumbBtn(G,B[_H])
			else:C=_ThumbBtn(QPixmap(),B[_H]);C.setText(_tr('✗'))
			C.clicked.connect(lambda _,r=F:A._select(r));A._thumb_btns.append(C);A._thumb_row.addWidget(C)
		H=sum(1 for A in D if A[_D]);A._btn_export_all.setEnabled(H>0);A._btn_add.setEnabled(A._file_ext in(_M,_J));A._select(0)
	def _select(A,row):
		C=row
		for(G,H)in enumerate(A._thumb_btns):H.setChecked(G==C)
		A._current=C
		if not 0<=C<len(A._textures):return
		B=A._textures[C]
		if B[_D]is _A:A._preview.setPixmap(QPixmap());A._preview.setText(_tr('⚠ {0}').format(B.get(_R,'render error')));A._info_lbl.setText('');A._btn_export.setEnabled(_C);A._btn_import.setEnabled(_C);return
		D=B[_D];E=_pil_to_qpixmap(D);I,J=D.width,D.height;F=A._preview_container.size();K=max(F.width()-8,100);L=max(F.height()-8,100);A._pil_px=E;A._preview.setPixmap(E.scaled(K,L,Qt.KeepAspectRatio,Qt.FastTransformation));A._preview.setText('');A._info_lbl.setText(_tr('{0}×{1}px  │  idx {2:,}B  │  pal {3} colors').format(I,J,B[_T],B[_I]//4));A._btn_export.setEnabled(_F);A._btn_import.setEnabled(_F)
	def _import_dialog(B):
		A,C=QFileDialog.getOpenFileName(B,_tr(_a),rutas.inicial(_L),_tr(_W))
		if A:rutas.recordar(_L,A);B._do_import(A)
	def _do_import(A,png_path):
		H='Import error'
		if not 0<=A._current<len(A._textures):return
		B=A._textures[A._current]
		try:F=Image.open(png_path).convert(_P)
		except Exception as C:QMessageBox.critical(A,H,f"Cannot open image:\n{C}");return
		K=F.size==(B[_B],B[_G])
		if K:
			G=B[_I]//4
			try:
				if A._file_ext==_J:I=_inject_rhg(A._file_data,B,F)
				else:I=_inject_atex(A._file_data,B,F)
			except Exception as C:QMessageBox.critical(A,H,str(C));return
		else:
			D,E=F.size
			if A._file_ext==_M and(D&D-1 or E&E-1 or D<16 or E<8):QMessageBox.critical(A,H,f"Invalid size {D}×{E}. Width and height must be powers of two (min 16×8).");return
			L=B[_I]//4;G,M=QInputDialog.getInt(A,'Resize texture',f"Texture #{B[_H]} will be resized from {B[_B]}×{B[_G]} to {D}×{E}.\nNumber of palette colors (2-256):",L,2,256)
			if not M:return
			J=32 if G<=16 else 16
			if D%J!=0 or E%8!=0:QMessageBox.critical(A,H,f"Invalid size {D}×{E} for {G} colors. Width must be a multiple of {J} and height a multiple of 8.");return
			try:
				if A._file_ext==_J:I=_replace_rhg_texture(A._file_data,B[_H],F,G)
				else:I=_replace_atex_texture(A._file_data,B[_H],F,G)
			except Exception as C:QMessageBox.critical(A,H,str(C));return
		try:
			with open(A._file_path,'wb')as N:N.write(I)
		except Exception as C:QMessageBox.critical(A,H,f"Cannot write file:\n{C}");return
		A._file_data=I;QMessageBox.information(A,'Import OK',f"Texture #{B[_H]} imported and quantized to {G} colors.\nFile saved.");O=A._current;A._load(A._file_path);A._worker.finished.connect(lambda texs,err,c=O:A._select(c)if not err else _A)
	def _add_texture_dialog(A):
		E='Add texture error'
		if A._file_ext not in(_M,_J):return
		G,M=QFileDialog.getOpenFileName(A,'Add texture from PNG',rutas.inicial(_L),_tr(_W))
		if not G:return
		rutas.recordar(_L,G)
		try:H=Image.open(G).convert(_P)
		except Exception as D:QMessageBox.critical(A,E,f"Cannot open image:\n{D}");return
		B,C=H.size
		if A._file_ext==_M and(B&B-1 or C&C-1 or B<16 or C<8):QMessageBox.critical(A,E,f"Invalid size {B}×{C}. Width and height must be powers of two (min 16×8).");return
		F,K=QInputDialog.getInt(A,'Palette colors','Number of colors (2-256):',256,2,256)
		if not K:return
		J=32 if F<=16 else 16
		if B%J!=0 or C%8!=0:QMessageBox.critical(A,E,f"Invalid size {B}×{C} for {F} colors. Width must be a multiple of {J} and height a multiple of 8.");return
		try:
			if A._file_ext==_J:I=_append_rhg_texture(A._file_data,H,F)
			else:I=_append_atex_texture(A._file_data,H,F)
		except Exception as D:QMessageBox.critical(A,E,str(D));return
		try:
			with open(A._file_path,'wb')as L:L.write(I)
		except Exception as D:QMessageBox.critical(A,E,f"Cannot write file:\n{D}");return
		A._file_data=I;QMessageBox.information(A,'Add texture OK','Texture added. File saved.');A._load(A._file_path)
	def _export_current(A):
		if not 0<=A._current<len(A._textures):return
		B=A._textures[A._current]
		if not B[_D]:return
		base=os.path.splitext(os.path.basename(A._file_path or'tex'))[0];C,E=QFileDialog.getSaveFileName(A,'Export texture',rutas.inicial(_L,f"{base}_tex{B[_H]:02d}.png"),_tr(_W))
		if C:
			rutas.recordar(_L,C)
			try:B[_D].save(C)
			except Exception as D:QMessageBox.critical(A,'Export error',str(D))
	def _export_all(A):
		B=QFileDialog.getExistingDirectory(A,'Select export folder',rutas.inicial(_L))
		if not B:return
		rutas.recordar(_L,B);base=os.path.splitext(os.path.basename(A._file_path or'tex'))[0]
		for C in A._textures:
			if C[_D]:
				try:C[_D].save(os.path.join(B,f"{base}_tex{C[_H]:02d}.png"))
				except Exception:0
