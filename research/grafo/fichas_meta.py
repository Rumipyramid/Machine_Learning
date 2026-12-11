#!/usr/bin/env python3
"""Metadatos de calidad de cada ficha del registro de fuentes, en un archivo aparte (solo stdlib).

El registro (`research/fuentes/codice.md`) no cambia: lo leen 11 scripts con su formato de 9 columnas. Este archivo
le agrega a cada F-n lo que hace falta para que Mu pese mejor la evidencia:

  lectura      completa · resumen · fragmento · ficha · sin_dato
               completa  = alguien leyó el texto completo
               resumen   = se leyó el resumen oficial (abstract)
               fragmento = solo se vio un fragmento de búsqueda, un agregador o la página no abrió (403, muro de pago)
               ficha     = solo existe la ficha; el análisis de relaciones no pasó del registro
               sin_dato  = no consta cómo se leyó
  contexto     peru · latam · global
  temas        seguros, salud, ia, diseno, conducta, finanzas, clima (lista; puede quedar vacía)
  estado       vigente · reemplazada (ver reemplazada_por) · no_usar_como_dato (la propia ficha advierte que su cifra
               no tiene origen verificable o es un eco de cita)
  preprint     true si es un preprint o documento de trabajo sin revisión por pares
  coyuntura    true si es una cifra que caduca (mercado, resultados de un trimestre, proyecciones)
  revisar_antes  para las de coyuntura: un año después de registrada
  duplicado_de  el F-n anterior cuando la ficha registra el mismo estudio, informe o artículo por segunda vez; el
               Criterio cuenta el grupo una sola vez. No decide cuál rigor vale: eso queda en la ficha y en su dueño
  revisado     campos que una persona confirmó; `prellenar` nunca los pisa
  nota         por qué se fijó a mano un valor

Todo lo que no está en `revisado` lo calcula una regla por palabras clave y puede estar mal: el script lo dice así.

Uso:
  python research/grafo/fichas_meta.py prellenar     # crea o actualiza research/fuentes/fichas_meta.json
  python research/grafo/fichas_meta.py check         # falla si hay F-n que no existen o valores inválidos (CI)
  python research/grafo/fichas_meta.py resumen       # conteos por campo
"""
import argparse, datetime as dt, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LEDGER = ROOT / "research/fuentes/codice.md"
META = ROOT / "research/fuentes/fichas_meta.json"
TRIPLES = ROOT / "research/grafo/relaciones/triples.jsonl"

