"""Fuente de títulos de Mu para teléfonos.

iOS no trae Impact ni Arial Black, así que en el iPhone los títulos de Mu caían en una
letra delgada. Este módulo incrusta Anton (licencia OFL, solo latín, ~12 KB) como
respaldo: donde existe Impact se sigue usando Impact; donde no, se usa Anton.

Uso:  from fuente_titulos import FONT_FACE, DISPLAY
      css = FONT_FACE + "h1{font:900 40px " + DISPLAY + "}"
"""
import base64
from pathlib import Path

_WOFF2 = Path(__file__).resolve().parents[2] / ".claude/skills/mu/fuentes/anton-latin.woff2"
FAMILIA = "MuTitulos"
DISPLAY = f"Impact,'{FAMILIA}','Arial Black',sans-serif"
_RANGO = ("U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,"
          "U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD")


def font_face() -> str:
    """@font-face con la fuente incrustada; cadena vacía si falta el archivo."""
    if not _WOFF2.exists():
        return ""
    b64 = base64.b64encode(_WOFF2.read_bytes()).decode()
    # 400 900: Anton tiene un solo peso; así el navegador no le inventa una negrita.
    return (f"@font-face{{font-family:'{FAMILIA}';font-style:normal;font-weight:400 900;font-display:swap;"
            f"src:url(data:font/woff2;base64,{b64}) format('woff2');unicode-range:{_RANGO}}}\n")


FONT_FACE = font_face()

if __name__ == "__main__":
    print(FONT_FACE[:120] + "…", len(FONT_FACE), "caracteres")
