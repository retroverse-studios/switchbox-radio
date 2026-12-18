# Switchbox Radio: brief

An internet radio station that plays the [Third Voice](https://third-voice.retroverse.studio/) songs, one for each RetroVerse Studios Atari 2600 game, with radio hosts talking between them. Nothing is live, but it should sound live: every listener hears the same thing at the same moment, and because the order is chosen as it goes, it is never the same loop twice.

This is the first document of the project, written on 2026-12-18 from a conversation with Michael. It says what the station is, the decisions so far and the questions left. The next session starts here.

## The name

On the back of an old television was a small switch box. The aerial lead went into it, and so did the Atari's lead, and a switch chose between them: the TV, or the games. Switchbox Radio is named after that box.

Listeners should learn this in two places:

- **On air:** a station ID that tells the story in a few sentences, in the rotation like any other ID.
- **On the landing page:** a short section, "Why Switchbox", with a picture of a switch box (drawn, not a photo of someone's product).

Check the facts before they are recorded: what the box was called, how it was wired, and how the 2600's channel 2/3 switch fits in. The details differ between countries and years.

## What a listener gets

- A stream address that plays in a browser, in VLC, and in radio apps.
- A landing page with a player, what is on now, the shows and their times, the hosts, why the station is called Switchbox, and the AI statement.
- Later, a listing in free directories such as radio-browser.info.

## How it works

| Part | What it does | Where it runs |
| --- | --- | --- |
| **Liquidsoap** | The station itself: picks the next song or clip, mixes them, follows the clock and the show times, and encodes one stream | VPS |
| **Icecast** | Takes that one stream and sends a copy to each listener; reports what is playing as JSON | VPS |
| **Clip tools** | Turn written scripts into voiced clips on the Voicebox server, and jingles with Canturía | Michael's own computers |
| **Landing page** | Plain HTML on GitHub Pages, with the landing kit for documents | GitHub Pages |

Icecast comes with its own status page, but it is a plain list of streams. It is not a landing page, so the landing page lives on GitHub Pages like every other RetroVerse site, and its player points at the stream on the VPS.

The repository holds the source: Liquidsoap and Icecast settings (no passwords), the scripts the hosts read, the tools, the landing page and the documents. The made audio files are not in git. They are built from the scripts and copied to the VPS.

### Bandwidth

The stream sends the same amount whatever is playing: at 96 kbps about 43 MB an hour per listener, at 128 kbps about 58 MB. One listener all month is about 30 to 40 GB. A VPS allowance of 1 TB or more covers dozens of listeners at once. The stream should come from the VPS, not from a home connection. If the address goes through Cloudflare, set it to DNS only, since the free plan is not meant for carrying a continuous audio stream.

## The sound of the station

### The clock

Each hour follows a pattern, as on real radio. A first try:

| Minutes | What |
| --- | --- |
| :00 | Station ID, then a song |
| | Host link, two songs |
| :15 | A feature: Atari 2600 history or a fact |
| | Song, host link, song |
| :30 | Station ID, a game spotlight, that game's song |
| | Two songs |
| :45 | A caller, then a song |
| | Host link, song to the top of the hour |

Liquidsoap should keep a few rules: no song twice within two hours, no clip twice within a day, a time check that matches the clock, and the song a host names is the song that plays next.

### Shows

Different hosts at different times of day, each with a voice and a manner. A first idea:

- **Breakfast:** bright, time checks, short facts.
- **Afternoon:** the game spotlights and the stories behind the songs.
- **Late night:** slower, the Deep Six songs, longer history pieces.

Show times are in one time zone (Perth, AWST, unless Michael says otherwise), and the page says which.

### What the hosts talk about

- **Links:** what just played and what is next ("That was Pole Ten, for Last Spur…").
- **Atari 2600 history and facts:** the console, the people who made its games, how it made pictures and sound. Generative AI models get 2600 details wrong, so every fact is checked against sources before it is voiced, and the sources are kept beside the script. The `atari-2600` skill's references are a start.
- **The games:** what each RetroVerse game is, from its manual and page.
- **The songs:** how they are made, from Third Voice's making-of.
- **Callers:** made-up listeners with a question, a memory or a request. They are fictional, and nothing pretends otherwise.
- **Station IDs and jingles:** short sung IDs made with Canturía.

Rules for the talk:

- No made-up calls from real people, and no invented quotes from real people. Talk *about* the people who made 2600 games is fine; speaking *as* them is not.
- No ads and nothing for sale. The songs' license is non-commercial.
- 35 songs are about two hours of music, so a song returns every two to three hours. A few hundred clips between them keep it from feeling like a loop.

## Where things come from

- **Songs:** only those Third Voice has released (stage "on game page" or "in album" in `third-voice/songs.json`), at their latest version. A sync step fetches them from the Third Voice site, so a new song or version reaches the station without a copy kept here.
- **Voices:** Michael's Voicebox server. The next session needs to find how to call it: its address, its API and the voices it has. Keep the address out of public files, as Third Voice does with its music server.
- **Jingles:** Canturía, as for the songs.

## Saying how AI was used

The studio rules apply (`../CLAUDE.md`). The scripts, the voices, the jingles and the songs are made with generative AI models: `AI-USE.md` says which part is which, the README links it, and the landing page has a short section that links its own page. Whether a station ID ever says it on air is Michael's choice (open question 6).

## Open questions

1. The stream's address, and the landing page's: for example `switchbox-radio.retroverse.studio` for the page and `stream.` or `radio.retroverse.studio` for the stream.
2. The VPS: what it is, how much memory and monthly transfer it has, and whether anything else runs on it. Liquidsoap and Icecast are light, but Liquidsoap wants about 512 MB.
3. Install with Docker, or plainly? AzuraCast bundles Icecast, Liquidsoap and a web admin in Docker. It is easier to start, heavier, and keeps less of the station in git. Plain Liquidsoap and Icecast keep everything in the repository.
4. How many shows, their times and their hosts.
5. MP3 at 96 or 128 kbps (works everywhere), or Opus as well.
6. Should the hosts mention on air that the station is made with AI?
7. How to hear and pass clips before they go on air. Michael picks songs by ear; a few hundred clips need a quicker way, such as a listening page by batch, with a check of each script's facts first.

## First steps

1. Settle the open questions with Michael.
2. Find the Voicebox server's API, and make a handful of test clips in two or three voices.
3. Write the Liquidsoap script for one show with the four released songs and those clips, and run it on this Mac with a local Icecast.
4. Then the VPS, the stream address, the landing page, and the clip library.
