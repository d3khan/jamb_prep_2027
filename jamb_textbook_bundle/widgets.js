/* JAMB 2027 bundle — dependency-free widget runtime.
   Topics declare widgets via <div data-widget="name" ...> and register
   factories with JAMB.widgets.register(name, factory). mountAll() runs on
   DOMContentLoaded. A broken widget warns via console.warn and renders a
   visible "diagram unavailable" notice so one failure never hides silently
   or breaks sibling widgets. */
(function () {
  "use strict";
  window.JAMB = window.JAMB || {};
  if (window.JAMB.widgets) return; // already initialised

  var registry = {};

  window.JAMB.widgets = {
    /* register(name, factory) — factory(el) receives the widget element and
       may return a teardown fn or nothing. */
    register: function (name, factory) {
      if (typeof name !== "string" || !name) {
        console.warn("JAMB.widgets.register: invalid name", name);
        return;
      }
      if (typeof factory !== "function") {
        console.warn("JAMB.widgets.register: factory for '" + name + "' is not a function");
        return;
      }
      registry[name] = factory;
    },

    /* mount one element by reading its data-widget attribute. */
    mount: function (el) {
      if (!el || !el.getAttribute) return;
      if (el._jambOk) return; // already mounted
      var name = el.getAttribute("data-widget");
      if (!name) return;
      var factory = registry[name];
      if (!factory) {
        console.warn("[JAMB widget] no factory registered for '" + name + "'");
        el.setAttribute("data-widget-error", "true");
        showFallback(el, "diagram unavailable: widget '" + name + "' not registered");
        return;
      }
      try {
        var teardown = factory(el);
        el._jambTeardown = typeof teardown === "function" ? teardown : null;
        el._jambOk = true;
        el.removeAttribute("data-widget-error");
      } catch (err) {
        console.warn("[JAMB widget] widget '" + name + "' threw:", err);
        el.setAttribute("data-widget-error", "true");
        showFallback(el, "diagram unavailable: '" + name + "' failed to load");
      }
    },

    /* mount every [data-widget] element in the document (or a scope). */
    mountAll: function (scope) {
      var root = scope || document;
      var nodes = root.querySelectorAll("[data-widget]");
      for (var i = 0; i < nodes.length; i++) {
        mount(nodes[i]);
      }
    },

    teardownAll: function () {
      document.querySelectorAll("[data-widget]").forEach(function (el) {
        if (el._jambTeardown) { try { el._jambTeardown(); } catch (e) {} }
      });
    },

    /* ---- reusable, dependency-free widget helpers (no storage, no fetch) ---- */
    helpers: {
      /* makeSlider(container, opts) -> {el, input, readout, setValue, destroy}
         opts: min, max, value, step, onChange(value), label, readoutPrefix */
      makeSlider: function (container, opts) {
        opts = opts || {};
        var wrap = document.createElement("div");
        wrap.className = "widget-slider";
        if (opts.label) {
          var lab = document.createElement("label");
          lab.textContent = opts.label;
          wrap.appendChild(lab);
        }
        var input = document.createElement("input");
        input.type = "range";
        input.min = opts.min != null ? opts.min : 0;
        input.max = opts.max != null ? opts.max : 100;
        input.step = opts.step != null ? opts.step : 1;
        input.value = opts.value != null ? opts.value : input.min;
        wrap.appendChild(input);
        var readout = document.createElement("span");
        readout.className = "slider-readout";
        readout.textContent = (opts.readoutPrefix || "") + input.value;
        wrap.appendChild(readout);
        container.appendChild(wrap);
        function refresh() { readout.textContent = (opts.readoutPrefix || "") + input.value; }
        input.addEventListener("input", function () {
          refresh();
          if (opts.onChange) opts.onChange(parseInt(input.value, 10));
        });
        refresh();
        if (opts.onChange) opts.onChange(parseInt(input.value, 10));
        return {
          el: wrap, input: input, readout: readout,
          setValue: function (v) { input.value = v; refresh(); if (opts.onChange) opts.onChange(parseInt(v, 10)); },
          destroy: function () { if (wrap.parentNode) wrap.parentNode.removeChild(wrap); }
        };
      },

      /* makeReadout(container, text) -> {el, setText} */
      makeReadout: function (container, text) {
        var el = document.createElement("div");
        el.className = "widget-readout";
        el.textContent = text == null ? "" : String(text);
        container.appendChild(el);
        return { el: el, setText: function (t) { el.textContent = t == null ? "" : String(t); } };
      },

      /* drawAxes(svg, opts) -> draws x and y axis lines with labels.
         opts: x1, y1, x2, y2 (x-axis), labelX, labelY, stroke, strokeWidth */
      drawAxes: function (svg, opts) {
        opts = opts || {};
        var ns = "http://www.w3.org/2000/svg";
        var x1 = opts.x1 == null ? 30 : opts.x1;
        var y1 = opts.y1 == null ? 240 : opts.y1;
        var x2 = opts.x2 == null ? 300 : opts.x2;
        var y2 = opts.y2 == null ? 240 : opts.y2;
        var stroke = opts.stroke || "#9db1c4";
        var sw = opts.strokeWidth != null ? opts.strokeWidth : 1;
        function line(a, b, c, d, cls, extra) {
          var el = document.createElementNS(ns, "line");
          el.setAttribute("x1", a); el.setAttribute("y1", b);
          el.setAttribute("x2", c); el.setAttribute("y2", d);
          el.setAttribute("stroke", stroke); el.setAttribute("stroke-width", sw);
          if (cls) el.setAttribute("class", cls);
          if (extra) for (var k in extra) el.setAttribute(k, extra[k]);
          svg.appendChild(el); return el;
        }
        line(x1, y1, x2, y2, "axis-x");
        line(x1, y1, x1, opts.oy != null ? opts.oy : 30, "axis-y");
        if (opts.labelX) {
          var lx = document.createElementNS(ns, "text");
          lx.setAttribute("x", x2); lx.setAttribute("y", y1 + 18);
          lx.setAttribute("text-anchor", "end"); lx.setAttribute("font-size", "11");
          lx.setAttribute("fill", stroke); lx.textContent = opts.labelX;
          svg.appendChild(lx);
        }
        if (opts.labelY) {
          var ly = document.createElementNS(ns, "text");
          ly.setAttribute("x", x1 - 6); ly.setAttribute("y", 30);
          ly.setAttribute("text-anchor", "end"); ly.setAttribute("font-size", "11");
          ly.setAttribute("fill", stroke); ly.textContent = opts.labelY;
          svg.appendChild(ly);
        }
      },

      /* arrow(svg, x1, y1, x2, y2, opts) -> line with arrowhead marker */
      arrow: function (svg, x1, y1, x2, y2, opts) {
        opts = opts || {};
        var ns = "http://www.w3.org/2000/svg";
        var stroke = opts.stroke || "#58a6ff";
        var sw = opts.strokeWidth != null ? opts.strokeWidth : 2;
        var el = document.createElementNS(ns, "line");
        el.setAttribute("x1", x1); el.setAttribute("y1", y1);
        el.setAttribute("x2", x2); el.setAttribute("y2", y2);
        el.setAttribute("stroke", stroke); el.setAttribute("stroke-width", sw);
        el.setAttribute("marker-end", "url(#jamb-arrow)");
        svg.appendChild(el);
        // ensure marker definition exists once
        if (!svg.querySelector("#jamb-arrow-marker")) {
          var defs = svg.querySelector("defs") || document.createElementNS(ns, "defs");
          if (!svg.querySelector("defs")) svg.insertBefore(defs, svg.firstChild);
          var mk = document.createElementNS(ns, "marker");
          mk.setAttribute("id", "jamb-arrow-marker"); mk.setAttribute("markerWidth", "8");
          mk.setAttribute("markerHeight", "6"); mk.setAttribute("refX", "7");
          mk.setAttribute("refY", "3"); mk.setAttribute("orient", "auto");
          var poly = document.createElementNS(ns, "polygon");
          poly.setAttribute("points", "0 0, 8 3, 0 6"); poly.setAttribute("fill", stroke);
          mk.appendChild(poly); defs.appendChild(mk);
        }
        return el;
      },

      /* draggablePoint(svg, cx, cy, onMove, opts) -> circle draggable via pointer events.
         onMove(x, y) called on drag; returns {el, setPosition, destroy}. */
      draggablePoint: function (svg, cx, cy, onMove, opts) {
        opts = opts || {};
        var ns = "http://www.w3.org/2000/svg";
        var r = opts.r != null ? opts.r : 6;
        var fill = opts.fill || "#f78166";
        var el = document.createElementNS(ns, "circle");
        el.setAttribute("cx", cx); el.setAttribute("cy", cy);
        el.setAttribute("r", r); el.setAttribute("fill", fill);
        el.setAttribute("stroke", "#0d1117"); el.setAttribute("stroke-width", "1.5");
        el.style.cursor = "grab";
        svg.appendChild(el);
        var dragging = false;
        function moveTo(px, py) {
          el.setAttribute("cx", px); el.setAttribute("cy", py);
          if (onMove) onMove(px, py);
        }
        el.onpointerdown = function (ev) {
          dragging = true;
          el.style.cursor = "grabbing";
          try { svg.setPointerCapture(ev.pointerId); } catch (e) {}
        };
        svg.onpointermove = function (ev) {
          if (!dragging) return;
          var rect = svg.getBoundingClientRect();
          var px = ev.clientX - rect.left;
          var py = ev.clientY - rect.top;
          moveTo(px, py);
        };
        svg.onpointerup = function () { dragging = false; el.style.cursor = "grab"; };
        svg.onpointercancel = function () { dragging = false; el.style.cursor = "grab"; };
        return {
          el: el,
          setPosition: function (x, y) { moveTo(x, y); },
          destroy: function () {
            dragging = false;
            if (el.parentNode) el.parentNode.removeChild(el);
          }
        };
      }
    }
  };

  function showFallback(el, msg) {
    el.innerHTML = "";
    var notice = document.createElement("div");
    notice.className = "widget-unavailable";
    notice.textContent = msg;
    notice.style.cssText =
      "border:1px dashed var(--red);background:rgba(248,81,73,0.07);" +
      "color:var(--red);padding:8px 11px;border-radius:4px;font-size:9pt;" +
      "max-width:100%;overflow-wrap:anywhere;";
    el.appendChild(notice);
  }

  document.addEventListener("DOMContentLoaded", function () {
    window.JAMB.widgets.mountAll();
  });
})();
