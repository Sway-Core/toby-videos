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
- Favour family problems: they lead on both apps (see the numbers below). Chair is clearly the best; chair follow-ups
  are made (chair2, table), so judge them at 48 h before making more.
- YouTube's inauthentic content policy names "characters repeatedly placed in the same situation with the same outcome"
  and templated storylines: change the situation, structure, set and ending, not only the object that misbehaves.
- HARD RULE (user, 2026-12-28): never post several at once. Per platform, at most ONE video per posting slot (14:00 and
  22:00 Dubai, so 1-2 a day), in every session, chat or scheduled task. Never clear a backlog in one go, even if a tool refused
  earlier or posts immediately: leftovers wait for later slots.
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
- Posting slots from 2026-12-28 (user, Asia/Dubai): 14:00 and 22:00 only (at most 2 a day per platform).

### What the numbers show (weekly review, 2026-12-27; most videos under 48 h old, so treat as early)
- YouTube: 24 subscribers, about 21,000 views summed over 19 public videos. Most Shorts sit at 800-1,400 views
  (the first test audience). Above that: Mum Thinks I'm A Chair 2,306 and My Dad Spent Every Word He Had 1,705.
- TikTok: 12 followers, about 42,900 views on 16 videos, 33,663 of them the chair video (15 shares, 12 new followers).
  The other videos got 8-3,939.
- Story types: family with a close person behaving impossibly is strongest (chair, dad's words, grandma's group chat,
  Dad WiFi). School and mystery are average so far; "something happens to Toby" is mixed.
- Hook/title that worked: "My <family member> <impossible belief or act>". Keep the person in the title and on shot 1.
- Average viewed on YouTube (only first videos reported): chair 71%, moon 56%, pilot 49%, swim part 2 45%.
  None reach 80%. Chair retention: 130 watching per 100 views at the start (replays), 80 at a third of the way, 38 at the end.
- TikTok share of video watched is far lower (chair 17%). Videos under 30 s hold 15-48% (volcano 48%, pillow 41%,
  coat 37%) against 5-35% for longer ones. So aim 22-27 s for normal videos; small samples, recheck next week.
- Put something worth sending to a friend in every video; chair is the only one with many shares.
- Viewed vs swiped away: not available from the tools. Needs a YouTube Studio screenshot.
- Uploads: post through Metricool. YouTube hit a daily upload quota twice (moon, chair2; both reposted fine), and the
  free Windsor plan allows 1 YouTube upload a day.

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
The user asked to change the background music. MUSIC='lofi' or 'sneaky' (under NAME in the video script; kit/style.py, score());
without MUSIC, style.py picks one of the two. Do not use the old tune. After a music-only change, `kit.py <id> mix` reuses
rendered shots if they still exist.

## Retention check (2026-12-26, evening)
Windsor gave one retention number: the first video (pilot) averaged 53% viewed with 715 views; target 80%+. Nothing newer yet.
Until more data: aim about 22 s, one short line per shot, action in every shot, last line runs into the first.

Fonts: scheduled runs cannot read github.com/google/fonts. Use `npm pack @fontsource/luckiest-guy @fontsource/bangers` and convert the latin woff2 files to ttf in ~/.fonts with fontTools (needs pip brotli).
