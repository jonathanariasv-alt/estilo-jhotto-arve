// Calcula la proyección CSS de cada letra en cada paso del rig.
const W = 1080, P = 1100, ox = 540, oy = 1150 + 230; // perspective-origin = centro de #ds (1080×460 en top 1150)
const lefts = [156, 284, 412, 540, 668, 796], wL = 120, top = 150 + 1150, hL = 175, zs = [-70, 50, -20, 80, -50, 30];
let peor = { izq: 1e9, der: -1e9 };
const n = Math.round((30.6 - 27.5) * 12);
for (let k = 0; k <= n; k++) {
  const t = 27.5 + k / 12; const u = k / n, e = u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
  const ry = (-12 + 22 * e) * Math.PI / 180, rx = (7 - 10 * e) * Math.PI / 180;
  lefts.forEach((L, i) => {
    if (t < 28.84 + i * 2 / 30) return;
    for (const [px, py] of [[L, top], [L + wL, top], [L, top + hL], [L + wL, top + hL]]) {
      for (const esc of [1, 1.25]) { // incluye el pop de entrada
        const cx = L + wL / 2, cy = top + hL / 2, a = 9 * Math.PI / 180; let dx = (px - cx) * esc, dy = (py - cy) * esc; const rdx = Math.abs(dx * Math.cos(a)) + Math.abs(dy * Math.sin(a)) + 2; let x = cx - ox + Math.sign(dx) * rdx, y = cy - oy + dy, z = zs[i];
        // rotación del rig: rotateY luego rotateX (orden GSAP: rotationY, rotationX)
        let x1 = x * Math.cos(ry) + z * Math.sin(ry), z1 = -x * Math.sin(ry) + z * Math.cos(ry);
        let y2 = y * Math.cos(rx) - z1 * Math.sin(rx), z2 = y * Math.sin(rx) + z1 * Math.cos(rx);
        const s = P / (P - z2); const sx = ox + x1 * s;
        peor.izq = Math.min(peor.izq, sx); peor.der = Math.max(peor.der, sx);
      }
    }
  });
}
console.log("borde izq mínimo", peor.izq.toFixed(0), "(debe ser ≥ 54)  borde der máximo", peor.der.toFixed(0), "(debe ser ≤ 1026)");
