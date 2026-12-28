# Shot cameras


<p class="in-short"><strong>In short:</strong> The game works out the whole shot when you hit it, and some camera choices check where the ball will finish. The useful tells come after you skip a shot. In a normal shot, the miss camera (camera 5) comes at the very end.</p>
<p class="line">The checks are <b class="mark sure">Confirmed in code</b> (GAME.BIN). It's <b class="mark maybe">Likely</b> that every holed ball finishes on the cup surface (19), because the holed check needs it. Everything is <b class="mark maybe">Untested</b> in play, except for the recordings at the end. What each camera looks like is <b class="mark open">Open</b>.</p>

<ul>
<li>The current camera and part numbers are at +180 and +184 of the camera object ([0x6D0B60]). "5/0" means camera 5, part 0. The game's own names for the cameras weren't found.
</li>
<li>The shot's final surface is saved at 0x6CDA59. The camera code (0x63C9B0) checks whether it's the cup (0x63DA40-0x63DA50).
</li>
<li>0x6CDA3C is <b class="mark maybe">Likely</b> the skipped-shot flag. It's set when a button check passes and there are enough frames left (0x55FDD8-0x55FF00).
</li></ul>

<p><strong>TELLS</strong> These apply to the live shot, not replays</p>
<table>
<tr><th>Camera</th><th>Means</th><th>When it's used</th></tr>
<tr><td>5/2</td><td>the ball won't go in</td><td>after a skip, with any club except the putter</td></tr>
<tr><td>5/3</td><td>the ball won't go in</td><td>after a skip, with the putter</td></tr>
<tr><td>21/1</td><td>the ball won't go in</td><td>after a skip, if flag 0x6CDA3E is on. It depends on a button check that isn't worked out</td></tr>
<tr><td>20/6</td><td>final surface: cup</td><td>ONLY after a skip. In a normal shot it isn't proof (see below)</td></tr>
<tr><td>5/0, 5/1, 5/4</td><td>the ball won't go in</td><td>at the end of a normal shot, so there's almost no warning</td></tr>
</table>
<ul>
<li>5/2 and 5/3 are skipped if the final surface is one the surface table marks (0x687C30). Surfaces 20-25 are marked. Not seeing one doesn't mean the ball is going in. Other checks can skip any camera here too.
</li>
<li>5/1 is for the putter. 5/0 is for other clubs. 5/4 has about a 1 in 3 chance to be tried first. It also needs a final surface of 3-6, and other checks to pass.
</li>
<li>With the values in the game's files, 5/0, 5/1 and 5/4 wait for the last frame of the saved shot (0x63DA74- 0x63DAA8, 0x63DFB8). They aren't used in game mode 7 (0x51BC91), <b class="mark maybe">Likely</b> minigolf.
</li>
<li>No other way to choose camera 5 for a shot was found. It isn't in the first-view lists, and no camera 20 part switches to it. The search covered the calls to the camera request function (0x63C990) and the tables they use. It didn't cover every possible direct change to the camera.
</li></ul>

## Not proof

<table>
<tr><th>Camera</th><th>When it's used</th></tr>
<tr><td>20/6</td><td>normal shot: the ball gets within about 9.5 cm of the hole, plus other checks and random rolls. This code doesn't check the result unless the shot was skipped</td></tr>
<tr><td>20/9</td><td>the ball passes near the pin, plus speed and direction checks. No result check was found</td></tr>
<tr><td>20/7, 9/2</td><td>putts only. A close pass, plus other checks and random rolls. No result check was found</td></tr>
<tr><td>20/49, 20/50</td><td>the golfer's current animation, plus other checks. Some look at hazards or other shot results. No direct cup check was found, so they don't prove either result</td></tr>
<tr><td>20/37</td><td>used in many places. One place checks for the cup, but the camera alone isn't proof</td></tr>
<tr><td>20/54, 20/55</td><td>start on a saved frame. What the frames mean is <b class="mark open">Open</b></td></tr>
<tr><td>20/28</td><td>needs more checks that aren't worked out</td></tr>
<tr><td>16</td><td>used when the hole-out celebration starts, so it isn't an early tell</td></tr>
</table>

## The first view

<p class="art">In the code: 0x63BEE0</p>

<ul>
<li>It's picked from these lists (0x6B4A90). Which list is used depends on things like the club, the distance and the game mode. Those rules aren't fully worked out:
</li></ul>
<table>
<tr><td>0</td><td>1/0, 20/56, 20/14, 20/33, 20/22, 7/3, 20/18, 7/1</td></tr>
<tr><td>1</td><td>1/0, 20/56, 20/14, 20/22, 20/35, 20/18, 20/44</td></tr>
<tr><td>2</td><td>1/0</td></tr>
<tr><td>3</td><td>1/0, 10/1, 7/5, 20/51, 20/53, 11/0, 3/3, 20/7</td></tr>
<tr><td>4</td><td>1/0, 20/11, 20/51, 20/7</td></tr>
<tr><td>5</td><td>1/0, 20/11</td></tr>
</table>
<ul>
<li>The first view checks the result too (0x63C3A8). If the final surface isn't the cup, the game looks for some saved shot events. Which events count isn't worked out. If it finds one, that can rule out some views. 7/3 is the only one outside camera 20 that this rules out. Camera 20 uses other rules that aren't fully worked out.
</li>
<li>This isn't a reliable tell. Good shots and misses without one of those events can still use any view.
</li></ul>

<p><strong>RECORDED IN PLAY (an emulator running the real game, Mt. Sakura hole 7)</strong> ONLY TWO SHOTS</p>
<table>
<tr><td>Ace</td><td>20/48, then 20/9 about 3 m from the pin</td></tr>
<tr><td>Missed by 1.62 m</td><td>20/41, then 5/0 at the end</td></tr>
</table>
<p class="line" style="margin-left:1em">This fits the code, but two shots aren't enough to say what 20/48, 20/41 or 20/9 mean.</p>
