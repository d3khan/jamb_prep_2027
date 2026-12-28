/* JAMB 2027 bundle — theme toggle, shared interactive helpers, topic navigation.
   Relative-only, no fetch(), no storage on file://. */
(function () {
  "use strict";

  function applyTheme(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    var btn = document.getElementById("theme-toggle");
    if (btn) btn.textContent = "Theme: " + theme;
  }

  function currentTheme() {
    var t = document.documentElement.getAttribute("data-theme");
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
    createCalculator();
    initLessonSteps();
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
        console.warn("[JAMB widget] default widget failed:", e);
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

  /* ---- nerfed JAMB CBT calculator (floating, offline, no eval) ----
     Immediate execution: each op applies as pressed. Only 0-9 . + − × ÷ % √ ± C ⌫ =.
     Shows Error on divide-by-zero or sqrt of negative. Hidden when printing. */
  function createCalculator() {
    var panel = document.createElement("div");
    panel.className = "calc-panel " + (window.innerWidth <= 640 ? "mobile" : "desktop");
    panel.setAttribute("aria-label", "Calculator");
    panel.innerHTML =
      '<div class="calc-bar"><div class="calc-handle"></div><div class="calc-title">JAMB Calculator</div>' +
      '<button class="calc-close" type="button" title="Close">&times;</button></div>' +
      '<div class="calc-display" role="log" aria-live="polite">0</div>' +
      '<div class="calc-keys">' +
      '<button class="calc-btn-key fn" type="button" data-op="√">√</button>' +
      '<button class="calc-btn-key fn" type="button" data-op="±">±</button>' +
      '<button class="calc-btn-key fn" type="button" data-op="%">%</button>' +
      '<button class="calc-btn-key fn" type="button" data-op="C">C</button>' +
      '<button class="calc-btn-key" type="button" data-digit="7">7</button>' +
      '<button class="calc-btn-key" type="button" data-digit="8">8</button>' +
      '<button class="calc-btn-key" type="button" data-digit="9">9</button>' +
      '<button class="calc-btn-key fn" type="button" data-op="÷">÷</button>' +
      '<button class="calc-btn-key" type="button" data-digit="4">4</button>' +
      '<button class="calc-btn-key" type="button" data-digit="5">5</button>' +
      '<button class="calc-btn-key" type="button" data-digit="6">6</button>' +
      '<button class="calc-btn-key fn" type="button" data-op="×">×</button>' +
      '<button class="calc-btn-key" type="button" data-digit="1">1</button>' +
      '<button class="calc-btn-key" type="button" data-digit="2">2</button>' +
      '<button class="calc-btn-key" type="button" data-digit="3">3</button>' +
      '<button class="calc-btn-key fn" type="button" data-op="−">−</button>' +
      '<button class="calc-btn-key" type="button" data-digit="0">0</button>' +
      '<button class="calc-btn-key" type="button" data-dot=".">.</button>' +
      '<button class="calc-btn-key" type="button" data-back="⌫">⌫</button>' +
      '<button class="calc-btn-key fn" type="button" data-op="+">+</button>' +
      '<button class="calc-btn-key eq" type="button" data-eq="1">=</button>' +
      '</div>' +
      '<div class="calc-hint">0&ndash;9 . + − × ÷ % √ ± C ⌫ = &mdash; no eval, no memory</div>';
    document.body.appendChild(panel);

    var btn = document.createElement("button");
    btn.className = "calc-btn";
    btn.type = "button";
    btn.title = "Open calculator";
    btn.textContent = "C";
    document.body.appendChild(btn);

    var state = { disp: "0", pendingOp: null, pendingVal: null, resetNext: false, error: false };
    var disp = panel.querySelector(".calc-display");
    function render() { disp.textContent = state.error ? "Error" : state.disp; }
    function clearAll() {
      state.disp = "0"; state.pendingOp = null; state.pendingVal = null;
      state.resetNext = false; state.error = false; render();
    }
    function setDisp(s) { state.disp = s; state.error = false; render(); }
    function opResult(a, op, b) {
      if (op === "+") return a + b;
      if (op === "−") return a - b;
      if (op === "×") return a * b;
      if (op === "÷") return b === 0 ? null : a / b;
      return b;
    }
    function pressOp(op) {
      var cur = parseFloat(state.disp);
      if (isNaN(cur)) cur = 0;
      if (state.pendingOp !== null && state.pendingVal !== null && !state.resetNext) {
        var r = opResult(state.pendingVal, state.pendingOp, cur);
        if (r === null) { setDisp("Error"); state.error = true; state.pendingOp = op; state.resetNext = true; render(); return; }
        state.disp = String(r);
      }
      state.pendingVal = parseFloat(state.disp);
      state.pendingOp = op;
      state.resetNext = true;
      render();
    }
    panel.addEventListener("click", function (ev) {
      var t = ev.target;
      if (t.tagName !== "BUTTON") return;
      if (t.classList.contains("calc-close")) { panel.style.display = "none"; open = false; return; }
      if (t.hasAttribute("data-digit")) {
        if (state.error || state.resetNext) { state.disp = t.getAttribute("data-digit"); state.error = false; state.resetNext = false; }
        else { state.disp = state.disp === "0" ? t.getAttribute("data-digit") : state.disp + t.getAttribute("data-digit"); }
        render(); return;
      }
      if (t.hasAttribute("data-dot")) {
        if (state.error) { setDisp("0."); render(); return; }
        if (state.resetNext) { setDisp("0."); render(); return; }
        if (state.disp.indexOf(".") === -1) { state.disp = state.disp + "."; render(); }
        return;
      }
      if (t.hasAttribute("data-back")) {
        if (state.error) { clearAll(); render(); return; }
        if (state.resetNext) { setDisp("0"); render(); return; }
        var s = state.disp.slice(0, -1);
        setDisp(s === "" || s === "-" ? "0" : s); render(); return;
      }
      if (t.hasAttribute("data-eq")) {
        if (state.pendingOp !== null && state.pendingVal !== null) {
          var r2 = opResult(state.pendingVal, state.pendingOp, parseFloat(state.disp));
          if (r2 === null) { setDisp("Error"); state.error = true; }
          else setDisp(String(r2));
          state.pendingOp = null; state.pendingVal = null; state.resetNext = true;
        } else { state.resetNext = true; }
        render(); return;
      }
      if (t.hasAttribute("data-op")) {
        var op = t.getAttribute("data-op");
        if (op === "C") { clearAll(); render(); return; }
        if (op === "√") {
          var v = parseFloat(state.disp);
          if (isNaN(v) || v < 0) { setDisp("Error"); state.error = true; }
          else setDisp(String(Math.sqrt(v)));
          state.resetNext = true; render(); return;
        }
        if (op === "±") {
          if (state.disp.indexOf("-") === 0) state.disp = state.disp.slice(1);
          else if (state.disp !== "0") state.disp = "-" + state.disp;
          state.resetNext = true; render(); return;
        }
        if (op === "%") {
          var pv = parseFloat(state.disp) / 100;
          setDisp(String(pv)); state.resetNext = true; render(); return;
        }
        pressOp(op); return;
      }
    });

    var open = false;
    function isMobile() { return window.innerWidth <= 640; }
    function setOpen(o) {
      open = o;
      panel.style.display = open ? "block" : "none";
      panel.className = "calc-panel " + (isMobile() ? "mobile" : "desktop");
    }
    btn.addEventListener("click", function () { setOpen(!open); });
    window.addEventListener("resize", function () {
      if (!open) return;
      panel.className = "calc-panel " + (isMobile() ? "mobile" : "desktop");
    });
    document.addEventListener("keydown", function (ev) {
      if (!open) return;
      if (ev.key === "Escape") { setOpen(false); }
    });

    var bar = panel.querySelector(".calc-bar");
    var dragging = false, offX = 0, offY = 0;
    bar.addEventListener("mousedown", function (ev) {
      if (isMobile()) return;
      dragging = true;
      offX = ev.clientX - panel.offsetLeft;
      offY = ev.clientY - panel.offsetTop;
      panel.style.cursor = "move";
    });
    window.addEventListener("mousemove", function (ev) {
      if (!dragging) return;
      panel.style.left = (ev.clientX - offX) + "px";
      panel.style.top = (ev.clientY - offY) + "px";
      panel.style.right = "auto"; panel.style.bottom = "auto";
    });
    window.addEventListener("mouseup", function () { dragging = false; panel.style.cursor = ""; });
  };
  /* ---- step navigation runtime: wraps .lesson-step sections ----
     Step 1 visible, rest hidden; Prev/Next buttons; "Done" on last step
     is in-memory only and resets on every page load. No storage. */
  function initLessonSteps() {
    var lesson = document.querySelector(".lesson");
    if (!lesson) return;

    var steps = Array.prototype.slice.call(
      lesson.querySelectorAll(".lesson-step")
    );
    var prev = lesson.querySelector("#lesson-prev");
    var next = lesson.querySelector("#lesson-next");
    var progress = lesson.querySelector(".lesson-progress");
    var current = 0;

    function show(i) {
      current = Math.max(0, Math.min(steps.length - 1, i));
      steps.forEach(function (s, idx) { s.hidden = idx !== current; });
      if (progress) {
        progress.textContent = "Step " + (current + 1) + " of " + steps.length;
      }
      if (prev) prev.disabled = current === 0;
      if (next) {
        next.disabled = false;
        next.textContent = current === steps.length - 1 ? "Done" : "Next &rarr;";
      }
      if (steps[current]) steps[current].scrollIntoView({ behavior: "smooth", block: "start" });
    }

    if (prev) prev.addEventListener("click", function () { show(current - 1); });
    if (next) next.addEventListener("click", function () {
      if (current < steps.length - 1) show(current + 1);
      else { next.disabled = true; next.textContent = "Done"; }
    });

    show(0);
  }

  /* ---- short answer helper: numerical / short text answers (Pattern B) ----
     opts: { answers: [...], hint: "...", explain: "..." } */
  window.JAMB.shortAnswer = function (containerId, opts) {
    var container = document.getElementById(containerId);
    if (!container) { console.warn("[JAMB.shortAnswer] missing", containerId); return; }

    var input = document.createElement("input");
    input.type = "text";
    input.className = "sa-input";
    input.setAttribute("aria-label", "Your answer");
    var check = document.createElement("button");
    check.type = "button";
    check.textContent = "Check";
    var fb = document.createElement("div");
    fb.className = "mcq-fb sa-fb";
    fb.setAttribute("aria-live", "polite");

    container.appendChild(input);
    container.appendChild(check);
    container.appendChild(fb);

    function normalise(s) {
      return String(s).trim().toLowerCase().replace(/\s+/g, " ");
    }
    check.addEventListener("click", function () {
      var given = normalise(input.value);
      if (!given) { fb.textContent = "Type an answer first."; fb.className = "mcq-fb sa-fb wrong"; return; }
      var ok = opts.answers.some(function (a) { return normalise(a) === given; });
      if (ok) {
        fb.textContent = "Correct. " + (opts.explain || "");
        fb.className = "mcq-fb sa-fb correct";
      } else {
        fb.textContent = "Not quite. " + (opts.hint || "Try again.");
        fb.className = "mcq-fb sa-fb wrong";
      }
    });
    input.addEventListener("keydown", function (ev) {
      if (ev.key === "Enter") { ev.preventDefault(); check.click(); }
    });
  };
})();