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
def _dbt_header(data):A=struct.unpack_from('<ii',data,0);return{_M:A[0],_N:A[1]}
def _dbt_entry(data,offset):A=struct.unpack_from(_DBT_ENTRY_FMT,data,offset);return{_I:A[0],_K:A[1],_G:A[2],_L:A[3],_H:A[15]}
def _raw_offset(ptr):return ptr*4+96
def _dbt_extract_raw(data,ptr,length):A=_raw_offset(ptr);return bytearray(data[A:A+length-128])
def _rarr(src,dst,o,n,loops):
	for A in range(loops):dst[n]=src[o];n+=1;o+=4
	return dst
def _tbr8(s,d,o,n):d=_rarr(s,d,o,n,8);d=_rarr(s,d,o+2,n+8,8);return d
def _tbr4(s,d,o,n):d=_rarr(s,d,o,n,4);o-=16;d=_rarr(s,d,o,n+4,4);o+=18;d=_rarr(s,d,o,n+8,4);o-=16;d=_rarr(s,d,o,n+12,4);return d
def _transform_to_bmp_order(px,w,h):
	E=px;out=bytearray(len(E));D=w*2;B=0;A=len(out)-w
	for C in range(w*h//(w*4*2)):
		for C in range(2):
			for C in range(w//16):out=_tbr8(E,out,B,A);A+=16;B+=32
			A-=D
		B-=D*2-17
		for C in range(2):
			for C in range(w//16):out=_tbr4(E,out,B,A);A+=16;B+=32
			A-=D
		B-=1
		for C in range(w//16):out=_tbr4(E,out,B,A);A+=16;B+=32
		A-=D
		for C in range(w//16):out=_tbr4(E,out,B,A);A+=16;B+=32
		B-=D*2+15;A-=D
		for C in range(2):
			for C in range(w//16):out=_tbr8(E,out,B,A);A+=16;B+=32
			A-=D
		B-=1
	return bytes(out)
def _interlacing(px):
	B=bytearray(len(px));C=A=0
	for D in range(len(px)//32):
		for D in range(2):
			E=0
			for D in range(8):
				for F in range(2):B[C]=px[A+E+F];C+=1
				E+=4
			A+=2
		A+=28
	return bytes(B)
def _tex_to_0x(px):
	C=bytes(px).hex().upper();D=list(C);A=[]
	for B in range(len(C)):
		if B%2==0:A.append('0'+D[B+1])
		else:A.append('0'+D[B-1])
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
	C=pl;out=bytearray(len(C));A=B=0;out[B:B+32]=C[A:A+32];A+=32;B=64
	for D in range(7):out[B:B+32]=C[A:A+32];A+=32;B-=32;out[B:B+32]=C[A:A+32];A+=32;B+=64;out[B:B+64]=C[A:A+64];A+=64;B+=96
	out[B:B+32]=C[A:A+32];A+=32;B-=32;out[B:B+32]=C[A:A+32];A+=32;B+=32;out[A:A+32]=C[A:A+32];return bytes(out)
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
	E=px;out=[_A]*len(E);D=w*2;B=0;A=len(out)-w
	for C in range(w*h//(w*4*2)):
		for C in range(2):
			for C in range(w//16):out=_tbr8_g(E,out,B,A);A+=16;B+=32
			A-=D
		B-=D*2-17
		for C in range(2):
			for C in range(w//16):out=_tbr4_g(E,out,B,A);A+=16;B+=32
			A-=D
		B-=1
		for C in range(w//16):out=_tbr4_g(E,out,B,A);A+=16;B+=32
		A-=D
		for C in range(w//16):out=_tbr4_g(E,out,B,A);A+=16;B+=32
		B-=D*2+15;A-=D
		for C in range(2):
			for C in range(w//16):out=_tbr8_g(E,out,B,A);A+=16;B+=32
			A-=D
		B-=1
	return out
def _interlacing_inv(px):
	key='il',len(px)
	if key not in _perm_cache:A=list(range(len(px)));B=_interlacing_generic(A);_perm_cache[key]=_invert_perm(B)
	C=_perm_cache[key];out=bytearray(len(px))
	for(D,E)in enumerate(C):out[D]=px[E]
	return bytes(out)
def _interlacing_generic(px):
	B=len(px);C=[_A]*B;A=0;D=0
	for E in range(B//32):
		for E in range(2):
			F=0
			for E in range(8):
				for G in range(2):C[D]=px[A+F+G];D+=1
				F+=4
			A+=2
		A+=28
	return C
def _reorder_pixel_data_inv(px,width,height):
	B=height;key='rpd',width,B
	if key not in _perm_cache:
		C=list(range(len(px)));A=_reorder_pixel_data_generic(C,width,B)
		if _A in A or sorted(A)!=list(range(len(px))):return
		_perm_cache[key]=_invert_perm(A)
	D=_perm_cache[key];out=bytearray(len(px))
	for(E,F)in enumerate(D):out[E]=px[F]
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
	for A in range(0,len(px),2):B=px[A]&15;C=px[A+1]&15;out[A//2]=C<<4|B
	return bytes(out)
def _reorder_pal_data_inv(pl):
	key='pal',len(pl)
	if key not in _perm_cache:A=list(range(len(pl)));B=_reorder_pal_data_generic(A);_perm_cache[key]=_invert_perm(B)
	C=_perm_cache[key];out=bytearray(len(pl))
	for(D,E)in enumerate(C):out[D]=pl[E]
	return bytes(out)
def _reorder_pal_data_generic(pl):
	C=pl;out=[_A]*len(C);A=B=0;out[B:B+32]=C[A:A+32];A+=32;B=64
	for D in range(7):out[B:B+32]=C[A:A+32];A+=32;B-=32;out[B:B+32]=C[A:A+32];A+=32;B+=64;out[B:B+64]=C[A:A+64];A+=64;B+=96
	out[B:B+32]=C[A:A+32];A+=32;B-=32;out[B:B+32]=C[A:A+32];A+=32;B+=32;out[A:A+32]=C[A:A+32];return out
def _indexado_a_pil(indices,pal,w,h):p=np.frombuffer(bytes(pal),dtype=np.uint8).reshape(-1,4);A=np.frombuffer(bytes(indices),dtype=np.uint8)[:w*h];return Image.fromarray(p[A].reshape(h,w,4),_E)
def _dbt_to_pil(data,entry):
	E=entry;K=E[_H]
	if not K:return _A,'sin gstex0'
	I=_psm(K);C,D=_tex0_wh(K);P=E[_G];Q=E[_L]
	if P<=128:return _A,'tex_data_length <= 128'
	try:
		L=_dbt_extract_raw(data,E[_I],P);F=_dbt_extract_raw(data,E[_K],Q)if Q>128 else _A
		if I==19:
			indices=bytearray(_transform_to_bmp_order(bytearray(L),C,D));J=_reorder_pal_data(bytearray(F));G=[]
			for A in range(256):M,N,O,B=J[A*4],J[A*4+1],J[A*4+2],_ps2_alpha(J[A*4+3]);G.extend([M,N,O,B])
			H=_indexado_a_pil(indices,G,C,D);return H.transpose(Image.FLIP_TOP_BOTTOM),_A
		elif I==20:
			R=_tex_to_0x(_interlacing(_reorder_pixel_data(bytearray(L),C,D)));indices=bytearray(_transform_to_bmp_order(bytearray(R),C,D));G=[]
			for A in range(16):M,N,O,B=F[A*4],F[A*4+1],F[A*4+2],_ps2_alpha(F[A*4+3]);G.extend([M,N,O,B])
			H=_indexado_a_pil(indices,G,C,D);return H.transpose(Image.FLIP_TOP_BOTTOM),_A
		elif I==0:B=np.frombuffer(bytes(L),dtype=np.uint8)[:C*D*4].reshape(D,C,4).copy();S=B[...,3].astype(np.int16)*2-1;B[...,3]=np.where(B[...,3]>0,np.clip(S,0,255),0).astype(np.uint8);H=Image.fromarray(B,_E);return H.transpose(Image.FLIP_TOP_BOTTOM),_A
		else:return _A,f"psm={I} no soportado"
	except Exception as T:return _A,str(T)
def _quantize_rgba(img_rgba,n_colors):
	O='RGB';F=img_rgba;B=n_colors;P=F.mode==_E
	if not P:
		Q=F.convert(O);C=Q.quantize(colors=B,method=Image.Quantize.MEDIANCUT);A=C.getpalette()
		while len(A)<B*3:A.extend([0,0,0])
		indices=list(C.tobytes());return indices,A,[255]*B
	D=list(F.getdata());K=[B==0 for(A,A,A,B)in D];G=any(K);E=max(1,B-(1 if G else 0));L=[(int(B*A/255),int(C*A/255),int(D*A/255))for(B,C,D,A)in D if A>0]or[(0,0,0)];M=Image.new(O,(len(L),1));M.putdata(L);C=M.quantize(colors=E,method=Image.Quantize.MEDIANCUT);A=C.getpalette()
	while len(A)<E*3:A.extend([0,0,0])
	R=list(C.tobytes());S=E if G else _A;indices=[0]*len(D);T=iter(R)
	for(H,U)in enumerate(K):indices[H]=S if U else next(T)
	if G:
		A=A[:E*3]+[0,0,0]
		while len(A)<B*3:A.extend([0,0,0])
	I=[0]*B
	for(H,J)in enumerate(indices):
		N=D[H][3]
		if J<B and N>I[J]:I[J]=N
	return indices,A,I
def _encode_psmt8(img_rgba,w,h):
	D=img_rgba.transpose(Image.FLIP_TOP_BOTTOM);indices,C,E=_quantize_rgba(D,256);B=bytearray(1024)
	for A in range(256):B[A*4]=C[A*3];B[A*4+1]=C[A*3+1];B[A*4+2]=C[A*3+2];B[A*4+3]=_alpha_to_ps2(E[A])
	F=bytes(indices);G=_transform_to_bmp_order_inv(F,w,h);H=_reorder_pal_data_inv(bytes(B));return G,H
def _encode_psmt4(img_rgba,w,h):
	if h<32 or w<32:raise ValueError('Esta textura PSMT4 no se puede re-codificar: se necesitan al menos 32px de ancho y de alto.')
	E=img_rgba.transpose(Image.FLIP_TOP_BOTTOM);indices,C,F=_quantize_rgba(E,16);B=bytearray(64)
	for A in range(16):B[A*4]=C[A*3];B[A*4+1]=C[A*3+1];B[A*4+2]=C[A*3+2];B[A*4+3]=_alpha_to_ps2(F[A])
	G=bytes(indices);H=_transform_to_bmp_order_inv(G,w,h);I=_tex_to_0x_inv(H);J=_interlacing_inv(I);D=_reorder_pixel_data_inv(J,w,h)
	if D is _A:raise ValueError('Esta textura PSMT4 no se puede re-codificar: la permutación inversa no es válida para estas dimensiones.')
	return D,bytes(B)
def _encode_psmct32(img_rgba,w,h):
	B=img_rgba.transpose(Image.FLIP_TOP_BOTTOM).convert(_E);C=list(B.getdata());out=bytearray(w*h*4)
	for(A,(D,E,F,G))in enumerate(C):out[A*4]=D;out[A*4+1]=E;out[A*4+2]=F;out[A*4+3]=_alpha_to_ps2(G)
	return bytes(out),_A
def _inject_dbt(file_data,entry,img_rgba):
	L='Los datos codificados exceden el espacio original en el archivo.';E=img_rgba;A=entry;M=A[_H];J=_psm(M);F,G=_tex0_wh(M)
	if E.size!=(F,G):raise ValueError(f"Tamaño incorrecto: se requiere {F}×{G}px, la imagen es {E.size[0]}×{E.size[1]}px.")
	data=bytearray(file_data)
	if J==19:
		B,D=_encode_psmt8(E,F,G);C=_raw_offset(A[_I]);H=_raw_offset(A[_K]);I=A[_G]-128;K=A[_L]-128
		if len(B)>I or len(D)>K:raise ValueError(L)
		data[C:C+len(B)]=B;data[H:H+len(D)]=D
	elif J==20:
		B,D=_encode_psmt4(E,F,G);C=_raw_offset(A[_I]);H=_raw_offset(A[_K]);I=A[_G]-128;K=A[_L]-128
		if len(B)>I or len(D)>K:raise ValueError(L)
		data[C:C+len(B)]=B;data[H:H+len(D)]=D
	elif J==0:
		B,N=_encode_psmct32(E,F,G);C=_raw_offset(A[_I]);I=A[_G]-128
		if len(B)>I:raise ValueError(L)
		data[C:C+len(B)]=B
	else:raise ValueError(f"psm={J} no soportado para import.")
	return bytes(data)
def parse_dbt(data):
	if not _is_dbt(data):return[]
	B=_dbt_header(data);F=B[_N]*4;C=[]
	for D in range(B[_M]):
		E=F+D*_DBT_ENTRY_SIZE
		if E+_DBT_ENTRY_SIZE>len(data):break
		A=_dbt_entry(data,E)
		if not A[_H]or A[_G]<=128:continue
		G,H=_tex0_wh(A[_H]);I=_psm(A[_H]);J,K=_dbt_to_pil(data,A);C.append({_F:D,'w':G,'h':H,_J:I,'entry':A,_B:J,'error':K})
	return C
_PSM_NAMES={0:'PSMCT32 (32bpp)',19:'PSMT8 (8bpp)',20:'PSMT4 (4bpp)'}
_MAX_COLORS_PSM={19:256,20:16}
def _pil_to_qpixmap(img):A=img.convert(_E);data=A.tobytes('raw',_E);B=QImage(data,A.width,A.height,QImage.Format_RGBA8888);return QPixmap.fromImage(B)
def _checker(size):
	B,C=8,Image.new(_E,(size,size))
	for D in range(size):
		for E in range(size):A=200 if(E//B+D//B)%2==0 else 160;C.putpixel((E,D),(A,A,A,255))
	return C
def _thumbnail(img,index,size=_THUMB):
	E=_checker(size);A=img.copy();F=min(size/A.width,size/A.height);H=max(1,round(A.width*F));I=max(1,round(A.height*F));A=A.resize((H,I),Image.NEAREST);E.paste(A,((size-A.width)//2,(size-A.height)//2),A);J=_pil_to_qpixmap(E);C=QPixmap(size,size);C.fill(Qt.transparent);B=QPainter(C);B.drawPixmap(0,0,J);D=QFont();D.setPointSize(8);D.setBold(_D);B.setFont(D);G=str(index)
	for(K,L)in[(-1,0),(1,0),(0,-1),(0,1)]:B.setPen(QColor(0,0,0,220));B.drawText(size-14+K,0+L,14,12,Qt.AlignRight|Qt.AlignTop,G)
	B.setPen(QColor(255,255,255,255));B.drawText(size-14,0,14,12,Qt.AlignRight|Qt.AlignTop,G);B.end();return C
class _LoadWorker(QThread):
	finished=pyqtSignal(list,str)
	def __init__(A,path):super().__init__();A.path=path
	def run(A):
		try:
			data=open(A.path,'rb').read()
			if not _is_dbt(data):A.finished.emit([],'El archivo no parece ser un DBT válido.');return
			B=parse_dbt(data);A.finished.emit(B,'')
		except Exception as C:A.finished.emit([],str(C))
class _ThumbBtn(QPushButton):
	def __init__(A,px,index,parent=_A):super().__init__(parent);A.setCheckable(_D);A.setFixedSize(_THUMB+8,_THUMB+8);A.setIconSize(QSize(_THUMB,_THUMB));A.setIcon(QIcon(px));A.setStyleSheet('\n            QPushButton { border: 2px solid transparent; border-radius: 4px; padding: 1px; background: transparent; }\n            QPushButton:hover { border-color: #6699ff; }\n            QPushButton:checked { border-color: #ffffff; background: rgba(100,150,255,40); }\n        ')
class DbtViewer(QDialog):
	def __init__(A,path=_A,parent=_A):
		super().__init__(parent);A.setWindowFlags(A.windowFlags()&~Qt.WindowContextHelpButtonHint);A.setWindowTitle('DBT Viewer  ·  BT3');A.setFixedWidth(440);A.setMinimumHeight(540);A._textures=[];A._current=-1;A._worker=_A;A._file_path=_A;A._file_data=_A;A._thumb_btns=[];A._pil_px=_A;A._build_ui();A.setAcceptDrops(_D);QApplication.instance().installEventFilter(A)
		if path:A._load(path)
	def resizeEvent(A,event):
		super().resizeEvent(event)
		if A._pil_px and not A._pil_px.isNull():B=A._preview_container.size();C=max(B.width()-8,100);D=max(B.height()-8,100);A._preview.setPixmap(A._pil_px.scaled(C,D,Qt.KeepAspectRatio,Qt.FastTransformation))
	def dragEnterEvent(B,event):
		A=event
		if A.mimeData().hasUrls():
			C=A.mimeData().urls()[0].toLocalFile();ext=os.path.splitext(C)[1].lower()
			if ext=='.dbt':A.acceptProposedAction();return
			if ext=='.png'and B._current>=0:A.acceptProposedAction();return
		A.ignore()
	def dropEvent(A,event):
		B=event.mimeData().urls()[0].toLocalFile();ext=os.path.splitext(B)[1].lower()
		if ext=='.dbt':A._load(B)
		elif ext=='.png'and A._current>=0:A._do_import(B)
	def eventFilter(A,obj,event):
		B=event;from PyQt5.QtCore import QEvent as C
		if B.type()==C.KeyPress and A._textures and A.isVisible():
			if B.key()==Qt.Key_Left:A._select(max(0,A._current-1));return _D
			elif B.key()==Qt.Key_Right:A._select(min(len(A._textures)-1,A._current+1));return _D
		return super().eventFilter(obj,B)
	def closeEvent(A,event):QApplication.instance().removeEventFilter(A);super().closeEvent(event)
	def _build_ui(A):B=QVBoxLayout(A);B.setContentsMargins(8,8,8,8);B.setSpacing(6);A._file_lbl=QLabel('Ningún archivo cargado  ·  arrastra un .dbt');A._file_lbl.setAlignment(Qt.AlignCenter);B.addWidget(A._file_lbl);C=QScrollArea();C.setFixedHeight(_THUMB+40);C.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded);C.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff);C.setWidgetResizable(_D);E=QWidget();A._thumb_row=QHBoxLayout(E);A._thumb_row.setContentsMargins(4,2,4,2);A._thumb_row.setSpacing(3);A._thumb_row.setAlignment(Qt.AlignLeft|Qt.AlignVCenter);C.setWidget(E);B.addWidget(C);A._preview_container=QWidget();A._preview_container.setMinimumHeight(200);F=QVBoxLayout(A._preview_container);F.setContentsMargins(0,0,0,0);A._preview=QLabel('Arrastra un archivo .dbt aquí');A._preview.setAlignment(Qt.AlignCenter);A._preview.setSizePolicy(QSizePolicy.Ignored,QSizePolicy.Ignored);F.addWidget(A._preview);B.addWidget(A._preview_container,1);A._info_lbl=QLabel();A._info_lbl.setAlignment(Qt.AlignCenter);B.addWidget(A._info_lbl);D=QHBoxLayout();A._btn_export=QPushButton('Exportar PNG');A._btn_export.setEnabled(_C);A._btn_export.clicked.connect(A._export_current);A._btn_export_all=QPushButton('Exportar todo');A._btn_export_all.setEnabled(_C);A._btn_export_all.clicked.connect(A._export_all);A._btn_import=QPushButton(_O);A._btn_import.setEnabled(_C);A._btn_import.clicked.connect(A._import_dialog);D.addWidget(A._btn_export);D.addWidget(A._btn_export_all);D.addWidget(A._btn_import);B.addLayout(D)
	def _load(A,path):
		B=path;A._file_path=B;A._file_data=open(B,'rb').read();A._textures=[];A._current=-1;A._thumb_btns=[];A._btn_export.setEnabled(_C);A._btn_export_all.setEnabled(_C);A._btn_import.setEnabled(_C);A._preview.setPixmap(QPixmap());A._preview.setText('Cargando...');A._info_lbl.setText('');A._file_lbl.setText(os.path.basename(B))
		while A._thumb_row.count():
			C=A._thumb_row.takeAt(0).widget()
			if C:C.deleteLater()
		A._worker=_LoadWorker(B);A._worker.finished.connect(A._on_loaded);A._worker.start()
	def _on_loaded(A,textures,error):
		E=error;D=textures
		if E:A._preview.setText(f"Error: {E}");return
		if not D:A._preview.setText('No se encontraron texturas.');return
		A._textures=D
		for(F,B)in enumerate(D):
			if B[_B]:G=_thumbnail(B[_B],B[_F]);C=_ThumbBtn(G,B[_F])
			else:C=_ThumbBtn(QPixmap(),B[_F]);C.setText('✗')
			C.clicked.connect(lambda _,r=F:A._select(r));A._thumb_btns.append(C);A._thumb_row.addWidget(C)
		H=sum(1 for A in D if A[_B]);A._btn_export_all.setEnabled(H>0);A._select(0)
	def _select(A,row):
		C=row
		for(G,H)in enumerate(A._thumb_btns):H.setChecked(G==C)
		A._current=C
		if not 0<=C<len(A._textures):return
		B=A._textures[C]
		if B[_B]is _A:A._preview.setPixmap(QPixmap());A._preview.setText(f"⚠ {B.get("error","error de render")}");A._info_lbl.setText('');A._btn_export.setEnabled(_C);A._btn_import.setEnabled(_C);return
		D=B[_B];E=_pil_to_qpixmap(D);I,J=D.width,D.height;F=A._preview_container.size();K=max(F.width()-8,100);L=max(F.height()-8,100);A._pil_px=E;A._preview.setPixmap(E.scaled(K,L,Qt.KeepAspectRatio,Qt.FastTransformation));A._preview.setText('');M=_PSM_NAMES.get(B[_J],f"psm={B[_J]}");A._info_lbl.setText(f"{I}×{J}px  ·  {M}");A._btn_export.setEnabled(_D);A._btn_import.setEnabled(B[_J]in(0,19,20))
	def _import_dialog(A):
		B,C=QFileDialog.getOpenFileName(A,_O,'',_P)
		if B:A._do_import(B)
	def _do_import(A,png_path):
		F='Error de importación'
		if not 0<=A._current<len(A._textures):return
		B=A._textures[A._current]
		try:C=Image.open(png_path).convert(_E)
		except Exception as D:QMessageBox.critical(A,F,f"No se pudo abrir la imagen:\n{D}");return
		if C.size!=(B['w'],B['h']):QMessageBox.critical(A,F,f"Tamaño incorrecto: esta textura requiere {B["w"]}×{B["h"]}px, pero la imagen es {C.size[0]}×{C.size[1]}px.\nExporta la textura actual como referencia y edítala con ese mismo tamaño.");return
		E=_MAX_COLORS_PSM.get(B[_J])
		if E is not _A:
			G=len({A for A in C.getdata()})
			if G>E:
				I=QMessageBox.question(A,'Colores excedidos',f"Esta imagen tiene {G} colores únicos, pero este formato solo admite {E}.\n\nSe reducirá automáticamente a {E} colores (cuantización) antes de importar. ¿Continuar?",QMessageBox.Yes|QMessageBox.No)
				if I!=QMessageBox.Yes:return
		try:H=_inject_dbt(A._file_data,B['entry'],C)
		except Exception as D:QMessageBox.critical(A,F,str(D));return
		try:
			with open(A._file_path,'wb')as J:J.write(H)
		except Exception as D:QMessageBox.critical(A,F,f"No se pudo guardar el archivo:\n{D}");return
		A._file_data=H;QMessageBox.information(A,'Importación OK',f"Textura #{B[_F]} importada. Archivo guardado.");K=A._current;A._load(A._file_path);A._worker.finished.connect(lambda texs,err,c=K:A._select(c)if not err else _A)
	def _export_current(A):
		if not 0<=A._current<len(A._textures):return
		B=A._textures[A._current]
		if not B[_B]:return
		base=os.path.splitext(os.path.basename(A._file_path or'tex'))[0];C,E=QFileDialog.getSaveFileName(A,'Exportar textura',f"{base}_tex{B[_F]:02d}.png",_P)
		if C:
			try:B[_B].save(C)
			except Exception as D:QMessageBox.critical(A,'Error de exportación',str(D))
	def _export_all(A):
		C=QFileDialog.getExistingDirectory(A,'Selecciona carpeta de exportación')
		if not C:return
		base=os.path.splitext(os.path.basename(A._file_path or'tex'))[0]
		for B in A._textures:
			if B[_B]:
				try:B[_B].save(os.path.join(C,f"{base}_tex{B[_F]:02d}.png"))
				except Exception:0
