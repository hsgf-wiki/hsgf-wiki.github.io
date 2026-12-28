# Reset Buttons and Developer Menu


<p class="in-short"><strong>In short:</strong> No button combination that unlocks anything was found. There's a reset combination, and a full developer menu that a cheat code can open.</p>

<p class="line">RESET: L1 + L2 + R1 + R2 + Select + Start</p>
<p class="line"><b class="mark sure">Confirmed in play</b> (2026-11-29). The menu version is also <b class="mark sure">Confirmed in code</b>, except where marked.</p>
<ul>
<li>Hold the four shoulder buttons, then press Select and Start. SAVE FIRST, because the title screen's code can also reset the progress in memory.
</li>
<li>In play: from the menus, it goes to the title screen. During a round, it goes back to the main menu.
</li>
<li>SYSTEM.BIN 0x2B8280 checks all 8 possible controllers. All six buttons must be down (0x90F), and Select or Start must be newly pressed.
</li>
<li>Its only direct caller found is the menu (MENU.BIN 0x53F7B4), which then goes to screen 2, the title screen. It doesn't work on menu screens 1, 2, 15 and 19, or when the check at 0x2B3A90 (not worked out) fails.
</li>
<li>The in-round version's code hasn't been found, even with a second search on 2026-11-29. GAME.BIN doesn't call 0x2B8280. So this section's search method can miss button combinations.
</li>
<li>The button names use Sony's usual order, which fits the in-round code: 11 acts as Start and 12-15 as the D-pad. Whether this reset is in the manual or on other sites wasn't checked.
</li></ul>

## The Developer Menu

<p><b class="mark sure">Confirmed in code</b>, except where marked</p>
<p>On 2026-11-29, a player opened this in-round menu using the TCRF code below. Their screenshots show the main, sound and character pages. "In play" below means what those screenshots show. The other effects come from the code, and are <b class="mark maybe">Untested</b> in play.</p>

<p class="line">Its five text pages (picked at 0x593150) aren't drawn in mode 5 (<b class="mark maybe">Likely</b> Practice / training mode). The normal Practice menu uses some of the same code.</p>
<table>
<tr><td>0</td><td>Course</td><td>COURSE, HOLE, SEASON, TEE, MIRROR, PLAY, MENU (not in the screenshots)</td></tr>
<tr><td>1</td><td>Main</td><td>33 lines (in play)</td></tr>
<tr><td>2</td><td>Sound</td><td>opened from SOUND (page in play)</td></tr>
<tr><td>3</td><td>Character</td><td>opened from CHARA (page in play)</td></tr>
<tr><td>4</td><td>After-shot</td><td>NEXT, AGAIN, RESTART, HOLE OUT (not in the screenshots)</td></tr>
</table>

