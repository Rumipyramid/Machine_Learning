#!/usr/bin/env python3
"""Construye la versión web COMPLETA de "Pregúntale a Mu" en un directorio destino (p. ej. dist/pages/preguntar/).

A diferencia de Mu de bolsillo (mu-bolsillo.html, un único HTML recortado para uso sin red):
  1. Sirve `index.html` separado de `mu-corpus.json` (carga limpia por red y caché independiente).
  2. Activa las herramientas agénticas de Mu (`tools: true`: `buscar_en_mu` y `leer_fuente`) tanto en Google Gemini
     (`functionDeclarations` conservando `thoughtSignature`) como en Anthropic Claude (`tool_use`).
  3. Activa la base de datos persistente en navegador (`consultas`, `temas`, `usos`), habilitando en vivo:
     - BACKLOG DE TEMAS y la alerta automática de PROTOCOLO (>3 consultas sin cobertura)
     - IMPACTO MEDIDO (nivel N7) y los botones "¿Te sirvió?" + registro de decisiones debajo de cada respuesta
     - Exportación en un clic del archivo JSON de impacto.
  4. Se conecta solo al mejor modelo disponible con `motor.js` (sesión de claude.ai → clave guardada con escalera
     de modelos → Puter sin clave → respaldo gratuito) y pide una clave únicamente si todo eso falla.

Uso: python3 research/grafo/preguntar/build_web.py --out dist/pages/preguntar
"""
import argparse
import shutil
from pathlib import Path

H = Path(__file__).resolve().parent

SHIM_COMPLETO = r"""
<script>window.__MU_CFG = { tools: true, base: "../" };</script>
<script>
__MOTOR__
</script>
<script>
// Versión web completa: sesión nativa de claude.ai si existe; si no, el motor automático + DB local (Backlog, Protocolo, Impacto N7).
(() => {
  const nativo = window.claude; // en claude.ai la sesión ya viene inyectada: se respeta y va primero
  const { sample: motor, leer, escribir } = window.__muMotor;
  const UID_K = "mu-web-uid";
  // ---------- Base de datos completa en navegador (Backlog de Temas + Protocolo + Impacto N7) ----------
  const oyentes = new Set();
  const avisar = () => setTimeout(() => oyentes.forEach(f => f()), 20);
  const colKey = c => `mu-web-col-${c}`;
  const leerCol = c => { try { return JSON.parse(localStorage.getItem(colKey(c)) || "{}"); } catch { return {}; } };
  const guardarCol = (c, obj) => { try { localStorage.setItem(colKey(c), JSON.stringify(obj)); } catch {} avisar(); };
  const nuevoId = () => "w_" + Date.now().toString(36) + "_" + Math.random().toString(36).slice(2, 9);

  function coleccion(col, filtros = [], orden = null, tope = 0) {
    const leerDocs = async () => {
      const raw = leerCol(col);
      let docs = Object.entries(raw).map(([id, data]) => ({ id, data }))
        .filter(d => filtros.every(([f, , v]) => d.data && d.data[f] === v));
      if (orden) {
        docs.sort((a, b) => String((a.data || {})[orden[0]] || "").localeCompare(String((b.data || {})[orden[0]] || "")) * (orden[1] === "desc" ? -1 : 1));
      }
      if (tope) docs = docs.slice(0, tope);
      const ds = docs.map(d => ({ id: d.id, data: () => d.data }));
      return { docs: ds, size: ds.length };
    };
    return {
      where: (f, o, v) => coleccion(col, [...filtros, [f, o, v]], orden, tope),
      orderBy: (f, dir) => coleccion(col, filtros, [f, dir || "asc"], tope),
      limit: n => coleccion(col, filtros, orden, n),
      get: leerDocs,
      onSnapshot(cb, err) {
        let vivo = true;
        const tic = () => vivo && leerDocs().then(cb).catch(e => err && err(e));
        oyentes.add(tic); tic();
        return () => { vivo = false; oyentes.delete(tic); };
      },
      add: async data => {
        const id = nuevoId(), raw = leerCol(col);
        raw[id] = data || {};
        guardarCol(col, raw);
        return { id };
      },
      doc: id => ({
        get: async () => {
          const raw = leerCol(col), ex = Object.prototype.hasOwnProperty.call(raw, id);
          return { exists: ex, data: () => (ex ? raw[id] : null) };
        },
        set: async data => { const raw = leerCol(col); raw[id] = data || {}; guardarCol(col, raw); },
        update: async data => { const raw = leerCol(col); raw[id] = { ...(raw[id] || {}), ...(data || {}) }; guardarCol(col, raw); }
      })
    };
  }
  const DB = { collection: n => coleccion(n) };
  let uid = leer(UID_K);
  if (!uid) { uid = "u_web_" + Math.random().toString(36).slice(2, 12); escribir(UID_K, uid); }
  const USER = { id: async () => uid, can: async () => true, isOwner: () => true, canEdit: () => true };
  const desdeNativo = async n => { try { return nativo && nativo.use ? await nativo.use(n) : null; } catch { return null; } };
  window.claude = {
    use: async n => {
      const x = await desdeNativo(n);
      if (x) return x;
      return n === "db" ? DB : n === "user" ? USER : n === "sample" ? (navigator.onLine ? motor : null) : null;
    }
  };
  addEventListener("DOMContentLoaded", () => {
    const acc = document.getElementById("mu-acciones"); if (!acc) return;
    const b = document.createElement("button"); b.type = "button"; b.className = "sec"; b.textContent = "Exportar datos N7 (.json)";
    b.onclick = () => {
      const dump = { consultas: leerCol("consultas"), temas: leerCol("temas"), usos: leerCol("usos"), exportado: new Date().toISOString() };
      const blob = new Blob([JSON.stringify(dump, null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = `mu-impacto-${new Date().toISOString().slice(0, 10)}.json`;
      a.click();
    };
    acc.append(b);
  });
})();
</script>
"""

