"""True Light Calendar - printable / saveable months.

Draws one True Light month as a real wall-calendar
picture with Pillow:
  - "phone": tall, dark neon PNG for saving on a phone
  - "print": wide, white page for printing (PDF)
A whole year can be saved as one PDF, a page a month.
"""

from __future__ import annotations

import io
from datetime import timedelta

from PIL import Image, ImageDraw, ImageFont

from engine import SYNODIC
from sabbath import sabbath_label

MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul",
       "Aug", "Sep", "Oct", "Nov", "Dec"]
WD = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]

THEMES = {
    "phone": {"size": (1170, 2532), "bg": "#05060f",
              "panel": "#0d1024", "line": "#2a2f5a",
              "text": "#ffffff", "dim": "#8a90b8",
              "main": "#00f0ff", "today": "#ff2bd6",
              "spring": "#b6ff00", "fall": "#ff8a00",
              "mark": "#ffe600", "moon": "#fff6c8",
              "moon_dark": "#1a1d38",
              "sab": "#a78bff", "sab_bg": "#171338"},
    "print": {"size": (1650, 1275), "bg": "#ffffff",
              "panel": "#ffffff", "line": "#9aa0b8",
              "text": "#05060f", "dim": "#5a6080",
              "main": "#006b80", "today": "#a0157f",
              "spring": "#3d7a00", "fall": "#b35c00",
              "mark": "#7a5a00", "moon": "#f2e6a0",
              "moon_dark": "#3a3f5e",
              "sab": "#5b3fb0", "sab_bg": "#efe9ff"},
}


def _font(size: int):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def _text(dr, xy, s, size, fill, bold=False,
          anchor="la"):
    dr.text(xy, s, font=_font(size), fill=fill,
            anchor=anchor, stroke_width=1 if bold else 0,
            stroke_fill=fill)


def _wrap(s: str, size: int, width: float,
          max_lines: int) -> list[str]:
    f = _font(size)
    words, lines, cur = s.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if f.getlength(test) <= width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(".") + "…"
    return lines


def _moon(dr, cx, cy, r, lit, waxing, t):
    """Small moon with the lit part to scale."""
    dr.ellipse([cx - r, cy - r, cx + r, cy + r],
               fill=t["moon_dark"], outline=t["line"])
    if lit < 0.02:
        return
    side = 1 if waxing else -1
    pts = []
    steps = 24
    import math
    for i in range(steps + 1):
        a = math.pi * (i / steps - 0.5)
        pts.append((cx + side * r * math.cos(a),
                    cy + r * math.sin(a)))
    for i in range(steps, -1, -1):
        a = math.pi * (i / steps - 0.5)
        pts.append((cx + side * r * (1 - 2 * lit)
                    * math.cos(a), cy + r * math.sin(a)))
    dr.polygon(pts, fill=t["moon"])


def _marks_by_date(y, extra) -> dict:
    out: dict = {}
    items = [(d, ti) for d, ti, _ in y.events]
    items += list(extra)
    for d, title in items:
        have = out.setdefault(d, [])
        if title.upper() not in [h.upper() for h in have]:
            have.append(title)
    return out