<p class="line">THE CHEAT CODE (already on The Cutting Room Floor, <a href="https://tcrf.net/Hot_Shots_Golf_Fore!">https://tcrf.net/Hot_Shots_Golf_Fore!</a>)</p>
<p class="line">This menu was already known. TCRF lists a code for the North American version (SCUS-97401):</p>
<table>
<tr><td>006CD5D0 00000001</td><td>turns on the master switch (see "Where the master switch is used")</td></tr>
<tr><td>D050E9B2 0000FFFB</td><td>only runs the next line if the value at 0x50E9B2 is FFFB. <b class="mark maybe">Likely</b> this means R3 is pressed: FFFB is R3 in the PS2's raw controller format. No code that uses this address was found, so the address itself wasn't confirmed.</td></tr>
<tr><td>0051BC91 00000000</td><td>changes the game mode to 0</td></tr>
</table>
<ul>
<li>TCRF's instructions: in training mode, once you're fully on a course, press R3, then L3. TCRF says the main menu can change various settings and characters, and play sounds and animations.
</li>
<li>This fits the code: R3 changes mode 5 to 0, so the pages can be drawn, then a quick tap of L3 can open the main page. Round setup allows the pages in mode 5 without the master switch, but after R3, the L3 shortcuts need it. To be safe, turn the code on before the round.
</li>
<li>If the round starts in mode 5, SHOT MENU also starts ON. The code only changes the mode. Other code checks the mode too, so what else this affects is <b class="mark open">Open</b>.
</li>
<li><b class="mark maybe">Likely</b> way to see the course page (<b class="mark maybe">Untested</b>): with the code on, start Practice and press R3 on the course settings before the hole. If the page is still open, its text should appear. If not, a new press of L3 should open it.
</li>
<li>Sources: the code and instructions first came from search summaries. On 2026-11-29, a player said they had checked TCRF, used the code in PCSX2 and opened the menu without a freeze. A search summary says GameHacking.org lists a code with the same R3-then-L3 instructions, credited to punk7890. That site refused the request (HTTP 403), so its code wasn't compared.
</li></ul>

<p>Opening and closing the pages</p>
<ul>
<li>Up and Down move, Left and Right change values, and Circle confirms.
</li>
<li>MAIN: a quick tap of L3 (0x55E364-0x55E390) opens it. It's checked in game state 1 (0x562604; <b class="mark maybe">Likely</b> while setting up a shot), and not for CPU players. This needs the master switch. A new press of Select works without it in mode 5, but only the normal Practice menu is drawn there.
</li>
<li>COURSE: outside mode 5, a new press of L3 (0x5604AC-0x5604CC) opens it, with the master switch on. It's checked in game state 0 (0x560010; <b class="mark maybe">Likely</b> before a hole starts), so it won't open while setting up a shot. Mode 5 reaches this code without L3 or the master switch.
</li>
<li>CLOSING: a quick tap of L3 closes the main, sound and character pages. A new press closes the course page, outside mode 5. Both need the master switch.
</li>
<li>Sound and character always start on the top line.
</li>
<li>If the flag at 0x513D18 is on (<b class="mark maybe">Likely</b> online play), the main page only lets you change the VTR line (0x5944D4-0x5944EC).
</li>
<li>A "quick tap" means letting go of L3 when its last count was under 10 frames. In the button timers (0x29D258-0x29D300), 0 is a new press and -1 is the frame a button is let go.
</li>
<li>CORRECTION: an earlier version of this file mixed up the course and main pages. It also said 0x6CD961 needs the master switch. In fact, round setup (0x559524-0x559584) turns it on if the mode is 5 OR the master switch is on, as long as 0x51BCC8 is 0.
</li></ul>

<p class="line">Course page (0x5934C0 input, 0x593E00 drawing)</p>
<table>
<tr><td>COURSE</td><td>only courses that pass the ownership check (0x2E51B0)</td></tr>
<tr><td>HOLE</td><td>1 up to the number of holes on that course</td></tr>
<tr><td>SEASON</td><td>SPRING, SUMMER, AUTUMN, WINTER</td></tr>
<tr><td>TEE</td><td>FRONT or BACK, if the check at 0x2E51E0 allows it (<b class="mark maybe">Likely</b> that the back tees are unlocked)</td></tr>
<tr><td>MIRROR</td><td>ON or OFF, if the check at 0x2E5210 allows it (<b class="mark maybe">Likely</b> that the mirrored course is unlocked)</td></tr>
<tr><td>PLAY</td><td>starts with the chosen settings. It only closes the page if the course, hole and season are the same as before.</td></tr>
<tr><td>MENU</td><td>leaves this page (choice 8). Where it goes wasn't traced.</td></tr>
</table>
<p class="line" style="margin-left:1em">Two more positions have no text line. Position 0 only works in mode 5 and turns on the setting at 0x6CDACB. Position 6 needs that setting on, and changes 0x6CDACC. What they do is <b class="mark open">Open</b>.</p>

<p class="line">Main page (0x594320 input, 0x5958F0 drawing), in order</p>
<table>
<tr><td>WIND DIRECTION</td><td>change it with an analog stick (which one is <b class="mark open">Open</b>). Shown from -180 to +180, and saved separately for each hole (0x6CDD80).</td></tr>
<tr><td>WIND FORCE</td><td>0-9, also saved for each hole (0x6CDD60)</td></tr>
<tr><td>CUP</td><td>picks a cup position, starting from 1. Outside mode 7, it skips positions too close to the ball.</td></tr>
<tr><td>WEATHER</td><td>SUNNY, CLOUDY, LIGHT RAIN or HEAVY RAIN</td></tr>
<tr><td>CHARACTER</td><td>changes the golfer. Choose one, then press Circle. Only mode 5 checks which golfers are allowed (0x594C70-0x594C80). Outside mode 5, it lists all 24, so <b class="mark maybe">Likely</b> it can load golfers you haven't unlocked.</td></tr>
<tr><td>CLUB SET</td><td>only club sets that pass the ownership check (0x2E5140): standard, beginners, bigair, pinhole, turbospin, infinity, 100t and minna. <b class="mark maybe">Likely</b> "minna" is the Everybody's set ("minna" is Japanese for "everyone").</td></tr>
<tr><td>BALL</td><td>only balls that pass the ownership check (0x2E5180): standard, beginners, bigair, pinhole, turbospin, infinity, sidespin and straight</td></tr>
<tr><td>RESTART</td><td>starts a game change (0x55DF50 with 1, 1). It <b class="mark maybe">Likely</b> replays the hole from the start.</td></tr>
<tr><td>HOLE_OUT</td><td>starts a different game change (0x55DF50 with 0, 0). Where it goes wasn't traced.</td></tr>
<tr><td>AI</td><td>press Circle to make the computer play for the current player (0x5881D0). It sets their computer flag and a target score of one under par for this hole. Holding R1 as well changes a search number from 10 to 3 and turns on an extra score check (0x588B90, 0x588C24 and 0x5896E4). <b class="mark maybe">Likely</b> it looks harder for a good shot without R1. It does nothing if the player is already computer-controlled. 0x588250 turns AI off again for human players; when wasn't traced.</td></tr>
<tr><td>PC</td><td>the same golfer control as CHARACTER</td></tr>
<tr><td>PC COLOR</td><td>the golfer's costume. Press Circle to load it. The limit comes from each golfer's data. Outside mode 5, no ownership check was found on this line.</td></tr>
<tr><td>CC</td><td>shows the current caddie: Amy, Bertha, Kayla, Greg, Simon, Sophie, Kaz, Mochi, Clank or Daxter (0-9)</td></tr>
<tr><td>CC COLOR</td><td>shows the caddie's costume</td></tr>
<tr><td>CC MOTION</td><td>shows the name of the caddie's current animation (the names are below) The page's input code doesn't change the three CC lines.</td></tr>
<tr><td>KC</td><td>0-23, using the golfer names. Press Circle to load it.</td></tr>
<tr><td>KC COLOR</td><td>0-7. Press Circle to load it. The disc's KC folder has 192 files, the same number as 24 golfers x 8 colors, so there's <b class="mark maybe">Likely</b> one file for each combination.</td></tr>
<tr><td>KC MOTION</td><td>0-7. Press Circle to play it. What KC stands for is <b class="mark open">Open</b>.</td></tr>
<tr><td>CHARA</td><td>opens the character page</td></tr>
<tr><td>SOUND</td><td>opens the sound page</td></tr>
<tr><td>SHOT MENU</td><td>turns the after-shot menu on or off (0x6CD962). Round setup turns it on in mode 5 and off in the other modes. One part of the online setup also turns it off (0x55A034).</td></tr>
<tr><td>BGM</td><td>turns music on or off, using the save data's music setting (0x51C040), as MENU.BIN does. <b class="mark maybe">Likely</b> a change could be saved with your game, so note the setting first.</td></tr>
<tr><td>TREE</td><td>switches 0x6890C8, which starts as ON. Only this menu was found to use it, so <b class="mark maybe">Likely</b> it does nothing now.</td></tr>
<tr><td>SHADOW</td><td>turns on or off code that uses the flag at 0x32A1B0 (<b class="mark maybe">Likely</b> shadow drawing). Some other code also sets this flag, so your choice may not stay.</td></tr>
<tr><td>WATER</td><td>-1 to 2, starting at -1. At 1 or 2, one water update is skipped (0x2ABABC). At 2, several pieces of drawing code are also skipped (0x2ABB70, 0x2AFAD8 and 0x2ED1D0), <b class="mark maybe">Likely</b> the water itself. No difference between -1 and 0 was found in the checks that were read.</td></tr>
<tr><td>COLLISION</td><td>changes how models are drawn (0x505BB8). 0x27ECE8 draws a second version of the model if there is one, <b class="mark maybe">Likely</b> the collision shape. It also skips one piece of code (0x59B2BC) that uses the wind force.</td></tr>
<tr><td>WALL</td><td>off at the start. When on, it draws one extra object at 0x2ED1F0. <b class="mark maybe">Likely</b> this shows the course's invisible walls.</td></tr>
<tr><td>BEND</td><td>on at the start. After the test shots, it works out an angle and saves it at 0x6CD970 (0x583C5C-0x583D84). <b class="mark maybe">Likely</b> it corrects the launch direction for how the shot bends. Off skips this step. How the angle is used wasn't traced.</td></tr>
<tr><td>TRAJECTORY</td><td>off at the start. It turns on a test mode (see below).</td></tr>
<tr><td>VTR</td><td>shows LOAD or SAVE (Square switches between them) and a number from 0 to 99. <b class="mark maybe">Likely</b> its replay LOAD and SAVE don't work: the code skips this line for Circle (0x594180), and its check of the chosen number (0x592FB0) always returns 0.</td></tr>
<tr><td>CHECK POWER</td><td>closes the menu and stores a switch, 100 and -1 (0x55E500)</td></tr>
<tr><td>CHECK MEMORY</td><td>closes the menu and stores a switch and 100 (0x55E528). No code that reads either set of stored values was found, so <b class="mark maybe">Likely</b> both checks do nothing now.</td></tr>
<tr><td>SYUZAI MODE</td><td>hides the normal on-screen display. In play: with it ON, the hole, wind, club, ball and shot meter aren't shown. 23 other places in GAME.BIN read this switch (0x6CDACA), many of them in display code. The swing code at 0x5650B4 also skips a call to 0x55FF30; what that call does is <b class="mark open">Open</b>. "Syuzai" <b class="mark maybe">Likely</b> means shuzai (Japanese for news coverage), so this is <b class="mark maybe">Likely</b> for clean press screenshots.</td></tr>
</table>
<p class="line" style="margin-left:1em">In play: the main page is drawn over the normal Practice settings. Its wind direction of -61 is the same as the normal menu's 299 degrees (-61 + 360). PC was Mike, CC was Greg and KC was Phoebe.</p>
<p class="line" style="margin-left:1em">CC MOTION names: stand_p0 (listed twice), wait_p0, surprise_p0, l_avoid_p0, r_avoid_p0, glad_p0, hang_p0, run_p0, slip_p0, tumble_p0, squat_p0, shout_p0, clap_p0, glad_p0_2, walk_p0, stop_p0, hand_p0, stand_p1, extract_p1, l_avoid_p1, r_avoid_p1, wiper_p1, wh_p1 and search_p0</p>

## Trajectory: A Test Mode

<p><b class="mark sure">Confirmed in code</b>, except where marked. <b class="mark maybe">Untested</b> in play.</p>
<p>When TRAJECTORY is ON (0x6CD963), the shot code:</p>
<ul>
<li>counts any power of 90% or more as full power (0x5842D8-0x58430C)
</li>
<li>skips the step that includes the lie % roll (0x583568 jumps to 0x5837C0)
</li>
<li>skips the steps that include the timing error and random control spread (0x58536C jumps to 0x585FFC)
</li>
<li>doesn't add wind during the first flight, before the first bounce (0x54B914)
</li>
<li>skips the test shots, Full Power roll and BEND step while L2 is held (0x583880-0x583898)
</li>
<li>skips other checks, including one that can decide when the ball stops rolling (0x54C990) and one in the code that checks what the ball hits (0x5529CC). What these change is <b class="mark open">Open</b>.
</li></ul>
<p><b class="mark maybe">Likely</b> it was made for testing the ball's flight without those effects. It isn't just a line showing the ball's path, and no line drawing was found. It could help check <a href="../../../guides/shot-system/">shot system.txt</a>'s formulas, but its results won't match normal shots. 0x581A28 also changes something once; what it does is <b class="mark open">Open</b>.</p>

<p class="line">Sound page (0x596B30 input, 0x596FC0 drawing)</p>
<table>
<tr><td>BLOCK</td><td>0-126. 0-31 are PLSE, MESE1, MESE2, SYS2PC, BOOING0, BOOING1, YA_???, CO_???, GALLERY0-3, JY0-JY6, SW_01 to SW_10, VSVOICE, GUTSVOICE and CADDIE, in that order. 32 is CUPIN: Cross and Triangle choose set 1-4. From 33 on, it shows the block number minus 33. Except for block 63, it loads a file called co_ plus that number (two digits).</td></tr>
<tr><td>BANK</td><td>0-127</td></tr>
<tr><td>NUMBER</td><td>0-127</td></tr>
<tr><td>PITCH</td><td>0-16383. It changes by 1, or by 100 with R1 held or 1,000 with R2. Triangle resets it to 4096. Triangle also changes the CUPIN set, so it does both on that line.</td></tr>
<tr><td>VSVOICE</td><td>32 choices for the current golfer. 0-23 use files starting with sc (shown as sc00-sc23), and 24-31 use files starting with vs (vs00-vs07).</td></tr>
</table>
<p class="line" style="margin-left:1em">On the first four lines, Circle plays the sound at the chosen PITCH, and Square plays it at 4096. On BLOCK, 6 (YA_???) and 7 (CO_???) also load a voice for the current golfer. On VSVOICE, both buttons play the chosen voice.</p>

<p class="line">Character page (0x597310 input, 0x5976F0 drawing). Opening it also repositions the golfer.</p>
<table>
<tr><td>VOICE, REBW, JY0, JY1, JY2</td><td>show values only</td></tr>
<tr><td>GUTS CHR</td><td>-1 to 23. Shows a golfer's name; press Circle to run 0x57AA20 (<b class="mark maybe">Likely</b> changes the pose).</td></tr>
<tr><td>CHG GUTS</td><td>always prints 0, and the page's input code does nothing on this line</td></tr>
<tr><td>CAMERA</td><td>0-2, passed to the animation code. What it does is <b class="mark open">Open</b>.</td></tr>
<tr><td>ALL</td><td>chooses a golfer animation from 0-99. The name table ends after entry 25, so 26-99 have no</td></tr>
</table>
<p class="line">name. Whether they have animations wasn't checked, and they could crash the game. The names are sw_pc??_ plus w_f, w_h, i_f, i_h, p_f, p_h, w_m and w_d; tu_pc??_w; ad_pc??_ plus w_f, i_f, t00_w, t01_w, t00_i and t01_i; re_pc??_ plus ga, os, bw, lp and tp; and ga_pc??_ plus ea_r00, bi_r00, pa_r00, bo_r00, bi_r01 and ea_r01. Circle, Cross and Square run different animation actions (0x57BFC0, 0x57C190 and 0x57BDA0); <b class="mark maybe">Likely</b> Circle plays it. For animations 20 and up, Circle also changes the camera.</p>
<p class="line" style="margin-left:1em">While an animation is playing, only ALL accepts input and you can't move to another line. Choices 20-25 (names starting with ga_) get special camera handling. <b class="mark maybe">Likely</b> they're celebration or reaction poses: ea = eagle, bi = birdie, pa = par and bo = bogey.</p>

<p class="line">After-shot page (0x596010 input, 0x5963A0 drawing)</p>
<p class="line" style="margin-left:1em">The text lines are NEXT, AGAIN, RESTART and HOLE OUT. Circle chooses. What they do in play is <b class="mark maybe">Untested</b>.</p>
<ul>
<li>It's used in game state 3 (0x5668C0 and 0x567DB8; <b class="mark maybe">Likely</b> after a shot). Both need SHOT MENU ON, and 0x5668C0 has more checks (including no CPU players).
</li>
<li>NEXT's effect depends on which of the two places opened the page. RESTART and HOLE OUT use the same main calls as the main page, but both also run 0x55C3C0 here.
</li>
<li>Choices 2 and 3 have no text line. Outside mode 5, they're skipped.
</li></ul>

<p>Where the master switch is used</p>
<ul>
<li>GAME.BIN reads it (0x6CD5D0) in nine places: 0x55953C (round setup); 0x55E364, 0x5604B4, 0x593444, 0x594234, 0x596588, 0x596A54 and 0x597248 (pages); and 0x569E94. 0x596588 is for another screen whose text isn't drawn at 0x593150. 0x569E94 creates two objects when the switch is on, or in mode 7. What they're for is <b class="mark open">Open</b>. The drawing code that was found only works in mode 7.
</li>
<li>The main program also reads it, at 0x1311A4. The code there uses a table at 0x1DB9E0 and checks the course, season and weather. Mode 5, or the master switch, skips only the weather check. What the table controls is <b class="mark open">Open</b>.
</li>
<li><b class="mark maybe">Likely</b> it's always off, so the developer pages need a cheat code. No direct write was found in any program file, and no stored pointer to it in GAME, SYSTEM or the main program. It's past the end of GAME.BIN's data, so it has no stored value. A write through a calculated address can't be ruled out.
</li></ul>

## Club Debug Info

<p><b class="mark sure">Confirmed in code and in play</b>, except where marked</p>
<p>TCRF's "Enable Club Debug Info" code is 006BAB01 00000001. On 2026-11-29, a player used it and took five screenshots. It prints the values below (0x649744-0x649868). GAME.BIN reads this byte at 0x649410 and stores 0 there. No direct write to it was found in GAME or SYSTEM.</p>

<p>IMPORTANT: Power Atr, Zone Atr and SpinType are in hexadecimal (printed with %x). Each is made of flags added together, so SpinType 202 is 0x200 + 0x2, not two hundred and two.</p>

<p class="line" style="margin-left:1em">SpinType (0x64D6C0 reads it from the shot's +104)</p>
<table>
<tr><td>1</td><td>topspin</td></tr>
<tr><td>2</td><td>backspin</td></tr>
<tr><td>4</td><td>sidespin, left pressed at impact</td></tr>
<tr><td>8</td><td>sidespin, right pressed at impact</td></tr>
<tr><td>10</td><td>super sidespin (opposite directions at power and at impact)</td></tr>
<tr><td>20</td><td>super backspin or super topspin</td></tr>
<tr><td>40</td><td>extra spin, from a fresh, hard press</td></tr>
<tr><td>80</td><td>music-note shot, wider pressure band</td></tr>
<tr><td>100</td><td>music-note shot, narrower pressure band</td></tr>
<tr><td>200</td><td>sky-high skull shot (Down at power and at impact)</td></tr>
<tr><td>400</td><td>low skull shot (Up at power and at impact)</td></tr>
<tr><td>0</td><td>none of these</td></tr>
</table>
<ul>
<li>Going by the table, a basic super backspin should show 22, or 62 with extra spin, unless a music-note flag is added. Those totals haven't been tested.
</li>
<li>202 is the sky-high skull shot (0x200) with backspin (0x2). The player who took the screenshot recognised the shot. It shows full power, exact impact, Down on the D-pad and a music note. A Japanese site's tests also say D-pad skull shots show a music note (see <a href="../../../guides/shot-system/">shot system.txt</a>).
</li>
<li>The only screenshot with a skull icon is a full miss (Gap Unit 7, Zone Atr 4), with SpinType 0.
</li></ul>

<table>
<tr><td>Power Atr</td><td>1 = set on every shot this code grades, 2 = exactly full power, 10 = within 3 steps of full</td></tr>
<tr><td>Zone Atr</td><td>1 = inner zone, 2 = outer zone, 4 = outside both zones, 8 = exact impact</td></tr>
</table>
<p class="line" style="margin-left:1em">Every screenshot matches:</p>
<pre class="wrap">    Power Unit 56 -&gt; Power Atr 13,  55 -&gt; 11,  52 -&gt; 1
    Gap Unit 0 -&gt; Zone Atr 9,  -1 -&gt; 1,  3 -&gt; 2,  7 -&gt; 4</pre>
<ul>
<li>Two more Power Atr flags are set at 0x64809C-0x6480D4. The shot physics session says 4 is for a cursor value (+160) above full power (+72). The check that leads there wasn't reread for this file. The code then adds 8 if the value is exactly full power + 3 (the number at 0x6BAB04). What they're for is <b class="mark open">Open</b>.
</li>
<li>Gap is Gap Unit / 7 (3 / 7 = 0.428571), and a negative number is early.
</li>
<li>Power is very close to Power Unit / 56: 52 / 56 is 0.928571, but the screen shows 0.928581. Why is <b class="mark open">Open</b>.
</li>
<li>Inpact (the game's spelling) is 1.000000 or 0.000000 in the screenshots. Once the swing meter reaches state 8, it shows the hardest of five swing-button pressure readings (0x649608, from +140), as <a href="../../../guides/shot-system/">shot system.txt</a> says. In states 6 and 7, it can hold the latest single reading instead (0x6498B4). Why it's 0 in two screenshots is <b class="mark open">Open</b>. They may be from before state 8, but they don't show the state.
</li>
<li>Gap Bst Unit is 0 in all five; its meaning is <b class="mark open">Open</b>.
</li>
<li>The code also prepares a bar for the pressure, plus "result... ave, max, min", but these can't appear on screen in this version. They go to a print function that has been emptied (0x29C0C0, called at 0x6498BC, 0x649908 and 0x649950). GAME.BIN calls it 10 times in total. The values above use a different print function that still works.
</li></ul>

<p>A LEFTOVER 2-IRON: the debug club list (0x6BAAC0) goes 1W, 3W, 4W, 2I, 3I. The club list stored just before it, the main one (0x6BAA40), goes 1W, 3W, 4W, 5W, 3I. In play, choosing the 5W shows "ClubKind 2I". Where the 2I came from is <b class="mark open">Open</b>. Possible sources:</p>
<ul>
<li>The Japanese version. The shot physics session found that the Japanese site's impact tables have 2I between 4W and 3I, where this version has 5W (mg4_std_4006, linked in <a href="../../../guides/shot-system/">shot system.txt</a>). The Japanese version itself hasn't been checked.
</li>
<li>An earlier stage of development, or another game's list.
</li></ul>
<p>The debug shot modes (0x6BACE0) are NORMAL, POWER, FULLPOWER, APPROACH, APPROACHS and APPROACHU. What APPROACHS and APPROACHU mean is <b class="mark open">Open</b>.</p>

## Developer Setup

<p><b class="mark sure">Confirmed in code</b>, except where marked</p>
<ul>
<li><b class="mark maybe">Likely</b> this setup never runs in the normal game. It only runs if the byte at 0x2F9788 is 0. SYSTEM.BIN stores 1 there, and only reads of that byte were found.
</li>
<li>GAME.BIN 0x56B3A0 changes settings such as the game mode, uses the names User1-User4, and calls the second unlock routine (section <a href="../../../guides/discoveries/afgsha/">1</a>). It uses the file name "../default.txt", <b class="mark maybe">Likely</b> to read its settings. No default.txt is on the disc.
</li>
<li>Just before that file name are text labels, <b class="mark maybe">Likely</b> for the settings it reads: playmode, player_num, pc1-pc4 character and color, caddie character and color, hole_end_no, course_no, hole_no, season_no, file_no, grid_dis_disp, editor_cursor_area and editor_cursor_speed (0x6BD790-0x6BD8E0). The last two suggest an editor, but no working editor was found.
</li></ul>

## Other Leftovers

<p><b class="mark sure">Confirmed in code</b>, except where marked</p>
<ul>
<li>Money text: MENU.BIN has the help line "In current debug version, press Start to increase money" (0x557090). It's entry 55 in the help table (0x554E20). No code for the money button was traced, so whether the text can appear, or Start still works, is <b class="mark open">Open</b>.
</li>
<li>Debug messages for things like loading, online play, shot test results and the caddie are still in the program files. Some use the empty print function above. Others use different print functions, and not all of those were checked.
</li>
<li>Model viewer: searching the program files for "viewer" and "model view" found nothing, but that doesn't rule out a viewer with other text. The character page and KC lines are the closest things found.
</li>
<li>What was searched: text used by the code in GAME, SYSTEM, MENU, MOVIE and OFFMN. The SYSTEM list was cut off at 170 results. ONMN and the main program only had a keyword search, plus checks in the main program for uses of the switches and calls to the menu code. ONMN's only matches were two memory-debugging names (debug_malloc_mode and debug_malloc), which weren't traced.
</li>
<li>The list may not be complete. The search can miss features with no text, text in the game's own character codes, and code that builds addresses in other ways.
</li></ul>

## The Button Combination Search

<ul>
<li>RULED OUT: 0x568F30 and 0x63D27C in GAME.BIN look like combinations, but only continue if none of those buttons is held. 0x619BA4 just reads the D-pad. The table at 0x6BAC50 is the super spin combinations in <a href="../../../guides/shot-system/">shot system.txt</a>. The OFFMN.BIN tables that looked like sequences (0x5BCE08, 0x5BCF22, 0x5BCFF2) are <b class="mark maybe">Likely</b> screen layout numbers. MENU.BIN 0x54A3E8 uses ordinary left, right and confirm controls.
</li>
<li>WHAT WAS CHECKED: tests for several buttons at once in SYSTEM, OFFMN, MENU, GAME, ONMN, MOVIE and the main program (xb-tools\button_combos.py). Its other matches in SYSTEM, ONMN and the main program were <b class="mark maybe">Likely</b> not button checks, but most weren't read one by one. Other checks covered held buttons, direct button reads in GAME.BIN, groups of single-button checks in GAME.BIN, and tables that look like button sequences (not in ONMN or the main program). Some groups weren't read in full.
</li>
<li>NOT RULED OUT: a sequence built from separate checks with no table, unusual ways of reading the buttons, checks outside the files covered by each search, and other versions of the game.
</li></ul>
