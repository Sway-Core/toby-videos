# Slow, steady upgrades
Goal: feel more like a real cartoon each week, for teens and adults. No sudden jump: the look and cast stay recognisably the same.

Rules
- Each new video adds ONE small upgrade (two at most) and keeps all earlier ones.
- Read the log below first. Check stills before and after; if it looks worse, leave it out and say so.
- Keep new shared details in kit/kit.py or sh/ so later videos get them automatically. Older video scripts must still run.
- Humour: dry, absurd, aimed at teens and adults; family friendly is fine but do not write for children. Clean, nothing scary or crude.
- Characters grow slowly: one habit, catchphrase or running gag at a time.

Backlog (pick in any order, add ideas)
blinking; eyebrows that react; mouth shapes; squash and stretch on landings; anticipation before a jump;
head turns toward the speaker; idle breathing; hair/clothes bounce; dust puffs; soft shadows;
background extras (cat, bird, passing neighbour); room details that change per story; scene transitions;
reaction close-ups; small background gag in one shot; recurring character traits (Toby, Mum, Dad, Gran);
better footsteps and foley; short music sting.

## Log (video id: upgrade added)

- story01: (1) heads turn towards whoever is speaking (kit.py, automatic; set sh['look'] for narrator shots).
  (2) Dad's habit: he answers everything with a thumbs up. Keep as a running gag, not in every video.
  Also new: kit/look.py shares the current detailed look (cast, sets, street life, group-chat card). Start new videos
  with `from look import *` and call look.install(g) first in setup(g); copy kit/v_story01.py.

## Audience (2026-12-25)
The user said not to prioritise kids. Write for teens and adults (work, rent, bosses, group chats), clean, no childish songs or lessons.
Upload as not made for kids. If a story comes out aimed at children, rewrite it rather than upload it that way.

## Voices (2026-12-25)
The user found the voices robotic. Never pitch-shift or heavily compress a voice (pitch 1.0, light EQ only). Prefer am_michael, af_heart, am_fenrir, am_puck, bf_emma at speed 0.95-1.15. kit/v_words.py shows the settings.
- pillow: landings have weight. Every hop squashes and stretches the character and puffs dust (automatic in kit.py;
  for objects or extra landings use sh['land']=[(u, name or (x,y,z))]).
- shyhouse: Toby's new trait, the deadpan stare: a slow head turn to camera, half-closed eyes, flat mouth
  (sh['stare']=('toby', u), best with a cut to 'face'). Use it once a video at most, not in every video.
- coat: anticipation: a quick crouch just before every hop (automatic in kit.py; give the hop key a u of .2+ s into the shot so it shows).
- ducks: Mum's habit: she sips tea through any disaster, unbothered (pose 'sip', in v_words.py). A running gag, not in every video.
- story02: sitting (pose 'bench' in v_words.py; y=.70-.78*s for a seat .54 high). New recurring extra: Gerald the pigeon (look.pigeon), Dad's "manager".
- nugget: startled flinch, a quick stretch and hop on a shock (sh['flinch']=[(u,name)] in kit.py; opt-in).
- muscles: sweat drop: a cartoon drop slides off the side of a nervous head (sh["sweat"]=[(u,name)] in kit.py; opt-in). Also noodle arms: CAST bulk<1 (v_words.py).
- cone: mouth shapes: speech alternates wide, round "o" and flat "ee" mouths (automatic, v_words.py).
- table: steam rising off hot food (look.steam). Follow-up to the chair videos (part 3).
- signal: cartoon Z's off somebody bored (look.snooze). Follow-up to Dad WiFi (part 2).
- dentist: eyebrows react: the speaker's brows lift when the voice stresses a word (automatic, kit.py F.BROW + v_words.py). New set: inside a mouth (v_dentist.py).
- mortgage: cartoon double-take, look away then snap back wide-eyed (sh['double']=[(u,name)] in kit.py; opt-in, once or twice a video at most). New recurring extra: the Accountant cat (look.cat), better with money than Toby.
- crisps: ears that pop out and twitch when somebody hears something (sh['ears']=[(u,name)], kit.py + v_words.py; opt-in, Mum's gag).
- balloon: wall clock with moving hands (look.clock) for school and work sets.
- mirror: side-eye: pupils slide across under a heavy lid (sh['sideeye']=[(u,name,-1 or 1)], kit.py + v_words.py; opt-in, best in a close shot).
- undo: Toby's catchphrase "Probably fine." said flat, straight to camera, over something that clearly isn't. Use now and then, not in every video.

- newyear: fireworks in a night sky (look.fireworks) and a New Year night street.
- pigeon: jaw drop: the mouth falls open and hangs on a shock (sh['gasp']=[(u,name)], kit.py + v_words.py; opt-in). Loose feathers drifting off a bird (look.feathers). New set: an office.
- telly: a live TV set: flickering static and a moving weather report behind whoever is inside (v_telly.py telly()). New set: a living room.
