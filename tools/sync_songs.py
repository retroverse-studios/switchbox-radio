"""Fetch the released songs and write the station's song playlists.

Two sources, both read from what is already published, so a new song or a new
version reaches the station on the next sync. Nothing is copied by hand.

- Third Voice: songs about the RetroVerse games, the classics, the worlds, the
  machine and the seasons. The list is the Third Voice repo's songs.json and
  the files are on the Third Voice site.
- Two Voices: public-domain tunes played on the console's own sound chip, one
  volume per cartridge. The list is the Listen section of the Two Voices site,
  and so are the files. The station's copies are levelled to the Third Voice
  songs' loudness (about -14 LUFS), since the cartridge recordings are quieter.

    python3 tools/sync_songs.py            # fetch what is new or changed
    python3 tools/sync_songs.py --dry-run  # say what would change

Files go to media/songs/ (not in git). Playlists go to media/playlists/, one
per album, each line carrying the song's label for the page:

    annotate:kind="song",title="Pole Ten",game="Last Spur",...:/media/songs/last-spur/pole-ten.mp3

The paths in the playlists are the paths inside the Liquidsoap container,
where media/ is mounted at /media.
"""

import argparse
import html
import json
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "media"
SONGS_JSON = "https://raw.githubusercontent.com/retroverse-studios/third-voice/main/songs.json"
SITE = "https://third-voice.retroverse.studio"
TWO_VOICES = "https://two-voices.retroverse.studio"
IN_CONTAINER = "/media"

# What the page shows as the "game" for albums that are not about one of our games.
# Classic songs are about other people's cartridges: the page names the show, not
# the cartridge, and the riddle songs keep their secret.
ALBUM_LINKS = {
    "classics": ("Cartridge Classics", f"{SITE}/classics.html"),
    "machine": ("The Machine", f"{SITE}/machine.html"),
    "seasons": ("Christmas", f"{SITE}/seasons.html"),
}


def slugify(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower().replace("'", "")).strip("-")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "switchbox-radio-sync"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def head(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "switchbox-radio-sync"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.headers


def head_size(url):
    return int(head(url).get("Content-Length", "0"))


def quote(value):
    return '"' + str(value).replace("\\", "\\\\").replace('"', '\\"') + '"'


def label(song, image):
    album = song["album"]
    game, link = ALBUM_LINKS.get(album, (song.get("game") or "", song.get("page") or ""))
    lab = {
        "kind": "song",
        "title": song["title"],
        "game": game,
        # Radio apps show "artist - title", so the game goes in artist.
        "artist": game,
        "album": album,
        "link": link,
        "lyrics": f"{SITE}/lyrics-{song['slug']}.html",
        "image": image,
        "genre": song.get("genre") or "",
        # A classic song's "about" can name its cartridge, so it is left out.
        "about": "" if album == "classics" else (song.get("about") or ""),
    }
    return lab


def level(data, dest):
    """Write the MP3 at the songs' loudness: two loudnorm passes, as for the clips."""
    target = "I=-14:TP=-1.5:LRA=11"
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "in.mp3"
        src.write_bytes(data)
        probe = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(src), "-af", f"loudnorm={target}:print_format=json",
                                "-f", "null", "-"], capture_output=True, text=True, check=True).stderr
        m = json.loads(probe[probe.rindex("{"):probe.rindex("}") + 1])
        measured = (f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
                    f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
        dest.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-af", f"loudnorm={target}:{measured}",
                        "-ar", "44100", "-ac", "2", "-c:a", "libmp3lame", "-b:a", "128k", str(dest)], check=True)


def two_voices_songs():
    """The songs in the Listen section of the Two Voices site, volume by volume."""
    page = fetch(f"{TWO_VOICES}/").decode("utf-8")
    listen = page[page.index('id="listen"'):]
    listen = listen[:listen.index("</section>")]
    songs, volume = [], None
    for m in re.finditer(r'<h3 class="vol-head">(.*?)</h3>|<li><b>(.*?)</b><span>(.*?)</span><audio[^>]*src="audio/([a-z0-9-]+)/([^"]+\.mp3)"', listen, re.S):
        if m.group(1) is not None:
            volume = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
            continue
        songs.append({
            "title": html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip(),
            "about": html.unescape(re.sub(r"<[^>]+>", "", m.group(3))).strip(),
            "volume": volume,
            "slug": m.group(4),
            "file": m.group(5),
        })
    return songs


