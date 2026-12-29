# Unlock Conditions

<p class="source-title">UNLOCK CONDITIONS - Hot Shots Golf Fore!</p>

## Quick Answer

<table>
<tr><th>Golfers</th><th>beat them in VS Mode (Normal)</th></tr>
<tr><td>Costumes</td><td>beat the golfer in Hard Mode, or buy the costume</td></tr>
<tr><td>Shop items</td><td>most need a higher rank, more rounds or full loyalty</td></tr>
<tr><td>Courses</td><td>pass Stage Trials 1-8, or play enough rounds to put them in the shop</td></tr>
<tr><td>Kawana</td><td>play 10 rounds that count, on any course</td></tr>
<tr><td>Loyalty</td><td>use a golfer or caddie often</td></tr>
<tr><td>HSG titles</td><td>see <a href="../../guides/hsg-rank/">hsg rank.txt</a></td></tr>
</table>

<p>This comes from the game's help text (quoted exactly), the shop price table, the code and players. A project co-owner reports that these unlock rules all work in the game (2026-12-02). <a href="../../guides/discoveries/">discoveries.txt</a> has the full stock list, prizes, special rewards and a secret unlock-everything name.</p>

## Golfers and Costumes (VS Mode)

<ul>
<li>Beat a golfer in VS Mode (Normal) to unlock them.
</li>
<li>Beat them again in Hard Mode for their costume. The shop also sells costumes (see <a href="../../game/items/#all-shop-prices">shop prices.csv</a>).
</li>
<li>RATCHET AND JAK HAVE NO KNOWN COSTUMES, only slots in the item list. Whether you can play either on Hard isn't known.
</li></ul>

<p class="line">The game's help text says:</p>
<p class="line" style="margin-left:1em">"Winning in Normal Mode with a character gives you the right to use that character." "Clear Normal Mode with an Easy or Complete Win."</p>
<p class="line" style="margin-left:1em">"Finish Easy Win to play the Hard Mode."</p>
<p class="line" style="margin-left:1em">"You can challenge this character in Hard Mode now."</p>
<p class="line" style="margin-left:1em">"Winning in Hard Mode gives you the right to play in costumes."</p>
<p class="line" style="margin-left:1em">"Defeated in Normal &amp; Hard mode."</p>
<p class="line" style="margin-left:1em">"Character icons will change as the VS Mode progresses."</p>

## The Shop

<p class="line" style="margin-left:1em">"This Item is not yet in stock. It will become available as the game progresses." "Current points. (Use to make purchases in shops.)"</p>

<p><a href="../../game/items/#all-shop-prices">shop prices.csv</a> lists all 84 items the shop sells, with their prices in points. The Pinch-hit Coupon (1,000 points) is in stock from the start. A player saw it in the Rookie shop.</p>

