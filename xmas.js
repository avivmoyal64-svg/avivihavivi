/* Christmas theme switch (owner request). A 🎄 button next to the music button flips the whole site between the
   Vegas theme (or the normal look after the Vegas week) and a Christmas theme: falling snow, string lights,
   snow-capped cards, a "Merry Fightmas" sign and red/green/gold colours. Tap again to switch back.
   The choice is remembered per visitor. The button is available until Jan 1 2027. Loaded after vegas.js. */
(function () {
  var XEND = 1798761600000;  // 2027-01-01T00:00:00Z
  var VEND = 1797163200000;  // end of the Vegas week (same as vegas.js)
  if (Date.now() >= XEND) return;
  var root = document.documentElement;
  var reduce = false;
  try { reduce = matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}
  var on = false;
  try { on = localStorage.getItem("ufcxmas") === "1"; } catch (e) {}

  function apply() {
    if (on) root.dataset.ev = "xmas";
    else if (window.nyOn && window.nyOn()) root.dataset.ev = "ny27";     /* 2027 theme (y27.js) */
    else if (Date.now() < VEND) root.dataset.ev = "ufc335";
    else delete root.dataset.ev;
    var b = document.getElementById("xmb");
    if (b) {
      b.classList.toggle("on", on);
      b.title = on ? "Back to the Vegas theme" : "Switch to the Christmas theme";
      if (Date.now() >= VEND) b.title = on ? "Back to the normal theme" : "Switch to the Christmas theme";
      b.setAttribute("aria-label", b.title);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    }
    if (on) build();
  }

  var built = false;
  function build() {
    if (built) return; built = true;
    // sign over the hero
    var hc = document.getElementById("hc");
    if (hc && !document.getElementById("xms")) {
      var s = document.createElement("div"); s.id = "xms";
      s.innerHTML = '<div class="xms-top">🎄</div><div class="xms-in"><small>Season\'s greetings from the cage</small>' +
        '<b>MERRY FIGHTMAS</b>' + (Date.now() < VEND ? '<span class="xms-ev">UFC 335 · Sat Dec 12</span>' : '') +
        '<em>Ho ho ho! Make your picks</em></div>';
      hc.insertBefore(s, hc.firstChild);
    }
    // string lights across the top of the hero and every page header
    var lights = function () {
      var g = document.createElement("div"); g.className = "xmg"; g.setAttribute("aria-hidden", "true");
      var h = ""; for (var i = 0; i < 40; i++) h += '<i class="c' + (i % 4) + '"></i>';
      g.innerHTML = h; return g;
    };
    var hero = document.getElementById("hero");
    if (hero) hero.appendChild(lights());
    document.querySelectorAll(".pgs .pgh").forEach(function (p) { p.appendChild(lights()); });
    // snow
    if (!reduce) {
      var f = document.createElement("div"); f.id = "xmf"; f.setAttribute("aria-hidden", "true");
      var flakes = ["❄", "❅", "❆", "•", "•", "•"], html = "";
      for (var k = 0; k < 42; k++) {
        var ch = flakes[k % flakes.length], dot = ch === "•";
        var x = (Math.random() * 100).toFixed(1), dl = (Math.random() * 16).toFixed(1), du = (9 + Math.random() * 12).toFixed(1);
        var sz = dot ? 6 + Math.random() * 8 : 12 + Math.random() * 14, sw = (20 + Math.random() * 40).toFixed(0);
        html += '<i style="left:' + x + '%;font-size:' + sz.toFixed(0) + 'px;--sw:' + sw + 'px;animation-delay:-' + dl + 's,-' + (Math.random() * 4).toFixed(1) + 's;animation-duration:' + du + 's,' + (3 + Math.random() * 3).toFixed(1) + 's;opacity:' + (0.55 + Math.random() * 0.45).toFixed(2) + '">' + ch + "</i>";
      }
      f.innerHTML = html; document.body.appendChild(f);
    }
  }

  function mk() {
    if (document.getElementById("xmb")) return;
    var b = document.createElement("button");
    b.id = "xmb"; b.type = "button"; b.textContent = "🎄";
    b.onclick = function () { window.xmasSet(!on, b); };
    document.body.appendChild(b);
    apply();
  }
  // also used by the theme row in the side menu; el = the tapped button (the change opens as a circle from it), quiet = no animation
  window.xmasSet = function (v, el, quiet) {
    if (v === on) return;
    var go = function () {
      on = v; try { localStorage.setItem("ufcxmas", on ? "1" : "0"); } catch (e) {}
      if (on && window.nySet) window.nySet(false);
      apply(); if (!quiet && window.nyPaint) window.nyPaint();
    };
    if (!quiet && el && window.fxSwap) window.fxSwap(go, el); else go();
    if (v && !quiet) burst();
  };
  // a quick flurry of snow when Christmas is switched on
  function burst() {
    if (reduce) return;
    var w = document.createElement("div"); w.className = "xmburst"; w.setAttribute("aria-hidden", "true");
    var h = ""; for (var i = 0; i < 26; i++) h += '<i style="left:' + (Math.random() * 100).toFixed(1) + '%;animation-delay:' + (Math.random() * 0.6).toFixed(2) + 's;font-size:' + (14 + Math.random() * 18).toFixed(0) + 'px">' + ["❄", "❅", "❆", "🎁", "⭐"][i % 5] + "</i>";
    w.innerHTML = h; document.body.appendChild(w); setTimeout(function () { w.remove(); }, 2600);
  }
  // keep the music button's neighbour in the right place after the Vegas week (music button is gone then)
  setInterval(function () {
    var b = document.getElementById("xmb");
    if (b) b.classList.toggle("solo", !document.getElementById("vgm") || Date.now() >= VEND);
    if (Date.now() >= XEND) { if (b) b.remove(); if (root.dataset.ev === "xmas") delete root.dataset.ev; }
  }, 1000);

  if (on) apply();
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mk); else mk();
})();
