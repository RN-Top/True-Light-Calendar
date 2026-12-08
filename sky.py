"""True Light Calendar - live sky math.

Sun and moon positions for any moment, rise and set times,
moon phase and lit percent, and zodiac signs.
Low-precision formulas from Jean Meeus, Astronomical
Algorithms (ch. 12, 13, 25, 47). Good to a few minutes
for rise and set times.
"""

from __future__ import annotations

import math
from datetime import datetime, timedelta, timezone

from engine import datetime_to_jd

SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo",
         "Virgo", "Libra", "Scorpio", "Sagittarius",
         "Capricorn", "Aquarius", "Pisces"]
SIGN_ICONS = ["♈", "♉", "♊", "♋", "♌", "♍",
              "♎", "♏", "♐", "♑", "♒", "♓"]
COMPASS = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE",
           "SSE", "S", "SSW", "SW", "WSW", "W", "WNW",
           "NW", "NNW"]


def _s(d: float) -> float:
    return math.sin(math.radians(d))


def _c(d: float) -> float:
    return math.cos(math.radians(d))


def _jd(dt: datetime) -> float:
    """Julian day for a naive UTC datetime."""
    return datetime_to_jd(dt)


def _t(dt: datetime) -> float:
    return (_jd(dt) - 2451545.0) / 36525.0


def _obliquity(T: float) -> float:
    return 23.439291 - 0.0130042 * T


def _to_equatorial(lon: float, lat: float, T: float):
    """Ecliptic lon/lat -> right ascension, declination."""
    e = _obliquity(T)
    ra = math.degrees(math.atan2(
        _s(lon) * _c(e) - math.tan(math.radians(lat)) * _s(e),
        _c(lon)))
    dec = math.degrees(math.asin(
        _s(lat) * _c(e) + _c(lat) * _s(e) * _s(lon)))
    return ra % 360.0, dec


def sun_ecliptic(dt: datetime) -> float:
    """Sun's apparent ecliptic longitude in degrees."""
    T = _t(dt)
    L0 = 280.46646 + 36000.76983 * T
    M = 357.52911 + 35999.05029 * T
    C = ((1.914602 - 0.004817 * T) * _s(M)
         + (0.019993 - 0.000101 * T) * _s(2 * M)
         + 0.000289 * _s(3 * M))
    om = 125.04 - 1934.136 * T
    return (L0 + C - 0.00569 - 0.00478 * _s(om)) % 360.0


def moon_ecliptic(dt: datetime):
    """Moon longitude, latitude (deg) and distance (km)."""
    T = _t(dt)
    Lp = 218.3164477 + 481267.88123421 * T
    D = 297.8501921 + 445267.1114034 * T
    M = 357.5291092 + 35999.0502909 * T
    Mp = 134.9633964 + 477198.8675055 * T
    F = 93.2720950 + 483202.0175233 * T
    lon = (Lp
           + 6.288774 * _s(Mp)
           + 1.274027 * _s(2 * D - Mp)
           + 0.658314 * _s(2 * D)
           + 0.213618 * _s(2 * Mp)
           - 0.185116 * _s(M)
           - 0.114332 * _s(2 * F)
           + 0.058793 * _s(2 * D - 2 * Mp)
           + 0.057066 * _s(2 * D - M - Mp)
           + 0.053322 * _s(2 * D + Mp)
           + 0.045758 * _s(2 * D - M)
           - 0.040923 * _s(M - Mp)
           - 0.034720 * _s(D)
           - 0.030383 * _s(M + Mp)
           + 0.015327 * _s(2 * D - 2 * F)
           + 0.010980 * _s(Mp - 2 * F)
           + 0.010675 * _s(4 * D - Mp)
           + 0.010034 * _s(3 * Mp))
    lat = (5.128122 * _s(F)
           + 0.280602 * _s(Mp + F)
           + 0.277693 * _s(Mp - F)
           + 0.173237 * _s(2 * D - F)
           + 0.055413 * _s(2 * D - F + Mp)
           + 0.046271 * _s(2 * D - F - Mp)
           + 0.032573 * _s(2 * D + F)
           + 0.017198 * _s(2 * Mp + F))
    dist = (385000.56
            - 20905.355 * _c(Mp)
            - 3699.111 * _c(2 * D - Mp)
            - 2955.968 * _c(2 * D)
            - 569.925 * _c(2 * Mp)
            + 48.888 * _c(M)
            + 246.158 * _c(2 * D - 2 * Mp)
            - 152.138 * _c(2 * D - M - Mp)
            - 170.733 * _c(2 * D + Mp))
    return lon % 360.0, lat, dist


