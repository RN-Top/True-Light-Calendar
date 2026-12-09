"""True Light Calendar - the Sabbath.

Two ways to count it (pick in Settings):
  "seventh" - Day 7 of the True Light week
              (Saturday), since Sunday is Day 1.
  "lunar"   - days 8, 15, 22 and 29 of each moon
              month (the "lunar Sabbath" reading).
Either way it runs from sunset the evening before
to sunset on the day itself.
"""

from __future__ import annotations

from datetime import date, datetime, timedelta

import sky

MODES = {
    "seventh": "Day 7 of the week (Saturday)",
    "lunar": "Moon Sabbath: days 8, 15, 22, 29 of "
             "each moon month",
}
LUNAR_DAYS = (8, 15, 22, 29)


def is_sabbath(dd, mode: str = "seventh") -> bool:
    """True if this True Light day is a Sabbath."""
    if dd is None:
        return False
    if mode == "lunar":
        return dd.day in LUNAR_DAYS
    return dd.weekday_drew == 7


def _sunset(d: date, tz: float, lat: float,
            lon: float) -> datetime:
    """Sunset (naive UTC) on local date d."""
    day0 = datetime(d.year, d.month, d.day) \
        - timedelta(hours=tz)
    s = sky.rise_set("sun", day0, lat, lon)[1]
    if s is None:            # far north/south: use 6 pm
        s = day0 + timedelta(hours=18)
    return s


def sabbath_now(now: datetime, tz: float, lat: float,
                lon: float, year_for, mode: str) -> dict:
    """Is it Sabbath now, and when it starts or ends.

    Returns {"on": bool, "start": utc, "end": utc}.
    """
    today = (now + timedelta(hours=tz)).date()
    for off in (0, 1):
        d = today + timedelta(days=off)
        dd = year_for(d).by_date.get(d)
        if is_sabbath(dd, mode):
            start = _sunset(d - timedelta(days=1), tz,
                            lat, lon)
            end = _sunset(d, tz, lat, lon)
            if start <= now < end:
                return {"on": True, "start": start,
                        "end": end}
    for ahead in range(0, 40):
        d = today + timedelta(days=ahead)
        dd = year_for(d).by_date.get(d)
        if is_sabbath(dd, mode):
            start = _sunset(d - timedelta(days=1), tz,
                            lat, lon)
            end = _sunset(d, tz, lat, lon)
            if start > now:
                return {"on": False, "start": start,
                        "end": end}
    return {"on": False, "start": None, "end": None}
