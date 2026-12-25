"""The listening page: hear each clip with its script and its facts, and mark it.

    python3 tools/make_clips.py      # voice what is missing first
    python3 tools/listen.py          # then open http://localhost:8765

Each mark (pass, redo or drop, with an optional note) is saved straight away to
scripts/review.json, with the take that was heard. Only passed clips go in the
station's playlists, so after a session run tools/make_clips.py again, then
tools/deploy.sh --clips to send them to the server.

The page runs on this computer only and is not part of the website.
"""

import json
import sys
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "tools" / "listen.html"
CLIPS = ROOT / "media" / "clips"
REVIEW = ROOT / "scripts" / "review.json"
PORT = 8765


class Handler(BaseHTTPRequestHandler):
    def send(self, code, body, kind="text/plain; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/":
            return self.send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        if path == "/catalogue.json":
            cat = CLIPS / "catalogue.json"
            if not cat.exists():
                return self.send(404, b"Run tools/make_clips.py first.")
            return self.send(200, cat.read_bytes(), "application/json")
        if path.startswith("/clips/") and path.endswith(".mp3"):
            f = CLIPS / Path(path).name
            if f.is_file():
                return self.send(200, f.read_bytes(), "audio/mpeg")
        self.send(404, b"not found")

    def do_POST(self):
        if self.path != "/mark":
            return self.send(404, b"not found")
        try:
            m = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            clip, mark, take = str(m["id"]), str(m["mark"]), str(m["take"])
            assert mark in ("pass", "redo", "drop", "")
        except Exception:
            return self.send(400, b"bad mark")
        review = json.loads(REVIEW.read_text()) if REVIEW.exists() else {}
        if mark:
            review[clip] = {"mark": mark, "take": take, "note": str(m.get("note", ""))[:2000],
                            "date": date.today().isoformat()}
        else:
            review.pop(clip, None)
        REVIEW.write_text(json.dumps(dict(sorted(review.items())), indent=1) + "\n")
        self.send(200, b"saved")

    def log_message(self, *args):
        pass


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Listening page at http://localhost:{PORT}  (Ctrl-C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped. Run tools/make_clips.py to put the passed clips in the playlists.")


if __name__ == "__main__":
    sys.exit(main())
