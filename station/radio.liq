# Switchbox Radio: the station.
#
# Plays the Third Voice and Two Voices songs with station IDs and ads between them, follows the
# shows by Perth time, sends one MP3 stream to Icecast, and writes
# now-playing.json for the landing page.
#
# Everything it plays comes from playlists in /media/playlists, written by
# tools/sync_songs.py and tools/make_clips.py. Each line carries a label
# (kind, title, game, links). A playlist is read again when its file changes,
# so new songs and better clips arrive without restarting the station.

settings.log.stdout := true
settings.log.file := false
settings.log.level := 3

# The song files carry their lyrics in their tags; the station does not need them.
settings.request.metadata_decoders.recode.exclude := ["uslt", "lyrics", "unsyncedlyrics", "apic", "pic"]

media = "/media/playlists"
np_file = "/np/now-playing.json"

def pl(name) =
  playlist(id=name, mode="randomize", reload_mode="watch", mime_type="audio/x-mpegurl", "#{media}/#{name}.m3u")
end

# --- Songs ---------------------------------------------------------------

games = pl("songs-games")
machine = pl("songs-machine")
worlds = pl("songs-worlds")
classics = pl("songs-classics")
seasons = pl("songs-seasons")
chip = pl("songs-two-voices")                    # public-domain tunes on the console's sound chip
chip_christmas = pl("songs-two-voices-christmas")
atari = pl("songs-atari")                       # Third Voice songs Through the Atari: 16 levels of volume
atari_seasons = pl("songs-atari-seasons")

def is_december() =
  time.local().month == 12
end

# Most of the day: our own games, with a few songs about the machine, the
# worlds and the classics among them, and now and then a Two Voices tune. About
# one song in fourteen, an hour or so apart, is played Through the Atari.
# In December, the Christmas songs and carols too.
everyday = random(weights=[8, 1, 1, 2, 1, 1], [games, machine, worlds, classics, chip, atari])
december = random(weights=[16, 2, 2, 4, 2, 2, 2, 2, 1], [games, machine, worlds, classics, chip, seasons, chip_christmas, atari, atari_seasons])
music = fallback(track_sensitive=true, [switch([(is_december, december)]), everyday])

# Cartridge Classics, 6-9pm: mostly classics and worlds, some of our own, and
# about one song in fifteen Through the Atari, as in the other shows.
classics_mix = random(weights=[8, 4, 2, 1], [classics, worlds, games, atari])

# --- Between the songs ---------------------------------------------------

ids = pl("clips-ids")
ads = pl("clips-ads")
night_ids = pl("clips-night")
reports = pl("clips-reports")            # the town report, the weather, Keywick traffic

# The hosts' talk, one list per show, so each show sounds like its host.
talk_breakfast = pl("clips-talk-breakfast")
talk_afternoon = pl("clips-talk-afternoon")
talk_classics = pl("clips-talk-classics")
talk_late = pl("clips-talk-late")

# Three songs, then a break. The breaks go round: the host, an ad, a station
# ID, the host, an ad, a report. At about four minutes a song that is near two
# ads an hour. Only clips passed on the listening page are in these lists; an
# empty list is skipped, so the station plays what it has.
def breaks(talk) =
  rotate([talk, ads, ids, talk, ads, reports])
end

def hosted(songs, talk) =
  rotate(weights=[3, 1], [songs, breaks(talk)])
end

breakfast = hosted(music, talk_breakfast)
afternoon = hosted(music, talk_afternoon)
classics_show = hosted(classics_mix, talk_classics)
late_night = hosted(music, talk_late)

# No ads in the hour of plain music or in the test pattern: songs and IDs.
plain = rotate(weights=[4, 1], [music, ids])
test_pattern = rotate(weights=[5, 1], [music, rotate([night_ids, ids])])

# --- The shows, in Perth time (the container runs on Australia/Perth) -----

station = switch(id="shows", [
  ({ 6h-10h }, breakfast),       # Breakfast
  ({ 10h-12h }, plain),          # Music, nobody talks
  ({ 12h-18h }, afternoon),      # Afternoon
  ({ 18h-21h }, classics_show),  # Cartridge Classics
  ({ 21h-2h }, late_night),      # Late Night
  ({ 2h-6h }, test_pattern),     # Test Pattern
])

# --- The news, early in each hour of a hosted show -------------------------

# A bulletin: an opening, eight items, a sign-off. The items are shuffled and
# each is used once before any comes back, so the news sounds new for days.
news_open = pl("clips-news-open")
news_items = pl("clips-news")
news_close = pl("clips-news-close")
bulletin = rotate(weights=[1, 8, 1], [news_open, news_items, news_close])

# The first song to end in the first quarter of an hour hands over to the news,
# once an hour, in the hosted shows only. The bulletin runs until its sign-off,
# or ten clips if there is no sign-off yet.
news_hour = ref(-1)
in_news = ref(false)
news_count = ref(0)

def hosted_hour(h) =
  (h >= 6 and h < 10) or h >= 12 or h < 2
end

def news_now() =
  t = time.local()
  in_news() or (t.min < 15 and news_hour() != t.hour and hosted_hour(t.hour))
end

def on_news(m) =
  h = time.local().hour
  if news_hour() != h or m["kind"] == "news open" then
    in_news := true
    news_count := 0
    news_hour := h
  end
  news_count := news_count() + 1
  if m["kind"] == "news close" or news_count() >= 10 then
    in_news := false
  end
end

bulletin.on_track(synchronous=true, on_news)
station = switch(id="news", track_sensitive=true, [(news_now, bulletin), ({ true }, station)])

# If every playlist fails, play the songs at random so the stream never stops.
station = fallback(track_sensitive=false, [station, music])
station = crossfade(duration=4., fade_in=1.5, fade_out=2.5, station)
station = mksafe(station)

# --- Now playing, for the page -------------------------------------------

def show_name() =
  h = time.local().hour
  if h >= 6 and h < 10 then "Breakfast"
  elsif h >= 10 and h < 12 then "Music"
  elsif h >= 12 and h < 18 then "Afternoon"
  elsif h >= 18 and h < 21 then "Cartridge Classics"
  elsif h >= 21 or h < 2 then "Late Night"
  else "Test Pattern" end
end

history = ref([])

def item(m) =
  {
    kind = m["kind"],
    sound = m["sound"],             # how a song sounds: original, atari or chip
    title = m["title"],
    game = m["game"],
    album = m["album"],
    link = m["link"],
    lyrics = m["lyrics"],
    image = m["image"],
    about = m["about"],
    started = time()
  }
end

def write_now_playing(m) =
  if m["kind"] != "" then
    it = item(m)
    history := list.prefix(11, it :: history())
    played = list.tl(history())
    data = json.stringify({station = "Switchbox Radio", show = show_name(), now = it, played = played})
    file.write(atomic=true, temp_dir="/np", data=data, np_file)
  end
end

station.on_track(synchronous=false, write_now_playing)

# --- The stream ----------------------------------------------------------

output.icecast(
  %mp3(bitrate=128, samplerate=44100, stereo=true),
  host=environment.get(default="icecast", "ICECAST_HOST"),
  port=8000,
  password=environment.get("ICECAST_SOURCE_PASSWORD"),
  mount="/live",
  name="Switchbox Radio",
  description="Songs and stories from the RetroVerse games",
  url="https://switchbox-radio.retroverse.studio/",
  station
)
