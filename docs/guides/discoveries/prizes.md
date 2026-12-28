# Tournament prizes


<p class="in-short"><strong>In short:</strong> Finishing 1st in a Tournament gives you a prize draw, with something from your rank or below. It uses 38 prizes (GAME.BIN 0x6BBD40), each with a lowest stage (0-9, Rookie to King; see section <a href="../../../guides/discoveries/shop-and-stage-trials/">4</a>).</p>
<p class="line"><b class="mark sure">Confirmed in code</b>, and <b class="mark sure">Tested in play</b> (the user's report, 2026-12-02). The draw is for 1st place in mode 2 (Tournament): 0x67B8B0 and 0x662190.</p>

<table>
<tr><td>Stage 0</td><td>Big Air Club (B), Turbo Spin Club (B), Straight Ball, Wallpaper Set 1</td></tr>
<tr><td>Stage 1</td><td>100t Hammer Club (B), Beginners Ball, Big Air Ball, Mel's costume</td></tr>
<tr><td>Stage 2</td><td>Pin Hole Club (B), Sidespin Ball, Tiffany's costume (see below), Replay Cam A</td></tr>
<tr><td>Stage 3</td><td>Pin Hole Ball, Turbo Spin Ball, Sophie, Wallpaper Set 2</td></tr>
<tr><td>Stage 4</td><td>Turbo Spin Club (A), Infinity Club (B), Simon, HSG CD/Music</td></tr>
<tr><td>Stage 5</td><td>Clank, Kayla, Extra Video, Replay Cam B</td></tr>
<tr><td>Stage 6</td><td>Big Air Club (A), Pin Hole Club (A), 100t Hammer Club (A), Landing Grid</td></tr>
<tr><td>Stage 7</td><td>Turbo Spin Club (Special), Infinity Club (A), Infinity Ball, Mike's costume</td></tr>
<tr><td>Stage 8</td><td>Big Air Club (Special), Pin Hole Club (Special), Kaz, Daxter</td></tr>
<tr><td>Stage 9</td><td>Infinity Club (Special), 100t Hammer Club (Special)</td></tr>
</table>

<ul>
<li>0x67CB50 lists every prize at or below your stage (byte 0x51BE9C) that you don't own. For clubs, you must already have the class below. If there are fewer than 9, it adds one Pinch-hit Coupon. Then it shuffles the list.
</li>
<li>You own your prize (0x67DC10) straight away. It isn't put in the shop.
</li>
<li>Password XKWGFZ, "lowers the tournament stage", is handled by code that changes the same byte.
</li>
<li>Swapped prize: at stage 2, the table says Lin's costume (reward 69). The ownership check (0x67CBAC) and the code that gives the prize (0x6659E4) both replace it with Tiffany's (reward 65). The reason isn't known.
</li></ul>
