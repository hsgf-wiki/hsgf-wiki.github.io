# AI Shots, the Grid, Wind and Impact


<p class="in-short"><strong>In short:</strong> The AI runs the game's shot simulation several times, then plays a shot that went in if it finds one. The aiming grid's lines are half a step, then one and a half steps, from the ball-to-pin line. That fits the 1 to 3 pattern in a player's wind estimate (0.5 m and 1.5 m). Full shots run through the game's own code give about 0.52 m and 1.57 m for one super backspin shot, from wind alone. Slope is separate.</p>

## The AI's Shot Search

<p><b class="mark sure">Confirmed in code</b> (GAME.BIN 0x5882E0), except where marked</p>
<ul>
<li>CPU players (0x56205C) and the developer menu's AI line (section <a href="../../../guides/discoveries/developer-menu/">7</a>) both use this search.
</li>
<li>For each try, it resets the ball, saves the shot's random state ([0x6CDCD0] + 500) and runs the same simulation as a real shot (0x5834A0). Then it restores the random state (0x588C88 to 0x588CD4). So every try starts with the same random state, which the lie % roll and control spread use.
</li>
<li>Most of the AI's own choices use a separate random function (0x121BC0), so they don't change that state.
</li>
<li>If a try is marked as holed (0x552DC0), the search stops and keeps that shot. Otherwise, it changes the aim and power based on where the ball finished, then tries again. It can also change the spin. It remembers the best miss, and normally uses it if no try goes in.
</li>
<li>It tries up to 3 times, or 10 for the AI line without R1. At the last try, it adds another if less than 0.9 seconds have passed, and this can repeat. <b class="mark maybe">Likely</b> a faster simulation gets more tries. Some shots stop sooner: for example, if the aim can't be changed, or if the target isn't the pin and the ball finishes close enough to it.
</li>
<li>The AI line without R1 skips the next step, which can add timing errors and change the aim and power (0x5896E4 jumps to 0x58A7B4). With R1, or for CPU players, that step can run. It depends on the score, the target and other checks, so it doesn't always change the shot. Section <a href="../../../guides/discoveries/ai-score-plan/">12</a> has the details.
</li>
<li>The AI's power isn't rounded to the meter's steps. The game copies its exact value into the real shot (0x2F8354-0x2F8370). For a player, a 56-step meter moves in steps of about 1.8%. With a 135-yard club, that's about 2.4 yards per step. The AI's aim is also stored as an exact angle.
</li>
<li>Before its tries, each search has a 10% chance of adding both music-note flags (0x180), or 80% for golfer 5, Brad. This is the starting chance, not how often they're kept. They're removed if the shot has a timing error (0x58A898-0x58A8D0). Flag 0x80 gives the best lie % and cuts the control spread to a quarter (see <a href="../../../guides/shot-system/">shot system.txt</a>).
</li>
<li><b class="mark maybe">Likely</b> the main reason for the perfect shots: if the real shot starts with the same random state and inputs, it should give the same result. Before a hole (game state 0), the state changes every frame (0x560054-0x560074). While setting up a shot (game state 1), no change on every frame was found, but some ground checks there can change it (0x561A28). Not every step between the AI's search and its shot was traced. The impact flags can also differ: the search uses 8 for an exact hit, while a normal exact hit shows 9. It may also miss because no try went in. EMULATOR tests support this: with perfect-impact flags (9), all 24 shots went in with the search's random state, but only 5 did with another (section <a href="../../../guides/discoveries/ai-score-plan/">12</a>).
</li></ul>

## Can Players Do the Same?

