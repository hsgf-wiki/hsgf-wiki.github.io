# The Near-Hole Voice Line


<p class="in-short"><strong>In short:</strong> The golfer says their jy_..3 line when the ball will finish within 0.5 m (1.64 feet) of the middle of the hole. A player worked out "below around 1.63 feet" from playing, which closely fits the code's limit.</p>
<p class="line"><b class="mark sure">Confirmed in code</b> (GAME.BIN), except where marked. Lines <b class="mark sure">Confirmed in play</b> by a player.</p>

<ul>
<li>The distance is worked out right after the game calculates the whole shot (0x5834A0), before you see it. It's the horizontal distance from the pin to the ball (0x563A38-0x563AC0, stored at 0x6CD990). <b class="mark maybe">Likely</b> the ball is where the shot will finish. If so, the line gives away a good result early.
</li>
<li>The check is 0x57EAB4-0x57EBB0. All of these must be true:
<ul>
<li>the distance is 0.5 m or less, so exactly 0.5 m counts too (0x57EB68-0x57EB80)
</li>
<li>a stroke count for the hole (0x587CB0) isn't above a limit. The limit is 1 when the byte at 0x51BC91 is 7, and otherwise a number from the hole's data minus 1. <b class="mark maybe">Likely</b> that number is par. Which strokes are counted is <b class="mark open">Open</b>, so the exact score limit isn't known.
</li>
<li>for a putt (club 13), the ball starts at least 10 m (32.8 feet) from the pin (0x57EB44)
</li>
<li>the golfer isn't Sam (3) or Hubert (21)
</li></ul>
</li>
<li>WHEN IT PLAYS: the game searches backwards through the shot's saved positions for the last one more than 2 m from the pin, measured horizontally. <b class="mark maybe">Likely</b> the line plays at the next one, as the ball comes within 2 m for the last time (0x57E118-0x57E1D8, checked at 0x57EAB4). If no saved position is more than 2 m away, no time is set, so the line <b class="mark maybe">Likely</b> doesn't play.
</li>
<li>WHICH CLIP: the check plays sound slot 15 (0x57EBA0). A golfer's jy_ clips go in slots starting at 12 (0x579330), so 15 is clip 3. The developer menu's sound page also lists JY3 as block 15 (<a href="../../../guides/discoveries/developer-menu/">Reset Buttons and Developer Menu</a>).
</li>
<li>SAM AND HUBERT: their clips are on the disc, but a player says neither one plays in the game. That fits this check, which skips both golfers. No other direct use of slot 15 was found, but an indirect one could have been missed. The code doesn't say why they're skipped. The clips are:
</li></ul>
<table>
<tr><td>Sam</td><td>01-audio-wav\sound\voice\pc_game\Sam (sam)\jy_sam3 - This is no good!.wav</td></tr>
<tr><td>Hubert</td><td>01-audio-wav\sound\voice\pc_game\Hubert (hub)\jy_hub3 - Failure is imminent.wav</td></tr>
</table>
<p class="line" style="margin-left:1em">Their words are automatic transcriptions. On the disc, each golfer's jy_ clips are packed together in SND\PC_GAME\SAM\JY_SAM.XB and SND\PC_GAME\HUB\JY_HUB.XB.</p>
<p class="line" style="margin-left:1em">To try one in a round (<b class="mark maybe">Untested</b>): play as Sam or Hubert and open the developer menu's sound page. Set BLOCK to 15 (JY3), and BANK and NUMBER to 0, then press Square. It only works if the clip is already loaded. The sound page doesn't load JY clips itself.</p>
<ul>
<li>Each golfer's clip is below (01-audio-wav\sound\voice\pc_game). A player corrected Emma's, Louise's, Misaki's and T-Bone's lines, and says the others that play are correct. The WAV names match, but leave out Emma's "?" because Windows doesn't allow it:
</li></ul>
<pre class="wrap">      Allan      jy_all3   SLIDE ON!
      Brad       jy_bra3   Solid!
      Chaos      jy_cha3   I'm freaking out!
      Emma       jy_emm3   Wha?
      Falcon     jy_fal3   Keep going!
      Hubert     jy_hub3   Failure is imminent   (transcription; not played)
      Jak        jy_jak3   Go
      Kamala     jy_kam3   Oh!
      Lin        jy_lin3   Keep it going!
      Louise     jy_lou3   Go in, little fella!
      Maya       jy_may3   Just keep rolling yo!
      Mel        jy_mel3   So close!
      Mike       jy_mik3   It's tanking!
      Misaki     jy_mis3   Roll or die!
      Phoebe     jy_pho3   Please
      Ratchet    jy_rat3   Always room for improvement
      Regis      jy_reg3   Alright!
      Renee      jy_ren3   Go in!
      Sam        jy_sam3   This is no good!   (transcription; not played)
      T-Bone     jy_tbo3   You best roll, ball!
      Tiffany    jy_tif3   I'm out!
      Toni       jy_ton3   Come on, baby!
      Z          jy_zzz3   KICK IT HOSS!
      Zeus       jy_zeu3   Just roll</pre>
