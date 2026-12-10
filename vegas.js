/* UFC 335 one-time "Live from Las Vegas" theme (owner is cageside).
   Turns itself on only until Sun Dec 13 2026 12:00 UTC, then the site is back to normal.
   - marquee sign with chasing bulbs, neon glow, floating chips/cards, gold sparkles
   - background music for the whole site (owner's song "Cageside in Vegas").
     Browsers block sound until the visitor touches the page, so it starts on the first tap/click
     and has a mute button (remembered). It pauses only while the tab is hidden. */
(function () {
  var END = 1797163200000; // 2026-12-13T12:00:00Z
  if (Date.now() >= END) return;
  var root = document.documentElement;
  if (root.dataset.ev !== "xmas") root.dataset.ev = "ufc335";
  var reduce = false;
  var onPage = function () { try { return typeof anyPage === "function" && anyPage(); } catch (e) { return false; } };
  try { reduce = matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}

  /* ---------- marquee sign ---------- */
  function sign() {
    var hc = document.getElementById("hc");
    if (!hc || document.getElementById("vgs")) return;
    var d = document.createElement("div");
    d.id = "vgs";
    d.innerHTML =
      '<div class="vgs-star">★</div>' +
      '<div class="vgs-in"><small>Live from fabulous</small><b>LAS VEGAS</b>' +
      '<span class="vgs-ev">UFC 335<span class="vgs-ar"> · T-Mobile Arena</span> · Sat Dec 12</span>' +
      '<em>I\'m cageside this Saturday</em></div>';
    hc.insertBefore(d, hc.firstChild);
    bulbs(); addEventListener("resize", bulbs);
  }
  // chasing marquee bulbs placed along the sign's edge
  function bulbs() {
    var d = document.getElementById("vgs"); if (!d) return;
    var old = d.querySelector(".vgb"); if (old) old.remove();
    var w = d.offsetWidth, h = d.offsetHeight, ins = 9, gap = 19;
    if (!w || !h) return;
    var box = document.createElement("div"); box.className = "vgb";
    var W = w - 2 * ins, H = h - 2 * ins, per = 2 * (W + H), n = Math.max(12, Math.round(per / gap)), html = "";
    for (var i = 0; i < n; i++) {
      var t = i * per / n, x, y;
      if (t < W) { x = t; y = 0; } else if (t < W + H) { x = W; y = t - W; } else if (t < 2 * W + H) { x = W - (t - W - H); y = H; } else { x = 0; y = H - (t - 2 * W - H); }
      html += '<i class="b' + (i % 3) + '" style="left:' + (x + ins).toFixed(1) + 'px;top:' + (y + ins).toFixed(1) + 'px"></i>';
    }
    box.innerHTML = html; d.appendChild(box);
  }

  /* ---------- floating chips, card suits and sparkles over the whole page ---------- */
  function floaters() {
    if (reduce || document.getElementById("vgf")) return;
    var f = document.createElement("div");
    f.id = "vgf"; f.setAttribute("aria-hidden", "true");
    var items = ["♠", "♥", "♦", "♣", "chip", "chip", "✦", "✦", "✦", "chip", "♦", "✦", "♠", "✦"];
    var html = "";
    for (var i = 0; i < items.length; i++) {
      var x = Math.round(Math.random() * 96), dl = (Math.random() * 18).toFixed(1), du = (14 + Math.random() * 14).toFixed(1);
      var sz = items[i] === "✦" ? 10 + Math.random() * 10 : 16 + Math.random() * 16;
      var cls = items[i] === "chip" ? "vc" : items[i] === "✦" ? "vs" : (items[i] === "♥" || items[i] === "♦") ? "vr" : "vb";
      html += '<i class="' + cls + '" style="left:' + x + '%;font-size:' + sz.toFixed(0) + 'px;animation-delay:-' + dl + 's;animation-duration:' + du + 's">' + (items[i] === "chip" ? "" : items[i]) + "</i>";
    }
    f.innerHTML = html;
    document.body.appendChild(f);
  }

  /* ---------- music: "Cageside in Vegas" (owner-supplied song, audio/cageside-in-vegas.mp3) ----------
     Buffered a few seconds after page load (so the first tap plays instantly), loops, fades in/out, and resumes where it paused. */
  var playing = false, au = null, fadeT = null;
  var MUTED = false;
  try { MUTED = localStorage.getItem("ufcvgm") === "1"; } catch (e) {}
  var VOL = 0.6;
  function player() {
    if (au) return au;
    au = new Audio("audio/cageside-in-vegas.mp3");
    au.loop = true; au.preload = "auto"; au.volume = 0;
    return au;
  }
  function fade(to, ms, done) {
    clearInterval(fadeT);
    var from = au.volume, t = Date.now();
    fadeT = setInterval(function () {
      var k = Math.min(1, (Date.now() - t) / ms);
      try { au.volume = Math.max(0, Math.min(1, from + (to - from) * k)); } catch (e) {}
      if (k >= 1) { clearInterval(fadeT); if (done) done(); }
    }, 40);
  }
  function want() { return !MUTED && !document.hidden && Date.now() < END; }
  function start() {
    if (playing) return;
    player(); playing = true; btn();
    var pr = au.play();
    if (pr && pr.catch) pr.catch(function () { playing = false; unlocked = false; btn(); });
    fade(VOL, 150);
  }
  function stop() {
    if (!playing) return;
    playing = false; btn();
    fade(0, 400, function () { if (!playing) try { au.pause(); } catch (e) {} });
  }
  var unlocked = false;
  // any tap/click/key starts the music if it is not playing yet (browsers only allow sound after one)
  function firstTouch(e) {
    if (playing) return;
    if (e && e.target && e.target.closest && e.target.closest("#vgm")) return; // the mute button handles itself
    if (want()) { unlocked = true; start(); }
  }
  function btn() {
    var b = document.getElementById("vgm");
    if (!b) return;
    var on = playing;
    b.textContent = on ? "🔊" : "🔇";
    b.title = on ? "Mute the Vegas music" : "Play the Vegas music";
    b.setAttribute("aria-label", b.title);
    b.classList.toggle("on", on);
  }
  function mkBtn() {
    if (document.getElementById("vgm")) return;
    var b = document.createElement("button");
    b.id = "vgm"; b.type = "button";
    b.onclick = function () {
      unlocked = true;
      if (playing) { MUTED = true; stop(); } else { MUTED = false; start(); }
      try { localStorage.setItem("ufcvgm", MUTED ? "1" : "0"); } catch (e) {}
      btn();
    };
    document.body.appendChild(b); btn();
  }
  // music plays on every page; it only pauses while the tab is hidden
  setInterval(function () {
    if (!unlocked) return;
    var b = document.getElementById("vgm");
    if (Date.now() >= END) { stop(); if (b) b.remove(); if (root.dataset.ev === "ufc335") delete root.dataset.ev; return; }
    if (want()) start(); else stop();
  }, 500);
  document.addEventListener("visibilitychange", function () { if (document.hidden) stop(); else if (unlocked && want()) start(); });
  ["pointerdown", "pointerup", "keydown", "touchend", "click"].forEach(function (ev) { addEventListener(ev, firstTouch, { capture: true, passive: true }); });

  // the falling chips/cards show over every page (picks, scoreboard, shop, ...) but not during games
  setInterval(function () {
    var g = ["pgD", "pgQ", "pgW"].some(function (id) { var e = document.getElementById(id); return e && !e.hidden; });
    try { g = g || !!(window.inGame && window.inGame()); } catch (e) {}
    root.classList.toggle("vgg", g);
  }, 400);
  function init() { sign(); floaters(); mkBtn(); }
  // start buffering the song a few seconds after the page has loaded (after the fight data), so it plays instantly on the first tap
  // start downloading the song right away and try to play it without a tap
  // (works where the browser allows it, e.g. returning visitors on desktop Chrome); otherwise the first tap starts it instantly
  function warm() {
    if (MUTED || playing) return;
    try { player().load(); } catch (e) {}
    if (want()) { unlocked = true; start(); }
  }
  setTimeout(warm, 200);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
