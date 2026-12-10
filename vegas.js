/* UFC 335 one-time "Live from Las Vegas" theme (owner is cageside).
   Turns itself on only until Sun Dec 13 2026 12:00 UTC, then the site is back to normal.
   - marquee sign with chasing bulbs, neon glow, floating chips/cards, gold sparkles
   - original background music for the home screen, made live with Web Audio (no audio files).
     Browsers block sound until the visitor touches the page, so it starts on the first tap/click
     and has a mute button (remembered). It pauses while a page/dialog is open or the tab is hidden. */
(function () {
  var END = 1797163200000; // 2026-12-13T12:00:00Z
  if (Date.now() >= END) return;
  var root = document.documentElement;
  root.dataset.ev = "ufc335";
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

  /* ---------- music: an original lounge/house groove in A minor ---------- */
  var ac = null, master = null, playing = false, timer = null, step = 0, nextT = 0;
  var BPM = 116, S16 = 60 / BPM / 4;
  var MUTED = false;
  try { MUTED = localStorage.getItem("ufcvgm") === "1"; } catch (e) {}
  var hz = function (m) { return 440 * Math.pow(2, (m - 69) / 12); };
  // chords per bar (2 bars each): Am9, Fmaj7, Cmaj7, G6/E
  var CH = [[57, 60, 64, 67, 71], [53, 57, 60, 64, 69], [48, 55, 59, 64, 67], [52, 55, 59, 62, 64]];
  var BASS = [[45, 0, 45, 0, 52, 0, 45, 50], [41, 0, 41, 0, 48, 0, 41, 45], [36, 0, 36, 0, 43, 0, 36, 40], [40, 0, 40, 0, 47, 0, 43, 40]];
  // lead motif (16ths over 2 bars), 0 = rest
  var LEAD = [
    [76, 0, 0, 79, 0, 81, 0, 0, 79, 0, 76, 0, 74, 0, 72, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [72, 0, 0, 74, 0, 76, 0, 0, 77, 0, 76, 0, 74, 0, 72, 0, 69, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [71, 0, 0, 72, 0, 74, 0, 0, 76, 0, 79, 0, 76, 0, 74, 0, 72, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [74, 0, 0, 76, 0, 74, 0, 0, 71, 0, 68, 0, 71, 0, 76, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
  ];
  var noiseBuf = null;

  function env(g, t, a, peak, d, sus, r, len) {
    g.gain.setValueAtTime(0.0001, t);
    g.gain.linearRampToValueAtTime(peak, t + a);
    g.gain.linearRampToValueAtTime(peak * sus, t + a + d);
    g.gain.setValueAtTime(peak * sus, t + len);
    g.gain.exponentialRampToValueAtTime(0.0001, t + len + r);
  }
  function osc(type, f, t, len, vol, a, d, sus, r, dest, detune) {
    var o = ac.createOscillator(), g = ac.createGain();
    o.type = type; o.frequency.value = f; if (detune) o.detune.value = detune;
    env(g, t, a, vol, d, sus, r, len);
    o.connect(g); g.connect(dest || master);
    o.start(t); o.stop(t + len + r + 0.05);
  }
  function kick(t) {
    var o = ac.createOscillator(), g = ac.createGain();
    o.frequency.setValueAtTime(140, t); o.frequency.exponentialRampToValueAtTime(42, t + 0.12);
    g.gain.setValueAtTime(0.9, t); g.gain.exponentialRampToValueAtTime(0.001, t + 0.32);
    o.connect(g); g.connect(master); o.start(t); o.stop(t + 0.35);
  }
  function noise(t, len, vol, hp, dest) {
    var s = ac.createBufferSource(); s.buffer = noiseBuf;
    var f = ac.createBiquadFilter(); f.type = "highpass"; f.frequency.value = hp;
    var g = ac.createGain(); g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.001, t + len);
    s.connect(f); f.connect(g); g.connect(dest || master); s.start(t); s.stop(t + len + 0.02);
  }
  var padBus, leadBus;
  function setup() {
    var C = window.AudioContext || window.webkitAudioContext;
    if (!C) return false;
    ac = new C();
    master = ac.createGain(); master.gain.value = 0;
    var comp = ac.createDynamicsCompressor(); comp.threshold.value = -16; comp.ratio.value = 4;
    master.connect(comp); comp.connect(ac.destination);
    // simple echo for the lead (casino-lounge shimmer)
    leadBus = ac.createGain(); leadBus.gain.value = 1;
    var dl = ac.createDelay(1); dl.delayTime.value = S16 * 3;
    var fb = ac.createGain(); fb.gain.value = 0.32;
    var lp = ac.createBiquadFilter(); lp.type = "lowpass"; lp.frequency.value = 3200;
    leadBus.connect(master); leadBus.connect(dl); dl.connect(lp); lp.connect(fb); fb.connect(dl); lp.connect(master);
    padBus = ac.createBiquadFilter(); padBus.type = "lowpass"; padBus.frequency.value = 1800; padBus.connect(master);
    noiseBuf = ac.createBuffer(1, ac.sampleRate, ac.sampleRate);
    var ch = noiseBuf.getChannelData(0); for (var i = 0; i < ch.length; i++) ch[i] = Math.random() * 2 - 1;
    return true;
  }
  function sched(t, k) {
    var bar = Math.floor(k / 16), pos = k % 16, sec = Math.floor(bar / 2) % 4, inBar2 = bar % 2;
    var swing = pos % 2 ? S16 * 0.18 : 0; t += swing;
    // drums: four on the floor, offbeat open hats, claps on 2 and 4
    if (pos % 4 === 0) kick(t);
    if (pos % 4 === 2) noise(t, 0.09, 0.16, 7000);
    if (pos % 2 === 1) noise(t, 0.03, 0.06, 9000);
    if (pos === 4 || pos === 12) { noise(t, 0.16, 0.22, 1500); noise(t + 0.012, 0.12, 0.14, 1800); }
    // bass (8ths)
    if (pos % 2 === 0) { var b = BASS[sec][pos / 2]; if (b) osc("sawtooth", hz(b), t, S16 * 1.6, 0.17, 0.005, 0.08, 0.5, 0.06, padBus); }
    // pad stabs (offbeat 8ths, jazzy chords)
    if (pos === 2 || pos === 6 || pos === 10 || pos === 14) {
      CH[sec].forEach(function (n, j) { osc(j % 2 ? "triangle" : "sawtooth", hz(n), t, S16 * 0.9, 0.035, 0.01, 0.1, 0.5, 0.12, padBus, j % 2 ? 6 : -6); });
    }
    // lead (comes in after the first 8 bars)
    if (bar >= 8) {
      var n = LEAD[sec][inBar2 * 16 + pos];
      if (n) { osc("square", hz(n), t, S16 * 1.7, 0.05, 0.01, 0.12, 0.6, 0.18, leadBus); osc("sine", hz(n + 12), t, S16 * 1.2, 0.03, 0.01, 0.1, 0.4, 0.2, leadBus); }
    }
    // a "jackpot" glitter run every 16 bars
    if (bar % 16 === 15 && pos >= 8) osc("sine", hz(84 + (pos - 8) * 2), t, 0.06, 0.04, 0.002, 0.04, 0.3, 0.1, leadBus);
  }
  function tick() {
    while (nextT < ac.currentTime + 0.25) { sched(nextT, step); step++; nextT += S16; }
  }
  function want() { return !MUTED && !document.hidden && !onPage() && !document.querySelector("dialog[open]") && Date.now() < END; }
  function start() {
    if (playing) return;
    if (!ac && !setup()) return;
    if (ac.state === "suspended") ac.resume();
    playing = true;
    nextT = ac.currentTime + 0.08;
    master.gain.cancelScheduledValues(ac.currentTime);
    master.gain.setValueAtTime(master.gain.value, ac.currentTime);
    master.gain.linearRampToValueAtTime(0.55, ac.currentTime + 1.5);
    timer = setInterval(tick, 60); tick();
    btn();
  }
  function stop() {
    if (!playing) return;
    playing = false; clearInterval(timer);
    try { master.gain.cancelScheduledValues(ac.currentTime); master.gain.setValueAtTime(master.gain.value, ac.currentTime); master.gain.linearRampToValueAtTime(0, ac.currentTime + 0.4); } catch (e) {}
    btn();
  }
  var unlocked = false;
  function firstTouch(e) {
    if (unlocked) return;
    if (e && e.target && e.target.closest && e.target.closest("#vgm")) return; // the mute button handles itself
    unlocked = true;
    if (want()) start();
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
  // keep the music to the home screen: pause while a page or dialog is open, or the tab is hidden
  setInterval(function () {
    if (!unlocked) return;
    var b = document.getElementById("vgm");
    var home = !onPage() && !document.querySelector("dialog[open]");
    if (b) b.hidden = !home;
    if (Date.now() >= END) { stop(); if (b) b.remove(); delete root.dataset.ev; return; }
    if (want()) start(); else stop();
  }, 500);
  document.addEventListener("visibilitychange", function () { if (document.hidden) stop(); else if (unlocked && want()) start(); });
  ["pointerdown", "keydown", "touchend"].forEach(function (ev) { addEventListener(ev, firstTouch, { capture: true, passive: true }); });

  function init() { sign(); floaters(); mkBtn(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
