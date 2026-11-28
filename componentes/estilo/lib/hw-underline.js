      (function () {
        window.__timelines = window.__timelines || {};

        /* ---- hw-boil helpers (shared family runtime — copy once per host) ---- */
        window.hwOnUpdate = function (tl, fn) {
          if (!tl.__hwRenders) {
            tl.__hwRenders = [];
            tl.eventCallback("onUpdate", function () {
              for (var i = 0; i < tl.__hwRenders.length; i++) tl.__hwRenders[i]();
            });
          }
          tl.__hwRenders.push(fn);
          fn();
        };
        window.hwHash = function (n, seed) {
          var x = Math.sin(n * 127.1 + (seed || 1) * 311.7) * 43758.5453;
          return (x - Math.floor(x)) * 2 - 1;
        };
        window.hwBoil = function (tl, target, opts) {
          opts = opts || {};
          var amp = opts.amp !== undefined ? opts.amp : 1.6;
          var rot = opts.rot !== undefined ? opts.rot : 0.5;
          var fps = opts.fps || 30;
          var drop = opts.frameDrop || 3;
          var seed = opts.seed || 1;
          var els = gsap.utils.toArray(target);
          window.hwOnUpdate(tl, function () {
            var step = Math.floor((tl.time() * fps) / drop);
            for (var i = 0; i < els.length; i++) {
              gsap.set(els[i], {
                x: window.hwHash(step * 3 + i * 97, seed) * amp,
                y: window.hwHash(step * 3 + 1 + i * 97, seed) * amp,
                rotation: (opts.baseRot || 0) + window.hwHash(step * 3 + 2 + i * 97, seed) * rot,
              });
            }
          });
        };

        // ---- hw-mark helpers (copy these too) ----
        // style: "underline" (squiggle) | "strike" (double pass) | "bracket"
        window.hwMarkPath = function (w, h, style, seed) {
          seed = seed || 1;
          function wob(n, range) {
            return window.hwHash(n, seed) * (range === undefined ? 5 : range);
          }
          var mid = h / 2;
          if (style === "bracket") {
            return (
              "M " +
              (w * 0.9 + wob(1, 3)) +
              " " +
              (2 + wob(2, 3)) +
              " Q " +
              wob(3, 4) +
              " " +
              (2 + wob(4)) +
              " " +
              (4 + wob(5, 3)) +
              " " +
              (h * 0.5 + wob(6)) +
              " Q " +
              wob(7, 4) +
              " " +
              (h - 2 + wob(8)) +
              " " +
              (w * 0.9 + wob(9, 3)) +
              " " +
              (h - 2 + wob(10, 3))
            );
          }
          if (style === "strike") {
            return (
              "M " +
              (2 + wob(1, 3)) +
              " " +
              (mid + wob(2)) +
              " L " +
              (w - 4 + wob(3, 3)) +
              " " +
              (mid - 3 + wob(4)) +
              " M " +
              (w - 10 + wob(5, 4)) +
              " " +
              (mid + 7 + wob(6)) +
              " L " +
              (8 + wob(7, 4)) +
              " " +
              (mid + 3 + wob(8))
            );
          }
          /* underline squiggle */
          var segs = Math.max(5, Math.round(w / 95));
          var d = "M 2 " + (mid + wob(0, 4));
          for (var i = 1; i <= segs; i++) {
            var x = (w / segs) * i;
            d +=
              " Q " +
              (x - w / segs / 2 + wob(i * 4 + 1, 9)) +
              " " +
              (mid + (i % 2 ? -1 : 1) * (9 + wob(i * 4 + 2, 4))) +
              " " +
              x.toFixed(1) +
              " " +
              (mid + wob(i * 4 + 3, 4));
          }
          return d;
        };
        window.hwMarkOn = function (tl, target, at, dur) {
          var p = document.querySelector(target + " path");
          var len = p.getTotalLength();
          gsap.set(p, { strokeDasharray: len, strokeDashoffset: len });
          tl.to(
            p,
            { strokeDashoffset: 0, duration: dur === undefined ? 0.55 : dur, ease: "power2.inOut" },
            at,
          );
        };
        window.hwMarkOff = function (tl, target, at) {
          tl.to(target, { opacity: 0, duration: 0.3, ease: "power2.in" }, at);
        };

})();
