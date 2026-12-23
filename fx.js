/* Motion layer (Dec 23 2026): makes the site's animations smoother and richer. Loaded last and only adds to what is already there:
   if this file is missing, or the visitor asked for reduced motion, everything still works without it.
   - section titles draw themselves in, home links and pages rise in one after the other
   - a fighter card grows into his profile and shrinks back into the card; next / previous slides
   - cards tilt toward the mouse (computers), numbers count up, windows leave softly
   - window.fxSwap(change, button): switches a theme with a circle that opens from the button */
(function () {
"use strict";
const $ = id => document.getElementById(id), root = document.documentElement;
let calm = false; try { calm = matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}
const EASE = "cubic-bezier(.16,1,.3,1)";
/* .kb = the visitor is using the keyboard, so show which button is selected; a tap or click takes it away again */
addEventListener("keydown", e => { if (e.key === "Tab" || /^Arrow/.test(e.key)) root.classList.add("kb"); }, true);
addEventListener("pointerdown", () => root.classList.remove("kb"), true);
/* .barpin = the class bar is stuck to the top of the screen */
const bar = document.querySelector(".bar");
if (bar && "IntersectionObserver" in window) new IntersectionObserver(es => { const e = es[es.length - 1]; bar.classList.toggle("barpin", e.intersectionRatio < 1 && e.boundingClientRect.top <= 0); }, { threshold: [.9, 1], rootMargin: "-1px 0px 0px 0px" }).observe(bar);
document.querySelectorAll(".sec").forEach(s => { const i = document.createElement("i"); i.className = "or"; i.setAttribute("aria-hidden", "true"); s.appendChild(i); });

/* ---------- theme switch: a circle opens from the button ---------- */
window.fxSwap = (change, el) => {
  if (calm || !document.startViewTransition || document.querySelector("dialog[open]")) { change(); return; }
  const r = el && el.getBoundingClientRect ? el.getBoundingClientRect() : { left: innerWidth / 2, top: innerHeight / 2, width: 0, height: 0 };
  const x = r.left + r.width / 2, y = r.top + r.height / 2, R = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
  root.classList.add("vtx");
  let t; try { t = document.startViewTransition(change); } catch (e) { root.classList.remove("vtx"); change(); return; }
  t.ready.then(() => root.animate({ clipPath: [`circle(0px at ${x}px ${y}px)`, `circle(${R}px at ${x}px ${y}px)`] }, { duration: 850, easing: "cubic-bezier(.6,0,.2,1)", pseudoElement: "::view-transition-new(root)" })).catch(() => {});
  t.finished.catch(() => {}).then(() => root.classList.remove("vtx"));
};
if (calm || !("IntersectionObserver" in window) || !Element.prototype.animate) return;
root.classList.add("fx");
const rtl = () => root.dir === "rtl";

/* ---------- section titles and blocks appear as they scroll in ---------- */
const seen = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle("on", e.isIntersecting)), { rootMargin: "0px 0px -8% 0px" });
document.querySelectorAll(".sec").forEach(s => seen.observe(s));
/* the home links are redrawn whenever new data arrives, so they only play their entrance once */
const hn = $("hn");
if (hn) { const o = new IntersectionObserver(es => { if (!es.some(e => e.isIntersecting) || !hn.firstChild) return; o.disconnect(); hn.classList.add("go"); setTimeout(() => hn.classList.remove("go"), 1700); }, { rootMargin: "0px 0px -10% 0px" }); o.observe(hn); }

/* ---------- numbers count up ---------- */
function countUp(el, ms) {
  const n = el && el.firstChild; if (!n || n.nodeType !== 3 || !/^\s*\d+\s*$/.test(n.nodeValue)) return;
  const to = +n.nodeValue, t0 = performance.now(); if (to < 2) return;
  const f = t => { if (!n.isConnected) return; const k = Math.min(1, (t - t0) / ms); n.nodeValue = String(Math.round(to * (1 - Math.pow(1 - k, 4)))); if (k < 1) requestAnimationFrame(f); };
  n.nodeValue = "0"; requestAnimationFrame(f);
}
const acct = $("acct");
if (acct) { const o = new IntersectionObserver(es => { if (!es.some(e => e.isIntersecting)) return; const b = acct.querySelectorAll(".stats b"); if (!b.length) return; o.disconnect(); clearInterval(iv); b.forEach(x => countUp(x, 1100)); }, { threshold: .2 }); o.observe(acct);
  const iv = setInterval(() => { if (acct.querySelector(".stats b")) { o.unobserve(acct); o.observe(acct); } }, 700); }

