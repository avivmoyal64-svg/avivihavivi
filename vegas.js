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

  /* ---------- music: an original electro-swing track (Vegas brass on a pool-party house beat) ----------
     124 BPM, swung 16ths, punchy kick + clap, side-chained bouncy bass and house piano, a big brass hook,
     a breakdown with a riser and snare roll, and slot-machine dings. 32-bar loop in G minor. */
  var ac = null, master = null, playing = false, timer = null, step = 0, nextT = 0, t0 = 0;
  var MUTED = false;
  try { MUTED = localStorage.getItem("ufcvgm") === "1"; } catch (e) {}
  var BPM = 124, BEAT = 60 / BPM, S = BEAT / 4, BAR = BEAT * 4, SWING = 0.16; // late off-16ths = groove
  var hz = function (m) { return 440 * Math.pow(2, (m - 69) / 12); };
  var CH = [[62, 65, 67, 70], [63, 67, 70, 74], [60, 63, 67, 70], [62, 66, 69, 72]]; // Gm7  Ebmaj7  Cm7  D7
  var ROOT = [43, 39, 36, 38];
  // brass hook, 4 bars x 16 sixteenths: [pos, midi, length in 16ths]
  var HOOK = [
    [[0, 67, 2], [3, 70, 2], [6, 72, 2], [8, 73, 1], [10, 74, 3], [14, 70, 1]],
    [[0, 77, 2], [2, 74, 2], [4, 72, 2], [6, 70, 2], [8, 67, 6]],
    [[0, 72, 2], [3, 75, 2], [6, 77, 2], [8, 78, 1], [10, 79, 3], [14, 75, 1]],
    [[0, 81, 2], [2, 78, 2], [4, 74, 2], [6, 72, 2], [8, 69, 3], [12, 66, 2], [14, 67, 2]]
  ];
  var noiseBuf = null, rev = null, horn = null, duck = null, music = null;

  function eg(t, a, peak, len, r) {
    var g = ac.createGain(), h = t + Math.max(a, len);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(peak, t + a);
    g.gain.setValueAtTime(peak, h); g.gain.exponentialRampToValueAtTime(0.0001, h + r);
    return g;
  }
  function tone(type, f, t, len, vol, a, r, dest, det) {
    var o = ac.createOscillator(); o.type = type; o.frequency.value = f; if (det) o.detune.value = det;
    var g = eg(t, a, vol, len, r); o.connect(g); g.connect(dest); o.start(t); o.stop(t + len + r + 0.05);
  }
  function noise(t, len, vol, type, f, q, dest, a) {
    var s = ac.createBufferSource(); s.buffer = noiseBuf;
    var fl = ac.createBiquadFilter(); fl.type = type; fl.frequency.value = f; if (q) fl.Q.value = q;
    var g = ac.createGain(); g.gain.setValueAtTime(a ? 0.0001 : vol, t); if (a) g.gain.exponentialRampToValueAtTime(vol, t + a);
    g.gain.exponentialRampToValueAtTime(0.001, t + (a || 0) + len);
    s.connect(fl); fl.connect(g); g.connect(dest || master); s.start(t, Math.random() * 0.5); s.stop(t + (a || 0) + len + 0.02);
    return fl;
  }
  function kick(t) {
    var o = ac.createOscillator(), g = ac.createGain();
    o.frequency.setValueAtTime(165, t); o.frequency.exponentialRampToValueAtTime(48, t + 0.09);
    g.gain.setValueAtTime(1.0, t); g.gain.exponentialRampToValueAtTime(0.001, t + 0.42);
    o.connect(g); g.connect(master); o.start(t); o.stop(t + 0.45);
    noise(t, 0.012, 0.35, "highpass", 3000);                      // click
    // side-chain: everything on the music bus ducks under the kick
    duck.gain.cancelScheduledValues(t); duck.gain.setValueAtTime(0.25, t); duck.gain.linearRampToValueAtTime(1, t + 0.2);
  }
  function clap(t, v) { [0, 0.011, 0.022].forEach(function (d) { noise(t + d, 0.05, v * 0.7, "bandpass", 1300, 0.9); }); noise(t + 0.03, 0.2, v * 0.5, "bandpass", 1600, 0.7, rev); }
  function hat(t, v, open) { noise(t, open ? 0.22 : 0.04, v, "highpass", 8000); }
  function bassN(m, t, len) {
    var o = ac.createOscillator(); o.type = "sawtooth"; o.frequency.value = hz(m);
    var f = ac.createBiquadFilter(); f.type = "lowpass"; f.Q.value = 6; f.frequency.setValueAtTime(1400, t); f.frequency.exponentialRampToValueAtTime(220, t + len);
    var g = eg(t, 0.004, 0.32, len, 0.04); o.connect(f); f.connect(g); g.connect(music); o.start(t); o.stop(t + len + 0.1);
    tone("sine", hz(m), t, len, 0.3, 0.004, 0.04, music);
  }
  function piano(ns, t, len, vol) { ns.forEach(function (n) { tone("triangle", hz(n), t, len, vol, 0.003, 0.22, music); tone("square", hz(n + 12), t, len * 0.4, vol * 0.18, 0.002, 0.12, music); }); }
  function brass(m, t, len, vol, fall) {
    [-9, 0, 9].forEach(function (dt) {
      var o = ac.createOscillator(); o.type = "sawtooth"; o.frequency.setValueAtTime(hz(m), t); o.detune.value = dt;
      if (fall) o.frequency.exponentialRampToValueAtTime(hz(m) * 0.75, t + len + 0.2);
      var f = ac.createBiquadFilter(); f.type = "lowpass"; f.Q.value = 2.5;
      f.frequency.setValueAtTime(600, t); f.frequency.linearRampToValueAtTime(4200, t + 0.04); f.frequency.exponentialRampToValueAtTime(1600, t + Math.max(len, 0.08));
      var g = eg(t, 0.015, vol, len, fall ? 0.25 : 0.06); o.connect(f); f.connect(g); g.connect(horn); o.start(t); o.stop(t + len + 0.4);
    });
  }
  function coin(t, m) { tone("square", hz(m), t, 0.04, 0.045, 0.001, 0.1, rev); tone("sine", hz(m + 7), t + 0.045, 0.05, 0.05, 0.001, 0.3, rev); }

  function setup() {
    var C = window.AudioContext || window.webkitAudioContext;
    if (!C) return false;
    ac = new C();
    master = ac.createGain(); master.gain.value = 0;
    var comp = ac.createDynamicsCompressor(); comp.threshold.value = -12; comp.ratio.value = 4; comp.attack.value = 0.003;
    master.connect(comp); comp.connect(ac.destination);
    noiseBuf = ac.createBuffer(1, ac.sampleRate * 2, ac.sampleRate);
    var ch = noiseBuf.getChannelData(0); for (var i = 0; i < ch.length; i++) ch[i] = Math.random() * 2 - 1;
    var len = Math.floor(ac.sampleRate * 1.4), ir = ac.createBuffer(2, len, ac.sampleRate);
    for (var c = 0; c < 2; c++) { var d = ir.getChannelData(c); for (var j = 0; j < len; j++) d[j] = (Math.random() * 2 - 1) * Math.pow(1 - j / len, 3.5); }
    var cv = ac.createConvolver(); cv.buffer = ir; var wet = ac.createGain(); wet.gain.value = 0.25; cv.connect(wet); wet.connect(master);
    rev = ac.createGain(); rev.connect(master); rev.connect(cv);
    duck = ac.createGain(); duck.connect(master);
    music = ac.createBiquadFilter(); music.type = "lowpass"; music.frequency.value = 18000; music.connect(duck); music.connect(cv);
    horn = ac.createGain(); horn.connect(duck); horn.connect(cv);
    return true;
  }
  function slotTime(k) { return t0 + k * S + (k % 2 ? SWING * S : 0); }
  function sched(t, k) {
    var bar = Math.floor(k / 16), p = k % 16, lb = bar % 32, ci = lb % 4, ch = CH[ci];
    var brk = lb >= 20 && lb < 24, drop = lb >= 24, intro = lb < 4, hookOn = (lb >= 8 && lb < 20) || drop;
    // breakdown: close the filter on the music bus, then open it back up for the drop
    if (p === 0 && lb === 20) { music.frequency.setValueAtTime(18000, t); music.frequency.exponentialRampToValueAtTime(500, t + BAR); }
    if (p === 0 && lb === 22) { music.frequency.setValueAtTime(500, t); music.frequency.exponentialRampToValueAtTime(12000, t + 2 * BAR); }
    if (p === 0 && lb === 24) music.frequency.setValueAtTime(18000, t);
    // drums
    if (!brk && p % 4 === 0) kick(t);
    if (!brk && (p === 4 || p === 12)) clap(t, 0.5);
    if (!intro && !brk) { if (p % 4 === 2) hat(t, 0.13, lb % 2 === 1 && p === 14); else if (p % 2 === 1) hat(t, 0.05); }
    if (intro && p % 4 === 2) hat(t, 0.1);
    if (brk && lb === 23 && (p % 2 === 0 || p >= 8)) clap(t, 0.12 + p * 0.018);       // snare roll into the drop
    if (brk && lb === 22 && p === 0) noise(t, 0.05, 0.25, "bandpass", 2500, 0.6, rev, BAR * 2 - 0.05); // riser
    // bouncy bass on the off-beats, octave pop at the end of the bar
    if (!brk && (p === 2 || p === 6 || p === 10)) bassN(ROOT[ci], t, S * 1.6);
    if (!brk && p === 14) bassN(ROOT[ci] + 12, t, S * 1.2);
    // house piano: offbeat chord stabs (from bar 4), plus a "chord on 1" in the breakdown
    if (lb >= 4 && (p === 2 || p === 6 || p === 10 || p === 14)) piano(ch, t, S * 1.1, brk ? 0.05 : 0.035);
    if (brk && p === 0) piano(ch.concat([ch[0] - 12]), t, BAR * 0.9, 0.04);
    // brass hook
    if (hookOn) {
      HOOK[ci].forEach(function (h) {
        if (h[0] !== p) return;
        var len = h[2] * S * 0.9, fall = ci === 1 && h[0] === 8;
        brass(h[1], t, len, 0.07, fall);
        if (drop || lb >= 16) brass(h[1] - 12, t, len, 0.04, fall);   // octave doubling on the big sections
      });
    }
    // brass answers on the last bar of each phrase in the drop
    if (drop && ci === 3 && (p === 12 || p === 14)) ch.forEach(function (n) { brass(n, t, S * 1.3, 0.025); });
    // jackpot dings: end of every 8 bars and the first hit of the drop
    if (lb % 8 === 7 && p >= 12 && !brk) coin(t, 84 + (p - 12) * 3);
    if (lb === 24 && p === 0) { ch.concat([74, 79]).forEach(function (n) { brass(n, t, BEAT * 1.5, 0.035, true); }); for (var q = 0; q < 4; q++) coin(t + q * 0.05, 88 + q * 4); }
  }
  function tick() {
    while (nextT < ac.currentTime + 0.3) { sched(nextT, step); step++; nextT = slotTime(step); }
  }
  function want() { return !MUTED && !document.hidden && !onPage() && !document.querySelector("dialog[open]") && Date.now() < END; }
  function start() {
    if (playing) return;
    if (!ac && !setup()) return;
    if (ac.state === "suspended") ac.resume();
    playing = true;
    t0 = ac.currentTime + 0.08; step = 0; nextT = t0;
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
