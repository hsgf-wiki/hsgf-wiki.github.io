# Unused Betting Modes


<p class="in-short"><strong>In short:</strong> Five of the game's six bets still have scoring code, but nothing was found that lets a player turn them on. The display for the results is never created either.</p>
<p class="line"><b class="mark sure">Confirmed in code</b>, except where marked. Two bets were tried in play with a code, but showed nothing new.</p>

<p>Text</p>
<ul>
<li>GAME.BIN (0x6C7358 onward) has six Japanese bet names: win/loss, skins, Nassau, Olympic, nearest the pin and long drive. Nearby is award text, such as the top total or hole score, winning nearest the pin or long drive, the top score for the front or back nine, the Olympic medals (diamond, gold, silver, bronze and iron), and "+N pts."
</li>
<li>MENU.BIN has English help text: "Betting applied. Multiple selections allowed." It's entry 424 in the help table (0x554E20), between points match (422) and HSG rules (426). <b class="mark maybe">Likely</b> betting was planned as an option on the match settings screen. No menu code that uses entry 424 was found, but code that works out the entry number in another way can't be ruled out.
</li></ul>

<p class="line">Settings (14 bytes each: +0 on/off, +2 amount, +6 each player's total, 2 bytes per player)</p>
<table>
<tr><td>0x51BDCC</td><td>nearest the pin</td></tr>
<tr><td>0x51BDDA</td><td>long drive</td></tr>
<tr><td>0x51BDE8</td><td>win/loss</td></tr>
<tr><td>0x51BDF6</td><td>skins</td></tr>
<tr><td>0x51BE04</td><td>Nassau</td></tr>
</table>
<p class="line" style="margin-left:1em">Olympic has no setting.</p>

<p>How it works</p>
<ul>
<li>0x60F670 works out the results. Its 8 calls to 0x60F130 use these bet types: nearest the pin (2), long drive (3), win/loss (0, twice), skins (1), and Nassau (4, 5 and 6). Nassau checks for 9 or 18 holes, and <b class="mark maybe">Likely</b> needs a full 18-hole round.
</li>
<li>0x60F130 can show the bet's name, the award and the points. It also adds the points to the player's total for that bet, unless a check at 0x6CD97C, 0x6CD9DA and +4656 stops it (not worked out). What the totals are used for is <b class="mark open">Open</b>.
</li>
<li>Win/loss and skins use the amount and the number of players. Nearest the pin, long drive and Nassau pass 1 instead. Whether their amounts are used somewhere else is <b class="mark open">Open</b>.
</li>
<li>Win/loss, nearest the pin and long drive work in modes 0 and 1. Skins and Nassau only work in mode 0. Nearest the pin only counts on par 3s (0x60FA50). <b class="mark maybe">Likely</b> long drive only counts on par 5s (0x60FAF0).
</li>
<li>From the menu's order and help text, <b class="mark maybe">Likely</b> mode 0 includes multiplayer Stroke Play (menu result 32, game type 8), and mode 1 is the two-player match mode (menu result 33, game type 9).
</li>
<li><b class="mark maybe">Likely</b> Olympic was never finished, or its scoring was removed. Types 7-11 have text, but none of the 8 calls use them, and the code that adds up the totals only handles types 0-6.
</li></ul>

<p>Can players turn it on? <b class="mark maybe">Likely</b> not in the normal game.</p>
<ul>
<li>The only code found that turns bets on is the developer setup (0x56BCFC-0x56BD48), which <b class="mark maybe">Likely</b> never runs (<a href="../../../guides/discoveries/developer-menu/">Reset Buttons and Developer Menu</a>). It turns on all five, with an amount of 1,000 each. Nothing that turns bets on was found in the offline or online menus.
</li>
<li>The other code found that changes these settings only clears them: SYSTEM.BIN 0x2E19C8, 0x2E1F58, 0x2E2B74, 0x36B4D0, 0x36B51C and 0x36B700, and GAME.BIN 0x559AF0. SYSTEM.BIN 0x2E182C and 0x36B564, and MENU.BIN 0x53F920, clear a block that includes most of them.
</li>
<li>A write through a calculated address can't be ruled out. This section only covers the North American version.
</li></ul>

<p>Tested in PCSX2 (2026-11-29)</p>
<ul>
<li>A player tried a code for nearest the pin, then one for long drive. Each writes its bet's on byte and amount. They only saw the usual comparison of who was closer or hit it further, which appears without codes too. No bet text or points appeared, and nothing froze. The other three bets weren't tested.
</li>
<li>Why (from the code): turning a bet on isn't enough. The bet display and scoring code (0x60F670) are both part of on-screen item 11 (table 0x6C6F90, made at 0x604FDC), which is never requested. The game creates these items with 0x604910. All 33 direct calls use fixed numbers, and none of them is 11. No stored pointer to 0x604910 was found in GAME.BIN either.
</li>
<li>So making betting work would also mean creating item 11. This hasn't been tried.
</li>
<li>Items 6, 13, 15, 29 and 30 are never requested either. Item 6 goes to the same place as an invalid number. What 13, 15, 29 and 30 are is <b class="mark open">Open</b>.
</li>
<li>The usual comparison is set up separately (0x60BF94-0x60C010), on par 3s and par 5s. It only checks the nearest the pin and long drive settings if the flag at 0x513D18 is on. That flag comes from 0x51BC99, and <b class="mark maybe">Likely</b> means online play.
</li></ul>

<p>Was it already known? As far as we can tell, these modes weren't documented before, but don't call them undiscovered.</p>
<ul>
<li>One English web search found no mention. On 2026-11-29, a player who had checked TCRF said it doesn't mention them. Japanese sites weren't searched, and the Japanese version hasn't been checked.
</li></ul>
