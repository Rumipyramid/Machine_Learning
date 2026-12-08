#!/usr/bin/env python3
"""Mu de bolsillo: un solo archivo HTML que funciona sin internet y, cuando hay conexión, razona y redacta con Gemini o Claude.

Toma la página de "Pregúntale a Mu" (index.html) sin duplicarla y le hace tres cambios:
  1. Mete el cerebro (mu-corpus.json) dentro del archivo, así no descarga nada.
  2. Respeta la sesión de claude.ai si existe; si no, usa el motor automático compartido (motor.js): clave guardada
     con escalera de modelos → Puter sin clave → respaldo gratuito, y pide clave solo si todo eso falla.
  3. Sin conexión, muestra la evidencia ordenada.

Uso: python3 research/grafo/preguntar/build_bolsillo.py   (después de build_corpus.py)
Salida: research/grafo/preguntar/mu-bolsillo.html (no se versiona: pesa lo mismo que el corpus).
"""
from pathlib import Path

H = Path(__file__).resolve().parent
OUT = H / "mu-bolsillo.html"

SHIM = r"""
<script>window.__MU_CFG = { tools: false, base: "" };</script>
<script>
__MOTOR__
</script>
<script>
// Mu de bolsillo: sesión nativa de claude.ai si existe; si no, el motor automático. El cerebro viaja dentro del archivo.
(() => {
  const nativo = window.claude;
  const motor = window.__muMotor.sample;
  window.claude = {
    use: async n => {
      try { const x = nativo && nativo.use ? await nativo.use(n) : null; if (x) return x; } catch {}
      return n === "sample" && navigator.onLine ? motor : null;
    }
  };
  const f0 = window.fetch.bind(window);
  window.fetch = (u, o) => String(u) === "mu-corpus.json"
    ? Promise.resolve(new Response(document.getElementById("mu-corpus-inline").textContent, { headers: { "content-type": "application/json" } }))
    : f0(u, o);
})();
</script>
"""

CAMBIOS = [
    # Si no había modelo, volver a mirar en la próxima pregunta (por si volvió la conexión o se guardó la clave).
    ("sampleChecked = true;", "sampleChecked = !!sample;"),
    ('"Para que Mu redacte una respuesta, abre esta página en claude.ai con tu sesión iniciada."',
     '"Sin conexión: Mu muestra la evidencia sin redactar. Con internet, el motor automático elige solo el mejor modelo disponible."'),
    ('sampling_disabled: "Claude no está disponible para esta cuenta. Mu solo puede mostrarte los fragmentos que encontró."',
     'sampling_disabled: "Ningún modelo respondió y no se agregó una clave. Mu muestra la evidencia sin redactar."'),
    ('Cada pregunta usa tu cuenta de Claude: la primera vez te pedirá permiso.',
     'Con internet, Mu se conecta solo al mejor modelo disponible y razona en dos pasos sobre sus extractos.'),
]


def main():
    page = (H / "index.html").read_text(encoding="utf-8")
    for a, b in CAMBIOS:
        if a not in page:
            raise SystemExit(f"no se encontró en index.html: {a[:60]}")
        page = page.replace(a, b)
    shim = SHIM.replace("__MOTOR__", (H / "motor.js").read_text(encoding="utf-8"))
    corpus = (H / "mu-corpus.json").read_text(encoding="utf-8").replace("</", "<\\/")
    html = ('<!doctype html><html lang="es"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<script type="application/json" id="mu-corpus-inline">{corpus}</script>{shim}</head><body>'
            f'{page}</body></html>')
    OUT.write_text(html, encoding="utf-8")
    print(f"ok: {OUT.relative_to(H.parent.parent.parent)} · {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
