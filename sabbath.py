"""True Light Calendar - the Sabbath.

Default: it goes with the real moon. A Sabbath is the
sunset-to-sunset day that holds the exact moment of
each of the moon's four quarters:
  NEW MOON -> FIRST QUARTER -> FULL MOON -> LAST QUARTER
These are about 7.4 days apart (29.53 / 4), not an
even 7, so they are worked out from the sky, not
counted.

Other choices in Settings:
  "lunar"   - counted days 8, 15, 22, 29 of each
              moon month (the even-7 count)
  "seventh" - Saturday (weekday count)
"""

from __future__ import annotations

from datetime import date, datetime, timedelta

import sky
from moonphases import quarters_between

MODES = {
    "quarters": "With the moon, exact: new moon, first "
                "quarter, full moon, last quarter",
    "lunar": "Counted: days 8, 15, 22, 29 of each moon "
             "month",
    "seventh": "Saturday (weekday count)",
}
LUNAR_DAYS = (8, 15, 22, 29)


def _sunset(d: date, tz: float, lat: float,
            lon: float) -> datetime:
    """Sunset (naive UTC) on local date d."""
    day0 = datetime(d.year, d.month, d.day) \
        - timedelta(hours=tz)
    s = sky.rise_set("sun", day0, lat, lon)[1]
    if s is None:            # far north/south: use 6 pm
        s = day0 + timedelta(hours=18)
    return s


class SabbathRule:
    """Which days are Sabbath, for one place and mode."""

    def __init__(self, mode: str, tz: float, lat: float,
                 lon: float):
        self.mode = mode
        self.tz = tz
        self.lat = lat
        self.lon = lon
        self._years: dict[int, dict] = {}

    def __str__(self) -> str:
        return (f"{self.mode}|{self.tz}|"
                f"{self.lat:.3f}|{self.lon:.3f}")

    __repr__ = __str__

    def _quarter_days(self, year: int) -> dict:
        """{sabbath date: (phase name, exact utc)}."""
        if year not in self._years:
            out = {}
            start = datetime(year, 1, 1) - timedelta(days=3)
            end = datetime(year + 1, 1, 1) \
                + timedelta(days=3)
            for t, name in quarters_between(start, end):
                loc = t + timedelta(hours=self.tz)
                d = loc.date()
                if t >= _sunset(d, self.tz, self.lat,
                                self.lon):
                    d += timedelta(days=1)
                out[d] = (name, t)
            self._years[year] = out
        return self._years[year]

    def phase(self, d: date):
        """(phase name, exact utc) or None."""
        return self._quarter_days(d.year).get(d)

    def label(self, dd) -> str:
        """Sabbath text for a True Light day, or ''."""
        if dd is None:
            return ""
        if self.mode == "quarters":
            p = self.phase(dd.greg)
            return f"{p[0]} SABBATH" if p else ""
        if self.mode == "lunar":
            return "SABBATH" if dd.day in LUNAR_DAYS else ""
        return "SABBATH" if dd.weekday_drew == 7 else ""

    def exact(self, dd) -> str:
        """Exact local time of the moon quarter, or ''."""
        if dd is None or self.mode != "quarters":
            return ""
        p = self.phase(dd.greg)
        if not p:
            return ""
        loc = p[1] + timedelta(hours=self.tz)
        return loc.strftime("%a %b %d, %I:%M %p")


def _rule(mode) -> SabbathRule:
    if isinstance(mode, SabbathRule):
        return mode
    return SabbathRule(str(mode), -5.0, 26.142, -81.795)


def is_sabbath(dd, mode="quarters") -> bool:
    """True if this True Light day is a Sabbath."""
    return bool(_rule(mode).label(dd))


def sabbath_label(dd, mode="quarters") -> str:
    return _rule(mode).label(dd)


def sabbath_now(now: datetime, tz: float, lat: float,
                lon: float, year_for, mode) -> dict:
    """Is it Sabbath now, and when it starts or ends.

    Returns {"on", "start", "end", "name"}.
    """
    rule = _rule(mode)
    today = (now + timedelta(hours=tz)).date()
    for off in (0, 1):
        d = today + timedelta(days=off)
        dd = year_for(d).by_date.get(d)
        name = rule.label(dd)
        if name:
            start = _sunset(d - timedelta(days=1), tz,
                            lat, lon)
            end = _sunset(d, tz, lat, lon)
            if start <= now < end:
                return {"on": True, "start": start,
                        "end": end, "name": name}
    for ahead in range(0, 40):
        d = today + timedelta(days=ahead)
        dd = year_for(d).by_date.get(d)
        name = rule.label(dd)
        if name:
            start = _sunset(d - timedelta(days=1), tz,
                            lat, lon)
            end = _sunset(d, tz, lat, lon)
            if start > now:
                return {"on": False, "start": start,
                        "end": end, "name": name}
    return {"on": False, "start": None, "end": None,
            "name": ""}
