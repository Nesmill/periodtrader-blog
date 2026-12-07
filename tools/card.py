#!/usr/bin/env python3
"""Deterministic branded cards for a blog post (no generated imagery, no fake charts).

  posts/<slug>/card-es.png, card.png  1080x1350  feed cards, Spanish (first slide) and English (X/Threads/IG)
  posts/<slug>/og.png    1200x630   link preview (og:image / twitter:image)

Usage: python tools/card.py <slug>   (publish runs this automatically)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = Path(__file__).resolve().parent / "fonts"
LOGO = Path(__file__).resolve().parent / "logo.png"

INK = (5, 8, 7)
PANEL = (10, 16, 14)
LINE = (24, 35, 31)
FG = (230, 236, 233)
MUTED = (125, 138, 133)
GOOD = (61, 220, 151)
CAT = {
    "news": ((126, 164, 204), "MARKET NEWS"),
    "education": ((61, 220, 151), "STRATEGY RESEARCH"),
    "product": ((216, 173, 96), "PRODUCT UPDATE"),
    "tutorial": ((121, 239, 189), "TUTORIAL"),
}


def font(weight: int, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / f"Inter-{weight}.ttf"), size)


def wrap(draw: ImageDraw.ImageDraw, text: str, f, width: int) -> list[str]:
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_title(draw, text, width, max_lines, sizes):
    for s in sizes:
        f = font(800, s)
        lines = wrap(draw, text, f, width)
        if len(lines) <= max_lines:
            return f, lines, s
    f = font(800, sizes[-1])
    lines = wrap(draw, text, f, width)[:max_lines]
    lines[-1] = lines[-1].rstrip(".,;:") + "…"
    return f, lines, sizes[-1]


def clip_lines(draw, text, f, width, max_lines):
    """Wrap text into at most max_lines without cutting a sentence mid-way:
    keep the longest run of whole sentences that fits, else end with an ellipsis."""
    lines = wrap(draw, text, f, width)
    if len(lines) <= max_lines:
        return lines
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    for n in range(len(sentences) - 1, 0, -1):
        lines = wrap(draw, " ".join(sentences[:n]), f, width)
        if len(lines) <= max_lines:
            return lines
    lines = wrap(draw, text, f, width)[:max_lines]
    lines[-1] = lines[-1].rstrip(".,;:") + "…"
    while draw.textlength(lines[-1], font=f) > width and " " in lines[-1]:
        lines[-1] = lines[-1].rsplit(" ", 1)[0].rstrip(".,;:") + "…"
    return lines


def background(w: int, h: int, accent) -> Image.Image:
    im = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(im)
    step = 54
    for x in range(0, w, step):
        d.line([(x, 0), (x, h)], fill=(11, 17, 15))
    for y in range(0, h, step):
        d.line([(0, y), (w, y)], fill=(11, 17, 15))
    # soft accent glow, top-right (drawn as concentric translucent circles)
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    cx, cy = int(w * 0.92), int(h * 0.05)
    for r in range(int(w * 0.6), 0, -12):
        a = int(26 * (1 - r / (w * 0.6)) ** 2)
        g.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(*accent, a))
    im.paste(glow, (0, 0), glow)
    return im


def chip(d, xy, label, color, size):
    f = font(800, size)
    x, y = xy
    tw = d.textlength(label, font=f)
    pad_x, pad_y = int(size * 0.9), int(size * 0.55)
    box = [x, y, x + tw + pad_x * 2, y + size + pad_y * 2]
    d.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, outline=color, width=2)
    d.text((x + pad_x, y + pad_y - size * 0.08), label, font=f, fill=color)
    return box


def logo(im, xy, height):
    lg = Image.open(LOGO).convert("RGBA")
    w = int(lg.width * height / lg.height)
    lg = lg.resize((w, height), Image.LANCZOS)
    im.paste(lg, xy, lg)
    return w


MES3 = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
MON3 = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
COPY = {"en": {"inside": "IN THIS ARTICLE", "read": "Read the full article", "tag": "English · Español"},
        "es": {"inside": "EN ESTE ARTÍCULO", "read": "Lee el artículo completo", "tag": "Español · English"}}


def nice_date(iso: str, lang: str) -> str:
    y, m, d = (int(x) for x in iso[:10].split("-"))
    return f"{d} {MES3[m - 1]} {y}" if lang == "es" else f"{MON3[m - 1]} {d}, {y}"


def split_title(title: str) -> tuple[str, str]:
    """'Weekly Recap, Nov 30-Dec 4, 2026: Crypto Warning Sinks Bitcoin' -> (series line, headline)."""
    head, sep, rest = title.partition(": ")
    if sep and 6 <= len(head) <= 48 and len(rest) >= 12:
        return head, rest[0].upper() + rest[1:]
    return "", title


def points(meta: dict, lang: str) -> list[str]:
    """Optional meta.card.points[lang] (2-4 short lines); else the summary's sentences."""
    custom = ((meta.get("card") or {}).get("points") or {}).get(lang)
    if isinstance(custom, list) and custom:
        return [str(x).strip() for x in custom if str(x).strip()][:4]
    out = []
    text = meta["summary"][lang].strip().replace("EE. UU.", "EE.⁠UU⁠")
    for sent in re.split(r"(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÑ¿¡0-9])", text):
        sent = re.sub(r"^(Plus|Además|Also|También)\s*[:,]?\s*", "", sent).strip()
        if sent:
            out.append((sent[0].upper() + sent[1:]).replace("EE.⁠UU⁠", "EE. UU."))
    return out[:3]


