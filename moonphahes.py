"""True Light Calendar - exact moon quarters.

The four main moon moments, to the minute:
  0.00 NEW MOON
  0.25 FIRST QUARTER
  0.50 FULL MOON
  0.75 LAST QUARTER
Formulas from Jean Meeus, Astronomical Algorithms,
chapter 49 (good to about a minute).
"""

from __future__ import annotations

import math
from datetime import datetime

from engine import _moon_phase_jde, jd_to_datetime_utc

NAMES = {0.0: "NEW MOON", 0.25: "FIRST QUARTER",
         0.5: "FULL MOON", 0.75: "LAST QUARTER"}


def _s(d: float) -> float:
    return math.sin(math.radians(d))


def _c(d: float) -> float:
    return math.cos(math.radians(d))


def _quarter_jde(k: float) -> float:
    """k + 0.25 = first quarter, k + 0.75 = last."""
    T = k / 1236.85
    jde = (2451550.09766 + 29.530588861 * k
           + 0.00015437 * T ** 2
           - 0.000000150 * T ** 3
           + 0.00000000073 * T ** 4)
    E = 1 - 0.002516 * T - 0.0000074 * T ** 2
    M = (2.5534 + 29.10535670 * k
         - 0.0000014 * T ** 2 - 0.00000011 * T ** 3)
    Mp = (201.5643 + 385.81693528 * k
          + 0.0107582 * T ** 2 + 0.00001238 * T ** 3
          - 0.000000058 * T ** 4)
    F = (160.7108 + 390.67050284 * k
         - 0.0016118 * T ** 2 - 0.00000227 * T ** 3
         + 0.000000011 * T ** 4)
    Om = (124.7746 - 1.56375588 * k
          + 0.0020672 * T ** 2 + 0.00000215 * T ** 3)

    corr = (-0.62801 * _s(Mp)
            + 0.17172 * E * _s(M)
            - 0.01183 * E * _s(Mp + M)
            + 0.00862 * _s(2 * Mp)
            + 0.00804 * _s(2 * F)
            + 0.00454 * E * _s(Mp - M)
            + 0.00204 * E * E * _s(2 * M)
            - 0.00180 * _s(Mp - 2 * F)
            - 0.00070 * _s(Mp + 2 * F)
            - 0.00040 * _s(3 * Mp)
            - 0.00034 * E * _s(2 * Mp - M)
            + 0.00032 * E * _s(M + 2 * F)
            + 0.00032 * E * _s(M - 2 * F)
            - 0.00028 * E * E * _s(Mp + 2 * M)
            + 0.00027 * E * _s(2 * Mp + M)
            - 0.00017 * _s(Om)
            - 0.00005 * _s(Mp - M - 2 * F)
            + 0.00004 * _s(2 * Mp + 2 * F)
            - 0.00004 * _s(Mp + M + 2 * F)
            + 0.00004 * _s(Mp - 2 * M)
            + 0.00003 * _s(Mp + M - 2 * F)
            + 0.00003 * _s(3 * M)
            + 0.00002 * _s(2 * Mp - 2 * F)
            + 0.00002 * _s(Mp - M + 2 * F)
            - 0.00002 * _s(3 * Mp + M))
    W = (0.00306 - 0.00038 * E * _c(M)
         + 0.00026 * _c(Mp) - 0.00002 * _c(Mp - M)
         + 0.00002 * _c(Mp + M) + 0.00002 * _c(2 * F))
    frac = round((k % 1) * 4) / 4
    corr += W if frac == 0.25 else -W

    A = [299.77 + 0.107408 * k - 0.009173 * T ** 2,
         251.88 + 0.016321 * k, 251.83 + 26.651886 * k,
         349.42 + 36.412478 * k, 84.66 + 18.206239 * k,
         141.74 + 53.303771 * k, 207.14 + 2.453732 * k,
         154.84 + 7.306860 * k, 34.52 + 27.261239 * k,
         207.19 + 0.121824 * k, 291.34 + 1.844379 * k,
         161.72 + 24.198154 * k, 239.56 + 25.513099 * k,
         331.55 + 3.592518 * k]
    Ac = [325, 165, 164, 126, 110, 62, 60, 56, 47, 42,
          40, 37, 35, 23]
    add = sum(a * 1e-6 * _s(x) for a, x in zip(Ac, A))
    return jde + corr + add


def phase_time(k: float) -> datetime:
    """UTC time of the phase with index k."""
    frac = round((k % 1) * 4) / 4
    if frac in (0.0, 0.5):
        return jd_to_datetime_utc(_moon_phase_jde(k))
    return jd_to_datetime_utc(_quarter_jde(k))


def quarters_between(start: datetime, end: datetime):
    """All 4 main phases from start to end.

    Returns a list of (utc_time, name), in order.
    """
    years = (start - datetime(2000, 1, 6)).days / 365.2425
    k = math.floor(years * 12.3685) - 2
    out = []
    while True:
        for frac in (0.0, 0.25, 0.5, 0.75):
            t = phase_time(k + frac)
            if t > end:
                return out
            if t >= start:
                out.append((t, NAMES[frac]))
        k += 1
