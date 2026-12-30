# Points and Water Bounces


<p class="in-short"><strong>In short:</strong> The longer the chip-in, the more points it's worth, up to 300 from 260 yards or more. It has to be for birdie or better. Each water bounce is worth more than the last, up to 80.</p>
<p class="line"><b class="mark sure">Confirmed in code</b> (GAME.BIN), except where marked. 0x60DEA0 and 0x60CCE0 choose the awards, and 0x60DC40 adds the points. "<b class="mark sure">Confirmed in play</b>" totals came from an emulator running the real game. The other awards are <b class="mark maybe">Untested</b> in play.</p>

<ul>
<li>Points are added to the round's total at 0x5127D8 (888 bytes apart for each player) and to a second total at 0x512840. The limit for both is -9,999 to 999,999. Stage Trial 6's 2,800-point check uses the first total.
</li>
<li>This function skips an award if 12 are already listed. In VS Mode (0x51BC91 = 4), it skips CPU players' awards unless flag 8 or the byte at 0x51BCA0 is set.
</li></ul>

## Score, When the Ball Goes In

<table>
<tr><td>Hole-in-one (any par)</td><td>400</td></tr>
<tr><td>Double eagle (3 under par)</td><td>500</td></tr>
<tr><td>Eagle</td><td>300</td></tr>
<tr><td>Birdie</td><td>200</td></tr>
<tr><td>Par</td><td>100</td></tr>
</table>
<ul>
<li>A hole-in-one only gets the 400 for the score. It doesn't also get the double eagle, eagle or chip-in points. It can still get Hit the Pin, Hit the Flag and the other bonuses below.
</li></ul>

<table>
<tr><td>CHIP-INS</td><td>Not an ace, with the putter, or from the green</td></tr>
<tr><td>For birdie or better</td><td>40 + the distance to the pin in yards, from 50 to 300</td></tr>
<tr><td>For par or worse</td><td>50</td></tr>
</table>
<ul>
<li>The distance is measured flat (ignoring height), from the ball to the pin before the shot (0x55E700). The total is rounded down. 260 yards or more earns the full 300.
</li>
<li><b class="mark sure">Confirmed in play</b> (Mt. Sakura hole 1). In all 3 tests, the tee shot got 20 (Fairway Hit), and the second shot got 300 (eagle), its chip-in points and a 20-point bonus (<b class="mark maybe">Likely</b> Homing Ball):
</li></ul>
<table>
<tr><th>Second shot</th><th>Chip-in</th><th>Expected total</th><th>Game's total</th></tr>
<tr><td>227 yards</td><td>266</td><td>606</td><td>606</td></tr>
<tr><td>171 yards</td><td>211</td><td>551</td><td>551</td></tr>
<tr><td>214 yards</td><td>253</td><td>593</td><td>593</td></tr>
</table>

## Tee and Green Shots

<table>
<tr><td>Fairway Hit</td><td>20</td><td>first shot on a par 4 or 5, not O.B., final surface 3-6</td></tr>
</table>
<p><strong>On the green from off it</strong> 50, 40, 30, 20 or 10, with at least 2 strokes left for par (the game's text</p>
<table>
<tr><td></td><td></td><td>says "Par Pace"). 50 is within 3 ft of the pin, 40 within 6, 30 within 9, 20 within 15, and 10 is farther away</td></tr>
<tr><td>Under-par opportunity</td><td>70</td><td>on the green in 1 on a par 4. It can be added to the award above</td></tr>
<tr><td></td><td>50</td><td>on the green in 1 or 2 on a par 5. It can be added to the award above</td></tr>
</table>
<table>
<tr><td>Long Putt</td><td>50 + 2 for each whole foot past 30, up to 100. The putt must go in from at least 10 m (32.8 ft)</td></tr>
</table>
<ul>
<li><b class="mark maybe">Likely</b>: "Par Pace" means on the green in regulation, so there are two putts left for par.
</li></ul>

## Bonuses

