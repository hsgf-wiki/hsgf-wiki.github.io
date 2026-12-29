# Shop, Stage Trials and Course Awards


## Starting Courses and Characters

<p>Courses: <b class="mark sure">Confirmed in code and in play</b>. The rest: seen in play.</p>
<ul>
<li>You start with Mt. Sakura, Northern Fox, Fujizakura and Samurai. New-game setup (SYSTEM.BIN, 0x2E4CE8 onward) gives them the same state (5) as the starting clubs, ball and caddies.
</li>
<li>A player's new save (2026-11-29) had those four courses and Mini Golf 1. Its golfers were Phoebe, Mike, Mel and Tiffany (the four that don't count in section <a href="../../../guides/discoveries/special-rewards/">3</a>), and its caddies were Amy, Bertha and Greg.
</li>
<li>Kawana: 10 rounds that count, on any course (see section <a href="../../../guides/discoveries/special-rewards/">3</a>). <b class="mark sure">Tested in play</b> (the user's report, 2026-12-02).
</li></ul>

## How the Shop Works

<p><b class="mark sure">Confirmed in code</b>, except where marked</p>
<ul>
<li>Item states: 1 = the setting most items start with, 2 = in stock (set by shop passwords and by the rules below), 4 = owned, 5 = owned from the start. The shop code changes 2 to 3, <b class="mark maybe">Likely</b> once an item has been shown.
</li>
<li>If the byte at 0x51BAB0 is 1, prices are 80%. This is the shop sale: the MKJEFQ password sets it (OFFMN.BIN 0x58F4FC), and the shop reads it (0x5A8830). <b class="mark sure">Tested in play</b> (the user's report, 2026-12-02). A player says Stacey's voice gets lower during the sale. During a sale, two shop calls use different numbers (0x5A5420, 0x5A7668), <b class="mark maybe">Likely</b> different voice clips. The sound data wasn't checked.
</li>
<li>The Pinch-hit Coupon is in stock from the start (SYSTEM.BIN 0x2E4D14). In the shop table (OFFMN.BIN 0x5BC1B0), row 138 is shop id 99, item 58 (the coupon), and costs 1,000 points. <a href="../../../game/items/#all-shop-prices">shop prices.csv</a> called this slot "Erika" by mistake, so Erika isn't a shop item.
</li>
<li>The shot physics session matched every row by its kind and item number, and fixed three more names: id 14 is the Straight Ball, 15 the Sidespin Ball and 28 Mini-golf 2. A second check for this file found that all 84 priced rows match the fixed CSV. Samurai isn't sold. Ids 74, 97 and 98 have no priced row.
</li></ul>

## Normal Shop Stock

<p><b class="mark sure">Confirmed in code</b>, except where marked. <b class="mark sure">Tested in play</b> (the user's report, 2026-12-02). The Rookie stock and the four items checked at Student rank were also confirmed in recorded tests.</p>
<p class="line">"Stage 3" means stage 3 or higher, using the same stage byte (0x51BE9C) as the prizes. The stages are the ranks. The numbers are from the code, and a player confirmed the names of 1-9:</p>
<p class="line" style="margin-left:1em">0 Rookie, 1 Student, 2 National Amateur, 3 World Amateur, 4 Pro, 5 Seeded Pro, 6 National Champion, 7 Major, 8 World Star, 9 King</p>

<table>
<tr><th>Clubs</th><th>B-class</th><th>A-class</th><th>Special</th></tr>
<tr><td>Big Air</td><td>stage 1</td><td>stage 7</td><td>stage 9</td></tr>
<tr><td>Pin Hole</td><td>stage 3</td><td>stage 7</td><td>stage 9</td></tr>
<tr><td>Turbo Spin</td><td>any</td><td>stage 5</td><td>stage 8</td></tr>
<tr><td>Infinity</td><td>stage 5</td><td>stage 8</td><td>stage 9</td></tr>
<tr><td>100t Hammer</td><td>stage 2</td><td>stage 7</td><td>stage 9</td></tr>
</table>
<p class="line" style="margin-left:1em">(The A-class and Special rules apply when you have the class below.)</p>

<table>
<tr><td>Balls</td><td>Straight: any stage. Beginners 1, Big Air 2, Sidespin 3, Pin Hole 4, Turbo Spin 4, Infinity 8</td></tr>
<tr><td>Caddies</td><td>Sophie 4, Simon 5, Kayla 6, Clank 6, Mochi 7, Kaz 9, Daxter 9</td></tr>
<tr><td>Extras</td><td>Any stage: Wallpaper Set 1 and Hot Tip 1. Each later Hot Tip needs the one before it. HSG Rules 1, Menu Character Phoebe 1, Hecklets 2, Replay Cam A 3, Menu Character Brad 3, Wallpaper Set 2 4, HSG CD/Music 5, Menu Character Renee 5, Extra Video 6, Replay Cam B 6, Landing Grid 7, Mini-golf 2 7, HSG CD/Voice 8, Voice Changer 8, Replay Cam C 8, Extra Pose Cam 9, Extra Swing Cam 9</td></tr>
<tr><td>Costumes</td><td>By stage: Mel 2, Lin 3, Phoebe 4, Mike 8<br>Full loyalty (10 uses of that golfer): all the others, except Ratchet and Jak. They have no known costumes. Their slots have no rule and aren't sold. 0x2E41D0 gives level 1 at 5 uses and level 2 at 10.</td></tr>
</table>

<p class="line" style="margin-left:1em">Courses (Stage Trials also give these eight): each needs rounds on the one before it. Kawana uses the counter rule in section <a href="../../../guides/discoveries/special-rewards/">3</a>.</p>
<table>
<tr><td>5 rounds each:</td><td>Kawana &gt; Aloha Beach &gt; Silk Road &gt; Western Valley &gt; Blue Lagoon</td></tr>
<tr><td>10 rounds each:</td><td>Blue Lagoon &gt; Bagpipe Classic &gt; Wild Green &gt; United Forest &gt; Day Dream</td></tr>
</table>
<p class="line" style="margin-left:1em">Course passwords put a course in stock without its rounds rule.</p>

<p class="line" style="margin-left:1em">Capsules also come into stock after enough rounds (separate from the score rewards in section <a href="../../../guides/discoveries/special-rewards/">3</a>):</p>
<table>
<tr><td>5 rounds:</td><td>01 Blue Lagoon, 06 Wild Green, 11 Day Dream</td></tr>
<tr><td>10 rounds:</td><td>02 Western Valley, 05 Silk Road, 08 United Forest, 09 Aloha Beach</td></tr>
<tr><td>5 rounds (back tees):</td><td>03 Wild Green, 04 Blue Lagoon, 07 Silk Road, 10 Day Dream</td></tr>
</table>

<ul>
<li>Some items can also come from the prize draw or special rewards (sections <a href="../../../guides/tournament-prizes/">2</a> and <a href="../../../guides/discoveries/special-rewards/">3</a>) or a password.
</li>
<li>In play (2026-11-29): as a Rookie, the shop had the Turbo Spin Club (B-class), Straight Ball, Wallpaper Set 1, Hot Tip 1 and Pinch-hit Coupon. After trial 1, it had the Big Air Club (B-class), Beginners Ball, HSG Rules and Menu Character Phoebe.
</li>
<li>What counts as a round: the record code sets a counter to 1 (0x2E34E0), and saved records are added together (0x2E3908). The menu rule uses the course total, or the two back-tee records added together. <b class="mark maybe">Likely</b> the counter is the number of rounds finished. Which game modes count is <b class="mark open">Open</b>.
</li>
<li>OFFMN.BIN 0x5A8700 builds the shop list with these rules. xb-tools\shop_stock.py reads them from the disc.
</li></ul>

## Stage Trials Give You Courses

<p><b class="mark sure">Confirmed in code</b>, except where marked. Trial 1 is also <b class="mark sure">Confirmed in play</b> (2026-11-29): passing it gave Aloha Beach and Student rank. The other trials were <b class="mark sure">Tested in play</b> (the user's report, 2026-12-02).</p>
<p>The first eight trials each give you a course for free, unless you already own it. Each pass also moves you up one rank. "Limit" is the highest score that passes, <b class="mark maybe">Likely</b> against par.</p>

<table>
<tr><td></td><td>Trial</td><td>Played on</td><td>Tees</td><td>Limit</td><td>Course you get</td><td>Rule</td></tr>
<tr><td>1</td><td>Student</td><td>Fujizakura</td><td>front</td><td>+4</td><td>Aloha Beach</td><td>no special rule</td></tr>
<tr><td>2</td><td>National Amateur</td><td>Aloha Beach</td><td>front</td><td>+1</td><td>Silk Road</td><td>hitting a tree: +2 (0x4)</td></tr>
<tr><td>3</td><td>World Amateur</td><td>Silk Road</td><td>front</td><td>+1</td><td>Western Valley</td><td>Phoebe only (0x20, golfer 0)</td></tr>
<tr><td>4</td><td>Pro</td><td>Western Valley</td><td>front</td><td>-3</td><td>Blue Lagoon</td><td>no special rule</td></tr>
<tr><td>5</td><td>Seeded Pro</td><td>Blue Lagoon</td><td>back</td><td>0</td><td>Bagpipe</td><td>sand trap: +2 (0x2)</td></tr>
<tr><td>6</td><td>National Champion</td><td>Bagpipe</td><td>back</td><td>-3</td><td>Wild Green</td><td>rough: +2 (0x1), and 2,800 points</td></tr>
<tr><td>7</td><td>Major</td><td>Wild Green</td><td>back</td><td>-4</td><td>United Forest</td><td>Mel only (0x20, golfer 12 = 0x0C)</td></tr>
<tr><td>8</td><td>World Star</td><td>United Forest</td><td>back</td><td>-5</td><td>Day Dream</td><td>no backspin (0x10)</td></tr>
<tr><td>9</td><td>King</td><td>Day Dream</td><td>back</td><td>-6</td><td>no course</td><td>1 chip-in birdie</td></tr>
</table>

<ul>
<li>TRIAL 6 needs 2,800 points in total (0x5127D8). TRIAL 9 needs 1 hole under par with flag +36 set, so a chip-in for eagle or better should count too. Mochi's reward (section <a href="../../../guides/discoveries/special-rewards/">3</a>) makes the same check on 2 holes.
</li>
<li>The rank names, the special rules, and what the 2,800 and trial 9's check mean (a points total and a chip-in birdie) are from a player who knows the trials. The other numbers and the checks are from the code. The code that sets the points value and the flag hasn't been traced.
</li>
<li>The rule values fit the player's list. The tree, sand, rough and backspin rules each have their own bit. Both one-golfer trials use 0x20. The top byte of each value is the golfer's number in the game's list (0 = Phoebe, 12 = Mel). The code for the +2 rules and the golfer limit hasn't been traced.
</li>
<li>NO BACKSPIN is <b class="mark sure">Confirmed in code</b> (0x648978-0x6489A0, found by the shot physics session and checked for this file). If rule 0x10 is on and the shot has the backspin flag (0x2), the game clears 0x2, 0x20 and 0x40. 0x588080 returns 1 when backspin is allowed. 0x20 is super backspin or super topspin, and 0x40 is the extra spin from a hard press (see SpinType in section <a href="../../../guides/discoveries/developer-menu/">7</a>).
</li></ul>

<p>In the code (the course rewards were found by the shot physics session, then checked for this file):</p>
<ul>
<li>The trials are at SYSTEM.BIN 0x364E90 (20 bytes each).
</li>
<li>Starting: if the value at 0x51BEA0 is at least 100, the game picks trial number stage + 1 (0x5791BC). Passing takes 100 off that value, down to 0 at the lowest. What the game calls it is <b class="mark open">Open</b>.
</li>
<li>Passing (0x67BEDC): your score must be at or below the limit at 0x51BCBC, and you must meet the trial's extra condition (0x51BCB8), if it has one. This check is for game mode 3, Stage Trials: 0x67B90C loads the mode, and 0x67BB80-0x67BBA0 uses it to pick entry 3 from the table at 0x6CB700.
</li>
<li>Course: 0x67C04C looks it up in the table at 0x6BBC10, using your stage before it goes up.
</li>
<li>Rank: 0x67C0E0 then raises the stage byte (0x51BE9C, also used by the shop and prizes), up to 9. Trials 1-9 are named after the ranks from Student to King, in stage order, so stages 0-9 are Rookie to King.
</li>
<li>Results: state 12 goes to state 13 if there's a course to give, or to 14 if not (0x664728), unless the value at 0x6D1C48 sends it to 17 instead. State 13 sets the course to owned (0x6647F0).
</li></ul>

## Course Awards

<p><b class="mark sure">Confirmed in code</b>, except where marked. The mirrored course rule (10 holes) is also <b class="mark sure">Confirmed in play</b> (2026-11-29). Samurai's numbers and the other awards were <b class="mark sure">Tested in play</b> (the user's report, 2026-12-02).</p>
<p class="line">After a game, 0x67DD10 checks for these on a course you own (Samurai's lower number is in brackets):</p>
<table>
<tr><td>Mirrored course</td><td>front tees, 10 holes (5)</td></tr>
<tr><td>Back tees</td><td>front tees, 15 holes (9), after the mirrored course</td></tr>
<tr><td>Advanced Mode</td><td>back tees, 15 holes (9), after the back tees</td></tr>
</table>
<ul>
<li><b class="mark maybe">Likely</b> a hole counts if you finish it under par this round, or if its saved best for those tees is under par, so you don't need all the holes in one round.
</li>
<li>Each set of tees has two records: Normal Mode and Advanced Mode. (An earlier version said normal and mirrored, which was wrong. The menu saves them using the Advanced Mode setting, 0x8, at OFFMN.BIN 0x582934-0x582A14.)
</li>
<li>HSG Man uses the same records and needs every hole from both sets of tees. See <a href="../../../guides/hsg-rank/">hsg rank.txt</a>.
</li>
<li>The text for each award is at 0x66A4E0.
</li></ul>