LECTURAS = ("completa", "resumen", "fragmento", "ficha", "sin_dato")
CONTEXTOS = ("peru", "latam", "global")
ESTADOS = ("vigente", "reemplazada", "no_usar_como_dato")
TEMAS = {
    "seguros": r"segur[oa]s?\b|asegur|p[oó]liza|siniestr|insur|reasegur|actuar|apeseg|\bsbs\b",
    "salud": r"salud|m[eé]dic|cl[ií]nic|farmac|hospital|paciente|health|sanitari",
    "ia": r"\bia\b|inteligencia artificial|\bllms?\b|chatbot|\bai\b|language model|machine learning|\bgpt|agente[s]? de ia|algoritm",
    "diseno": r"dise[ñn]|design|\bux\b|interfa|usabil",
    "conducta": r"conduct|behavio|sesgo|nudge|heur[ií]stic|psicol|cognit|decisi[oó]n",
    "finanzas": r"financ|banc|cr[eé]dit|ahorro|deuda|pago|fintech",
    "clima": r"el ni[ñn]o|clim|inundaci|desastre|cat[aá]strofe|sism|terremot",
}
PERU = r"per[uú]\b|peruan|\blima\b|\bsbs\b|apeseg|\binei\b|bcrp|enaho|indecopi|essalud|\bsis\b|\bminsa\b|soles\b|\bs/\s?\d"
LATAM = r"latinoam|latam|am[eé]rica latina|chile|colombia|m[eé]xic|brasil|brazil|argentin|ecuador|bolivia|uruguay|paraguay|centroam|\bcepal\b"
PREPRINT = r"preprint|(estudio|paper|manuscrito|investigaci[oó]n)[^.]{0,40}(sin revisi[oó]n (por|de) pares|no revisad[oa] por pares)|working paper|documento de trabajo|arxiv|ssrn|psyarxiv|medrxiv|biorxiv|osf\.io/preprints|nber\.org/(papers|system)"
COYUNTURA = r"\b[1-4]t\s?20\d\d|\bq[1-4]\b|trimestr|semestr|al cierre de|a (ene|feb|mar|abr|may|jun|jul|ago|set|sep|oct|nov|dic)[a-z]*[- ]20\d\d|proyecci|primas|utilidad|penetraci|combined ratio|loss ratio|inflaci|\bpbi\b|crecimiento de [0-9]|cotizaci|valorizaci|ronda de|serie [a-d]\b"
# El orden importa: primero lo explícito.
COMPLETA = r"le[ií]d[oa] (a|en) texto completo|texto completo le[ií]do|le[ií]d[oa] complet[oa]|lectura completa del (art[ií]culo|documento|pdf|informe|estudio)"
NO_COMPLETA = r"no (se )?(ha )?le[ií]d[oa] (a|en) texto completo|sin (acceso al )?texto completo|no verificable sin el texto completo"
RESUMEN = r"resumen oficial|contra el (resumen|abstract)|\babstract\b|le[ií]d[oa] (v[ií]a|por|en|solo) (el |su )?resumen\b(?! de b[uú]squeda)|solo (el |su )?resumen\b(?! de b[uú]squeda)"
FRAGMENTO = r"fragmento|snippet|resumen de b[uú]squeda|resultados? de b[uú]squeda|v[ií]a b[uú]squeda|v[ií]a agregador|recuperado v[ií]a|\b403\b|paywall|muro de pago|no se pudo (abrir|leer)|no le[ií]d[oa] l[ií]nea"

# Valores fijados a mano tras leer la ficha (Claude, 2026-12-11). Esperan el visto bueno del dueño del registro.
MANUAL = {
    "F-308": {"estado": "reemplazada", "reemplazada_por": "F-1304",
              "nota": "La proyección de +2% (2024-2034) la reemplaza la de −2% (2025-2035) del mismo organismo."},
    "F-449": {"estado": "reemplazada", "reemplazada_por": "F-481",
              "nota": "El ratio combinado de 91,4% lo actualiza F-481; la propia ficha ya registra la corrección."},
    "F-193": {"estado": "reemplazada", "reemplazada_por": "F-480",
              "nota": "El margen de 1,8% del primer semestre de 2025 lo actualiza el dato del primer trimestre de 2026."},
}
# Mismo estudio registrado dos veces (Claude, 2026-12-11): mismo título o mismo documento, leídos ficha por ficha.
# La ficha más antigua queda como la canónica. Se excluyen los pares que ya son un reemplazo (F-308 → F-1304) y los que
# comparten enlace solo porque el enlace es la página donde se vio la cita (F-984/F-985, F-1043/F-1044, F-1122/F-1123).
DUPLICADOS = {
    "F-997": "F-237",    # Hertenstein, Platt y Veryzer (2005); rigor A en una, B en la otra
    "F-518": "F-253",    # Kim y Han (2025), efecto bumerán de la personalización; rigor A en una, B en la otra
    "F-382": "F-256",    # "Looks Good, But Is It Usable?" (mismo DOI)
    "F-381": "F-258",    # Chen y colegas, "Generative Interfaces for Language Models" (dos versiones del preprint)
    "F-385": "F-260",    # Cifliku, deuda técnica en interfaces generativas (mismo arXiv)
    "F-536": "F-268",    # Forrester, "The Six Steps For Justifying Better UX"
    "F-426": "F-320",    # TechCrunch sobre la valuación de Lovable; rigor D en una, C en la otra
    "F-589": "F-500",    # Ye, Kraut y Rathje (2026), advertir sobre la adulación de la IA (mismo arXiv)
    "F-1054": "F-506",   # Gestión sobre utilidades de las aseguradoras; rigor C en una, D en la otra
    "F-880": "F-876",    # gráfico del mismo informe de McKinsey y Skift sobre viajes
    "F-992": "F-317",    # Fast Company sobre los recortes de IDEO
    "F-1170": "F-516",   # Vaccaro, Almaatouq y Malone (2024), metaanálisis de humanos con IA
    "F-1050": "F-993",   # Vinsel (2017), crítica al design thinking
}
NO_USAR = {  # la propia ficha advierte que su cifra no debe usarse como dato
    "F-15": "Registrada para advertir que la cifra no debe citarse.",
    "F-126": "Blog sin método: la ficha pide no citar la cifra como dato duro.",
    "F-127": "Cifras autorreportadas por los proveedores: la ficha pide no usarlas como cifra verificada.",
    "F-327": "Eco de cita sin estudio primario rastreable.",
    "F-361": "Cifra sin fuente primaria adjunta: la ficha pide no citarla como exacta.",
    "F-379": "El fragmento mezcla años: la ficha pide no usar la cifra exacta.",
    "F-388": "Preprint cuya cifra ancla no tiene origen primario rastreable.",
    "F-397": "Es un modelo de cálculo, no un resultado medido.",
    "F-404": "Origen de una cadena de eco de cita.",
    "F-444": "Cifras de fracaso sin fuente primaria localizada.",
    "F-458": "Eco de cita de una fuente agregada no identificada.",
    "F-541": "La cifra es una premisa del reporte, no un hallazgo.",
    "F-893": "Atribuye a Figma una cifra que la página de Figma no dice.",
    "F-924": "Repite una cifra sin grupo de control.",
    "F-1185": "Meta-análisis retractado según una fuente posterior.",
}


