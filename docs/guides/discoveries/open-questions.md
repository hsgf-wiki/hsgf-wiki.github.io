# Open Questions


<ol>
<li value="1"><strong>Shop stock and courses:</strong> found: normal stock, prizes, special rewards and courses (<a href="../../../guides/tournament-prizes/">Tournament Prizes</a> to <a href="../../../guides/discoveries/shop-and-stage-trials/">Shop, Stage Trials and Course Awards</a>). <b class="mark open">Open</b>: the details marked <b class="mark open">Open</b> in <a href="../../../guides/discoveries/special-rewards/">Special Rewards, Mochi and Capsules</a> and <a href="../../../guides/discoveries/shop-and-stage-trials/">Shop, Stage Trials and Course Awards</a>.
</li>
<li value="2"><strong>Unused betting modes:</strong> found: five bets have scoring code, but their display is never created. Olympic has text but no scoring call (<a href="../../../guides/discoveries/betting-modes/">Unused Betting Modes</a>).
</li>
<li value="3"><strong>Button combinations:</strong> searched: one reset, confirmed in play, and nothing that unlocks anything (<a href="../../../guides/discoveries/developer-menu/">Reset Buttons and Developer Menu</a>, with the search limits). <b class="mark open">Open</b>: the in-round reset's code.
</li>
<li value="4"><strong>Debug features:</strong> mostly done: <a href="../../../guides/discoveries/developer-menu/">Reset Buttons and Developer Menu</a> lists all five developer pages line by line, the club debug info, setup, other leftovers and the search limits. The main, sound and character pages and club debug info are confirmed in play with TCRF's codes, but most individual lines are <b class="mark maybe">Untested</b>. The money button is <b class="mark open">Open</b>, and no model viewer text was found.
</li>
<li value="5"><strong>Erika, items 74 and 98:</strong> mostly done: shop id 99 ("Erika") is the Pinch-hit Coupon, and ids 74, 97 and 98 have no priced row (<a href="../../../guides/discoveries/shop-and-stage-trials/">Shop, Stage Trials and Course Awards</a>). <b class="mark open">Open</b>: why those numbers are skipped, and why the name Erika is in the game's list.
</li>
<li value="6"><strong>What loyalty changes:</strong> partly done: golfer loyalty improves control and adds power shots. No effect of caddie loyalty on shots was found (<a href="../../../guides/discoveries/caddies-and-costumes/">Do Caddies or Costumes Help?</a>). <b class="mark open">Open</b>: everything else that golfer and caddie loyalty change.
</li>
<li value="7"><strong>Stage Trial rules:</strong> done: a player gave every rule, and they fit the rule values (<a href="../../../guides/discoveries/shop-and-stage-trials/">Shop, Stage Trials and Course Awards</a>). Only the no-backspin code has been traced.
</li>
<li value="8"><strong>Straight-in gravity:</strong> <b class="mark open">Open</b>: <a href="../../../guides/shot-system/">Shot System</a> says the byte at GAME.BIN 0x6CD9CB makes gravity act straight into the green. The code at 0x55FFA8 sets it. Which feature uses it isn't known.
</li>
<li value="9"><strong>AI shots and the grid:</strong> mostly done: the AI search, grid spacing and wind are in <a href="../../../guides/discoveries/ai-shots-and-the-grid/">AI Shots, the Grid, Wind and Impact</a>. <b class="mark open">Open</b>: proof that the real shot starts with the same random state as the AI search, and in-play tests of the chip-in chances (especially with backspin), the grid, wind and save states.
</li>
<li value="10"><strong>Near-hole voice line:</strong> mostly done: <a href="../../../guides/discoveries/near-hole-voice-line/">The Near-Hole Voice Line</a>. <b class="mark open">Open</b>: which strokes are counted, and whether Sam's and Hubert's unused clips can be played in the game with the sound page.
</li>
<li value="11"><strong>Caddies and costumes:</strong> mostly done: no effect on shots was found, and a player says that can be marked as tested (<a href="../../../guides/discoveries/caddies-and-costumes/">Do Caddies or Costumes Help?</a>). <b class="mark open">Open</b> in the code: pointer calls, the four costume checks and how the wind is chosen.
</li>
<li value="12"><strong>The AI's score plan:</strong> mostly done: the plan, mistakes on full shots and catching up (<a href="../../../guides/discoveries/ai-score-plan/">The AI's Score Plan</a>). <b class="mark open">Open</b>: putts, the rule for flag 8, whether the normal game keeps the random state the same (lead 9), and tests of the unedited AI's plan in play.
</li>
<li value="13"><strong>Shot cameras:</strong> partly done: the main result checks are in <a href="../../../guides/discoveries/shot-cameras/">Shot Cameras</a>. <b class="mark open">Open</b>: what each camera looks like, tests in play, and the rest of the camera code.
</li>
<li value="14"><strong>Points:</strong> mostly done: the points during a round are in <a href="../../../guides/discoveries/points/">Points and Water Bounces</a>. <b class="mark open">Open</b>: points added after the round, and most awards haven't been checked in play.
</li>
<li value="15"><strong>Pin and homing shots:</strong> mostly done: <a href="../../../guides/discoveries/pin-flag-and-homing-shots/">Pin, Flag, Rising and Homing Shots</a>. <b class="mark open">Open</b>: tests by players, other courses' pins, surface types 15 and 16, and how high a rising ball really goes.
</li>
<li value="16"><strong>PAL timing:</strong> mostly done: <a href="../../../guides/discoveries/pal-timing/">European Timing (PAL)</a>. <b class="mark open">Open</b>: air drag, the wind value's extra 0.4%, the swapped buttons, the extra rounding, and a timing test in play.
</li>
<li value="17"><strong>National Tournament:</strong> mostly done: <a href="../../../guides/discoveries/japanese-national-tournament/">Japan's National Tournament Mode</a>. Two passwords work in the game. <b class="mark open">Open</b>: the <b class="mark maybe">Likely</b> settings, the result password (0x4A89A0) and how rainy holes are picked.
</li></ol>