/* ---------- cards follow the mouse ---------- */
try {
  if (matchMedia("(hover:hover) and (pointer:fine)").matches) grid.addEventListener("pointermove", e => {
    const c = e.target.closest && e.target.closest(".card"); if (!c) return;
    const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
    c.style.setProperty("--rx", (x * 11).toFixed(1) + "deg"); c.style.setProperty("--ry", (-y * 9).toFixed(1) + "deg");
  }, { passive: true });
} catch (e) {}

/* ---------- the card grows into the profile ---------- */
const cardOf = i => { const c = grid.children[i]; if (!c || !c.classList.contains("card")) return null; const r = c.getBoundingClientRect(); return r.bottom > 40 && r.top < innerHeight - 40 && r.width ? r : null; };
const toCard = r => { const d = dlg.getBoundingClientRect(); return `translate(${r.left + r.width / 2 - d.left - d.width / 2}px,${r.top + r.height / 2 - d.top - d.height / 2}px) scale(${r.width / d.width},${Math.min(1, r.height / d.height)})`; };
const _open = open_, _step = step, _close = closeDlg;
open_ = function (i) {
  const was = dlg.open, r = was ? null : cardOf(i); _open(i);
  if (was || !dlg.open) return;
  if (!r) { dlg.style.animation = ""; return; }
  dlg.style.animation = "none";
  dlg.animate([{ transform: toCard(r), opacity: 0 }, { opacity: 1, offset: .3 }, { transform: "none", opacity: 1 }], { duration: 560, easing: EASE });
};
closeDlg = function () {
  if (!dlg.open || dlg.classList.contains("out")) return;
  const r = cardOf(idx); if (!r) { dlg.style.animation = ""; _close(); return; }
  dlg.style.animation = "none"; dlg.classList.add("out");
  const a = dlg.animate([{ transform: "none", opacity: 1 }, { opacity: .9, offset: .6 }, { transform: toCard(r), opacity: 0 }], { duration: 330, easing: "cubic-bezier(.5,0,.3,1)", fill: "forwards" });
  const end = () => { if (!dlg.classList.contains("out")) return; dlg.close(); dlg.classList.remove("out"); a.cancel(); dlg.style.animation = ""; };
  a.onfinish = end; setTimeout(end, 480);
};
step = function (d) {
  _step(d); const s = (d > 0 ? 1 : -1) * (rtl() ? -1 : 1);
  dbody.animate([{ transform: `translateX(${s * 56}px)`, opacity: 0 }, { transform: "none", opacity: 1 }], { duration: 460, easing: EASE });
};

/* ---------- windows leave softly when their X is tapped ---------- */
document.addEventListener("click", e => {
  const b = e.target.closest && e.target.closest("dialog .top button:last-child"), d = b && b.closest("dialog");
  if (!d || d === dlg || !d.open || d.classList.contains("out")) return;
  e.preventDefault(); e.stopImmediatePropagation();
  d.classList.add("out"); setTimeout(() => { d.classList.remove("out"); if (d.open) d.close(); }, 230);
}, true);

/* ---------- full pages rise in, the home page comes forward again ---------- */
const _op = openPage, _cp = window.closePage || closePage;
openPage = window.openPage = function (k) {
  const was = anyPage(); _op.apply(this, arguments);
  const p = document.querySelector(".pgs:not([hidden])"); if (!p || p.dataset.pg === k) return;
  p.classList.remove("pgo"); void p.offsetWidth; p.classList.add("pgo"); clearTimeout(p._t); p._t = setTimeout(() => p.classList.remove("pgo"), 1300);
  if (!was) p.animate([{ transform: "translateY(7vh)", opacity: 0 }, { transform: "none", opacity: 1 }], { duration: 480, easing: EASE });
};
closePage = window.closePage = function () {
  const was = anyPage(), r = _cp.apply(this, arguments), c = $("content");
  if (was && !anyPage() && c && scrollY > innerHeight * .6) c.animate([{ opacity: .15 }, { opacity: 1 }], { duration: 420, easing: "ease-out" });
  return r;
};

/* ---------- player profile: numbers count up ---------- */
const _pf = openProf;
openProf = window.openProf = function (id, quiet) { const r = _pf.apply(this, arguments); if (!quiet) document.querySelectorAll("#pfb .pfs b").forEach(b => countUp(b, 1000)); return r; };
})();
