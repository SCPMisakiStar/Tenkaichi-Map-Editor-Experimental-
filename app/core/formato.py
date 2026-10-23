from.import bma7
from.BT3 import bma3_BT3 as bma3
from.BT3.pck2_BT3 import Pck2,detect as es_bt3
from.idioma import t as _tr
from.pck1 import Pck1
TTT='TTT'
BT3='BT3'
NOMBRES={TTT:'TTT',BT3:'BT3'}
LIMITE={TTT:1138688,BT3:7124096}
def detectar(raw):return BT3 if es_bt3(raw)else TTT
def leer(path):
	with open(path,'rb')as A:return A.read()
def abrir(path,raw=None,load_vertices=True):
	A=raw
	if A is None:A=leer(path)
	fmt=detectar(A);C=(Pck2 if fmt==BT3 else Pck1).from_bytes(A,path);B=C.find_map()
	if B is None:raise ValueError(_tr('este pak no incluye ningun mapa'))
	D=bma3 if fmt==BT3 else bma7;return fmt,C,B,D.parse(B.data,load_vertices)
def codec_de(fmt):return bma3 if fmt==BT3 else bma7
def integridad(fmt,m):return codec_de(fmt).integrity(m)