def bullet(draw, text, f, width, max_lines):
    lines = wrap(draw, text, f, width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(".,;:") + "…"
        while draw.textlength(lines[-1], font=f) > width and " " in lines[-1]:
            lines[-1] = lines[-1].rsplit(" ", 1)[0].rstrip(".,;:") + "…"
    return lines


def feed_card(meta: dict, out_dir: Path, lang: str, accent, label: str) -> Path:
    """1080x1350 feed card: series line + short headline + 'in this article' points (one card per language)."""
    c = COPY[lang]
    hook = ((meta.get("card") or {}).get("hook") or {}).get(lang)
    series, headline = split_title(meta["title"][lang])
    if hook:
        headline = hook
    W, H, M = 1080, 1350, 84
    im = background(W, H, accent)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 10], fill=accent)
    lw = logo(im, (M, M), 58)
    d.text((M + lw + 18, M + 9), "Period Trader", font=font(800, 34), fill=FG)
    df = font(600, 28)
    date = nice_date(meta["date"], lang)
    d.text((W - M - d.textlength(date, font=df), M + 14), date, font=df, fill=MUTED)
    y = chip(d, (M, 214), label, accent, 24)[3] + 40
    if series:
        sf = font(600, 34)
        for line in wrap(d, series, sf, W - 2 * M)[:1]:
            d.text((M, y), line, font=sf, fill=accent)
        y += 58
    foot_top = H - 190
    pts = points(meta, lang)
    for sizes, max_pts, psize, plines in (([92, 84], 3, 40, 4), ([92, 84, 76], 3, 36, 5), ([84, 76, 68], 3, 34, 5),
                                          ([76, 68, 60], 3, 32, 5), ([68, 60, 56], 3, 30, 5), ([60, 56, 52, 48], 3, 30, 4)):
        tf, tl, ts = fit_title(d, headline, W - 2 * M, 5 if sizes[-1] <= 60 else 4, sizes)
        pf = font(400, psize)
        rows = [bullet(d, p, pf, W - 2 * M - 40 - 34 - 40, plines) for p in pts[:max_pts]]
        lh = int(psize * 1.36)
        panel_h = 40 + 24 + 30 + sum(len(r) * lh + 22 for r in rows) + 18
        title_h = len(tl) * int(ts * 1.1)
        spare = foot_top - 34 - (y + title_h + 44 + panel_h)
        if spare >= 0 and not tl[-1].endswith("…") and not any(r[-1].endswith("…") for r in rows):
            break
    spare = max(0, spare)
    y += min(spare, 240) // 3
    for line in tl:
        d.text((M, y), line, font=tf, fill=FG)
        y += int(ts * 1.1)
    y += 44 + min(spare, 240) // 3
    d.rounded_rectangle([M, y, W - M, y + panel_h], radius=22, fill=PANEL, outline=LINE, width=2)
    py = y + 40
    d.text((M + 40, py), c["inside"], font=font(800, 24), fill=MUTED)
    py += 24 + 30
    for r in rows:
        d.rounded_rectangle([M + 40, py + int(lh * 0.32), M + 40 + 14, py + int(lh * 0.32) + 14], radius=4, fill=accent)
        for line in r:
            d.text((M + 40 + 34, py), line, font=pf, fill=FG)
            py += lh
        py += 22
    d.line([(M, foot_top), (W - M, foot_top)], fill=LINE, width=2)
    d.text((M, H - 150), c["read"], font=font(600, 32), fill=FG)
    d.text((M, H - 104), "www.PeriodTrader.com/blog", font=font(800, 36), fill=GOOD)
    tf2 = font(600, 26)
    d.text((W - M - d.textlength(c["tag"], font=tf2), H - 100), c["tag"], font=tf2, fill=MUTED)
    p = out_dir / ("card.png" if lang == "en" else "card-es.png")
    im.save(p, optimize=True)
    return p


def render(meta: dict, out_dir: Path) -> list[Path]:
    accent, label = CAT[meta["category"]]
    out = []
    # ---- 1080x1350 feed cards (card-es.png Spanish = first slide, card.png English = second)
    for lang in ("es", "en"):
        out.append(feed_card(meta, out_dir, lang, accent, LABEL_ES[meta["category"]] if lang == "es" else label))

    # ---- 1200x630 link previews (og.png English, og-es.png Spanish)
    for lang in ("en", "es"):
        out.append(_og(meta, out_dir, lang, accent, LABEL_ES[meta["category"]] if lang == "es" else label))
    return out


LABEL_ES = {"news": "NOTICIAS DEL MERCADO", "education": "INVESTIGACIÓN DE ESTRATEGIAS",
            "product": "NOVEDADES", "tutorial": "TUTORIAL"}


def _og(meta: dict, out_dir: Path, lang: str, accent, label: str) -> Path:
    title = meta["title"][lang]
    W, H, M = 1200, 630, 64
    im = background(W, H, accent)
    d = ImageDraw.Draw(im)
    lw = logo(im, (M, M), 44)
    d.text((M + lw + 14, M + 6), "Period Trader", font=font(800, 28), fill=FG)
    cw = d.textlength(label, font=font(800, 18)) + 2 * int(18 * 0.9)
    chip(d, (int(W - M - cw), M + 2), label, accent, 18)
    tf, tl, ts = fit_title(d, title, W - 2 * M, 3, [66, 60, 54, 48])
    block = len(tl) * int(ts * 1.12)
    y = max(150, (H - block) // 2 + 10)
    for line in tl:
        d.text((M, y), line, font=tf, fill=FG)
        y += int(ts * 1.12)
    d.text((M, H - M - 30), "periodtrader.com/blog", font=font(800, 26), fill=GOOD)
    p = out_dir / ("og.png" if lang == "en" else "og-es.png")
    im.save(p, optimize=True)
    return p


def main() -> int:
    slug = sys.argv[1]
    d = ROOT / "posts" / slug
    meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
    for p in render(meta, d):
        print(p)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
