// The homepage gets one of the game's 15 photo wallpapers behind it, never the same one twice in a row.
{
  let last = 0;
  try { last = +localStorage.getItem("scenery") || 0; } catch {}
  let wall = 1 + Math.floor(Math.random() * (last ? 14 : 15));
  if (last && wall >= last) wall++;
  try { localStorage.setItem("scenery", wall); } catch {}
  document.querySelector(".scenery").style.backgroundImage = `url(assets/img/walls/${String(wall).padStart(2, "0")}.webp)`;
}
