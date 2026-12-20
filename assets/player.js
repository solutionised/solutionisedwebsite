// Pop-up video player for the aylanex module grid (owner, 20 Dec).
// Buttons with class "vbtn" and data-src / data-title / data-poster open it.
// Minimise docks it in the corner (the page stays usable), maximise fills the screen,
// close (or Esc) stops it, and it closes by itself when the video finishes.
(function () {
  var box, video, titleEl, maxBtn, minBtn, opener, state = "normal";

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text) e.textContent = text;
    return e;
  }

  function build() {
    box = el("div", "vplayer");
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-modal", "true");
    box.hidden = true;
    var shade = el("div", "vp-shade");
    shade.addEventListener("click", close);
    var win = el("div", "vp-window");
    var bar = el("div", "vp-bar");
    titleEl = el("p", "vp-title");
    var tools = el("div", "vp-tools");
    minBtn = el("button", "vp-btn", "\u2013");
    minBtn.type = "button";
    minBtn.setAttribute("aria-label", "Minimise");
    maxBtn = el("button", "vp-btn", "\u25A2");
    maxBtn.type = "button";
    maxBtn.setAttribute("aria-label", "Maximise");
    var closeBtn = el("button", "vp-btn", "\u2715");
    closeBtn.type = "button";
    closeBtn.setAttribute("aria-label", "Close video");
    minBtn.addEventListener("click", function () { setState(state === "min" ? "normal" : "min"); });
    maxBtn.addEventListener("click", function () { setState(state === "max" ? "normal" : "max"); });
    closeBtn.addEventListener("click", close);
    tools.append(minBtn, maxBtn, closeBtn);
    bar.append(titleEl, tools);
    video = el("video", "vp-video");
    video.controls = true;
    video.playsInline = true;
    video.addEventListener("ended", close);
    win.append(bar, video);
    box.append(shade, win);
    document.body.appendChild(box);
    document.addEventListener("keydown", function (e) {
      if (!box.hidden && e.key === "Escape") close();
    });
  }

  function setState(s) {
    state = s;
    box.className = "vplayer is-" + s;
    box.setAttribute("aria-modal", s === "min" ? "false" : "true");
    minBtn.textContent = s === "min" ? "\u25B4" : "\u2013";
    minBtn.setAttribute("aria-label", s === "min" ? "Restore" : "Minimise");
    maxBtn.textContent = s === "max" ? "\u2750" : "\u25A2";
    maxBtn.setAttribute("aria-label", s === "max" ? "Restore" : "Maximise");
    document.documentElement.classList.toggle("vp-lock", s !== "min");
  }

  function open(btn) {
    if (!box) build();
    opener = btn;
    titleEl.textContent = btn.getAttribute("data-title") || "Video";
    box.setAttribute("aria-label", titleEl.textContent);
    video.poster = btn.getAttribute("data-poster") || "";
    video.src = btn.getAttribute("data-src");
    box.hidden = false;
    setState("normal");
    var p = video.play();
    if (p && p.catch) p.catch(function () {});
    maxBtn.focus();
  }

  function close() {
    if (!box || box.hidden) return;
    video.pause();
    video.removeAttribute("src");
    video.load();
    box.hidden = true;
    document.documentElement.classList.remove("vp-lock");
    if (opener) opener.focus();
  }

  document.addEventListener("click", function (e) {
    var btn = e.target.closest ? e.target.closest(".vbtn") : null;
    if (btn) { e.preventDefault(); open(btn); }
  });
})();