def ledger():
    rows = {}
    for line in LEDGER.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| F-"):
            continue
        c = [x.strip() for x in line.strip().strip("|").split(" | ")]
        if len(c) >= 9:
            rows[c[0]] = {"anio": c[2], "titulo": c[3], "rigor": c[4], "resumen": c[5], "uso": c[6], "url": c[7], "registrado": c[8]}
    return rows


def lecturas_grafo():
    lec = {}
    if TRIPLES.exists():
        for l in TRIPLES.read_text(encoding="utf-8").splitlines():
            if l.strip():
                t = json.loads(l)
                lec.setdefault(t["f"], set()).add(t["lectura"])
    return lec


def fecha(s):
    m = re.search(r"(20\d\d)-(\d\d)-(\d\d)", s or "")
    try:
        return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None
    except ValueError:
        return None


def por_regla(fid, r, lec):
    nota = f"{r['rigor']} {r['resumen']} {r['uso']}"
    todo = f"{r['titulo']} {nota}"
    g = lec.get(fid, set())
    if "completa" in g or (re.search(COMPLETA, nota, re.I) and not re.search(NO_COMPLETA, nota, re.I)):
        lectura = "completa"
    elif re.search(FRAGMENTO, nota, re.I) and not re.search(r"resumen oficial|contra el (resumen|abstract)", nota, re.I):
        lectura = "fragmento"
    elif "abstract" in g or re.search(RESUMEN, nota, re.I):
        lectura = "resumen"
    elif g == {"ficha"}:
        lectura = "ficha"
    else:
        lectura = "sin_dato"
    contexto = "peru" if re.search(PERU, todo, re.I) else "latam" if re.search(LATAM, todo, re.I) else "global"
    temas = [t for t, p in TEMAS.items() if re.search(p, todo, re.I)]
    coy = bool(re.search(COYUNTURA, todo, re.I))
    reg = fecha(r["registrado"])
    return {
        "lectura": lectura,
        "contexto": contexto,
        "temas": temas,
        "estado": "no_usar_como_dato" if fid in NO_USAR else "vigente",
        "reemplazada_por": None,
        "duplicado_de": DUPLICADOS.get(fid),
        "preprint": bool(re.search(PREPRINT, f"{nota} {r['url']}", re.I)),
        "coyuntura": coy,
        "revisar_antes": (reg.replace(year=reg.year + 1).isoformat() if reg and coy else None),
    }


