// Slide decks on product pages: previous/next buttons, arrow keys and a slide counter.
// Each deck is a .deck element holding a .deck-track (a horizontal scroll-snap row of .slide elements).
(function () {
  document.querySelectorAll(".deck").forEach(function (deck) {
    var track = deck.querySelector(".deck-track");
    var slides = track.querySelectorAll(".slide");
    var count = deck.querySelector(".deck-count");
    var prev = deck.querySelector(".deck-prev");
    var next = deck.querySelector(".deck-next");
    var current = 0;

    function show(i) {
      current = Math.max(0, Math.min(slides.length - 1, i));
      track.scrollTo({ left: slides[current].offsetLeft - track.offsetLeft, behavior: "smooth" });
    }
    function update() {
      var i = Math.round(track.scrollLeft / track.clientWidth);
      current = Math.max(0, Math.min(slides.length - 1, i));
      count.textContent = (current + 1) + " / " + slides.length;
      prev.disabled = current === 0;
      next.disabled = current === slides.length - 1;
    }
    prev.addEventListener("click", function () { show(current - 1); });
    next.addEventListener("click", function () { show(current + 1); });
    deck.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); show(current + 1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); show(current - 1); }
    });
    var t;
    track.addEventListener("scroll", function () { clearTimeout(t); t = setTimeout(update, 60); });
    window.addEventListener("resize", update);
    update();
  });
})();