<ul>
<li><b class="mark maybe">Likely</b> not in normal play. The random state isn't shown, and players can't set power as exactly. A code that shows the result of a test shot might be possible, but none has been made.
</li>
<li><b class="mark maybe">Likely</b> with PCSX2 save states (<b class="mark maybe">Untested</b>): save while setting up a shot, try it, then load the save. The same random state, aim, power, timing, spin and button pressure should give the same result. Changing only one thing at a time should show what it does. Even one frame can change the meter result.
</li>
<li>For normal play, these reduce the random part of a shot:
<ul>
<li>Get a double note or G clef (flag 0x80): an average swing-button pressure of 45-55% over the five readings. A single note isn't enough (see "Impact icons" below). It always gives the best lie %, and the spread is x 0.25, compared with x 0.5 for an exact impact and x 1 for the inner zone. It doesn't guarantee that the ball goes in.
</li>
<li>Use a golfer, clubs and ball with a lower control total, get full loyalty, and hit an exact impact.
</li>
<li>Use a normal shot instead of a power shot. Super backspin makes the spread x 1.3 but can stop the ball or pull it back.
</li></ul>
</li></ul>
<p class="line" style="margin-left:1em">Example: a 118-yard 9I with super backspin, a control total of 0.5, power 50/56, a fairway lie and no other bonuses can miss sideways by up to about:</p>
<table>
<tr><td>inner zone 0.66 m</td><td>exact impact 0.33 m</td><td>music note (0x80) 0.16 m</td></tr>
</table>
<p class="line" style="margin-left:1em">The cup's radius is 0.07 m. These numbers only cover the random spread, before bounce, roll and slope.</p>

## The Aiming Grid

<p><b class="mark sure">Confirmed in code</b> (GAME.BIN 0x56C430-0x56DCE0), except where marked. In play, a screenshot shows the pin halfway between two lines (30+ yards). The distances in metres haven't been measured.</p>
<ul>
<li>When not using the green grids, and the pin is within 150 yards, the grid near the pin is used. Farther away, owning item 43 (<b class="mark maybe">Likely</b> the Landing Grid) uses a grid around the landing spot. Stage Trials can turn both off (bit 0x8 at 0x51BCB4).
</li>
<li>From 30 yards or more, the pin grid follows the line from the BALL to the PIN. It doesn't turn with your aim (0x56CAB0-0x56CB14). Distances are measured flat along the ground.
</li>
<li>No line points straight from the ball at the pin. That direction is halfway between two lines (0x56D47C-0x56D4E4):
</li></ul>
<table>
<tr><th>Pin distance</th><th>Space between lines</th><th>1st line each side</th><th>2nd line each side</th></tr>
<tr><td>30 yards or more</td><td>3.048 m (10 ft)</td><td>1.524 m (5 ft)</td><td>4.572 m (15 ft)</td></tr>
<tr><td>15 to 30 yards</td><td>2.1336 m (7 ft)</td><td>1.067 m</td><td>3.200 m</td></tr>
<tr><td>under 15 yards</td><td>1.2192 m (4 ft)</td><td>0.610 m</td><td>1.829 m</td></tr>
<tr><td>Landing Grid</td><td>2.7432 m (9 ft, 3 yds)</td><td>1.372 m</td><td>4.115 m</td></tr>
</table>
<p class="line" style="margin-left:1em">The last three grids turn with your aim. Their distances are measured from the aim direction, so they can't be used as fixed marks beside the pin.</p>
<ul>
<li>These are the lines that run away from you. The lines that cross them are placed differently.
</li>
<li>The green uses separate grids, so these numbers aren't for putting.
</li></ul>

## How Much Wind Each Line Is Worth

