"""True Light Calendar - finding where the user is.

1. Reads the time zone from the visitor's browser
   (no typing needed) and starts from that zone's city.
2. Optional: type a town to get the exact spot.
   Uses the free Open-Meteo place search (no key).
3. Time zone hours come from the zone name, so summer
   time (DST) switches by itself.
"""

from __future__ import annotations

import json
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import streamlit as st

DEFAULT_ZONE = "America/New_York"

# zone -> (city label, latitude, longitude)
ZONES = {
    "America/New_York": ("New York", 40.71, -74.01),
    "America/Detroit": ("Detroit", 42.33, -83.05),
    "America/Toronto": ("Toronto", 43.65, -79.38),
    "America/Chicago": ("Chicago", 41.88, -87.63),
    "America/Denver": ("Denver", 39.74, -104.99),
    "America/Phoenix": ("Phoenix", 33.45, -112.07),
    "America/Los_Angeles": ("Los Angeles", 34.05, -118.24),
    "America/Anchorage": ("Anchorage", 61.22, -149.90),
    "Pacific/Honolulu": ("Honolulu", 21.31, -157.86),
    "America/Indiana/Indianapolis":
        ("Indianapolis", 39.77, -86.16),
    "America/Kentucky/Louisville":
        ("Louisville", 38.25, -85.76),
    "America/Boise": ("Boise", 43.62, -116.20),
    "America/Puerto_Rico": ("San Juan", 18.47, -66.11),
    "America/Halifax": ("Halifax", 44.65, -63.58),
    "America/St_Johns": ("St. John's", 47.56, -52.71),
    "America/Winnipeg": ("Winnipeg", 49.90, -97.14),
    "America/Edmonton": ("Edmonton", 53.55, -113.49),
    "America/Vancouver": ("Vancouver", 49.28, -123.12),
    "America/Mexico_City": ("Mexico City", 19.43, -99.13),
    "America/Monterrey": ("Monterrey", 25.69, -100.32),
    "America/Cancun": ("Cancún", 21.16, -86.85),
    "America/Guatemala": ("Guatemala City", 14.63, -90.51),
    "America/Havana": ("Havana", 23.11, -82.37),
    "America/Jamaica": ("Kingston", 18.02, -76.80),
    "America/Panama": ("Panama City", 8.98, -79.52),
    "America/Bogota": ("Bogotá", 4.71, -74.07),
    "America/Caracas": ("Caracas", 10.48, -66.90),
    "America/Lima": ("Lima", -12.05, -77.04),
    "America/Santiago": ("Santiago", -33.45, -70.67),
    "America/Sao_Paulo": ("São Paulo", -23.55, -46.63),
    "America/Argentina/Buenos_Aires":
        ("Buenos Aires", -34.60, -58.38),
    "Europe/London": ("London", 51.51, -0.13),
    "Europe/Dublin": ("Dublin", 53.35, -6.26),
    "Europe/Lisbon": ("Lisbon", 38.72, -9.14),
    "Europe/Madrid": ("Madrid", 40.42, -3.70),
    "Europe/Paris": ("Paris", 48.86, 2.35),
    "Europe/Brussels": ("Brussels", 50.85, 4.35),
    "Europe/Amsterdam": ("Amsterdam", 52.37, 4.90),
    "Europe/Berlin": ("Berlin", 52.52, 13.40),
    "Europe/Zurich": ("Zurich", 47.38, 8.54),
    "Europe/Rome": ("Rome", 41.90, 12.50),
    "Europe/Vienna": ("Vienna", 48.21, 16.37),
    "Europe/Prague": ("Prague", 50.08, 14.44),
    "Europe/Warsaw": ("Warsaw", 52.23, 21.01),
    "Europe/Stockholm": ("Stockholm", 59.33, 18.07),
    "Europe/Oslo": ("Oslo", 59.91, 10.75),
    "Europe/Copenhagen": ("Copenhagen", 55.68, 12.57),
    "Europe/Helsinki": ("Helsinki", 60.17, 24.94),
    "Europe/Athens": ("Athens", 37.98, 23.73),
    "Europe/Bucharest": ("Bucharest", 44.43, 26.10),
    "Europe/Kiev": ("Kyiv", 50.45, 30.52),
    "Europe/Kyiv": ("Kyiv", 50.45, 30.52),
    "Europe/Istanbul": ("Istanbul", 41.01, 28.98),
    "Europe/Moscow": ("Moscow", 55.76, 37.62),
    "Africa/Cairo": ("Cairo", 30.04, 31.24),
    "Africa/Lagos": ("Lagos", 6.52, 3.38),
    "Africa/Nairobi": ("Nairobi", -1.29, 36.82),
    "Africa/Johannesburg": ("Johannesburg", -26.20, 28.05),
    "Africa/Casablanca": ("Casablanca", 33.57, -7.59),
    "Africa/Addis_Ababa": ("Addis Ababa", 9.03, 38.74),
    "Asia/Jerusalem": ("Jerusalem", 31.77, 35.21),
    "Asia/Beirut": ("Beirut", 33.89, 35.50),
    "Asia/Baghdad": ("Baghdad", 33.31, 44.36),
    "Asia/Riyadh": ("Riyadh", 24.71, 46.68),
    "Asia/Tehran": ("Tehran", 35.69, 51.39),
    "Asia/Dubai": ("Dubai", 25.20, 55.27),
    "Asia/Karachi": ("Karachi", 24.86, 67.01),
    "Asia/Kolkata": ("Delhi", 28.61, 77.21),
    "Asia/Calcutta": ("Delhi", 28.61, 77.21),
    "Asia/Kathmandu": ("Kathmandu", 27.72, 85.32),
    "Asia/Dhaka": ("Dhaka", 23.81, 90.41),
    "Asia/Bangkok": ("Bangkok", 13.76, 100.50),
    "Asia/Jakarta": ("Jakarta", -6.21, 106.85),
    "Asia/Singapore": ("Singapore", 1.35, 103.82),
    "Asia/Manila": ("Manila", 14.60, 120.98),
    "Asia/Shanghai": ("Beijing", 39.90, 116.41),
    "Asia/Hong_Kong": ("Hong Kong", 22.32, 114.17),
    "Asia/Taipei": ("Taipei", 25.03, 121.57),
    "Asia/Seoul": ("Seoul", 37.57, 126.98),
    "Asia/Tokyo": ("Tokyo", 35.68, 139.69),
    "Australia/Perth": ("Perth", -31.95, 115.86),
    "Australia/Adelaide": ("Adelaide", -34.93, 138.60),
    "Australia/Brisbane": ("Brisbane", -27.47, 153.03),
    "Australia/Sydney": ("Sydney", -33.87, 151.21),
    "Australia/Melbourne": ("Melbourne", -37.81, 144.96),
    "Pacific/Auckland": ("Auckland", -36.85, 174.76),
    "UTC": ("Greenwich", 51.48, 0.00),
}


