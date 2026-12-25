# 🚋 Leave Now

**Tür 4** im App-Adventskalender [24times26](https://github.com/24times26/mng-overview) · Freitag, 4. Dezember 2026 · Lifehelp (LH-01)

A countdown to when you must leave the house to catch your tram or train, for people in Swiss cities who are always running late. One screen, one number, a background colour that gets louder as time runs out, and a verdict that ranges from "Plenty of time." to "Pray. It's Switzerland. It won't be late."

**Open:** https://24times26.github.io/04-leave-now/ or `index.html` in a browser. It's a single self-contained file with the fonts embedded.

## What it does

- Pick your stop manually, or use **Nearby** (needs https): it finds the closest stops and estimates the walking time.
- Optional **destination**: only shows connections that actually get you there. That solves stops with many lines and directions. Without a destination, you can filter by line or direction.
- Three speeds decide the state, from leaving now: walk (plus a shoe buffer), run (walk ÷ 1.7), full sprint (walk ÷ 3).
- **Unfold the connection**: tap it to see every leg with times, platforms and how long you have to change (tight changes are marked), plus the next connections. Without a destination: the stops of the line.
- **Walks**: a connection that starts with a walk to a bigger station counts that walk too. Three walking speeds in Setup.
- **The cost of walking**: with a destination, and on the way home, it says when you'd be there on foot all the way and how much later (or earlier) that is. When it says run, it also says how much later the walkable one gets you there.
- **At the stop**: within about 50 m the walk counts as zero, without shoe buffer.
- **Hundredths**: once it's urgent (Leave. Now., Run., Full sprint., Pray.), the countdown adds hundredths of a second.
- **Three tabs**, as one segmented menu that stays readable on every colour:
  - **Leave**: the classic countdown from your home stop, always. **Schedules** (chips under the stop): name, days, from–until, optional destination, line filter and shoe buffer, e.g. "Work, Mo–Fr 07:00–09:00 → Hardbrücke". *Auto* follows the schedule you're in (dashed chip), *Default* is your normal setup; tap a schedule to pin it, tap it again to edit or delete.
  - **Way home**: set home once (in Setup: around your stop, or "Right here"). Whenever you're not home, this tab is active: it opens by itself when you leave and shows the fastest connection from the nearest stops back home, with the walk and when you'll be home. At home it just says so.
  - **Timetables**: switch the place with chips: *Around me*, *Home*, your **favourites** (tap the star next to a stop), and the last five stops you searched. Search any stop. Calm on purpose: for every line and direction the next one you can catch, minutes to departure and one quiet word (leave in, go now, tight). No colours, no seconds. A searched stop too far to walk shows plain departures.

- **German and English**: follows the browser language, switch in Setup. Another language is one more map in `src/app.html`.
- **Installable**: manifest, icons and a small service worker, so it opens full screen from the home screen and without a connection (departures still need one).
- **Visit counting is opt-in** (Setup, off by default): only then is GoatCounter loaded, at most once a day, with `leave-now/neu`, `leave-now/wieder` and `leave-now/homescreen`. No stops, no location.

| State | When | Colour |
| --- | --- | --- |
| Plenty of time. | more than 10 min until you must leave | paper |
| You're fine. | 5–10 min | cobalt |
| Shoes. Now. | 2–5 min | brass |
| Leave. Now. | under 2 min ("Still fine." in the last 60 s) | vermilion |
| Run. | only a jog makes it | Swiss red |
| Full sprint. | only an all-out sprint makes it | ink / vermilion |
| Pray. | not even a sprint, but it hasn't left: needs a delay | night / brass |
| Gone. | missed it | ink |

Live data comes from the free [transport.opendata.ch](https://transport.opendata.ch) API (stationboard, connections, locations), refreshed every 45 s and including delays. Switzerland only. Walking routes come from [routing.openstreetmap.de](https://routing.openstreetmap.de/about.html) (OpenStreetMap data, max. one request per second). Settings are saved in the browser.

## Zuricc

The app's own typeface, a Helvetica-style grotesk derived from **Inter Tight** (SIL Open Font License 1.1, see `fonts/OFL.txt`):

- full stops, colons and the dots of ! and ? are **diamonds**; i and j keep **square** dots
- apostrophes and commas are **slanted bars**
- **tabular figures** by default, so the clock never jitters
- **Zuricc Display** adds a **split-flap cut** through the middle of every glyph (used for the clock digits only)

The clock's colon is two CSS squares that rest as diamonds and turn 45° every 10 s (every second when it's urgent).

As an OFL derivative, Zuricc may be shared, bundled and sold *with* software, but not sold on its own, and it must stay under the OFL.

## Files

```
index.html          the built app (open this)
src/app.html        source, with font placeholders
src/build.py        embeds fonts/ into index.html: python3 src/build.py
manifest.webmanifest, icons/, sw.js   home screen install and offline start
fonts/              Zuricc (400, 500, 700, 900), Zuricc Display (900), OFL.txt
tools/make_zuricc.py  builds Zuricc from Inter Tight (needs fonttools, brotli, skia-pathops)
```

Rebuild the fonts from `@fontsource/inter-tight` (`npm pack @fontsource/inter-tight`):

```
python3 tools/make_zuricc.py <inter-tight-latin-900-normal.woff2> fonts/Zuricc-Black.woff2 Black
python3 tools/make_zuricc.py <inter-tight-latin-900-normal.woff2> fonts/ZuriccDisplay-Black.woff2 Black display
```

## Open ideas

Not built yet. Roughly in order of effort, smallest first.

**Verify and ship**
- Turn on GitHub Pages and test live timetable calls and location search from a real phone. So far only tested with mocked data.
- Add a privacy notice (hosting, timetable, routing and location requests, opt-in counting).

**Tuning**
- "How fast are you?" setting for the jog (now ÷ 1.7) and full-sprint (now ÷ 3) factors.
- Test the way-home switch on a real phone: radius, GPS accuracy indoors, battery use of the location watch.
- Better copy for night-service and Sunday gaps ("Next tram: tomorrow. Sleep.").

**Routines, alarms, calendar** (the bigger step)
- **Routines:** "Weekdays, to Hardbrücke, arrive by 08:30". The timetable API can search backwards from an arrival time, so the app opens already pointed at the right trip.
- **Alarm:** a web page can't ring while it's closed. Pair each routine with a phone alarm or reminder at the leave time; while the page is open, a notification can do it.
- **Calendar:** take the next event's location as the destination and its start time as the arrive-by time. Needs a calendar connection.

**Fun**
- Punctuality stats: an "I'm out the door" button that logs whether you made it ("Your punctuality this week: 43%").
- Voice lines: the verdict spoken aloud when the state changes.

**The physical device**
- An ESP32 (about CHF 10) by the front door with an LED ring or small e-ink screen: same API, same states, readable while putting your jacket on.
- A small speaker for the voice lines, and a snooze button that only ever answers "No. Go now."
- Later: phone home-screen widget and watch complication.

**Typeface**
- Option: diamond dots on i and j too (one-line change in `tools/make_zuricc.py`).
- To sell Zuricc as a font on its own, the letterforms would have to be drawn from scratch rather than derived from Inter Tight (OFL forbids selling it by itself).

## Log

- Category: 🧭 Life
- One-liner: A split-flap countdown to the moment you must leave, with opinions about your lateness.
- Models / tools used: Claude Opus 5.5 (claude.ai)
- Prompting time (active): _to fill in_
- Hand fixes needed: none so far
- Best prompt (the one that unlocked it): _to fill in_
- What I'd do differently: _to fill in_
- Link: https://24times26.github.io/04-leave-now/

The original build prompt from the calendar scaffold is in [`PROMPT.md`](PROMPT.md).

Not affiliated with SBB, VBZ or any transport operator.
