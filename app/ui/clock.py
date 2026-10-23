_B=False
_A=True
from PyQt5.QtCore import Qt,QTimer,pyqtSignal
from PyQt5.QtWidgets import QWidget,QHBoxLayout,QPushButton,QSlider,QLabel,QCheckBox,QComboBox
from..core.idioma import t as _tr
PASOS=1000
VELOCIDADES=('0.25x',.25),('0.5x',.5),('1x',1.),('2x',2.)
UNIDADES_POR_SEGUNDO=3e1
ALTO_BOTON=34
TAM_ICONO=15
ALTO_BARRA=26
class Clock(QWidget):
	time_changed=pyqtSignal(float);playing_changed=pyqtSignal(bool)
	def __init__(A,parent=None):
		super().__init__(parent);A.lo=.0;A.hi=6e1;A._t=.0;A._playing=_B;B=QHBoxLayout(A);B.setContentsMargins(0,4,0,4);B.setSpacing(10);A.btn=QPushButton(_tr('▶'));A.btn.setFixedSize(ALTO_BOTON,ALTO_BOTON);A.btn.setStyleSheet(f"font-size: {TAM_ICONO}px; padding: 0px;");A.btn.setToolTip(_tr('Reproducir o pausar  (Espacio)'));A.btn.clicked.connect(A.toggle);B.addWidget(A.btn);A.btn_stop=QPushButton(_tr('■'));A.btn_stop.setFixedSize(ALTO_BOTON,ALTO_BOTON);A.btn_stop.setStyleSheet(f"font-size: {TAM_ICONO}px; padding: 0px;");A.btn_stop.setToolTip(_tr('Volver al inicio'));A.btn_stop.clicked.connect(A.stop);B.addWidget(A.btn_stop);A.slider=QSlider(Qt.Horizontal);A.slider.setRange(0,PASOS);A.slider.setMinimumHeight(ALTO_BARRA);A.slider.setStyleSheet('QSlider::groove:horizontal { height: 10px; border-radius: 5px; }QSlider::handle:horizontal { width: 16px; margin: -5px 0; border-radius: 8px; }');A.slider.valueChanged.connect(A._on_slider);B.addWidget(A.slider,1);A.lbl=QLabel();A.lbl.setMinimumWidth(96);A.lbl.setAlignment(Qt.AlignRight|Qt.AlignVCenter);B.addWidget(A.lbl);A.combo=QComboBox()
		for(C,D)in VELOCIDADES:A.combo.addItem(C)
		A.combo.setCurrentIndex(2);A.combo.setFixedWidth(80);A.combo.setMinimumHeight(ALTO_BOTON-6);B.addWidget(A.combo);A.chk_loop=QCheckBox(_tr('Bucle'));A.chk_loop.setChecked(_A);B.addWidget(A.chk_loop);A._timer=QTimer(A);A._timer.timeout.connect(A._tick);A._timer.setInterval(33);A._refresh()
	@property
	def time(self):return self._t
	@property
	def playing(self):return self._playing
	def set_range(A,lo,hi):A.lo=float(lo);A.hi=float(max(hi,lo+1.));A.set_time(A.lo)
	def set_time(A,t,emit=_A):
		A._t=max(A.lo,min(A.hi,float(t)));A.slider.blockSignals(_A);A.slider.setValue(int(round((A._t-A.lo)/(A.hi-A.lo)*PASOS)));A.slider.blockSignals(_B);A._refresh()
		if emit:A.time_changed.emit(A._t)
	def play(A):
		if A._playing:return
		if A._t>=A.hi:A.set_time(A.lo)
		A._playing=_A;A._timer.start();A._refresh();A.playing_changed.emit(_A)
	def pause(A):
		if not A._playing:return
		A._playing=_B;A._timer.stop();A._refresh();A.playing_changed.emit(_B)
	def toggle(A):A.pause()if A._playing else A.play()
	def stop(A):A.pause();A.set_time(A.lo)
	def speed(A):return VELOCIDADES[max(0,A.combo.currentIndex())][1]
	def _tick(A):
		C=UNIDADES_POR_SEGUNDO*A.speed()*A._timer.interval()/1e3;B=A._t+C
		if B>=A.hi:
			if A.chk_loop.isChecked():B=A.lo
			else:B=A.hi;A.pause()
		A.set_time(B)
	def _on_slider(A,valor):A.set_time(A.lo+(A.hi-A.lo)*valor/float(PASOS))
	def _refresh(A):A.btn.setText('⏸'if A._playing else'▶');A.lbl.setText(_tr('{0:.1f} / {1:.0f}').format(A._t,A.hi))
