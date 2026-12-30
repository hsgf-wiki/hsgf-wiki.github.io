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
<tr><td>HSG titles</td><td>see <a href="../../guides/hsg-rank/">HSG Rank</a></td></tr>
</table>

<p>This comes from the game's help text (quoted exactly), the shop price table, the code and players. All of these unlock rules were tested in play (2026-12-02). <a href="../../guides/discoveries/">Discoveries</a> has the full stock list, prizes, special rewards and a secret unlock-everything name.</p>

## Golfers and Costumes (VS Mode)

<ul>
<li>Beat a golfer in VS Mode (Normal) to unlock them.
</li>
<li>Beat them again in Hard Mode for their costume. The shop also sells costumes (see <a href="../../game/items/#all-shop-prices">shop prices.csv</a>).
</li>
<li>RATCHET AND JAK HAVE NO KNOWN COSTUMES, only slots in the item list. A player says you can't play against Hard versions of them.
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

<p>Tested in play (2026-12-02). The Rookie shop's stock, and four items after reaching Student, were also confirmed in recorded tests.</p>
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
<li>PASSWORDS can also put many items in stock (see <a href="../../guides/passwords/">Passwords</a>).
</li></ul>

<p><a href="../../guides/discoveries/shop-and-stage-trials/">Shop, Stage Trials and Course Awards</a> has each item's rule. xb-tools\shop_stock.py reads them from the disc.</p>

## Stage Trials Give You Courses

<p class="art">Read from the code and tested in play</p>

<ul>
<li>A Stage Trial opens when your stage progress reaches 100. <a href="../../guides/tournament-prizes/#finish-in-the-top-10-to-open-stage-trials">Top 10 Tournament finishes</a> add to it.
</li>
<li>Passing takes you to the next rank. The first eight trials also give you a course. You own it straight away, without buying it or playing the shop's rounds. If you already own it, you get no course.
</li>
<li>The <a href="../../guides/discoveries/shop-and-stage-trials/#stage-trials-give-you-courses">table of all nine trials</a> has the course, tees, score limit, reward and special rule of each one.
</li></ul>

## Courses That Aren't in the Shop

<p>YOU START WITH Mt. Sakura, Northern Fox, Fujizakura, Samurai and Mini Golf 1.</p>

<p>KAWANA HOTEL G.C. takes 10 rounds that count, on any course. Training and multiplayer don't count. <a href="../../guides/discoveries/special-rewards/#kawana-in-the-code">How the game counts them</a> is on the Special Rewards page.</p>

## Loyalty

<p class="line">Using a golfer or caddie often raises their loyalty (the heart next to their name on the select screen).</p>
<p class="line" style="margin-left:1em">"Frequent use of a character or caddie will strengthen your bond with them. Many changes will follow." "The love to &lt;name&gt; becomes deep."</p>

## Tournament Ranks and HSG Titles

<p class="line">The TOURNAMENT RANKS stored on the disc, in order:</p>
<p class="line" style="margin-left:1em">Rookie, Student, National Amateur, World Amateur, Pro, Seeded Pro, National Champion, Major, World Star, King</p>

<p class="line">The HSG TITLES are a separate rank that you can earn offline (earlier versions called them online titles). <a href="../../guides/hsg-rank/">HSG Rank</a> explains how to earn each one, including HSG Man:</p>
<p class="line" style="margin-left:1em">HSG Sub-rank 1-5, HSG Rank 1-5, HSG Master, HSG Shogun, HSG King, HSG Mighty, HSG Almighty, HSG Man</p>

## Oddities

<p>The master item list has a name, "Erika", that matches no golfer, caddie or item. Why isn't known. It isn't a shop item: an earlier <a href="../../game/items/#all-shop-prices">shop prices.csv</a> gave the Pinch-hit Coupon's slot this name by mistake.</p>

## Not Decoded Yet

<ul>
<li>What <a href="../../guides/discoveries/special-rewards/#kawana-in-the-code">game type 7</a> is.
</li>
<li>Whether all the rounds that save records count towards courses and capsules.
</li></ul>
<p>If you know either of these from playing, post it in #hsgf-archive and it can be added.</p>
