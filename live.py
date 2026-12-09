"""True Light Calendar - the LIVE SKY section.

Refreshes itself every minute. A small script inside
the page ticks the clock and the countdowns every second.
"""

from __future__ import annotations

import json
from datetime import date, datetime, timedelta
from html import escape

import streamlit as st
import streamlit.components.v1 as components

import sky
from moonphases import quarters_between
from sabbath import sabbath_now
from engine import (DREW_WEEKDAYS, full_moons_between,
                    new_moons_between, season_utc,
                    venus_elongation, venus_state)
from visuals import (BASE_CSS, BG, CYAN, GREY, LIME, MAGENTA,
                     ORANGE, PANEL, VIOLET, WHITE, YELLOW)

SEASONS = [("march", "SPRING EQUINOX"),
           ("june", "SUMMER SOLSTICE"),
           ("september", "FALL EQUINOX"),
           ("december", "WINTER SOLSTICE")]


def _ms(dt_utc: datetime) -> int:
    """Naive UTC datetime -> JavaScript milliseconds."""
    return int((dt_utc - datetime(1970, 1, 1))
               .total_seconds() * 1000)


def _clock(dt_utc: datetime | None, tz: float) -> str:
    if dt_utc is None:
        return "—"
    loc = dt_utc + timedelta(hours=tz)
    return loc.strftime("%I:%M %p").lstrip("0")


def _next_season(now: datetime):
    for yr in (now.year, now.year + 1):
        for key, name in SEASONS:
            t = season_utc(yr, key)
            if t > now:
                return name, t
    return "SPRING EQUINOX", season_utc(now.year + 1, "march")


def _sky_state(alt: float) -> tuple[str, str]:
    if alt > 0:
        return "DAY", YELLOW
    if alt > -6:
        return "TWILIGHT", ORANGE
    if alt > -12:
        return "DUSK / DAWN", VIOLET
    if alt > -18:
        return "DEEP TWILIGHT", VIOLET
    return "NIGHT", CYAN


def live_data(now: datetime, tz: float, lat: float,
              lon: float, year_for,
              sab_mode="quarters") -> dict:
    """Everything the live panel shows, for this moment."""
    loc = now + timedelta(hours=tz)
    today = loc.date()
    midnight = datetime(today.year, today.month, today.day)
    day0 = midnight - timedelta(hours=tz)

    lit, waxing, diff = sky.moon_phase(now)
    m_lon, _, m_dist = sky.moon_ecliptic(now)
    m_alt, m_az = sky.moon_alt_az(now, lat, lon)
    s_alt, s_az = sky.sun_alt_az(now, lat, lon)
    m_rise, m_set = sky.rise_set("moon", day0, lat, lon)
    s_rise, s_set = sky.rise_set("sun", day0, lat, lon)

    span = timedelta(days=40)
    last_new = new_moons_between(now - span, now)[-1]
    next_new = new_moons_between(now, now + span)[0]
    next_full = full_moons_between(now, now + span)[0]

    # next sunrise / sunset after this moment
    nxt_rise, nxt_set = s_rise, s_set
    if nxt_rise is None or nxt_rise <= now:
        nxt_rise = sky.rise_set("sun", day0 + timedelta(days=1),
                                lat, lon)[0]
    if nxt_set is None or nxt_set <= now:
        nxt_set = sky.rise_set("sun", day0 + timedelta(days=1),
                               lat, lon)[1]

    y = year_for(today)
    dd = y.by_date[today]
    nxt_month = next((m for m in y.months if m.start > today),
                     None)
    if nxt_month is None:
        y2 = year_for(y.end + timedelta(days=1))
        nxt_month = y2.months[0]
    nm_start = datetime(nxt_month.start.year,
                        nxt_month.start.month,
                        nxt_month.start.day)
    nm_start_utc = nm_start - timedelta(hours=tz)
    y_next = year_for(y.end + timedelta(days=1))
    ny = y_next.months[0].start
    ny_utc = datetime(ny.year, ny.month, ny.day) \
        - timedelta(hours=tz)
    season_name, season_t = _next_season(now)

    el = venus_elongation(now)
    sab = sabbath_now(now, tz, lat, lon, year_for, sab_mode)
    q = {}
    for t, name in quarters_between(now, now + span):
        q.setdefault(name, t)
    return {
        "q": q,
        "sab": sab,
        "now": now, "tz": tz, "loc": loc,
        "lit": lit, "waxing": waxing, "diff": diff,
        "phase": sky.phase_name(diff),
        "moon_sign": sky.sign_of(m_lon),
        "sun_sign": sky.sign_of(sky.sun_ecliptic(now)),
        "m_alt": m_alt, "m_az": m_az, "m_dist": m_dist,
        "s_alt": s_alt, "s_az": s_az,
        "m_rise": m_rise, "m_set": m_set,
        "s_rise": s_rise, "s_set": s_set,
        "last_new": last_new, "next_new": next_new,
        "next_full": next_full,
        "next_rise": nxt_rise, "next_set": nxt_set,
        "dd": dd, "month_name": y.months[dd.month - 1].old_name,
        "next_month": nxt_month, "next_month_utc": nm_start_utc,
        "new_year_utc": ny_utc, "new_year": ny,
        "season": season_name, "season_t": season_t,
        "venus": venus_state(el), "venus_el": el,
    }


