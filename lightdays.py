"""True Light Calendar - LIGHT DAYS.

Days of special light in one True Light year, worked
out from the real sky: solstices, equinoxes, the four
Celtic cross-quarter days, every full moon (with its
old name, supermoons and blue moons) and eclipses.
"""

from __future__ import annotations

from datetime import date, datetime, timedelta
from html import escape

import sky
from engine import (full_moons_between, new_moons_between,
                    season_utc)
from visuals import (BASE_CSS, CYAN, GREY, LIME, MAGENTA,
                     ORANGE, PANEL, VIOLET, WHITE, YELLOW)

MOON_NAMES = {1: "WOLF MOON", 2: "SNOW MOON", 3: "WORM MOON",
              4: "PINK MOON", 5: "FLOWER MOON",
              6: "STRAWBERRY MOON", 7: "BUCK MOON",
              8: "STURGEON MOON", 9: "CORN MOON",
              10: "HUNTER'S MOON", 11: "BEAVER MOON",
              12: "COLD MOON"}

# Sun's place on the ecliptic for each Celtic day
CROSS = [(315.0, "IMBOLC (true sky)",
          "Halfway from winter solstice to spring. "
          "Gaelic start of spring, Brigid's day."),
         (45.0, "BELTANE (true sky)",
          "Halfway from spring to summer. Gaelic start "
          "of summer; the fires of May."),
         (135.0, "LUGHNASADH (true sky)",
          "Halfway from summer to fall. First harvest, "
          "the god Lugh."),
         (225.0, "SAMHAIN (true sky) · CELTIC HALLOWEEN",
          "Halfway from fall to winter. Start of the dark "
          "half; the old Celtic new year. The calendar "
          "date is sunset Oct 31, but the sun reaches "
          "this point about a week later.")]

SUPER_KM = 361900   # full moon this close = supermoon


def _sun_at(target: float, start: datetime) -> datetime:
    """First time after start the sun reaches target deg."""
    def gap(t):
        return (sky.sun_ecliptic(t) - target + 180) % 360 - 180

    t = start
    step = timedelta(days=1)
    for _ in range(400):
        if gap(t) < 0 <= gap(t + step):
            lo, hi = t, t + step
            for _ in range(30):
                mid = lo + (hi - lo) / 2
                if gap(mid) < 0:
                    lo = mid
                else:
                    hi = mid
            return lo
        t += step
    return start


def light_days(y, tz: float, year_for=None):
    """List of (date, title, text, color) for year y."""
    start = datetime(y.start.year, y.start.month,
                     y.start.day) - timedelta(days=2)
    end = datetime(y.end.year, y.end.month,
                   y.end.day) + timedelta(days=1)
    out = []

    def loc(t: datetime) -> date:
        return (t + timedelta(hours=tz)).date()

    def tm(t: datetime) -> str:
        lt = t + timedelta(hours=tz)
        return lt.strftime("%I:%M %p").lstrip("0")

    def add(t: datetime, title, text, color):
        d = loc(t)
        if y.start <= d <= y.end:
            out.append((d, title, text, color))

    # solstices and equinoxes
    seas = [("march", "SPRING EQUINOX",
             "Day = night. The light starts to win.", LIME),
            ("june", "SUMMER SOLSTICE",
             "Longest day. The sun at its height.", YELLOW),
            ("september", "FALL EQUINOX",
             "Day = night. The dark starts to win.", ORANGE),
            ("december", "WINTER SOLSTICE",
             "Longest night. The sun 'reborn'.", CYAN)]
    for yr in (y.start.year, y.start.year + 1):
        for key, title, text, col in seas:
            t = season_utc(yr, key)
            add(t, title, f"{text} Exact at {tm(t)}.", col)

    # Celtic cross-quarter days from the real sun
    for deg, title, text in CROSS:
        t = _sun_at(deg, start)
        if loc(t) > y.end:
            t = _sun_at(deg, start - timedelta(days=370))
        add(t, title, f"{text} Exact at {tm(t)}.", VIOLET)

    # St Lucia: old solstice under the Julian calendar
    for yr in (y.start.year, y.start.year + 1):
        d = date(yr, 12, 13)
        if y.start <= d <= y.end:
            out.append((d, "ST LUCIA · OLD SOLSTICE",
                        "Feast of light with candle crowns. "
                        "Under the old Julian calendar this "
                        "was the shortest day.", YELLOW))

    # full moons
    fulls = full_moons_between(start, end)
    sept_eq = season_utc(y.start.year, "september")
    harvest = min(fulls, key=lambda f:
                  abs((f - sept_eq).total_seconds()))
    seen = {}
    for f in fulls:
        d = loc(f)
        key = (d.year, d.month)
        seen[key] = seen.get(key, 0) + 1
        name = MOON_NAMES[d.month]
        if f == harvest:
            name = "HARVEST MOON"
        elif fulls.index(f) == fulls.index(harvest) + 1:
            name = "HUNTER'S MOON"
        bits = [f"Full at {tm(f)}."]
        lat = sky.moon_ecliptic(f)[1]
        dist = sky.moon_ecliptic(f)[2]
        if seen[key] == 2:
            name = "BLUE MOON · " + name
            bits.append("Second full moon this month.")
        if dist < SUPER_KM:
            name = "SUPERMOON · " + name
            bits.append(f"Close: {dist:,.0f} km.")
        if abs(lat) < 1.0:
            name = "LUNAR ECLIPSE · " + name
            bits.append("Earth's shadow bites the moon "
                        "(seen where it's night).")
        elif abs(lat) < 1.6:
            bits.append("Faint (penumbral) lunar eclipse.")
        add(f, name, " ".join(bits), WHITE)

    # solar eclipses at new moon
    for n in new_moons_between(start, end):
        if abs(sky.moon_ecliptic(n)[1]) < 1.5:
            add(n, "SOLAR ECLIPSE",
                f"New moon at {tm(n)} crosses the sun. Seen "
                "only from part of the Earth.", MAGENTA)

    out.sort(key=lambda x: x[0])
    return out


def light_html(y, tz: float) -> str:
    rows = []
    for d, title, text, col in light_days(y, tz):
        dd = y.by_date.get(d)
        tl = (f"MONTH {dd.month} · DAY {dd.day}"
              if dd else "—")
        rows.append(f"""
 <div class="lt" style="border-left-color:{col}">
  <div class="ln orb" style="color:{col}">{escape(title)}</div>
  <div class="ld"><span class="glow-m">
   {d.strftime('%a %b %d, %Y')}</span> ·
   <span class="glow-c">TRUE LIGHT {tl}</span></div>
  <div class="lx">{escape(text)}</div>
 </div>""")
    return f"""
<style>{BASE_CSS}
.dc .lt {{ background:{PANEL}; border-left:8px solid;
  border-radius:14px; padding:12px 16px; margin:10px 0; }}
.dc .ln {{ font-size:clamp(19px,4.6vw,26px);
  font-weight:900; }}
.dc .ld {{ font-size:18px; font-weight:700; margin:4px 0; }}
.dc .lx {{ font-size:19px; color:{WHITE}; }}
</style>
<div class="dc" style="color:{GREY};font-size:18px">
 Worked out from the real sun and moon for the True Light
 year that starts in spring {y.label}. Eclipse lines are
 a quick check: always confirm with NASA's eclipse pages.
</div>
<div class="dc">{''.join(rows)}</div>"""
