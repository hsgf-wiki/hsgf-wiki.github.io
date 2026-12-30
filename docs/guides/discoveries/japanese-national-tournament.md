# Japan's National Tournament Mode


<p>Minna no Golf 4 (Japan, v1.04 SCPS-15059 and v2.00; both match Redump). <b class="mark sure">Confirmed in code</b> unless marked. <b class="mark maybe">Untested</b> in play. Addresses are in the Japanese v1.04 files (MENU.BIN and GAME.BIN load at 0x485E00, SYSTEM.BIN at 0x18B500).</p>

## The "Empty" Menu Slot

<ul>
<li>Where the North American game has online play, the Japanese game has 全国大会 (National Tournament). Its help text says you enter a password issued on the Internet to join ("Aim to be #1 in Japan!").
</li>
<li>Players got entry passwords from Sony's site, mingol.net, then typed the game's RESULT password into it for the rankings. The site is gone, so the mode looks empty now. <a href="../../../history/national-tournaments/">National Tournaments</a> lists all 135 that Sony ran.
</li>
<li>The mode works offline: the password is checked on the disc, not on a server.
</li>
<li>On the disc: 132 tournament names (0x500A10 list), mostly seasonal (New Year Open, Valentine Ladies, Halloween Cup, Christmas Open...). Screens in MENU2\NTINFO.XB: tournament period, course, enter, interim results, "with prizes!!", "now open!", an "unofficial tournament" stamp, and every rule label.
</li>
<li>No original password was found online. The keyboard screen names Sony's site, mingol.net.
</li></ul>

## How a Password Works

<p class="art">In the code: check 0x4A7D70, decoder 0x4A7EC0, bit swap 0x4A9220</p>

<ul>
<li>16 hiragana. Each one's position in a scrambled 32-letter alphabet gives a number from 0 to 31.
</li>
<li>Letter 1 is a checksum of the other 15. Letter 2 picks which of 8 alphabet sets the rest use. It and one bit of letter 3 also pick one of 8 lists of 32 bit swaps.
</li>
<li>The alphabets (0x50E270) and swap lists (0x510270) are XORed with two item names from SYSTEM.BIN: インフィニティボール (Infinity Ball) and サイドスピンボール (Sidespin Ball).
</li>
<li>The game also rejects a few combinations (for example, a course number of 12 or more).
</li>
<li>EMULATOR TEST: the game's own decoder, run in ee_emu.py, accepted 40 of 40 random passwords made by mng4_passwords.py, with the right name and edition, and agreed on 20 of 20 one-letter changes.
</li></ul>

<p class="line">WHAT A PASSWORD SETS (MENU 0x4A39F0 copies it into the round settings at 0x465B90, the same layout as the North American settings at 0x51BC98)</p>
<table>
<tr><th>Setting</th><th>Values</th></tr>
<tr><td>Tournament name</td><td>0-127 of the 132 names</td></tr>
<tr><td>Edition (第N回)</td><td>1-512. 1-256 official; 257-512 show the "unofficial" stamp (0x4D5034)</td></tr>
<tr><td>Course</td><td>0-11, the 12 18-hole courses</td></tr>
<tr><td>Golfer limit</td><td>0-23 one golfer, 30 men only, 31 women only, 29 none</td></tr>
<tr><td>+2 strokes</td><td>rough, sand, trees: rule flags 0x1, 0x2, 0x4, the same as the Stage Trials</td></tr>
<tr><td>No backspin</td><td>rule flag 0x10, the same as the Stage Trials</td></tr>
<tr><td>Big Cup</td><td>cup size x2 (rule flag 0x80; 0x4A1450 picks 2.0 instead of 1.0)</td></tr>
<tr><td>Club / ball limit</td><td>none or one set (<b class="mark maybe">Likely</b> Standard, Beginners, Everybody's / Standard, Beginners)</td></tr>
<tr><td>Wind</td><td>seed 0-14 fixed, 15 random (GAME 0x4A1E64), plus a strong wind switch that raises each hole's default wind level by 2, up to 5</td></tr>
<tr><td>Weather</td><td>0-13 fixed rain pattern, 14 = light rain on every hole (the "100% rain" option), 15 random. The season gives a rain chance and hole count (0x5BA330)</td></tr>
<tr><td>Pins</td><td><b class="mark maybe">Likely</b>: seed 0-14 fixed, 15 random; picks 1 of 5 positions per hole (0x4A2428)</td></tr>
<tr><td>Tees</td><td><b class="mark maybe">Likely</b> regular or back (lands on the North American tee setting's place)</td></tr>
<tr><td>Season</td><td><b class="mark maybe">Likely</b> 0-3</td></tr>
<tr><td>Advanced Mode</td><td><b class="mark maybe">Likely</b> (rule flag 0x8; turns off three display settings)</td></tr>
<tr><td>Mirrored course</td><td><b class="mark maybe">Likely</b> (a flag checked in about 56 places; 0x58D0F4 flips a sign)</td></tr>
<tr><td>New Peoria handicap</td><td><b class="mark maybe">Likely</b>: on/off, plus 1 of 8 sets of 12 "hidden" holes per course (0x276690)</td></tr>
<tr><td>Tournament ID</td><td><b class="mark maybe">Likely</b>: 8 bits copied into the result password (0x4A89A0)</td></tr>
</table>
<ul>
<li>The fixed wind, weather and pin seeds are why every player in a tournament got the same conditions.
</li>
<li>One more 5-bit value is decoded but never used (<b class="mark maybe">Likely</b> filler).
</li>
<li>Example (made, not from the original site): よむひあせらたりはやきかはらゆあ = 第3回 お正月オープン<br>
(3rd New Year Open), every rule off. Accepted by the emulated check. <b class="mark sure">Tested</b> in the game (2026-12-16).
</li>
<li>Second example: はむひらいらくりはやゆきつらしあ = 第3回 お正月オープン with rules on (Big Cup, sand<br>
and rough +2 strokes, <b class="mark maybe">Likely</b> Advanced Mode, club limit 3). <b class="mark sure">Tested</b> in the game (2026-12-16).
</li>
<li>"<a href="../../../tables/mng4-national-tournament-passwords/">mng4 national tournament passwords.csv</a>" has one made password for each of the 128 names in the table at MENU.BIN 0x500990: 1st edition, every rule off, no golfer limit, and the 12 courses in turn. Each one passed the decoder's check; none of these has been tried in the game (<b class="mark maybe">Untested</b>).
</li></ul>

<p>Normal rounds pick new random weather, pin and wind seeds each time (SYSTEM 0x231B68), apart from one condition that wasn't traced. So a fixed seed doesn't explain rain always landing on the same holes.</p>
