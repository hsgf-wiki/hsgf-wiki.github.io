// Open gallery pictures large on the page, with their source. Without this, the links just open the picture.
document$.subscribe(() => {
  document.querySelector("dialog.viewer")?.remove();
  const frames = [...document.querySelectorAll(".gallery .frame")];
  if (!frames.length || !window.HTMLDialogElement) return;
  const box = document.createElement("dialog");
  box.className = "viewer md-typeset";
  box.setAttribute("aria-label", "Picture viewer");
  box.innerHTML = '<img alt=""><div class="bar"><button type="button" aria-label="Previous picture">‹</button><p aria-live="polite"></p>' +
    '<button type="button" aria-label="Next picture">›</button><button type="button" aria-label="Close">×</button></div>';
  document.body.append(box);
  const picture = box.querySelector("img"), text = box.querySelector("p"), [back, next, close] = box.querySelectorAll("button");
  let now = 0;
  const show = (i) => {
    now = (i + frames.length) % frames.length;
    const small = frames[now].querySelector("img");
    picture.src = frames[now].href;
    picture.alt = small.alt;
    text.innerHTML = frames[now].parentNode.querySelector("figcaption").innerHTML;
  };
  frames.forEach((frame, i) => frame.addEventListener("click", (e) => {
    if (e.ctrlKey || e.metaKey || e.shiftKey) return;
    e.preventDefault();
    e.stopPropagation();
    show(i);
    box.showModal();
  }));
  back.addEventListener("click", () => show(now - 1));
  next.addEventListener("click", () => show(now + 1));
  close.addEventListener("click", () => box.close());
  box.addEventListener("click", (e) => { if (e.target === box) box.close(); });
  box.addEventListener("close", () => { picture.removeAttribute("src"); frames[now].focus(); });
  box.addEventListener("keydown", (e) => {
    const step = { ArrowLeft: -1, ArrowRight: 1 }[e.key];
    if (step) { e.preventDefault(); e.stopPropagation(); show(now + step); }
  });
});
