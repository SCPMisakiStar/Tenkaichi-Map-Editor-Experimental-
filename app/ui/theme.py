GOLD='#DEA001'
STEEL='#BDBDBD'
EMBER='#E25F03'
BG='#17181B'
PANEL='#1E1F23'
CARD='#25272C'
LINE='#33363D'
TEXT='#DCDCDC'
DIM='#8A8D95'
STYLE=f"""
QWidget {{ background: {BG}; color: {TEXT}; font-size: 12px; }}
QMainWindow, QDialog {{ background: {BG}; }}
QLabel, QCheckBox, QToolButton {{ background: transparent; }}

QFrame#panel {{ background: {PANEL}; border: 1px solid {LINE}; border-radius: 6px; }}
QFrame#card {{ background: {CARD}; border: 1px solid {LINE}; border-radius: 5px; }}
QPushButton#danger {{ background: {GOLD}; border: 0; color: #17181B; font-weight: 600; }}
QPushButton#danger:hover {{ background: #F0B01A; }}
QPushButton#danger:disabled {{ background: #2A2D33; color: #5A5D64; }}
QFrame#sep {{ background: {LINE}; max-height: 1px; border: 0; }}

QLabel#h1 {{ font-size: 15px; font-weight: 600; color: {TEXT}; }}
QLabel#h2 {{ font-size: 12px; font-weight: 600; color: {STEEL}; }}
QLabel#dim {{ color: {DIM}; }}
QLabel#accent {{ color: {GOLD}; font-weight: 600; }}

QPushButton {{
    background: {CARD}; border: 1px solid {LINE}; border-radius: 5px;
    padding: 6px 14px; color: {TEXT};
}}
QPushButton:hover {{ background: #2E3138; border-color: #4A4E57; }}
QPushButton:pressed {{ background: #202227; }}
QPushButton:disabled {{ color: #5A5D64; border-color: #2A2D33; }}
QPushButton#primary {{ background: {GOLD}; border: 0; color: #17181B; font-weight: 600; }}
QPushButton#primary:hover {{ background: #F0B01A; }}
QPushButton#primary:disabled {{ background: #2A2D33; color: #5A5D64; }}
QPushButton#ghost {{ background: transparent; border: 0; padding: 4px 8px; color: {DIM}; }}
QPushButton#preset, QToolButton#preset {{
    background: {PANEL}; border: 1px solid {LINE}; border-radius: 6px;
    color: {STEEL}; font-weight: 600; font-size: 11px;
}}
QPushButton#preset:hover, QToolButton#preset:hover {{
    background: {CARD}; border-color: {GOLD}; color: {TEXT};
}}
QPushButton#preset:checked, QToolButton#preset:checked {{
    background: {CARD}; border: 2px solid {GOLD}; color: {TEXT};
}}
QPushButton#preset:disabled, QToolButton#preset:disabled {{
    color: #4A4D54; border-color: #2A2D33;
}}
QPushButton#ghost:hover {{ color: {TEXT}; }}

QToolButton {{ background: transparent; border: 0; color: {STEEL}; padding: 4px; text-align: left; }}
QToolButton:hover {{ color: {TEXT}; }}
QToolButton#section {{ font-weight: 600; font-size: 12px; padding: 7px 6px; }}

QTreeWidget, QListWidget, QTableWidget, QPlainTextEdit {{
    background: {PANEL}; border: 1px solid {LINE}; border-radius: 5px;
    alternate-background-color: #212328; outline: 0;
}}
QTreeWidget::item, QListWidget::item {{ padding: 3px 2px; }}
QTreeWidget::item:selected, QListWidget::item:selected, QTableWidget::item:selected {{
    background: {GOLD}; color: #17181B;
}}
QHeaderView::section {{
    background: {CARD}; border: 0; border-bottom: 1px solid {LINE};
    padding: 5px; color: {DIM};
}}

QTabWidget::pane {{ border: 0; top: -1px; }}
QTabBar {{ background: transparent; }}
QTabBar::tab {{
    background: transparent; border: 0; border-bottom: 2px solid transparent;
    padding: 9px 12px; margin-right: 12px; color: {DIM};
}}
QTabBar::tab:hover {{ color: {TEXT}; }}
QTabBar::tab:selected {{ color: {GOLD}; border-bottom: 2px solid {GOLD}; }}
QTabBar#sub::tab {{ padding: 6px 10px; margin-right: 8px; color: {DIM}; }}
QTabBar#sub::tab:hover {{ color: {TEXT}; }}
QTabBar#sub::tab:selected {{ color: {TEXT}; border-bottom: 2px solid #8A9199; }}

QCheckBox {{ spacing: 7px; color: {TEXT}; }}
QCheckBox::indicator {{
    width: 14px; height: 14px; border: 1px solid #4A4E57;
    border-radius: 3px; background: {CARD};
}}
QCheckBox::indicator:checked {{ background: {GOLD}; border-color: {GOLD}; }}
QCheckBox::indicator:hover {{ border-color: {GOLD}; }}

QTreeView::indicator, QTreeWidget::indicator {{
    width: 13px; height: 13px; border: 1px solid #4A4E57;
    border-radius: 3px; background: {CARD};
}}
QTreeView::indicator:unchecked, QTreeWidget::indicator:unchecked {{ background: {CARD}; }}
QTreeView::indicator:checked, QTreeWidget::indicator:checked {{
    background: {GOLD}; border-color: {GOLD};
}}
QTreeView::indicator:hover, QTreeWidget::indicator:hover {{ border-color: {GOLD}; }}

QSlider::groove:horizontal {{ height: 4px; background: {LINE}; border-radius: 2px; }}
QSlider::handle:horizontal {{
    background: {STEEL}; width: 12px; margin: -5px 0; border-radius: 6px;
}}
QSlider::handle:horizontal:hover {{ background: {GOLD}; }}
QSlider::sub-page:horizontal {{ background: {GOLD}; border-radius: 2px; }}

QComboBox, QSpinBox, QDoubleSpinBox, QLineEdit {{
    background: {CARD}; border: 1px solid {LINE}; border-radius: 4px; padding: 4px 6px;
}}
QComboBox:disabled, QSpinBox:disabled, QDoubleSpinBox:disabled,
QLineEdit:disabled {{
    background: #24262B; border-color: #2A2D33; color: #5A5D64;
}}
QLabel:disabled {{ color: #5A5D64; }}
QCheckBox:disabled {{ color: #5A5D64; }}
QComboBox::drop-down {{ border: 0; width: 16px; }}
QComboBox QAbstractItemView {{ background: {PANEL}; border: 1px solid {LINE}; }}

QScrollBar:vertical {{ background: transparent; width: 10px; margin: 0; }}
QScrollBar::handle:vertical {{ background: #3B3E46; border-radius: 5px; min-height: 26px; }}
QScrollBar::handle:vertical:hover {{ background: #4E525C; }}
QScrollBar:horizontal {{ background: transparent; height: 10px; }}
QScrollBar::handle:horizontal {{ background: #3B3E46; border-radius: 5px; min-width: 26px; }}
QScrollBar::add-line, QScrollBar::sub-line {{ height: 0; width: 0; }}
QScrollBar::add-page, QScrollBar::sub-page {{ background: transparent; }}

QSplitter::handle {{ background: transparent; }}
QMenu {{
    background: {PANEL}; border: 1px solid {LINE}; border-radius: 6px; padding: 5px;
}}
QMenu::item {{ padding: 7px 20px; border-radius: 4px; color: {TEXT}; }}
QMenu::item:selected {{ background: {GOLD}; color: {BG}; }}
QMenu::separator {{ height: 1px; background: {LINE}; margin: 4px 8px; }}

QToolTip {{
    background: {CARD}; color: {TEXT}; border: 1px solid {LINE};
    padding: 5px; max-width: 320px;
}}
"""
ARROW_QSS='\nQTreeView::branch:has-children:!has-siblings:closed,\nQTreeView::branch:closed:has-children:has-siblings {\n    border-image: none; image: url(%(right)s);\n}\nQTreeView::branch:open:has-children:!has-siblings,\nQTreeView::branch:open:has-children:has-siblings {\n    border-image: none; image: url(%(down)s);\n}\nQTreeView::branch:has-children:!has-siblings:closed:hover,\nQTreeView::branch:closed:has-children:has-siblings:hover {\n    image: url(%(right_hi)s);\n}\nQTreeView::branch:open:has-children:!has-siblings:hover,\nQTreeView::branch:open:has-children:has-siblings:hover {\n    image: url(%(down_hi)s);\n}\n'
def palette():from PyQt5.QtGui import QColor as C,QPalette as A;B=A();B.setColor(A.Window,C(BG));B.setColor(A.Base,C(PANEL));B.setColor(A.AlternateBase,C('#212328'));B.setColor(A.Text,C(TEXT));B.setColor(A.WindowText,C(TEXT));B.setColor(A.ButtonText,C(TEXT));B.setColor(A.Button,C(CARD));B.setColor(A.Highlight,C(GOLD));B.setColor(A.HighlightedText,C(BG));B.setColor(A.ToolTipBase,C(CARD));B.setColor(A.ToolTipText,C(TEXT));return B
def build_arrows(folder):
	G=False;import os;from PyQt5.QtCore import Qt,QPointF as A;from PyQt5.QtGui import QColor as H,QPainter as D,QPixmap as I,QPolygonF as E;paths={}
	for(name,color,J)in(('right',STEEL,G),('down',STEEL,True),('right_hi',GOLD,G),('down_hi',GOLD,True)):
		C=I(12,12);C.fill(Qt.transparent);B=D(C);B.setRenderHint(D.Antialiasing);B.setBrush(H(color));B.setPen(Qt.NoPen)
		if J:F=E([A(2.5,4.),A(9.5,4.),A(6.,8.5)])
		else:F=E([A(4.,2.5),A(8.5,6.),A(4.,9.5)])
		B.drawPolygon(F);B.end();path=os.path.join(folder,f"arrow_{name}.png");C.save(path,'PNG');paths[name]=path.replace(os.sep,'/')
	return ARROW_QSS%paths
def estilo_sliders(app):
	A=None;from PyQt5.QtCore import Qt;from PyQt5.QtWidgets import QProxyStyle as B,QStyle as C
	class D(B):
		def styleHint(self,hint,option=A,widget=A,data=A):
			if hint==C.SH_Slider_AbsoluteSetButtons:return int(Qt.LeftButton|Qt.MiddleButton)
			return super().styleHint(hint,option,widget,data)
	app.setStyle(D(app.style().objectName()))
