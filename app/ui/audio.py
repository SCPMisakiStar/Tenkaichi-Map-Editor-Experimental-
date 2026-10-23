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
	def __init__(A,parent=_A):super().__init__(parent);A._bucle=_A;A._clave=_A;A._sueltos=[];A._timer=QTimer(A);A._timer.setSingleShot(True);A._timer.timeout.connect(A._repetir)
	def disponible(A):return QSoundEffect is not _A
	def _wav(C,datos,frecuencia,nombre):
		B=nombre;A=datos;firma=hashlib.md5(A).hexdigest()[:10];destino=os.path.join(tempfile.gettempdir(),f"bma7_sfx_{B}_{frecuencia}_{firma}.wav")
		if not os.path.isfile(destino):vagtool.a_wav(A,frecuencia,destino,B)
		return destino
	def _efecto(B,ruta,vol):A=QSoundEffect(B);A.setSource(QUrl.fromLocalFile(ruta));A.setVolume(vol);return A
	def una_vez(A,datos,frecuencia,nombre,vol=_A):
		B=datos
		if QSoundEffect is _A or not B:return
		C=A._efecto(A._wav(B,frecuencia,nombre),BASE if vol is _A else float(vol));A._sueltos=[A for A in A._sueltos if A.isPlaying()][-4:];A._sueltos.append(C);C.play()
	def bucle(A,datos,frecuencia,nombre,nivel=_B):
		C=nivel;B=datos;clave=hashlib.md5(B).hexdigest(),frecuencia
		if QSoundEffect is _A or not B:A.parar();return
		if A._bucle is not _A and clave==A._clave:A._bucle.setVolume(volumen(C));return
		A.parar();A._clave=clave;A._bucle=A._efecto(A._wav(B,frecuencia,nombre),volumen(C));A._bucle.playingChanged.connect(A._encolar);A._bucle.play()
	def _encolar(A):
		if A._bucle is not _A and not A._bucle.isPlaying():A._timer.start(random.randint(*PAUSA))
	def _repetir(A):
		if A._bucle is not _A:A._bucle.play()
	def parar(A):
		A._timer.stop()
		if A._bucle is not _A:A._bucle.playingChanged.disconnect();A._bucle.stop()
		A._bucle=_A;A._clave=_A