CAMBIOS = [
    ("sampleChecked = true;", "sampleChecked = !!sample;"),
    ('"Para que Mu redacte una respuesta, abre esta página en claude.ai con tu sesión iniciada."',
     '"Sin conexión: Mu muestra la evidencia ordenada. Al volver la red, el motor automático redacta solo."'),
    ('sampling_disabled: "Claude no está disponible para esta cuenta. Mu solo puede mostrarte los fragmentos que encontró."',
     'sampling_disabled: "Ningún modelo respondió y no se agregó una clave. Mu muestra la evidencia encontrada."'),
    ('Cada pregunta usa tu cuenta de Claude: la primera vez te pedirá permiso.',
     'Versión completa: Mu elige solo el mejor modelo disponible, razona en dos pasos, usa herramientas sobre el índice completo y registra Backlog e Impacto N7.'),
]


def motor_js() -> str:
    js = (H / "motor.js").read_text(encoding="utf-8")
    if "</script" in js.lower():
        raise SystemExit("motor.js no puede contener la etiqueta de cierre de script")
    return js


def build_web(out_dir: Path):
    corpus_src = H / "mu-corpus.json"
    if not corpus_src.exists():
        raise SystemExit("Falta mu-corpus.json: ejecuta primero python3 research/grafo/preguntar/build_corpus.py")
    out_dir.mkdir(parents=True, exist_ok=True)
    page = (H / "index.html").read_text(encoding="utf-8")
    for a, b in CAMBIOS:
        if a not in page:
            raise SystemExit(f"no se encontró en index.html: {a[:60]}")
        page = page.replace(a, b)
    html = (
        '<!doctype html><html lang="es"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"{SHIM_COMPLETO.replace('__MOTOR__', motor_js())}</head><body>{page}</body></html>"
    )
    (out_dir / "index.html").write_text(html, encoding="utf-8")
    shutil.copy2(corpus_src, out_dir / "mu-corpus.json")
    print(f"ok: versión completa en {out_dir} · index.html ({len(html) // 1024} KB) + mu-corpus.json ({corpus_src.stat().st_size // 1024} KB)")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=str(H.parent.parent.parent / "dist" / "pages" / "preguntar"))
    args = ap.parse_args()
    build_web(Path(args.out).resolve())


if __name__ == "__main__":
    main()
