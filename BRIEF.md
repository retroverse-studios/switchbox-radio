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
- On that page, **Now playing** and **Just played**: the song, ad or report on air, and the last ten before it. Each shows its game with a small screenshot and links: play the game, read the lyrics, or visit its Cartridge World. A listener who hears something they like can find it after it has finished.
- Later, a listing in free directories such as radio-browser.info.

## How it works

| Part | What it does | Where it runs |
| --- | --- | --- |
| **Liquidsoap** | The station itself: picks the next song or clip, mixes them, follows the clock and the show times, and encodes one stream | VPS |
| **Icecast** | Takes that one stream and sends a copy to each listener; reports what is playing as JSON | VPS |
| **Clip tools** | Turn written scripts into voiced clips on the Voicebox server, and jingles with Canturía | Michael's own computers |
| **Landing page** | Plain HTML on GitHub Pages, with the landing kit for documents | GitHub Pages |

### Now playing and Just played

Icecast passes only one line of text with the stream, such as the song's title. The page needs more, so every clip and song gets a small label when it is made: its kind (song, ad, traffic, weather, town report, news, host), its title, its game, a screenshot, and its links. When a clip starts, Liquidsoap writes a small `now-playing.json` with the label and the last ten before it. Caddy serves that file beside the stream, and the page reads it every few seconds. Phones show the same title and game on the lock screen.

The hosts can point at it: "Want the game that song came from? It's on the station page."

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
| | Song, an ad break, song |
| :45 | A caller, then a song |
| | Host link, an ad break, song to the top of the hour |

An ad break is one parody ad, so about two an hour (see Ads below). Liquidsoap should keep a few rules: no song twice within two hours, no clip twice within a day, a time check that matches the clock, and the song a host names is the song that plays next.

### Shows

Four shows, each with its own host, voice and manner (decided 2026-12-18; the times are a first try):

- **Breakfast (6–10am):** bright, time checks, short facts.
- **Afternoon (12–6pm):** the game spotlights and the stories behind the songs.
- **Cartridge Classics (6–9pm):** the [Cartridge Classics](../cartridge-classics/BRIEF.md) songs, free tributes to the classic 2600 games, with the host telling each game's story around its song. For a riddle song, the host gives the answer after it ("That one was about…").
- **Late night (9pm–2am):** slower, the Deep Six songs, longer history pieces.
- **Test Pattern (2–6am):** no host. Songs, station IDs and now and then a calm time check. It is named after the test card a TV channel showed once it had closed down for the night, which fits a station named after the TV's switch box.

So the station runs all day and night. The other hours between shows (10am to noon) are songs and station IDs with no host. The other shows also play a classic now and then among Michael's games, so the two sets of songs blend.

Cartridge Classics has no released songs yet. The station is built so that a second song source can be added when they come, and the show starts when there are enough of them to fill it.

Show times are in Perth time (AWST), and the page says so.

### What the hosts talk about

- **Links:** what just played and what is next ("That was Pole Ten, for Last Spur…").
- **Atari 2600 history and facts:** the console, the people who made its games, how it made pictures and sound. Generative AI models get 2600 details wrong, so every fact is checked against sources before it is voiced, and the sources are kept beside the script. The `atari-2600` skill's references are a start.
- **The games:** what each RetroVerse game is, from its manual and page.
- **The songs:** how they are made, from Third Voice's making-of.
- **Callers:** made-up listeners with a question, a memory or a request. They are fictional, and nothing pretends otherwise.
- **Station IDs and jingles:** short sung IDs made with Canturía.
- **Ads:** parody ads, in the style of 1980s FM radio, for businesses that exist only inside the RetroVerse games: the general store in Last Spur, the courier firm in Dot & Dash, a town council in County Seat, the arcade in Keepers, and the like. Jingles, a cheerful voice, and fast small print at the end ("available at all good trading posts"). They sell nothing real.

  The ideas, game by game, are in [`docs/ads.md`](docs/ads.md).

The hosts know what they are, and now and then they say so: they can joke about never needing a coffee break, or about being "recorded last Tuesday, live for you now". Breaking the fourth wall like this is part of how the station is open about being made with AI.

Rules for the talk:

- No made-up calls from real people, and no invented quotes from real people. Talk *about* the people who made 2600 games is fine; speaking *as* them is not.
- No real ads and nothing for sale. The songs' license is non-commercial. Parody ads are only for made-up businesses from the games' worlds: no real company, brand, shop or product, not even as a joke, and no prices for anything a listener could buy.
- A host never claims to be a real person.
- 35 songs are about two hours of music, so a song returns every two to three hours. A few hundred clips between them keep it from feeling like a loop.

## Where things come from

