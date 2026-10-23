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
def _boton(texto,url):A=QPushButton(texto);A.setCursor(Qt.PointingHandCursor);A.setMinimumWidth(150);A.setStyleSheet(f"QPushButton {{ background: transparent; border: 1px solid {LINE}; border-radius: 5px; padding: 7px 16px; color: {GOLD}; font-weight: 600; }}QPushButton:hover {{ background: {GOLD}; border-color: {GOLD}; color: #17181B; }}QPushButton:pressed {{ background: #B98600; border-color: #B98600; color: #17181B; }}");A.clicked.connect(lambda:QDesktopServices.openUrl(QUrl(url)));return A
def _enlace(texto,url):A=QLabel(f'<a href="{url}" style="color:{GOLD}; text-decoration:none;">{texto}</a>');A.setOpenExternalLinks(True);A.setCursor(Qt.PointingHandCursor);A.setTextInteractionFlags(Qt.TextBrowserInteraction);return A
def _texto(contenido,color=DIM):A=QLabel(contenido);A.setWordWrap(True);A.setStyleSheet(f"color: {color};");return A
class CreditsTab(QWidget):
	def __init__(B,parent=None):
		super().__init__(parent);M=QVBoxLayout(B);M.setContentsMargins(0,8,0,0);C=QScrollArea();C.setWidgetResizable(True);C.setFrameShape(QScrollArea.NoFrame);C.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff);H=QWidget();A=QVBoxLayout(H);A.setContentsMargins(24,20,24,24);A.setSpacing(10);A.setAlignment(Qt.AlignHCenter);B.logo=QLabel();B.logo.setAlignment(Qt.AlignCenter);N=QPixmap(recursos.assets(MARCA_PNG))
		if not N.isNull():B.logo.setPixmap(N.scaled(ANCHO_MARCA,ANCHO_MARCA,Qt.KeepAspectRatio,Qt.SmoothTransformation))
		A.addWidget(B.logo);I=QLabel(marca.NOMBRE);I.setAlignment(Qt.AlignCenter);I.setStyleSheet('font-size: 22px; font-weight: 700;');A.addWidget(I);O=_texto(_tr('Editor de mapas para la serie Dragon Ball Z: Tenkaichi'));O.setAlignment(Qt.AlignCenter);A.addWidget(O);J=QLabel(marca.AUTOR);J.setAlignment(Qt.AlignCenter);J.setStyleSheet(f"color: {GOLD}; font-size: 16px; font-weight: 700;");A.addWidget(J);D=QHBoxLayout();D.setAlignment(Qt.AlignHCenter);D.setSpacing(12)
		for(Q,K)in(('YouTube',marca.CANAL),(_tr('Página web'),marca.WEB),(_tr('Donaciones'),marca.DONAR)):D.addWidget(_boton(Q,K))
		A.addLayout(D);A.addSpacing(6);E=QFrame();E.setFrameShape(QFrame.HLine);E.setStyleSheet(f"color: {LINE};");E.setFixedWidth(ANCHO_CAJA);A.addWidget(E,0,Qt.AlignHCenter);L=QLabel(_tr('Agradecimientos'));L.setAlignment(Qt.AlignCenter);L.setStyleSheet('font-size: 14px; font-weight: 600;');A.addWidget(L)
		for(R,K,S)in marca.COLABORAN:F=QFrame();F.setObjectName('card');F.setFixedWidth(ANCHO_CAJA);G=QVBoxLayout(F);G.setContentsMargins(14,10,14,12);G.setSpacing(4);G.addWidget(_enlace(R,K));G.addWidget(_texto(_tr(S)));A.addWidget(F,0,Qt.AlignHCenter)
		A.addSpacing(6);P=_texto(marca.FIRMA);P.setAlignment(Qt.AlignCenter);A.addWidget(P);A.addStretch(1);H.setSizePolicy(QSizePolicy.Preferred,QSizePolicy.Preferred);C.setWidget(H);M.addWidget(C)
