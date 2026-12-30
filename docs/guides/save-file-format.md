# Save File Format

<p class="source-title">SAVE FILE FORMAT - Hot Shots Golf Fore! (North American version)</p>

## Quick Answer

<p>This shows where your progress is stored on the memory card. The most useful values are your HSG title (byte 73), XP (bytes 74-75) and tournament rank (byte 76).</p>

<p>DON'T EDIT A SAVE BY HAND. The game compares a check value (byte 0x1F190) when it loads, so a changed save may not load. Always back up your memory card first.</p>

<p>This comes from the code that builds each save (MENU.BIN 0x550DA0), compared with six real saves, which were only read. "LIKELY" means it's partly a guess. Some parts haven't been worked out.</p>

## The Files

<ul>
<li>The save folder is BASCUS-97401.
</li>
<li>Your five save slots are save1 to save5, each 127,380 bytes (0x1F194). In the test save, the unused slots checked (save2 and save3) were all zeros.
</li>
<li>The other files include the memory card icons.
</li></ul>

## Where Things Are

<p>Byte numbers count from 0. "16-bit" and "32-bit" numbers are stored with the lowest byte first.</p>

<table>
<tr><th>Byte</th><th>Size</th><th>What it is</th></tr>
<tr><td>0</td><td>1</td><td>1 if the slot is in use</td></tr>
<tr><td>1</td><td>up to 13</td><td>player name, in the game's own letters (A = 0x20, B = 0x21 ...)</td></tr>
<tr><td>73</td><td>1</td><td>HSG title, 0 (Sub-rank 1) to 15 (HSG Man)</td></tr>
<tr><td>74</td><td>16-bit</td><td>HSG rank XP, 0 to 300</td></tr>
<tr><td>76</td><td>1</td><td>tournament rank, 0 (Rookie) to 9 (King)</td></tr>
<tr><td>80</td><td>32-bit</td><td>Stage Trial progress (see <a href="../../guides/discoveries/shop-and-stage-trials/">Shop, Stage Trials and Course Awards</a>)</td></tr>
<tr><td>84</td><td>32-bit</td><td>games played (LIKELY "No. of Games" on the Status screen). In the code, this is the counter that unlocks Kawana at 9.</td></tr>
<tr><td>88</td><td>16-bit</td><td>first-place finishes in Tournament mode, up to 999 (GAME.BIN 0x67BE50). LIKELY "No. of Wins" on the Status screen.</td></tr>
<tr><td>124</td><td>32-bit</td><td>points (LIKELY)</td></tr>
<tr><td>128</td><td>59</td><td>items, one byte each. Items 1-24 are the golfers' costumes, in the golfer order in <a href="../../game/golfers/#exact-numbers">golfer names.csv</a>. See "States".</td></tr>
<tr><td>187</td><td>1</td><td>next to the items (LIKELY the number of Pinch-hit Coupons)</td></tr>
<tr><td>212</td><td>13</td><td>courses you own, in course order</td></tr>
<tr><td>225</td><td>13</td><td>back tees unlocked, 1 for each course</td></tr>
<tr><td>238</td><td>13</td><td>mirrored course unlocked, 1 for each course</td></tr>
<tr><td>251</td><td>13</td><td>Advanced Mode unlocked, 1 for each course</td></tr>
<tr><td>264</td><td>10</td><td>caddies you own, in the order in <a href="../../game/caddies/#file-codes">caddie names.csv</a> (Amy first)</td></tr>
<tr><td>274</td><td>10</td><td>caddie loyalty state (see "Loyalty")</td></tr>
<tr><td>284</td><td>24</td><td>golfer states (see "Golfers")</td></tr>
<tr><td>504</td><td>63,280</td><td>score and play records (see "Records")</td></tr>
<tr><td>0xF928</td><td>2 x 32-bit</td><td>best Mini-golf 1 and 2 results, -1 if none. Higher is better (GAME.BIN 0x6630BC-0x66310C).</td></tr>
<tr><td>0xF9E4</td><td>24 x 16-bit</td><td>times each golfer has been used</td></tr>
<tr><td>0xFA14</td><td>10 x 16-bit</td><td>times each caddie has been used</td></tr>
<tr><td>0xFA28</td><td>11 x 16-bit</td><td>Tournament games at each rank (Rookie first), then the total</td></tr>
<tr><td>0x1F190</td><td>32-bit</td><td>check value</td></tr>
</table>

<p>The 11 Tournament counters (SYSTEM.BIN 0x2E43F0) were checked in all six saves. The first 10 always added up to the last one.</p>

## States