- **Songs:** only those Third Voice has released (stage "on game page" or "in album" in `third-voice/songs.json`), at their latest version. A sync step fetches them from the Third Voice site, so a new song or version reaches the station without a copy kept here.
- **Two Voices:** public-domain tunes (sea shanties, nursery rhymes, music hall, marches, songs from around the world) played on the console's own sound chip by the [Two Voices](https://two-voices.retroverse.studio/) cartridges, now and then among the other songs. The list and the files come from the Listen section of the Two Voices site, so a new volume arrives when it is published there. The station's copies are levelled to the Third Voice songs' loudness. The Christmas volume plays only in December.
- **Classic songs:** later, the released [Cartridge Classics](../cartridge-classics/BRIEF.md) songs, synced the same way from that project's site, with each song's riddle answer for the host to give.
- **Voices:** Michael's Voicebox server, with its preset voices (US and UK English, no Australian). `tools/voicebox.py` calls it; the address goes in `.env` and the token in the environment, never in git. One profile per host, named "Radio — <Host>"; the server's other profiles are left alone. Send one request at a time, as the server's GPU is shared.
- **Jingles:** Canturía, as for the songs.

## Saying how AI was used

The studio rules apply (`../CLAUDE.md`). The scripts, the voices, the jingles and the songs are made with generative AI models: `AI-USE.md` says which part is which, the README links it, and the landing page has a short section that links its own page. One station ID also says it on air (decision 6).

## Decisions (2026-12-18)

1. **Addresses.** The landing page is at `switchbox-radio.retroverse.studio` (GitHub Pages). The stream is at `radio.retroverse.studio`, served from the VPS, with DNS only in Cloudflare.
2. **The VPS.** Michael's Ubuntu VPS, which already runs many services in Docker. It has room to spare. Caddy, in its own container, sits in front of the other services and gets certificates through Cloudflare DNS. The monthly transfer allowance is not yet checked.
3. **Install.** Liquidsoap and Icecast in Docker, the same way as everything else on the VPS. A `docker-compose.yml` in the repo holds both. Icecast joins Caddy's network, and Caddy gets a `radio.retroverse.studio` block that passes the stream through without buffering (`flush_interval -1`). The station's settings and script stay in git; passwords go in an `.env` file that is not committed. AzuraCast is not used.
4. **Shows.** Four with a host: Breakfast, Afternoon, Cartridge Classics and Late night. Test Pattern (2–6am) has no host, so the station runs 24 hours (see Shows above). The hosts' names, voices and manners are still to be chosen, once the Voicebox voices are known.
5. **Format.** MP3 at 128 kbps, one stream.
6. **AI on air.** One station ID in the rotation says, in a sentence, that the station is made with generative AI models, and points to the landing page. The hosts also break the fourth wall now and then, in fun.
7. **Hearing clips.** A local listening page, batch by batch: each clip with its script and the sources for its facts. Michael plays each clip and marks it pass or redo. Every 2600 fact is checked before the clip is voiced. Only passed clips go to the VPS.
8. **Parody ads.** About two an hour, for made-up businesses inside the RetroVerse games, never real ones.

## Decisions (2026-12-21)

9. **Now playing.** The page shows what is on and a Just played list, each item with its game's screenshot and links (see Now playing and Just played above).
10. **One traffic report.** Traffic comes only from Keywick, the 1890s town in Dot & Dash, at the same times each day like a real local station.
11. **The town report.** Lot & Block gives the news, not the traffic: a year-end report card read by the town clerk, floods on the way, fires and good news, all from the game's own rules. Each town is made up for the report, in one of the game's lands, and is never someone's game in progress.
12. **Two sources of songs.** Third Voice, for the songs about the RetroVerse world (Michael's games, the classics, the seasons, the Cartridge Worlds), and Two Voices, for the authentic sound of the console playing tunes everyone knows. That completes the songs. Seasonal songs from either play only in their season.

## Decisions (2026-12-22)

13. **Three sounds.** Some Third Voice songs also play Through the Atari: the same recording as the console can play one, in 16 levels of volume. Two Voices stays as it is, for tunes people recognise, played in notes. Every song's label carries `sound` (`original`, `atari` or `chip`), so the page can show it and the hosts can say it. Through the Atari is about one song in fourteen, or roughly one an hour. The hosts' first lines for it are in [`scripts/sounds.md`](scripts/sounds.md), waiting for the voices.

## First steps

1. Done (2026-12-18): the Voicebox server's API, and test clips in twelve voices.
2. Done (2026-12-21): the station runs on this Mac in Docker, with all the released songs, the station IDs and the ads in stand-in voices, the shows by Perth time, and now-playing.json. See the README.
3. Done (2026-12-21): the page reads now-playing.json and plays the stream; until radio.retroverse.studio answers, it shows its sample.
4. Done (2026-12-22): on the VPS at radio.retroverse.studio, songs only; the landing page plays it. The station IDs, ads and reports go on as Michael approves them.
5. Done (2026-12-25): the first hosts' talk, reports and 2600 history are written and voiced in stand-in voices, and the listening page (decision 7) is built: `tools/listen.py`. Only passed clips reach the station.
6. Michael hears the clips. The real voices replace the stand-ins, and every clip is heard again.
