# Special Rewards, Mochi and Capsules


<p class="in-short"><strong>In short:</strong> 25 rewards each have their own rule. You own them straight away.</p>
<p class="line"><b class="mark sure">Confirmed in code</b>, except where marked. All of these rules were <b class="mark sure">Tested in play</b> (2026-12-02). Mochi and Menu Character Phoebe were also confirmed in recorded tests.</p>
<p>After a game, 0x67CE40 checks them using a list at 0x6BBD90.</p>

<table>
<tr><td>Capsule 01</td><td>Blue Lagoon, 7 under or better</td></tr>
<tr><td>Capsule 02</td><td>Western Valley, 10 under or better</td></tr>
<tr><td>Capsule 03</td><td>Wild Green, 5 under or better, + back tees</td></tr>
<tr><td>Capsule 04</td><td>Blue Lagoon, 7 under or better, + back tees</td></tr>
<tr><td>Capsule 05</td><td>Silk Road, 7 under or better</td></tr>
<tr><td>Capsule 06</td><td>Wild Green, 5 under or better</td></tr>
<tr><td>Capsule 07</td><td>Silk Road, 10 under or better, + back tees</td></tr>
<tr><td>Capsule 08</td><td>United Forest, 7 under or better</td></tr>
<tr><td>Capsule 09</td><td>Aloha Beach, 12 under or better</td></tr>
<tr><td>Capsule 10</td><td>Day Dream, 5 under or better, + back tees</td></tr>
<tr><td>Capsule 11</td><td>Day Dream, 5 under or better</td></tr>
</table>

<table>
<tr><td>Extra Pose Cam</td><td>a hole-in-one</td></tr>
<tr><td>Extra Swing Cam</td><td>a hole at 3 under par or better (an albatross)</td></tr>
<tr><td>Menu Character Phoebe</td><td>any course, 5 under or better</td></tr>
<tr><td>Menu Character Brad</td><td>a VS win, with Brad beaten (Normal)</td></tr>
<tr><td>Menu Character Renee</td><td>a VS win, with Renee beaten (Normal)</td></tr>
<tr><td>HSG Rules</td><td>a VS win, with 3 golfers beaten (Normal)*</td></tr>
<tr><td>Hecklets</td><td>a VS win, with 5 golfers beaten (Normal)*</td></tr>
<tr><td>HSG CD/Voice</td><td>a VS win, with every golfer beaten (Normal)*</td></tr>
<tr><td>Phoebe's costume</td><td>a VS win, with 3 golfers beaten (Hard)*</td></tr>
<tr><td>Voice Changer</td><td>a VS win, with 5 golfers beaten (Hard)*</td></tr>
</table>
<ul>
<li>Phoebe, Mike, Mel and Tiffany don't count towards these.
</li></ul>

<table>
<tr><td>Kawana Hotel G.C.</td><td>10 rounds that count, on any course (<b class="mark sure">Tested in play</b>). Training and multiplayer don't count.</td></tr>
<tr><td>Mini-golf 2</td><td>score 120 or more in one mini-golf round. On Mini-golf 1, the rating cutoffs are 200, 161, 120, 81 and 41, so 120 is the third-highest. Mini-golf 2 uses 250, 201, 151, 101 and 51 (SYSTEM.BIN 0x32B190). The game mode number is 7.</td></tr>
<tr><td>Mochi</td><td>2 chip-ins for birdie or better in one round (see below)</td></tr>
<tr><td>Replay Cam C</td><td>chip in for par or better this round (not VS or mini-golf), with a saved chip-in (par or better) on at least 4 other courses. They can be from different rounds. Any hole-out without the putter should count. Which modes save the chip-ins from other courses wasn't fully traced.</td></tr>
</table>

## Kawana in the Code

<ul>
<li>If you don't own Kawana, a games counter (0x51BEA4) needs to be at least 9 when the round's rewards are checked (GAME.BIN 0x67CF38-0x67CF74).
</li>
<li><b class="mark maybe">Likely</b> each round is only added afterwards, back at the menu, so the 10th round is the first one checked at 9. The only +1 found is in the menu code (OFFMN.BIN 0x5827F0-0x58284C). What calls it wasn't traced.
</li>
<li>Game types 0, 1, 2 and 4-7 add 1 (OFFMN.BIN 0x5BEF70): Tournament, Stage Trial, VS, the par 3 game (Samurai), mini-golf (types 5 and 6) and type 7 (<b class="mark open">Open</b>). Game types and game modes are numbered separately, so type 7 isn't mode 7, which is mini-golf. The names come from the menu order and help text.
</li>
<li>In a save checked before and after one VS win, the counter went from 4 to 5.
</li>
<li><b class="mark maybe">Likely</b> it's the "Total number of Tournament/VS/Mini-golf games played" record. It fits, but wasn't traced.
</li></ul>

## Mochi

<p>MOCHI (not in mode 4 or 7) needs at least 2 holes under par that also have the flag at +36 set. Going by Stage Trial 9 (<a href="../../../guides/discoveries/shop-and-stage-trials/">Shop, Stage Trials and Course Awards</a>), the flag marks a chip-in.</p>
<ul>
<li><b class="mark sure">Confirmed in play</b> (2026-11-29): one chip-in birdie didn't unlock Mochi, but two did.
</li>
<li>A player who has seen this reward thinks it's called a chip-in award. They say the game never says how many you need.
</li></ul>

## What the Rules Mean

<ul>
<li>These are <b class="mark maybe">Likely</b>, not confirmed: "score" is your total against par, mode 4 is VS Mode, "a VS win" means the result value is 0, "beaten" means the golfer's VS record is 2, and the course number in memory starts at 1. There are two sets of VS records; which is Normal and which is Hard is also <b class="mark maybe">Likely</b>.
</li>
<li>The capsules, Menu Character Phoebe, Extra Pose Cam and Extra Swing Cam can't be earned in mode 4 or 7.
</li>
<li>"+ back tees" is confirmed: the setting at 0x51BCD3 must be on, and the game's debug page shows it as TEE: FRONT or BACK (0x593FA4).
</li>
<li>Unused rule: the code has a rule for Daxter, but Daxter isn't in the list, so this check never reaches it. Daxter is a stage 8 prize instead.
</li></ul>
