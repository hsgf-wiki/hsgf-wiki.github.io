# Tournament Prizes

<p class="source-title">TOURNAMENT PRIZES - Hot Shots Golf Fore! (North American version)</p>

## Quick Answer

<ul>
<li>Finish 1ST IN A TOURNAMENT to get a prize draw.
</li>
<li>It uses prizes you don't own yet, from your tournament rank and every rank before it.
</li>
<li>You own your prize straight away. It doesn't go to the shop first.
</li>
<li>For A-class and Special clubs, you need the class below first.
</li>
<li>If fewer than 9 prizes are left, one Pinch-hit Coupon is added.
</li>
<li>All of this was read from the code. A project co-owner reports that these rules work in the game (2026-12-02).
</li></ul>

## All 38 Prizes

<table>
<tr><td>0 Rookie</td><td>Big Air Club (B-class), Turbo Spin Club (B-class), Straight Ball, Wallpaper Set 1</td></tr>
<tr><td>1 Student</td><td>100t Hammer Club (B-class), Beginners Ball, Big Air Ball, Mel's costume</td></tr>
<tr><td>2 National Amateur</td><td>Pin Hole Club (B-class), Sidespin Ball, Tiffany's costume, Replay Cam A</td></tr>
<tr><td>3 World Amateur</td><td>Pin Hole Ball, Turbo Spin Ball, Sophie, Wallpaper Set 2</td></tr>
<tr><td>4 Pro</td><td>Turbo Spin Club (A-class), Infinity Club (B-class), Simon, HSG CD/Music</td></tr>
<tr><td>5 Seeded Pro</td><td>Clank, Kayla, Extra Video, Replay Cam B</td></tr>
<tr><td>6 National Champion</td><td>Big Air Club (A-class), Pin Hole Club (A-class), 100t Hammer Club (A-class), Landing Grid</td></tr>
<tr><td>7 Major</td><td>Turbo Spin Club (Special), Infinity Club (A-class), Infinity Ball, Mike's costume</td></tr>
<tr><td>8 World Star</td><td>Big Air Club (Special), Pin Hole Club (Special), Kaz, Daxter</td></tr>
<tr><td>9 King</td><td>Infinity Club (Special), 100t Hammer Club (Special)</td></tr>
</table>

<p>The prize list says Lin's costume at National Amateur, but the code gives Tiffany's instead. Why isn't known.</p>

## Finish in the Top 10 to Open Stage Trials

<p>Each top 10 Tournament finish adds progress, until you reach King. At 100, you can take your next Stage Trial. Passing it takes 100 off. The game's name for this progress isn't known. This is how much each finish adds at each rank:</p>

<table>
<tr><th>Finish</th><th>Rookie</th><th>Student</th><th>Nat. Am.</th><th>World Am.</th><th>Pro</th><th>Seeded</th><th>Champion</th><th>Major</th><th>World Star</th></tr>
<tr><td>1st</td><td>65</td><td>55</td><td>45</td><td>39</td><td>34</td><td>30</td><td>27</td><td>25</td><td>23</td></tr>
<tr><td>2nd</td><td>42</td><td>35</td><td>29</td><td>25</td><td>22</td><td>19</td><td>17</td><td>16</td><td>14</td></tr>
<tr><td>3rd</td><td>35</td><td>30</td><td>24</td><td>21</td><td>18</td><td>16</td><td>14</td><td>13</td><td>12</td></tr>
<tr><td>4th</td><td>29</td><td>24</td><td>20</td><td>17</td><td>15</td><td>13</td><td>12</td><td>11</td><td>10</td></tr>
<tr><td>5th</td><td>22</td><td>19</td><td>15</td><td>13</td><td>11</td><td>10</td><td>9</td><td>8</td><td>8</td></tr>
<tr><td>6-10th</td><td>16</td><td>13</td><td>11</td><td>9</td><td>8</td><td>7</td><td>6</td><td>6</td><td>5</td></tr>
</table>

## Two Special Rewards

<p>These come from meeting a goal, not from the prize draw. Both can also come into stock in the shop: Mini-golf 2 at Major and Replay Cam C at World Star.</p>
<ul>
<li>MINI-GOLF 2: score 120 or more in one mini-golf round. On Mini-golf 1, the rating cutoffs are 200, 161, 120, 81 and 41, so 120 is the third-highest. (Mini-golf 2 uses 250, 201, 151, 101 and 51.)
</li>
<li>REPLAY CAM C: chip in for par or better this round, and have a saved chip-in (par or better) on at least 4 other courses. They can be from different rounds. Any hole-out without the putter should count. This round can't be in VS Mode or mini-golf. Which modes save the chip-ins from other courses wasn't fully traced.
</li></ul>

## In the Code

<p class="art">GAME.BIN, unless marked</p>

<ul>
<li>Draw: 0x67B8B0 sets the value at 0x6D1C40 to 0 for 1st place in mode 2 (Tournament). 0x662190 then calls 0x67CB50, which builds the prize list. Prizes are at 0x6BBD40.
</li>
<li>Progress: 0x67C180, with its table at 0x6BBBA7 + 9 x finish + rank. Progress is saved at 0x51BEA0.
</li>
<li>Mini-golf 2: 0x67D1AC checks for mode 7 and at least 120 at 0x512502. 0x662190 shows that mode 7 is mini-golf: it saves nine hole scores, play counts and holes-in-one. It also saves this value as the best total if it's higher (0x52B780 or 0x52B784). The cutoffs are in SYSTEM.BIN at 0x32B190.
</li>
<li>Replay Cam C: 0x67D8B0-0x67D96C checks +772 in this round's record (0x5127E4) and the other courses' saved records. +772 is the longest chip-in. 0x5643A8-0x5644B8 updates it when the ball is holed without the putter (club 13), for par or better, if the starting distance to the pin is longer. OFFMN.BIN 0x5B5C80 converts it to yards.
</li></ul>

### The Prize Draw, Step by Step

<ul>
<li>0x67CB50 lists every prize at or below your stage (byte 0x51BE9C) that you don't own. For clubs, you must already have the class below. If there are fewer than 9, it adds one Pinch-hit Coupon. Then it shuffles the list.
</li>
<li>You own your prize (0x67DC10) straight away. It isn't put in the shop.
</li>
<li>Password XKWGFZ, "lowers the tournament stage", is handled by code that changes the same byte.
</li>
<li>Swapped prize: at stage 2, the table says Lin's costume (reward 69). The ownership check (0x67CBAC) and the code that gives the prize (0x6659E4) both replace it with Tiffany's (reward 65). The reason isn't known.
</li></ul>
