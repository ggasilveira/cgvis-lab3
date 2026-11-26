"""Interactive version of plot_rights_lines.py: one self-contained HTML page.

All 23 rights are drawn in gray; the line nearest the cursor is colored by its
trend (red if it ended below the 2005-07 level, blue if above) and its name and
values are shown next to the cursor. The data is embedded in the page, which
needs no external files or libraries.

Run: uv run --with pandas python plot_rights_interactive.py
"""

import json
from pathlib import Path

from plot_rights_lines import EARLY, PT, yearly

ROOT = Path(__file__).parent
OUT = ROOT / "vis-rights-interactive.html"


def main() -> None:
    change = yearly()
    series = [
        {"name": PT[right], "values": [round(v, 2) for v in change[right]]}
        for right in change.columns
    ]
    data = {"years": [int(y) for y in change.index], "series": series,
            "baseline": f"{EARLY[0]}–{str(EARLY[1])[2:]}"}
    OUT.write_text(PAGE.replace("__DATA__", json.dumps(data, ensure_ascii=False)), encoding="utf-8")
    print(f"wrote {OUT.name} ({len(series)} rights, {data['years'][0]}–{data['years'][-1]})")


PAGE = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Direitos humanos no mundo</title>
<style>
  :root {
    color-scheme: light;
    --page: #f9f9f7; --surface: #fcfcfb;
    --ink: #0b0b0b; --ink-2: #52514e; --muted: #898781;
    --grid: #e1e0d9; --axis: #c3c2b7; --rest: #c9c7bf;
    --down: #e34948; --up: #2a78d6;
    --border: rgba(11, 11, 11, 0.10);
  }
  @media (prefers-color-scheme: dark) {
    :root:not([data-theme="light"]) {
      color-scheme: dark;
      --page: #0d0d0d; --surface: #1a1a19;
      --ink: #f0efec; --ink-2: #c3c2b7; --muted: #898781;
      --grid: #2c2c2a; --axis: #383835; --rest: #4a4a46;
      --down: #e66767; --up: #3987e5;
      --border: rgba(255, 255, 255, 0.10);
    }
  }
  :root[data-theme="dark"] {
    color-scheme: dark;
    --page: #0d0d0d; --surface: #1a1a19;
    --ink: #f0efec; --ink-2: #c3c2b7; --muted: #898781;
    --grid: #2c2c2a; --axis: #383835; --rest: #4a4a46;
    --down: #e66767; --up: #3987e5;
    --border: rgba(255, 255, 255, 0.10);
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; background: var(--page); color: var(--ink);
    font: 15px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif;
  }
  main { max-width: 1040px; margin: 0 auto; padding: 32px 16px 48px; }
  h1 { font-size: 1.55rem; line-height: 1.25; margin: 0 0 6px; text-wrap: balance; }
  .lede { color: var(--ink-2); margin: 0 0 18px; max-width: 62ch; }
  .card {
    background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
    padding: 16px 12px 8px; position: relative;
  }
  .key { display: flex; gap: 18px; flex-wrap: wrap; font-size: 0.85rem; color: var(--ink-2); margin: 0 4px 8px; }
  .key > span { display: inline-flex; align-items: center; gap: 6px; }
  .key b { font-weight: inherit; }
  .key i { width: 18px; height: 3px; border-radius: 2px; display: inline-block; }
  svg { display: block; width: 100%; height: auto; touch-action: none; }
  .gridline { stroke: var(--grid); stroke-width: 1; }
  .zero { stroke: var(--axis); stroke-width: 1.5; }
  .tick { fill: var(--muted); font-size: 12px; font-variant-numeric: tabular-nums; }
  .axis-title { fill: var(--ink-2); font-size: 12px; }
  .line { fill: none; stroke: var(--rest); stroke-width: 1.4; stroke-linejoin: round; stroke-linecap: round; }
  .line.active { stroke-width: 3; }
  .line.active.down { stroke: var(--down); }
  .line.active.up { stroke: var(--up); }
  svg.hovering .line:not(.active) { opacity: 0.55; }
  .marker { stroke: var(--surface); stroke-width: 2; }
  .tip {
    position: absolute; pointer-events: none; background: var(--surface); color: var(--ink);
    border: 1px solid var(--border); border-radius: 8px; padding: 8px 10px; font-size: 0.85rem;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.12); white-space: nowrap; opacity: 0;
  }
  .tip.show { opacity: 1; }
  .tip strong { display: block; font-size: 0.92rem; margin-bottom: 2px; }
  .tip .row { color: var(--ink-2); font-variant-numeric: tabular-nums; }
  .tip .swatch { display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 6px; vertical-align: -1px; }
  .hint { color: var(--muted); font-size: 0.8rem; margin: 6px 4px 0; }
  details { margin-top: 20px; }
  summary { cursor: pointer; color: var(--ink-2); }
  table { border-collapse: collapse; margin-top: 10px; font-size: 0.85rem; width: 100%; max-width: 560px; }
  th, td { text-align: left; padding: 5px 8px; border-bottom: 1px solid var(--grid); }
  td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; }
  .source { color: var(--muted); font-size: 0.78rem; margin-top: 20px; max-width: 80ch; }