<p><b class="mark maybe">Likely</b>: from running the game's shot code. The wind has been tested in play on one no-spin shot, but not with backspin.</p>
<ul>
<li>CORRECTIONS (2026-11-29): the first version used the wrong launch angle for speed and lift (0.49 / 1.46 at landing). The second fixed that (0.61 / 1.82), but compared the player's numbers with where the ball FIRST LANDS. The ball keeps moving sideways as it bounces and rolls, so lines 1 and 2 need less wind when you compare where it STOPS. The shot physics session found both problems, and they were rechecked here.
</li>
<li>The player's estimate, from years of playing: with super backspin and SpinType flag 40 (extra spin), the first line is worth 0.5 m of crosswind and the second 1.5 m. Their golfer, gear and distances weren't recorded.
</li>
<li>HOW IT'S SIMULATED: compare_hole1.py (by the shot physics session) runs the game's own launch, flight, bounce, roll and stopping code in a small PS2 emulator (ee_emu.py). It uses hole 1's height map. Only the loop that searches for the launch power is rewritten. It leaves out the cup, random spread, trees and some main-pass effects, and its arithmetic is close to the PS2's, not exact.
</li>
<li>Mt. Sakura hole 1, 9I, 118.5 yards, exact impact, 100% lie, max loyalty. All of these are for 1 m/s of wind blowing left. Spaces are 3.048 m, and "stop" includes the bounce and roll. Louise has Big Air (Special) and Infinity. Ratchet has the Standard club and ball:
</li></ul>
<table>
<tr><th>shot</th><th>spin</th><th>landing moves</th><th>stop moves</th><th>slope alone, no wind</th></tr>
<tr><td>Louise, super backspin, 49/56</td><td>+10</td><td>2.47 m (0.81)</td><td>3.12 m (1.02)</td><td>3.24 m right (1.06)</td></tr>
<tr><td>Louise, no spin, 49/56</td><td>0</td><td>1.24 m (0.41)</td><td>1.45 m (0.48)</td><td>0.93 m right (0.30)</td></tr>
<tr><td>Ratchet, super + 40, 52/56</td><td>+10</td><td>2.16 m (0.71)</td><td>2.90 m (0.95)</td><td>3.25 m right (1.07)</td></tr>
</table>
<p class="line" style="margin-left:1em">The numbers in brackets are spaces. Flag 40 makes no difference for Louise: super backspin is already +10.</p>
<ul>
<li>For Louise's super backspin shot, K = 1 (1 m/s moves the ball about 1 space) is a good rule for wind alone. The other session's search for the wind that cancels an aim at each line gives 0.52 / 1.57 m/s. That's within about 5% of the player's 0.5 / 1.5. Ratchet (super + 40) gets 0.60 / 1.79. A full rerun of compare_hole1.py here gave the same numbers. This isn't proof, because the player's setup wasn't recorded.
</li>
<li>Drift isn't perfectly proportional to the wind. For Louise's super backspin, 2 m/s moves the stop 5.66 m, or 0.93 spaces per 1 m/s. So use K as a starting point.
</li>
<li>SLOPE IS SEPARATE, AND IT'S LARGE HERE: the green falls about 2% to the right. On the super backspin shots above, that alone moves the stop about 1.06 spaces right, as much as 1 m/s of wind. So add the two: aim left of the pin = spaces the slope moves it right + spaces the wind moves it right (wind blowing left counts as negative, and a negative answer means aim right)<br>
Examples for Louise's super backspin shot above, using K = 1:
</li></ul>
<table>
<tr><td>no wind</td><td>aim about 1.06 spaces left</td></tr>
<tr><td>1 m/s blowing right</td><td>aim about 2.06 spaces left</td></tr>
<tr><td>1 m/s blowing left</td><td>aim about 0.06 spaces left</td></tr>
<tr><td>1 m/s blowing southwest</td><td>simulated directly instead: the wind moves the stop 1.90 m left (0.62 spaces), so aim about 1.34 m or 0.44 spaces left. The stop is also 1.07 m (1.2 yards) shorter.</td></tr>
</table>
<ul>
<li>These aims are for where the ball STOPS. Louise's super backspin shot goes past the pin to 121.36 yards and spins back to 118.42. It can be at a different sideways position each time it passes the cup, so the best aim for a chip-in can be different. compare_hole1.py doesn't include the cup or flagstick. The other session also found the wind blowing left that makes the ball stop level with the pin when aimed at the lines on the right: 1.57 m/s for line 1 and 2.62 m/s for line 2, slope included.
</li>
<li>THE PLAYER'S SOUTHWEST AIM: A POSSIBLE EXPLANATION, not proof (<b class="mark maybe">Untested</b> in play). The player aims at the first line to the RIGHT (1.524 m) with 1 m/s of southwest wind, using super backspin. The 0.44 spaces left above is for where a 49/56 shot stops, with no cup or flagstick. It isn't a chip-in aim.
<ul>
<li>xb-tools\cup_hole1.py (by the shot physics session) adds the cup and flagstick. With Louise, the 9I, 50/56 and 118.5 yards, five of the six aims from 1.50 to 1.55 m right go in (the 1.52 m aim misses). In these shots, the ball lands at about 117.8 yards, bounces once, hits the flagstick about 0.73 m up and drops in. That's almost exactly the first line. This test was rerun here.
</li>
<li>With the flagstick removed, none of the 45 aims from 1.30 to 1.74 m go in. With it, 4 to 6 of them go in for each of three random seeds, three other flagstick surface codes and one other cup wall code, changed one at a time. All of them are between 1.50 and 1.55 m.
</li>
<li>It's very sensitive. The whole range is about 6 cm wide. For other distances, only these aims were found (tested 4 cm apart, so narrower ranges can be missed):
</li></ul>
</li></ul>
<table>
<tr><td>117.5 and 118.0 yards</td><td>1.68 and 1.72 m</td><td>118.2 yards</td><td>1.60 and 1.64 m</td></tr>
<tr><td>118.8 yards</td><td>1.40 and 1.44 m</td><td>119.0 yards</td><td>1.36 m</td></tr>
</table>
<p class="line" style="margin-left:3em">At 119.5 yards, seven aims to the LEFT (0.72-1.20 m) and two to the right (1.16 and 1.20 m) go in. Changing the wind by 10 degrees moves the aim to 1.88 or 1.12 m.</p>
<ul>
<li>CORRECTION: an earlier estimate gave about a 12% chance, but it only used a 100% lie. With the lie roll, spread and 118-119 yards included, this aim goes in about 5% of the time with a single note, or 14% with a double note or G clef. See CHIP-IN CHANCES below for better aims.
</li>
<li>The surface codes of the real flagstick and cup wall aren't known, and the flag's cloth isn't included. The player's power, pin and distance weren't recorded, and backspin hasn't been checked in play. So this shows how their aim COULD work, not that it's a reliable aim. Don't use the 0.5 / 1.5 wind rule as if it included the slope.
</li></ul>
<ul>
<li>Aims also depend on the power used and where the ball lands, so these numbers are only for these shots.
</li>
<li>First landing only: xb-tools\wind_drift.py gives 2.50 m per 1 m/s (0.61 / 1.83 for lines 1 / 2) for a 9I landing at 118 yards on flat ground (stat 1.25, +10). It's a quick check, not a full shot. The other first-landing examples given earlier shouldn't be used for where the ball stops.
</li>
<li>Wind strength builds up with height, reaching full strength 20 m above the start (0x54B970). So shots that fly lower drift less, even with the same spin.
</li></ul>

