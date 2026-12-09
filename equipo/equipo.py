#!/usr/bin/env python3
"""Gestión del equipo (RIMAC, interno): sprints, tareas, capacidad y ausencias, cifrados en el repositorio.

Espacio AISLADO de Mu: ningún script de research/ lo lee, no entra al corpus de "Pregúntale a Mu" ni al grafo.
La interfaz para consultarlo se construirá aparte.

Cada entrada se cifra con AES-GCM. La clave sale de la contraseña con PBKDF2-SHA256. En GitHub solo se ve texto
cifrado: sin la contraseña no se lee ni el título.

La contraseña NUNCA se escribe en el repositorio ni se pasa como argumento (quedaría en el historial de la terminal).
Se lee de la variable de entorno EQUIPO_CLAVE o se pide por teclado.

  agregar --tema "…" --titulo "…" (--texto "…" | --archivo ruta | -)   agrega una entrada E-n
  listar                                                            id, fecha, tema y título
  leer [ID …]                                                       muestra las entradas (todas si no se da ID)
  buscar "término"                                                  entradas que contienen el término
  check                                                             estructura válida (sin contraseña); con EQUIPO_CLAVE,
                                                                    además verifica que todo descifre
"""
import argparse
import base64
import datetime
import getpass
import json
import os
import sys
from pathlib import Path

ARCHIVO = Path(__file__).with_name("equipo.boveda.json")
ITER = 1_000_000
VERIFICADOR = "equipo-rimac-ok"
PREFIJO = "E-"


def _b(x):
    return base64.b64encode(x).decode()


def _u(s):
    return base64.b64decode(s)


def _clave(pw, sal, it):
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=sal, iterations=it).derive(pw.encode())


def _cifrar(clave, obj):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    iv = os.urandom(12)
    return {"iv": _b(iv), "ct": _b(AESGCM(clave).encrypt(iv, json.dumps(obj, ensure_ascii=False).encode(), None))}


def _descifrar(clave, caja):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    return json.loads(AESGCM(clave).decrypt(_u(caja["iv"]), _u(caja["ct"]), None))


def _password():
    pw = os.environ.get("EQUIPO_CLAVE") or (getpass.getpass("Contraseña de la bóveda: ") if sys.stdin.isatty() else "")
    if not pw:
        sys.exit("falta la contraseña: define EQUIPO_CLAVE en el entorno")
    return pw


def cargar():
    if ARCHIVO.exists():
        return json.loads(ARCHIVO.read_text(encoding="utf-8"))
    return None


def abrir(pw=None):
    """Devuelve (datos, clave). Crea la bóveda si no existe. Sale con error si la contraseña no coincide."""
    pw = pw or _password()
    datos = cargar()
    if datos is None:
        sal = os.urandom(16)
        clave = _clave(pw, sal, ITER)
        datos = {"v": 1, "kdf": "PBKDF2-SHA256", "iter": ITER, "sal": _b(sal),
                 "verificador": _cifrar(clave, VERIFICADOR), "entradas": []}
        return datos, clave
    clave = _clave(pw, _u(datos["sal"]), datos["iter"])
    try:
        assert _descifrar(clave, datos["verificador"]) == VERIFICADOR
    except Exception:
        sys.exit("contraseña incorrecta")
    return datos, clave


def entradas(pw=None):
    """Lista de entradas descifradas (para otros scripts, p. ej. build_corpus)."""
    datos, clave = abrir(pw)
    return [dict(_descifrar(clave, e), id=e["id"]) for e in datos["entradas"]]


