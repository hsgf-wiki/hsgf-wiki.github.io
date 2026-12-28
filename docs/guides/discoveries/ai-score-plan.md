# The AI's Score Plan


<p class="in-short"><strong>In short:</strong> CPU players plan a score for the round, and the AI's mistakes depend on that plan. This helps explain sudden chip-ins. Hard Z's base plan is the lowest, at 19 under par. In emulator tests from one spot, the AI always found a chip-in within 10 tries with mistakes off. The real shot needs the same random state to repeat it reliably.</p>
<p class="line">Plan and mistake code <b class="mark sure">Confirmed in code</b> (GAME.BIN, unless marked), except where marked. The test results come from an EMULATOR running the game's code. The unedited game's plan and mistakes are <b class="mark maybe">Untested</b> in play. A player has tried a cheat based on this section (see the end of TESTS OF THE REAL AI SEARCH).</p>

## The Score Plan

<p class="art">In the code: 0x587F10 calls 0x548160</p>

<ul>
<li>Each golfer has a Normal level (0x6871C0) and a Hard level (0x687240). 0x6872C0 turns the level into a target for 18 holes. These are BASE targets. "Keep" is the first keep roll, explained under MISTAKES:
</li></ul>
<pre class="wrap">      Golfers                                Normal   Hard Normal keep Hard keep
      Z                                         -11    -19         61%    100%
      Jak                                       -11    -18         61%    100%
      Ratchet                                   -11    -17         61%     94%
      Renee                                     -10    -17         56%     94%
      T-Bone                                    -10    -16         56%     89%
      Falcon, Louise                             -9    -15         50%     83%
      Maya, Zeus                                 -8    -14         44%     78%
      Kamala                                     -6    -13         33%     72%
      Chaos                                      -4    -12         22%     67%
      Toni                                       -2    -11         11%     61%
      Sam                                         0    -10          0%     56%
      Hubert                                     +2     -9          0%     50%
      Brad, Regis                                +4     -8          0%     44%
      Misaki, Lin                                +6     -6          0%     33%
      Allan                                      +8     -4          0%     22%
      Phoebe, Mike, Emma, Mel, Tiffany          +11     -2          0%     11%</pre>
<ul>
<li>Jak and Ratchet have Hard numbers in this table, but a player says you can't play against Hard versions of them.
</li>
<li>The target isn't a fixed final score. Harder pins, the course, the weather and a special course for some golfers can change it. The lowest 18-hole plan allowed is -25. One flag (8) uses another rule, which wasn't traced.
</li>
<li>The plan is split into hole targets (player +4228). Planned eagles go on easier holes and planned bogeys on harder ones. This uses the stroke index, not par.
</li>
<li>Player flags (0x51BCE8, copied to player +4364): 1 = CPU, 2 = Hard, 4 = left-handed. Round setup uses player type 10 for a CPU player and 11 for Hard (SYSTEM.BIN 0x2E1E60-0x2E1EA4).
</li>
<li>EMULATOR: 150 plans matched the base targets. That's 25 each for Z, Jak and Phoebe, on Normal and Hard, with a made-up par-72 course and the other changes set to 0. Hard Z averaged 3.2 eagles and 12.6 birdies.
</li>
<li>In a player's save state (Hubert, Practice), the plan's total was +2. That's Hubert's Normal target.
</li></ul>

## Mistakes

<p class="art">In the code: after the search, 0x5896E4 on</p>

