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

  /* ---------- music: an original Rat-Pack style big-band swing tune in B-flat ----------
     Swung eighths, walking bass, ride cymbal, Charleston piano comping, muted trumpet lead,
     a brass section that shouts the bridge, and a slot-machine jackpot at the end of each chorus. */
  var ac = null, master = null, playing = false, timer = null, step = 0, nextT = 0, t0 = 0;
  var MUTED = false;
  try { MUTED = localStorage.getItem("ufcvgm") === "1"; } catch (e) {}
  var BPM = 144, BEAT = 60 / BPM, BAR = BEAT * 4, SW = 2 / 3;   // swing: long-short eighths (2:1)
  var hz = function (m) { return 440 * Math.pow(2, (m - 69) / 12); };
  // form A A B A, one chord per bar (16 bars a chorus)
  var CHORD = {
    I: [62, 65, 67, 70], vi: [58, 62, 65, 67], ii: [60, 63, 67, 70], V: [57, 60, 63, 65],
    IV: [58, 60, 63, 67], dim: [58, 61, 64, 67], If: [58, 62, 65, 70]
  };
  var A = ["I", "vi", "ii", "V"], Bs = ["IV", "dim", "If", "V"];
  var FORM = A.concat(A, Bs, A);
  var WALK = {
    I: [46, 50, 53, 44], vi: [43, 46, 50, 49], ii: [48, 51, 55, 42], V: [41, 45, 48, 47],
    IV: [51, 48, 46, 53], dim: [52, 49, 46, 42], If: [41, 46, 50, 40]
  };
  // trumpet melody, 8 swung eighths per bar (0 = rest)
  var MEL_A1 = [[70, 0, 74, 77, 0, 79, 77, 0], [74, 0, 0, 0, 0, 70, 72, 74], [75, 0, 74, 72, 0, 70, 67, 0], [69, 0, 0, 72, 0, 0, 0, 0]];
  var MEL_A2 = [[70, 0, 74, 77, 0, 79, 82, 0], [81, 0, 79, 77, 0, 74, 72, 74], [75, 0, 77, 75, 0, 72, 69, 0], [70, 0, 0, 0, 0, 0, 0, 0]];
  var noiseBuf = null, rev = null, horn = null, trp = null;

  function envGain(t, a, peak, len, r) {
    var g = ac.createGain();
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(peak, t + a);
    g.gain.setValueAtTime(peak, t + Math.max(a, len)); g.gain.exponentialRampToValueAtTime(0.0001, t + Math.max(a, len) + r);
    return g;
  }
  function tone(type, f, t, len, vol, a, r, dest, detune) {
    var o = ac.createOscillator(); o.type = type; o.frequency.value = f; if (detune) o.detune.value = detune;
    var g = envGain(t, a, vol, len, r); o.connect(g); g.connect(dest); o.start(t); o.stop(t + len + r + 0.05); return o;
  }
  function noise(t, len, vol, type, f, q, dest) {
    var s = ac.createBufferSource(); s.buffer = noiseBuf;
    var fl = ac.createBiquadFilter(); fl.type = type; fl.frequency.value = f; if (q) fl.Q.value = q;
    var g = ac.createGain(); g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.001, t + len);
    s.connect(fl); fl.connect(g); g.connect(dest || master); s.start(t); s.stop(t + len + 0.02);
  }
  // upright bass: sine + a little triangle, plucked
  function bass(m, t) { tone("sine", hz(m), t, BEAT * 0.55, 0.42, 0.006, 0.18, master); tone("triangle", hz(m), t, BEAT * 0.25, 0.12, 0.004, 0.12, master); }
  // piano-ish stab
  function piano(ns, t, len, vol) { ns.forEach(function (n) { tone("triangle", hz(n), t, len, vol, 0.004, 0.35, rev); tone("sine", hz(n + 12), t, len * 0.5, vol * 0.35, 0.003, 0.2, rev); }); }
  // brass section: detuned saws through a filter that opens on the attack (the "blat")
  function brass(ns, t, len, vol, fall) {
    ns.forEach(function (n, i) {
      [-7, 7].forEach(function (dt) {
        var o = ac.createOscillator(); o.type = "sawtooth"; o.frequency.setValueAtTime(hz(n + 12), t); o.detune.value = dt;
        if (fall) o.frequency.exponentialRampToValueAtTime(hz(n + 12) * 0.7, t + len + 0.25);
        var f = ac.createBiquadFilter(); f.type = "lowpass"; f.Q.value = 3;
        f.frequency.setValueAtTime(500, t); f.frequency.linearRampToValueAtTime(3200, t + 0.05); f.frequency.exponentialRampToValueAtTime(1300, t + len);
        var g = envGain(t, 0.02, vol, len, fall ? 0.3 : 0.09);
        o.connect(f); f.connect(g); g.connect(horn); o.start(t); o.stop(t + len + 0.5);
      });
    });
  }
  // muted trumpet: saw + square, nasal band-pass, delayed vibrato
  function trumpet(m, t, len) {
    var o = ac.createOscillator(), o2 = ac.createOscillator(); o.type = "sawtooth"; o2.type = "square";
    o.frequency.value = hz(m); o2.frequency.value = hz(m); o2.detune.value = 5;
    var lfo = ac.createOscillator(), lg = ac.createGain(); lfo.frequency.value = 5.6; lg.gain.setValueAtTime(0, t); lg.gain.linearRampToValueAtTime(hz(m) * 0.012, t + Math.min(len, 0.35));
    lfo.connect(lg); lg.connect(o.frequency); lg.connect(o2.frequency);
    var bp = ac.createBiquadFilter(); bp.type = "bandpass"; bp.frequency.value = 1400; bp.Q.value = 1.6;
    var g = envGain(t, 0.03, 0.2, len, 0.12), g2 = ac.createGain(); g2.gain.value = 0.35;
    o.connect(bp); o2.connect(g2); g2.connect(bp); bp.connect(g); g.connect(trp);
    [o, o2, lfo].forEach(function (x) { x.start(t); x.stop(t + len + 0.2); });
  }
  function ride(t, v) { noise(t, 0.35, v, "bandpass", 7800, 1.2); tone("sine", 5200, t, 0.01, v * 0.12, 0.001, 0.25, master); }
  function kick(t) { var o = ac.createOscillator(), g = ac.createGain(); o.frequency.setValueAtTime(110, t); o.frequency.exponentialRampToValueAtTime(45, t + 0.1); g.gain.setValueAtTime(0.35, t); g.gain.exponentialRampToValueAtTime(0.001, t + 0.25); o.connect(g); g.connect(master); o.start(t); o.stop(t + 0.3); }
  function coin(t, m) { tone("square", hz(m), t, 0.05, 0.05, 0.001, 0.12, rev); tone("sine", hz(m + 7), t + 0.05, 0.05, 0.05, 0.001, 0.25, rev); }

  function setup() {
    var C = window.AudioContext || window.webkitAudioContext;
    if (!C) return false;
    ac = new C();
    master = ac.createGain(); master.gain.value = 0;
    var comp = ac.createDynamicsCompressor(); comp.threshold.value = -14; comp.ratio.value = 3;
    master.connect(comp); comp.connect(ac.destination);
    noiseBuf = ac.createBuffer(1, ac.sampleRate, ac.sampleRate);
    var ch = noiseBuf.getChannelData(0); for (var i = 0; i < ch.length; i++) ch[i] = Math.random() * 2 - 1;
    // small "showroom" reverb: a decaying noise impulse
    var len = Math.floor(ac.sampleRate * 1.6), ir = ac.createBuffer(2, len, ac.sampleRate);
    for (var c = 0; c < 2; c++) { var d = ir.getChannelData(c); for (var j = 0; j < len; j++) d[j] = (Math.random() * 2 - 1) * Math.pow(1 - j / len, 3); }
    var cv = ac.createConvolver(); cv.buffer = ir; var wet = ac.createGain(); wet.gain.value = 0.22; cv.connect(wet); wet.connect(master);
    rev = ac.createGain(); rev.connect(master); rev.connect(cv);
    horn = ac.createGain(); horn.gain.value = 1; horn.connect(master); horn.connect(cv);
    trp = ac.createGain(); trp.gain.value = 1; trp.connect(master); trp.connect(cv);
    return true;
  }
  // k = eighth-note index from the start
  function slotTime(k) { var bar = Math.floor(k / 8), j = k % 8; return t0 + bar * BAR + Math.floor(j / 2) * BEAT + (j % 2) * SW * BEAT; }
  function sched(t, k) {
    var bar = Math.floor(k / 8), j = k % 8, beat = Math.floor(j / 2), off = j % 2;
    var cb = bar % 16, sym = FORM[cb], ch = CHORD[sym], sec = Math.floor(cb / 4), chorus = Math.floor(bar / 16);
    var intro = bar < 4;
    // drums: ride "ding, ding-a ding", hi-hat foot on 2 & 4, feathered kick
    if (!off) ride(t, beat % 2 ? 0.09 : 0.12);
    if (off && (beat === 1 || beat === 3)) ride(t, 0.07);
    if (!off && (beat === 1 || beat === 3)) noise(t, 0.05, 0.12, "highpass", 6000);
    if (!off && (beat === 0 || beat === 2)) kick(t);
    if (off && beat === 3 && cb % 4 === 3) noise(t, 0.12, 0.18, "bandpass", 1800, 0.8); // snare kick-in to the next phrase
    // walking bass on every beat
    if (!off) bass(WALK[sym][beat], t);
    // piano: Charleston comp (beat 1 and the "and" of 2)
    if (j === 0) piano(ch, t, BEAT * 0.5, 0.05);
    if (j === 3) piano(ch, t, BEAT * 0.35, 0.04);
    if (intro) return;
    // melody on the A sections, brass shouts the bridge
    if (sec === 2) {
      if (j === 0 || j === 3) brass(ch, t, BEAT * 0.4, 0.05);
      if (cb === 11 && j === 6) brass(CHORD.V, t, BEAT * 1.2, 0.05, true);
    } else {
      var mel = (sec === 3 ? MEL_A2 : MEL_A1)[cb % 4], n = mel[j];
      if (n && !(chorus % 2 && sec === 0)) {
        var e = j + 1; while (e < 8 && !mel[e]) e++;
        trumpet(n + (chorus % 2 ? 0 : 0), t, Math.min(slotTime(k + (e - j)) - t, BEAT * 2) * 0.92);
      } else if (n && chorus % 2 && sec === 0) {
        // second time through, the band answers instead of the trumpet on the first A
        if (j === 0 || j === 5) brass(ch, t, BEAT * 0.3, 0.045);
      }
      if (cb % 4 === 3 && j === 7) brass(CHORD[FORM[(cb + 1) % 16]], t, BEAT * 0.3, 0.05); // push into the next phrase
    }
    // slot-machine jackpot at the end of every chorus
    if (cb === 15 && off) for (var q = 0; q < 3; q++) coin(t + q * 0.06, 84 + beat * 2 + q * 4);
    if (cb === 0 && j === 0 && bar > 4) { brass(CHORD.I.concat([74]), t, BEAT * 1.6, 0.05); }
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
