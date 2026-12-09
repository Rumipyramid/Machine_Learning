/* Construye catalog.js y explorador_standalone.html inyectando
 * preguntas_lapuerta.json + engine.js dentro de index.html,
 * para tener la app completa en un único archivo portable.
 * Uso:  node build_standalone.js
 */
const fs = require("fs");
const path = require("path");
const dir = __dirname;
const catalogPath = path.resolve(dir, "..", "..", "generador", "preguntas_lapuerta.json");
const catalogJson = fs.readFileSync(catalogPath, "utf8").trim();
const catalogJs = "window.__LAPUERTA_CATALOG__ = " + catalogJson + ";\n";
fs.writeFileSync(path.join(dir, "catalog.js"), catalogJs);

const engine = fs.readFileSync(path.join(dir, "engine.js"), "utf8");
let html = fs.readFileSync(path.join(dir, "index.html"), "utf8");
html = html.replace('<script src="catalog.js"></script>', "<script>\n" + catalogJs + "\n</script>");
html = html.replace('<script src="engine.js"></script>', "<script>\n" + engine + "\n</script>");
fs.writeFileSync(path.join(dir, "explorador_standalone.html"), html);
console.log("OK -> catalog.js + explorador_standalone.html (" + html.length + " bytes)");
