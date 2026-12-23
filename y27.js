/* 2027 theme (owner request, Dec 23 2026). Optional, like the Christmas one: a gold '27 button flips the whole site to midnight blue and
   champagne gold with a big 2027 over the home film, a live countdown to midnight, hanging gold stars, falling gold dust and fireworks.
   Tap again to switch back. The choice is remembered per visitor. Until New Year it counts down to the visitor's own midnight (with a
   firework show when it strikes); after that it counts down to the next event. The button is there until END.
   Also adds the "Theme" row at the bottom of the side menu. Loaded after vegas.js and xmas.js. */
(function () {
  "use strict";
  var END = Date.UTC(2028, 0, 1), XEND = 1798761600000;       /* XEND: the Christmas button leaves on Jan 1 2027 (same as xmas.js) */
  if (Date.now() >= END) return;
  var root = document.documentElement, $ = function (id) { return document.getElementById(id); };
  var calm = false; try { calm = matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}
  var MID = new Date(2027, 0, 1).getTime();                    /* midnight on the visitor's own clock */
  var on = false; try { on = localStorage.getItem("ufcny27") === "1"; } catch (e) {}
  if (on && root.dataset.ev === "xmas") on = false;
  var inGame = function () { try { return !!document.querySelector("#pty.on,#bt.on,#fl.on") || !!(window.inGame && window.inGame()); } catch (e) { return false; } };
  window.nyOn = function () { return on; };

  /* ---------- the pieces: numerals, countdown, garlands, gold dust ---------- */
  var built = false;
  function build() {
    if (built) return; built = true;
    var hc = $("hc"), h1 = hc && hc.querySelector("h1");
    if (h1) {
      var s = document.createElement("div"); s.id = "nys";
      s.innerHTML = '<small id="nyk">Happy New Year</small><b class="nyn" role="img" aria-label="2027"><i data-n="2">2</i><i data-n="0">0</i><i data-n="2">2</i><i data-n="7">7</i></b>';
      hc.insertBefore(s, h1);
      var c = document.createElement("div"); c.id = "nyc"; c.innerHTML = '<em id="nyl"></em><div class="nyr" role="timer"></div>';
      h1.insertAdjacentElement("afterend", c);
      tick();
    }
    var garland = function () { var g = document.createElement("div"); g.className = "nyg"; g.setAttribute("aria-hidden", "true"); return g; };
    if ($("hero")) $("hero").appendChild(garland());
    document.querySelectorAll(".pgs .pgh").forEach(function (p) { p.appendChild(garland()); });
    if (!calm) {
      var f = document.createElement("div"); f.id = "nyd"; f.setAttribute("aria-hidden", "true"); var h = "";
      for (var i = 0; i < 16; i++) h += '<i class="d' + (i % 4) + '" style="left:' + (Math.random() * 100).toFixed(1) + "%;--s:" + (4 + Math.random() * 7).toFixed(1) + "px;--w:" + ((Math.random() - .5) * 90).toFixed(0) + "px;animation-duration:" + (11 + Math.random() * 12).toFixed(1) + "s;animation-delay:-" + (Math.random() * 22).toFixed(1) + 's"></i>';
      f.innerHTML = h; document.body.appendChild(f);
    }
  }
  var two = function (n) { return (n < 10 ? "0" : "") + n; }, lastRow = "";
  function tick() {
    if (!on || !$("nyc")) return;
    var now = Date.now(), to = 0, label = "";
    if (now < MID) { to = MID; label = "Countdown to midnight"; }
    else { try { if (EV && EV.lock > now) { to = EV.lock; label = EV.name + " starts in"; } } catch (e) {} }
    var s = Math.max(0, Math.floor((to - now) / 1000)), cells = to ? [[Math.floor(s / 86400), "Days"], [Math.floor(s / 3600) % 24, "Hours"], [Math.floor(s / 60) % 60, "Min"], [s % 60, "Sec"]] : [];
    var row = document.querySelector("#nyc .nyr"), key = cells.map(function (c) { return c[1]; }).join() + label;
    if (key !== lastRow) { lastRow = key; $("nyl").textContent = label; row.innerHTML = cells.map(function (c) { return '<span><b>' + two(c[0]) + "</b><small>" + c[1] + "</small></span>"; }).join(""); }
    else cells.forEach(function (c, i) { var b = row.children[i].firstChild, t = two(c[0]); if (b.textContent !== t) { b.textContent = t; if (!calm && b.animate) b.animate([{ transform: "translateY(-38%)", opacity: 0 }, { transform: "none", opacity: 1 }], { duration: 320, easing: "cubic-bezier(.16,1,.3,1)" }); } });
  }
  /* midnight: the show starts by itself for everyone who has the theme on */
  var struck = Date.now() >= MID;
  setInterval(function () { if (!struck && Date.now() >= MID) { struck = true; if (on && !document.hidden && !inGame()) { banner(); show(16, 9000); } } if (!document.hidden) tick(); }, 1000);
  function banner() {
    var b = document.createElement("div"); b.id = "nyh"; b.setAttribute("role", "status"); b.innerHTML = "<small>Happy New Year</small><b>2027</b>"; document.body.appendChild(b);
    setTimeout(function () { b.classList.add("out"); }, 8200); setTimeout(function () { b.remove(); }, 9000);
  }

  /* ---------- fireworks (the canvas only runs while something is in the air) ---------- */
  var cv = null, cx = null, P = [], run = false, last = 0, K = 1;
  var COL = [["255,226,150", "255,250,230"], ["255,236,190", "255,196,92"], ["190,176,255", "255,255,255"], ["120,214,255", "235,250,255"], ["255,140,196", "255,232,244"], ["255,214,120", "150,130,255"]];
  function size() { if (!cv) return; K = Math.min(devicePixelRatio || 1, 1.5); cv.width = Math.round(innerWidth * K); cv.height = Math.round(innerHeight * K); }
  function stage() { if (cv) return; cv = document.createElement("canvas"); cv.id = "nyf"; cv.setAttribute("aria-hidden", "true"); document.body.appendChild(cv); cx = cv.getContext("2d"); size(); addEventListener("resize", size); }
  function rocket(x, top, power) {
    stage(); var y0 = innerHeight + 8, x0 = x + (Math.random() - .5) * 90, T = .75 + Math.random() * .25;
    P.push({ k: 0, x: x0, y: y0, vx: (x - x0) / T, vy: -2 * (y0 - top) / T, g: 2 * (y0 - top) / (T * T), l: T, t: 0, c: "255,228,170", w: 2, p: power || 1, top: top });
    if (!run) { run = true; last = performance.now(); requestAnimationFrame(frame); }
  }
  function burst(x, y, power) {
    var c = COL[Math.floor(Math.random() * COL.length)], kind = Math.random(), n = Math.round((innerWidth < 700 ? 64 : 92) * power), R = (kind > .78 ? 170 : 225) * Math.sqrt(power) * (innerWidth < 700 ? .82 : 1.15);
    for (var i = 0; i < n; i++) {
      var a = i / n * 6.2832 + Math.random() * .12, r = kind > .78 ? 1 : Math.pow(Math.random(), .42), v = R * r * (.92 + Math.random() * .16) * 1.9;
      P.push({ k: 1, x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, g: kind < .28 ? 105 : 62, l: (kind < .28 ? 2.1 : 1.35) + Math.random() * .55, t: 0, c: c[i % 3 ? 0 : 1], w: kind < .28 ? 1.7 : 2, d: kind < .28 ? 2.5 : 2.9, s: Math.random() < .35 });
    }
    P.push({ k: 2, x: x, y: y, vx: 0, vy: 0, g: 0, l: .34, t: 0, c: c[1], w: R * .5 });
  }
  function frame(t) {
    var dt = Math.min(.09, (t - last) / 1000); last = t;
    if (document.hidden || inGame()) { P = []; cx.clearRect(0, 0, cv.width, cv.height); run = false; return; }
    cx.setTransform(1, 0, 0, 1, 0, 0); cx.globalCompositeOperation = "destination-out"; cx.fillStyle = "rgba(0,0,0," + (1 - Math.exp(-dt * 8.5)).toFixed(3) + ")"; cx.fillRect(0, 0, cv.width, cv.height);
    cx.setTransform(K, 0, 0, K, 0, 0); cx.globalCompositeOperation = "lighter"; cx.lineCap = "round";
    var N = [];
    for (var i = 0; i < P.length; i++) {
      var p = P[i], ox = p.x, oy = p.y; p.t += dt; if (p.d) { var dr = Math.exp(-p.d * dt); p.vx *= dr; p.vy *= dr; }
      p.vy += p.g * dt; p.x += p.vx * dt; p.y += p.vy * dt; var q = p.t / p.l;
      if (q >= 1) { if (p.k === 0) { var B = P; P = N; burst(p.x, p.y, p.p); N = P; P = B; } continue; }
      if (p.k === 2) { var g = cx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.w); g.addColorStop(0, "rgba(" + p.c + "," + (.2 * (1 - q)).toFixed(3) + ")"); g.addColorStop(1, "rgba(" + p.c + ",0)"); cx.fillStyle = g; cx.fillRect(p.x - p.w, p.y - p.w, p.w * 2, p.w * 2); N.push(p); continue; }
      var al = p.k ? Math.pow(1 - q, 1.25) : .85; if (p.s && q > .45 && Math.random() < .5) al *= .15;      /* some stars twinkle as they fade */
      cx.strokeStyle = "rgba(" + p.c + "," + al.toFixed(3) + ")"; cx.lineWidth = p.w; cx.beginPath(); cx.moveTo(ox, oy); cx.lineTo(p.x, p.y + .01); cx.stroke(); N.push(p);
    }
    P = N;
    if (P.length) requestAnimationFrame(frame); else { var z = 0, fade = function () { if (P.length) { requestAnimationFrame(frame); return; } if (++z > 26) { cx.setTransform(1, 0, 0, 1, 0, 0); cx.clearRect(0, 0, cv.width, cv.height); run = false; return; } cx.setTransform(1, 0, 0, 1, 0, 0); cx.globalCompositeOperation = "destination-out"; cx.fillStyle = "rgba(0,0,0,.2)"; cx.fillRect(0, 0, cv.width, cv.height); requestAnimationFrame(fade); }; requestAnimationFrame(fade); }
  }
  /* over the home film the rockets go up left and right of the fighter, so they frame his face instead of covering it */
  function across(i) { var r = Math.random(); if (scrollY > innerHeight * .7 || document.querySelector(".pgs:not([hidden])")) return innerWidth * (.14 + r * .72); return innerWidth * (i % 2 ? .05 + r * .2 : .75 + r * .2); }
  /* n rockets spread over ms */
  function show(n, ms) { if (calm) return; for (var i = 0; i < n; i++) (function (i) { setTimeout(function () { if (on) rocket(across(i), innerHeight * (.12 + Math.random() * .3), .8 + Math.random() * .55); }, i * ms / n + Math.random() * 160); })(i); }
  /* now and then one goes up behind the home film */
  function ambient() {
    if (on && !calm && !document.hidden && scrollY < innerHeight * .7 && !inGame() && !document.querySelector("dialog[open],.pgs:not([hidden]),#smd.on") && P.length < 160) rocket(across(Math.random() < .5 ? 0 : 1), innerHeight * (.1 + Math.random() * .2), .55 + Math.random() * .4);
    setTimeout(ambient, 2600 + Math.random() * 2800);
  }
  setTimeout(ambient, 2600);

  /* ---------- on / off ---------- */
  function paint() {
    if (on) { build(); lastRow = ""; root.dataset.ev = "ny27"; tick(); }
    else if (root.dataset.ev === "ny27") delete root.dataset.ev;
    var b = $("nyb");
    if (b) { b.classList.toggle("on", on); b.title = on ? "Back to the normal theme" : "Switch to the 2027 theme"; b.setAttribute("aria-label", b.title); b.setAttribute("aria-pressed", on ? "true" : "false"); }
    var w = $("smw"); if (w) w.outerHTML = window.themeRow();
    var m = document.querySelector("meta[name=theme-color]"); if (m) m.content = getComputedStyle(root).getPropertyValue("--bg").trim() || "#09080b";   /* the phone's browser bar follows the theme */
  }
  window.nySet = function (v, el) {
    if (v === on) return;
    var go = function () { on = v; try { localStorage.setItem("ufcny27", on ? "1" : "0"); } catch (e) {} if (on && window.xmasSet) window.xmasSet(false, null, true); paint(); };
    if (window.fxSwap && el) window.fxSwap(go, el); else go();
    if (v) show(9, 2300); else P = [];
  };
  function mk() {
    if ($("nyb")) return;
    var b = document.createElement("button"); b.id = "nyb"; b.type = "button"; b.innerHTML = "<b translate=\"no\">’27</b>";
    b.onclick = function () { window.nySet(!on, b); };
    document.body.appendChild(b); paint();
  }
  /* sit to the left of the music and Christmas buttons while they are there */
  setInterval(function () {
    var b = $("nyb"); if (!b) return; var r = 14;
    ["vgm", "xmb"].forEach(function (id) { var e = $(id); if (e && !e.hidden && getComputedStyle(e).display !== "none") r += 58; });
    b.style.right = r + "px"; root.classList.toggle("vgg", inGame());
    var g = false; try { g = !!(window.inGame && window.inGame()); } catch (e) {} b.hidden = g;
    if (Date.now() >= END) { on = false; paint(); b.remove(); }
  }, 500);

  /* ---------- "Theme" row in the side menu ---------- */
  window.themeRow = function () {
    var ev = root.dataset.ev, T = [["", "Classic", "◆"]]; if (Date.now() < XEND) T.push(["xmas", "Christmas", "🎄"]); T.push(["ny27", "2027", "’27"]);
    return '<div class="smth" id="smw" style="--i:12"><small>Theme</small><div>' + T.map(function (t) { return '<button type="button" class="' + ((ev === t[0] || (!t[0] && ev !== "xmas" && ev !== "ny27")) ? "on" : "") + '" onclick="themeSet(\'' + t[0] + '\',this)"><i>' + t[2] + "</i>" + t[1] + "</button>"; }).join("") + "</div></div>";
  };
  window.themeSet = function (k, el) {
    if (k === "ny27") window.nySet(true, el);
    else if (k === "xmas") { if (window.xmasSet) window.xmasSet(true, el); }
    else { if (on) window.nySet(false, el); else if (window.xmasSet) window.xmasSet(false, el); }
  };
  window.nyPaint = paint;
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mk); else mk();
})();
