from PyQt5.QtWidgets import QMessageBox
NOMBRE='Tenkaichi Map Editor'
AUTOR='Los ijue30s'
FIRMA=f"By {AUTOR}"
TITULO=f"{NOMBRE} — {FIRMA}"
CANAL='https://www.youtube.com/@los-ijue30s'
WEB='https://los-ijue30s-web.kkmarquito.workers.dev/'
DONAR='https://paypal.me/marquitok'
COLABORAN=('L.D.R_MODS ッ','https://www.youtube.com/@LDR_MODS','Sus mapas ayudaron a la investigación del formato.'),('migeru_ao','https://www.youtube.com/@migeru_ao','Sugerencias e información.'),('Zero Devs','https://www.youtube.com/@Zero-Devs','Autor de GU, de gran ayuda para entender el formato.')
def firmar(texto):A=texto;A=(A or'').rstrip();return f"{A}\n\n{FIRMA}"if A else FIRMA
def error(parent,titulo,texto):return QMessageBox.critical(parent,titulo,firmar(texto))
def aviso(parent,titulo,texto):return QMessageBox.warning(parent,titulo,firmar(texto))
def info(parent,titulo,texto):return QMessageBox.information(parent,titulo,firmar(texto))
def pregunta(parent,titulo,texto):return QMessageBox.question(parent,titulo,firmar(texto),QMessageBox.Yes|QMessageBox.No,QMessageBox.Yes)==QMessageBox.Yes
