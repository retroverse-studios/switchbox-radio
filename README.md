# Switchbox Radio

An internet radio station for RetroVerse Studios' Atari 2600 games. It plays the [Third Voice](https://third-voice.retroverse.studio/) songs, one for each game, and now and then a public-domain tune from the [Two Voices](https://two-voices.retroverse.studio/) cartridges, played on the console's own sound chip. Some Third Voice songs also play Through the Atari, as the console can play a recording. Hosts will talk between them about the games, the songs and the 2600's history. Named after the switch box on the back of the TV that chose between the aerial and the Atari.

**Status, 2026-12-25:** on air, with songs only, at https://switchbox-radio.retroverse.studio/. The first hosts' talk, ads, news, weather, traffic and 2600 history are written and voiced in stand-in voices, waiting to be heard on the listening page. Start with [`BRIEF.md`](BRIEF.md); [`JOURNAL.md`](JOURNAL.md) has the notes as it is made.

## Run the station on this Mac

You need Docker and ffmpeg.

```sh
python3 tools/sync_songs.py          # fetch the released songs into media/: Third Voice, Through the Atari, Two Voices
python3 tools/make_clips.py --all    # voice every script into media/ (stand-in voices for now), all in the playlists
cp station/.env.example station/.env # then set two passwords in it
cd station && docker compose up -d --build
```

Listen at http://localhost:8000/live, in a browser or VLC. What is on now, and the last ten before it, is at http://localhost:8000/np/now-playing.json. Run either tool again to add new songs or clips; the station picks them up without a restart. `docker compose down` stops it.

To see the landing page with the station on this Mac, open `site/index.html?station=http://localhost:8000` in a browser: the play button, Now playing and Just played then use the local station. Without that, the page uses radio.retroverse.studio, and while that does not answer it shows its sample and stays OFF AIR.

## Hear and mark the clips

Every script in `scripts/` becomes a clip, but only a clip that has been heard and passed goes on air.

```sh
python3 tools/make_clips.py     # voice what is new or changed
python3 tools/listen.py         # then open http://localhost:8765
```

The listening page plays each clip beside its script and the facts it uses. Pass, Redo or Drop it, with a note; marks are saved in `scripts/review.json` with the take that was heard, so a clip whose words or voices change comes back to be heard again. Run `tools/make_clips.py` once more afterwards: without `--all`, its playlists hold only the passed clips, and `tools/deploy.sh --clips` sends only those.

## On the server

The station runs the same way on the server, behind its Caddy, at https://radio.retroverse.studio/live, and the landing page plays it from there. The server's own `station/.env` holds its passwords. `station/docker-compose.vps.yml` puts Icecast on Caddy's network instead of a local port, and Caddy's site block for the address uses `flush_interval -1`, so the stream is passed on as it arrives.

To send new songs (after `tools/sync_songs.py`) or approved clips:

```
SWITCHBOX_DEPLOY=host:path tools/deploy.sh            # station files and songs
SWITCHBOX_DEPLOY=host:path tools/deploy.sh --clips    # and the passed clips
```

The station picks up new playlists by itself. A change to `radio.liq` or the compose files needs `docker compose -f docker-compose.yml -f docker-compose.vps.yml up -d --build` on the server.

## Who made this, and how

I have followed the Atari 2600 scene for years, mostly from the edges, and I am not an expert; the people who built the scene are. This station is being made with the help of generative AI models. [`AI-USE.md`](AI-USE.md) says which parts and how the work is checked.

More: [RetroVerse 2600](https://2600.retroverse.studio/) · [Cartridge Worlds](https://worlds.retroverse.studio/) · the book [*Design the Game, Direct the AI*](https://michael-borck.github.io/design-the-game-direct-ai/)

## License

Code under the MIT License ([`LICENSE`](LICENSE)). Documents, scripts, recorded talk and jingles under CC BY-NC-SA 4.0 ([`LICENSE-DOCS`](LICENSE-DOCS)). The songs belong to Third Voice, under the same license. The Two Voices tunes are in the public domain; the recordings come from that project, under its licences.
