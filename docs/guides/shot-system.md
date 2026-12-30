# Shot System

<p class="source-title">HOW THE SHOT SYSTEM WORKS - Hot Shots Golf Fore!</p>

<p>This was worked out by reading the game's program code (GAME.BIN) and its stat tables (SYSTEM.BIN), and checked against what players see in the game. Everything is counted in frames. The game runs at 60 frames per second, so one frame is 1/60 of a second (about 17 ms).</p>

<p class="line">[JP] marks findings from a player's tests of the Japanese version (Minna no Golf 4), on hiro-games:</p>
<table>
<tr><td><a href="https://hiro-games.digick.jp/mingol/mg4_std_4005.htm">https://hiro-games.digick.jp/mingol/mg4_std_4005.htm</a></td><td>(stats, gear and distance)</td></tr>
<tr><td><a href="https://hiro-games.digick.jp/mingol/mg4_std_4006.htm">https://hiro-games.digick.jp/mingol/mg4_std_4006.htm</a></td><td>(impact, control, spin and skull shots)</td></tr>
</table>
<p>Some golfers differ between versions, so those results may not all apply here.</p>

## The Swing Meter

<div class="pictures"><figure><img src="../../assets/img/shots/meter.webp" alt="The swing meter at the bottom of the screen, with the club on the left and the ball on the right" loading="lazy"><figcaption>The meter, with the impact zones in pink and red under 0%</figcaption></figure></div>

