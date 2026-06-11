/* DAAC Festify — site interactions */
(function () {
  "use strict";

  // mobile nav
  var toggle = document.querySelector(".nav-toggle");
  var links = document.querySelector(".nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      var open = links.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // scroll reveal
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var revealEls = document.querySelectorAll(".reveal");
  if (!reduced && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  }

  // stat count-up (numbers carry data-to; suffix kept in markup)
  var stats = document.querySelectorAll("[data-to]");
  if (stats.length && !reduced && "IntersectionObserver" in window) {
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        so.unobserve(e.target);
        var el = e.target, to = parseInt(el.getAttribute("data-to"), 10), t0 = null;
        function step(ts) {
          if (!t0) t0 = ts;
          var p = Math.min((ts - t0) / 1100, 1);
          el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))).toString();
          if (p < 1) requestAnimationFrame(step);
        }
        requestAnimationFrame(step);
      });
    }, { threshold: 0.4 });
    stats.forEach(function (el) { so.observe(el); });
  }

  // contact form: honeypot + graceful local fallback
  var form = document.getElementById("contact-form");
  if (form) {
    form.addEventListener("submit", function (ev) {
      var hp = form.querySelector('[name="company-website"]');
      if (hp && hp.value) { ev.preventDefault(); return; }
      if (location.protocol === "file:" || !form.hasAttribute("data-netlify-live")) {
        ev.preventDefault();
        var n = encodeURIComponent(form.querySelector('[name="name"]').value || "");
        var i = encodeURIComponent(form.querySelector('[name="interest"]').value || "General");
        var m = encodeURIComponent(form.querySelector('[name="message"]').value || "");
        location.href = "mailto:admin@daacfestify.ca?subject=" + i + "%20inquiry%20from%20" + n + "&body=" + m;
      }
    });
  }

  // year
  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear().toString();
})();
