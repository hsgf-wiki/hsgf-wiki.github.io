# Pin, flag, rising and homing shots


<p class="in-short"><strong>In short:</strong> A rising ball needs super or ultra topspin, and a homing ball needs backspin of +7 or more. Regular backspin can reach +7 too. Homing isn't guaranteed. It aims with a random error, can bounce off the pole, and can reach the hole too fast for the cup to catch it. The slower it arrives, the better its chances.</p>
<p class="line"><b class="mark sure">Confirmed in code</b> (GAME.BIN, and SYSTEM.BIN at 0x2EA...-0x2EB...), except where marked. The key branches were checked again against the raw code. The sizes and chances come from an EMULATOR running the game's own code. Pin -&gt; rising -&gt; flag shots were also tested in an emulator running the real game. Players haven't tested any of this.</p>

<table>
<tr><td>THE PIN AND FLAG</td><td>MEASURED with the game's own collision test (0x2EB470)</td></tr>
<tr><td>Pole thickness</td><td>1.4 cm (0.046 ft, 0.55 in). It's round in all 8 directions tested. Hit type 24</td></tr>
<tr><td>Pole height</td><td>its top is about 2.04 m (6.7 ft) above the green. It starts at the cup's bottom, 14 cm</td></tr>
<tr><td></td><td>down</td></tr>
<tr><td>Ball radius</td><td>2.5 cm, so the ball touches the pole when its center is 3.2 cm (0.105 ft) from the</td></tr>
<tr><td></td><td>middle. To the ball, the pole acts 6.4 cm (0.21 ft) wide</td></tr>
<tr><td>Flag length</td><td>reaches about 37 cm (1.2 ft) from the pole's center. Hit type 26</td></tr>
<tr><td>Flag height</td><td>26 cm (0.85 ft), from 1.74 m (5.7 ft) to 2.00 m (6.6 ft) above the green</td></tr>
<tr><td>Flag thickness</td><td>none. Because of the ball's size, it can hit the flag while its center is up to 2.5</td></tr>
<tr><td></td><td>cm to either side</td></tr>
<tr><td>Displayed flag</td><td>91 x 64 cm in the model files. How it's scaled in the game wasn't checked</td></tr>
</table>
<ul>
<li>These were measured on Mt. Sakura hole 7. Other courses' pins haven't been measured.
</li>
<li>FLAG DIRECTION: the game turns the flag using the wind direction (0x6CDAB4) before each pin collision test (0x2EABF0). At all 8 wind directions tested, the flag was about 3 degrees from the wind's value. In a separate simulation, the ball was blown towards that value. So the flag points the way the wind is blowing. The code doesn't check the wind's speed, so this should also apply at 0.
</li>
<li>The pin can't be hit when you play from the green, except in mode 7, <b class="mark maybe">Likely</b> minigolf (0x55F77C-0x55F7A8).
</li></ul>

## Hit the pin: +30

<p class="art">In the code: 0x60CD28</p>

<ul>
<li>The game saves the first frame the ball touches each type of surface (0x5491C0). The bonus checks 0x6CD880, which is type 4, the green. It isn't given if the ball touched the green on an earlier frame.
</li>
<li>So the ball can't touch the green first. In the code, bouncing on fairway or rough before hitting the pin still counts. Types 15 and 16 are also the green surface, but the bonus only checks type 4. Where 15 and 16 are used is <b class="mark open">Open</b>.
</li></ul>

## Rising ball: +20

<p class="art">In the code: 0x54A90C, 0x54F010, 0x550C94</p>