<ul>
<li>Press once to start. The cursor waits a random 1 to 4 frames, then moves up the meter one step per frame. It always goes to the top. Press again on the way up to set the power. The cursor keeps going after that. (Simulated: the game's meter code, 0x647180, was run one frame at a time with a 9I.)
</li>
<li>At the top, the cursor waits one frame. Then it comes back down, one step per frame, to the impact line where it started. In 24 simulated runs with a 56-step meter, perfect impact was always 58 frames after the top, whatever power or random value was used. Setting the power didn't add a random wait. A player says the timing is the same with different powers and clubs, and with Power and Full Power.
</li>
<li>Your impact press is judged by how many frames before or after the impact line it lands. Because the cursor moves in whole steps, this is always a whole number of frames.
</li>
<li>If you set the power but don't press for impact, the shot becomes a full miss 7 frames past the line.
</li>
<li>If you don't set the power before the cursor gets back, the swing resets and no shot is taken. (Simulated)
</li>
<li>A player says power CAN'T be set on the way down. Only the impact press works then, near the zones. The code (0x647CC4-0x647CE8) and a simulated test seem to allow it. Why they differ isn't known, so follow the player's result.
</li>
<li>Putting is different: the cursor moves half a step per frame, and putts have no impact press or impact zones. One press sets the power and hits the putt, and it can stop on half steps. If the cursor reaches the top first, the putt resets. (Simulated)
</li></ul>

### How Long the Meter Is

<p>The number of steps from the impact line (0%) to full power (100%) depends on the lie (GAME.BIN 0x649310, called from 0x55F864). Surface column 9 picks the length:</p>

<table>
<tr><th>Column 9</th><th>Steps</th><th>One step</th><th>0% to 100%</th><th>Lies</th></tr>
<tr><td>0</td><td>56</td><td>1.79%</td><td>0.93 sec</td><td>tee, fairway, green and every surface not listed below</td></tr>
<tr><td>1</td><td>48</td><td>2.08%</td><td>0.80 sec</td><td>rough (surfaces 8-11), and surfaces 16 and 17</td></tr>
<tr><td>2</td><td>40</td><td>2.50%</td><td>0.67 sec</td><td>sand (surfaces 12-15)</td></tr>
</table>

<ul>
<li>The times are for normal swings. Putts take twice as long, because the cursor moves half a step per frame.
</li>
<li>Up to full power, power = steps from the impact line / meter length. For example, 6 steps off full on a 56-step meter is 50 / 56 = 89.3%.
</li>
<li>From rough and sand, each step changes the power more, and the cursor gets to the top sooner.
</li>
<li>The 56-step fairway meter is confirmed. In a recording, every step was the same size on screen, and the top was exactly 56 steps from the impact line. The 48 and 40-step meters come from the code. A player believes both are right, but they haven't been measured.
</li></ul>

## Perfect Impact: 1 Frame

<p class="line">Only a press on the exact frame the cursor reaches the impact line has zero impact error. The game stores the error as "Gap" = frames off / 7, so 1 frame off is 0.14, 2 frames 0.29 and so on. Exact timing is also required for the super spin button combinations (see below).</p>
<p>The Everybody's Club always counts as exact: its impact is automatic.</p>

## The Impact Zones

<p class="line">Around the impact line the game also sets two zones that sort the hit:</p>
<pre class="wrap">  Inner zone   1 to 5 frames wide. Clean contact, with only the small error above.
  Outer zone   1, 3, 5, 7 or 9 frames wide. Hit, but marked as a weaker contact.
  Outside both  a miss shot. 7 frames off is the furthest a press can be.</pre>

<p>How wide the zones are depends on:</p>
<ol>
<li value="1">The golfer's Impact stat. For example, A-rank golfers are 1.20-1.25 and E-rank golfers are 0.75.
</li>
<li value="2">The club's and ball's impact modifiers, which are added to the golfer's stat. The total never goes below 0.7. [JP] confirms this in play: the zones stop shrinking at its impact level 2, which is 0.7.
</li>
<li value="3">The lie. Each lie has its own table: tee, fairway, rough (4 depths), bunker (4 kinds) and others. Rough and bunker lies give much smaller zones.
</li>
<li value="4">The club. Longer clubs get smaller zones: the driver has the smallest and the SW the largest.
</li>
<li value="5">Good and bad conditions. In rough or sand, a golfer who is "good" at it gets x1.5 and one who is "bad" gets x0.7. A golfer who is bad in rain gets a penalty when it rains.
</li>
<li value="6">The shot mode:
</li></ol>
<table>
<tr><td>Normal shot</td><td>uses the tables above</td></tr>
<tr><td>Power shot</td><td>zones fixed at 1 frame (inner) and 3 frames (outer), unless a per-player flag (not decoded) is set</td></tr>
<tr><td>Approach shot</td><td>uses the SW column, and the outer zone gets a bonus</td></tr>
<tr><td>Putter</td><td>no zones</td></tr>
</table>

<p class="line">The formula, for anyone who wants it:</p>
<p class="line" style="margin-left:1em">factor = golfer impact + club impact + ball impact (at least 0.7)</p>
<table>
<tr><td>base</td><td>= table value for (lie, club) x (factor + 0.01), x1.5 / x0.7 for good / bad conditions</td></tr>
<tr><td>inner</td><td>= from base/2: under 12 -&gt; 1 frame, under 17 -&gt; 2, under 22 -&gt; 3, under 32 -&gt; 4, else 5</td></tr>
<tr><td>outer</td><td>= 2 x clamp((base x 1.2 + 5) / 10, 1..5) - 1 frames</td></tr>
</table>

<p class="line"><a href="../../tables/impact-windows/">impact windows.csv</a> lists both zones for every golfer, every club and approach shots, from the tee and the fairway, with the standard club and ball. For example, driver off the tee (inner / outer):</p>
<table>
<tr><td>Emma, Regis (Impact A)</td><td>4 / 9 frames</td></tr>
<tr><td>Phoebe, Tiffany, Mike, Mel ...</td><td>3 / 9 frames</td></tr>
<tr><td>Sam, Chaos, Falcon, Louise ...</td><td>2 / 9 frames</td></tr>
<tr><td>Z, Jak, Ratchet</td><td>2 / 7 frames</td></tr>
</table>

## Spin and the Super Spin Combinations

<p>The game keeps a table of d-pad inputs (GAME.BIN 0x6BAC50). It checks the direction you press when setting the power and the direction you press at impact:</p>

<table>
<tr><td>At power</td><td>At impact</td><td>Result</td></tr>
</table>
<ul>
<li>Up topspin
</li>
<li>Down backspin
</li>
<li>Left/Right sidespin
</li></ul>
<table>
<tr><td>Up</td><td>Down</td><td>SUPER BACKSPIN</td><td>- needs perfect (exact-frame) impact</td></tr>
<tr><td>Down</td><td>Up</td><td>SUPER TOPSPIN</td><td>- needs perfect impact</td></tr>
<tr><td>Left</td><td>Right</td><td>SUPER SIDESPIN</td><td>- needs perfect impact</td></tr>
<tr><td>Right</td><td>Left</td><td>SUPER SIDESPIN</td><td>- needs perfect impact</td></tr>
</table>

<p>Extra spin: with super backspin or super topspin, the game adds an "even more spin" flag. This is what the game's tip means by "press hard on the button during impact", and what lets the ball home in on the pin with a blue flame. It is only given if both of these are true:</p>
<ul>
<li>the Up or Down press at impact is fresh: you start pressing it on the same frame as your impact press or one frame before (within about 1/30 of a second). How long you keep holding it afterwards doesn't matter. If the direction was already held down 2 or more frames before impact, you don't get the extra spin. This is why holding the d-pad works worse than tapping. (The game counts, for every button, how many frames it has been held. The check is "held for fewer than 2 frames".)
</li>
<li>the press is hard: at least 180 out of 255 (about 70%) on the PS2's pressure-sensitive d-pad.
</li></ul>
<p>The basic super spin needs neither of these. It only needs the directions held at power and at impact, plus a perfect (exact-frame) impact.</p>

<p class="line">About the 2-frame check: the game keeps a counter for every button, updated once per frame. It reads 0 on the first frame the button is down, then 1, 2, 3 and so on while it stays held. "Fewer than 2" means the direction is on its first or second frame of being held when the impact is judged, a window of 2 frames (about 33 ms). This part is confirmed in the code.</p>
<p>Tested in play: pressing the direction up to about 2 frames after the impact button still works, and any later it doesn't register at all. So the impact is judged a couple of frames after you press the button, and the 2-frame counter is measured from that moment. In practice, press the direction together with the impact button or just after it, not before.</p>

<p>NawidNation shows how to do it:</p>
<p><a href="https://www.youtube.com/watch?v=9Cf_gL12VFw">https://www.youtube.com/watch?v=9Cf_gL12VFw</a></p>

### Same-Direction Shots

<p><a href="https://www.youtube.com/watch?v=jNHID0HeomQ">https://www.youtube.com/watch?v=jNHID0HeomQ</a></p>

<p class="art">The "skull" shots</p>

<p class="line">There are two ways to hit these. The first is pressing the same direction both times, which has its own check right after the combination table:</p>
<pre class="wrap">  Down at power, Down at impact   flag 0x200: the ball flies sky-high
  Up at power,   Up at impact     flag 0x400: the ball flies very low</pre>
<p>Each one needs all of these:</p>
<ul>
<li>a perfect, exact-frame impact (the same condition as super spin)
</li>
<li>full power: the meter stopped exactly at the top (confirmed in play)
</li>
<li>the impact direction freshly pressed: held for fewer than 2 frames, as above
</li>
<li>not the putter, and not the Everybody's Club
</li></ul>
<p>There is no pressure check, so how hard you press doesn't matter.</p>

<p class="line">The second way is a timing mistake: pressing exactly one frame outside the outer zone (GAME.BIN 0x583410). It only works if the outer zone is at least 3 frames wider than the inner one, and never with the putter. One frame early of the zone (left on the meter) gives the sky-high shot, and one frame late (right) gives the very low one. The code has a separate check for each side, and the Japanese tests [JP] confirm which is which. The meter marks both spots with a dark step, and [JP] found that the marks disappear when pink and red together are only 3 steps wide or less. The game treats this as an exact impact, but removes all spin. [JP] also says the button version (same direction twice) shows a music-note icon and has its own impact sound. A US screenshot fits the icon part: a sky-high skull shot made with Down on the d-pad shows a music note. Its SpinType was 202, which is sky-high (0x200) plus backspin (0x2). That fits the normal single note for an exact impact (see "Impact icons" below), so the note doesn't mean the shot had flag 0x80 or 0x100.</p>
<p>The low shot is special: its launch angle starts at 2.5 degrees, its lift is more than twice as strong for the same lift value (0.08 instead of 0.0341), and that value fades more slowly. The sky-high shot adds 15 degrees to the launch angle, up to 60 (see "Launch" and "In the air" below).</p>

### Swing-Button Pressure and the Music-Note Shots

<p class="line">The swing button is pressure-sensitive too. Around impact the game samples how hard it is pressed on 5 frames (0 to 255, stored as 0-1) and keeps the highest, lowest and average values. The highest is the value the game's debug output calls "Inpact".</p>
<p class="line">Two special flags come from the average:</p>
<pre class="wrap">  flag 0x80    average pressure between 45% and 55%     (about 115-140 out of 255)
  flag 0x100   average pressure between 46.5% and 53.5% (about 119-136 out of 255)</pre>
<p>Both also need a perfect, exact-frame impact (the second one is also allowed with the putter). The pressure must also change: the second reading must be different from both the third and the fourth (0x6490CC-0x6490F0 and 0x64917C-0x6491A0). Another way past the exact-impact check (0x6490B4) isn't worked out. Flag 0x80 always gives the maximum lie percentage, and cuts the random control spread to a quarter. Flag 0x100 lets the ball circle the cup (see "Rolling and the cup" below). Its range is inside the range for 0x80, so on normal shots it comes with 0x80. No code was found that makes 0x100 straighter than 0x80 alone. A player says the G clef is the straightest, but that hasn't been compared in play.</p>

### Impact Icons

<p class="art">0x60C780</p>

<div class="pictures"><figure><img src="../../assets/img/shots/icon-clef.webp" alt="A treble clef in a speech bubble" loading="lazy"><figcaption>G clef</figcaption></figure><figure><img src="../../assets/img/shots/icon-note.webp" alt="One note in a speech bubble" loading="lazy"><figcaption>Single note</figcaption></figure><figure><img src="../../assets/img/shots/icon-double-note.webp" alt="Two joined notes in a speech bubble" loading="lazy"><figcaption>Double note</figcaption></figure><figure><img src="../../assets/img/shots/icon-skull.webp" alt="A skull in a spiky bubble" loading="lazy"><figcaption>Skull</figcaption></figure><figure><img src="../../assets/img/shots/clef-swing.webp" alt="A golfer hits the ball with a treble clef over their head" loading="lazy"><figcaption>A G clef shot in the opening movie</figcaption></figure></div>

<p class="line">The game stores a number for the icon, using the first rule that fits:</p>
<table>
<tr><td>4</td><td>flag 0x100</td><td>probably the G clef</td></tr>
<tr><td>1</td><td>exact impact without flag 0x80</td><td>probably the single note</td></tr>
<tr><td>0</td><td>exact impact with flag 0x80</td><td>probably the double note</td></tr>
<tr><td>2</td><td>outer zone</td><td>not worked out</td></tr>
<tr><td>3</td><td>outside both zones</td><td>probably the skull</td></tr>
</table>
<p>The numbers are confirmed in the code. The code that draws the pictures wasn't fully traced, so the pictures come from a player's descriptions, recordings and screenshots. A putt only gets number 4. One more check can hide number 2. <a href="../../guides/discoveries/">Discoveries</a> says the Everybody's Club has different rules too. So a music note on its own doesn't prove flag 0x80. A single note still gets the normal exact-impact bonuses (half the control spread and a better lie roll). In a recorded shot, a single note had SpinType 0 and a 98% lie.</p>

## On-Screen Shot Indicators

<div class="pictures"><figure><img src="../../assets/img/shots/impact-zone.svg" alt="Nine boxes in a row: skull, three outer, exact, inner, two outer, skull" loading="lazy"><figcaption>The 2-frame inner and 7-frame outer zone described below, one box per frame</figcaption></figure></div>

<ul>
<li>The red and pink bar under the meter at the 0% end is very likely the impact zones drawn on screen: pink for the inner zone and red for the outer zone. It's drawn in whole meter steps, so you can count the frames. Its size should follow the formula above (<a href="../../tables/impact-windows/">impact windows.csv</a> only covers the standard club and ball).
<ul>
<li>The exact-impact step isn't always in the middle of the pink part. When a zone is an even number of frames wide, the extra frame is on the late side (0x648620-0x648694):
</li></ul>
</li></ul>
<table>
<tr><td>2 wide: exact and 1 late</td><td>3 wide: 1 early to 1 late</td></tr>
<tr><td>4 wide: 1 early to 2 late</td><td>5 wide: 2 early to 2 late</td></tr>
</table>
<p class="line" style="margin-left:3em">A recording with a 2-step pink zone showed the same: it covered exact and 1 frame late, but not 1 frame early.</p>
<ul>
<li>The darker step at each end is the skull-shot mark, one frame outside the outer zone (see "Same-direction shots" above). It isn't part of the outer zone. In the recording the marks were 4 steps either side of the impact line, where the code puts them for a 7-frame outer zone.
</li>
<li>That 2-frame inner and 7-frame outer zone is what the formula gives for Louise with the Big Air Special club (9I, fairway). The 100t Hammer Special would be 3 and 9.
</li></ul>
<ul>
<li>The yellow bar beside the ball icon gives a rough idea of how far off dead straight the ball could fly: the possible spread. It varies between clubs and doesn't change mid-swing.
</li>
<li>The blue bar shows how low the shot will fly. The driver flies lowest, so the top half of the gauge is fuller.<br>
(Both confirmed in play. How the game works out either bar hasn't been traced.)
</li></ul>

### Lie Percentage

<div class="pictures"><figure><img src="../../assets/img/shots/lie.webp" alt="The ball icon with 97 to 100 percent under it" loading="lazy"><figcaption>Under the ball: the range. Yellow bar: spread. Blue bar: height.</figcaption></figure></div>

<p>The percentage shown for the ball's lie (e.g. 98~100%) is rolled at random within that range when you hit (GAME.BIN 0x583630). Your power is then multiplied by it. The first rule that fits is used:</p>
<ol>
<li value="1">Music-note flag 0x80 (the 45-55% pressure one): always the maximum.
</li>
<li value="2">Using your bonus club (see below) with an exact or inner-zone impact: always the maximum.
</li>
<li value="3">A perfect, exact-frame impact (not with the Everybody's Club): the bottom half of the range is cut off. A 97-99% lie can't come out as 97%, which matches what players had found.
</li>
<li value="4">Anything else: the bottom third is cut off, unless you use backspin, which uses the whole range.
</li></ol>
<p class="line">The roll itself is minimum + random x (maximum - minimum + 1), rounded down.</p>
<p>Players also report that weather changes the range for drives: sunny or cloudy 98-100%, light rain 95-97%, heavy rain or snow 93-95%.</p>

## The Bonus Club: A Reward for Perfect Impact

<p>The game remembers one "bonus club" per player (GAME.BIN 0x55E05C-0x55E098; the name is ours, not the game's):</p>
<ul>
<li>A perfect, exact-frame impact makes the club you used your bonus club.
</li>
<li>Any other impact clears it. Putts are skipped, so they neither set it nor clear it.
</li></ul>
<p>While you have one, using that same club again gives you:</p>
<ul>
<li>the maximum lie percentage, with an exact or inner-zone impact
</li>
<li>half the random control spread and half the timing error
</li></ul>
<p class="line">So a perfect impact should help your next non-putt shot, if you use the same club. It should last as long as you keep hitting perfect impacts with that club. A perfect impact with another club moves the bonus to that club.</p>
<p>The code was read, but this hasn't been tested in play. The bonus is taken to be updated after each shot; exactly when that happens wasn't traced. Four other game-state checks must also pass, and a separate switch can clear the bonus when a player is set up. Those aren't decoded, so some modes may not use it, and it may not carry over between holes.</p>

## Ball Flight: How a Shot Is Simulated

<p>The whole flight is worked out the moment you hit the ball: function 0x5834A0 in GAME.BIN. The game works in metres internally (10 yards = 9.144). The simulation's inputs are a random seed, the aim angle, power, the impact error ("gap"), the spin flags, the shot mode, the club and a flag. The random numbers come from the standard C library generator (multiplier 214013, increment 2531011).</p>

<p class="line">CLUB DISTANCES (GAME.BIN 0x688780), in yards:</p>
<table>
<tr><td>1W 230</td><td>3W 210</td><td>4W 200</td><td>5W 190</td><td>3I 180</td><td>4I 170</td><td>5I 160</td><td>6I 150</td><td>7I 140</td></tr>
<tr><td>8I 130</td><td>9I 115</td><td>PW 100</td><td>SW 80</td><td>PT 33</td><td></td><td></td><td></td><td></td></tr>
</table>
<ul>
<li>The 5W is in the main club list and shows in play. A leftover debug list calls it "2I". [JP]'s tables also have a 2I in that place, so "2I" in the [JP] results below is probably that version's club.
</li>
<li>A golfer's distance with a club is worked out like this (0x582CF0 and 0x581800):<br>
total power = golfer + club + ball, kept between 0.94 and 1.22
</li></ul>
<table>
<tr><td>driver</td><td>distance = club distance x total power</td></tr>
<tr><td>other clubs (not the putter)</td><td>distance = club distance x (1 + 0.8 x (total power - 1))</td></tr>
<tr><td>putter</td><td>power isn't used</td></tr>
</table>
<p class="line" style="margin-left:1em">So only the driver gets the full effect of power. The other clubs get 80% of it, and that includes power below 1.0, so weaker golfers lose less distance too. Any total above 1.22 is wasted: Jak (1.17) with the Big Air Special club (+0.06) is already over.</p>
<ul>
<li>With the Everybody's Club, the golfer's own power counts for only 40% as much: 1 + 0.4 x (power - 1), with anything past 2 decimal places cut off. The club and ball values are then added as usual.
</li>
<li>How sure this is: it was read from the code and fits one in-game distance. Louise (1.14) with the Infinity ball (+0.02) and a Special club showed 135 yards with the 9I. With the 80% rule, Big Air (total 1.22) and 100t Hammer (1.24, cut to 1.22) both give 135.2. Without it, no Special club gives
<ol>
<li value="135">The 0.94 and 1.22 limits match [JP], where driver distance never goes below 216y or above 281y
</li></ol>
</li></ul>
<p class="line" style="margin-left:1em">(230 x 0.94 = 216.2 and 230 x 1.22 = 280.6). The Everybody's Club rule hasn't been tested in play.</p>
<ul>
<li>This distance isn't simply how far the ball flies before landing (its carry). In recorded 9I shots with no visible spin, the ball first landed well short of it, then ran forward. How much is flight and how much is roll depends on the shot, so it has to be worked out case by case.
</li>
<li>A power shot adds exactly 10 yards. Full Power (driver only) adds a random 0 to 26 instead (see "Full Power" in the Power section). The approach clubs are fixed at 60, 30 and 15 yards.
</li>
<li>Bad timing costs power. Outside the inner zone you lose 2% x (frames off + 0.5). With the three approach clubs it's 4%, 6% and 10% instead of 2%.
</li></ul>

### Launch

<p class="art">Function 0x584160</p>

<ul>
<li>Each club has a launch angle and speed (GAME.BIN 0x6888D0). The disc only has them for key clubs: 1W 5.1 deg / 99.6, 3I 7.5 / 81, 6I 9.7 / 70.1, 9I 13.4 / 57.3, SW 20 / 45.5, and putter speed 7.89. The clubs in between are probably interpolated.
</li>
<li>The speed is divided by 60 to give movement per frame, then scaled by the golfer's distance. This is called V below.
</li>
<li>For normal shots (not putts), the steps happen in this order, which matters (0x584524-0x5860E8):
<ol>
<li value="1">The club's angle is changed by power and the golfer's distance (the next two points).
</li>
<li value="2">The starting speed is set to V x cos(angle). The lift value (see "In the air") is set to V x sin(angle). Low skull shots use the driver's 99.6 / 60 instead of V for lift, with any club.
</li>
<li value="3">More steps change the angle, including the spin stat, backspin, topspin and sky-high steps below. They don't change the speed or lift value from step 2.
</li>
<li value="4">The speed is multiplied by launch power. The lift value is multiplied by sin(90 degrees x launch power, up to 1). The ball's path is then tilted up by the final angle.
</li></ol>
</li></ul>
<p class="line" style="margin-left:1em">The approach clubs also have angle steps of their own.</p>
<ul>
<li>Slope under the ball: the last angle step (0x584080) adds 80% of the slope on one side of level and 20% on the other. Uphill is probably the 80% side, but the direction wasn't checked. Sky-high skull shots use 30% of those amounts. The angle can't go below 1 degree. A flat lie doesn't change it.
</li>
<li>Golfer trajectory: the launch code has no separate golfer trajectory value. It uses the spin stat and the golfer's distance. See "The trajectory shown for each golfer" below.
</li>
<li>Less power launches higher: angle x (1 + 0.9 x (1 - power) x golfer distance / club distance). Golfers who hit further than the club's base distance launch slightly lower.
</li>
<li>Spin stat: the golfer, club and ball spin values are added together, up to 1.3. The angle is multiplied by 1 + 0.5 x (total - 1), or 1 + 1.6 x (total - 1) if the total is 1.0 or less (0x584DC0-0x584EB4). This happens even if you don't use spin, so more spin from gear launches the ball higher. That fits [JP]'s test (see "Spin").
</li>
<li>With backspin, the angle goes up 1.44% per point of vertical spin, up to 7 points. With topspin, it goes down about 5.1% per point. The approach clubs use different numbers.
</li>
<li>Low skull shots start at 2.5 degrees instead of the club's angle. The other steps can still change it.
</li>
<li>Sky-high skull shots add 15 degrees after the spin steps, up to a maximum of 60 (0x58528C-0x5852F4).
</li>
<li>With the TRAJECTORY test setting on (0x6CD963), power of 90% or more is rounded up to 100%. It also skips the step that includes the lie percentage roll, the code for control spread and timing error, and wind during the first flight. So its shots won't match normal ones. This was read from the code and hasn't been tested in play. See <a href="../../guides/discoveries/developer-menu/">Reset Buttons and Developer Menu</a>.
</li></ul>

### Direction: Why Shots Stray

<p class="art">Launch function, 0x585818-0x585FF8</p>

<p>Two separate errors are added to your aim.</p>

<ol>
<li value="1">Control spread: random, on nearly every shot, even a perfect one. In degrees:<br>
random 0 to 1, randomly left or right<br>
x power<br>
x 1.5 x (golfer control + club control + ball control + loyalty bonus)<br>
loyalty bonus: 0, -0.05 at half loyalty, -0.10 at full loyalty<br>
x 0.5 if the golfer is good in that rough or sand, x 1.3 if bad<br>
x 1.1 for a power shot, x 1.3 for full power<br>
x the club's own spread (table 0x688780: driver 1.0, shorter clubs less; approach shots use another column)<br>
x surface column 5 (1.0 on good lies, up to 1.5 or so in rough and 2.0 in the worst bunker) x spin: topspin 0.9, super topspin 0.8, backspin 1.2, super backspin 1.3<br>
x 1.5 / 2 / 3 for the 60 / 30 / 15 yard approach clubs<br>
then one of these:
</li></ol>
<table>
<tr><td>music-note flag 0x80</td><td>x 0.25</td></tr>
<tr><td>exact impact</td><td>x 0.5 (not with the Everybody's Club)</td></tr>
<tr><td>inner zone</td><td>x 1</td></tr>
<tr><td>outer zone</td><td>x 1.3 (not with the Everybody's Club)</td></tr>
<tr><td>miss</td><td>x 2.5 (the spin, approach and music-note steps are skipped)</td></tr>
</table>
<p class="line" style="margin-left:2.5em">x 0.5 with the bonus club</p>
<p class="line" style="margin-left:1.5em">So control affects direction, as players had noticed. Example, for a normal full driver shot from a good lie with no loyalty or spin: the Big Air club and Straight ball don't change control, so Jak has 0.8. Louise has 0.6, and the Infinity ball makes it 0.5. In the outer zone, Jak's spread can reach 1.56 degrees and Louise's 0.98 (about 7 and 4.5 yards sideways at 260 yards). That doesn't include error 2 below, or the draw or fade.</p>

<p class="line" style="margin-left:1.5em">Exact impact halves this spread; it doesn't remove it. This is settled in this version's code, but hasn't been measured in play:</p>
<ul>
<li>Grading (0x6485F8-0x648718) sets flag 8 only for an exact impact. An exact impact also gets the inner-zone flag (1), but the spread code checks flag 8 first (0x585DF8), so the x 0.5 at 0x585E10 still applies. Nothing in between changes the flag, except the skull case below.
</li>
<li>The real shot uses the flags from your swing (0x563978 to 0x5834A0, then 0x583DEC).
</li>
<li>The spread code has an on/off switch (0x6CDAC8). It's set to on at start-up (0x55A4EC), and no other direct write to it was found. Super spin doesn't turn it off.
</li>
<li>The random roll comes after the x 0.5. If an inner-zone hit can stray up to 1 degree, an exact hit can stray up to 0.5. So an exact hit can still stray, and one exact hit can stray more than one inner-zone hit. On average, it strays half as much.
</li>
<li>Exceptions: putts have no spread, and the Everybody's Club doesn't get the x 0.5. Music-note flag 0x80 uses x 0.25 instead; the two don't stack. The bonus club's x 0.5 does stack with either one. A skull shot from the timing mistake counts as exact, so it gets the x 0.5 too.
</li>
<li>Super spin has no near-zero spread. With an exact impact, its total is x 0.65 for super backspin (1.3 x 0.5) and x 0.4 for super topspin (0.8 x 0.5).
</li></ul>

<p class="line" style="margin-left:1.5em">[JP] saw no benefit from exact impact (JI): shots with it still strayed. The code agrees that they still stray. [JP] measured the widest range of up to 50 pink-zone shots and doesn't give separate results for exact hits. If half the shots are exact, the formula says that range only shrinks by about 0.1 to 0.2 yards, so a test like this wouldn't show the x 0.5. But the test doesn't confirm our formula either. [JP]'s ranges were 0.3y at level 28, 2.5y at 20, 4.5y at 12, 7.9y at 8, 10.5y at 4 and 10.9y at 0 (see "Hidden stat levels"). Using the shortest club that reaches 200 yards (a guess, since [JP] doesn't name the clubs), the formula's widest possible ranges for those levels are 1.3y, 3.9y, 6.2y, 7.2y, 7.5y and 8.3y. So [JP] got less spread at high control and more at low control. The club choice, a version difference or something we've missed could explain it. [JP] also says "SJI" makes the spread and the lie percentage's randomness almost zero. It doesn't explain the term, but that's probably a flag 0x80 shot (probably the double note or G clef). Flag 0x80 cuts the spread to a quarter and always gives the maximum lie percentage. [JP] calls super backspin "SBS", so SJI isn't that.</p>

<ol>
<li value="2">Timing error: only from bad impact.
</li></ol>
<table>
<tr><td>exact or inner zone</td><td>none</td></tr>
<tr><td>outer zone</td><td>0.8 x (frames off + 0.5) x k x surface column 5 x 0.5 x shot-mode factor x 0.83</td></tr>
</table>
<p class="line" style="margin-left:9em">degrees. k runs from 4.5 (worst impact value) to 2.0 (best). The shot-mode factor is 1.2 power shot, 1.3 full power, 1.5 / 2 / 3 approach. Good or bad rough and sand golfers get x 0.5 or x 1.3, and the bonus club x 0.5. Early or late decides the side. 0x6CDAC5 flips it (VERY LIKELY mirrored courses, not left-handers as an earlier version said). Control isn't part of this one.</p>
<table>
<tr><td>miss</td><td>a random angle of up to 45 degrees either way</td></tr>
</table>

### Spin

<ul>
<li>Vertical spin starts at +60 for backspin (+50 with the 15-yard club) or -70 for topspin. It's scaled by the golfer, club and ball spin values and the club used, along with other steps not fully decoded.
</li>
<li>The backspin steps for a normal, non-approach shot with an exact impact. Fractions are dropped after each multiplication (0x5847A0-0x584D04):
<ol>
<li value="1">60 x spin stat (golfer + club + ball, up to 1.3)
</li>
<li value="2">x the club's backspin value (0x688784: driver 0.3, 6I 0.6, 9I 0.8, SW 1.0)
</li>
<li value="3">x (2 + power) / 3
</li>
<li value="4">super backspin: add half of that (at least 25), and make the result at least 50
</li>
<li value="5">exact impact: +10, but not with the Everybody's Club
</li>
<li value="6">shot flag 0x40 with super backspin: +40
</li>
<li value="7">x 0.8 if sidespin is used too, then x surface column 3
</li>
<li value="8">divide by 10, rounding to the nearest whole number, with a limit of 10
</li></ol>
</li>
<li>Impact quality scales it: exact 100%, inner zone 85%, outer zone 25% less per frame off.
</li>
<li>It ends up between -10 (most topspin) and +10 (most backspin).
</li>
<li>Sidespin starts from 70 either way. The golfer's natural draw or fade is added, and the total is scaled by the golfer + club + ball curve values. Super sidespin is x 1.75. Surface column 4 is how much sidespin the lie keeps.
</li>
<li>The Straight ball cancels the golfer's natural draw or fade. It doesn't change the control spread.
</li>
<li>Pulling the ball back with backspin, tested by [JP] with exact impacts and the best version of each lie. Shorter clubs and higher spin make it easier:
<ul>
<li>Normal backspin, tee or fairway: up to the 9I at spin level 8-10, PW at 5-7 and SW at 3-4. It doesn't pull back at 0-2. (Levels are explained under "Hidden stat levels".)
</li>
<li>Super backspin, tee or fairway: up to the 4W at level 9-10, 2I at 7-8, 4I at 4-6, 5I at 3 and 7I at 0-2.
</li>
<li>From rough, neither one pulled the ball back at any level. From sand, normal backspin only did it with the SW at level 9-10. Super backspin reached the 7I at 9-10, down to the SW at 0-1.
</li>
<li>Worse versions of the same lie cut spin a lot. At level 7, super backspin pulled a 2I back from the best fairway lie, but not even a 6I from the worst.
</li>
<li>Extra-spin super backspin ("ultra" on the site) can pull back even a driver from the fairway at spin level 0. At level 10, it also worked from rough (up to the PW) and sand (up to the 4I, the longest club that could be chosen).
</li></ul>
</li>
<li>[JP] also found that more spin from gear makes shots fly higher, even without using spin. The trajectory shown on the stats screen doesn't change. The spin stat step in "Launch" explains why a ball would launch higher. It hasn't been tested on this version.
</li></ul>

### In the Air

<p class="art">Function 0x54B370, one step per frame</p>

<ul>
<li>Gravity is 9.8 m/s2 (0.0027222 m per frame, every frame). Between bounces it's 1.3 times stronger (0.0035389).
</li>
<li>Air drag: the ball keeps 99.27% of its speed each frame. During the first flight, once it's more than 10 cm below where it started, that becomes 99.6%. Topspin adds a little drag (0.0001 x the spin value). Drag also applies between bounces, and to a rolling ball faster than 0.2 m per frame (12 m/s). Below that speed, drag isn't applied to a rolling ball. Between bounces, some very hard surfaces remove 90% of the drag when the ball is slower than that.
</li>
<li>Lift: during the first flight, the ball is pushed at right angles to its path every frame. The push is 0.0341 x lift value x speed, or 0.08 instead of 0.0341 on low skull shots (0x54BA34-0x54BB98). It points upwards from the ball's path, so it also slows a rising ball's forward movement a little and pushes a falling ball forward. The lift value comes from the launch, not from sidespin. It fades by 1.6% per frame, or 0.5% on low skull shots (0x551DF4-0x551E4C).
<ul>
<li>Check: run with the game's own code on flat ground, a 9I at launch power 1 (standard stats, no spin or wind) lands after about 107 yards of its 115-yard range. Without lift, it's about 85. Earlier simulations got 106 because they applied drag before moving the ball.
</li></ul>
</li>
<li>Order in each frame: gravity, wind, lift, sidespin, then the ball moves (0x54C558-0x54FE04, including any bounce). Drag (0x5514B0-0x551694) and the lift value's fade come after the move. So the ball moves before drag slows it.
</li>
<li>Sidespin curve: this is a separate push (0x54BBB8-0x54BD1C). Each frame, the ball's speed changes sideways by 0.00003 x sidespin (m per frame). It doesn't depend on the ball's speed. The push starts after 1 second and works in flight and between bounces. Sidespin fades by 1% per frame in both, even before the push starts. So in a flight of over 1 second, about 55% is left when it starts.
</li>

<li>Wind: two pushes every frame:
</li></ul>
<table>
<tr><td>crosswind</td><td>wind (m/s) x 0.005 / 60</td></tr>
<tr><td>head / tailwind</td><td>wind (m/s) x 0.0024 / 60, x 1.15 for a headwind</td></tr>
</table>
<p class="line" style="margin-left:1em">Running the game's code confirmed which push is which. Both</p>
<p class="line" style="margin-left:1em">are multiplied by 1 + 0.06 x vertical spin, from x 0.4 with the most topspin to x 1.6 with the most backspin. This matches players' notes that spin changes how much the wind matters. Wind only pushes during the first flight. It's multiplied by the ball's height above its start / 20 m, from 0 to 1, so it's at full strength from 20 m up (0x54B900-0x54BA30).</p>

### Louise and Ratchet on Mt. Sakura Hole 1

<p class="art">Full shots, simulated</p>

<p>xb-tools\compare_hole1.py runs the game's own launch, flight, bounce, roll and stopping code, using xb-tools\ee_emu.py. Only the launch-power search loop is rewritten. The game's flat test ground is tilted to match the hole's height map. The results are in the next two tables.</p>
<ul>
<li>Checked against one recorded shot: Louise, the same gear, 9I, 50/56, 100% lie, no spin seen, impact 1 frame late, 1 m/s wind from the right, and the pin about 117.9 yards away and 2.2 yards up:
</li></ul>
<table>
<tr><td>recorded</td><td>120.29 yards in total; first bounce roughly 7-8 yards short of that</td></tr>
<tr><td>simulated</td><td>121.03 yards in total; first bounce 8.4 yards short (7.3 on flat green)</td></tr>
</table>
<p class="line" style="margin-left:1em">So it's 0.74 yards (0.6%) long. As in both recorded shots, the ball lands left of the pin and rolls right. The exact spot, aim and random spread of the recorded shot aren't known. This is one shot without spin, so it doesn't test the backspin results below.</p>
<ul>
<li>Checked against a second recorded shot (2026-11-29): Louise with the same gear (Special club assumed), SW, full power, exact impact, SpinType 0, 98% lie, 92 yards from the pin and 2.1 yards uphill. The wind was 2 m, mostly to the right (menu 82 degrees). The aim was about 1.03 grid spaces (3.1 m) left of the pin. The simulation covers the 27 fairway spots that fit for each of the two pin markers that fit:
</li></ul>
<table>
<tr><td>recorded</td><td>lands at 86.41-86.57 yards, about 0.34 spaces left, then reaches the edge of the cup</td></tr>
<tr><td>simulated</td><td>lands at 86.66-87.09 yards, 0.21-0.32 spaces left, then is 0.34 m left to 0.48 m right of the pin when it's level with it</td></tr>
</table>
<p class="line" style="margin-left:1em">So it lands about 0.1-0.7 yards long and up to 0.13 spaces (0.4 m) too far right. The real shot's random spread (up to about 0.05 spaces) and measuring errors could explain some of that. The wind direction comes from the menu angle, and its sign is likely, not confirmed. These numbers are from compare_hole1.py, which has no cup.</p>
<p class="line" style="margin-left:1em">With the cup added, its finish can be compared too (see "With the cup" below).</p>
<ul>
<li>Every spot that fits is flat, so the slope step (0x584080) doesn't explain the gap.
</li>
<li>With fairway test ground, it lands at 87.5-87.9 yards, which is further off. That fits the green test ground the code uses here, but one shot doesn't prove it.
</li>
<li>This tests a no-spin shot in wind. Strong backspin still hasn't been checked in play.
</li></ul>
<ul>
<li>Set-up: 9I, exact impact, 100% lie on flat fairway (lie 3), sunny, aimed at the main pin marker. The pin is 118.5 yards away and 2.16 yards up. Louise uses the Big Air Special club and Infinity ball. Ratchet uses the Standard club and ball. Max loyalty is assumed for him, and the Standard club's values are the same for every class. The power step is the one from 47 to 56 that stops nearest the pin's distance. With no wind:
</li></ul>
<table>
<tr><td></td><td></td><td>power</td><td>spin</td><td>top</td><td>lands</td><td>stops</td><td>stops to the right</td></tr>
<tr><td>Louise</td><td>no spin</td><td>49/56</td><td>0</td><td>20.8 m</td><td>110.6 y</td><td>118.9 y</td><td>0.93 m</td></tr>
<tr><td>Louise</td><td>normal backspin</td><td>49/56</td><td>+7</td><td>23.8 m</td><td>113.9 y</td><td>118.2 y</td><td>2.41 m</td></tr>
<tr><td>Louise</td><td>super backspin</td><td>49/56</td><td>+10</td><td>24.7 m</td><td>116.5 y</td><td>118.4 y</td><td>3.24 m</td></tr>
<tr><td>Ratchet</td><td>no spin</td><td>51/56</td><td>0</td><td>18.5 m</td><td>108.1 y</td><td>118.0 y</td><td>1.35 m</td></tr>
<tr><td>Ratchet</td><td>normal backspin</td><td>51/56</td><td>+6</td><td>20.4 m</td><td>110.1 y</td><td>118.3 y</td><td>2.92 m</td></tr>
<tr><td>Ratchet</td><td>super backspin</td><td>52/56</td><td>+8</td><td>21.6 m</td><td>115.1 y</td><td>119.4 y</td><td>2.64 m</td></tr>
<tr><td>Ratchet</td><td>super + 0x40</td><td>52/56</td><td>+10</td><td>22.1 m</td><td>117.0 y</td><td>119.6 y</td><td>3.25 m</td></tr>
</table>
<p class="line" style="margin-left:1em">Louise's super backspin is already +10, so adding flag 0x40 doesn't change her result.</p>
<ul>
<li>Wind on its own. The drift is for 1 m/s blowing left, compared with no wind. The last column is the wind that cancels aiming 1.524 m or 4.572 m to the right, so the ball stops as far to the side as it would with no wind, aimed at the pin:
</li></ul>
<table>
<tr><td></td><td></td><td>drift at landing</td><td>drift at stop</td><td>wind for lines 1 / 2</td></tr>
<tr><td>Louise</td><td>no spin</td><td>1.24 m</td><td>1.45 m</td><td>0.91 / 2.75 m/s</td></tr>
<tr><td>Louise</td><td>super backspin</td><td>2.47 m</td><td>3.12 m</td><td>0.52 / 1.57 m/s</td></tr>
<tr><td>Ratchet</td><td>super backspin</td><td>1.93 m</td><td>2.20 m</td><td>0.66 / 1.99 m/s</td></tr>
<tr><td>Ratchet</td><td>super + 0x40</td><td>2.16 m</td><td>2.90 m</td><td>0.60 / 1.79 m/s</td></tr>
</table>
<p class="line" style="margin-left:1em">A player's estimate for super backspin with flag 0x40 is 0.5 / 1.5 m/s. Louise's numbers are within about 5% of that. Counting only the drift up to the landing gave winds about 20% too high. The ball keeps moving sideways after it lands. Their golfer, gear and distance weren't recorded.</p>
<ul>
<li>The slope is separate. On the height map, the green falls about 2% to the right at the main pin marker, as you face it from this spot. That moves Louise's super backspin shot 3.24 m right with no wind. If the wind blows left, against the slope, it takes 1.57 / 2.62 m/s for a shot aimed at line 1 / 2 (to the right) to stop in line with the pin. So on this green, 0.5 / 1.5 only covers the wind. A backspin ball can also pass the hole before it stops, and these results don't include the cup.
</li>
<li>Not simulated in these tables: the cup, random spread, the other [main] effects, sidespin, trees and other objects. "With the cup" below adds the cup, flagstick and [main] effects.<br>
The height map has one point every 1.28 m, so it can miss small bumps. Results that land or roll past the green aren't reliable. Which pin position a round uses wasn't checked. Wind changes the bounces and roll too, so drift at the stop isn't exactly in proportion to the wind.
</li>
<li>Before the spin steps, the two golfers' launch angles are close, and Louise's isn't higher. Her spin stat then raises hers by 12.5%, while Ratchet's 1.00 doesn't change his. So spin explains why she flies higher here (see the next section).
</li></ul>

### With the Cup: Mt. Sakura Hole 1

<p class="art">Simulated</p>

<p>xb-tools\cup_hole1.py adds the cup and flagstick, and runs the game's real-shot code ([main]). The ball is checked against them with the game's own collision test (0x238C00). The green near the pin is a flat, sloping plane with the cup cut out. The pole is always included in the hole 1 shots, but not the flag's cloth.</p>
<ul>
<li>Flat-green putt test, without the flagstick. The speed is measured just before the cup's edge:
</li></ul>
<table>
<tr><td>through the middle</td><td>drops in at 2.07 m/s, but not at 2.63</td></tr>
<tr><td>3 cm off the middle</td><td>drops in at 1.36 m/s, but not at 2.63. At 2.07, it depends on the wall code</td></tr>
<tr><td>6 cm off the middle</td><td>drops in at 1.36 m/s, but not at 2.07</td></tr>
</table>
<p class="line" style="margin-left:1em">The cup wall's surface code isn't known, so 14 and 4 were tried. Only one of the 24 putts changed. These speeds haven't been tested in play.</p>
<ul>
<li>The recorded 9I shots (50/56, no spin, 1 m/s wind from the right). The real aims aren't known, so aims from 1.5 m left to 1.45 m right of the pin were tried, 5 cm apart:
</li></ul>
<table>
<tr><td>98% lie</td><td>recorded: went in. Simulated: goes in with 5 of the 60 aims, all 0.70-0.95 m right</td></tr>
<tr><td>100% lie</td><td>recorded: stopped 7.2 ft away at 120.29 yards. Simulated with those same aims: stops 7.4 ft away at 120.36 yards</td></tr>
</table>
<p class="line" style="margin-left:1em">So the same aim fits both results. It's still a narrow range: aiming 0.75 m right, the 98% shot stops 0.9 ft away. The two real shots may not have used the same aim.</p>
<ul>
<li>The recorded SW shot lipped out, stopping 1.4 ft away at 91.89 yards. The simulation used the 27 spots for each of the two possible pins. At each spot, it moved the aim by up to 12 cm at the pin to allow for random spread and measuring errors. Simulated lip-outs (the rolling ball's centre came within 7.5 cm of the cup's centre, but the ball didn't go in):
</li></ul>
<table>
<tr><td>main pin marker</td><td>stop 1.3-3.9 ft away, at 91.5-92.2 yards</td></tr>
<tr><td>other pin marker</td><td>stop 1.0-5.7 ft away, at 91.7-93.6 yards</td></tr>
</table>
<p class="line" style="margin-left:1em">With the first set of surface codes, 10 of the 135 main-pin shots lipped out, 24 went in and 101 missed. So this shows the result is possible, but doesn't prove the exact shot. Changing the wall or pole code, or taking out the pole, changed each pin's totals by at most one shot, between going in and lipping out.</p>
<ul>
<li>None of these three shots had backspin, so none of this tests strong backspin.
</li></ul>

<p>Chip-in aims (simulated, not tested in play)</p>
<ul>
<li>For Louise's aims and chances, see "CHIP-IN CHANCES" in <a href="../../guides/discoveries/ai-shots-and-the-grid/">AI Shots, the Grid, Wind and Impact</a>. They include the cup, flagstick, random spread and lie roll. They replace the earlier chances here, which only used a 100% lie.
</li>
<li>All 11 of those aims were retested with separate test code and new random shots: 280 for a single note and 280 for flag 0x80 (double note or G clef), from 118 to 119 yards. Of the 22 chances, 20 agreed within 2 standard errors. Both tests use the same simulation, so this can't find mistakes in the simulation itself.
</li>
<li>The two that didn't agree were both for super backspin at 50/56, aimed 0.50 spaces right, in a 1 m/s southwest wind. With 1,680 more shots for each kind, the chances were about 5% for a single note and 14% for 0x80. With distances every 0.05 yards, 0x80 was 15.2%. Every 0.1 yards, it was 12.6%, partly because that tests 118 and 119 yards more often, and 0x80 rarely goes in there. Use about 5% and 14% for this aim, not the 3% and 16% from the first retest.
</li>
<li>Flag 0x80 makes a big difference. In the first retest of those 11 aims, it had at least twice the single note's chance for all but one, where it was nearly twice. That's because it always rolls the maximum lie and has half the spread of a single note. It still doesn't guarantee a chip-in.
</li>
<li>Ratchet hasn't been tested with the random lie roll. At a 100% lie from 118.5 yards, using the set-up in the Louise and Ratchet section, his super + 0x40 shots go in with these aims (m, + = right):
</li></ul>
<table>
<tr><td>51/56</td><td>no wind</td><td>-2.84 to -2.78 and -1.49 to -1.43</td></tr>
<tr><td></td><td>1 m/s SW</td><td>-1.22 to -1.19 and -0.77 to -0.71</td></tr>
<tr><td>52/56</td><td>no wind</td><td>-0.50</td></tr>
<tr><td></td><td>1 m/s SW</td><td>-1.16 to -1.01, +0.79 and +0.82</td></tr>
</table>
<p class="line" style="margin-left:1em">Aims from -6.5 to +2.47 m were tried 3 cm apart. Farther right, from +2.5 to +6.4 m, aims were tried 10 cm apart. None went in, and no ball came within 1.6 m of the cup's centre. Chances aren't given for him, because the random lie roll could change which aims work.</p>
<ul>
<li>There are two main ways in: spinning back into the cup, or going in on the way forward, usually after hitting the flagstick. One power step can change the aim a lot, so an aim that makes the ball STOP at the pin's distance isn't always the best one for a chip-in.
</li>
<li>First line on the right in southwest wind: a player aims there on this hole. With a 100% lie, the code fits that aim for one set-up: Louise, 50/56, super backspin, 118.5 yards and a 1 m/s southwest wind at 45 degrees. It isn't a reliable aim (see the chances above). Testing aims 1 cm apart,<br>
the ones that go in are between 1.50 and 1.55 m right, and the line is 1.524 m right. After one bounce, the ball hits the flagstick about 0.73 m up and drops in.
<ul>
<li>It still goes in with each of three random seeds, four pole codes and two wall codes that were tried, each changed on its own. Four to six of the 45 aims go in each time. Without the pole, none do.
</li>
<li>It depends on the distance. From 117.5 to 119 yards, aims that go in range from 1.72 m right (117.5) to 1.36 m right (119). At 119.5 yards, 1.16-1.20 m right works, and so do some aims to the left. These aims were tried 4 cm apart.
</li>
<li>It depends on the wind too. With the wind 10 degrees closer to the crosswind, 1.88 m right works. With it 10 degrees closer to a headwind, 1.12 m does. Again, aims were tried 4 cm apart.
</li>
<li>The player's power, distance, pin and exact wind weren't recorded, so this could be a coincidence. An in-play test is needed. At 49/56, the aims that go in are 0.61 and 0.67 m right, not at the line.
</li></ul>
</li></ul>

### The Trajectory Shown for Each Golfer

<p class="art">OFFMN.BIN 0x572630-0x5727D0</p>

<p class="line">This code adds the golfer, club and ball spin values to choose one of three trajectory pictures:</p>
<table>
<tr><td>1.15 or more</td><td>first picture, probably high</td></tr>
<tr><td>between 0.95 and 1.15</td><td>second picture, probably medium</td></tr>
<tr><td>0.95 or less</td><td>third picture, probably low</td></tr>
</table>
<p class="line">The picture order wasn't checked by eye, but a player's high for Louise and medium for Ratchet fit it. By the golfers' own spin values, without gear:</p>
<table>
<tr><td>1.15 or more</td><td>Emma, Brad, Mel, T-Bone, Lin, Louise, Jak</td></tr>
<tr><td>between the two</td><td>Phoebe, Sam, Misaki, Regis, Falcon, Renee, Tiffany, Kamala, Toni, Hubert, Ratchet</td></tr>
<tr><td>0.95 or less</td><td>Mike, Chaos, Maya, Z, Allan, Zeus</td></tr>
</table>
<ul>
<li>So the trajectory shown and the launch angle both come from spin. But the launch angle has no groups: it changes gradually with the spin total, and it also depends on the golfer's distance and the shot.
</li>
<li>The club and ball are optional in this code. Without them, it uses the Standard club and ball, which add nothing. That could be why [JP] saw no change with gear, but which screens pass them wasn't traced.
</li></ul>

### Bouncing and Rolling

<p>When the ball lands:</p>
<ul>
<li>Bounce: its speed into the ground is reversed and multiplied by 0.6 x surface column 7 (bounciness). On the first landing it's also x 0.8. If its backspin is 7 or more, another x 1.2 can apply; when that stops applying isn't decoded.
</li>
<li>Friction: its speed along the ground drops by (impact speed x 0.14 / surface column 6). If that's more than it has left, its speed along the ground becomes zero. So a higher column 6 means a more slippery surface.
</li>
<li>One weather group makes friction x 1.2 and another x 1.4. These are probably wet weather. Which weather is which isn't confirmed.
</li>
<li>After 8, 16 and 24 bounces, the ball bounces less and friction rises.
</li>
<li>The worst bunker type (surface 15) skips this calculation.
</li>
<li>Spin on landing: backspin pushes the ball by spin x 0.0017, or x 0.0037 when it's 7 or more. This is back towards the golfer (confirmed by running the game's code). Topspin gives no push here and is cut to 30%.
</li>
<li>Once the ball's speed into the ground is 0.011 m per frame or less, it starts rolling.
</li></ul>

## Rolling and the Cup

<p>All of this was read from the code. None of it has been tested in play. The game runs the simulation with a flag (0x6CD964) on or off. A set-up pass always has it on. The main pass has it off in 4 of the 5 places that start a simulation, and that's the one that appears to record the shot. Effects marked [main] only happen with the flag off, so they should affect real shots but not the set-up pass.</p>

<p>Friction</p>
<ul>
<li>Each frame, the speed along the ground drops by friction x the speed into the ground. Friction is 0.14 / surface column 6, before the changes below. If the drop is as much as the speed that's left, the speed along the ground becomes zero for that frame.
</li>
<li>The green's column 6 is 1.2. With the putter, 0.15 is added on the green (1.35), so putts roll with about 11% less friction than other shots.
</li>
<li>The two weather groups (x 1.2 and x 1.4) and the bounce-count changes above also apply to rolling.
</li>
<li>Downhill putts are partly random [main]. While a putt rolls downhill on the green, this is also added to column 6:<br>
80 x downward speed (m per frame) x random 0 to 1<br>
The random number starts at 0. It's re-rolled on frames divisible by 60 (once a second) if the ball is rolling downhill at that moment. So the same downhill putt can roll differently each time.
</li>
<li>On surfaces 1 and 3-7 and 19 (not the green), rolling downhill raises friction: x (1 + 3 x slope), where slope is the sine of the downhill angle.
</li>
<li>Running out of time [main]: the game has a frame limit of 1,200 (20 seconds), or 1,800 (30 seconds) when one game value (0x51BC91) is 7. In the last 180 frames, rolling friction rises steadily to double. This probably makes sure the ball stops in time.
</li>
<li>At the frame limit, the ball stops if the last contact it stored was on ground less than 45 degrees steep. If it was on steeper ground, or there isn't one, it can keep moving until twice the limit (0x5505E8-0x550674).
</li>
<li>A ball more than 1 m below the course's lowest point is stopped too (0x5505A4-0x5505E0).
</li>
<li>Random braking [main]: from frame 540 (9 seconds), a ball rolling down a slope steeper than 5 degrees can be braked hard. The chance is 1 in 90 per frame on surfaces 3-6 and 1 in 30 on others. It's never on surfaces 1 or 2 (2 is the green), or when that game value is 7. Other checks must also pass, and they aren't all decoded.
</li></ul>

<p>Stopping</p>
<ul>
<li>The ball stops after 10 frames in a row of moving less than 0.0003 m, as long as its vertical spin is under 1 and another check passes.
</li>
<li>[main] With those same two conditions, it also stops after about a second (61 frames) of staying within 5 mm of one spot.
</li></ul>

<p>The cup</p>
<ul>
<li>The code fits a ball radius of 2.5 cm and a cup radius of 7 cm. Real ones are about 2.1 and 5.4 cm, so both are bigger than in real golf, and the cup by more.
</li>
<li>The cup is a real hole. When the course loads, the game cuts it out of the green's collision mesh (SYSTEM.BIN 0x2EA150 calls GAME.BIN 0x570BE0, which calls 0x570CB0). So the ball drops in through normal collisions, helped by the rim rule below. The four cup models for Mt. Sakura's seasons (CUP010-CUP013) all have 32 sides, a 7 cm radius and a flat bottom 14 cm down. How the game joins the model to the cut wasn't fully traced.
</li>
<li>Cup size (0x55A390-0x55A404 and 0x55BDF0-0x55BE18): it's normally 7 cm. If the game value at 0x51BCE4 is on, the radius is 1.857 times bigger (13 cm). This is the Big Cup rule. In mode 7, it can be 55.7 cm, or that multiplied by another value. Which game settings these are wasn't checked.
</li>
<li>How the game decides a ball is holed (0x550364-0x55058C): after the ball stops, the game checks what's under it. It's marked as holed if it's on surface 19 (collision code 14), less than one cup radius from the centre. The very edge, within 1 cm either side of the radius, counts as green instead. In the simulation, every ball that ended up in the cup in the putt test below was marked as holed.
</li>
<li>The flagstick can be hit unless the ball is played from the green (lie 2). In mode 7, it can always be hit (0x55F77C-0x55F7A8). Course 10's pin model has a pole with a 7 mm radius, 2.14 m tall. It's placed at the cup's bottom. After a hit, ground friction is doubled and the bounce is halved, unless the backspin state (+288) is above 0 (0x54D0E8-0x54D144). Surface code 26 doesn't get this rule, and is probably the flag's cloth.
</li>
<li>Wind can blow a ball into the cup [main] (0x54AC00-0x54AD18, 0x54FE7C-0x54FEE8 and 0x55014C-0x55023C). It needs wind, and a ball rolling on the green within 10 cm of the cup's edge, but outside it.
<ul>
<li>The ball must have moved less than 0.3 mm per frame for at least 6 frames, with its vertical spin under 1.
</li>
<li>The wind must be blowing within 40 degrees of the direction to the cup.
</li>
<li>The green must slope down towards the cup at the ball.
</li></ul>
</li></ul>
<p class="line" style="margin-left:1em">If so, the ball's speed rises by 1/3000 m per frame, every frame, in the wind's direction. It lasts for a set number of frames, chosen at random before the shot (about 25 to 60), while the ball stays in that area. The wind's strength doesn't change the push. An effect or sound can also start. None of this has been tested in play.</p>
<ul>
<li>The rim turns the ball [main]. This applies to a ball rolling near the cup's height, 5.75 to 10 cm from the centre, if its direction is within 140 degrees of the centre. Each frame, its direction is turned by up to 10.5 degrees. The turn is probably towards the cup: the circling limit below only makes sense that way.
</li>
<li>Circling the cup (music-note flag 0x100) [main]: if a ball with this flag reaches the rim below 0.06 m per frame (3.6 m/s), it starts circling.
<ul>
<li>The turn is limited by the angle of a line just touching the cup's edge, so the ball should run around the rim instead of being steered straight in.
</li>
<li>One sound is triggered early on, then another repeats, more often when the ball is faster.
</li>
<li>From frame 60 of circling, there's a 1 in 150 chance per frame that the circling ends. Normal rim turning can then take over. The circling also ends if the ball's direction gets more than 140 degrees from the centre while it's in the rim area.
</li></ul>
</li></ul>
<p class="line" style="margin-left:1em">This is the effect we found for the flag. It seems to be for show: we found no improvement to aim or power, and it doesn't guarantee the ball drops. Computer-player code also tests the flag (0x588A3C and 0x589504), but that hasn't been decoded.</p>

<p>A cup assist that can't trigger [main]</p>
<ul>
<li>The code has a hidden assist for a ball rolling on the green within 25 cm of the cup. Friction would be multiplied by (distance / 25 cm) squared, so slow balls would keep rolling towards the hole.
</li>
<li>It only triggers if a direction check is above 0.86. That would be about 31 degrees if it compared directions only, but the code never removes the distance and speed from the numbers. From 25 cm away, the ball would have to roll at more than 3.4 m per frame (about 206 m/s). From closer, it would have to be even faster. So the assist can't trigger in normal play. It looks like a bug, but we can't tell if it was left that way on purpose.
</li></ul>

## Putting

<div class="pictures"><figure><img src="../../assets/img/shots/putting-grid.webp" alt="Jak putting on a green with a grid on it" loading="lazy"><figcaption>A 4.6 ft putt. The putting meter is purple.</figcaption></figure></div>

<ul>
<li>Putts skip the control spread and timing error code completely (0x5854C8 jumps to 0x585FFC), so neither one moves a putt off line. Bad impact and the golfer's control don't change its direction there. In the code read so far, the random parts are downhill friction, the random braking off the green, and how long a circling ball stays on the rim. Other steps haven't been ruled out.
</li>
<li>The putter's basic range is 30.48 m (100 ft). Other putter modes use 42.67 m (140 ft), 21.34 m (70 ft) and 12.19 m (40 ft).
</li>
<li>Launch speed = 7.89 m/s x (range / 100 ft) x (8% + 92% x launch power). This launch power isn't your meter power. The game works it out first, using test shots (see "How the game picks the launch power").
</li>
<li>Check: at launch power 1, the game's own code rolls a flat 100 ft putt 30.26 m. The game's target is 30.78 m, so its power search would choose a little more power. An earlier check by hand got 30.69 m, so it was slightly off. That check follows.
</li>
<li>Earlier check by hand: a full-power flat putt with the 100 ft range, simulated frame by frame using the green's putting friction, rolls 30.69 m. It doesn't replace the result above, and neither has been compared with a putt in the game.
</li>
<li>In the main pass, a putt's launch angle also gets an angle worked out from another direction. This is probably the slope under the ball, so the putt follows the ground.
</li></ul>

### How the Game Picks the Launch Power

<p class="art">GAME.BIN 0x5838A4-0x583C58</p>

<ul>
<li>Before the real shot, the game normally runs test shots with no wind (this is the set-up pass above):
<ol>
<li value="1">Target distance = the club's range in this shot mode x power + 0.3 m. Golfer, club and ball power are already part of the range, except for the putter. The power here already includes the lie percentage.
</li>
<li value="2">It runs a test shot until the ball stops, including bounce, roll and backspin, then measures how far it ended up in a straight line along the ground (0x583A28-0x583A78). If that's within 0.1% of the target, it stops. Test shots use flat ground at height 0 (0x5527D0). It's green (surface code 4), unless the pin is at least 20 yards past the club's Power mode range. Then it's fairway (code 1). The pin distance is at 0x6CD984 (0x5837D4-0x583814).
</li>
<li value="3">If not, it adjusts the launch power and tries again, up to 20 times. It scales the power at first. Once it has one shot that's too short and one that's too long, it picks a power between them. If none is within 0.1%, it uses the closer of its saved short and long shots.
</li></ol>
</li>
<li>So, in the test shots, distance follows power directly: 50% power aims for half the range (plus 0.3 m). This also applies to putts, even though a putt's roll depends on speed squared. Wind, slopes and the lie can change where the real shot ends up.
</li>
<li>Full Power (shot mode 2) adds its random distance to the range before step 1 multiplies it by power (0x5838C0-0x583968). It's rolled once per simulated shot, before the test shots, so they all aim for the same target. See "Full Power" below.<br>
The TRAJECTORY test setting (0x6CD963) skips this step and the test shots while a certain button is held (0x583880-0x583898).
</li></ul>

### Surfaces

<p class="art">GAME.BIN 0x687C30, 36 types, 12 values each, numbered from 0</p>

<table>
<tr><td>column 3</td><td>how much vertical spin the lie keeps (0x584C4C-0x584C7C)</td></tr>
<tr><td>column 4</td><td>how much sidespin the lie keeps</td></tr>
<tr><td>column 5</td><td>how much shots stray (higher is worse)</td></tr>
<tr><td>column 6</td><td>how slippery it is when the ball lands or rolls</td></tr>
<tr><td>column 7</td><td>how bouncy it is</td></tr>
<tr><td>column 9</td><td>meter length: 0 = 56 steps, 1 = 48, 2 = 40 (see "How long the meter is")</td></tr>
</table>
<p>Surface 2 is the green, 8-11 use the golfer's rough rating and 12-15 use their sand rating. Column 1 isn't decoded.</p>

## Power

<p>Full Power (GAME.BIN 0x5838C0-0x583968)</p>
<ul>
<li>The mode button goes from Normal to Power to Full Power (0x647504-0x647580). Full Power is only available with the driver. With other clubs, it goes from Power back to Normal.
</li>
<li>Both modes start by adding 10 yards to the normal distance. Full Power then adds a random 0 to 26 yards (23.774 m) and takes the 10 back off. Compared with a normal shot's target:
</li></ul>
<table>
<tr><td>Power</td><td>always +10 yards</td></tr>
<tr><td>Full Power</td><td>+0 to +26 yards, +13 on average</td></tr>
</table>
<p class="line" style="margin-left:1em">This is before power and the lie percentage, which multiply the whole distance, bonus included.</p>
<ul>
<li>Every amount from 0 to 26 is about equally likely, and it isn't rounded to whole yards. So at the same power and lie percentage, Full Power's target is:<br>
shorter than Power's about 38% of the time (10 / 26), by up to 10 yards<br>
longer about 62% of the time (16 / 26), by up to 16 yards<br>
3 yards longer on average<br>
It's never shorter than a normal shot's target. Wind, slopes and spin can still change where the ball ends up.
</li>
<li>The golfer, the ball and the impact don't change this roll. It's added after the 1.22 power limit, so that limit doesn't cut it. Full Power also has more random control spread than Power (x 1.3, not x 1.1).
</li>
<li>Tested by [JP] with two golfers (10 Power and 100 Full Power shots each, counting only pink-zone hits with a 100% lie). [JP] estimated 0 to 25 yards; the code says 0 to 26.
<ul>
<li>The longest Full Power shots went 16.3 and 16.1 yards past the Power average. With 100 shots, 26 yards predicts about 15.8 and 25 yards about 14.8, so 26 fits better.
</li>
<li>Full Power averaged 2.0 and 1.4 yards more than Power, less than the 3.0 predicted. Chance alone would give gaps that low about 9% and 1.5% of the time, so this part isn't a close match. These odds don't count the spread in the Power shots. The tests were on the Japanese version, and this one hasn't been tested.
</li></ul>
</li></ul>

<p class="line">The game keeps a "power attribute" for every shot. It notes whether you stopped the cursor exactly at 100% (full power) or within 3 steps of the top. See "How long the meter is" for how steps become a power percentage. The final power and the impact error then go into the</p>
<p>ball flight.</p>

## Golfer Stats on the Disc

<p class="line">SYSTEM.BIN holds a 32-byte record per golfer at address 0x363110. Every golfer's real values are in <a href="../../game/golfers/#exact-numbers">golfer stats (raw).csv</a>. Matched against the in-game grades and the character-select screen:</p>
<table>
<tr><td>Power</td><td>a multiplier. Driver distance with the standard club and ball is exactly 230 yards x power: Emma 0.98 = 225y, Jak 1.17 = 269y. This matches all 24 golfers. Other clubs get 80% of the effect (see "Club distances").</td></tr>
<tr><td>Control</td><td>a spread multiplier, lower = straighter. Rank A = 0.6, B = 0.7-0.9, C = 0.95-1.15, D = 1.3. This is what the yellow spread bar shows.</td></tr>
<tr><td>Impact</td><td>a multiplier, 0.75 (rank E) to 1.25 (rank A). This is what sizes the impact zones.</td></tr>
<tr><td>Spin</td><td>a multiplier, 0.90 (rank D) to 1.20 (rank A)</td></tr>
<tr><td>Curve</td><td>a multiplier: golfers good at curve are 1.2 (Brad, Regis, Lin) and bad ones are 0.6-0.8 (Sam, Louise, Jak)</td></tr>
<tr><td>Shot shape</td><td>+1 draw (e.g. Mike), -1 fade (e.g. Jak), 0 straight</td></tr>
<tr><td>Conditions</td><td>rough, sand, rain, approach: each +1 (good), 0 or -1 (bad)</td></tr>
<tr><td>Power shots</td><td>the base number of power shots. Full loyalty adds exactly 4: Chaos and Z have 15 -&gt; 19, Emma, Regis, Toni and Hubert 8 -&gt; 12, matching what players have counted in-game.</td></tr>
</table>
<p class="line" style="margin-left:1em">Four small values (0-2) at the end. Their purpose isn't known, and the launch code doesn't read them. GAME.BIN reads three of them near computer-player code (0x5880A0, 0x588120 and 0x588970). They aren't trajectory: Louise and Ratchet have the same four values.</p>

<p class="line">Clubs (address 0x363470, with B-class, A-class and Special versions) and balls (0x363770) have power, control, impact, spin and curve values that are added to the golfer's. They're all in</p>
<p><a href="../../game/items/#club-and-ball-numbers">club and ball stats.csv</a>. For control, minus means straighter.</p>

### Hidden Stat Levels

<p class="line">[JP] lists each stat as a hidden level. They turn out to be the disc's values in another form:</p>
<table>
<tr><td>Power</td><td>level = (value - 0.92) / 0.01</td><td>only 2 to 30 count (0.94 to 1.22)</td></tr>
<tr><td>Impact</td><td>level = (value - 0.65) / 0.025</td><td>2 is the lowest that counts (0.7)</td></tr>
<tr><td>Control</td><td>level = (1.65 - value) / 0.05</td><td>higher = straighter</td></tr>
<tr><td>Spin</td><td>level = (value - 0.80) / 0.05</td><td></td></tr>
<tr><td>Curve</td><td>level = (value - 0.50) / 0.10</td><td></td></tr>
</table>
<ul>
<li>With these, 17 of the 24 golfers here match a golfer on [JP] exactly in all five stats. The other 7 don't: Allan, T-Bone, Louise, Zeus, Hubert, Ratchet and Jak. Rosters and some stats differ between versions, so use <a href="../../game/golfers/#exact-numbers">golfer stats (raw).csv</a> for this version, not the site's golfer table.
</li>
<li>The site's gear changes match the Special clubs and the balls here. Its -3 impact for the 100t Hammer would be -0.075, but the disc says -0.07. The Beginners ball's +3 is +0.07 in the same way.
</li>
<li>Shown driver distances are 230 x power, rounded to the nearest yard. Exact halves go down (241.5 shows as 241). [JP] says they're cut off, but rounding fits its whole table. Each 0.01 of power is an even 2.3 yards, and only the rounding makes it look like 2 or 3.
</li>
<li>[JP] noticed the impact zones shrink most from level 13 to 12 and from 6 to 5. The formula above agrees on some of this: off the tee, the driver's pink zone goes from 3 frames to 2 at 13 to 12, and several clubs' zones shrink at 6 to 5. But [JP] also saw the driver shrink on the fairway at 13 to 12, and the formula doesn't for the best fairway lie.
</li></ul>

<p>Loyalty goes by how often you've used a character: 5 times for half and 10 for full, as players had counted. Half loyalty gives +2 power shots and -0.05 control. Full gives +4 and -0.10.</p>

## Reading the Club Debug Screen

<p class="line">TCRF's "Enable Club Debug Info" code (006BAB01 00000001) shows these values. A player used it, and all five of their shot screenshots match the Power Atr and Zone Atr code (GAME.BIN 0x648588-0x648718). SpinType, Power Atr and Zone Atr are in hexadecimal. Each one is made of flags added together.</p>
<table>
<tr><td>Power Atr</td><td>1 = power graded, 2 = exactly full power, 10 = within 3 steps of full (so on a 56-step meter, 56 steps shows 13, 55 shows 11 and 52 shows 1)</td></tr>
<tr><td>Zone Atr</td><td>1 = inner zone, 2 = outer zone, 4 = outside both zones, 8 = exact impact (so an exact impact in the inner zone shows 9)</td></tr>
<tr><td>Gap</td><td>Gap Unit / 7. Gap Unit is the frames off, and a negative number is early.</td></tr>
<tr><td>SpinType</td><td>see <a href="../../guides/discoveries/developer-menu/">Reset Buttons and Developer Menu</a> for every flag</td></tr>
</table>
<p>The code also has Power Atr flags 4 and 8 for a cursor past full power, but what they're for isn't known. Two things aren't explained: Inpact is 0 in two of the screenshots, and Power is sometimes about 0.00001 higher than Power Unit / 56. The 5W shows as "2I" (see "Club distances").</p>

## No-Backspin Rule

<p>One Stage Trial (World Star) doesn't allow backspin. After working out the shot's spin flags, the game checks for this rule (0x10). If the shot has the backspin flag (0x2), the game clears it, along with flags 0x20 and 0x40 (GAME.BIN 0x648978-0x6489A0). 0x20 is probably super spin. 0x40 isn't decoded. Computer-player code also checks the rule (0x588080). This hasn't been tested in play.</p>

## Not Known Yet

<ul>
<li>Which surface each number is, apart from the green and the rough and sand groups.
</li>
<li>The surface codes of the cup's wall and the flagstick, and how the cup model is joined to the cut green.
</li>
<li>What a "flat green" flag (0x6CD9CB) is for. It comes from a per-player value (+2037). When it's on, and the ball is on the green more than 9.5 cm from the cup's centre, gravity pulls straight into the green. The slope then wouldn't pull on the ball.
</li>
<li>Which pictures go with the impact icon numbers. The single note, double note, G clef and skull are likely matches. The outer zone's picture isn't known.
</li>
<li>When the bonus club is turned off, and whether it carries over between holes.
</li>
<li>Some of the steps that scale vertical spin.
</li></ul>
