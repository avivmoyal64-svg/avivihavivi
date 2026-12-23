/* Coin counter that stays at the top of the screen, plus a coin animation whenever you win coins. Loaded after the main script (shares its globals). */
(function () {
"use strict";
let el = null, num = null, shown = null, seen = null, t0 = 0, raf = 0;
const calm = () => { try { return matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) { return false; } };
const fmt = n => String(Math.round(n));

function make() {
  el = document.createElement("button");
  el.id = "cbar"; el.type = "button"; el.hidden = true; el.setAttribute("aria-label", "Your coins");
  el.innerHTML = '<i class="coin"></i><b id="cbn">0</b>';
  el.onclick = () => { try { openPage("score"); } catch (e) {} };
  document.body.appendChild(el); num = el.querySelector("#cbn");
}
function setNum(v, anim) {
  cancelAnimationFrame(raf);
  if (!anim || calm() || shown === null) { shown = v; num.textContent = fmt(v); return; }
  const a = shown, b = v, st = performance.now(), d = 900;
  const f = now => { const k = Math.min(1, (now - st) / d), e = 1 - Math.pow(1 - k, 3); num.textContent = fmt(a + (b - a) * e); if (k < 1) raf = requestAnimationFrame(f); else shown = b; };
  raf = requestAnimationFrame(f);
}
function burst(gain) {
  if (!el || el.hidden) return;
  const r = el.getBoundingClientRect(), tx = r.left + r.width / 2, ty = r.top + r.height / 2;
  const lab = document.createElement("div");
  lab.className = "cfxl"; lab.textContent = "+" + gain + " coins"; lab.setAttribute("aria-hidden", "true");
  document.body.appendChild(lab);
  const L = lab.animate ? lab.animate([{ transform: "translate(-50%,10px) scale(.6)", opacity: 0 }, { transform: "translate(-50%,-6px) scale(1.15)", opacity: 1, offset: .25 }, { transform: "translate(-50%,-30px) scale(1)", opacity: 1, offset: .75 }, { transform: "translate(-50%,-50px) scale(.95)", opacity: 0 }], { duration: 1700, easing: "ease-out" }) : null;
  setTimeout(() => lab.remove(), 1800);
  if (calm() || !lab.animate) return;
  const n = Math.min(18, 7 + Math.round(Math.log2(gain + 1) * 1.7)), cx = innerWidth / 2, cy = innerHeight * 0.42;
  const ring = document.createElement("i"); ring.className = "cfxr"; ring.style.left = cx + "px"; ring.style.top = cy + "px"; document.body.appendChild(ring);
  ring.animate([{ transform: "translate(-50%,-50%) scale(.1)", opacity: .95 }, { transform: "translate(-50%,-50%) scale(1)", opacity: 0 }], { duration: 900, easing: "cubic-bezier(.16,1,.3,1)" }).onfinish = () => ring.remove();
  setTimeout(() => ring.remove(), 1200);
  for (let i = 0; i < n; i++) {
    const c = document.createElement("i");
    c.className = "coin cfx"; c.setAttribute("aria-hidden", "true");
    c.style.left = cx + "px"; c.style.top = cy + "px";
    document.body.appendChild(c);
    const ang = i / n * Math.PI * 2 + Math.random() * .5, rad = 70 + Math.random() * 95, mx = Math.cos(ang) * rad, my = Math.sin(ang) * rad * .8 - 34, dx = tx - cx, dy = ty - cy;
    const dl = i * 42, a = c.animate([
      { transform: "translate(-50%,-50%) scale(.1)", opacity: 0, easing: "cubic-bezier(.16,1,.3,1)" },
      { transform: `translate(calc(-50% + ${mx}px),calc(-50% + ${my}px)) scale(1.25) rotateY(260deg)`, opacity: 1, offset: .42, easing: "cubic-bezier(.55,0,.85,.3)" },
      { transform: `translate(calc(-50% + ${dx}px),calc(-50% + ${dy}px)) scale(.6) rotateY(900deg)`, opacity: 1, offset: .97 },
      { transform: `translate(calc(-50% + ${dx}px),calc(-50% + ${dy}px)) scale(.3)`, opacity: 0 }
    ], { duration: 1250, delay: dl, fill: "both" });
    a.onfinish = () => { c.remove(); try { el.animate([{ transform: "scale(1)" }, { transform: "scale(1.13)" }, { transform: "scale(1)" }], { duration: 170, easing: "ease-out" }); } catch (e) {} };
    setTimeout(() => c.remove(), 2600 + dl);
  }
}
window.coinFx = burst;

function tick() {
  if (!el) make();
  let ok = false; try { ok = !!(ME && DB && READY); } catch (e) {}
  el.hidden = !ok;
  if (!ok) { t0 = 0; seen = null; return; }
  let t; try { t = coins(ME); } catch (e) { return; }
  if (typeof t !== "number" || isNaN(t)) return;
  if (!t0) t0 = Date.now();
  if (Date.now() - t0 < 9000 || seen === null) {      /* still loading: follow the total without any animation */
    seen = t; setNum(t, false); return;
  }
  if (t !== shown) setNum(t, t > seen);
  if (t > seen && document.visibilityState === "visible") burst(t - seen);
  seen = t;
}
setInterval(tick, 600);
})();