def guardar(datos):
    ARCHIVO.write_text(json.dumps(datos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def cmd_agregar(a):
    texto = a.texto
    if a.archivo == "-":
        texto = sys.stdin.read()
    elif a.archivo:
        texto = Path(a.archivo).read_text(encoding="utf-8")
    if not texto:
        sys.exit("falta el contenido: --texto, --archivo ruta o --archivo -")
    datos, clave = abrir()
    n = 1 + max([int(e["id"][2:]) for e in datos["entradas"]] or [0])
    entrada = {"fecha": a.fecha or datetime.date.today().isoformat(), "tema": a.tema, "titulo": a.titulo,
               "origen": a.origen, "contenido": texto.strip()}
    datos["entradas"].append(dict(_cifrar(clave, entrada), id=f"{PREFIJO}{n}"))
    guardar(datos)
    print(f"ok: {PREFIJO}{n} agregada ({len(datos['entradas'])} entradas en la bóveda)")


def cmd_reemplazar(a):
    """Reescribe el contenido de una entrada existente; conserva id, fecha, tema y título salvo que se den."""
    texto = sys.stdin.read() if a.archivo == "-" else Path(a.archivo).read_text(encoding="utf-8")
    datos, clave = abrir()
    for i, caja in enumerate(datos["entradas"]):
        if caja["id"] == a.id:
            e = _descifrar(clave, caja)
            e["contenido"] = texto.strip()
            for k in ("tema", "titulo", "origen"):
                if getattr(a, k):
                    e[k] = getattr(a, k)
            e["actualizado"] = datetime.date.today().isoformat()
            datos["entradas"][i] = dict(_cifrar(clave, e), id=a.id)
            guardar(datos)
            print(f"ok: {a.id} reemplazada")
            return
    sys.exit(f"no existe {a.id}")


def cmd_listar(a):
    for e in entradas():
        print(f"{e['id']} · {e['fecha']} · {e['tema']} · {e['titulo']}")


def _mostrar(e):
    print(f"## {e['id']} · {e['titulo']}\n*{e['fecha']} · {e['tema']} · origen: {e['origen']}*\n\n{e['contenido']}\n")


def cmd_leer(a):
    for e in entradas():
        if not a.ids or e["id"] in a.ids:
            _mostrar(e)


def cmd_buscar(a):
    t = a.termino.lower()
    for e in entradas():
        if t in json.dumps(e, ensure_ascii=False).lower():
            _mostrar(e)


def cmd_cambiar_clave(a):
    """Recifra todo con una contraseña nueva (sal nueva). La nueva va en EQUIPO_CLAVE_NUEVA, nunca como argumento."""
    nueva = os.environ.get("EQUIPO_CLAVE_NUEVA")
    if not nueva:
        sys.exit("falta EQUIPO_CLAVE_NUEVA en el entorno")
    viejas = entradas()
    sal = os.urandom(16)
    clave = _clave(nueva, sal, ITER)
    datos = {"v": 1, "kdf": "PBKDF2-SHA256", "iter": ITER, "sal": _b(sal), "verificador": _cifrar(clave, VERIFICADOR),
             "entradas": []}
    for e in viejas:
        e = dict(e)
        i = e.pop("id")
        datos["entradas"].append(dict(_cifrar(clave, e), id=i))
    guardar(datos)
    print(f"ok: {len(viejas)} entradas recifradas con la contraseña nueva")


def cmd_check(a):
    datos = cargar()
    if datos is None:
        print("sin bóveda todavía")
        return
    err = [k for k in ("v", "kdf", "iter", "sal", "verificador", "entradas") if k not in datos]
    ids = [e.get("id") for e in datos.get("entradas", [])]
    if len(ids) != len(set(ids)):
        err.append("ids repetidos")
    for e in datos.get("entradas", []):
        if not {"id", "iv", "ct"} <= set(e) or set(e) - {"id", "iv", "ct"}:
            err.append(f"{e.get('id')}: campos inesperados (¿texto sin cifrar?)")
    if err:
        sys.exit("bóveda inválida: " + "; ".join(err))
    if os.environ.get("EQUIPO_CLAVE"):
        print(f"ok: {len(entradas())} entradas descifradas")
    else:
        print(f"ok: {len(ids)} entradas cifradas, estructura válida")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    g = s.add_parser("agregar")
    g.add_argument("--tema", required=True)
    g.add_argument("--titulo", required=True)
    g.add_argument("--texto")
    g.add_argument("--archivo")
    g.add_argument("--origen", default="conversación con el usuario")
    g.add_argument("--fecha")
    g.set_defaults(f=cmd_agregar)
    m = s.add_parser("reemplazar")
    m.add_argument("id")
    m.add_argument("--archivo", required=True)
    m.add_argument("--tema")
    m.add_argument("--titulo")
    m.add_argument("--origen")
    m.set_defaults(f=cmd_reemplazar)
    s.add_parser("listar").set_defaults(f=cmd_listar)
    r = s.add_parser("leer")
    r.add_argument("ids", nargs="*")
    r.set_defaults(f=cmd_leer)
    b = s.add_parser("buscar")
    b.add_argument("termino")
    b.set_defaults(f=cmd_buscar)
    s.add_parser("cambiar-clave").set_defaults(f=cmd_cambiar_clave)
    s.add_parser("check").set_defaults(f=cmd_check)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
