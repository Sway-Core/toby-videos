# Drinks Guy Toby video engine

Setup (from engine/):
    pip install --break-system-packages kokoro-onnx soundfile cairocffi numpy
    gcc -O3 -march=native -ffast-math -shared -fPIC sh/r.c -o sh/r.so -lm
    for f in kokoro-v1.0.onnx voices-v1.0.bin; do curl -L -o $f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
Needs ffmpeg and the Poppins Bold font.

A video is kit/v_<id>.py (copy kit/v_wifi.py): setup() defines the list SH of 6-9 shots and NAME.
    python3 kit/kit.py <id> count               # shots and seconds (aim 15-30 s)
    python3 kit/kit.py <id> stills 0:.5 4:.9    # check frames before rendering
    sh kit/render.sh <id>                       # render and mix -> /home/claude/out/<NAME>.mp4
Publish: copy the mp4 to the repo root as <id>.mp4, commit and push; the post URL is
https://raw.githubusercontent.com/Sway-Core/toby-videos/main/<id>.mp4

## Records
- ideas.csv: all 250 ideas. Make those with Status "Idea", lowest # first; skip any whose title is already in queue.csv.
- queue.csv: every finished video. Empty tiktok/youtube = not yet posted. Fill in "<tool> <date> <time>" when scheduled or posted.
  Pull before editing it and push straight after. Each file field is at the repo root.
- Repo files over 50 MB trigger GitHub warnings; keep videos short.

Read STYLE.md before making any video.

## Growth rules (2026-12-25; goal 10M YouTube views, 10k subscribers)
- Format: Toby, one new problem each time, it goes horribly wrong. Recurring cast.
- First second: open mid-disaster with big on-screen text. No intro or logo.
- 15-30 s is a hard limit, a new beat every 2-3 s, mostly visual jokes, simple words. Run `kit.py <id> count` before
  rendering; if it says more than 30 s, cut lines or shots and count again (weekly story excepted).
- Last line runs back into the first shot so it loops. Replaces the "Send this to someone" ending.
- Shot 1 shows the disaster itself, close up and already happening. Never open on Toby just standing or on setup.
- Vary the set from video to video (not always the teal room) and keep the characters big in frame; few wide shots.
- No "FOLLOW FOR MORE" card (leave nxt unset on the last shot): end on the line that loops.
- Favour family problems. "Mum Thinks I'm A Chair" is the best so far (2026-12-25): make its follow-up next,
  then follow-ups for Dad WiFi and Boss Grandma if their numbers hold up.
- YouTube's inauthentic content policy names "characters repeatedly placed in the same situation with the same outcome"
  and templated storylines: change the situation, structure, set and ending, not only the object that misbehaves.
- Keep posts hours apart; never put several into the same few minutes.
- YouTube confirmed a Shorts zero/low views bug on 2026-12-21. Before changing anything because one video has
  no views, check its age (48 h+) and YouTube's known-issue posts.
- Weeks 1-4: rotate 5 story types and vary the hook: (1) something weird happens to Toby, (2) family,
  (3) school, (4) mystery, (5) what-if. After that, mostly variations of the best two.
- A video far above the channel average after 24-48 h gets 3-5 follow-ups that week, numbered as a series.
- Every video needs its own joke and story (YouTube's inauthentic content rule). Never copy another channel.
- Never buy views or trade subscriptions.
- Rules of thumb: viewed vs swiped away 70%+ (else fix the hook); average viewed 80%+ (else cut slow parts).
- Pulling viewers in: title is a short curiosity line about the disaster (keep it honest); one easy question
  on screen near the end and as the first comment; winners become numbered parts with a cliffhanger.
  Only say "follow for part 2" when a part 2 will be made.
- Posting slots from 2026-12-25 (Asia/Dubai): 10:00, 14:00, 18:00, 22:00 (4 a day).

## House style
kit/style.py (60 fps, natural voices with a male narrator, new lettering, stereo mix) applies to every v_<id>.py that has no HANDMADE flag.
No drawn arrows/labels and no name tags: the user rejected both. A render takes about 25 minutes, so run it with nohup.
Needs fonts in ~/.fonts from github.com/google/fonts: apache/luckiestguy/LuckiestGuy-Regular.ttf, ofl/bangers/Bangers-Regular.ttf
(apache/permanentmarker/PermanentMarker-Regular.ttf for v_mayor), then fc-cache -f.

## Weekly story (from 2026-12-25)
One video a week is a deeper story, 60-90 s: setup, problem, twist, and a lesson shown through what happens (no lecture).
It replaces one of that week's short videos; the 15-30 s rule does not apply to it. For teens and adults, not made for kids.
Make it if queue.csv has no id starting "story" posted or scheduled in the current Saturday-to-Friday week; id storyNN.
Title and caption as usual. The weekly review compares its average percentage viewed with the short ones.

## Data check (2026-12-26)
Channel, as far as the tools reported (they lag; Windsor quota was used up): YouTube 13 subscribers, 715 views reported (one day);
TikTok, three videos of 24 Dec: 75-106 views, 1-3 likes, 6 shares on the chair video only. No retention or swipe data yet.
- YouTube's own statements (via outlierkit.com quoting Todd Sherman 2023 and a Help post of 2026-10-01): a Short is tried on a
  small seed audience and spreads if they watch; no ideal length, no magic daily count or posting time, hashtags optional;
  original content is favoured over re-uploads.
- TikTok signals as listed by Buffer (not official): watch time, shares, saves, comments, likes.
- So: judge by viewed-vs-swiped and average viewed once available (ask the user for a YouTube Studio screenshot if the tools
  cannot read them); give every video one thing worth sending to a friend; do not read anything into one video under 48 h.

## Music (2026-12-26)
The user asked to change the background music; story02 and nugget now use MUSIC='lofi' and MUSIC='sneaky' (under NAME in the
video script; kit/style.py, score()). Not yet confirmed for later videos: without MUSIC a video keeps the old tune.
After a music-only change, `kit.py <id> mix` reuses the rendered shots.

## Retention check (2026-12-26, evening)
Windsor gave one retention number: the first video (pilot) averaged 53% viewed with 715 views; target 80%+. Nothing newer yet.
Until more data: aim about 22 s, one short line per shot, action in every shot, last line runs into the first.