## How Sure Each Finding Is

<p>Each finding is marked:</p>
<table>
<tr><td><b class="mark sure">Confirmed in code</b></td><td>read directly from the program or its data</td></tr>
<tr><td><b class="mark maybe">Likely</b></td><td>fits the code, but one step is an interpretation</td></tr>
<tr><td><b class="mark maybe">Untested</b></td><td>we don't know of anyone who has tried it in the game</td></tr>
<tr><td><b class="mark sure">Tested in play</b></td><td>somebody tried it, and it works in the game</td></tr>
<tr><td><b class="mark open">Open</b></td><td>not worked out yet</td></tr>
</table>

<p>Scripts in xb-tools (they don't test anything in the game):</p>
<ul>
<li>unlock_tables.py re-checks parts of <a href="../../../guides/discoveries/afgsha/">AFGSHA, the Unlock-Everything Name</a> and <a href="../../../guides/tournament-prizes/">Tournament Prizes</a>, and <a href="../../../guides/discoveries/beginners-and-everybodys-clubs/">Beginners and Everybody's Clubs</a>: club values. shop_stock.py re-checks the shop rules in <a href="../../../guides/discoveries/shop-and-stage-trials/">Shop, Stage Trials and Course Awards</a>.
</li>
<li>For <a href="../../../guides/discoveries/ai-shots-and-the-grid/">AI Shots, the Grid, Wind and Impact</a>, compare_hole1.py runs full shots with the game's own code (using ee_emu.py), cup_hole1.py adds the cup and flagstick, chipin_hole1.py finds chip-in aims and their chances, hole1_shot_sim.py tests the recorded SW shot, and wind_drift.py is a first-landing check. They only print.
</li>
<li>find_secret_name.py looks for a name like AFGSHA in other versions (<a href="../../../guides/discoveries/afgsha/">AFGSHA, the Unlock-Everything Name</a>).
</li>
<li>mng4_passwords.py decodes and makes Minna no Golf 4 National Tournament passwords (<a href="../../../guides/discoveries/japanese-national-tournament/">Japan's National Tournament Mode</a>).
</li></ul>
