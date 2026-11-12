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
		def recordar(kind,path):rutas._last[kind]=path if os.path.isdir(path)else os.path.dirname(path)
try:from..core.idioma import t as _tr
except ImportError:
	def _tr(s):return s
_THUMB=52
_TEX_EXTS={_M,_J}
def _pil_to_qpixmap(img):A=img.convert(_P);data=A.tobytes('raw',_P);B=QImage(data,A.width,A.height,QImage.Format_RGBA8888);return QPixmap.fromImage(B)
def _checker(size):
	B,bg=8,Image.new(_P,(size,size))
	for y in range(size):
		for x in range(size):A=200 if(x//B+y//B)%2==0 else 160;bg.putpixel((x,y),(A,A,A,255))
	return bg
def _thumbnail(img,index,size=_THUMB):
	bg=_checker(size);A=img.copy();scale=min(size/A.width,size/A.height);C=max(1,round(A.width*scale));D=max(1,round(A.height*scale));A=A.resize((C,D),Image.NEAREST);bg.paste(A,((size-A.width)//2,(size-A.height)//2),A);E=_pil_to_qpixmap(bg);result=QPixmap(size,size);result.fill(Qt.transparent);B=QPainter(result);B.drawPixmap(0,0,E);font=QFont();font.setPointSize(8);font.setBold(_F);B.setFont(font);num=str(index)
	for(dx,F)in[(-1,0),(1,0),(0,-1),(0,1)]:B.setPen(QColor(0,0,0,220));B.drawText(size-14+dx,0+F,14,12,Qt.AlignRight|Qt.AlignTop,num)
	B.setPen(QColor(255,255,255,255));B.drawText(size-14,0,14,12,Qt.AlignRight|Qt.AlignTop,num);B.end();return result
def _render(index_bytes,pal_bytes,w,h,psp_alpha,bpp=8):
	E=index_bytes;B=pal_bytes;I=2 if psp_alpha else 1;C=[(B[i*4],B[i*4+1],B[i*4+2],min(255,B[i*4+3]*I))for i in range(len(B)//4)]
	if not C:raise ValueError('empty palette')
	A=w//2 if bpp==4 else w
	if A==0 or h==0:raise ValueError(f"invalid dimensions {w}x{h}")
	if len(E)<A*h:raise ValueError(f"index too short: {len(E)} < {A*h}")
	D=[(0,0,0,0)]*(w*h)
	def F(n,y,xb):
		A=E[n]
		if bpp==4:x=xb*2;D[y*w+x]=C[A&15];D[y*w+x+1]=C[A>>4&15]
		else:D[y*w+xb]=C[A%len(C)]
	if A%16!=0 or h%8!=0:
		for y in range(h):
			for G in range(A):F(y*A+G,y,G)
	else:
		n=0
		for J in range(0,h,8):
			for K in range(0,A,16):
				for r in range(8):
					for L in range(16):F(n,J+r,K+L);n+=1
	H=Image.new(_P,(w,h));H.putdata(D);return H
def _encode(img_rgba,n_colors,bpp,psp_alpha):
	B=n_colors;A=img_rgba
	try:from..core.textures import encode
	except ImportError:return _encode_local(A,B,bpp,psp_alpha)
	return encode(A,B,bpp,psp_alpha)
def _encode_local(img_rgba,n_colors,bpp,psp_alpha):
	D=img_rgba;B=n_colors;w,K=D.size;q=D.quantize(colors=B,method=Image.Quantize.FASTOCTREE,dither=0);L=q.getpalette();C=list(q.getdata());I,E=[0]*B,[0]*B
	for(F,A)in zip(C,D.getdata()):
		if F<B:I[F]+=A[3]*128//255 if psp_alpha else A[3];E[F]+=1
	J=bytearray()
	for i in range(B):J+=bytes((L[i*3:i*3+3]+[0,0,0])[:3]+[I[i]//E[i]if E[i]else 0])
	G=32 if bpp==4 else 16;H=bytearray()
	for M in range(0,K,8):
		for N in range(0,w,G):
			for O in range(8):
				row=(M+O)*w+N
				if bpp==4:
					for A in range(0,G,2):H.append(C[row+A]&15|(C[row+A+1]&15)<<4)
				else:
					for A in range(G):H.append(C[row+A]%B)
	return bytes(H),bytes(J)
def _is_swizzled(w,h,bpp):A=w//2 if bpp==4 else w;return A%16==0 and h%8==0
def _inject_atex(file_data,tex_meta,img_rgba):
	B=img_rgba;A=tex_meta;w,C=A[_B],A[_G]
	if B.size!=(w,C):raise ValueError(f"Size mismatch: expected {w}×{C}, got {B.size[0]}×{B.size[1]}")
	D=A[_I]//4;bpp=A.get(_K)or(4 if 0<D<=16 else 8)
	if not _is_swizzled(w,C,bpp):raise ValueError(f"{w}×{C} is stored unswizzled; writing it back is not supported yet")
	E,F=_encode(B,D,bpp,psp_alpha=_F);data=bytearray(file_data);G=A[_N];H=A[_O];data[G:G+len(E)]=E;data[H:H+len(F)]=F;return bytes(data)
def _append_atex_texture(file_data,img_rgba,n_colors):
	G=img_rgba;D=n_colors;w,A=G.size;bpp=4 if D<=16 else 8
	if w&w-1 or A&A-1:raise ValueError(_X)
	if not _is_swizzled(w,A,bpp):raise ValueError(f"minimum texture size is {32 if bpp==4 else 16}x8 for {D} colors")
	L,M=w.bit_length()-1,A.bit_length()-1;data=bytearray(file_data);count=struct.unpack_from(_E,data,0)[0];B=struct.unpack_from(_E,data,4)[0]*4
	if count==0 or B>=len(data):raise ValueError('invalid atex file')
	E,H=_encode(G,D,bpp,psp_alpha=_F);F=96
	for i in range(count):e=B+i*96;N,O=struct.unpack_from(_U,data,e);struct.pack_into(_U,data,e,N+F//4,O+F//4)
	I=B+(count-1)*96;C=bytearray(data[I:I+96]);J=len(data)+F;P=J+len(E);struct.pack_into(_V,C,0,J//4,P//4,len(E),len(H));C[40]=M;C[41]=L;K=B+count*96;result=bytearray(data[:K])+C+bytearray(data[K:])+E+H;struct.pack_into(_E,result,0,count+1);return bytes(result)
def _replace_atex_texture(file_data,index,img_rgba,n_colors):
	I=img_rgba;H=n_colors;w,D=I.size;bpp=4 if H<=16 else 8
	if w&w-1 or D&D-1:raise ValueError(_X)
	if not _is_swizzled(w,D,bpp):raise ValueError(f"minimum texture size is {32 if bpp==4 else 16}x8 for {H} colors")
	K,L=w.bit_length()-1,D.bit_length()-1;data=bytearray(file_data);count=struct.unpack_from(_E,data,0)[0];A=struct.unpack_from(_E,data,4)[0]*4
	if not 0<=index<count:raise ValueError(_Y)
	E=[]
	for i in range(count):e=A+i*96;M,N,O,P=struct.unpack_from(_V,data,e);B,C=M*4,N*4;E.append((bytes(data[B:B+O]),bytes(data[C:C+P])))
	Q,R=_encode(I,H,bpp,psp_alpha=_F);E[index]=Q,R;J=A+count*96
	for(i,(F,G))in enumerate(E):e=A+i*96;B=J;C=B+len(F);J=C+len(G);struct.pack_into(_V,data,e,B//4,C//4,len(F),len(G))
	data[A+index*96+40]=L;data[A+index*96+41]=K;result=bytearray(data[:A+count*96])
	for(F,G)in E:result+=F+G
	return bytes(result)
def _inject_rhg(file_data,tex_meta,img_rgba):
	B=img_rgba;A=tex_meta;w,C=A[_B],A[_G]
	if B.size!=(w,C):raise ValueError(f"Size mismatch: expected {w}×{C}, got {B.size[0]}×{B.size[1]}")
	D=A[_I]//4;bpp=4 if D<=16 else 8
	if not _is_swizzled(w,C,bpp):raise ValueError(f"{w}×{C} is stored unswizzled; writing it back is not supported yet")
	E,F=_encode(B,D,bpp,psp_alpha=_C);data=bytearray(file_data);G=A[_N];H=A[_O];data[G:G+len(E)]=E;data[H:H+len(F)]=F;return bytes(data)
def _rhg_entries(file_data):
	A=file_data;B=parse_rhg(A)
	if not B:raise ValueError('invalid or unsupported rhg file')
	entries=[]
	for t in B:entries.append({_B:t[_B],_G:t[_G],_K:4 if t[_I]//4<=16 else 8,_S:A[t[_N]:t[_N]+t[_T]],_Q:A[t[_O]:t[_O]+t[_I]]})
	return entries
def _build_rhg(header_src,entries):
	A=b'\x00';count=len(entries);group=bytearray()
	for(i,e)in enumerate(entries):group+=struct.pack('<10I',0,i,i,0,0,0,1,i+1,i+1,0)
	while len(group)%16:group+=A*4
	B=bytearray()
	for e in entries:fmt=17 if e[_K]==8 else 18;E=e[_B]if e[_K]==8 else e[_B]//2;B+=struct.pack('<9I',2,fmt,e[_B],e[_G],0,len(e[_S]),E,0,0)
	while len(B)%16:B+=A*4
	C=bytearray()
	for e in entries:F=len(e[_Q])//4;C+=struct.pack('<6I',20,0,len(e[_Q]),F,2,0);C+=A*8
	G=b''.join(e[_S]for e in entries);D=bytearray()
	for(i,e)in enumerate(entries):
		D+=e[_Q]
		if e[_K]==4 and i<count-1:D+=A*64
	header=bytearray(header_src[:48]);struct.pack_into(_E,header,20,count);struct.pack_into(_E,header,28,count);struct.pack_into(_E,header,36,count);body=bytearray(header)+group+B+C
	while len(body)%128:body+=A*16
	return bytes(body)+G+bytes(D)
def _rhg_check_dims(w,h,n_colors):
	bpp=4 if n_colors<=16 else 8;A=32 if bpp==4 else 16
	if w%A!=0 or h%8!=0:raise ValueError(f"width must be a multiple of {A} and height a multiple of 8")
	return bpp
def _append_rhg_texture(file_data,img_rgba,n_colors):C=n_colors;B=img_rgba;A=file_data;w,D=B.size;bpp=_rhg_check_dims(w,D,C);entries=_rhg_entries(A);E,F=_encode(B,C,bpp,psp_alpha=_C);entries.append({_B:w,_G:D,_K:bpp,_S:E,_Q:F});return _build_rhg(A,entries)
def _replace_rhg_texture(file_data,index,img_rgba,n_colors):
	C=n_colors;B=img_rgba;A=file_data;w,D=B.size;bpp=_rhg_check_dims(w,D,C);entries=_rhg_entries(A)
	if not 0<=index<len(entries):raise ValueError(_Y)
	E,F=_encode(B,C,bpp,psp_alpha=_C);entries[index]={_B:w,_G:D,_K:bpp,_S:E,_Q:F};return _build_rhg(A,entries)
def parse_atex(data):
	if len(data)<8:return[]
	count=struct.unpack_from(_E,data,0)[0];F=struct.unpack_from(_E,data,4)[0]*4
	if count==0 or count>512 or F>=len(data):return[]
	G=[]
	for i in range(count):
		e=F+i*96
		if e+48>len(data):break
		v=struct.unpack_from(_Z,data,e);D,E,A,B=v[0]*4,v[1]*4,v[2],v[3];H=data[e+40];I=data[e+41];w,C=1<<I,1<<H;J=B//4;bpp=4 if 0<J<=16 else 8
		if w*C and A*8==w*C:bpp=8
		meta={_H:i,_B:w,_G:C,_K:bpp,_T:A,_I:B,_N:D,_O:E,_D:_A,_R:_A}
		try:
			if A==0 or B==0:raise ValueError('entry has no pixel or palette data')
			meta[_D]=_render(data[D:D+A],data[E:E+B],w,C,_F,bpp)
		except Exception as exc:meta[_R]=str(exc)
		G.append(meta)
	return G
def _rhg_align(n,a):return(n+a-1)//a*a
def parse_rhg(data):
	if len(data)<48 or data[:4]!=b'RHG\x00':return[]
	try:D=struct.unpack_from(_E,data,20)[0];E=struct.unpack_from(_E,data,28)[0];H=struct.unpack_from(_E,data,36)[0]
	except struct.error:return[]
	total=D+E+H
	if D==0 or total>65535:return[]
	M=48;N=[]
	for n in range(D):
		e=M+n*40
		if e+12>len(data):return[]
		A,B=struct.unpack_from(_U,data,e+4);N.append((A,B))
	O=M+_rhg_align(D*40,16);P=[];Q=[];C=0
	for n in range(E):
		e=O+n*36
		if e+24>len(data):return[]
		Z,a,w,G,b,R=struct.unpack_from(_Z,data,e);P.append((w,G,R));Q.append(C);C+=R
	W=O+_rhg_align(E*36,16);S=[];T=[]
	for n in range(H):
		e=W+n*32
		if e+16>len(data):return[]
		X,F=struct.unpack_from(_U,data,e+8);S.append(F);T.append(C);Y=n+D+E==total-1
		if F==16 and not Y:C+=128
		else:C+=X
	I=len(data)-C
	if I<0:return[]
	J=[]
	for(n,(A,B))in enumerate(N):
		if not 0<=A<E or not 0<=B<H:J.append({_H:n,_B:0,_G:0,_T:0,_I:0,_N:0,_O:0,_D:_A,_R:'invalid dat/pal index'});continue
		w,G,U=P[A];F=S[B];V=F*4;bpp=4 if F<=16 else 8;K=I+Q[A];L=I+T[B];meta={_H:n,_B:w,_G:G,_T:U,_I:V,_N:K,_O:L,_D:_A,_R:_A,'dat_idx':A,'pal_idx':B}
		try:meta[_D]=_render(data[K:K+U],data[L:L+V],w,G,_C,bpp)
		except Exception as exc:meta[_R]=str(exc)
		J.append(meta)
	return J
class _LoadWorker(QThread):
	finished=pyqtSignal(list,str)
	def __init__(self,path):super().__init__();self.path=path
	def run(self):
		try:data=open(self.path,'rb').read();ext=os.path.splitext(self.path)[1].lower();A=parse_rhg(data)if ext==_J else parse_atex(data);self.finished.emit(A,'')
		except Exception as exc:self.finished.emit([],str(exc))
class _ThumbBtn(QPushButton):
	def __init__(self,px,index,parent=_A):super().__init__(parent);self.setCheckable(_F);self.setFixedSize(_THUMB+8,_THUMB+8);self.setIconSize(QSize(_THUMB,_THUMB));self.setIcon(QIcon(px));self.setStyleSheet('\n            QPushButton { border: 2px solid transparent; border-radius: 4px; padding: 1px; background: transparent; }\n            QPushButton:hover { border-color: #6699ff; }\n            QPushButton:checked { border-color: #ffffff; background: rgba(100,150,255,40); }\n        ')
class TexViewer(QDialog):
	def __init__(self,path=_A,parent=_A):
		super().__init__(parent);self.setWindowFlags(self.windowFlags()&~Qt.WindowContextHelpButtonHint);self.setWindowTitle(_tr('Visor de texturas'));self.setFixedWidth(430);self.setMinimumHeight(520);self._textures=[];self._current=-1;self._worker=_A;self._file_path=_A;self._file_data=_A;self._file_ext=_A;self._thumb_btns=[];self._pil_px=_A;self._build_ui();self.setAcceptDrops(_F);from PyQt5.QtWidgets import QApplication as A;A.instance().installEventFilter(self)
		if path:self._load(path)
	def resizeEvent(self,event):
		super().resizeEvent(event)
		if self._pil_px and not self._pil_px.isNull():A=self._preview_container.size();B=max(A.width()-8,100);C=max(A.height()-8,100);self._preview.setPixmap(self._pil_px.scaled(B,C,Qt.KeepAspectRatio,Qt.FastTransformation))
	def dragEnterEvent(self,event):
		if event.mimeData().hasUrls():
			url=event.mimeData().urls()[0].toLocalFile();ext=os.path.splitext(url)[1].lower()
			if ext in(_M,_J):event.acceptProposedAction();return
			if ext=='.png'and self._current>=0:event.acceptProposedAction();return
		event.ignore()
	def dropEvent(self,event):
		url=event.mimeData().urls()[0].toLocalFile();ext=os.path.splitext(url)[1].lower()
		if ext in(_M,_J):self._load(url)
		elif ext=='.png'and self._current>=0:self._do_import(url)
	def eventFilter(self,obj,event):
		from PyQt5.QtCore import QEvent as A
		if event.type()==A.KeyPress and self._textures and self.isVisible():
			if event.key()==Qt.Key_Left:self._select(max(0,self._current-1));return _F
			elif event.key()==Qt.Key_Right:self._select(min(len(self._textures)-1,self._current+1));return _F
		return super().eventFilter(obj,event)
	def closeEvent(self,event):from PyQt5.QtWidgets import QApplication as A;A.instance().removeEventFilter(self);super().closeEvent(event)
	def _build_ui(self):root=QVBoxLayout(self);root.setContentsMargins(8,8,8,8);root.setSpacing(6);self._file_lbl=QLabel(_tr('Ningún archivo cargado'));self._file_lbl.setAlignment(Qt.AlignCenter);root.addWidget(self._file_lbl);A=QScrollArea();A.setFixedHeight(_THUMB+40);A.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded);A.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff);A.setWidgetResizable(_F);C=QWidget();self._thumb_row=QHBoxLayout(C);self._thumb_row.setContentsMargins(4,2,4,2);self._thumb_row.setSpacing(3);self._thumb_row.setAlignment(Qt.AlignLeft|Qt.AlignVCenter);A.setWidget(C);root.addWidget(A);from PyQt5.QtWidgets import QSizePolicy as D;self._preview_container=QWidget();self._preview_container.setMinimumHeight(200);E=QVBoxLayout(self._preview_container);E.setContentsMargins(0,0,0,0);self._preview=QLabel(_tr('Suelta aquí un archivo .atex o .rhg'));self._preview.setAlignment(Qt.AlignCenter);self._preview.setSizePolicy(D.Ignored,D.Ignored);E.addWidget(self._preview);root.addWidget(self._preview_container,1);self._info_lbl=QLabel();self._info_lbl.setAlignment(Qt.AlignCenter);root.addWidget(self._info_lbl);B=QHBoxLayout();self._btn_export=QPushButton(_tr('Exportar PNG'));self._btn_export.setEnabled(_C);self._btn_export.clicked.connect(self._export_current);self._btn_export_all=QPushButton(_tr('Exportar todo'));self._btn_export_all.setEnabled(_C);self._btn_export_all.clicked.connect(self._export_all);self._btn_import=QPushButton(_tr(_a));self._btn_import.setEnabled(_C);self._btn_import.clicked.connect(self._import_dialog);self._btn_add=QPushButton(_tr('Añadir textura'));self._btn_add.setEnabled(_C);self._btn_add.clicked.connect(self._add_texture_dialog);B.addWidget(self._btn_export);B.addWidget(self._btn_export_all);B.addWidget(self._btn_import);B.addWidget(self._btn_add);root.addLayout(B)
	def _load(self,path):
		self._file_path=path;self._file_ext=os.path.splitext(path)[1].lower();self._file_data=open(path,'rb').read();self._textures=[];self._current=-1;self._thumb_btns=[];self._btn_export.setEnabled(_C);self._btn_export_all.setEnabled(_C);self._btn_import.setEnabled(_C);self._btn_add.setEnabled(_C);self._preview.setPixmap(QPixmap());self._preview.setText(_tr('Cargando…'));self._info_lbl.setText('');self._file_lbl.setText(os.path.basename(path))
		while self._thumb_row.count():
			w=self._thumb_row.takeAt(0).widget()
			if w:w.deleteLater()
		self._worker=_LoadWorker(path);self._worker.finished.connect(self._on_loaded);self._worker.start()
	def _on_loaded(self,textures,error):
		B=textures
		if error:self._preview.setText(_tr('Error: {0}').format(error));return
		if not B:self._preview.setText(_tr('No se encontraron texturas.'));return
		self._textures=B
		for(i,t)in enumerate(B):
			if t[_D]:C=_thumbnail(t[_D],t[_H]);A=_ThumbBtn(C,t[_H])
			else:A=_ThumbBtn(QPixmap(),t[_H]);A.setText(_tr('✗'))
			A.clicked.connect(lambda _,r=i:self._select(r));self._thumb_btns.append(A);self._thumb_row.addWidget(A)
		D=sum(1 for t in B if t[_D]);self._btn_export_all.setEnabled(D>0);self._btn_add.setEnabled(self._file_ext in(_M,_J));self._select(0)
	def _select(self,row):
		for(i,D)in enumerate(self._thumb_btns):D.setChecked(i==row)
		self._current=row
		if not 0<=row<len(self._textures):return
		t=self._textures[row]
		if t[_D]is _A:self._preview.setPixmap(QPixmap());self._preview.setText(_tr('⚠ {0}').format(t.get(_R,'render error')));self._info_lbl.setText('');self._btn_export.setEnabled(_C);self._btn_import.setEnabled(_C);return
		A=t[_D];B=_pil_to_qpixmap(A);w,E=A.width,A.height;C=self._preview_container.size();F=max(C.width()-8,100);G=max(C.height()-8,100);self._pil_px=B;self._preview.setPixmap(B.scaled(F,G,Qt.KeepAspectRatio,Qt.FastTransformation));self._preview.setText('');self._info_lbl.setText(_tr('{0}×{1}px  │  idx {2:,}B  │  pal {3} colors').format(w,E,t[_T],t[_I]//4));self._btn_export.setEnabled(_F);self._btn_import.setEnabled(_F)
	def _import_dialog(self):
		path,A=QFileDialog.getOpenFileName(self,_tr(_a),rutas.inicial(_L),_tr(_W))
		if path:rutas.recordar(_L,path);self._do_import(path)
	def _do_import(self,png_path):
		D='Import error'
		if not 0<=self._current<len(self._textures):return
		t=self._textures[self._current]
		try:B=Image.open(png_path).convert(_P)
		except Exception as exc:QMessageBox.critical(self,D,f"Cannot open image:\n{exc}");return
		G=B.size==(t[_B],t[_G])
		if G:
			C=t[_I]//4
			try:
				if self._file_ext==_J:E=_inject_rhg(self._file_data,t,B)
				else:E=_inject_atex(self._file_data,t,B)
			except Exception as exc:QMessageBox.critical(self,D,str(exc));return
		else:
			w,A=B.size
			if self._file_ext==_M and(w&w-1 or A&A-1 or w<16 or A<8):QMessageBox.critical(self,D,f"Invalid size {w}×{A}. Width and height must be powers of two (min 16×8).");return
			H=t[_I]//4;C,I=QInputDialog.getInt(self,'Resize texture',f"Texture #{t[_H]} will be resized from {t[_B]}×{t[_G]} to {w}×{A}.\nNumber of palette colors (2-256):",H,2,256)
			if not I:return
			F=32 if C<=16 else 16
			if w%F!=0 or A%8!=0:QMessageBox.critical(self,D,f"Invalid size {w}×{A} for {C} colors. Width must be a multiple of {F} and height a multiple of 8.");return
			try:
				if self._file_ext==_J:E=_replace_rhg_texture(self._file_data,t[_H],B,C)
				else:E=_replace_atex_texture(self._file_data,t[_H],B,C)
			except Exception as exc:QMessageBox.critical(self,D,str(exc));return
		try:
			with open(self._file_path,'wb')as f:f.write(E)
		except Exception as exc:QMessageBox.critical(self,D,f"Cannot write file:\n{exc}");return
		self._file_data=E;QMessageBox.information(self,'Import OK',f"Texture #{t[_H]} imported and quantized to {C} colors.\nFile saved.");J=self._current;self._load(self._file_path);self._worker.finished.connect(lambda texs,err,c=J:self._select(c)if not err else _A)
	def _add_texture_dialog(self):
		B='Add texture error'
		if self._file_ext not in(_M,_J):return
		path,H=QFileDialog.getOpenFileName(self,'Add texture from PNG',rutas.inicial(_L),_tr(_W))
		if not path:return
		rutas.recordar(_L,path)
		try:D=Image.open(path).convert(_P)
		except Exception as exc:QMessageBox.critical(self,B,f"Cannot open image:\n{exc}");return
		w,A=D.size
		if self._file_ext==_M and(w&w-1 or A&A-1 or w<16 or A<8):QMessageBox.critical(self,B,f"Invalid size {w}×{A}. Width and height must be powers of two (min 16×8).");return
		C,G=QInputDialog.getInt(self,'Palette colors','Number of colors (2-256):',256,2,256)
		if not G:return
		F=32 if C<=16 else 16
		if w%F!=0 or A%8!=0:QMessageBox.critical(self,B,f"Invalid size {w}×{A} for {C} colors. Width must be a multiple of {F} and height a multiple of 8.");return
		try:
			if self._file_ext==_J:E=_append_rhg_texture(self._file_data,D,C)
			else:E=_append_atex_texture(self._file_data,D,C)
		except Exception as exc:QMessageBox.critical(self,B,str(exc));return
		try:
			with open(self._file_path,'wb')as f:f.write(E)
		except Exception as exc:QMessageBox.critical(self,B,f"Cannot write file:\n{exc}");return
		self._file_data=E;QMessageBox.information(self,'Add texture OK','Texture added. File saved.');self._load(self._file_path)
	def _export_current(self):
		if not 0<=self._current<len(self._textures):return
		t=self._textures[self._current]
		if not t[_D]:return
		base=os.path.splitext(os.path.basename(self._file_path or'tex'))[0];path,A=QFileDialog.getSaveFileName(self,'Export texture',rutas.inicial(_L,f"{base}_tex{t[_H]:02d}.png"),_tr(_W))
		if path:
			rutas.recordar(_L,path)
			try:t[_D].save(path)
			except Exception as exc:QMessageBox.critical(self,'Export error',str(exc))
	def _export_all(self):
		A=QFileDialog.getExistingDirectory(self,'Select export folder',rutas.inicial(_L))
		if not A:return
		rutas.recordar(_L,A);base=os.path.splitext(os.path.basename(self._file_path or'tex'))[0]
		for t in self._textures:
			if t[_D]:
				try:t[_D].save(os.path.join(A,f"{base}_tex{t[_H]:02d}.png"))
				except Exception:0