## Chip-In Chances

<p>SIMULATED, with the cup and flagstick. <b class="mark maybe">Untested</b> in play, and backspin hasn't been checked in play at all.</p>
<ul>
<li>Set-up: Louise, Big Air (Special, not the bonus club), Infinity, max loyalty, Mt. Sakura hole 1, 9I, main pin marker, 98-100% fairway lie, exact impact, sunny. Only use these aims for this shot.
</li>
<li>chipin_hole1.py tries many aims at five distances from 118 to 119 yards, then "check" tests the chosen aims with new random shots. Except for the row marked *,<br>
each chance below is from 280 new shots over 118-119 yards, accurate to<br>
about 6 percentage points. That only covers random variation, not mistakes in the simulation.
</li>
<li>SINGLE NOTE: the lie rolls 99% or 100% equally often, and the spread is x 0.5. DOUBLE NOTE OR G CLEF: the lie is always 100% and the spread is x 0.25. Both use the same numbers, so other G clef effects aren't included. The spread roll is uniform (0x585E7C-0x585FF8), and the lie roll is 0x583630-0x58379C.
</li>
<li>Power is in cursor steps out of 56. Aims are in grid spaces (3.048 m): - = left, + = right.
</li></ul>
<table>
<tr><th>wind</th><th>shot</th><th>power</th><th>aim</th><th>single note</th><th>double note or G clef</th></tr>
<tr><td>none</td><td>super backspin</td><td>49</td><td>-0.93</td><td>15%</td><td>61%</td></tr>
<tr><td>none</td><td>backspin</td><td>49</td><td>-0.75</td><td>14%</td><td>58%</td></tr>
<tr><td>none</td><td>no spin</td><td>50</td><td>-0.13</td><td>23%</td><td>44%</td></tr>
<tr><td>1 m southwest</td><td>no spin</td><td>50</td><td>+0.18</td><td>24%</td><td>60%</td></tr>
<tr><td>1 m southwest</td><td>topspin</td><td>50</td><td>+0.10</td><td>18%</td><td>52%</td></tr>
<tr><td>1 m southwest</td><td>super backspin</td><td>49</td><td>-0.31</td><td>17%</td><td>36%</td></tr>
</table>
<table>
<tr><td>1 m southwest</td><td>super backspin</td><td>50</td><td>+0.50</td><td>5%</td><td>14%</td><td>(the player's line 1 aim *)</td></tr>
<tr><td>0.5 m left</td><td>super backspin</td><td>49</td><td>-0.46</td><td>20%</td><td>60%</td><td></td></tr>
<tr><td>1 m left</td><td>super backspin</td><td>49</td><td>+0.01</td><td>24%</td><td>59%</td><td></td></tr>
<tr><td>1.5 m left</td><td>super backspin</td><td>49</td><td>+0.50</td><td>26%</td><td>61%</td><td>(line 1)</td></tr>
<tr><td>1 m right</td><td>super backspin</td><td>49</td><td>-1.86</td><td>17%</td><td>63%</td><td></td></tr>
</table>
<ul>
<li>From 1,680 new shots of each kind by the shot physics session. The first 280 here gave 3% and 16%.
</li></ul>
<ul>
<li>That session also retested all 11 aims with its own test code and new seeds. 20 of the 22 chances agreed within 2 standard errors, and the other two were the line 1 aim above. It's the same simulation, so this only checks the sampling and scoring, not whether the simulation matches the game.
</li>
<li>WIND RULE: with super backspin at 49/56, 1 m/s of crosswind moves the best double note or G clef aim 0.93 to 0.96 spaces. A player's rule (line 1 = 0.5 m, line 2 = 1.5 m) is 1 space per 1 m/s, so it fits these side winds closely. The slope is separate: with no wind, the best aim is already 0.93 spaces left. So for this shot, line 1 on the right fits about 1.5 m/s blowing left, not 0.5.
</li>
<li>LIMITS OF THE RULE
<ul>
<li>At 50/56, the same aims move about 0.8 spaces per 1 m/s. They start at the pin, and none of those side-wind or no-wind chances is above about 20%. They weren't retested.
</li>
<li>At 49/56, the first scan gave 34% in a 1 m headwind and 11% in a tailwind (double note or G clef). They weren't retested, and other powers weren't tried in those winds.
</li>
<li>Southwest wind includes a headwind, so don't use the crosswind rule on its own.
</li></ul>
</li>
<li>The first scan stopped 5 m (1.64 spaces) from the pin, so it missed the best aim for 1 m right and gave 11%. The scan now goes 8.12 m (2.66 spaces) each way, and that case was rerun. The others weren't, so their aims are only the best found within 5 m.
</li>
<li>In every retest, at least 60% of the shots that went in touched the flagstick. That doesn't mean they'd all miss without it. The surface codes of the real flagstick and cup wall aren't known, and the flag's cloth isn't included.
</li></ul>

## Tested in Play: One Recorded Shot (2026-11-29)

<ul>
<li>Mt. Sakura hole 1, Cup 1: Louise with Big Air and Infinity (Special club assumed), SW, full power (56), exact impact, SpinType 0, 98% lie, 92 yards from the pin and 2.1 yards uphill. The wind was 2 m at 82 degrees on the Practice menu, blowing mostly right. The debug text in the replay shows the same shot values.
</li>
<li>The pin was 0.494 spaces from line 1 in the aiming screenshot (the code says 0.5). The aim marker was about 1.03 spaces left of the pin. This assumes the camera was looking along the aim.
</li>
<li>The ball first landed at about 86.5 yards (between 86.41 and 86.57), about 0.34 spaces left of the ball-to-pin line. It then moved right, reached the cup's edge at about 92 yards and showed "Swirl". It came out to the left and stopped 1.4 ft away, with 91.89 yards shown.
</li>
<li>xb-tools\hole1_shot_sim.py runs this shot through the game's own code, with that aim. It tries two possible pins and five shot directions, because the exact ball position isn't known:
</li></ul>
<table>
<tr><th></th><th>recorded</th><th>simulated</th></tr>
<tr><td>first landing</td><td>about 86.5 yards</td><td>86.56-87.00 yards</td></tr>
<tr><td>left of the line there</td><td>0.34 spaces</td><td>0.21-0.33 spaces</td></tr>
<tr><td>sideways at 92 yards</td><td>reached the cup edge</td><td>0.11 left to 0.15 right (spaces). For directions of 195-200 degrees, within 0.04 spaces of the pin</td></tr>
<tr><td>stops, with no cup</td><td>hit the cup first</td><td>92.9-94.7 yards, 0.06-0.28 spaces right</td></tr>
</table>
<p class="line" style="margin-left:1em">This replaces an earlier rough model (87.0-88.2 yards, and an aim of 1.15 spaces).</p>
<ul>
<li>So the simulation's landing distance and sideways movement both fit this shot. Its random spread isn't known (up to about 0.05 spaces for this exact impact), and the aim and landing were measured from images. It's one no-spin shot in one wind, so it doesn't test backspin.
</li>
<li>The other session's no-spin 9I check gives 121.03 yards in total for the recorded 100% lie shot, compared with 120.29. Its first bounce wasn't compared in detail.
</li>
<li>This shot showed a single music note, with SpinType 0 and a 98% lie. That fits the icon rules below: an exact impact with a 96-100% lie rolls 98-100%.
</li></ul>

## Impact Icons and Button Pressure

<p><b class="mark sure">Confirmed in code</b>, except where marked. The icon names and what players notice come from a player (2026-11-29).</p>
<ul>
<li>The code that picks the icon (0x60C780) stores a number at +100. For normal shots:
</li></ul>
<table>
<tr><th>number</th><th>when it's used</th><th>icon</th></tr>
<tr><td>1</td><td>exact impact, without flag 0x80 or 0x100</td><td>single note</td></tr>
<tr><td>0</td><td>exact impact with flag 0x80, but not 0x100</td><td>double note</td></tr>
<tr><td>4</td><td>flag 0x100</td><td>G clef</td></tr>
<tr><td>2</td><td>outer zone</td><td>not worked out</td></tr>
<tr><td>3</td><td>missed both zones</td><td>skull (<b class="mark maybe">Likely</b>, see below)</td></tr>
</table>
<p class="line" style="margin-left:1em">The numbers and their order are confirmed. Which picture goes with each number is <b class="mark maybe">Likely</b>: it fits the player's description, but the code that draws the pictures wasn't fully traced. 1 fits the recorded shot above and the SpinType 202 skull shot, which showed a note with an exact impact. 3 fits the full-miss screenshot with a skull. Putts and the Everybody's Club have some different rules (0x60C7E8-0x60C8C0).</p>
<ul>
<li>The flags use the AVERAGE of five pressure readings, each from 0 to 255 (0x648F1C-0x6491F4):
</li></ul>
<table>
<tr><th>flag</th><th>icon</th><th>average pressure</th><th>total of all five readings</th></tr>
<tr><td>0x80</td><td>double note</td><td>45-55% (114.8-140.2 out of 255)</td><td>574-701</td></tr>
<tr><td>0x100</td><td>G clef</td><td>46.5-53.5% (118.6-136.4 out of 255)</td><td>593-682</td></tr>
</table>
<p class="line" style="margin-left:1em">The G clef range is inside the double note range. So on normal shots, a G clef also sets flag 0x80, and a double note means 45-46.5% or 53.5-55%. Exactly 50% is in the middle of both ranges.</p>
<ul>
<li>Normally, the impact must be exact too. Putts can set 0x100 without it (0x64917C), and there's one more way past this check that isn't worked out (0x6490B4).
</li>
<li>The pressure can't stay exactly the same. The second reading must be different from BOTH the third and the fourth (0x6490CC-0x6490F0 and 0x64917C-0x6491A0). <b class="mark maybe">Likely</b> a button held at one fixed pressure doesn't count, even at exactly 50%.
</li></ul>

<p class="line">WHAT EACH ICON DOES (normal shots, not putts. The Everybody's Club doesn't get the exact-impact bonuses.)</p>
<table>
<tr><th>icon</th><th>lie %</th><th>control spread</th><th>other effects found</th></tr>
<tr><td>single note</td><td>bottom half cut off</td><td>x 0.5</td><td>none</td></tr>
<tr><td>double note</td><td>always the maximum</td><td>x 0.25</td><td>none</td></tr>
<tr><td>G clef</td><td>always the maximum</td><td>x 0.25</td><td>can circle the cup's edge (0x54A92C)</td></tr>
</table>
<ul>
<li>Examples of the single note's lie roll: 96-100% becomes 98-100%, and 98-100% becomes 99-100%.
</li>
<li>A 100% lie doesn't prove a double note or G clef. A single note can roll it too, and the bonus club gives the maximum with an exact or inner-zone impact. It also halves the spread (see <a href="../../../guides/shot-system/">shot system.txt</a>).
</li>
<li>The player says a single note doesn't influence the random part. The icon itself wasn't found to change anything, but the EXACT IMPACT that shows it does: it gives the x 0.5 spread and the better lie roll above. Compared with a double note or G clef, it doesn't guarantee the maximum lie.
</li>
<li>The player says the G clef gives the straightest shot. The code gives it the lowest spread from impact, x 0.25, but the double note gets the same x 0.25. Nothing else found in the launch or flight code makes a G clef straighter. The only tests of 0x100 found there are for circling the cup and for the AI. A check that uses the flag in another way could have been missed, so an in-play comparison is still useful.
</li>
<li>Neither flag removes all the random spread.
</li></ul>

<p>Extra details found for the simulation</p>
<ul>
<li>The launch speed is V x cos(base angle) x launch power (0x58474C). The lift value starts at V x sin(base angle) x sin(90 degrees x launch power, up to 1) (0x584780-0x584794, 0x5860C8-0x5860E4). The base angle includes the power and range steps. The spin stat and backspin steps come later (0x584DC0-0x584F98), so they only change how much the speed is tilted up (0x5860E8-0x586188). On low skull shots, the lift uses 99.6/60 instead of V, for any club (0x584750-0x58477C).
</li>
<li>Each frame adds lift at right angles to the ball's movement: 0.0341 x lift value x speed, or 0.08 instead of 0.0341 on low skull shots (0x54BA34-0x54BB84). The lift value drops by 1.6% per frame, or 0.5% on low skull shots (0x551E18-0x551E4C). CORRECTION: an earlier note called this the sidespin curve. The sidespin push is separate: 0.00003 x sidespin, starting after 1 second. Sidespin drops by 1% per frame from launch, so about 55% is left when the push starts (0x54BB9C-0x54BD1C).
</li>
<li>Each frame moves the ball (0x54C558-0x54FE04) before drag (0x5514B0-0x551694). With that order, the standard 9I in wind_drift.py carries 107.2 yards of its 115-yard range at launch power 1, with no spin or wind.
</li>
<li>The launch-power search measures where the ball STOPS on flat ground. The shot physics session found that the ground is green (code 4), unless the pin is at least 20 yards past the Power mode range. Then it's fairway (code 1). This wasn't rechecked here.
</li></ul>
