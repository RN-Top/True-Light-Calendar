"""True Light Calendar - OLD FEASTS.

Today's holidays next to the older (pagan / pre-Christian)
festivals they are tied to: the old date, what it was for,
and where that date lands in True Light this year.

Each link has a "how sure" note. Some links are well
recorded. Others are popular ideas that historians argue
about, and the app says so.
"""

from __future__ import annotations

from datetime import date, timedelta
from html import escape

from engine import season_utc
from visuals import (BASE_CSS, CYAN, GREY, LIME, MAGENTA,
                     ORANGE, PANEL, VIOLET, WHITE, YELLOW)

SOLID = "WELL RECORDED"
LIKELY = "LIKELY / PARTLY"
DEBATED = "DEBATED"

SURE_COLOR = {SOLID: LIME, LIKELY: YELLOW, DEBATED: ORANGE}


def easter(year: int) -> date:
    """Western Easter (Gregorian computus)."""
    a = year % 19
    b, c = divmod(year, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = (h + l - 7 * m + 114) % 31 + 1
    return date(year, month, day)


def _season(year: int, which: str, tz: float) -> date:
    t = season_utc(year, which) + timedelta(hours=tz)
    return t.date()


# Each feast:
#   name  - today's holiday
#   when  - function(year, tz) -> date this year
#   old   - the older festival(s)
#   odate - when the old one was kept
#   what  - what it was for
#   sure  - how solid the link is
#   note  - the honest detail
FEASTS = [
    {
        "name": "New Year's Day",
        "when": lambda y, tz: date(y, 1, 1),
        "old": "Kalends of January · Janus (Rome)",
        "odate": "January 1",
        "what": "Janus, the two-faced god of doors and "
                "beginnings, looking back and forward. From "
                "153 BC Rome's new consuls took office on "
                "Jan 1; Julius Caesar's calendar (46 BC) "
                "kept it as the start of the year.",
        "sure": SOLID,
        "note": "Much of Europe started the year in spring "
                "(Mar 25 or Easter) for centuries. France "
                "fixed Jan 1 in 1564, England in 1752.",
    },
    {
        "name": "Candlemas / Groundhog Day",
        "when": lambda y, tz: date(y, 2, 2),
        "old": "Imbolc (Gaelic Ireland & Scotland)",
        "odate": "February 1",
        "what": "First stirring of spring, lambing and "
                "milk, tied to the goddess Brigid (later "
                "St Brigid). Weather was watched for signs "
                "of how long winter would last.",
        "sure": LIKELY,
        "note": "Candlemas (Feb 2) is the Christian feast of "
                "the Presentation, 40 days after Christmas. "
                "The weather-telling custom came to "
                "America as Groundhog Day.",
    },
    {
        "name": "Valentine's Day",
        "when": lambda y, tz: date(y, 2, 14),
        "old": "Lupercalia (Rome)",
        "odate": "February 13–15",
        "what": "Cleansing and fertility rite at the cave "
                "where the wolf nursed Romulus and Remus. "
                "Young men ran through the city striking "
                "people with goat-skin strips.",
        "sure": DEBATED,
        "note": "Pope Gelasius ended Lupercalia around 494 "
                "AD. Valentine's link to romance first "
                "shows up with Chaucer in the 1300s, so "
                "many historians doubt a direct line.",
    },
    {
        "name": "Spring Equinox",
        "when": lambda y, tz: _season(y, "march", tz),
        "old": "Equinox feasts · Nowruz (Persia)",
        "odate": "The equinox, about March 20",
        "what": "Day and night equal; the light wins from "
                "here. Nowruz, the Persian New Year, has "
                "been kept on this day for thousands of "
                "years.",
        "sure": SOLID,
        "note": "The name 'Ostara' for this day is modern "
                "(1970s Wicca), borrowed from Eostre.",
    },
    {
        "name": "April Fools' Day",
        "when": lambda y, tz: date(y, 4, 1),
        "old": "Hilaria (Rome) · old spring New Year",
        "odate": "March 25 · late March to April 1",
        "what": "Hilaria was a day of joy and disguises for "
                "the goddess Cybele. In France the year "
                "once began around Easter / April 1; "
                "after 1564 those who kept the old date "
                "were mocked.",
        "sure": DEBATED,
        "note": "No one has proven where April Fools came "
                "from. Both ideas are popular theories.",
    },
    {
        "name": "Easter",
        "when": lambda y, tz: easter(y),
        "old": "Passover · Eostre (Anglo-Saxon)",
        "odate": "Nisan 14 (Passover) · Eosturmonath "
                 "(about April)",
        "what": "Passover remembers the Exodus on the full "
                "moon of the spring month. The monk Bede "
                "(725 AD) wrote that the English named "
                "April after a goddess Eostre, whose feasts "
                "were kept then.",
        "sure": LIKELY,
        "note": "The date rule comes from Passover and the "
                "moon: the Sunday after the first full moon "
                "of spring. The English name comes from "
                "Eostre. Eggs and hares are later folk "
                "custom.",
    },
    {
        "name": "May Day",
        "when": lambda y, tz: date(y, 5, 1),
        "old": "Beltane (Gaelic) · Floralia (Rome) · "
               "Walpurgis Night",
        "odate": "May 1 · April 28–May 3 · April 30",
        "what": "Start of summer. Beltane fires were lit "
                "and cattle driven between them for "
                "protection. Floralia honored Flora, "
                "goddess of flowers.",
        "sure": SOLID,
        "note": "Maypoles and May queens carry the old "
                "custom straight on.",
    },
    {
        "name": "Midsummer / St John's Day",
        "when": lambda y, tz: date(y, 6, 24),
        "old": "Summer solstice fires · Litha",
        "odate": "The solstice, about June 21",
        "what": "Longest day, height of the sun. Bonfires "
                "on hills, herbs gathered for healing.",
        "sure": LIKELY,
        "note": "Bede names June–July 'Litha'. The Church "
                "set John the Baptist's birth on June 24, "
                "six months before Christmas.",
    },
    {
        "name": "Lammas (Loaf Mass)",
        "when": lambda y, tz: date(y, 8, 1),
        "old": "Lughnasadh (Gaelic)",
        "odate": "August 1",
        "what": "First grain harvest, games and fairs for "
                "the god Lugh. Bread from the first wheat "
                "was blessed.",
        "sure": SOLID,
        "note": "Lughnasadh is still the Irish word for "
                "August.",
    },
    {
        "name": "Fall Equinox",
        "when": lambda y, tz: _season(y, "september", tz),
        "old": "Harvest Home",
        "odate": "The equinox, about September 22",
        "what": "Day and night equal again; the dark wins "
                "from here. End of the main harvest.",
        "sure": LIKELY,
        "note": "The name 'Mabon' for this day is modern "
                "(1970s).",
    },
    {
        "name": "Halloween · Celtic Samhain",
        "when": lambda y, tz: date(y, 10, 31),
        "old": "Samhain (Gaelic)",
        "odate": "Sunset October 31 – November 1",
        "what": "End of harvest and start of the dark half "
                "of the year. The wall to the otherworld "
                "was thin; the dead were honored and "
                "fires relit.",
        "sure": LIKELY,
        "note": "Pope Gregory III (700s) moved All Saints "
                "to Nov 1. Masks and guising come from "
                "Samhain; scholars argue over how much.",
    },
    {
        "name": "Winter Solstice",
        "when": lambda y, tz: _season(y, "december", tz),
        "old": "Yule (Germanic) · Saturnalia (Rome)",
        "odate": "The solstice, about December 21 · "
                 "Saturnalia from December 17",
        "what": "Longest night; the sun is 'reborn'. "
                "Saturnalia was a week of feasting, gifts "
                "and roles turned upside down for the god "
                "Saturn.",
        "sure": SOLID,
        "note": "Yule logs, evergreens and gift-giving are "
                "tied to these midwinter feasts.",
    },
    {
        "name": "Christmas",
        "when": lambda y, tz: date(y, 12, 25),
        "old": "Birthday of the Unconquered Sun (Rome)",
        "odate": "December 25",
        "what": "Sol Invictus, the sun god, honored as the "
                "days start to grow again. Listed on Dec "
                "25 in a Roman calendar from 354 AD, the "
                "same list that first shows Christmas.",
        "sure": DEBATED,
        "note": "Some early Christians got Dec 25 by "
                "counting 9 months from March 25. "
                "Historians still argue which came first.",
    },
]

WHEEL_NOTE = (
    "The 'Wheel of the Year' (eight festivals) was put "
    "together in the 1950s–70s by modern pagans. The "
    "single festivals in it are much older.")


def feasts_for(year: int, tz: float, year_for):
    """Each feast with its date this year and in True Light."""
    out = []
    for f in FEASTS:
        d = f["when"](year, tz)
        tl = None
        try:
            dy = year_for(d).by_date.get(d)
            if dy is not None:
                tl = (dy.month, dy.day)
        except Exception:
            tl = None
        out.append((d, f, tl))
    out.sort(key=lambda x: x[0])
    return out


def feasts_html(year: int, tz: float, year_for) -> str:
    cards = []
    for d, f, tl in feasts_for(year, tz, year_for):
        sc = SURE_COLOR[f["sure"]]
        tl_txt = (f"MONTH {tl[0]} · DAY {tl[1]}"
                  if tl else "—")
        cards.append(f"""
 <div class="fc" style="border-color:{sc}">
  <div class="fn orb">{escape(f['name'])}</div>
  <div class="fd"><span class="glow-m">
    {d.strftime('%a %b %d, %Y')}</span>
    · <span class="glow-c">TRUE LIGHT {tl_txt}</span></div>
  <div class="fo">⟲ {escape(f['old'])}</div>
  <div class="fx"><b>Kept:</b> {escape(f['odate'])}</div>
  <div class="fx"><b>For:</b> {escape(f['what'])}</div>
  <div class="fx" style="color:{GREY}">{escape(f['note'])}</div>
  <span class="pill orb" style="background:{sc}">
    {f['sure']}</span>
 </div>""")
    return f"""
<style>{BASE_CSS}
.dc.feasts {{ display:grid; gap:14px;
  grid-template-columns: repeat(2, 1fr); }}
@media (max-width: 760px) {{
  .dc.feasts {{ grid-template-columns: 1fr; }} }}
.dc .fc {{ background:{PANEL}; border:3px solid;
  border-radius:18px; padding:16px 18px; }}
.dc .fn {{ font-size:clamp(22px,5vw,30px);
  font-weight:900; color:{WHITE}; }}
.dc .fd {{ font-size:19px; margin:6px 0; font-weight:700; }}
.dc .fo {{ font-size:22px; color:{VIOLET}; font-weight:700;
  margin:8px 0 4px; }}
.dc .fx {{ font-size:19px; margin-top:6px; color:{WHITE}; }}
.dc .fx b {{ color:{CYAN}; }}
.dc .pill {{ display:inline-block; margin-top:10px;
  padding:3px 12px; border-radius:999px; font-size:15px;
  font-weight:700; color:#05060f; }}
.dc .wn {{ color:{YELLOW}; font-size:19px; margin:6px 0 12px; }}
.dc .key span {{ margin-right:14px; font-weight:700; }}
</style>
<div class="dc">
 <div class="wn">{escape(WHEEL_NOTE)}</div>
 <div class="key" style="font-size:17px;margin-bottom:12px">
  <span style="color:{LIME}">● {SOLID}</span>
  <span style="color:{YELLOW}">● {LIKELY}</span>
  <span style="color:{ORANGE}">● {DEBATED}</span>
 </div>
</div>
<div class="dc feasts">{''.join(cards)}</div>
<div class="dc" style="color:{MAGENTA};font-size:18px;
  margin-top:12px">Pink = today's calendar · Cyan = True
  Light</div>"""