<table>
<tr><td>Hit the Pin</td><td>30</td><td>once per shot, if it hits the pin before it touches the green (<a href="../../../guides/discoveries/pin-flag-and-homing-shots/">Pin, Flag, Rising and Homing Shots</a>)</td></tr>
<tr><td>Hit the Flag</td><td>50</td><td>hole-out for birdie or better. It needs the ball's flag hit value (+369)</td></tr>
<tr><td>Homing Ball</td><td>20</td><td>at least 2 counted pole hits (+296). Needs backspin of +7 or more</td></tr>
<tr><td>Rising Ball</td><td>20</td><td>the ball rises up the pole (0x6CDA74). Needs super topspin (<a href="../../../guides/discoveries/pin-flag-and-homing-shots/">Pin, Flag, Rising and Homing Shots</a>)</td></tr>
<tr><td>Spiral Shot / Spiral Putt</td><td>20</td><td>hole-out with a spiral, which <b class="mark maybe">Likely</b> means the ball circled the cup</td></tr>
</table>
<ul>
<li>Homing Ball and Rising Ball don't need a hole-out. Spiral Shot is for other clubs, and Spiral Putt is for the putter.
</li></ul>

## Water Bounce Points

<p class="art">In the code: 0x60CD70</p>

<table>
<tr><th>Bounce number</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th></th></tr>
<tr><td>Points</td><td>20</td><td>40</td><td>60</td><td>80</td><td>80</td><td>five bounces = 280</td></tr>
</table>
<ul>
<li>Each bounce gets 20 times its number, up to 80. If the ball then goes in the water, "Bounce Failed..." is listed with 0 points. Its water penalty is separate. In the code read here, the bounce points aren't taken back.
</li></ul>

<table>
<tr><td>PENALTIES</td><td></td><td>The game uses only the first one that fits</td></tr>
<tr><td>O.B.</td><td>-60</td><td></td></tr>
<tr><td>Water hazard</td><td>-40</td><td></td></tr>
<tr><td>Unplayable</td><td>-60</td><td></td></tr>
<tr><td>Sand trap (12-15)</td><td>-20</td><td></td></tr>
</table>

## How Water Bounces Work

<p class="art">In the code: 0x54D960</p>

<ul>
<li>Each shot gets a bounce limit when the ball is set up (0x54AD20-0x54AEE0):
</li></ul>
<table>
<tr><td>Low skull shot</td><td></td><td>5</td></tr>
<tr><td>Other shots, by vertical spin</td><td>-10</td><td>5</td></tr>
<tr><td>(ball +172; topspin is negative)</td><td>-8 or -9</td><td>3 or 4</td></tr>
<tr><td></td><td>-7</td><td>2 or 3</td></tr>
<tr><td></td><td>-6</td><td>1 or 2</td></tr>
<tr><td></td><td>-1 to -5</td><td>0 or 1</td></tr>
<tr><td>Other normal shots</td><td></td><td>50% chance of 1, otherwise 0</td></tr>
<tr><td>Shot types 3-5</td><td></td><td>0</td></tr>
</table>
<ul>
<li>The limits with two values, and the 50% chance, use the shot's random state.
</li>
<li>On each water hit, the ball bounces if all of these are true:
<ul>
<li>it has bounced fewer times than its limit
</li>
<li>on the first bounce only, a random roll is under 0.8 (an 80% chance)
</li>
<li>it's moving at 7.2 m/s or faster
</li>
<li>its angle passes a check that uses 60 degrees. <b class="mark maybe">Likely</b> it has to be shallow enough, but the exact rule is <b class="mark open">Open</b>
</li></ul>
</li>
<li><b class="mark maybe">Untested</b> in play. Super topspin and ultra topspin (SpinTypes 21 and 61) reached limits of 2 and 5 in two tests each in the real game, but none of those balls hit water.
</li></ul>

<p>ALL THE SPIN TYPES A PLAYER CAN MAKE (0x6BAC50, 0x6489A4-0x648A78, 0x64906C-0x6491F8)</p>
<ul>
<li>The button table checks each direction separately. If you press diagonally, its vertical and sideways spins can be added together. For example, Up+Right at power and Down+Left at impact gives 36. With a fresh, hard Down press, it's 76.
</li>
<li>Trying every d-pad direction at power and impact with that table gives 45 SpinTypes, including skull shots. With the music-note flags (none, 80, or 80 and 100), that's 135.
</li>
<li>There's no ultra sidespin. Flag 40 is only added to super topspin or super backspin, by a fresh, hard Up or Down press. The strongest sidespin is super sidespin (14 or 18).
</li></ul>
