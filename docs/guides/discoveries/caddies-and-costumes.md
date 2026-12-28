# Do Caddies or Costumes Help?


<p class="in-short"><strong>In short:</strong> No effect was found. Nothing found in the code lets a caddie (including Clank) or a costume help or hurt your shots, or change the wind, weather or lie. Only the GOLFER'S loyalty helps.</p>
<p class="line">Addresses READ IN CODE (GAME.BIN, unless marked). A player says "no effect" can be marked as <b class="mark sure">Tested</b> (no test details were recorded). The code search still has the limits listed at the end of this section.</p>

<ul>
<li>GOLFER LOYALTY HELPS: half loyalty gives -0.05 control and +2 power shots. Full gives -0.10 and +4. A lower control number means less random spread (see <a href="../../../guides/shot-system/">shot system.txt</a>).
<ul>
<li>The control code (0x582B10) reads the loyalty level at player +4376. When a round is set up, SYSTEM.BIN 0x2E1ED8-0x2E1EE8 gets that level from the golfer's use count (0x2E41D0, for 24 golfers). Another branch sets it to 0.
</li>
<li>Caddie loyalty has its own function (SYSTEM.BIN 0x2E4230, for 10 caddies). The search below didn't find the shot code calling it. The uses that were read are for caddie reactions and voice clips.
</li></ul>
</li>
<li>GOLFERS' COSTUMES: the costume (player +4372) is stored separately from the golfer number, so the golfer's stats and loyalty stay the same. Many costumes need full loyalty before the shop sells them. If a golfer seems better in one, it could be the loyalty.
</li>
<li>THE SEARCH: it covered 16 main functions for the swing, control, distance, lie, launch, wind on the ball, flight and bounces, plus the functions they call directly. Whole functions were searched, including code reached through jump tables.
<ul>
<li>It found no reads of the golfer's costume, the caddie (0x51BDC8) or the caddie's costume (0x51BDC9).
</li>
<li>As a check, the first version of the search found reads of the golfer, club, ball and golfer loyalty, and reached the weather code. It missed jump tables, so the whole-function version replaced it.
</li></ul>
</li>
<li>TWO THINGS THAT LOOKED SUSPICIOUS:
<ul>
<li>Random rolls: the caddie code does use the shot's random state ([0x6CDCD0] + 500). It saves the value (0x5D68E4), sets it to 1 for a ground check, then puts the saved value back (0x5D6920).
</li>
<li>Ball flight: the flight code can reach code that reads the caddie's position and rotation (0x54B370 -&gt; 0x554590 -&gt; 0x5EBD70 -&gt; 0x5ED0E0). <b class="mark maybe">Likely</b> this only places a visual effect. In the parts that were read, nothing is written to the ball.
</li></ul>
</li>
<li>The caddie code searched (0x5C8000-0x5DD000) has no direct call to the collision test (0x238C00) or the shared random function (0x121BC0). Caddie actions 8 and 11 are called SYAGAMI (crouching) and HASIRI (running). <b class="mark maybe">Likely</b> caddies react to the ball, instead of changing where it goes.
</li>
<li>A CADDIE DIFFERENCE THAT WAS FOUND: their voice lines. The code (0x5DCD30) skips line IDs 2-5 and 16 for Kayla, and swaps IDs 4 and 5 for Kaz and Clank.
</li>
<li>WHAT ISN'T RULED OUT (<b class="mark open">Open</b>):
<ul>
<li>Calls made through pointers weren't all followed. So the ball hitting a caddie can't be completely ruled out.
</li>
<li>A yes/no value based on the golfer's costume (0x587DE0) is used in four places. <b class="mark maybe">Likely</b> these choose camera shots or scenes, but they weren't fully traced. One (0x63E510) can change how many shared random numbers are used. The shot code searched uses its own random state instead.
</li>
<li>How the wind is chosen wasn't traced. If it uses the shared random numbers, a costume might change WHICH random wind you get. Nothing was found that makes the wind better or worse.
</li></ul>
</li></ul>