def sync_two_voices(state, args):
    """Fetch the Two Voices songs and return their playlist lines: (everyday, christmas)."""
    songs = two_voices_songs()
    print(f"{len(songs)} songs on the Two Voices site")
    everyday, christmas, fetched = [], [], 0
    images = {}
    for s in songs:
        url = f"{TWO_VOICES}/audio/{s['slug']}/{s['file']}"
        dest = MEDIA / "songs" / "two-voices" / s["slug"] / s["file"]
        h = head(url)
        version = f"{h.get('Content-Length', '')}/{h.get('ETag') or h.get('Last-Modified') or ''}"
        key = f"two-voices/{s['slug']}/{s['file']}"
        if not dest.exists() or state.get(key) != version:
            print(f"  fetch {key}")
            if not args.dry_run:
                level(fetch(url), dest)
                state[key] = version
                fetched += 1
        if s["slug"] not in images:
            try:
                images[s["slug"]] = f"{TWO_VOICES}/img/{s['slug']}/title.png" if head_size(f"{TWO_VOICES}/img/{s['slug']}/title.png") else ""
            except Exception:
                images[s["slug"]] = ""
        lab = {
            "kind": "song",
            "title": s["title"],
            "game": "Two Voices",
            "artist": "Two Voices",
            "album": s["volume"] or "",
            "link": f"{TWO_VOICES}/",
            "lyrics": "",
            "image": images[s["slug"]],
            "genre": "Atari 2600 sound chip",
            "about": s["about"],
        }
        line = "annotate:" + ",".join(f"{k}={quote(v)}" for k, v in lab.items()) + f":{IN_CONTAINER}/songs/two-voices/{s['slug']}/{s['file']}"
        (christmas if s["slug"] == "christmas" else everyday).append(line)
    return everyday, christmas, fetched


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    songs = json.loads(fetch(SONGS_JSON))
    released = [s for s in songs if s.get("stage") in ("on game page", "in album")]
    print(f"{len(released)} released songs in the Third Voice list")

    state_file = MEDIA / "songs" / "versions.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}
    playlists = {}
    fetched = 0

    for s in released:
        name = slugify(s["title"]) + ".mp3"
        url = f"{SITE}/songs/{s['slug']}/{name}"
        dest = MEDIA / "songs" / s["slug"] / name
        version = s.get("version", 1)
        if not dest.exists() or state.get(s["slug"]) != version:
            print(f"  fetch {s['slug']}/{name} (version {version})")
            if not args.dry_run:
                data = fetch(url)
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
                state[s["slug"]] = version
                fetched += 1
        image = ""
        for ext in (".png", ".jpg"):
            try:
                if head_size(f"{SITE}/img/{s['slug']}{ext}"):
                    image = f"{SITE}/img/{s['slug']}{ext}"
                    break
            except Exception:
                pass
        lab = label(s, image)
        line = "annotate:" + ",".join(f"{k}={quote(v)}" for k, v in lab.items()) + f":{IN_CONTAINER}/songs/{s['slug']}/{name}"
        playlists.setdefault(s["album"], []).append(line)

    # Two Voices: the Christmas volume plays only in December, like the Seasons songs.
    tv_everyday, tv_christmas, tv_fetched = sync_two_voices(state, args)
    playlists["two-voices"] = tv_everyday
    playlists["two-voices-christmas"] = tv_christmas
    fetched += tv_fetched

    if args.dry_run:
        return
    state_file.parent.mkdir(parents=True, exist_ok=True)
    state_file.write_text(json.dumps(state, indent=1, sort_keys=True))
    out = MEDIA / "playlists"
    out.mkdir(parents=True, exist_ok=True)
    for album, lines in playlists.items():
        (out / f"songs-{album}.m3u").write_text("\n".join(lines) + "\n")
        print(f"  media/playlists/songs-{album}.m3u: {len(lines)} songs")
    print(f"fetched {fetched} file(s)")


if __name__ == "__main__":
    sys.exit(main())