<p class="line">Items, courses and caddies use these numbers:</p>
<table>
<tr><td>1</td><td>what most items start with</td></tr>
<tr><td>2</td><td>in stock</td></tr>
<tr><td>3</td><td>in stock and already shown to you (LIKELY)</td></tr>
<tr><td>4</td><td>owned</td></tr>
<tr><td>5</td><td>owned from the start</td></tr>
</table>

<p>The most complete save owns all 59 items except three, so it doesn't point to any hidden ones:</p>
<ul>
<li>Ratchet's and Jak's costume slots. Neither has a known costume, or a known way to unlock one.
</li>
<li>Item 58 (the Pinch-hit Coupon, which you buy and use up).
</li></ul>

## Golfers

<p class="line">Each golfer has one byte, with a number in each half:</p>
<table>
<tr><td>low half</td><td>0 = not unlocked, 2 = usable, 3 = half loyalty (5+ uses), 4 = full loyalty (10+ uses)</td></tr>
<tr><td>high half</td><td>2 = beaten on Hard in VS Mode, 0 = not beaten on Hard</td></tr>
</table>
<p>For example, 0x24 means full loyalty and beaten on Hard. Written as a normal number, that's 36.</p>
<ul>
<li>In all six saves, every usable golfer's low half matched their number of uses.
</li>
<li>In the save with the most Hard wins (22), Ratchet's and Jak's high halves are still 0. A player says you can't play against Hard versions of them.
</li></ul>

## Loyalty: Clank and Daxter Start With 10 Uses

<p class="line">A new game sets CLANK'S AND DAXTER'S USE COUNTS TO 10 (SYSTEM.BIN 0x2E12E4-0x2E12FC).</p>
<p class="line" style="margin-left:19em">CONFIRMED IN CODE AND IN A REAL SAVE</p>
<ul>
<li>The loyalty code treats 10 uses as full loyalty, so by that rule THEY START AT FULL LOYALTY.
</li>
<li>A test save that didn't own either of them had exactly 10 uses for each. The other unused caddies had 0.
</li>
<li>LIKELY this is why they're the only caddies without a loyalty password: they'd have nothing to gain.
</li>
<li>We haven't searched for whether anyone found this before.
</li></ul>

<p>Byte 274 holds the caddie loyalty states:</p>
<ul>
<li>Once you own them, the other eight caddies use the same steps as the golfers (2, 3 and 4).
</li>
<li>In saves that own Clank and Daxter, theirs stay at 1, even with 33 to 121 uses. What that 1 does, and whether the menu shows them at full loyalty, isn't known.
</li></ul>

## Records

<p>From byte 504, there are 14 blocks of 4,520 bytes:</p>
<ul>
<li>Block 0 is LIKELY your overall totals.
</li>
<li>Blocks 1-13 are the courses, in this order: Mt. Sakura, Aloha Beach, Western Valley, Bagpipe Classic, United Forest, Northern Fox, Day Dream, Wild Green, Silk Road, Blue Lagoon, Fujizakura, Kawana and Samurai.
</li></ul>

<p class="line">Each course block has five records of 904 bytes:</p>
<table>
<tr><td>+0</td><td>combined record for the course (LIKELY)</td></tr>
<tr><td>+904</td><td>front tees, Normal Mode</td></tr>
<tr><td>+1808</td><td>front tees, Advanced Mode</td></tr>
<tr><td>+2712</td><td>back tees, Normal Mode</td></tr>
<tr><td>+3616</td><td>back tees, Advanced Mode</td></tr>
</table>

<p class="line">Your best score on a hole, compared with par, is a signed 32-bit number at:</p>
<p class="line" style="margin-left:1em">504 + 4520 x (course + 1) + the record's number + 40 x hole + 36</p>
<ul>
<li>Courses count from 0 (Mt. Sakura) and holes count from 1. "The record's number" is the + number above.
</li>
<li>-1 is a birdie, -2 an eagle and -3 an albatross. In these saves, 99 LIKELY means there's no score.
</li>
<li>To get your course experience, count the holes where the Normal or Advanced record is below 0. Count each set of tees separately. <a href="../../guides/hsg-rank/">HSG Rank</a> explains what it's used for.
</li></ul>

## Not Worked Out Yet

<ul>
<li>Most of the numbers in each record. They probably include drives, putts and perfect impacts.
</li>
<li>Bytes 90-123, 188-211 and 308-503, and most of the data after 0xFA3E.
</li>
<li>How the check value is calculated.
</li>
<li>What the caddie loyalty state of 1 means for Clank and Daxter.
</li></ul>