<ul>
<li>The AI compares the stroke number with the hole target (0x588BC0). At 0, it has to hole this shot to meet the target. Above 0, it's already missed the target.
</li>
<li>If the target is eagle or better, the mistake step is skipped, unless the stroke number is 1 below the target.
</li>
<li>For full shots (not putts or the Everybody's Club), at 0 or above:
<ul>
<li>Deliberate power and aim mistakes are normally turned off, and the timing offset goes back to 0.
</li>
<li>But if the last try went in, the AI can still spoil that shot. The first roll decides whether to keep it. The chance is the round's target / -18, from 0% to 100%. If it fails, other checks can still save it.
</li>
<li>The shot is always kept if the hole target is under 2, or the byte at 0x51BC92 is 3.
</li></ul>
</li>
<li>Below 0, mistakes depend on how far below, and whether the AI is aiming at the pin. Full shots (except with the Everybody's Club) start with a timing offset that can be changed later. Going by the base plan, the chance it starts at 0 is 82% for Hard Z, 66% for Normal Z and 24% for Normal Phoebe.
</li>
<li>Putts have separate rules that aren't fully worked out (<b class="mark open">Open</b>).
</li></ul>

## Catching Up

<p class="art">In the code: 0x5878C0-0x587C08</p>

<ul>
<li>After each hole, the AI adds the target minus its score, limited to -1 to +1, to a running total. If it's behind, it usually lowers a later hole's target by 1. If it's ahead, it can raise one by 1.
</li>
<li>It normally looks at the next 4 holes first. If it's behind, it can look further ahead.
</li></ul>

## Tests of the Real AI Search

<p>EMULATOR</p>
<ul>
<li>These used memory from a player's save state: Hubert in Practice, 135 yards from the pin on Mt. Sakura hole 1. They ran the game's AI, shot and collision code with the loaded course. System calls, memory requests, the clock and one PS2 vector unit (VU0) box check were replaced. The box check follows the game's own rules.
</li>
<li>In the first test, the three tries finished 2.12 m, 0.25 m and then 0.04 m from the pin. The last one went in.
</li>
<li>Normal AI: 4 of 6 searches found a hole-out within 3 tries. The mistake step then gave all four a timing offset of 2 or -2.
</li>
<li>With mistakes turned off and up to 30 tries, 24 random states gave these results:
</li></ul>
<table>
<tr><th>Found a hole-out within</th><th>1 try</th><th>3 tries</th><th>5 tries</th><th>10 tries</th></tr>
<tr><td>Searches</td><td>2</td><td>18</td><td>22</td><td>24 of 24</td></tr>
</table>
<ul>
<li>Each shot was then simulated again as a real shot, with the flags for a perfect impact (9):
</li></ul>
<table>
<tr><td>same random state as the search</td><td>24 of 24 went in</td></tr>
<tr><td>a different random state</td><td>5 of 24 went in</td></tr>
</table>
<p class="line" style="margin-left:1em">So a matching random state matters a lot. It's still <b class="mark open">Open</b> whether the normal game always keeps it the same.</p>
<ul>
<li>The game builds the real shot at SYSTEM.BIN 0x2F8280. For CPU players, it uses the exact power saved by the search (player +2436). The aim comes from the game object. In 6 tests, both matched the search exactly.
</li>
<li>An experimental Tournament cheat skips mistakes, usually allows 20 tries, and sets the same random state before the search and the real shot. All 6 emulator tests of it went in. The test supplied the timing, spin and perfect-impact flags. A player then used the cheat in two Tournament rounds and scored -36 in both: left-handed Z on Mt. Sakura and Louise on Aloha. The cheat isn't included in this folder.
</li></ul>

## The Best Possible Score

<p>DISTANCE ESTIMATE, NOT A LIMIT OR PREDICTION</p>
<ul>
<li>On the 12 18-hole courses, distance alone suggests a best score of about 31 to 33 strokes (38 to 41 under par), depending on the course and tee. This uses the straight distance from tee to pin, and up to 291 yards for the first shot and 257 for the second.
</li>
<li>Those distances use the highest total power (1.22) and the 10 yards a power shot adds. Full Power's random extra distance, slopes, wind and extra roll aren't included, and might make a lower score possible. Doglegs, trees and bad lies are ignored too, so even this score may not be reachable. Z's own power is 1.17, so Z needs gear to reach 1.22.
</li></ul>