def draw_month(y, month_no: int, style: str = "phone",
               extra=(), today=None,
               sab_mode="quarters") -> Image.Image:
    """Picture of one True Light month."""
    t = THEMES[style]
    W, H = t["size"]
    img = Image.new("RGB", (W, H), t["bg"])
    dr = ImageDraw.Draw(img)
    m = y.months[month_no - 1]
    marks = _marks_by_date(y, extra)
    half_col = t["spring"] if m.half == "SPRING" \
        else t["fall"]
    half_txt = "SPRING - UP" if m.half == "SPRING" \
        else "FALL - DOWN"

    phone = style == "phone"
    pad = 50 if phone else 50
    top = 110 if phone else 40

    # ---- header -------------------------------------
    _text(dr, (W / 2, top), "TRUE LIGHT CALENDAR",
          46 if phone else 34, t["main"], True, "mt")
    _text(dr, (W / 2, top + (70 if phone else 48)),
          f"MONTH {m.number}  ·  {m.old_name.upper()}",
          84 if phone else 58, t["text"], True, "mt")
    s, e = m.start, m.end
    rng = (f"{MON[s.month - 1]} {s.day}, {s.year}  to  "
           f"{MON[e.month - 1]} {e.day}, {e.year}")
    _text(dr, (W / 2, top + (180 if phone else 120)),
          rng, 40 if phone else 30, t["today"], True, "mt")
    _text(dr, (W / 2, top + (240 if phone else 160)),
          f"{half_txt}  ·  {m.length} days  ·  year of "
          f"spring {y.label}",
          34 if phone else 26, half_col, True, "mt")

    # ---- grid ---------------------------------------
    gx0 = pad
    gy0 = top + (330 if phone else 210)
    gw = W - 2 * pad
    foot = 170 if phone else 70
    head_h = 60 if phone else 40
    first_col = (s.weekday() + 1) % 7      # Sunday = 0
    rows = (first_col + m.length + 6) // 7
    cw = gw / 7
    ch = (H - gy0 - head_h - foot) / rows

    for i in range(7):
        x = gx0 + i * cw + cw / 2
        _text(dr, (x, gy0 + 4), f"DAY {i + 1}",
              26 if phone else 20, t["main"], True, "mt")
        _text(dr, (x, gy0 + (34 if phone else 24)), WD[i],
              18 if phone else 14, t["dim"], False, "mt")

    gy = gy0 + head_h
    for r in range(rows + 1):
        yy = gy + r * ch
        dr.line([gx0, yy, gx0 + gw, yy], fill=t["line"],
                width=2)
    for c in range(8):
        xx = gx0 + c * cw
        dr.line([xx, gy, xx, gy + rows * ch],
                fill=t["line"], width=2)

    big = int(min(cw, ch) * (0.30 if phone else 0.34))
    small = max(16, int(big * 0.42))
    tiny = max(14, int(big * (0.40 if phone else 0.30)))
    moon_r = max(9, int(min(cw, ch) * 0.10))
    if phone:
        moon_r = int(cw * 0.24)

    for dn, day in enumerate(m.days):
        k = first_col + dn
        r, c = divmod(k, 7)
        x0 = gx0 + c * cw
        y0 = gy + r * ch
        sab_txt = sabbath_label(day, sab_mode)
        sab = bool(sab_txt)
        if sab:
            dr.rectangle([x0 + 2, y0 + 2, x0 + cw - 2,
                          y0 + ch - 2], fill=t["sab_bg"])
        if today is not None and day.greg == today:
            dr.rectangle([x0 + 3, y0 + 3, x0 + cw - 3,
                          y0 + ch - 3], outline=t["today"],
                         width=6)
        _text(dr, (x0 + 10, y0 + 6), str(day.day), big,
              t["main"], True)
        g = day.greg
        _text(dr, (x0 + cw - 10, y0 + 10),
              f"{MON[g.month - 1]} {g.day}", small,
              t["today"], True, "ra")
        waxing = day.moon_age < SYNODIC / 2
        if phone:
            mcy = y0 + 24 + big + moon_r
            _moon(dr, x0 + cw / 2, mcy, moon_r,
                  day.illum, waxing, t)
            ty = mcy + moon_r + 12
        else:
            _moon(dr, x0 + cw - 10 - moon_r,
                  y0 + 18 + small + moon_r, moon_r,
                  day.illum, waxing, t)
            ty = y0 + 12 + big
        room = ch - (ty - y0) - 6
        n_lines = max(1, int(room // (tiny + 4)))
        lines = []
        n_sab = 0
        if sab:
            sl = _wrap(sab_txt, tiny, cw - 16, 3)
            lines += sl
            n_sab = len(sl)
        for title in marks.get(g, []):
            lines += _wrap(title, tiny, cw - 16, 3)
        for i, ln in enumerate(lines[:n_lines]):
            col = t["sab"] if i < n_sab else t["mark"]
            _text(dr, (x0 + 8, ty), ln, tiny, col, True)
            ty += tiny + 4

    # ---- footer -------------------------------------
    fy = gy + rows * ch + (30 if phone else 16)
    _text(dr, (W / 2, fy),
          "Big number = True Light day   ·   "
          "Small = today's date   ·   Sunday = Day 1   ·   "
          "Violet = Sabbath",
          26 if phone else 20, t["dim"], False, "mt")
    _text(dr, (W / 2, fy + (44 if phone else 28)),
          "A visual of Drew's True Light model, not a "
          "claim it is the true calendar.",
          22 if phone else 16, t["dim"], False, "mt")
    return img


def png_bytes(img: Image.Image) -> bytes:
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return buf.getvalue()


def pdf_bytes(pages: list[Image.Image]) -> bytes:
    buf = io.BytesIO()
    pages[0].save(buf, format="PDF", resolution=150,
                  save_all=True, append_images=pages[1:])
    return buf.getvalue()


def light_marks(y, tz: float) -> list:
    """Short light-day titles for the calendar cells."""
    from lightdays import light_days
    out = []
    for d, title, _, _ in light_days(y, tz):
        short = title.replace(" (true sky)", "")
        short = short.replace(" · CELTIC HALLOWEEN", "")
        out.append((d, short))
    return out


def month_label(m) -> str:
    s, e = m.start, m.end
    return (f"Month {m.number} · {m.old_name}  "
            f"({MON[s.month - 1]} {s.day} – "
            f"{MON[e.month - 1]} {e.day})")


def show_downloads(y, tz: float, today, key: str,
                   sab_mode="quarters"):
    """The SAVE / PRINT tab (needs streamlit)."""
    import streamlit as st

    @st.cache_data(show_spinner="Drawing the calendar...")
    def _png(k, month_no, _y, _tz, _today, _sm):
        img = draw_month(_y, month_no, "phone",
                         light_marks(_y, _tz), _today, _sm)
        return png_bytes(img)

    @st.cache_data(show_spinner="Making the PDF...")
    def _pdf(k, month_no, _y, _tz, _today, _sm):
        ex = light_marks(_y, _tz)
        nums = ([month_no] if month_no else
                [m.number for m in _y.months])
        pages = [draw_month(_y, n, "print", ex, _today,
                            _sm) for n in nums]
        return pdf_bytes(pages)

    labels = [month_label(m) for m in y.months]
    start = 0
    for i, m in enumerate(y.months):
        if m.start <= today <= m.end:
            start = i
    pick = st.selectbox("Which True Light month?", labels,
                        index=start, key="dl_month")
    n = labels.index(pick) + 1
    k = f"{key}|{today}|{sab_mode}"
    png = _png(k, n, y, tz, today, sab_mode)
    name = f"true-light-{y.label}-month-{n}"
    c1, c2 = st.columns(2)
    with c1:
        st.download_button("📱  SAVE FOR PHONE (picture)",
                           png, f"{name}.png", "image/png",
                           use_container_width=True)
    with c2:
        st.download_button("🖨  PRINT THIS MONTH (PDF)",
                           _pdf(k, n, y, tz, today, sab_mode),
                           f"{name}.pdf", "application/pdf",
                           use_container_width=True)
    st.download_button(
        f"🖨  WHOLE TRUE LIGHT YEAR {y.label} "
        f"(PDF, {len(y.months)} pages)",
        _pdf(k, 0, y, tz, today, sab_mode),
        f"true-light-{y.label}-year.pdf",
        "application/pdf", use_container_width=True)
    st.caption("On a phone: tap SAVE FOR PHONE, open the "
               "picture, then save it to Photos. The PDFs "
               "are white pages for printing.")
    st.image(png, caption=pick, width=380)