def moon_svg(lit: float, waxing: bool, size: int = 220) -> str:
    """Moon picture with the lit part drawn to scale.

    Lit side is on the right while growing (as seen
    from the northern half of the Earth).
    """
    r = size / 2 - 6
    c = size / 2
    rx = abs(r * (1 - 2 * lit))
    if waxing:
        limb, term = 1, (0 if lit < 0.5 else 1)
    else:
        limb, term = 0, (1 if lit < 0.5 else 0)
    top = f"{c:.1f} {c - r:.1f}"
    bot = f"{c:.1f} {c + r:.1f}"
    path = (f"M {top} A {r:.1f} {r:.1f} 0 0 {limb} {bot} "
            f"A {rx:.1f} {r:.1f} 0 0 {term} {top} Z")
    glow = "#fff6c8"
    return f"""
<svg viewBox="0 0 {size} {size}" width="{size}"
  height="{size}" role="img" aria-label="moon">
 <defs><filter id="mg" x="-30%" y="-30%"
   width="160%" height="160%">
  <feGaussianBlur stdDeviation="6"/></filter></defs>
 <circle cx="{c}" cy="{c}" r="{r}" fill="#1a1d38"
   stroke="#3a3f6e" stroke-width="2"/>
 <path d="{path}" fill="{glow}" opacity="0.55"
   filter="url(#mg)"/>
 <path d="{path}" fill="{glow}"/>
</svg>"""


def _row(label: str, value: str, color: str = WHITE) -> str:
    return (f'<div class="lrow"><span class="lk">{label}</span>'
            f'<b style="color:{color}">{value}</b></div>')


def _sab_row(d: dict) -> str:
    sb = d["sab"]
    tz = d["tz"]
    if sb["on"]:
        return (_row("Sabbath", "NOW · ends " +
                     _clock(sb["end"], tz), VIOLET)
                + _row("Which", escape(sb["name"]), VIOLET))
    if sb["start"] is None:
        return _row("Sabbath", "—")
    st_loc = sb["start"] + timedelta(hours=tz)
    return (_row("Next Sabbath", st_loc.strftime("%a ")
                 + _clock(sb["start"], tz), VIOLET)
            + _row("Which", escape(sb["name"]), VIOLET))