</style>
</head>
<body>
<main>
  <h1>Como 23 direitos humanos mudaram no mundo, 2007–2022</h1>
  <p class="lede">Média de ~190 países, como variação em relação a <span id="baseline"></span>
    (média móvel dos 3 anos anteriores). Passe o cursor sobre as linhas para ver cada direito:
    em vermelho os que pioraram, em azul os que melhoraram.</p>

  <div class="card" id="card">
    <div class="key" aria-hidden="true">
      <span><i style="background: var(--down)"></i><span>Piorou desde <b class="base"></b></span></span>
      <span><i style="background: var(--up)"></i><span>Melhorou desde <b class="base"></b></span></span>
      <span><i style="background: var(--rest)"></i><span>Demais direitos</span></span>
    </div>
    <svg id="chart" role="img"
         aria-label="Gráfico de linhas: variação de 23 direitos humanos entre 2007 e 2022"></svg>
    <div class="tip" id="tip" role="status" aria-live="polite"></div>
    <p class="hint">Variação em pontos (% da melhor avaliação possível). No celular, toque e arraste.</p>
  </div>

  <details>
    <summary>Ver os valores em tabela</summary>
    <table id="table">
      <thead><tr><th>Direito</th><th class="num">Variação em 2022 (pontos)</th></tr></thead>
      <tbody></tbody>
    </table>
  </details>

  <p class="source">Fonte: CIRIGHTS v3.12.10.24. Cada direito é pontuado de 0–2 ou 0–3 e convertido em % do
    máximo antes da média entre países. Tráfico de pessoas excluído (sem dados após 2020).</p>
</main>

<script>
const DATA = __DATA__;

let W, H, M, lines, marker, active = null;
const svg = document.getElementById("chart");
const tip = document.getElementById("tip");
const card = document.getElementById("card");
const NS = "http://www.w3.org/2000/svg";
const fmt = (v, digits = 1) =>
  (v > 0 ? "+" : v < 0 ? "−" : "") + Math.abs(v).toLocaleString("pt-BR", { minimumFractionDigits: digits, maximumFractionDigits: digits });

document.getElementById("baseline").textContent = DATA.baseline;
document.querySelectorAll(".base").forEach(el => (el.textContent = DATA.baseline));

const years = DATA.years;
const all = DATA.series.flatMap(s => s.values);
const lo = Math.floor(Math.min(...all) / 5) * 5, hi = Math.ceil(Math.max(...all) / 5) * 5;
const x = y => M.left + (y - years[0]) / (years.at(-1) - years[0]) * (W - M.left - M.right);
const yv = v => M.top + (hi - v) / (hi - lo) * (H - M.top - M.bottom);

function el(tag, attrs, parent = svg) {
  const node = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, v);
  parent.appendChild(node);
  return node;
}

