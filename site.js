// asktimothy.org: the mobile menu, the header's shadow once the page scrolls, and a gentle
// reveal as each block comes into view. No library. Everything still reads with JavaScript off.
(function () {
  var header = document.querySelector("header.site");
  var toggle = header && header.querySelector(".menu-toggle");
  var nav = header && header.querySelector(".nav-links");

  function setOpen(open) {
    header.classList.toggle("open", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    toggle.querySelector(".sr").textContent = open ? "Close menu" : "Menu";
  }
  if (toggle && nav) {
    toggle.addEventListener("click", function () { setOpen(!header.classList.contains("open")); });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setOpen(false); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && header.classList.contains("open")) { setOpen(false); toggle.focus(); }
    });
    document.addEventListener("click", function (e) {
      if (header.classList.contains("open") && !header.contains(e.target)) setOpen(false);
    });
  }

  if (header) {
    var onScroll = function () { header.classList.toggle("scrolled", window.scrollY > 8); };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  // the film: a clean poster with one play button; the browser's own controls arrive once it plays
  document.querySelectorAll(".film").forEach(function (film) {
    var video = film.querySelector("video");
    var play = film.querySelector(".play");
    if (!video || !play) return;
    video.removeAttribute("controls");
    play.hidden = false;
    play.addEventListener("click", function () {
      video.setAttribute("controls", "");
      play.remove();
      var started = video.play();
      if (started && started.catch) started.catch(function () {});
      video.focus();
    });
  });

  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (still || !("IntersectionObserver" in window)) return;
  var blocks = document.querySelectorAll(
    "section.plain .head, .split > *, .steps > *, .two > *, .cards > *, .tiles > *, " +
    ".stack > *, .film, .panel, .faq, .promises, .train, .bar, .note, .cta-row"
  );
  var seen = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;
      var el = entry.target;
      el.classList.add("in");
      seen.unobserve(el);
      // once it has arrived, drop the stagger so hover effects answer at once
      setTimeout(function () { el.style.transitionDelay = ""; el.classList.remove("reveal", "in"); }, 1200);
    });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
  blocks.forEach(function (el) {
    if (el.closest(".panel") && el !== el.closest(".panel")) return; // the panel moves as one piece
    var siblings = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
    el.style.transitionDelay = Math.min(siblings, 4) * 70 + "ms";
    el.classList.add("reveal");
    seen.observe(el);
  });
})();
