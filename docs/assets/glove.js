// Picking a signpost or a side menu link: the glove gives the game's thumbs-up once, fades out, and stays away until the mouse
// moves onto another link. A click usually opens a new page, so the new page carries on from the moment the old one closed.
if (matchMedia("(hover: hover)").matches) {
  const LINKS = ".md-tabs__link, .md-sidebar--primary a.md-nav__link";
  const SCRIPT = document.currentScript?.src || location.href;
  const TIME = 790;                                 // the animation and the fade, in milliseconds (extra.css)
  const page = document.documentElement;
  const host = (a) => a.closest(".md-tabs__item") || a;
  let picked, start, link;
  const clear = () => { picked?.classList.remove("picked"); page.classList.remove("glove-away"); picked = link = null; };
  const pick = (a, from) => {
    clear();
    start = performance.now() - from;
    picked = host(a);
    picked.style.setProperty("--from", `${-from}ms`);
    void picked.offsetWidth;                        // starts the animation again if the same link is picked twice
    picked.classList.add("picked");
    page.classList.add("glove-away");
  };
  document.addEventListener("click", (e) => {
    const a = e.target.closest?.(LINKS);
    if (!a || !a.href || e.defaultPrevented || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    pick(a, 0);
    link = a;
  });
  document.addEventListener("mousemove", (e) => {
    if (!picked || (!e.movementX && !e.movementY)) return;
    const a = e.target.closest?.(LINKS);
    if (a && host(a) !== picked && performance.now() - start >= TIME) clear();
  });
  addEventListener("pagehide", () => {
    if (!link) return;
    try { sessionStorage.setItem("glove", JSON.stringify({href: link.href, sign: link.matches(".md-tabs__link"), from: Math.round(performance.now() - start), at: Date.now()})); } catch {}
  });
  addEventListener("pageshow", (e) => { if (e.persisted) clear(); });
  let saved;
  try { saved = JSON.parse(sessionStorage.getItem("glove")); sessionStorage.removeItem("glove"); } catch {}
  if (saved && Date.now() - saved.at < 8000) {
    const a = [...document.querySelectorAll(LINKS)].find((x) => x.href.split("#")[0] === saved.href.split("#")[0] && x.matches(".md-tabs__link") === saved.sign);
    if (a) pick(a, Math.min(saved.from, TIME));
  }
  // Have the pictures ready before the first click.
  const ready = (e) => {
    if (!e.target.closest?.(LINKS)) return;
    new Image().src = new URL("img/misc/glove-ok.webp", SCRIPT);
    document.removeEventListener("mouseover", ready);
  };
  document.addEventListener("mouseover", ready);
}