def _zone_ok(name: str | None) -> bool:
    if not name:
        return False
    try:
        ZoneInfo(name)
        return True
    except Exception:
        return False


def browser_zone() -> str:
    """Time zone name from the visitor's browser."""
    try:
        z = st.context.timezone
    except Exception:
        z = None
    return z if _zone_ok(z) else DEFAULT_ZONE


def tz_hours(zone: str, when_utc: datetime | None = None
             ) -> float:
    """Hours from UTC for this zone (DST included)."""
    if when_utc is None:
        when_utc = datetime.now(timezone.utc)
    elif when_utc.tzinfo is None:
        when_utc = when_utc.replace(tzinfo=timezone.utc)
    off = when_utc.astimezone(ZoneInfo(zone)).utcoffset()
    return off.total_seconds() / 3600.0


@st.cache_data(ttl=86400, show_spinner=False)
def search_places(text: str) -> list[dict]:
    """Look up a town by name (Open-Meteo, free)."""
    q = urllib.parse.urlencode(
        {"name": text, "count": 8, "language": "en",
         "format": "json"})
    url = ("https://geocoding-api.open-meteo.com/v1/search?"
           + q)
    try:
        with urllib.request.urlopen(url, timeout=8) as r:
            data = json.loads(r.read().decode("utf-8"))
    except Exception:
        return []
    out = []
    for p in data.get("results", []) or []:
        bits = [p.get("name"), p.get("admin1"),
                p.get("country")]
        label = ", ".join(b for b in bits if b)
        zone = p.get("timezone")
        if not _zone_ok(zone):
            continue
        out.append({"label": label,
                    "lat": float(p["latitude"]),
                    "lon": float(p["longitude"]),
                    "zone": zone})
    return out


def _zone_place(zone: str) -> dict:
    """A starting spot for a time zone."""
    if zone in ZONES:
        name, lat, lon = ZONES[zone]
        return {"label": name, "lat": lat, "lon": lon,
                "zone": zone, "rough": True}
    city = zone.split("/")[-1].replace("_", " ")
    hits = search_places(city)
    if hits:
        h = dict(hits[0])
        h["zone"] = zone
        h["rough"] = True
        return h
    # last resort: middle of the zone, mid-north
    lon = tz_hours(zone) * 15.0
    return {"label": zone, "lat": 30.0, "lon": lon,
            "zone": zone, "rough": True}


OFF_PLACE = {"label": "Greenwich, England (location off)",
             "lat": 51.48, "lon": 0.0, "zone": "UTC"}


def _reset():
    """Button callback: back to automatic."""
    st.session_state.pop("chosen", None)
    st.session_state.town = ""


def pick_place() -> dict:
    """Location box. Returns label, lat, lon, zone."""
    with st.expander("📍  LOCATION", expanded=False):
        on = st.toggle("Use my location", value=True,
                       key="loc_on")
        if not on:
            st.caption("Location is off. Times show for "
                       "Greenwich, England (UTC). Nothing "
                       "about where you are is used.")
            place = OFF_PLACE
        else:
            st.caption("Found from your phone or computer's "
                       "time zone. For exact sunrise, sunset "
                       "and moonrise, type your town.")
            place = _zone_place(browser_zone())
            text = st.text_input(
                "Your town or city (optional)",
                placeholder="e.g. Naples", key="town")
            if text.strip():
                name = text.split(",")[0].strip()
                hits = search_places(name)
                if hits:
                    labels = [h["label"] for h in hits]
                    pick = st.selectbox("Pick your place",
                                        labels,
                                        key="town_pick")
                    st.session_state.chosen = \
                        hits[labels.index(pick)]
                else:
                    st.session_state.pop("chosen", None)
                    st.warning("Couldn't find that place. "
                               "Using your time zone's city.")
            else:
                st.session_state.pop("chosen", None)
            place = st.session_state.get("chosen", place)
            st.button("Reset to automatic", on_click=_reset)
        st.markdown(f"**Using:** {place['label']}")
    return place