def _gmst(dt: datetime) -> float:
    jd = _jd(dt)
    T = (jd - 2451545.0) / 36525.0
    g = (280.46061837
         + 360.98564736629 * (jd - 2451545.0)
         + 0.000387933 * T * T)
    return g % 360.0


def _alt_az(ra, dec, dt, lat, lon):
    """Altitude and azimuth (deg). lon is east-positive."""
    H = (_gmst(dt) + lon - ra) % 360.0
    alt = math.degrees(math.asin(
        _s(lat) * _s(dec) + _c(lat) * _c(dec) * _c(H)))
    az = math.degrees(math.atan2(
        _s(H), _c(H) * _s(lat) - math.tan(math.radians(dec))
        * _c(lat)))
    return alt, (az + 180.0) % 360.0


def sun_alt_az(dt, lat, lon):
    T = _t(dt)
    ra, dec = _to_equatorial(sun_ecliptic(dt), 0.0, T)
    return _alt_az(ra, dec, dt, lat, lon)


def moon_alt_az(dt, lat, lon):
    """Moon altitude seen from the ground (parallax fixed)."""
    T = _t(dt)
    mlon, mlat, dist = moon_ecliptic(dt)
    ra, dec = _to_equatorial(mlon, mlat, T)
    alt, az = _alt_az(ra, dec, dt, lat, lon)
    par = math.degrees(math.asin(6378.14 / dist))
    return alt - par * _c(alt), az


def moon_phase(dt: datetime):
    """Lit fraction 0..1, waxing True/False, elongation."""
    slon = sun_ecliptic(dt)
    mlon, mlat, _ = moon_ecliptic(dt)
    diff = (mlon - slon) % 360.0
    psi = math.degrees(math.acos(_c(mlat) * _c(diff)))
    lit = (1 - _c(psi)) / 2
    return lit, diff < 180.0, diff


def phase_name(diff: float) -> str:
    """Name from the moon-sun angle (0 = new)."""
    if diff < 6 or diff > 354:
        return "NEW MOON"
    if diff < 84:
        return "WAXING CRESCENT"
    if diff < 96:
        return "FIRST QUARTER"
    if diff < 174:
        return "WAXING GIBBOUS"
    if diff < 186:
        return "FULL MOON"
    if diff < 264:
        return "WANING GIBBOUS"
    if diff < 276:
        return "LAST QUARTER"
    return "WANING CRESCENT"


def sign_of(lon: float) -> tuple[str, str, float]:
    """Zodiac sign, its icon, and degrees into it."""
    i = int(lon // 30) % 12
    return SIGNS[i], SIGN_ICONS[i], lon % 30


def compass(az: float) -> str:
    return COMPASS[int((az + 11.25) // 22.5) % 16]


def rise_set(body: str, day_start_utc: datetime,
             lat: float, lon: float):
    """Rise and set (naive UTC) in the 24h after day_start.

    Steps every 10 minutes, then narrows down each
    crossing. Returns (rise, set); either can be None.
    """
    fn = sun_alt_az if body == "sun" else moon_alt_az
    h0 = -0.833

    def f(t):
        return fn(t, lat, lon)[0] - h0

    step = timedelta(minutes=10)
    rise = sett = None
    t0 = day_start_utc
    a0 = f(t0)
    for _ in range(144):
        t1 = t0 + step
        a1 = f(t1)
        if (a0 < 0) != (a1 < 0):
            lo, hi, flo = t0, t1, a0
            for _ in range(12):
                mid = lo + (hi - lo) / 2
                fm = f(mid)
                if (flo < 0) == (fm < 0):
                    lo, flo = mid, fm
                else:
                    hi = mid
            hit = lo + (hi - lo) / 2
            if a0 < 0 and rise is None:
                rise = hit
            elif a0 >= 0 and sett is None:
                sett = hit
        t0, a0 = t1, a1
    return rise, sett


def utc_now() -> datetime:
    """Current time as a naive UTC datetime."""
    return datetime.now(timezone.utc).replace(tzinfo=None)
