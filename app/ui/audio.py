_B='alto'
_A=None
import hashlib,os,random,tempfile
from PyQt5.QtCore import QObject,QTimer,QUrl
try:from PyQt5.QtMultimedia import QSoundEffect
except ImportError:QSoundEffect=_A
from..core import vagtool
BASE=.216
GOLPE=.144
NIVELES={_B:1.,'medio':.5,'bajo':.4}
PAUSA=500,1000
def volumen(nivel=_B):return BASE*NIVELES.get(nivel,1.)
class Player(QObject):
	def __init__(self,parent=_A):super().__init__(parent);self._bucle=_A;self._clave=_A;self._sueltos=[];self._timer=QTimer(self);self._timer.setSingleShot(True);self._timer.timeout.connect(self._repetir)
	def disponible(self):return QSoundEffect is not _A
	def _wav(self,datos,frecuencia,nombre):
		B=nombre;A=datos;firma=hashlib.md5(A).hexdigest()[:10];destino=os.path.join(tempfile.gettempdir(),f"bma7_sfx_{B}_{frecuencia}_{firma}.wav")
		if not os.path.isfile(destino):vagtool.a_wav(A,frecuencia,destino,B)
		return destino
	def _efecto(self,ruta,vol):A=QSoundEffect(self);A.setSource(QUrl.fromLocalFile(ruta));A.setVolume(vol);return A
	def una_vez(self,datos,frecuencia,nombre,vol=_A):
		A=datos
		if QSoundEffect is _A or not A:return
		B=self._efecto(self._wav(A,frecuencia,nombre),BASE if vol is _A else float(vol));self._sueltos=[x for x in self._sueltos if x.isPlaying()][-4:];self._sueltos.append(B);B.play()
	def bucle(self,datos,frecuencia,nombre,nivel=_B):
		B=nivel;A=datos;clave=hashlib.md5(A).hexdigest(),frecuencia
		if QSoundEffect is _A or not A:self.parar();return
		if self._bucle is not _A and clave==self._clave:self._bucle.setVolume(volumen(B));return
		self.parar();self._clave=clave;self._bucle=self._efecto(self._wav(A,frecuencia,nombre),volumen(B));self._bucle.playingChanged.connect(self._encolar);self._bucle.play()
	def _encolar(self):
		if self._bucle is not _A and not self._bucle.isPlaying():self._timer.start(random.randint(*PAUSA))
	def _repetir(self):
		if self._bucle is not _A:self._bucle.play()
	def parar(self):
		self._timer.stop()
		if self._bucle is not _A:self._bucle.playingChanged.disconnect();self._bucle.stop()
		self._bucle=_A;self._clave=_A
