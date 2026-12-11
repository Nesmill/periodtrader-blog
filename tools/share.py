#!/usr/bin/env python3
"""Share a published blog post to X, Threads, Instagram (Buffer) and Discord #announcements.

  python tools/share.py check <slug>     validate posts/<slug>/social.json only
  python tools/share.py share <slug>     post everywhere not yet recorded in shared.json
  python tools/share.py share <slug> --dry-run

posts/<slug>/social.json (written with the post):
  {"x_es": "...", "threads_es": "...", "ig_es": "...", "ig": "...", "discord": "..."}
Spanish first (Nestor, Dec 7 2026): X and Threads get the Spanish caption, Instagram the Spanish caption followed
by the English one; every post carries two slides, card-es.png first and card.png (English) second. Discord stays
the Spanish announcement. "x" and "threads" (English) are no longer posted and may be omitted.

Rules (Nestor's social rules + blog exception):
  - every caption: "Comment TRADER" CTA, "Not financial advice", and the address
  - the only links allowed: www.PeriodTrader.com and www.PeriodTrader.com/blog/<slug>
  - Claude / AI only as hashtags (#Claude, #AI); Threads max 1 hashtag
  - X <= 280 weighted, Threads <= 500, IG <= 2200, Discord <= 1500
Idempotent: each channel is recorded in posts/<slug>/shared.json the moment it is
accepted, and a recorded channel is never posted again (no duplicate on retry).
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WS = ROOT.parent
SOCIAL = WS / "periodtrader-social"
DISCORD = WS / "periodtrader-discord"
RAW = "https://raw.githubusercontent.com/Nesmill/periodtrader-blog/main"
SITE = "https://periodtrader.com"
ANNOUNCEMENTS = "1557786226671620139"
BRAND_GREEN = 0x3DDC97
LIMITS = {"x": 280, "threads": 500, "ig": 2200, "discord": 1500, "x_es": 280, "threads_es": 500, "ig_es": 1100}
KEYS = ("x_es", "threads_es", "ig_es", "ig", "discord")   # what a post must carry
SPANISH = ("x_es", "threads_es", "ig_es", "discord")
IG_SEP = "\n\n· · ·\n\nEnglish:\n"


def ig_caption(texts: dict) -> str:
    return texts["ig_es"].strip() + IG_SEP + texts["ig"].strip()

URL_RE = re.compile(r"(?i)\b(?:https?://)?(?:www\.)?[a-z0-9-]+\.(?:com|app|site|net|org|io|co|ly|gg|me|ai)\b\S*")


def x_weight(s: str) -> int:
    n = 23 * len(URL_RE.findall(s))
    for ch in URL_RE.sub("", s):
        c = ord(ch)
        n += 1 if (c <= 4351 or 8192 <= c <= 8205 or 8208 <= c <= 8223 or 8242 <= c <= 8247) else 2
    return n


def validate(slug: str, texts: dict) -> list[str]:
    errs = []
    allowed = {"www.periodtrader.com", f"www.periodtrader.com/blog/{slug}", "www.periodtrader.com/blog",
               f"www.periodtrader.com/blog/{slug}?lang=es", "www.periodtrader.com/blog?lang=es"}
    for k in KEYS + tuple(k for k in ("x", "threads") if k in texts):
        s = texts.get(k)
        if not isinstance(s, str) or not s.strip():
            errs.append(f"{k}: missing")
            continue
        bad = [u for u in URL_RE.findall(s) if u.rstrip(".,!?)").lower() not in allowed]
        if bad:
            errs.append(f"{k}: links not allowed {bad}")
        if "www.periodtrader.com" not in s.lower():
            errs.append(f"{k}: missing www.PeriodTrader.com address")
        if k in SPANISH:  # Spanish captions (Discord since Oct 20 2026; X/Threads/IG since Dec 7 2026)
            if not re.search(r"(?i)no es asesor[ií]a financiera", s):
                errs.append(f"{k}: missing 'No es asesoría financiera'")
            if not re.search(r"(?i)comenta\W+TRADER", s):
                errs.append(f"{k}: missing 'Comenta TRADER' call to action")
            if k != "ig_es" and f"periodtrader.com/blog/{slug}?lang=es" not in s.lower():
                errs.append(f"{k}: must link the Spanish page (www.PeriodTrader.com/blog/<slug>?lang=es)")
            if re.search(r"(?i)\bnot financial advice\b|\bcomment\W+TRADER\b", s):
                errs.append(f"{k}: English boilerplate in a Spanish caption")
            for pat in (r"pod[eé]s", r"ten[eé]s", r"sos", r"quer[eé]s", r"mir[aá]"):
                if re.search(pat, s.lower()):
                    errs.append(f"{k}: voseo, use tuteo")
        else:
            if "Not financial advice" not in s:
                errs.append(f"{k}: missing 'Not financial advice'")
            if not re.search(r"(?i)comment\W+TRADER", s):
                errs.append(f"{k}: missing 'Comment TRADER' call to action")
        for w in ("Claude", "AI") + (("IA",) if k in SPANISH and k != "discord" else ()):
            if re.search(rf"(?<![#\w]){w}\b", s):
                errs.append(f"{k}: '{w}' must be a hashtag (#{w})")
        if "<" in s or ">" in s:
            errs.append(f"{k}: angle brackets")
        n = x_weight(s) if k in ("x", "x_es") else len(s)
        if n > LIMITS[k]:
            errs.append(f"{k}: too long {n}/{LIMITS[k]}")
    for k in ("threads", "threads_es"):
        if isinstance(texts.get(k), str):
            tags = re.findall(r"(?<![\w&])#\w+", texts[k])
            if len(tags) > 1:
                errs.append(f"{k}: {len(tags)} hashtags (max 1)")
    for k in ("x", "threads"):
        if isinstance(texts.get(k), str) and f"periodtrader.com/blog/{slug}" not in texts[k].lower():
            errs.append(f"{k}: should link the post (www.PeriodTrader.com/blog/<slug>)")
    if all(isinstance(texts.get(k), str) for k in ("ig_es", "ig")) and len(ig_caption(texts)) > LIMITS["ig"]:
        errs.append(f"ig_es + ig: combined Instagram caption too long {len(ig_caption(texts))}/{LIMITS['ig']}")
    return errs


def load(slug: str):
    d = ROOT / "posts" / slug
    meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
    texts = json.loads((d / "social.json").read_text(encoding="utf-8"))
    shared_p = d / "shared.json"
    shared = json.loads(shared_p.read_text(encoding="utf-8")) if shared_p.exists() else {}
    return d, meta, texts, shared_p, shared


def http_ok(url: str) -> bool:
    import urllib.request
    try:
        req = urllib.request.Request(url, method="GET", headers={"User-Agent": "PeriodTraderBlogBot/1.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status == 200
    except Exception:  # noqa: BLE001
        return False


def save_shared(p: Path, shared: dict) -> None:
    p.write_text(json.dumps(shared, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def buffer_post(m, org, service: str, text: str, image_urls: list, alt: str) -> dict:
    chans = [c for c in m.call("list_channels", {"organizationId": org})
             if not c.get("isDisconnected") and not c.get("isLocked")]
    ch = next((c for c in chans if c["service"] == service), None)
    if not ch:
        raise RuntimeError(f"no connected Buffer channel for {service}")
    args = {"channelId": ch["id"], "schedulingType": "automatic", "text": text, "mode": "shareNow",
            "assets": [{"image": {"url": u, "metadata": {"altText": alt}}} for u in image_urls]}
    if service == "instagram":
        args["metadata"] = {"instagram": {"type": "post", "shouldShareToFeed": True}}
    p = m.call("create_post", args)
    p = p.get("post", p) if isinstance(p, dict) else p
    return {"id": p.get("id"), "status": p.get("status"), "channel": ch["id"]}


def discord_payload(meta: dict, texts: dict, url_es: str, og_es: str) -> dict:
    """Spanish edition: Spanish title/summary, ?lang=es link, Spanish preview card."""
    return {
        "content": texts["discord"],
        "embeds": [{
            "title": meta["title"]["es"][:256],
            "url": url_es,
            "description": meta["summary"]["es"][:1000],
            "color": BRAND_GREEN,
            "image": {"url": og_es},
            "footer": {"text": "Blog de Period Trader · Español"},
        }],
        "allowed_mentions": {"parse": []},
    }


def cmd_check(a) -> int:
    _, _, texts, _, _ = load(a.slug)
    errs = validate(a.slug, texts)
    for k in KEYS:
        s = texts.get(k) or ""
        print(f"{k:10} {(x_weight(s) if k == 'x_es' else len(s)):5d}/{LIMITS[k]}")
    for e in errs:
        print("FAIL ", e)
    print("PASS" if not errs else f"{len(errs)} problem(s)")
    return 0 if not errs else 1


def cmd_share(a) -> int:
    d, meta, texts, shared_p, shared = load(a.slug)
    errs = validate(a.slug, texts)
    if errs:
        for e in errs:
            print("FAIL ", e)
        print("REFUSED: fix social.json")
        return 1
    post_url = f"{SITE}/blog/{a.slug}"
    card = f"{RAW}/posts/{a.slug}/card.png"
    card_es = f"{RAW}/posts/{a.slug}/card-es.png"
    slides = [card_es, card]   # Spanish slide first, swipe to English
    send = {"x": texts["x_es"], "threads": texts["threads_es"], "ig": ig_caption(texts)}
    og = f"{RAW}/posts/{a.slug}/og.png"
    og_es = f"{RAW}/posts/{a.slug}/og-es.png"
    post_url_es = f"{post_url}?lang=es"
    # The link and the image must be live before anything is shared.
    for u in (post_url, post_url_es, card_es, card, og, og_es):
        if not http_ok(u):
            print(f"REFUSED: {u} is not serving 200 yet")
            return 2
    alt = f"Tarjeta del blog de Period Trader: {meta['title']['es']}"
    if a.dry_run:
        print(json.dumps({"post": post_url_es, "slides": slides, "send": send, "discord": texts["discord"],
                          "already": list(shared)}, ensure_ascii=False, indent=2))
        return 0

    sys.path.insert(0, str(SOCIAL))
    import buffer  # noqa: E402

    failures = []
    # A Buffer outage/rate limit must not block the independent Discord announcement:
    # record the Buffer channels as failed and carry on (a rerun retries only missing channels).
    m = org = None
    buffer_err = None
    try:
        m = buffer.MCP()
        org = buffer.org_id(m)
    except Exception as e:  # noqa: BLE001
        buffer_err = str(e)[:300]
        print(f"buffer: FAILED {buffer_err}")
    for key, service in (("x", "twitter"), ("threads", "threads"), ("ig", "instagram")):
        if key in shared and shared[key].get("status") != "error":
            print(f"{key}: already shared ({shared[key].get('id')}), skipping")
            continue
        prev_errors = []
        if key in shared:  # Buffer marked the earlier attempt 'error' (never published): retry it
            prev = shared[key]
            prev_errors = prev.get("previous_errors", []) + [
                {k: prev.get(k) for k in ("id", "at", "error")}]
            print(f"{key}: previous attempt {prev.get('id')} errored, retrying")
        if buffer_err is not None:
            failures.append(f"{key}: buffer unavailable: {buffer_err}")
            print(f"{key}: SKIPPED (buffer unavailable)")
            continue
        try:
            res = buffer_post(m, org, service, send[key], slides, alt)
            shared[key] = {**res, "at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
            if prev_errors:
                shared[key]["previous_errors"] = prev_errors
            save_shared(shared_p, shared)
            print(f"{key}: accepted {res['id']} {res['status']}")
        except Exception as e:  # noqa: BLE001
            failures.append(f"{key}: {e}")
            print(f"{key}: FAILED {e}")

    if "discord" not in shared:
        try:
            sys.path.insert(0, str(DISCORD))
            import dapi  # noqa: E402

            msg = dapi.api("POST", f"/channels/{ANNOUNCEMENTS}/messages",
                           discord_payload(meta, texts, post_url_es, og_es), reason="Blog post announcement")
            shared["discord"] = {"id": msg["id"], "channel": ANNOUNCEMENTS,
                                 "url": f"https://discord.com/channels/{dapi.GUILD}/{ANNOUNCEMENTS}/{msg['id']}",
                                 "at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
            save_shared(shared_p, shared)
            print(f"discord: posted {msg['id']}")
            # Announcement channels: publish so following servers receive it (best effort).
            try:
                dapi.api("POST", f"/channels/{ANNOUNCEMENTS}/messages/{msg['id']}/crosspost", None,
                         reason="Publish blog announcement")
            except Exception:  # noqa: BLE001
                pass
        except Exception as e:  # noqa: BLE001
            failures.append(f"discord: {e}")
            print(f"discord: FAILED {e}")
    else:
        print("discord: already shared, skipping")

    # Read back Buffer posts until they leave 'sending' (or ~3 min).
    deadline = time.time() + 180
    pending = [k for k in ("x", "threads", "ig") if m is not None and k in shared and not shared[k].get("externalLink")]
    while pending and time.time() < deadline:
        time.sleep(20)
        for k in list(pending):
            try:
                p = m.call("get_post", {"postId": shared[k]["id"]})
                p = p.get("post", p) if isinstance(p, dict) else p
                shared[k]["status"] = p.get("status")
                if p.get("externalLink"):
                    shared[k]["externalLink"] = p["externalLink"]
                if p.get("status") in ("sent", "error") or p.get("externalLink"):
                    if p.get("status") == "error":
                        shared[k]["error"] = str(p.get("error") or p)[:300]
                    pending.remove(k)
            except Exception:  # noqa: BLE001
                pass
        save_shared(shared_p, shared)

    # Persist the record in the repo (best effort; a failed push is reported, not fatal).
    try:
        subprocess.run(["git", "-C", str(ROOT), "add", str(shared_p)], check=True, capture_output=True)
        subprocess.run(["git", "-C", str(ROOT), "commit", "-m", f"shared: {a.slug}"], check=True, capture_output=True)
        subprocess.run(["git", "-C", str(ROOT), "push", "origin", "main"], capture_output=True)
    except Exception as e:  # noqa: BLE001
        print(f"note: could not commit shared.json ({e})")

    print(json.dumps({"shared": shared, "failures": failures}, ensure_ascii=False, indent=2))
    errored = [k for k, v in shared.items() if isinstance(v, dict) and v.get("status") == "error"]
    return 0 if not failures and not errored else 3


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check"); p.add_argument("slug")
    p = sub.add_parser("share"); p.add_argument("slug"); p.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    return {"check": cmd_check, "share": cmd_share}[a.cmd](a)


if __name__ == "__main__":
    raise SystemExit(main())