<ul>
<li>Only super topspin can rise: topspin (1) + super (0x20) + exact impact. That sets 0x6CDA49 to 4, which lets the ball rise. Ultra topspin (61) and their combinations with sidespin work too, like 35, 39, 75 and 79.
</li>
<li>When a ball like this hits the pole:
<ol>
<li value="1">It stops, and its rising speed is set to 0.001 x (9 - vertical spin) m per frame. That's 0.019 at -10, the strongest topspin.
</li>
<li value="2">It stays in place for 20 frames.
</li>
<li value="3">It speeds up for 15 frames. At -10, it can reach about 0.30 m per frame (18 m/s). If it went straight up with no air resistance, that would be about 17 m. The real height hasn't been measured.
</li>
<li value="4">It gets a small random push towards the hole. At -10, there's no push. At -4 or weaker, the maximum is biggest: 0.0003 m per frame. So -10 is also the straightest.
</li></ol>
</li>
<li>Stronger topspin (a lower number) makes it rise faster and straighter.
</li></ul>

## Hit the flag: +50

<p class="art">In the code: 0x54E078</p>

<ul>
<li>When the ball hits the flag, the game sets its speed to just 0.003 m per frame (0.18 m/s), straight towards the hole, and removes its spin. <b class="mark maybe">Likely</b> that's why it drops down by the pole and into the cup so often.
</li>
<li>The +50 also needs a hole-out for birdie or better. It can be added to Hit the Pin and Rising Ball. Together, they're worth 100 points.
</li></ul>

## Pin -&gt; rising -&gt; flag: when the flag's angle works

<ul>
<li>A rising ball usually climbs the side of the pole it came from. If the flag is on that side, the ball can hit the flag's bottom edge. That happened in every test within 40 degrees of the flag's direction, starting about 1.72 m up. It missed at 50. The real limit is somewhere between.
</li>
<li>So the flag should point back towards you, within about 40 degrees. That means a HEADWIND.
</li>
<li>At other angles, a rising ball can clear the flag and fall back onto it. In the falling tests, the ball hit the flag from 2 to 38 cm out, along the flag's direction. It has to be within about 2.5 cm of the cloth sideways.
</li>
<li>So the plan is: super or ultra topspin, a headwind with the flag pointing at you, and a ball that hits the pole before touching the green.
</li>
<li><b class="mark sure">Tested</b> in an emulator running the real game, with the CPU choosing the shots (an unreleased AI cheat): 11 of 11 tries with the flag at a good angle scored exactly 500 points (hole-in-one 400 + 100 in bonuses). In 8 of them, all on par 3s, a test script set the headwind. The 40-degree limit wasn't tested this way.
</li>
<li>One simulated shot, frame by frame: it hit the pole 0.80 m up (frame 255), then the flag 1.73 m up (frame 286).
</li></ul>

## Homing ball: +20

<p class="art">In the code: 0x54A8F0, 0x54F2B0, 0x550694-0x550C74</p>

<ul>
<li>A ball can home only if its vertical spin is +7 or more when you hit it (+288 starts at 0). In the simulator, +6 never homed and +7 did. Super backspin isn't needed, only enough spin.
</li>
<li>Homing starts when the ball bounces, not while it's rolling. It must be on surfaces 1-6 (green or fairway, for example) and at least 7 cm from the hole.
</li>
<li>The ball stays in place for 30 frames, then speeds up for 15 frames:
</li></ul>
<table>
<tr><td>Before hitting the pole</td><td>towards where it came from, NOT at the hole. This is why it can spin back</td></tr>
<tr><td>After hitting the pole</td><td>towards the hole, with twice the acceleration</td></tr>
</table>
<p class="line" style="margin-left:1em">The acceleration is 0.0004 x (vertical spin - 3) m per frame, every frame. After a pole hit, it's doubled.</p>
<ul>
<li>After a pole hit, the aim has a random error. The most it can be is asin(4.25 cm / distance to the hole), so it can pass the hole up to 4.25 cm to either side. Closer than 7 cm, the formula uses 7 cm, so the most it can be is about 37 degrees.
</li>
<li>"Homing Ball" counts pole hits (but not flag hits) by a ball that can home. It needs at least 2 for +20.
</li></ul>

## Why a homing ball gets rejected

