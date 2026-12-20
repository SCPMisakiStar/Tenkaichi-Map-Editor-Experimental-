import json
import os

from . import recursos, settings

CARPETA = "lang"
BASE = "es"
IDIOMAS = (
    ("es", "Español"),
    ("en", "English"),
    ("pt_BR", "Português (Brasil)"),
)

_actual = None
_tabla = {}


def disponibles():
    return list(IDIOMAS)


def nombre(codigo):
    return dict(IDIOMAS).get(codigo, codigo)


def guardado():
    codigo = settings.get_value("idioma", "")
    return codigo if codigo in dict(IDIOMAS) else BASE


def actual():
    if _actual is None:
        cargar(guardado())
    return _actual


def cargar(codigo):
    global _actual, _tabla

    _actual = codigo if codigo in dict(IDIOMAS) else BASE
    _tabla = {}

    if _actual == BASE:
        return _actual

    ruta = recursos.assets(CARPETA, f"{_actual}.json")
    if os.path.isfile(ruta):
        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                traducciones = json.load(archivo)
            if isinstance(traducciones, dict):
                _tabla = {
                    clave: valor
                    for clave, valor in traducciones.items()
                    if isinstance(clave, str)
                    and isinstance(valor, str)
                    and valor
                }
        except (OSError, ValueError, TypeError):
            _tabla = {}

    return _actual


def establecer(codigo):
    codigo = codigo if codigo in dict(IDIOMAS) else BASE
    settings.set_value("idioma", codigo)
    return cargar(codigo)


def t(texto):
    if _actual is None:
        cargar(guardado())

    if texto in _tabla:
        return _tabla[texto]
    if "|" in texto:
        return texto.split("|", 1)[1]
    return texto
