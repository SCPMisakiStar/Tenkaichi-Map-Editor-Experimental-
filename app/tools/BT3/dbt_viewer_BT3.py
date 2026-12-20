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
from ...core.BT3.texture_codec import (
    _psm, _tex0_wh, _ps2_alpha, _is_dbt, _dbt_header, _dbt_entry,
    _raw_offset, _dbt_extract_raw, _transform_to_bmp_order,
    _interlacing, _tex_to_0x, _reorder_pixel_data, _reorder_pal_data,
    _transform_to_bmp_order_inv, _interlacing_inv,
    _reorder_pixel_data_inv, _tex_to_0x_inv, _reorder_pal_data_inv,
    _indexado_a_pil, _dbt_to_pil, _quantize_rgba,
    _encode_psmt8, _encode_psmt4, _encode_psmct32, _inject_dbt,
    parse_dbt,
)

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
