# How to Install Mods

<p class="source-title">MODS FOR HOT SHOTS GOLF FORE! (North American version, SCUS-97401)</p>

<p>These are patch files, not games. A patch only holds the changes, so you need your own copy of the game as an ISO (a disc image of the North American release). The patch turns a copy of it into the modded game. No game files are included here.</p>

<p>Each patch is a separate mod. You can't stack them: apply each one to a fresh copy of the original ISO, and pick one modded ISO to play.</p>

<p>The Minna no Golf 4 English patch is for a different disc, the Japanese v2.00 version. Its folder has its own README.txt with the right checksums, so use that one instead of this page.</p>

## The Mods

<p class="line">Sly Cooper mod (replaces Hubert).xdelta</p>
<p class="line" style="margin-left:1em">Sly Cooper from Sly 3: Honor Among Thieves takes Hubert's place, in every one of Hubert's outfits.</p>
<ul>
<li>Sly's own model and textures, a little shorter than his Sly 3 size so his head is level with Hubert's.
</li>
<li>A Ratchet-style tail that follows his movement.
</li>
<li>Sly's cane in place of all of Hubert's clubs (every club set).
</li>
<li>His voice lines are taken from Sly 3 and picked to fit each moment (good shot, bad shot, results...).
</li>
<li>His name, portraits and in-round icon say Sly.
</li>
<li>Sly uses Hubert's animations and stats.
</li></ul>
<p class="line" style="margin-left:1em">Known limits: the custom victory pose is off for now, and the putter hasn't been checked closely.</p>

<p class="line">Jak and Ratchet costumes.xdelta - VERY BROKEN, WORK IN PROGRESS</p>
<p class="line" style="margin-left:1em">New outfits in the outfit grid:</p>
<ul>
<li>Jak, outfits 2-7: Freedom Fighter (Jak 3), Jak (The Precursor Legacy), Klaww, Torn, Elite Guard, Krimzon Guard.
</li>
<li>Ratchet, outfit 2: Tuxedo.
</li></ul>
<p class="line" style="margin-left:1em">Known limit: close-up shots still show Jak's normal face.</p>

## How to Apply a Patch

<p>Windows, easiest: use "xdelta UI" or "Delta Patcher" (both free).</p>
<ol>
<li value="1">Patch / source file: the .xdelta file.
</li>
<li value="2">Original file: your Hot Shots Golf Fore! ISO.
</li>
<li value="3">Output: a new file name, for example "Hot Shots Golf Fore! (Sly).iso".
</li>
<li value="4">Click Patch, and wait a minute or two (the ISO is about 2.9 GB).
</li></ol>

<p class="line">Command line (xdelta3, any system):</p>
<p class="line" style="margin-left:1em">xdelta3 -d -s "Hot Shots Golf Fore! (USA).iso" "Sly Cooper mod (replaces Hubert).xdelta" "Hot Shots Golf Fore! (Sly).iso"</p>

<p class="line">If the patcher says the source doesn't match, your ISO is a different dump or version. The patches were made from an ISO with this MD5 checksum:</p>
<table>
<tr><td>original ISO</td><td>6bd9d9f101cc224dfa4684b3d7b0ccca</td></tr>
<tr><td>after the Sly patch</td><td>dd27a2ccfcb4b926971987eef9da0ff8</td></tr>
<tr><td>after the costume patch</td><td>e5dd25a8205ff855ea02f1f66e491fd7</td></tr>
</table>

## Playing

<ul>
<li>Tested in PCSX2. Not tested on a real PS2.
</li>
<li>Boot the patched ISO normally. Don't load save states made with the unmodded game; a save state keeps the old game's file list and can hang on "Now Loading".
</li>
<li>Use a spare memory card, or back up your save first. Moving saves between the modded and the original game hasn't been checked.
</li></ul>