def sky_cards(d: dict) -> str:
    tz = d["tz"]
    dd = d["dd"]
    pct = d["lit"] * 100
    pct_txt = f"{pct:.1f}%" if pct < 10 else f"{pct:.0f}%"
    age = (d["now"] - d["last_new"]).total_seconds() / 86400
    ms, mi, mdeg = d["moon_sign"]
    ss, si, sdeg = d["sun_sign"]
    if d["m_alt"] > 0:
        m_where = (f"UP · {sky.compass(d['m_az'])} · "
                   f"{d['m_alt']:.0f}° high")
        m_col = LIME
    else:
        m_where = "BELOW THE HORIZON"
        m_col = GREY
    s_state, s_col = _sky_state(d["s_alt"])
    if d["s_alt"] > 0:
        s_where = (f"{sky.compass(d['s_az'])} · "
                   f"{d['s_alt']:.0f}° high")
    else:
        s_where = f"{-d['s_alt']:.0f}° below the horizon"
    venus = {"MORNING": "MORNING STAR · rises before the sun",
             "EVENING": "EVENING STAR · after sunset",
             "INVISIBLE": "INVISIBLE · lost in the sun"
             }[d["venus"]]
    grow = "GROWING ↑" if d["waxing"] else "SHRINKING ↓"
    nm = d["next_month"]
    return f"""
<style>{BASE_CSS}
.dc.live {{ display:grid; gap:14px;
  grid-template-columns: repeat(3, 1fr); margin:6px 0; }}
@media (max-width: 900px) {{
  .dc.live {{ grid-template-columns: 1fr; }} }}
.dc.live .lc {{ background:{PANEL}; border-radius:18px;
  padding:16px 18px; border:3px solid {CYAN};
  box-shadow:0 0 22px {CYAN}44; }}
.dc.live .lc.sun {{ border-color:{YELLOW};
  box-shadow:0 0 22px {YELLOW}44; }}
.dc.live .lc.tl {{ border-color:{MAGENTA};
  box-shadow:0 0 22px {MAGENTA}44; }}
.dc.live .tag {{ font-size:15px; letter-spacing:.18em;
  color:{GREY}; }}
.dc.live .big {{ font-size:clamp(26px,6vw,38px);
  font-weight:900; line-height:1.1; margin:6px 0; }}
.dc.live .mwrap {{ text-align:center; margin:4px 0; }}
.dc.live .lrow {{ display:flex; justify-content:space-between;
  gap:10px; font-size:20px; padding:5px 0;
  border-bottom:1px solid #ffffff14; }}
.dc.live .lk {{ color:{GREY}; }}
</style>
<div class="dc live">
 <div class="lc">
  <div class="tag orb">THE MOON · RIGHT NOW</div>
  <div class="mwrap">{moon_svg(d['lit'], d['waxing'])}</div>
  <div class="big orb glow-c">{d['phase']}</div>
  {_row("Lit", pct_txt, YELLOW)}
  {_row("Light is", grow, LIME if d['waxing'] else ORANGE)}
  {_row("Moon age", f"{age:.2f} days")}
  {_row("Where", m_where, m_col)}
  {_row("Moonrise", _clock(d['m_rise'], tz))}
  {_row("Moonset", _clock(d['m_set'], tz))}
  {_row("Sign", f"{mi} {ms} {mdeg:.0f}°", VIOLET)}
  {_row("Distance", f"{d['m_dist']:,.0f} km")}
 </div>
 <div class="lc sun">
  <div class="tag orb">THE SUN · RIGHT NOW</div>
  <div class="big orb glow-y">{s_state}</div>
  {_row("Where", s_where, s_col)}
  {_row("Sunrise", _clock(d['s_rise'], tz))}
  {_row("Sunset", _clock(d['s_set'], tz))}
  {_row("Sign", f"{si} {ss} {sdeg:.0f}°", VIOLET)}
  {_row("Next", escape(d['season']))}
  <div class="tag orb" style="margin-top:14px">VENUS</div>
  <div style="font-size:21px;color:{VIOLET};font-weight:700;
    margin-top:4px">{venus}</div>
  {_row("From the sun", f"{abs(d['venus_el']):.0f}°")}
 </div>
 <div class="lc tl">
  <div class="tag orb">TRUE LIGHT · RIGHT NOW</div>
  <div class="big orb glow-m">MONTH {dd.month} · DAY {dd.day}</div>
  {_row("Month", escape(d['month_name']))}
  {_row("Week", DREW_WEEKDAYS[dd.weekday_drew - 1], CYAN)}
  {_row("Half", "SPRING ↑" if dd.half == "SPRING"
        else "FALL ↓", LIME if dd.half == "SPRING" else ORANGE)}
  {_sab_row(d)}
  {_row("Next month", f"Month {nm.number} · "
        f"{nm.start.strftime('%b %d')}")}
  {_row("Spring New Year", d['new_year'].strftime('%b %d, %Y'),
        LIME)}
 </div>
</div>"""


