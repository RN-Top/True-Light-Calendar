"""TRUE LIGHT CALENDAR - the Streamlit page.

Drew's True Light model (spring new year, moon months,
Sunday = Day 1, Jan 1 = the Fall) side by side with
today's calendar, plus the live sky, old feasts and
light days.

Files: app.py, engine.py, visuals.py, sky.py, live.py,
holidays.py, lightdays.py, location.py,
printcal.py, requirements.txt
"""

from __future__ import annotations

from datetime import date, datetime, timedelta, timezone

import streamlit as st

from engine import drew_year, drew_year_for
from holidays import feasts_html
from lightdays import light_html
from live import show_live
from location import pick_place, tz_hours
from printcal import show_downloads
from sabbath import MODES as SAB_MODES
from sabbath import SabbathRule
from visuals import (BASE_CSS, BG, CYAN, compare_strip,
                     day_cards, events_table, hero,
                     month_grids, thread_key, year_wheel)

st.set_page_config(
    page_title="True Light Calendar vs Today's Calendar",
    page_icon="🌙", layout="wide")

# ---- global look: dark, neon, big text -----------------
st.markdown(f"""
<style>
{BASE_CSS}
html, body, [data-testid="stAppViewContainer"] {{
  background:{BG}; }}
[data-testid="stHeader"] {{ background:transparent; }}
.block-container {{ padding-top: 1.2rem;
  max-width: 1300px; }}
h2, h3 {{ font-family:'Orbitron',sans-serif !important;
  color:{CYAN} !important; letter-spacing:.06em;
  text-shadow: 0 0 10px {CYAN}66; }}
p, label, .stMarkdown, .stRadio label,
.stSelectbox label {{ font-size:19px !important; }}
.stTabs [data-baseweb="tab"] p {{
  font-family:'Orbitron',sans-serif;
  font-size:16px !important; font-weight:700; }}
.stTabs [aria-selected="true"] p {{
  color:{CYAN} !important; }}
</style>""", unsafe_allow_html=True)


@st.cache_data(show_spinner="Reading the moon...")
def get_year(label: int, tz: float, rule: str, anchor: str):
    return drew_year(label, tz, rule, anchor)


@st.cache_data
def get_year_for(d: date, tz: float, rule: str,
                 anchor: str):
    return drew_year_for(d, tz, rule, anchor)


st.html(hero())

# ---- location (automatic, can be turned off) ----------
place = pick_place()
lat, lon = place["lat"], place["lon"]
tz = tz_hours(place["zone"])

# ---- settings ------------------------------------------
with st.expander("⚙️  SETTINGS", expanded=False):
    c1, c2 = st.columns(2)
    with c1:
        rule = st.radio(
            "A month starts on…", ["new", "crescent"],
            format_func=lambda x: {
                "new": "the dark new moon",
                "crescent": "the first sliver (day after)"
            }[x])
    with c2:
        anchor = st.radio(
            "Month 1 is…", ["after", "nearest"],
            format_func=lambda x: {
                "after": "first new moon AFTER the spring "
                         "equinox (always spring)",
                "nearest": "the new moon NEAREST the "
                           "spring equinox"}[x])
    sab_pick = st.radio(
        "The Sabbath is…", list(SAB_MODES),
        format_func=lambda x: SAB_MODES[x],
        help="Every way runs sunset to sunset.")

sab_mode = SabbathRule(sab_pick, tz, lat, lon)


def year_for(d: date):
    return get_year_for(d, tz, rule, anchor)


# ---- live sky ------------------------------------------
st.markdown("## ◉ LIVE SKY · RIGHT NOW")
show_live(tz, lat, lon, year_for, sab_mode)

now_local = datetime.now(timezone.utc) + timedelta(hours=tz)
today = now_local.date()

picked = st.date_input(
    "📅  Pick any day to compare (defaults to today)",
    value=today, min_value=date(1902, 1, 1),
    max_value=date(2099, 12, 31))

y_sel = get_year_for(picked, tz, rule, anchor)

st.markdown("## ◉ THIS DAY, BOTH CALENDARS")
st.html(day_cards(y_sel, picked, sab_mode))

st.markdown("## ◉ THE TWO YEARS")
year_options = list(range(1902, 2099))
year_label = st.selectbox(
    "True Light year (starts in the spring of…)",
    year_options, index=year_options.index(y_sel.label))
y = get_year(year_label, tz, rule, anchor)
st.html(compare_strip(y))

tabs = st.tabs(["🗓  MONTH BY MONTH", "🌀  YEAR WHEEL",
                "★  KEY DAYS", "✺  LIGHT DAYS",
                "🔥  OLD FEASTS", "⬇  SAVE / PRINT",
                "📜  THE THREAD"])
with tabs[0]:
    st.html(month_grids(y, picked, sab_mode))
with tabs[1]:
    st.html(year_wheel(y, picked))
with tabs[2]:
    st.html(events_table(y))
with tabs[3]:
    st.html(light_html(y, tz))
with tabs[4]:
    feast_year = st.selectbox(
        "Holidays in the year…", year_options,
        index=year_options.index(picked.year),
        key="feast_year")
    st.html(feasts_html(feast_year, tz, year_for))
with tabs[5]:
    show_downloads(y, tz, today,
                   f"{year_label}|{tz}|{rule}|{anchor}",
                   sab_mode)
with tabs[6]:
    st.html(thread_key())
    st.caption(
        "This is a visual of the model in the Nov 12, "
        "2026 thread with Drew — built to see it, not as "
        "a claim that it's the true calendar. Moon, sun, "
        "equinox and Venus positions are calculated "
        "(Meeus / JPL formulas).")
