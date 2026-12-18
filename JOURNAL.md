# Journal

Notes as the station is made, for a later making-of. The day's conversations are copied to `journal-raw/`, which stays out of git.

## 2026-12-18

**The idea.** While the Third Voice songs were being sung, Michael asked whether the 35 songs could become an internet radio station: hosts talking between songs, voiced on his Voicebox server, with Atari 2600 history, his games and the songs, made-up callers, and different shows at different times of day. Pre-recorded, but chosen as it goes, so it feels live and is never the same loop.

**How it would work.** Liquidsoap runs the station and Icecast sends it to listeners, both on his VPS. A stream costs about 43 to 58 MB an hour per listener, so bandwidth is small. A cheaper idea was set aside: a web page that works out what is on from the clock and plays files from GitHub Pages. It needs no server, but it plays only on that page, not in radio apps.

**The name.** Switchbox Radio, after the switch box on the back of the TV that chose between the aerial and the Atari. He wants listeners to learn that, on air and on the landing page. Icecast's own status page is not a landing page, so the station gets one on GitHub Pages like the other sites.

**The folder.** Made with `BRIEF.md`, this journal, `README.md`, `AI-USE.md` and the licences. Work continues in a new session in this folder.

**The open questions, settled the same day.** The page goes at switchbox-radio.retroverse.studio and the stream at radio.retroverse.studio. Liquidsoap and Icecast run in Docker on the VPS, since everything else there already does, with Caddy in front as for his other services. MP3 at 128 kbps. One station ID will say on air that the station is made with AI. There will be four shows, and one of them is new: Cartridge Classics, for the tribute songs about classic 2600 games that he started planning the same day. Classic songs will also turn up in the other shows among his own games. He will hear clips on a listening page, batch by batch, after their facts are checked.

**Round the clock, with ads that sell nothing.** Next he asked whether the station should run 24 hours, whether there could be parody ads for the feel of a commercial FM station, and whether the hosts could break the fourth wall about being AI. All three are now in. Test Pattern, 2 to 6am, is music with no host, named after the test card a TV channel showed once it had closed for the night. The ads are 1980s-style spots for businesses that exist only inside his games, such as the Last Spur general store or the Dot & Dash couriers, never for real companies. The hosts can joke about what they are, which keeps the station open about being AI without making it sound like a warning.

**First voices.** Michael passed on the Voicebox instructions. The voices are presets, US and UK, male and female; none is Australian. A small client (`tools/voicebox.py`) and an audition script (`tools/audition.py`) voice two test links, a breakfast one and a late-night one, in twelve voices, so he can choose the hosts by ear. The breakfast link already breaks the fourth wall: the host has not had a coffee, because the host was recorded last Tuesday. One snag on the way: macOS would not let this Mac's Python reach the server on the home network, though curl could, so the tools use the server's public address with its token. Another: the first run reused one profile and changed its voice for each audition, but the server keeps a profile's voice once it is made, so all twelve came out in the same voice. Two clips of exactly the same length gave it away. Now each voice gets its own profile, deleted once the hosts are chosen.
