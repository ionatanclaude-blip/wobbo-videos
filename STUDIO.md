# Ask Wobbo: how a daily run works
Channel: Ask Wobbo (@AskWobbo), YouTube via Windsor.ai, account 260871. Host for the uploader: this public repo.

## Each run
1. Read queue.json. Read the channel's recent videos through Windsor get_data (youtube). Never post a slug or title that is already on the channel.
2. **Post one**: the first item of `ready`. youtube_upload_video with the raw.githubusercontent.com link pinned to the current commit, category_id 27, privacy public, made_for_kids true (the owner's own answer for this channel). If it has a thumb, set it. Move the item to `posted` with video_id and date. One upload a day is the plan's limit: if it is refused, stop posting and say so. No other route.
3. **Make one** and add it to the END of `ready`, so the owner has at least a day to watch it first. If `ready` already holds 5 or more, skip this step.
4. Commit and push, then report: the link posted, the new video's file link, and any problem.

## What to make
- Longer main videos are what counts for watch hours; Shorts bring in subscribers. Aim for one main video (16:9, 3 to 6 minutes, only as long as it stays good) each week and Shorts (9:16, 25 to 40 s) on the other days.
- Every third or so video, look at which videos got views and make more of that kind. Search the web for topics people are curious about now. Evergreen science, animals, space, food, body, everyday things.
- Skip: news, politics, religion, real people, brands, medicine and health advice, violence, anything unsafe to copy, other people's characters, songs or footage.
- Every fact is looked up in at least two good sources before it is written. Uncertain facts are said as uncertain or left out. Put a source in the description of main videos.
- Each video needs its own idea, its own drawings and its own joke. No template with swapped words: YouTube does not pay for mass-produced content. If no idea is good enough today, make nothing and say so.
- For children: kind, never frightening. Never ask for comments (they are off), never ask for personal details, no links to shops.
- Never buy or trade views or subscribers, never use clickbait that the video does not answer.

## How to make a Short
`cd studio && ./setup.sh`, then
1. `scripts/<slug>.json`: [[scene,[sentence,...]],...]. Letters only in slug and scene names, no underscore. First sentence is the surprise.
2. `python3 tts.py <slug>` (write "led" for the metal lead; spell numbers out).
3. `ep_<slug>.py`: copy the structure of ep_flamingo.py. Helpers are in eng.py (wobbo, text, tag, circ, ell, pop, ease, globe, cut) and shorts.py (spot, stamp, heart, sun, venus). Captions are drawn by themselves at y 1490: keep pictures between y 220 and 1420.
4. `./build.sh <slug> sheet`, LOOK at the sheet, fix overlaps and cut-off text, repeat.
5. `./build.sh <slug>`; check length and about -14 LUFS; copy to episodes/NN/.
Main videos: copy moon.py (1920x1080), and add the slug to LONG in audio.py. Thumbnail 1280x720, at most four words.
