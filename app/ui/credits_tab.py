from PyQt5.QtCore import Qt,QUrl
from PyQt5.QtGui import QDesktopServices,QPixmap
from PyQt5.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QFrame,QPushButton,QScrollArea,QSizePolicy
from.import marca
from.theme import DIM,GOLD,LINE
from..core import recursos
from..core.idioma import t as _tr
MARCA_PNG='marca.png'
ANCHO_MARCA=340
ANCHO_CAJA=560
def _boton(texto,url):b=QPushButton(texto);b.setCursor(Qt.PointingHandCursor);b.setMinimumWidth(150);b.setStyleSheet(f"QPushButton {{ background: transparent; border: 1px solid {LINE}; border-radius: 5px; padding: 7px 16px; color: {GOLD}; font-weight: 600; }}QPushButton:hover {{ background: {GOLD}; border-color: {GOLD}; color: #17181B; }}QPushButton:pressed {{ background: #B98600; border-color: #B98600; color: #17181B; }}");b.clicked.connect(lambda:QDesktopServices.openUrl(QUrl(url)));return b
def _enlace(texto,url):lab=QLabel(f'<a href="{url}" style="color:{GOLD}; text-decoration:none;">{texto}</a>');lab.setOpenExternalLinks(True);lab.setCursor(Qt.PointingHandCursor);lab.setTextInteractionFlags(Qt.TextBrowserInteraction);return lab
def _texto(contenido,color=DIM):lab=QLabel(contenido);lab.setWordWrap(True);lab.setStyleSheet(f"color: {color};");return lab
class CreditsTab(QWidget):
	def __init__(self,parent=None):
		super().__init__(parent);I=QVBoxLayout(self);I.setContentsMargins(0,8,0,0);A=QScrollArea();A.setWidgetResizable(True);A.setFrameShape(QScrollArea.NoFrame);A.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);E=QWidget();col=QVBoxLayout(E);col.setContentsMargins(24,20,24,24);col.setSpacing(10);col.setAlignment(Qt.AlignHCenter);self.logo=QLabel();self.logo.setAlignment(Qt.AlignCenter);J=QPixmap(recursos.assets(MARCA_PNG))
		if not J.isNull():self.logo.setPixmap(J.scaled(ANCHO_MARCA,ANCHO_MARCA,Qt.KeepAspectRatio,Qt.SmoothTransformation))
		col.addWidget(self.logo);F=QLabel(marca.NOMBRE);F.setAlignment(Qt.AlignCenter);F.setStyleSheet('font-size: 22px; font-weight: 700;');col.addWidget(F);K=_texto(_tr('Editor de mapas para la serie Dragon Ball Z: Tenkaichi'));K.setAlignment(Qt.AlignCenter);col.addWidget(K);G=QLabel(marca.AUTOR);G.setAlignment(Qt.AlignCenter);G.setStyleSheet(f"color: {GOLD}; font-size: 16px; font-weight: 700;");col.addWidget(G);B=QHBoxLayout();B.setAlignment(Qt.AlignHCenter);B.setSpacing(12)
		for(M,url)in(('YouTube',marca.CANAL),(_tr('Página web'),marca.WEB),(_tr('Donaciones'),marca.DONAR)):B.addWidget(_boton(M,url))
		col.addLayout(B);col.addSpacing(6);sep=QFrame();sep.setFrameShape(QFrame.HLine);sep.setStyleSheet(f"color: {LINE};");sep.setFixedWidth(ANCHO_CAJA);col.addWidget(sep,0,Qt.AlignHCenter);H=QLabel(_tr('Agradecimientos'));H.setAlignment(Qt.AlignCenter);H.setStyleSheet('font-size: 14px; font-weight: 600;');col.addWidget(H)
		for(N,url,O)in marca.COLABORAN:C=QFrame();C.setObjectName('card');C.setFixedWidth(ANCHO_CAJA);D=QVBoxLayout(C);D.setContentsMargins(14,10,14,12);D.setSpacing(4);D.addWidget(_enlace(N,url));D.addWidget(_texto(_tr(O)));col.addWidget(C,0,Qt.AlignHCenter)
		col.addSpacing(6);L=_texto(marca.FIRMA);L.setAlignment(Qt.AlignCenter);col.addWidget(L);col.addStretch(1);E.setSizePolicy(QSizePolicy.Preferred,QSizePolicy.Preferred);A.setWidget(E);I.addWidget(A)