def ticker_html(d: dict) -> str:
    """Clock and countdowns that tick every second."""
    items = [
        ("NEW MOON", d["next_new"], CYAN),
        ("FULL MOON", d["next_full"], YELLOW),
        ("SUNRISE", d["next_rise"], ORANGE),
        ("SUNSET", d["next_set"], MAGENTA),
        (f"TRUE LIGHT MONTH {d['next_month'].number}",
         d["next_month_utc"], MAGENTA),
        (d["season"], d["season_t"], LIME),
        ("SPRING NEW YEAR", d["new_year_utc"], LIME),
    ]
    sb = d["sab"]
    if sb["on"]:
        items.append(("SABBATH ENDS", sb["end"], VIOLET))
    elif sb["start"] is not None:
        items.append(("SABBATH BEGINS", sb["start"], VIOLET))
    items.append(("FIRST QUARTER", d["q"]["FIRST QUARTER"],
                  CYAN))
    items.append(("LAST QUARTER", d["q"]["LAST QUARTER"],
                  CYAN))
    data = [{"n": n, "t": _ms(t), "c": c}
            for n, t, c in items if t is not None]
    data.sort(key=lambda x: x["t"])
    cfg = json.dumps({"tz": d["tz"], "items": data})
    return f"""
<style>{BASE_CSS}
body {{ margin:0; background:{BG}; }}
.tk {{ background:{PANEL}; border:3px solid {CYAN};
  border-radius:18px; padding:14px 16px;
  box-shadow:0 0 22px {CYAN}44; }}
.clk {{ text-align:center; font-size:clamp(36px,11vw,64px);
  font-weight:900; }}
.dt {{ text-align:center; font-size:20px; color:{GREY};
  margin-bottom:8px; }}
.r {{ display:flex; justify-content:space-between;
  align-items:center; gap:8px; padding:7px 0;
  border-bottom:1px solid #ffffff14; font-size:18px; }}
.r .n {{ font-weight:700; }}
.r .v {{ font-variant-numeric:tabular-nums;
  font-weight:700; color:{WHITE}; white-space:nowrap; }}
</style>
<div class="dc tk">
 <div class="clk orb glow-c" id="clk">--:--:--</div>
 <div class="dt" id="dt"></div>
 <div id="rows"></div>
</div>
<script>
const CFG = {cfg};
const pad = n => String(n).padStart(2, "0");
const DAYS = ["Sun","Mon","Tue","Wed","Thu","Fri","Sat"];
const MON = ["Jan","Feb","Mar","Apr","May","Jun",
  "Jul","Aug","Sep","Oct","Nov","Dec"];
function left(ms) {{
  if (ms <= 0) return "NOW";
  let s = Math.floor(ms / 1000);
  const d = Math.floor(s / 86400); s %= 86400;
  const h = Math.floor(s / 3600); s %= 3600;
  const m = Math.floor(s / 60); s %= 60;
  const hms = pad(h) + ":" + pad(m) + ":" + pad(s);
  return d > 0 ? d + "d " + hms : hms;
}}
function tick() {{
  const now = Date.now();
  const L = new Date(now + CFG.tz * 3600000);
  let h = L.getUTCHours();
  const ap = h >= 12 ? "PM" : "AM";
  h = h % 12 || 12;
  document.getElementById("clk").textContent =
    h + ":" + pad(L.getUTCMinutes()) + ":" +
    pad(L.getUTCSeconds()) + " " + ap;
  document.getElementById("dt").textContent =
    DAYS[L.getUTCDay()] + " · " + MON[L.getUTCMonth()] +
    " " + L.getUTCDate() + ", " + L.getUTCFullYear();
  let html = "";
  for (const it of CFG.items) {{
    html += '<div class="r"><span class="n orb" ' +
      'style="color:' + it.c + '">' + it.n +
      '</span><span class="v">' + left(it.t - now) +
      '</span></div>';
  }}
  document.getElementById("rows").innerHTML = html;
}}
tick();
setInterval(tick, 1000);
</script>"""


@st.fragment(run_every=60)
def show_live(tz: float, lat: float, lon: float, year_for,
              sab_mode="quarters"):
    """Draws the live panel; reruns by itself each minute.

    If anything goes wrong, it shows the error here and
    the rest of the app keeps working.
    """
    try:
        d = live_data(sky.utc_now(), tz, lat, lon,
                      year_for, sab_mode)
        components.html(ticker_html(d), height=680)
        st.html(sky_cards(d))
    except Exception as err:
        st.warning("The live sky hit a problem. The rest "
                   "of the app still works. Send this "
                   "error to fix it:")
        st.exception(err)
        return
    st.caption("Updates every minute. Clock and countdowns "
               "tick every second. Moon and sun are worked "
               "out for your spot from your settings.")
