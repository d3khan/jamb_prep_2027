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
    if (window.JAMB.widgets) window.JAMB.widgets.mountAll();
  });

  window.JAMB = window.JAMB || {};

  /* ---- shared MCQ helper: JAMB.mcq(containerId, choices, correctIndex, explanations) ----
      Built with document.createElement (no innerHTML string concat). Buttons use
      type="button"; the group has role="group" and feedback uses role="status"
      with aria-live="polite". A reset/retry is available by re-clicking the
      feedback after an attempt, guarding against missing data-i attributes. */
  window.JAMB.mcq = function (containerId, choices, correctIndex, explanations) {
    var c = document.getElementById(containerId);
    if (!c) {
      console.warn("JAMB.mcq: container '#" + containerId + "' not found");
      return;
    }
    while (c.firstChild) c.removeChild(c.firstChild);
    var inner = document.createElement("div");
    inner.className = "mcq";
    inner.id = containerId + "-inner";
    inner.setAttribute("role", "group");
    inner.setAttribute("aria-label", "Multiple choice");
    for (var i = 0; i < choices.length; i++) {
      var btn = document.createElement("button");
      btn.type = "button";
      btn.setAttribute("data-i", i);
      btn.textContent = String.fromCharCode(65 + i) + ". " + choices[i];
      inner.appendChild(btn);
    }
    var fb = document.createElement("div");
    fb.className = "mcq-fb";
    fb.setAttribute("role", "status");
    fb.setAttribute("aria-live", "polite");
    inner.appendChild(fb);
    c.appendChild(inner);

    var answered = false;
    function reset() {
      answered = false;
      fb.className = "mcq-fb";
      fb.textContent = "";
      for (var k = 0; k < inner.children.length; k++) {
        var b = inner.children[k];
        if (b.tagName === "BUTTON") {
          b.disabled = false;
          b.style.opacity = "";
        }
      }
    }
    inner.addEventListener("click", function (ev) {
      if (answered) return;
      var t = ev.target;
      while (t && t !== inner) {
        if (t.tagName === "BUTTON") break;
        t = t.parentNode;
      }
      if (!t || t.tagName !== "BUTTON") return;
      var raw = t.getAttribute("data-i");
      if (raw == null) return; // guard against missing data-i
      var i = parseInt(raw, 10);
      answered = true;
      var isCorrect = i === correctIndex;
      fb.className = "mcq-fb " + (isCorrect ? "correct" : "wrong");
      fb.textContent = (isCorrect ? "Correct! " : "Not quite. ") +
        (explanations && explanations[i] ? explanations[i] :
         (isCorrect ? "" : "Try again — re-read the rule above."));
      for (var k = 0; k < inner.children.length; k++) {
        var b = inner.children[k];
        if (b.tagName === "BUTTON") b.disabled = true;
      }
    });
    // retry/reset: re-click the feedback to re-arm the question
    fb.addEventListener("click", function () {
      if (!answered) return;
      reset();
    });
  };

  /* ---- default widget runner: pages register init fns so widgets show an
         example result on load instead of sitting blank ---- */
  window.JAMB._defaults = [];
  window.JAMB.onDefault = function (fn) { window.JAMB._defaults.push(fn); };
  function runDefaultWidgets() {
    for (var i = 0; i < window.JAMB._defaults.length; i++) {
      try { window.JAMB._defaults[i](); } catch (e) {
        console.warn("JAMB: default widget failed:", e);
      }
    }
  }

  /* ---- topic navigation: uses window.JAMB_TOPICS (from ../topics.js) ---- */
  function subjectOf(file) {
    var pre = String(file).split("_")[0];
    return {"math": "Mathematics", "phys": "Physics", "eng": "Use of English",
            "cs": "Computer Studies"}[pre] || "";
  }
  function renderTopicNav() {
    var host = document.getElementById("topic-nav");
    if (!host || !window.JAMB_TOPICS) return;
    var list = window.JAMB_TOPICS;
    var idx = -1;
    var here = decodeURIComponent(location.pathname)
      .replace(/\\/g, "/")
      .split("/")
      .pop()
      .split("?")[0];
    if (!here || here === "/" || here === "") {
      var bodyFile = document.body && document.body.getAttribute("data-topic-file");
      here = bodyFile || here;
    }
    for (var i = 0; i < list.length; i++) { if (list[i].file === here) { idx = i; break; } }
    if (idx < 0) return;
    var hereSubj = subjectOf(list[idx].file);
    var html = "";
    function navLink(cls, label, t) {
      var subj = subjectOf(t.file);
      var cross = subj && subj !== hereSubj ? " <span class=\"nav-subj\">(" + subj + ")</span>" : "";
      return '<a class="btn nav-btn ' + cls + '" href="./' + t.file + '">' + label +
        t.num + ". " + t.title + cross + "</a>";
    }
    if (idx > 0) {
      html += navLink("nav-btn nav-prev", "&larr; Previous: ", list[idx - 1]) + " ";
    }
    html += '<a class="btn nav-btn" href="../index.html">Contents</a> ';
    if (idx < list.length - 1) {
      html += navLink("nav-btn nav-next primary", "Next Topic: ", list[idx + 1]);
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
    }

    function setA(a) {
      state.a = a;
      build();
      if (opts.onValue) opts.onValue(state.a, state.n);
    }

    function bind() {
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
      svg.onpointerdown = function (ev) {
        var t = ev.target;
        if (t.classList && t.classList.contains("tick-label")) {
          setA(parseInt(t.getAttribute("data-k"), 10));
          return;
        }
        dragging = true;
        svg.setPointerCapture(ev.pointerId);
        setA(pointToValue(ev));
      };
      svg.onpointermove = function (ev) { if (dragging) setA(pointToValue(ev)); };
      svg.onpointerup = function () { dragging = false; };
      svg.onpointercancel = function () { dragging = false; };
    }

    build();
    bind();
    return {
      set: setA,
      get: function () { return state; },
      setN: function (n) { if (n >= 2) { state.n = n; build(); if (opts.onValue) opts.onValue(state.a, state.n); } }
    };
  };
})();