<ol>
<li value="1">SPEED. Stronger backspin isn't always better. With no friction, homing after a pole hit would reach 3.1 m/s at +7 and 5.4 m/s at +10. The simulator's fastest were 2.8 and 5.1 m/s. In a simulated putt through the middle, the cup caught a ball at 2.07 m/s but not at 2.63. Near the edge, it has to be slower (see <a href="../../../guides/shot-system/">shot system.txt</a>).
</li>
<li value="2">IT CAN BOUNCE OFF THE POLE. Normally, hitting the pole halves the ball's bounce and doubles the friction. That doesn't happen once homing has started (+288 above 0), so the pole can throw it back out (0x54D120).
</li>
<li value="3">THE AIM IS RANDOM. The error can be enough to miss the pole, or to reach the cup off-center.
</li>
<li value="4">IT CAN'T HOME AGAIN WHILE ROLLING. After a pole hit, homing can restart only if the ball bounces. A ball that's rolling keeps going, so it can roll away or spin out around the rim.
</li></ol>

<p class="line">SIMULATED: how often a ball that had already hit the pole went in. Flat green, no wind, no flag. Real greens and shots will be different:</p>
<table>
<tr><th>Speed when it first reaches the hole</th><th>Went in</th><th></th></tr>
<tr><td>1.0-1.5 m/s</td><td>80 of 80</td><td>(100%)</td></tr>
<tr><td>1.5-3.0 m/s</td><td>275 of 293</td><td>(94%)</td></tr>
<tr><td>3.0-4.0 m/s</td><td>230 of 284</td><td>(81%)</td></tr>
<tr><td>4.0-5.0 m/s</td><td>128 of 180</td><td>(71%)</td></tr>
<tr><td>5.0-5.5 m/s</td><td>17 of 20</td><td>(too few to compare)</td></tr>
</table>
<ul>
<li>With +7, 156 of 160 went in from 0.1-3 m. With +10, 146 of 200 went in from 0.1-5 m.
</li>
<li>This fits a player's observation that homing works best when the ball lands far behind the pin and comes back slowly. It has more distance to slow down. With +9 from 8 m and +8 from 5 m, all 30 of 30 went in.
</li>
<li>If it starts too far away, it stops before reaching the hole. That happened with +7 from 4 m, +8 from 6 m and +10 from 12 m. The exact limits weren't measured, and +9 reached the hole from 8 m, its farthest test.
</li>
<li>Starting the ball's homing without a pole hit made it go back the way it came, and only one test group went in: +7 from 0.1 m (4 of 4). Each test group had 4 balls.
</li></ul>

## Homing with regular backspin

<p>SIMULATED with the game's launch code (0x584160)</p>
<ul>
<li>The longest club that reaches +7 with regular backspin (Down only), by total spin stat (golfer + club + ball, up to 1.30). Full shots at 100% power from surface 3 (fairway) with a 100% lie:
</li></ul>
<table>
<tr><th>Total spin</th><th>Exact impact</th><th>Inner zone</th></tr>
<tr><td>1.25-1.30</td><td>9I</td><td>PW</td></tr>
<tr><td>1.20</td><td>9I</td><td>SW</td></tr>
<tr><td>1.10-1.15</td><td>PW</td><td>SW</td></tr>
<tr><td>1.05</td><td>PW</td><td>can't</td></tr>
<tr><td>0.95-1.00</td><td>SW</td><td>can't</td></tr>
<tr><td>0.90 or less</td><td>can't</td><td>can't</td></tr>
</table>
<ul>
<li>This fits the Japanese tests in <a href="../../../guides/shot-system/">shot system.txt</a> (9I at high spin, PW at medium, SW at low). They used exact impacts.
</li>
<li>Example: Z (0.95) needs an exact impact with the SW using Standard gear. With Turbo Spin Special clubs and the Turbo Spin ball (1.25), it's a 9I exact or a PW from the inner zone.
</li>
<li>Lower power and worse lies reduce spin. Outer-zone hits reduce it too, but weren't simulated. The Everybody's Club has its own limits: with total spin of 1.10 or more, only the SW reached +7.
</li>
<li>With super backspin and an exact impact, much longer clubs reach +7: the 4W at 1.30, the 5W at 1.15-1.25 and the 4I at 1.05-1.10 (not the Everybody's Club).
</li></ul>
