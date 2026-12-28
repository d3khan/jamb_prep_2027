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
        console.warn("JAMB.widgets: no factory registered for '" + name + "'");
        showFallback(el, "diagram unavailable: widget '" + name + "' not registered");
        return;
      }
      try {
        var teardown = factory(el);
        el._jambTeardown = typeof teardown === "function" ? teardown : null;
        el._jambOk = true;
      } catch (err) {
        console.warn("JAMB.widgets: widget '" + name + "' threw:", err);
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
