_P='PNG (*.png)'
_O='Importar PNG'
_N='image_table_ptr'
_M='image_count'
_L='pal_data_length'
_K='pal_data_ptr'
_J='psm'
_I='tex_data_ptr'
_H='gstex0'
_G='tex_data_length'
_F='index'
_E='RGBA'
_D=True
_C=False
_B='img'
_A=None
import os,struct,numpy as np
from PIL import Image
from PyQt5.QtCore import Qt,QSize,QThread,pyqtSignal
from PyQt5.QtGui import QIcon,QImage,QPixmap,QPainter,QColor,QFont
from PyQt5.QtWidgets import QApplication,QDialog,QFileDialog,QHBoxLayout,QLabel,QMessageBox,QPushButton,QScrollArea,QSizePolicy,QVBoxLayout,QWidget
_THUMB=52
_SIG=bytes([81,0,0,0,0,0,0,0])
_DBT_ENTRY_FMT='<iiiiiiiiiiiBBBBQii'
_DBT_ENTRY_SIZE=64
def _psm(gstex0):return gstex0>>20&63
def _tex0_wh(gstex0):A=gstex0;return 1<<(A>>26&15),1<<(A>>30&15)
def _ps2_alpha(a):return min(255,a*2-1)if a>0 else 0
def _alpha_to_ps2(a):return 0 if a<=0 else max(1,round((a+1)/2))
def _is_dbt(data):
	pos=data.find(_SIG)
	while pos!=-1:
		if pos+33<len(data)and data[pos+16]==82 and data[pos+32]==83:return _D
		pos=data.find(_SIG,pos+1)
	return _C
def _dbt_header(data):v=struct.unpack_from('<ii',data,0);return{_M:v[0],_N:v[1]}
def _dbt_entry(data,offset):v=struct.unpack_from(_DBT_ENTRY_FMT,data,offset);return{_I:v[0],_K:v[1],_G:v[2],_L:v[3],_H:v[15]}
def _raw_offset(ptr):return ptr*4+96
def _dbt_extract_raw(data,ptr,length):s=_raw_offset(ptr);return bytearray(data[s:s+length-128])
def _rarr(src,dst,o,n,loops):
	for A in range(loops):dst[n]=src[o];n+=1;o+=4
	return dst
