# Minna no Golf 4 English Patch

<table>
<tr><td>MINNA NO GOLF 4 (v2.00) - ENGLISH PATCH</td><td>beta, archive 1.6</td></tr>
</table>

<p>Turns your own copy of the Japanese game into an English one. The voices stay in Japanese. You need your own disc image: no game is included.</p>

<p class="source-title">WHICH DISC</p>

<p>Only Minna no Golf 4 v2.00 (SCPS-15059) works. v1.04 does not.</p>

<p class="line" style="margin-left:1em">Original disc image</p>
<table>
<tr><td>Size</td><td>3,070,394,368 bytes</td></tr>
<tr><td>CRC32</td><td>D7EC82F9</td></tr>
<tr><td>MD5</td><td>ba2ef5557bd2686585972f8461754804</td></tr>
<tr><td>SHA-1</td><td>f914d47f7e1c039cc28ecbf09aca2da956aa62bd</td></tr>
</table>

<p class="line" style="margin-left:1em">After patching</p>
<table>
<tr><td>Size</td><td>3,090,153,472 bytes</td></tr>
<tr><td>CRC32</td><td>7CDE92DB</td></tr>
<tr><td>MD5</td><td>44cc463e17dff84a4024266f45a7d097</td></tr>
<tr><td>SHA-1</td><td>1d0754b9ef9ffc7631a8ebd13b7fa82537402f4b</td></tr>
</table>

## How to Patch

<p>With a program (Windows): open Delta Patcher or xdelta UI, choose your Japanese .iso as the original file and MnG4-English.xdelta as the patch, then apply it. Keep a copy of the original: some programs overwrite it.</p>

<p class="line">With the command line:</p>
<p class="line" style="margin-left:1em">xdelta3 -d -s "Minna no Golf 4 (Japan) (v2.00).iso" MnG4-English.xdelta "Minna no Golf 4 (English).iso"</p>

<p>If the program reports a checksum error, your disc image is not the one above.</p>

## Good to Know

<ul>
<li>O confirms and X goes back, as in the Japanese game.
</li>
<li>Use memory card saves. Save states made with the Japanese disc will not work properly with the English one.
</li>
<li>The original game can freeze while loading hole 1 in PCSX2 with the gallery on. This patch includes a fix, so you do not need a cheat for it.
</li>
<li>In a round, "1打目" (stroke), "残り" (distance left) and the wind panel are kept as they were on purpose.
</li></ul>

## Not Fully Tested

<p>Please report anything odd, with a screenshot if you can.</p>
<ul>
<li>Tested in PCSX2 only, not on a real PlayStation 2.
</li>
<li>Nobody has played a full 18-hole round on this exact build yet.
</li>
<li>Translated but not yet seen in the game: online menus, and the tournament password panel after a round.
</li>
<li>PCSX2 save states made on another version of the disc can stop on a black screen. Start the game fresh and load from the memory card instead.
</li></ul>
