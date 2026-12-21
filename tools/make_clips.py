"""Turn the written scripts into clips for the station, with their labels.

    python3 tools/make_clips.py              # voice what is missing
    python3 tools/make_clips.py --force      # voice everything again
    python3 tools/make_clips.py --only ad-011

For now the clips are stand-ins, voiced with the Mac's own voices (`say`), so
the station can run before the hosts are cast. When the voices are chosen, the
same scripts are voiced again on the Voicebox server and the files replaced;
the station needs no change.

Reads scripts/ids.md and scripts/ads/batch-*.md. Writes media/clips/<id>.mp3
(not in git) and the playlists media/playlists/clips-ids.m3u and
clips-ads.m3u, each line carrying the clip's label for the page.
"""

import argparse
import json
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "media"
IN_CONTAINER = "/media"
SONGS_JSON = "https://raw.githubusercontent.com/retroverse-studios/third-voice/main/songs.json"
TV_SITE = "https://third-voice.retroverse.studio"

# Stand-in voices: the Mac's own, one per role, until the real voices are cast.
STANDIN = {
    "ANNOUNCER": ("Daniel (English (UK))", 175),
    "SMALL PRINT": ("Samantha (English (US))", 330),
    "HOST": ("Karen", 185),
    "NIGHT": ("Moira", 160),
    "HARLAN": ("Grandpa (English (US))", 150),
    "HALE": ("Reed (English (UK))", 165),
    "PRONTO": ("Rocko (English (US))", 190),
    "TRAFFIC": ("Flo (English (UK))", 200),
    "TOWNSWOMAN": ("Shelley (English (UK))", 175),
    "CLERK": ("Eddy (English (UK))", 170),
    "JINGLE": ("Good News", 180),
}

# Kinds the station can play now. Sponsor tags wait for real time checks.
PLAYABLE = ("station ID", "ad", "public notice", "classifieds", "traffic report", "weather report", "town report")


def parse(path):
    """Yield one dict per script: id, title, game, kind, show, lines."""
    text = path.read_text()
    for block in re.split(r"^## ", text, flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        m = re.match(r"([a-z]+-[a-z0-9]+) · (.+)", head.strip())
        if not m:
            continue
        code = re.search(r"```\n(.*?)```", body, re.S)
        if not code:
            continue

        def field(name):
            f = re.search(rf"^- \*\*{name}:\*\* (.+)$", body, re.M)
            return f.group(1).strip() if f else ""

        lines = []
        for line in code.group(1).splitlines():
            r = re.match(r"([A-Z ]+?)(?: \(([a-z]+)\))?: (.+)", line)
            # SFX lines are sounds from the station's library, not speech; none yet.
            if r and r.group(1) != "SFX":
                lines.append((r.group(1), r.group(3)))
        yield {
            "id": m.group(1),
            "title": m.group(2),
            "game": field("Game"),
            "kind": field("Kind").split(",")[0].strip(),
            "show": field("Show"),
            "lines": lines,
        }


def game_index():
    """Game name -> (page, image), from the Third Voice song list."""
    req = urllib.request.Request(SONGS_JSON, headers={"User-Agent": "switchbox-radio-clips"})
    songs = json.loads(urllib.request.urlopen(req, timeout=60).read())
    out = {}
    for s in songs:
        if s["album"] in ("games", "worlds") and s.get("page"):
            img = ""
            for ext in (".png", ".jpg"):
                try:
                    h = urllib.request.Request(f"{TV_SITE}/img/{s['slug']}{ext}", method="HEAD",
                                               headers={"User-Agent": "switchbox-radio-clips"})
                    urllib.request.urlopen(h, timeout=20)
                    img = f"{TV_SITE}/img/{s['slug']}{ext}"
                    break
                except Exception:
                    pass
            out.setdefault(s["game"], (s["page"], img))
    return out


def resolve_game(name, games):
    """'Many Worlds (Pizza Rocket)' -> 'Many Worlds'; 'The Deep Six (Rail Ghost)' -> 'Rail Ghost'."""
    if not name:
        return "", "", ""
    m = re.match(r"(.+?) \((.+)\)$", name)
    for cand in ([m.group(2), m.group(1)] if m else [name]):
        if cand in games:
            page, img = games[cand]
            return cand, page, img
    return name, "", ""


def voice(lines, out_mp3):
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for i, (role, text) in enumerate(lines):
            name, rate = STANDIN.get(role, STANDIN["ANNOUNCER"])
            aiff = Path(tmp) / f"{i:02d}.aiff"
            subprocess.run(["say", "-v", name, "-r", str(rate), "-o", str(aiff), text], check=True)
            parts.append(aiff)
        listing = Path(tmp) / "list.txt"
        # A short pause between lines, as between two speakers.
        gap = Path(tmp) / "gap.aiff"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=22050:cl=mono",
                        "-t", "0.35", str(gap)], check=True)
        listing.write_text("".join(f"file '{p}'\nfile '{gap}'\n" for p in parts))
        out_mp3.parent.mkdir(parents=True, exist_ok=True)
        joined = Path(tmp) / "joined.wav"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(listing),
                        "-ar", "44100", "-ac", "2", str(joined)], check=True)
        # Two passes, so the clip lands at the songs' loudness (about -14 LUFS).
        target = "I=-14:TP=-1.5:LRA=11"
        probe = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(joined), "-af", f"loudnorm={target}:print_format=json",
                                "-f", "null", "-"], capture_output=True, text=True, check=True).stderr
        m = json.loads(probe[probe.rindex("{"):probe.rindex("}") + 1])
        measured = (f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
                    f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(joined),
                        "-af", f"loudnorm={target}:{measured}", "-ar", "44100", "-ac", "2",
                        "-c:a", "libmp3lame", "-b:a", "128k", str(out_mp3)], check=True)


def quote(value):
    return '"' + str(value).replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--only")
    args = ap.parse_args()

    games = game_index()
    sources = [ROOT / "scripts" / "ids.md"] + sorted((ROOT / "scripts" / "ads").glob("batch-*.md"))
    playlists = {"ids": [], "ads": [], "night": []}
    made = 0
    for src in sources:
        for s in parse(src):
            if not s["kind"].startswith(PLAYABLE):
                continue
            mp3 = MEDIA / "clips" / f"{s['id']}.mp3"
            if (args.force or not mp3.exists()) and (not args.only or args.only == s["id"]):
                print(f"  voicing {s['id']} ({len(s['lines'])} lines)")
                voice(s["lines"], mp3)
                made += 1
            if not mp3.exists():
                continue
            game, page, img = resolve_game(s["game"], games)
            kind = "id" if s["kind"] == "station ID" else s["kind"]
            lab = {"kind": kind, "title": s["title"], "game": game, "artist": game or "Switchbox Radio",
                   "link": page, "image": img,
                   "clip": s["id"], "standin": "1"}
            line = "annotate:" + ",".join(f"{k}={quote(v)}" for k, v in lab.items()) + f":{IN_CONTAINER}/clips/{s['id']}.mp3"
            if s["show"] == "Test Pattern only":
                playlists["night"].append(line)
            elif kind == "id":
                playlists["ids"].append(line)
            else:
                playlists["ads"].append(line)

    out = MEDIA / "playlists"
    out.mkdir(parents=True, exist_ok=True)
    for name, lines in playlists.items():
        (out / f"clips-{name}.m3u").write_text("\n".join(lines) + "\n")
        print(f"  media/playlists/clips-{name}.m3u: {len(lines)} clips")
    print(f"voiced {made} clip(s)")


if __name__ == "__main__":
    sys.exit(main())
