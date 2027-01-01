// Play a voice line when it's clicked, and stop it when it's clicked again. Nothing loads before that.
(() => {
  let sound, button;
  const stop = () => {
    sound?.pause();
    button?.classList.remove("on");
    sound = button = null;
  };
  document.addEventListener("click", event => {
    const next = event.target.closest("button.say");
    if (!next) return;
    const same = next === button;
    stop();
    if (same) return;
    const mine = sound = new Audio(new URL(`../../assets/voice/${next.dataset.clip}.mp3`, location.href));
    button = next;
    next.classList.add("on");
    const end = () => { if (sound === mine) stop(); };
    mine.addEventListener("ended", end);
    mine.addEventListener("error", end);
    mine.play().catch(end);
  });
})();
