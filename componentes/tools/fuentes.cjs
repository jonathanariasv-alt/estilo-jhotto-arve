// Genera assets/fuentes.css con @font-face para cada woff2 copiado (latin, 400/700/800/900, normal/italic)
const fs = require("fs"), path = require("path");
const dir = "assets/fonts", out = [];
const fams = {};
for (const p of fs.readFileSync("fuentes.txt", "utf8").trim().split(/\r?\n/)) {
  const id = p.replace("@fontsource/", "");
  let fam = id;
  try { const m = JSON.parse(fs.readFileSync(`node_modules/${p}/metadata.json`, "utf8")); fam = m.family || fam; } catch (e) {
    try { const pk = JSON.parse(fs.readFileSync(`node_modules/${p}/package.json`, "utf8")); fam = (pk.description || "").replace(/^Self-host the /, "").replace(/ font.*$/, "") || fam; } catch (e2) {}
  }
  fams[id] = fam;
}
for (const f of fs.readdirSync(dir).filter((f) => f.endsWith(".woff2")).sort()) {
  const m = f.match(/^(.*)-latin-(\d+)-(normal|italic)\.woff2$/);
  if (!m) continue;
  out.push(`@font-face { font-family: "${fams[m[1]]}"; font-weight: ${m[2]}; font-style: ${m[3]}; src: url("fonts/${f}") format("woff2"); font-display: block; }`);
}
fs.writeFileSync("assets/fuentes.css", out.join("\n") + "\n");
console.log(out.length, "caras;", new Set(Object.values(fams)).size, "familias");
console.log(Object.values(fams).join(", "));
