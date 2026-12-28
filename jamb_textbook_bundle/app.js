/* JAMB 2027 bundle — theme toggle, shared interactive helpers, topic navigation.
   Relative-only, no fetch(), localStorage-safe on file://. */
(function () {
  "use strict";
  var KEY = "jamb-theme";

  function applyTheme(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    var btn = document.getElementById("theme-toggle");
    if (btn) btn.textContent = "Theme: " + theme;
    try { localStorage.setItem(KEY, theme); } catch (e) { /* file:// storage may fail; ignore */ }
  }

  function currentTheme() {
    var t = null;
    try { t = localStorage.getItem(KEY); } catch (e) { /* ignore */ }
    return t === "light" ? "light" : "dark";
  }

  document.addEventListener("DOMContentLoaded", function () {
    applyTheme(currentTheme());
    var btn = document.getElementById("theme-toggle");
    if (btn) {
      btn.addEventListener("click", function () {
        var now = document.documentElement.getAttribute("data-theme") === "light" ? "dark" : "light";
        applyTheme(now);
      });
    }
    renderTopicNav();
    runDefaultWidgets();
  });

  window.JAMB = window.JAMB || {};

  /* ---- shared MCQ helper: JAMB.mcq(containerId, choices, correctIndex, explanations) ---- */
  window.JAMB.mcq = function (containerId, choices, correctIndex, explanations) {
    var c = document.getElementById(containerId);
    if (!c) return;
    var html = '<div class="mcq" id="' + containerId + '-inner">';
    for (var i = 0; i < choices.length; i++) {
      var letter = String.fromCharCode(65 + i);
      html += '<button type="button" data-i="' + i + '">' + letter + ". " + choices[i] + "</button>";
    }
    html += '<div class="mcq-fb" role="status"></div></div>';
    c.innerHTML = html;
    var inner = document.getElementById(containerId + "-inner");
    var fb = inner.querySelector(".mcq-fb");
    inner.addEventListener("click", function (ev) {
      var t = ev.target;
      if (t.tagName !== "BUTTON") return;
      var i = parseInt(t.getAttribute("data-i"), 10);
      if (i === correctIndex) {
        fb.className = "mcq-fb correct";
        fb.textContent = "Correct! " + (explanations && explanations[i] ? explanations[i] : "");
      } else {
        fb.className = "mcq-fb wrong";
        fb.textContent = "Not quite. " + (explanations && explanations[i] ? explanations[i] : "Try again — re-read the rule above.");
      }
    });
  };

  /* ---- default widget runner: pages register init fns so widgets show an
         example result on load instead of sitting blank ---- */
  window.JAMB._defaults = [];
  window.JAMB.onDefault = function (fn) { window.JAMB._defaults.push(fn); };
  function runDefaultWidgets() {
    for (var i = 0; i < window.JAMB._defaults.length; i++) {
      try { window.JAMB._defaults[i](); } catch (e) { /* widget optional */ }
    }
  }

  /* ---- topic navigation: uses window.JAMB_TOPICS (from ../topics.js) ---- */
  function renderTopicNav() {
    var host = document.getElementById("topic-nav");
    if (!host || !window.JAMB_TOPICS) return;
    var list = window.JAMB_TOPICS;
    var idx = -1;
    var here = location.pathname.split("/").pop();
    for (var i = 0; i < list.length; i++) { if (list[i].file === here) { idx = i; break; } }
    if (idx < 0) return;
    var html = "";
    if (idx > 0) {
      html += '<a class="btn nav-btn nav-prev" href="./' + list[idx - 1].file + '">&larr; Previous: ' +
        list[idx - 1].num + ". " + list[idx - 1].title + "</a> ";
    }
    html += '<a class="btn nav-btn" href="../index.html">Contents</a> ';
    if (idx < list.length - 1) {
      html += '<a class="btn nav-btn nav-next primary" href="./' + list[idx + 1].file + '">Next Topic: ' +
        list[idx + 1].num + ". " + list[idx + 1].title + " &rarr;</a>";
    }
    host.innerHTML = html;
  }

  /* ---- interactive modular clock: JAMB.clock(svgId, opts) ----
     opts: {a, n, onValue(a, n)} — draggable hand, clickable ticks, steppers. */
  window.JAMB.clock = function (svgId, opts) {
    var svg = document.getElementById(svgId);
    if (!svg) return null;
    var state = { a: opts.a, n: opts.n };
    var cx = 150, cy = 150, R = 105;

    function build() {
      var n = state.n;
      var s = '<circle cx="' + cx + '" cy="' + cy + '" r="' + (R + 22) + '" fill="#161b22" stroke="#58a6ff" stroke-width="2"/>';
      for (var k = 0; k < n; k++) {
        var ang = (k / n) * 2 * Math.PI - Math.PI / 2;
        var tx = cx + (R + 12) * Math.cos(ang), ty = cy + (R + 12) * Math.sin(ang);
        s += '<text class="tick-label" data-k="' + k + '" x="' + tx.toFixed(1) + '" y="' + (ty + 4).toFixed(1) +
          '" fill="#9db1c4" font-size="11" text-anchor="middle" font-family="Consolas,monospace">' + k + "</text>";
      }
      var r = ((state.a % n) + n) % n;
      var hang = (r / n) * 2 * Math.PI - Math.PI / 2;
      var hx = cx + (R - 18) * Math.cos(hang), hy = cy + (R - 18) * Math.sin(hang);
      s += '<line class="hand" id="' + svgId + '-hand" x1="' + cx + '" y1="' + cy + '" x2="' + hx.toFixed(1) +
        '" y2="' + hy.toFixed(1) + '" stroke="#f78166" stroke-width="4" stroke-linecap="round"/>';
      s += '<circle cx="' + cx + '" cy="' + cy + '" r="5" fill="#f78166"/>';
      s += '<text x="' + cx + '" y="' + (cy + 46) + '" fill="#3fb950" font-size="13" text-anchor="middle" font-family="Consolas,monospace" id="' +
        svgId + '-label">' + state.a + " mod " + n + " = " + r + "</text>";
      svg.innerHTML = s;
      bind();
    }

    function setA(a) {
      state.a = a;
      build();
      if (opts.onValue) opts.onValue(state.a, state.n);
    }

    function bind() {
      var hand = svg.querySelector(".hand");
      var dragging = false;
      function pointToValue(ev) {
        var rect = svg.getBoundingClientRect();
        var px = (ev.clientX - rect.left) * (300 / rect.width);
        var py = (ev.clientY - rect.top) * (300 / rect.height);
        var ang = Math.atan2(py - cy, px - cx) + Math.PI / 2;
        if (ang < 0) ang += 2 * Math.PI;
        var k = Math.round((ang / (2 * Math.PI)) * state.n) % state.n;
        return k;
      }
      svg.addEventListener("pointerdown", function (ev) {
        var t = ev.target;
        if (t.classList && t.classList.contains("tick-label")) {
          setA(parseInt(t.getAttribute("data-k"), 10));
          return;
        }
        dragging = true;
        svg.setPointerCapture(ev.pointerId);
        setA(pointToValue(ev));
      });
      svg.addEventListener("pointermove", function (ev) { if (dragging) setA(pointToValue(ev)); });
      svg.addEventListener("pointerup", function () { dragging = false; });
      svg.addEventListener("pointercancel", function () { dragging = false; });
    }

    build();
    return {
      set: setA,
      get: function () { return state; },
      setN: function (n) { if (n >= 2) { state.n = n; build(); if (opts.onValue) opts.onValue(state.a, state.n); } }
    };
  };
})();