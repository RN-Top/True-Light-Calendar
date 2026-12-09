# True Light Calendar

A neon, big-text Streamlit app that visualizes Drew's
True Light calendar model from the Nov 12, 2026 thread
with Drew, and lines it up day by day against today's
(Gregorian) calendar.

This is a visual of his model, not a claim that it is
the true calendar.

Live app: https://true-light-calendar.streamlit.app/

## What it shows

- **Live sky (right now)**: a clock that ticks every
  second, with live countdowns to the next new moon,
  full moon, sunrise, sunset, True Light month, solstice
  or equinox, and Spring New Year.
- **The moon now**: drawn lit to scale, with the phase
  name, % lit, growing or shrinking, moon age, where it
  is in the sky, moonrise, moonset, zodiac sign and
  distance. Refreshes every minute.
- **The sun now**: day, twilight or night, where it is,
  sunrise, sunset, sign, and the next solstice or
  equinox.
- **Venus now**: morning star, evening star, or
  invisible in the sun's glare.
- **True Light now**: today's True Light month, day,
  weekday (Sunday = Day 1) and spring/fall half.
- **This day, both calendars**: pick any date and see
  both calendars side by side.
- **Month by month**: every True Light month (one moon)
  as a Sunday-first grid. Big number = True Light day,
  small number = today's date.
- **Year wheel**: today's months, True Light moons,
  spring/fall halves, a Venus ring, and "you are here."
- **Key days**: Spring New Year, Pass Over, True Spring,
  Fall New Year, Jan 1 (the Fall), April Fools, Black
  Friday, Venus rising and disappearing.
- **Light days**: worked out from the real sky for each
  True Light year:
  - solstices and equinoxes (exact time)
  - the four Celtic cross-quarter days placed by the
    real sun: Imbolc, Beltane, Lughnasadh and Samhain
    (the Celtic Halloween)
  - every full moon with its old name (Wolf, Snow,
    Harvest, Hunter's...), plus blue moons and
    supermoons
  - solar and lunar eclipses
  - St Lucia, the old solstice under the Julian calendar
- **Old feasts**: today's holidays next to the older
  pagan festivals they're tied to: Kalends of January,
  Imbolc, Lupercalia, Nowruz, Hilaria, Passover and
  Eostre, Beltane and Floralia, Midsummer, Lughnasadh,
  Harvest Home, Samhain, Yule and Saturnalia, and Sol
  Invictus. Each card shows:
  - when the old festival was kept
  - what it was for
  - this year's date in both calendars
  - how solid the link is: WELL RECORDED,
    LIKELY / PARTLY, or DEBATED
- **Sabbath**: goes with the real moon by default. A
  Sabbath is the sunset-to-sunset day holding the exact
  moment of each moon quarter: NEW MOON, FIRST QUARTER,
  FULL MOON, LAST QUARTER. Quarters are about 7.4 days
  apart (29.53 / 4), so gaps run 6, 7 or 8 days; they
  are worked out from the sky, not counted. Shown in
  violet on the day card, month grids, printed
  calendars and the live sky (with countdowns).
  Other choices in Settings: counted days 8/15/22/29,
  or Saturday.
- **Save / print**: download any True Light month as a
  wall calendar:
  - 📱 a tall, dark neon picture to save on a phone
  - 🖨 a white PDF page to print
  - 🖨 the whole True Light year as one PDF, a page a
    month
  Each day shows the True Light day, today's date, the
  moon drawn to scale, and key and light days.
- **The thread**: each line from the thread and how the
  app shows it.

## The rules

| From the thread | In the app |
|---|---|
| New year is always spring | Month 1 = first new moon of spring |
| The moon is an allotted, measured amount | Each month = new moon to new moon |
| True spring comes after two 7-day cycles | Month 1 Day 15 = True Spring (Day 14 = Pass Over) |
| Two new years | Month 7 Day 1 = Fall New Year |
| We celebrate the end in January / Jan = the Fall | Jan 1 marked THE FALL / THE END |
| Sunday is the first day | True Light weeks start Sunday |
| Venus rises; overshadowed by the sun, invisible | Venus morning / evening / invisible |
| Black to black, Black Friday | Black Friday marked |
| Jesu was a mocking term. April fools | Apr 1 marked APRIL FOOLS |
| Spring = vowel / up, fall = consonant / down | Months 1–6 spring ↑, 7–13 fall ↓ |

## Settings

- **Location (automatic)**: the time zone is read from
  the visitor's phone or computer, so nobody has to
  type numbers. Summer time switches by itself.
- Type a town for exact sunrise, sunset and moonrise
  (free Open-Meteo place search, no account).
- **Use my location** on/off switch. Off = times show
  for Greenwich, England (UTC) and nothing about where
  you are is used.
- How the Sabbath is found (exact moon quarters,
  counted moon days, or Saturday)
- Month starts on the dark new moon or the first sliver
- Month 1 = first new moon *after* the spring equinox,
  or the one *nearest* it

## Files

| File | What it does |
|---|---|
| `app.py` | The Streamlit page |
| `engine.py` | Date math: moon phases, equinoxes, Venus, True Light rules |
| `visuals.py` | Neon HTML/SVG for the main sections |
| `sky.py` | Live sun and moon positions, rise/set, phase, signs |
| `live.py` | The live sky panel (ticks every second, refreshes every minute) |
| `lightdays.py` | Light days: solstices, Celtic days, full moons, eclipses |
| `holidays.py` | Old feasts: holidays and their older roots |
| `location.py` | Automatic location, town search, on/off switch |
| `moonphases.py` | Exact times of new moon, quarters, full moon |
| `sabbath.py` | Which days are Sabbath, and when it starts and ends |
| `printcal.py` | Printable / saveable month calendars (PNG, PDF) |
| `requirements.txt` | `streamlit>=1.42`, `pillow>=10.1`, `tzdata` |

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Upload every file above to the GitHub repo.
2. Go to share.streamlit.io → **Create app** → pick the
   repo → main file `app.py`.

## Accuracy

- Astronomy uses formulas from Jean Meeus,
  *Astronomical Algorithms* (moon, sun, phases,
  equinoxes) and JPL approximate planetary elements
  (Venus).
- Rise and set times are good to a few minutes.
- Eclipse lines are a quick check from the moon's path.
  Confirm them with NASA's eclipse pages.
- Holiday history marks each link as well recorded,
  likely, or debated, since some (like Christmas and
  Sol Invictus) are still argued over by historians.
- The modern names "Ostara," "Litha," "Mabon," and the
  eight-part "Wheel of the Year" come from 20th-century
  paganism. The festivals behind them are older.