<p class="line">These are NEVER SOLD. Apart from the costume slots, you start with them or earn them another way:</p>
<table>
<tr><td>Clubs:</td><td>Standard Club, Beginners Club (and the Everybody's Club, used only in Easy Mode)</td></tr>
<tr><td>Balls:</td><td>Standard Ball</td></tr>
<tr><td>Courses:</td><td>Mt. Sakura C.C., Northern Fox C.C., Fujizakura C.C., Kawana Hotel G.C., Samurai Golf Club</td></tr>
<tr><td>Caddies:</td><td>Amy, Bertha, Greg</td></tr>
<tr><td>Costumes:</td><td>Ratchet's and Jak's slots (no known costumes)</td></tr>
</table>

## When Shop Items Come Into Stock

<p class="art">Read from the code, tested in play</p>

<p>Tested in play (the user's report, 2026-12-02). The Rookie shop's stock, and four items after reaching Student, were also confirmed in recorded tests.</p>
<ul>
<li>MOST CLUBS, BALLS, CADDIES AND EXTRAS need a tournament stage (0-9, from Rookie to King). Examples: Sophie at stage 4, Simon 5, Kayla and Clank 6, Mochi 7, Kaz and Daxter 9.
</li>
<li>A-CLASS AND SPECIAL CLUBS also need the class below.
</li>
<li>COURSES come from Stage Trials (next section) or this shop chain. Each needs rounds (probably finished rounds) on the one before it:<br>
Kawana &gt; Aloha Beach &gt; Silk Road &gt; Western Valley &gt; Blue Lagoon (5 rounds each)<br>
Blue Lagoon &gt; Bagpipe Classic &gt; Wild Green &gt; United Forest &gt; Day Dream (10 rounds each)
</li>
<li>MOST COSTUMES need full loyalty (10 uses of that golfer). Mel, Lin, Phoebe and Mike go by stage.
</li>
<li>CAPSULES need 5 or 10 rounds on a course, or 5 from the back tees.
</li>
<li>PASSWORDS can also put many items in stock (see <a href="../../guides/passwords/">passwords.txt</a>).
</li></ul>

<p>Section 4 of <a href="../../guides/discoveries/shop-and-stage-trials/">discoveries.txt</a> has each item's rule. xb-tools\shop_stock.py reads them from the disc.</p>

## Stage Trials Give You Courses

<p class="art">Read from the code; names and rules from a player</p>

<ul>
<li>A Stage Trial opens when your stage progress reaches 100. It's for your current stage + 1.
</li>
<li>Passing takes you to the next stage and gives you a course. You own it straight away, without buying it or playing the shop's rounds. If you already own it, you get no course.
</li>
<li>Your score must be at or below the limit. It's probably your score against par.
</li>
<li>Trials 5-9 use the back tees.
</li>
<li>Tested in play: after passing trial 1, a player got Aloha Beach and the Student rank. The other trials' rewards were also tested in play (the user's report, 2026-12-02).
</li></ul>

<table>
<tr><th>Trial</th><th>Played on</th><th>Score limit</th><th>Course you get</th></tr>
<tr><td>1 Student</td><td>Fujizakura</td><td>+4</td><td>Aloha Beach Resort</td></tr>
<tr><td>2 National Amateur</td><td>Aloha Beach</td><td>+1</td><td>Silk Road Classic</td></tr>
<tr><td>3 World Amateur</td><td>Silk Road</td><td>+1</td><td>Western Valley C.C.</td></tr>
<tr><td>4 Pro</td><td>Western Valley</td><td>-3</td><td>Blue Lagoon C.C.</td></tr>
<tr><td>5 Seeded Pro</td><td>Blue Lagoon</td><td>0</td><td>Bagpipe Classic</td></tr>
<tr><td>6 National Champion</td><td>Bagpipe Classic</td><td>-3</td><td>Wild Green C.C.</td></tr>
<tr><td>7 Major</td><td>Wild Green</td><td>-4</td><td>United Forest G.C.</td></tr>
<tr><td>8 World Star</td><td>United Forest</td><td>-5</td><td>Day Dream G.C.</td></tr>
<tr><td>9 King</td><td>Day Dream</td><td>-6</td><td>none</td></tr>
</table>

<p class="line" style="margin-left:2em">Special rules (the number in brackets is the rule setting on the disc):</p>
<table>
<tr><td>2</td><td>hitting a tree costs 2 strokes (0x4)</td></tr>
<tr><td>3</td><td>Phoebe only (0x20)</td></tr>
<tr><td>5</td><td>landing in a sand trap costs 2 strokes (0x2)</td></tr>
<tr><td>6</td><td>landing in the rough costs 2 strokes (0x1); also needs 2,800 points (see below)</td></tr>
<tr><td>7</td><td>Mel only (0x20)</td></tr>
<tr><td>8</td><td>no backspin (0x10)</td></tr>
</table>
<p class="line" style="margin-left:2em">Trials 1, 4 and 9 have no special rule, but trial 9 needs a chip-in birdie (see below).</p>

<ul>
<li>TRIAL 6 also needs at least 2,800 points in total (0x5127D8).
</li>
<li>TRIAL 9 also needs a chip-in birdie. The code checks for at least 1 hole under par with a flag set, so a chip-in for eagle or better should count too.
</li>
<li>MOCHI'S special reward makes the same check on at least 2 holes. A player confirmed this with chip-in birdies: one didn't work, but two did.
</li></ul>

<p>Where this comes from:</p>
<ul>
<li>A player who knows the trials gave their names and special rules, which all fit the rule settings. A player also explained the 2,800 points and trial 9's chip-in birdie. The code that sets the points total and the hole flag hasn't been traced.
</li>
<li>Stage progress is at 0x51BEA0. The trials are in SYSTEM.BIN 0x364E90, 20 bytes each. The course rewards are in GAME.BIN at 0x67C04C-0x67C0E0 and 0x6647A4-0x6647F0, with their table at 0x6BBC10.
</li>
<li>For 0x20, the setting's top byte is the golfer's number (0 = Phoebe, 12 = Mel).
</li>
<li>The no-backspin check (GAME.BIN 0x648978) removes any backspin from the shot. How the other rules are applied hasn't been fully traced.
</li>
<li>The Stage Trial course list doesn't include Kawana.
</li></ul>

## Courses That Aren't in the Shop

<p class="art">Read from the code, partly tested</p>

<p>YOU START WITH Mt. Sakura, Northern Fox, Fujizakura and Samurai. These and Mini Golf 1 were tested in play. A new game gives these courses the same state as the starting clubs (SYSTEM.BIN 0x2E4D60-0x2E4D9C for the first three).</p>

<p>KAWANA HOTEL G.C. is a special reward. It takes 10 rounds that count, on any course. Tested in play (the user's report, 2026-12-02).</p>
<ul>
<li>In the code, if you don't own it, a games counter (0x51BEA4) needs to be at least 9 when the round's rewards are checked (GAME.BIN 0x67CF38-0x67CF74). This fits 10 rounds if each round is only added to the counter after its rewards are checked. That's likely: the only +1 found is in the menu code (OFFMN.BIN 0x582820-0x58284C), but what calls it wasn't traced. So the 10th round that counts would be the first one checked with the counter at 9.
</li>
<li>These add 1: Tournament, Stage Trial, VS, the par 3 game (Samurai), mini-golf and one unidentified game type (7). Training and multiplayer don't (OFFMN.BIN 0x5BEF70, a menu routine). Mode names come from the menu order and help text.
</li>
<li>In a save checked before and after one VS win, the counter went from 4 to 5.
</li>
<li>LIKELY this is the "Total number of Tournament/VS/Mini-golf games played" record. It fits, but wasn't traced.
</li></ul>

## Loyalty

<p class="line">Using a golfer or caddie often raises their loyalty (the heart next to their name on the select screen).</p>
<p class="line" style="margin-left:1em">"Frequent use of a character or caddie will strengthen your bond with them. Many changes will follow." "The love to &lt;name&gt; becomes deep."</p>

## Tournament Ranks and HSG Titles

<p class="line">The TOURNAMENT RANKS stored on the disc, in order:</p>
<p class="line" style="margin-left:1em">Rookie, Student, National Amateur, World Amateur, Pro, Seeded Pro, National Champion, Major, World Star, King</p>

<p class="line">The HSG TITLES are a separate rank that you can earn offline (earlier versions called them online titles). <a href="../../guides/hsg-rank/">hsg rank.txt</a> explains how to earn each one, including HSG Man:</p>
<p class="line" style="margin-left:1em">HSG Sub-rank 1-5, HSG Rank 1-5, HSG Master, HSG Shogun, HSG King, HSG Mighty, HSG Almighty, HSG Man</p>

## Oddities

<p>The master item list has a name, "Erika", that matches no golfer, caddie or item. Why isn't known. It isn't a shop item: an earlier <a href="../../game/items/#all-shop-prices">shop prices.csv</a> gave the Pinch-hit Coupon's slot this name by mistake.</p>

## Not Decoded Yet

<ul>
<li>What game type 7 is.
</li>
<li>Whether all the rounds that save records count towards courses and capsules.
</li></ul>
<p>If you know either of these from playing, post it in #hsgf-archive and it can be added.</p>