def _tbr8(s,d,o,n):d=_rarr(s,d,o,n,8);d=_rarr(s,d,o+2,n+8,8);return d
def _tbr4(s,d,o,n):d=_rarr(s,d,o,n,4);o-=16;d=_rarr(s,d,o,n+4,4);o+=18;d=_rarr(s,d,o,n+8,4);o-=16;d=_rarr(s,d,o,n+12,4);return d
def _transform_to_bmp_order(px,w,h):
	C=px;out=bytearray(len(C));red=w*2;A=0;n=len(out)-w
	for B in range(w*h//(w*4*2)):
		for B in range(2):
			for B in range(w//16):out=_tbr8(C,out,A,n);n+=16;A+=32
			n-=red
		A-=red*2-17
		for B in range(2):
			for B in range(w//16):out=_tbr4(C,out,A,n);n+=16;A+=32
			n-=red
		A-=1
		for B in range(w//16):out=_tbr4(C,out,A,n);n+=16;A+=32
		n-=red
		for B in range(w//16):out=_tbr4(C,out,A,n);n+=16;A+=32
		A-=red*2+15;n-=red
		for B in range(2):
			for B in range(w//16):out=_tbr8(C,out,A,n);n+=16;A+=32
			n-=red
		A-=1
	return bytes(out)
def _interlacing(px):
	b=bytearray(len(px));n=A=0
	for B in range(len(px)//32):
		for B in range(2):
			C=0
			for B in range(8):
				for k in range(2):b[n]=px[A+C+k];n+=1
				C+=4
			A+=2
		A+=28
	return bytes(b)
def _tex_to_0x(px):
	B=bytes(px).hex().upper();C=list(B);A=[]
	for i in range(len(B)):
		if i%2==0:A.append('0'+C[i+1])
		else:A.append('0'+C[i-1])
	return bytes.fromhex(''.join(A))
def _reorder_pixel_data(px,width,height):
	out=bytearray(len(px));E=A=B=C=0;D=32
	if width>128:F=width//128;G=4
	else:F=1;G=width//32
	for H in range(height//16):
		for I in range(8):
			J=C
			for I in range(F):
				for I in range(G):out[E:E+D]=px[A:A+D];A+=width*16;E+=D
				J+=256;A=J
			C+=width*2;A=C
		B+=D;C=B;A=B
		if(H+1)%8==0:B=128*width*((H+1)//8)//2;C=B;A=B
	return bytes(out)
def _reorder_pal_data(pl):
	B=pl;out=bytearray(len(B));A=op=0;out[op:op+32]=B[A:A+32];A+=32;op=64
	for C in range(7):out[op:op+32]=B[A:A+32];A+=32;op-=32;out[op:op+32]=B[A:A+32];A+=32;op+=64;out[op:op+64]=B[A:A+64];A+=64;op+=96
	out[op:op+32]=B[A:A+32];A+=32;op-=32;out[op:op+32]=B[A:A+32];A+=32;op+=32;out[A:A+32]=B[A:A+32];return bytes(out)
_perm_cache={}
def _invert_perm(perm):
	A=[0]*len(perm)
	for(B,C)in enumerate(perm):A[C]=B
	return A
def _transform_to_bmp_order_inv(px,w,h):
	key='tbo',w,h
	if key not in _perm_cache:A=list(range(len(px)));B=_transform_to_bmp_order_generic(A,w,h);_perm_cache[key]=_invert_perm(B)
	C=_perm_cache[key];out=bytearray(len(px))
	for(D,E)in enumerate(C):out[D]=px[E]
	return bytes(out)
def _rarr_g(src,dst,o,n,loops):
	for A in range(loops):dst[n]=src[o];n+=1;o+=4
	return dst
def _tbr8_g(s,d,o,n):d=_rarr_g(s,d,o,n,8);d=_rarr_g(s,d,o+2,n+8,8);return d
def _tbr4_g(s,d,o,n):d=_rarr_g(s,d,o,n,4);o-=16;d=_rarr_g(s,d,o,n+4,4);o+=18;d=_rarr_g(s,d,o,n+8,4);o-=16;d=_rarr_g(s,d,o,n+12,4);return d
def _transform_to_bmp_order_generic(px,w,h):
	C=px;out=[_A]*len(C);red=w*2;A=0;n=len(out)-w
	for B in range(w*h//(w*4*2)):
		for B in range(2):
			for B in range(w//16):out=_tbr8_g(C,out,A,n);n+=16;A+=32
			n-=red
		A-=red*2-17
		for B in range(2):
			for B in range(w//16):out=_tbr4_g(C,out,A,n);n+=16;A+=32
			n-=red
		A-=1
		for B in range(w//16):out=_tbr4_g(C,out,A,n);n+=16;A+=32
		n-=red
		for B in range(w//16):out=_tbr4_g(C,out,A,n);n+=16;A+=32
		A-=red*2+15;n-=red
		for B in range(2):
			for B in range(w//16):out=_tbr8_g(C,out,A,n);n+=16;A+=32
			n-=red
		A-=1
	return out
def _interlacing_inv(px):
	key='il',len(px)
	if key not in _perm_cache:A=list(range(len(px)));B=_interlacing_generic(A);_perm_cache[key]=_invert_perm(B)
	C=_perm_cache[key];out=bytearray(len(px))
	for(D,E)in enumerate(C):out[D]=px[E]
	return bytes(out)
def _interlacing_generic(px):
	n=len(px);b=[_A]*n;A=0;B=0
	for C in range(n//32):
		for C in range(2):
			D=0
			for C in range(8):
				for k in range(2):b[B]=px[A+D+k];B+=1
				D+=4
			A+=2
		A+=28
	return b
def _reorder_pixel_data_inv(px,width,height):
	key='rpd',width,height
	if key not in _perm_cache:
		B=list(range(len(px)));A=_reorder_pixel_data_generic(B,width,height)
		if _A in A or sorted(A)!=list(range(len(px))):return
		_perm_cache[key]=_invert_perm(A)
	C=_perm_cache[key];out=bytearray(len(px))
	for(D,E)in enumerate(C):out[D]=px[E]
	return bytes(out)
def _reorder_pixel_data_generic(px,width,height):
	out=[_A]*len(px);E=A=B=C=0;D=32
	if width>128:F=width//128;G=4
	else:F=1;G=width//32
	for H in range(height//16):
		for I in range(8):
			J=C
			for I in range(F):
				for I in range(G):out[E:E+D]=px[A:A+D];A+=width*16;E+=D
				J+=256;A=J
			C+=width*2;A=C
		B+=D;C=B;A=B
		if(H+1)%8==0:B=128*width*((H+1)//8)//2;C=B;A=B
	return out
def _tex_to_0x_inv(px):
	out=bytearray(len(px)//2)
	for i in range(0,len(px),2):A=px[i]&15;B=px[i+1]&15;out[i//2]=B<<4|A
	return bytes(out)
def _reorder_pal_data_inv(pl):
	key='pal',len(pl)
	if key not in _perm_cache:A=list(range(len(pl)));B=_reorder_pal_data_generic(A);_perm_cache[key]=_invert_perm(B)
	C=_perm_cache[key];out=bytearray(len(pl))
	for(D,E)in enumerate(C):out[D]=pl[E]
	return bytes(out)
def _reorder_pal_data_generic(pl):
	B=pl;out=[_A]*len(B);A=op=0;out[op:op+32]=B[A:A+32];A+=32;op=64
	for C in range(7):out[op:op+32]=B[A:A+32];A+=32;op-=32;out[op:op+32]=B[A:A+32];A+=32;op+=64;out[op:op+64]=B[A:A+64];A+=64;op+=96
	out[op:op+32]=B[A:A+32];A+=32;op-=32;out[op:op+32]=B[A:A+32];A+=32;op+=32;out[A:A+32]=B[A:A+32];return out
def _indexado_a_pil(indices,pal,w,h):p=np.frombuffer(bytes(pal),dtype=np.uint8).reshape(-1,4);a=np.frombuffer(bytes(indices),dtype=np.uint8)[:w*h];return Image.fromarray(p[a].reshape(h,w,4),_E)
def _dbt_to_pil(data,entry):
	G=entry[_H]
	if not G:return _A,'sin gstex0'
	E=_psm(G);w,A=_tex0_wh(G);I=entry[_G];J=entry[_L]
	if I<=128:return _A,'tex_data_length <= 128'
	try:
		H=_dbt_extract_raw(data,entry[_I],I);B=_dbt_extract_raw(data,entry[_K],J)if J>128 else _A
		if E==19:
			indices=bytearray(_transform_to_bmp_order(bytearray(H),w,A));F=_reorder_pal_data(bytearray(B));C=[]
			for i in range(256):r,g,b,a=F[i*4],F[i*4+1],F[i*4+2],_ps2_alpha(F[i*4+3]);C.extend([r,g,b,a])
			D=_indexado_a_pil(indices,C,w,A);return D.transpose(Image.FLIP_TOP_BOTTOM),_A
		elif E==20:
			s=_tex_to_0x(_interlacing(_reorder_pixel_data(bytearray(H),w,A)));indices=bytearray(_transform_to_bmp_order(bytearray(s),w,A));C=[]
			for i in range(16):r,g,b,a=B[i*4],B[i*4+1],B[i*4+2],_ps2_alpha(B[i*4+3]);C.extend([r,g,b,a])
			D=_indexado_a_pil(indices,C,w,A);return D.transpose(Image.FLIP_TOP_BOTTOM),_A
		elif E==0:a=np.frombuffer(bytes(H),dtype=np.uint8)[:w*A*4].reshape(A,w,4).copy();K=a[...,3].astype(np.int16)*2-1;a[...,3]=np.where(a[...,3]>0,np.clip(K,0,255),0).astype(np.uint8);D=Image.fromarray(a,_E);return D.transpose(Image.FLIP_TOP_BOTTOM),_A
		else:return _A,f"psm={E} no soportado"
	except Exception as exc:return _A,str(exc)
def _quantize_rgba(img_rgba,n_colors):
	L='RGB';F=img_rgba;B=n_colors;M=F.mode==_E
	if not M:
		N=F.convert(L);C=N.quantize(colors=B,method=Image.Quantize.MEDIANCUT);A=C.getpalette()
		while len(A)<B*3:A.extend([0,0,0])
		indices=list(C.tobytes());return indices,A,[255]*B
	D=list(F.getdata());J=[a==0 for(A,A,A,a)in D];G=any(J);E=max(1,B-(1 if G else 0));K=[(int(r*a/255),int(g*a/255),int(b*a/255))for(r,g,b,a)in D if a>0]or[(0,0,0)];src=Image.new(L,(len(K),1));src.putdata(K);C=src.quantize(colors=E,method=Image.Quantize.MEDIANCUT);A=C.getpalette()
	while len(A)<E*3:A.extend([0,0,0])
	O=list(C.tobytes());P=E if G else _A;indices=[0]*len(D);it=iter(O)
	for(i,Q)in enumerate(J):indices[i]=P if Q else next(it)
	if G:
		A=A[:E*3]+[0,0,0]
		while len(A)<B*3:A.extend([0,0,0])
	H=[0]*B
	for(i,I)in enumerate(indices):
		a=D[i][3]
		if I<B and a>H[I]:H[I]=a
	return indices,A,H
def _encode_psmt8(img_rgba,w,h):
	C=img_rgba.transpose(Image.FLIP_TOP_BOTTOM);indices,B,D=_quantize_rgba(C,256);A=bytearray(1024)
	for i in range(256):A[i*4]=B[i*3];A[i*4+1]=B[i*3+1];A[i*4+2]=B[i*3+2];A[i*4+3]=_alpha_to_ps2(D[i])
	E=bytes(indices);F=_transform_to_bmp_order_inv(E,w,h);G=_reorder_pal_data_inv(bytes(A));return F,G
def _encode_psmt4(img_rgba,w,h):
	if h<32 or w<32:raise ValueError('Esta textura PSMT4 no se puede re-codificar: se necesitan al menos 32px de ancho y de alto.')
	D=img_rgba.transpose(Image.FLIP_TOP_BOTTOM);indices,B,E=_quantize_rgba(D,16);A=bytearray(64)
	for i in range(16):A[i*4]=B[i*3];A[i*4+1]=B[i*3+1];A[i*4+2]=B[i*3+2];A[i*4+3]=_alpha_to_ps2(E[i])
	F=bytes(indices);s=_transform_to_bmp_order_inv(F,w,h);G=_tex_to_0x_inv(s);H=_interlacing_inv(G);C=_reorder_pixel_data_inv(H,w,h)
	if C is _A:raise ValueError('Esta textura PSMT4 no se puede re-codificar: la permutación inversa no es válida para estas dimensiones.')
	return C,bytes(A)
def _encode_psmct32(img_rgba,w,h):
	A=img_rgba.transpose(Image.FLIP_TOP_BOTTOM).convert(_E);B=list(A.getdata());out=bytearray(w*h*4)
	for(i,(r,g,b,a))in enumerate(B):out[i*4]=r;out[i*4+1]=g;out[i*4+2]=b;out[i*4+3]=_alpha_to_ps2(a)
	return bytes(out),_A
def _inject_dbt(file_data,entry,img_rgba):
	J='Los datos codificados exceden el espacio original en el archivo.';D=img_rgba;K=entry[_H];H=_psm(K);w,E=_tex0_wh(K)
	if D.size!=(w,E):raise ValueError(f"Tamaño incorrecto: se requiere {w}×{E}px, la imagen es {D.size[0]}×{D.size[1]}px.")
	data=bytearray(file_data)
	if H==19:
		A,C=_encode_psmt8(D,w,E);B=_raw_offset(entry[_I]);F=_raw_offset(entry[_K]);G=entry[_G]-128;I=entry[_L]-128
		if len(A)>G or len(C)>I:raise ValueError(J)
		data[B:B+len(A)]=A;data[F:F+len(C)]=C
	elif H==20:
		A,C=_encode_psmt4(D,w,E);B=_raw_offset(entry[_I]);F=_raw_offset(entry[_K]);G=entry[_G]-128;I=entry[_L]-128
		if len(A)>G or len(C)>I:raise ValueError(J)
		data[B:B+len(A)]=A;data[F:F+len(C)]=C
	elif H==0:
		A,L=_encode_psmct32(D,w,E);B=_raw_offset(entry[_I]);G=entry[_G]-128
		if len(A)>G:raise ValueError(J)
		data[B:B+len(A)]=A
	else:raise ValueError(f"psm={H} no soportado para import.")
	return bytes(data)
def parse_dbt(data):
	if not _is_dbt(data):return[]
	A=_dbt_header(data);D=A[_N]*4;B=[]
	for i in range(A[_M]):
		C=D+i*_DBT_ENTRY_SIZE
		if C+_DBT_ENTRY_SIZE>len(data):break
		e=_dbt_entry(data,C)
		if not e[_H]or e[_G]<=128:continue
		w,E=_tex0_wh(e[_H]);F=_psm(e[_H]);G,err=_dbt_to_pil(data,e);B.append({_F:i,'w':w,'h':E,_J:F,'entry':e,_B:G,'error':err})
	return B
_PSM_NAMES={0:'PSMCT32 (32bpp)',19:'PSMT8 (8bpp)',20:'PSMT4 (4bpp)'}
_MAX_COLORS_PSM={19:256,20:16}
def _pil_to_qpixmap(img):A=img.convert(_E);data=A.tobytes('raw',_E);B=QImage(data,A.width,A.height,QImage.Format_RGBA8888);return QPixmap.fromImage(B)
def _checker(size):
	B,bg=8,Image.new(_E,(size,size))
	for y in range(size):
		for x in range(size):A=200 if(x//B+y//B)%2==0 else 160;bg.putpixel((x,y),(A,A,A,255))
	return bg
def _thumbnail(img,index,size=_THUMB):
	bg=_checker(size);A=img.copy();scale=min(size/A.width,size/A.height);C=max(1,round(A.width*scale));D=max(1,round(A.height*scale));A=A.resize((C,D),Image.NEAREST);bg.paste(A,((size-A.width)//2,(size-A.height)//2),A);E=_pil_to_qpixmap(bg);result=QPixmap(size,size);result.fill(Qt.transparent);B=QPainter(result);B.drawPixmap(0,0,E);font=QFont();font.setPointSize(8);font.setBold(_D);B.setFont(font);num=str(index)
	for(dx,F)in[(-1,0),(1,0),(0,-1),(0,1)]:B.setPen(QColor(0,0,0,220));B.drawText(size-14+dx,0+F,14,12,Qt.AlignRight|Qt.AlignTop,num)
	B.setPen(QColor(255,255,255,255));B.drawText(size-14,0,14,12,Qt.AlignRight|Qt.AlignTop,num);B.end();return result
class _LoadWorker(QThread):
	finished=pyqtSignal(list,str)
	def __init__(self,path):super().__init__();self.path=path
	def run(self):
		try:
			data=open(self.path,'rb').read()
			if not _is_dbt(data):self.finished.emit([],'El archivo no parece ser un DBT válido.');return
			A=parse_dbt(data);self.finished.emit(A,'')
		except Exception as exc:self.finished.emit([],str(exc))
class _ThumbBtn(QPushButton):
	def __init__(self,px,index,parent=_A):super().__init__(parent);self.setCheckable(_D);self.setFixedSize(_THUMB+8,_THUMB+8);self.setIconSize(QSize(_THUMB,_THUMB));self.setIcon(QIcon(px));self.setStyleSheet('\n            QPushButton { border: 2px solid transparent; border-radius: 4px; padding: 1px; background: transparent; }\n            QPushButton:hover { border-color: #6699ff; }\n            QPushButton:checked { border-color: #ffffff; background: rgba(100,150,255,40); }\n        ')
class DbtViewer(QDialog):
	def __init__(self,path=_A,parent=_A):
		super().__init__(parent);self.setWindowFlags(self.windowFlags()&~Qt.WindowContextHelpButtonHint);self.setWindowTitle('DBT Viewer  ·  BT3');self.setFixedWidth(440);self.setMinimumHeight(540);self._textures=[];self._current=-1;self._worker=_A;self._file_path=_A;self._file_data=_A;self._thumb_btns=[];self._pil_px=_A;self._build_ui();self.setAcceptDrops(_D);QApplication.instance().installEventFilter(self)
		if path:self._load(path)
	def resizeEvent(self,event):
		super().resizeEvent(event)
		if self._pil_px and not self._pil_px.isNull():A=self._preview_container.size();B=max(A.width()-8,100);C=max(A.height()-8,100);self._preview.setPixmap(self._pil_px.scaled(B,C,Qt.KeepAspectRatio,Qt.FastTransformation))
	def dragEnterEvent(self,event):
		if event.mimeData().hasUrls():
			url=event.mimeData().urls()[0].toLocalFile();ext=os.path.splitext(url)[1].lower()
			if ext=='.dbt':event.acceptProposedAction();return
			if ext=='.png'and self._current>=0:event.acceptProposedAction();return
		event.ignore()
	def dropEvent(self,event):
		url=event.mimeData().urls()[0].toLocalFile();ext=os.path.splitext(url)[1].lower()
		if ext=='.dbt':self._load(url)
		elif ext=='.png'and self._current>=0:self._do_import(url)
	def eventFilter(self,obj,event):
		from PyQt5.QtCore import QEvent as A
		if event.type()==A.KeyPress and self._textures and self.isVisible():
			if event.key()==Qt.Key_Left:self._select(max(0,self._current-1));return _D
			elif event.key()==Qt.Key_Right:self._select(min(len(self._textures)-1,self._current+1));return _D
		return super().eventFilter(obj,event)
	def closeEvent(self,event):QApplication.instance().removeEventFilter(self);super().closeEvent(event)
	def _build_ui(self):root=QVBoxLayout(self);root.setContentsMargins(8,8,8,8);root.setSpacing(6);self._file_lbl=QLabel('Ningún archivo cargado  ·  arrastra un .dbt');self._file_lbl.setAlignment(Qt.AlignCenter);root.addWidget(self._file_lbl);A=QScrollArea();A.setFixedHeight(_THUMB+40);A.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded);A.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff);A.setWidgetResizable(_D);C=QWidget();self._thumb_row=QHBoxLayout(C);self._thumb_row.setContentsMargins(4,2,4,2);self._thumb_row.setSpacing(3);self._thumb_row.setAlignment(Qt.AlignLeft|Qt.AlignVCenter);A.setWidget(C);root.addWidget(A);self._preview_container=QWidget();self._preview_container.setMinimumHeight(200);D=QVBoxLayout(self._preview_container);D.setContentsMargins(0,0,0,0);self._preview=QLabel('Arrastra un archivo .dbt aquí');self._preview.setAlignment(Qt.AlignCenter);self._preview.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Ignored);D.addWidget(self._preview);root.addWidget(self._preview_container,1);self._info_lbl=QLabel();self._info_lbl.setAlignment(Qt.AlignCenter);root.addWidget(self._info_lbl);B=QHBoxLayout();self._btn_export=QPushButton('Exportar PNG');self._btn_export.setEnabled(_C);self._btn_export.clicked.connect(self._export_current);self._btn_export_all=QPushButton('Exportar todo');self._btn_export_all.setEnabled(_C);self._btn_export_all.clicked.connect(self._export_all);self._btn_import=QPushButton(_O);self._btn_import.setEnabled(_C);self._btn_import.clicked.connect(self._import_dialog);B.addWidget(self._btn_export);B.addWidget(self._btn_export_all);B.addWidget(self._btn_import);root.addLayout(B)
	def _load(self,path):
		self._file_path=path;self._file_data=open(path,'rb').read();self._textures=[];self._current=-1;self._thumb_btns=[];self._btn_export.setEnabled(_C);self._btn_export_all.setEnabled(_C);self._btn_import.setEnabled(_C);self._preview.setPixmap(QPixmap());self._preview.setText('Cargando...');self._info_lbl.setText('');self._file_lbl.setText(os.path.basename(path))
		while self._thumb_row.count():
			w=self._thumb_row.takeAt(0).widget()
			if w:w.deleteLater()
		self._worker=_LoadWorker(path);self._worker.finished.connect(self._on_loaded);self._worker.start()
	def _on_loaded(self,textures,error):
		B=textures
		if error:self._preview.setText(f"Error: {error}");return
		if not B:self._preview.setText('No se encontraron texturas.');return
		self._textures=B
		for(i,t)in enumerate(B):
			if t[_B]:C=_thumbnail(t[_B],t[_F]);A=_ThumbBtn(C,t[_F])
			else:A=_ThumbBtn(QPixmap(),t[_F]);A.setText('✗')
			A.clicked.connect(lambda _,r=i:self._select(r));self._thumb_btns.append(A);self._thumb_row.addWidget(A)
		D=sum(1 for t in B if t[_B]);self._btn_export_all.setEnabled(D>0);self._select(0)
	def _select(self,row):
		for(i,D)in enumerate(self._thumb_btns):D.setChecked(i==row)
		self._current=row
		if not 0<=row<len(self._textures):return
		t=self._textures[row]
		if t[_B]is _A:self._preview.setPixmap(QPixmap());self._preview.setText(f"⚠ {t.get("error","error de render")}");self._info_lbl.setText('');self._btn_export.setEnabled(_C);self._btn_import.setEnabled(_C);return
		A=t[_B];B=_pil_to_qpixmap(A);w,E=A.width,A.height;C=self._preview_container.size();F=max(C.width()-8,100);G=max(C.height()-8,100);self._pil_px=B;self._preview.setPixmap(B.scaled(F,G,Qt.KeepAspectRatio,Qt.FastTransformation));self._preview.setText('');H=_PSM_NAMES.get(t[_J],f"psm={t[_J]}");self._info_lbl.setText(f"{w}×{E}px  ·  {H}");self._btn_export.setEnabled(_D);self._btn_import.setEnabled(t[_J]in(0,19,20))
	def _import_dialog(self):
		path,A=QFileDialog.getOpenFileName(self,_O,'',_P)
		if path:self._do_import(path)
	def _do_import(self,png_path):
		C='Error de importación'
		if not 0<=self._current<len(self._textures):return
		t=self._textures[self._current]
		try:A=Image.open(png_path).convert(_E)
		except Exception as exc:QMessageBox.critical(self,C,f"No se pudo abrir la imagen:\n{exc}");return
		if A.size!=(t['w'],t['h']):QMessageBox.critical(self,C,f"Tamaño incorrecto: esta textura requiere {t["w"]}×{t["h"]}px, pero la imagen es {A.size[0]}×{A.size[1]}px.\nExporta la textura actual como referencia y edítala con ese mismo tamaño.");return
		B=_MAX_COLORS_PSM.get(t[_J])
		if B is not _A:
			D=len({A for A in A.getdata()})
			if D>B:
				F=QMessageBox.question(self,'Colores excedidos',f"Esta imagen tiene {D} colores únicos, pero este formato solo admite {B}.\n\nSe reducirá automáticamente a {B} colores (cuantización) antes de importar. ¿Continuar?",QMessageBox.Yes|QMessageBox.No)
				if F!=QMessageBox.Yes:return
		try:E=_inject_dbt(self._file_data,t['entry'],A)
		except Exception as exc:QMessageBox.critical(self,C,str(exc));return
		try:
			with open(self._file_path,'wb')as f:f.write(E)
		except Exception as exc:QMessageBox.critical(self,C,f"No se pudo guardar el archivo:\n{exc}");return
		self._file_data=E;QMessageBox.information(self,'Importación OK',f"Textura #{t[_F]} importada. Archivo guardado.");G=self._current;self._load(self._file_path);self._worker.finished.connect(lambda texs,err,c=G:self._select(c)if not err else _A)
	def _export_current(self):
		if not 0<=self._current<len(self._textures):return
		t=self._textures[self._current]
		if not t[_B]:return
		base=os.path.splitext(os.path.basename(self._file_path or'tex'))[0];path,A=QFileDialog.getSaveFileName(self,'Exportar textura',f"{base}_tex{t[_F]:02d}.png",_P)
		if path:
			try:t[_B].save(path)
			except Exception as exc:QMessageBox.critical(self,'Error de exportación',str(exc))
	def _export_all(self):
		A=QFileDialog.getExistingDirectory(self,'Selecciona carpeta de exportación')
		if not A:return
		base=os.path.splitext(os.path.basename(self._file_path or'tex'))[0]
		for t in self._textures:
			if t[_B]:
				try:t[_B].save(os.path.join(A,f"{base}_tex{t[_F]:02d}.png"))
				except Exception:0
