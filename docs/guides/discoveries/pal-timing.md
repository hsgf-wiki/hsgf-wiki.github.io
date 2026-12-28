# European timing (PAL)


<p>Compared with Everybody's Golf (Europe, SCES-52582; matches Redump). <b class="mark sure">Confirmed in code</b>, <b class="mark maybe">Untested</b> in play. The European GAME.BIN loads at 0x549900 instead of 0x53CD80, so its addresses are different. Addresses below are North American unless marked EU.</p>

## Always 50 Hz

<ul>
<li>Every call that sets the video mode passes PAL (3) in the European version and NTSC (2) in the North American one (SYSTEM.BIN and MOVIE.BIN). No 60 Hz option was found in the code or the menu text.
</li></ul>

## The swing meter is 20% slower in real time

<ul>
<li>The meter moves the same amount per frame in both versions: +1 step going up, -1 going down, and +0.5 for club kind 13 (0x648DAC, 0x648E50, 0x648E2C; EU 0x657594, 0x657638, 0x657614).
</li>
<li>At 50 frames a second, each step lasts 20 ms instead of 16.7 ms. Impact zones are the same number of frames, so each zone also lasts 20% longer. Example: a 2-frame exact zone is 40 ms instead of 33 ms, and the 56-step fairway meter takes about 1.12 s instead of 0.93 s.
</li>
<li>So the timing isn't read faster than the frame rate. The windows are counted in frames, and PAL frames are longer. This fits players' feeling that the PAL version is easier. <b class="mark maybe">Likely</b>: one meter update per frame (it fits the physics change below).
</li></ul>

## The physics were adjusted to match

<ul>
<li>The ball moves the same distance per second in both versions. The time step is 1/60 s in the North American version and 1/50 s in the European one (x1.2, near 0x54AB04). Gravity-type values in flight (0x54B624, 0x54B638, 0x54B7C4) and in bounces (0x54D2FC) are x1.44, which is 1.2 x 1.2.
</li>
<li>The value that makes wind grow with height went from 0.013611 to 0.0164. That's x1.205, not exactly 1.2. <b class="mark maybe">Likely</b> rounding, which would make the wind about 0.4% stronger per second. Unproven.
</li>
<li><b class="mark open">Open</b>: air drag (0x5514F0) wasn't found in the European code, so it isn't checked.
</li></ul>

## Other differences in the meter code

<ul>
<li>Two button checks are swapped (bits 0x20 and 0x40, and button numbers 5 and 6). <b class="mark maybe">Likely</b> X and O. Unverified.
</li>
<li>The European version rounds the meter position to whole steps in a comparison where the North American one doesn't (near 0x648178-0x6483B8). What that changes isn't known.
</li></ul>