// draws the chart at the SVG's real pixel size, so text stays legible on small screens
function render() {
  W = svg.clientWidth;
  const narrow = W < 600;
  H = Math.round(narrow ? W * 1.05 : W * 0.52);
  M = { top: 12, right: narrow ? 12 : 24, bottom: 40, left: narrow ? 44 : 64 };
  svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
  svg.setAttribute("height", H);
  svg.replaceChildren();
  active = null;

  // grid, zero line, ticks
  for (let v = lo; v <= hi; v += 5) {
    el("line", { x1: M.left, x2: W - M.right, y1: yv(v), y2: yv(v), class: v === 0 ? "zero" : "gridline" });
    el("text", { x: M.left - 10, y: yv(v) + 4, "text-anchor": "end", class: "tick" }).textContent = v === 0 ? "0" : fmt(v, 0);
  }
  for (let y = years[0]; y <= years.at(-1); y += 3) {
    el("text", { x: x(y), y: H - M.bottom + 22, "text-anchor": "middle", class: "tick" }).textContent = y;
  }
  const yTitle = el("text", { class: "axis-title", "text-anchor": "middle",
    transform: `translate(14 ${(M.top + H - M.bottom) / 2}) rotate(-90)` });
  yTitle.textContent = "Variação desde " + DATA.baseline + " (pontos)";

  // one path per right; precompute pixel points for hit testing
  lines = DATA.series.map(s => {
    const pts = s.values.map((v, i) => [x(years[i]), yv(v)]);
    const end = s.values.at(-1);
    const path = el("path", { d: "M" + pts.map(p => p.join(",")).join("L"), class: "line " + (end < 0 ? "down" : "up") });
    return { ...s, pts, end, path };
  });
  marker = el("circle", { r: 5, class: "marker", visibility: "hidden" });
}
render();
new ResizeObserver(() => { if (svg.clientWidth !== W) { clear(); render(); } }).observe(svg);

// distance from a point to a segment, in pixels
function segDist(px, py, [ax, ay], [bx, by]) {
  const dx = bx - ax, dy = by - ay;
  const t = Math.max(0, Math.min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)));
  return Math.hypot(px - ax - t * dx, py - ay - t * dy);
}

function clear() {
  if (active) active.path.classList.remove("active");
  active = null;
  svg.classList.remove("hovering");
  marker.setAttribute("visibility", "hidden");
  tip.classList.remove("show");
}

function onMove(evt) {
  const box = svg.getBoundingClientRect();
  const px = (evt.clientX - box.left) * W / box.width;
  const py = (evt.clientY - box.top) * H / box.height;
  if (px < M.left - 10 || px > W - M.right + 10) return clear();

  let best = null, bestD = Infinity;
  for (const line of lines) {
    for (let i = 1; i < line.pts.length; i++) {
      const d = segDist(px, py, line.pts[i - 1], line.pts[i]);
      if (d < bestD) { bestD = d; best = line; }
    }
  }
  if (bestD > 28) return clear();  // generous hit area, but not the whole plot

  if (best !== active) {
    if (active) active.path.classList.remove("active");
    active = best;
    best.path.classList.add("active");
    svg.appendChild(best.path);  // draw on top
    svg.appendChild(marker);
  }
  svg.classList.add("hovering");

  const i = Math.max(0, Math.min(years.length - 1,
    Math.round((px - M.left) / (W - M.left - M.right) * (years.length - 1))));
  const color = best.end < 0 ? "var(--down)" : "var(--up)";
  marker.setAttribute("cx", best.pts[i][0]);
  marker.setAttribute("cy", best.pts[i][1]);
  marker.setAttribute("fill", color);
  marker.setAttribute("visibility", "visible");

  tip.innerHTML = `<strong><span class="swatch" style="background:${color}"></span>${best.name}</strong>` +
    `<div class="row">${years[i]}: ${fmt(best.values[i])} pontos</div>` +
    `<div class="row">2022: ${fmt(best.end)} pontos (${best.end < 0 ? "piorou" : "melhorou"})</div>`;
  tip.classList.add("show");

  const cardBox = card.getBoundingClientRect();
  let left = evt.clientX - cardBox.left + 14, top = evt.clientY - cardBox.top + 14;
  if (left + tip.offsetWidth > cardBox.width - 8) left = evt.clientX - cardBox.left - tip.offsetWidth - 14;
  if (top + tip.offsetHeight > cardBox.height - 8) top = evt.clientY - cardBox.top - tip.offsetHeight - 14;
  tip.style.left = Math.max(8, left) + "px";
  tip.style.top = Math.max(8, top) + "px";
}

svg.addEventListener("pointermove", onMove);
svg.addEventListener("pointerdown", onMove);
svg.addEventListener("pointerleave", clear);

// table view, sorted from worst to best
const tbody = document.querySelector("#table tbody");
for (const line of [...lines].sort((a, b) => a.end - b.end)) {
  const row = tbody.insertRow();
  row.insertCell().textContent = line.name;
  const cell = row.insertCell();
  cell.className = "num";
  cell.textContent = fmt(line.end);
}
</script>
</body>
</html>
"""


if __name__ == "__main__":
    main()