def cargar():
    if META.exists():
        return json.loads(META.read_text(encoding="utf-8"))
    return {"_nota": "", "version": 1, "fichas": {}}


def prellenar(_):
    L, lec, M = ledger(), lecturas_grafo(), cargar()
    viejas = M.get("fichas", {})
    nuevas = {}
    for fid, r in L.items():
        e = por_regla(fid, r, lec)
        prev = viejas.get(fid, {})
        rev = prev.get("revisado", [])
        for k in rev:
            if k in prev:
                e[k] = prev[k]
        man = MANUAL.get(fid, {})
        for k, v in man.items():
            if k not in rev:
                e[k] = v
        if fid in NO_USAR and "nota" not in rev:
            e["nota"] = NO_USAR[fid]
        e["revisado"] = rev
        nuevas[fid] = e
    M = {
        "_nota": ("Metadatos de calidad de cada ficha de research/fuentes/codice.md. Los genera "
                  "research/grafo/fichas_meta.py: todo campo que no esté en 'revisado' lo calculó una regla por "
                  "palabras clave y puede estar mal. Para fijar un valor a mano, edítalo y agrega el nombre del campo "
                  "a 'revisado'; prellenar no lo vuelve a tocar."),
        "version": 1,
        "generado": dt.date.today().isoformat(),
        "fichas": dict(sorted(nuevas.items(), key=lambda kv: int(kv[0][2:]))),
    }
    META.write_text(json.dumps(M, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"ok: {len(nuevas)} fichas → {META.relative_to(ROOT)}")
    resumen(None)


def check(_):
    L, M = ledger(), cargar()
    F = M.get("fichas", {})
    err = []
    for fid, e in F.items():
        if fid not in L:
            err.append(f"{fid}: no existe en el registro")
            continue
        if e.get("lectura") not in LECTURAS:
            err.append(f"{fid}: lectura inválida {e.get('lectura')!r}")
        if e.get("contexto") not in CONTEXTOS:
            err.append(f"{fid}: contexto inválido {e.get('contexto')!r}")
        if e.get("estado") not in ESTADOS:
            err.append(f"{fid}: estado inválido {e.get('estado')!r}")
        if e.get("estado") == "reemplazada" and e.get("reemplazada_por") not in L:
            err.append(f"{fid}: reemplazada por {e.get('reemplazada_por')!r}, que no existe")
        d = e.get("duplicado_de")
        if d and (d not in L or d == fid or int(d[2:]) > int(fid[2:]) or F.get(d, {}).get("duplicado_de")):
            err.append(f"{fid}: duplicado de {d!r}, que no existe, es posterior o también es duplicado")
        if any(t not in TEMAS for t in e.get("temas", [])):
            err.append(f"{fid}: tema desconocido en {e.get('temas')}")
    faltan = sorted(set(L) - set(F), key=lambda x: int(x[2:]))
    if faltan:
        print(f"aviso: {len(faltan)} fichas sin metadatos (correr prellenar): {', '.join(faltan[:10])}")
    for x in err[:30]:
        print("✗", x)
    if err:
        sys.exit(1)
    print(f"ok: {len(F)} fichas con metadatos válidos")


def resumen(_):
    F = cargar().get("fichas", {})
    for campo in ("lectura", "contexto", "estado"):
        print(f"{campo}: " + ", ".join(f"{k} {v}" for k, v in Counter(e[campo] for e in F.values()).most_common()))
    print("temas: " + ", ".join(f"{k} {v}" for k, v in Counter(t for e in F.values() for t in e["temas"]).most_common()))
    print(f"duplicadas {sum(bool(e.get('duplicado_de')) for e in F.values())} · "
          f"preprint {sum(e['preprint'] for e in F.values())} · coyuntura {sum(e['coyuntura'] for e in F.values())} · "
          f"revisadas a mano {sum(bool(e['revisado']) for e in F.values())}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("prellenar", "check", "resumen"):
        sub.add_parser(n)
    a = ap.parse_args()
    {"prellenar": prellenar, "check": check, "resumen": resumen}[a.cmd](a)


if __name__ == "__main__":
    main()
