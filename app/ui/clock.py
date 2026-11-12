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
	def __init__(self,parent=None):
		super().__init__(parent);self.lo=.0;self.hi=6e1;self._t=.0;self._playing=_B;A=QHBoxLayout(self);A.setContentsMargins(0,4,0,4);A.setSpacing(10);self.btn=QPushButton(_tr('▶'));self.btn.setFixedSize(ALTO_BOTON,ALTO_BOTON);self.btn.setStyleSheet(f"font-size: {TAM_ICONO}px; padding: 0px;");self.btn.setToolTip(_tr('Reproducir o pausar  (Espacio)'));self.btn.clicked.connect(self.toggle);A.addWidget(self.btn);self.btn_stop=QPushButton(_tr('■'));self.btn_stop.setFixedSize(ALTO_BOTON,ALTO_BOTON);self.btn_stop.setStyleSheet(f"font-size: {TAM_ICONO}px; padding: 0px;");self.btn_stop.setToolTip(_tr('Volver al inicio'));self.btn_stop.clicked.connect(self.stop);A.addWidget(self.btn_stop);self.slider=QSlider(Qt.Horizontal);self.slider.setRange(0,PASOS);self.slider.setMinimumHeight(ALTO_BARRA);self.slider.setStyleSheet('QSlider::groove:horizontal { height: 10px; border-radius: 5px; }QSlider::handle:horizontal { width: 16px; margin: -5px 0; border-radius: 8px; }');self.slider.valueChanged.connect(self._on_slider);A.addWidget(self.slider,1);self.lbl=QLabel();self.lbl.setMinimumWidth(96);self.lbl.setAlignment(Qt.AlignRight|Qt.AlignVCenter);A.addWidget(self.lbl);self.combo=QComboBox()
		for(B,C)in VELOCIDADES:self.combo.addItem(B)
		self.combo.setCurrentIndex(2);self.combo.setFixedWidth(80);self.combo.setMinimumHeight(ALTO_BOTON-6);A.addWidget(self.combo);self.chk_loop=QCheckBox(_tr('Bucle'));self.chk_loop.setChecked(_A);A.addWidget(self.chk_loop);self._timer=QTimer(self);self._timer.timeout.connect(self._tick);self._timer.setInterval(33);self._refresh()
	@property
	def time(self):return self._t
	@property
	def playing(self):return self._playing
	def set_range(self,lo,hi):self.lo=float(lo);self.hi=float(max(hi,lo+1.));self.set_time(self.lo)
	def set_time(self,t,emit=_A):
		self._t=max(self.lo,min(self.hi,float(t)));self.slider.blockSignals(_A);self.slider.setValue(int(round((self._t-self.lo)/(self.hi-self.lo)*PASOS)));self.slider.blockSignals(_B);self._refresh()
		if emit:self.time_changed.emit(self._t)
	def play(self):
		if self._playing:return
		if self._t>=self.hi:self.set_time(self.lo)
		self._playing=_A;self._timer.start();self._refresh();self.playing_changed.emit(_A)
	def pause(self):
		if not self._playing:return
		self._playing=_B;self._timer.stop();self._refresh();self.playing_changed.emit(_B)
	def toggle(self):self.pause()if self._playing else self.play()
	def stop(self):self.pause();self.set_time(self.lo)
	def speed(self):return VELOCIDADES[max(0,self.combo.currentIndex())][1]
	def _tick(self):
		A=UNIDADES_POR_SEGUNDO*self.speed()*self._timer.interval()/1e3;t=self._t+A
		if t>=self.hi:
			if self.chk_loop.isChecked():t=self.lo
			else:t=self.hi;self.pause()
		self.set_time(t)
	def _on_slider(self,valor):self.set_time(self.lo+(self.hi-self.lo)*valor/float(PASOS))
	def _refresh(self):self.btn.setText('⏸'if self._playing else'▶');self.lbl.setText(_tr('{0:.1f} / {1:.0f}').format(self._t,self.hi))
