# Beginners and Everybody's Clubs


<p class="line"><b class="mark sure">Confirmed in code</b> AND BY IN-GAME SCREENSHOTS</p>
<p>Their values in the club table (SYSTEM.BIN 0x363470) are all zeros. When the game starts, 0x3674B0 fills in the real ones:</p>

<table>
<tr><th>Club</th><th>Power</th><th>Control</th><th>Impact</th><th>Spin</th><th>Copied from</th></tr>
<tr><td>Beginners</td><td>-0.04</td><td>0</td><td>+0.15</td><td>0</td><td>0x363430</td></tr>
<tr><td>Everybody's</td><td>-0.06</td><td>+0.15</td><td>0</td><td>0</td><td>0x363450</td></tr>
</table>
<p class="line" style="margin-left:1em">(Control: lower is straighter. The Standard Club is also filled in this way, with all zeros.)</p>

<p>Every bar in a player's Items screen screenshots is within about 2 points of the game's club bar formula (OFFMN.BIN 0x588B08-0x588FA0), roughly as close as a bar can be read by eye. "Special" is the class shown.</p>

<table>
<tr><th>Club</th><th>Calculated (P / C / I / S)</th><th>Read from the screenshots</th></tr>
<tr><td>Standard</td><td>50 / 50 / 50 / 50</td><td>50 / 50 / 50 / 50</td></tr>
<tr><td>Everybody's</td><td>0 / 25 / not shown / 50</td><td>0 / 26 / not shown / 50</td></tr>
<tr><td>Beginners</td><td>17 / 50 / 100 / 50</td><td>18 / 50 / 100 / 50</td></tr>
<tr><td>Big Air (Special)</td><td>88 / 50 / 0 / 50</td><td>89 / 50 / 0 / 50</td></tr>
<tr><td>Pin Hole (Special)</td><td>50 / 100 / 0 / 50</td><td>50 / 100 / 0 / 50</td></tr>
<tr><td>Turbo Spin (Special)</td><td>50 / 50 / 0 / 100</td><td>50 / 50 / 0 / 100</td></tr>
<tr><td>Infinity (Special)</td><td>75 / 80 / 0 / 75</td><td>76 / 81 / 0 / 76</td></tr>
<tr><td>100t Hammer (Special)</td><td>100 / 0 / 27 / 0</td><td>100 / 0 / 27 / 0</td></tr>
</table>

<p>The Everybody's Club control bar is a fixed 25 in the code. It isn't worked out from its control value.</p>

<p class="line">Balls, read from the screenshots only (the ball bar code hasn't been decoded):</p>
<table>
<tr><td>Standard 50/50/50/50</td><td>Beginners 35/50/75/50</td><td>Big Air 70/26/50/50</td><td>Pin Hole 50/81/50/50</td></tr>
<tr><td>Turbo Spin 50/26/50/76</td><td>Infinity 64/71/50/64</td><td>Straight 50/50/50/50</td><td>Sidespin 50/26/50/50</td></tr>
</table>
<p>The club formula, used on the ball values in "<a href="../../../game/items/#club-and-ball-numbers">club and ball stats.csv</a>", also comes within about 2 points.</p>
