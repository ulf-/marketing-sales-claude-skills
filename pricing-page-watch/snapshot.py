#!/usr/bin/env python3
"""Save a pricing page as plain text, fetch its Wayback Machine copy, or diff two copies.

Standard library only. Nothing to install.

  python3 snapshot.py live    <url> <out.txt>
  python3 snapshot.py wayback <url> <days_back> <out_folder>
  python3 snapshot.py diff    <old.txt> <new.txt>

Each saved copy starts with a short header (source, date, how many lines carry a price),
then one line of page text per line, in page order. Scripts, styles and hidden templates
are dropped, so a page that only loads its prices by script will show "price lines: 0".
"""
import datetime as dt
import difflib
import gzip
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib
from html.parser import HTMLParser

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
SKIP = {"script", "style", "noscript", "svg", "template", "head", "iframe"}
BLOCK = {"p", "div", "li", "ul", "ol", "tr", "td", "th", "table", "section", "article",
         "header", "footer", "nav", "main", "aside", "h1", "h2", "h3", "h4", "h5", "h6",
         "br", "button", "label", "dt", "dd", "summary", "details", "figcaption", "option",
         "span_block"}
PRICE_RE = re.compile(r"([$€£¥₹]\s?\d)|(\d\s?(USD|EUR|GBP|CAD|AUD)\b)|\bfree\b", re.I)
MONEY_RE = re.compile(r"[$€£¥₹]\s?\d|\d\s?(USD|EUR|GBP|CAD|AUD)\b", re.I)


class TextOut(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.buf = []

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        elif tag in BLOCK:
            self.buf.append("\n")

    def handle_startendtag(self, tag, attrs):
        if tag in BLOCK:
            self.buf.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag in BLOCK:
            self.buf.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.buf.append(data)


def html_to_lines(html):
    p = TextOut()
    p.feed(html)
    text = "".join(p.buf)
    lines = []
    for raw in text.split("\n"):
        line = re.sub(r"\s+", " ", raw).strip()
        if line:
            lines.append(line)
    return lines


def fetch(url, timeout=40):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate",
    })
    # The Wayback Machine sometimes answers "429 Too Many Requests" or 503 when hit
    # several times in a row. Two short retries (5 s, then 15 s) clear it.
    for wait in (5, 15, None):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
                enc = (r.headers.get("Content-Encoding") or "").lower()
                final_url = r.geturl()
            break
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and wait:
                time.sleep(wait)
                continue
            raise
    if enc == "gzip":
        data = gzip.decompress(data)
    elif enc == "deflate":
        data = zlib.decompress(data)
    return data.decode("utf-8", errors="replace"), final_url


def write_copy(path, header, lines):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    money = sum(1 for l in lines if MONEY_RE.search(l))
    with open(path, "w", encoding="utf-8") as f:
        for k, v in header.items():
            f.write(f"# {k}: {v}\n")
        f.write(f"# price lines: {money}\n")
        f.write(f"# text lines: {len(lines)}\n\n")
        f.write("\n".join(lines) + "\n")
    return money


def cmd_live(url, out):
    try:
        html, final_url = fetch(url)
    except urllib.error.HTTPError as e:
        print(f"FETCH FAILED: {url} returned HTTP {e.code}")
        return 2
    except Exception as e:  # network, timeout, TLS
        print(f"FETCH FAILED: {url} ({type(e).__name__}: {e})")
        return 2
    lines = html_to_lines(html)
    money = write_copy(out, {
        "source": url,
        "final url": final_url,
        "saved": dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "kind": "live page",
    }, lines)
    moved = ""
    if urllib.parse.urlparse(final_url).netloc.removeprefix("www.") != \
            urllib.parse.urlparse(url).netloc.removeprefix("www."):
        moved = f" | REDIRECTED TO ANOTHER SITE: {final_url}"
    print(f"SAVED {out} | text lines: {len(lines)} | price lines: {money}{moved}")
    return 0


def cmd_wayback(url, days_back, out_folder):
    target = (dt.date.today() - dt.timedelta(days=int(days_back))).strftime("%Y%m%d")
    bare = re.sub(r"^https?://", "", url)
    api = ("https://archive.org/wayback/available?url="
           + urllib.parse.quote(bare, safe="/") + "&timestamp=" + target)
    try:
        body, _ = fetch(api)
        reply = json.loads(body)
        snap = reply.get("archived_snapshots", {}).get("closest")
    except Exception as e:
        print(f"WAYBACK LOOKUP FAILED: {url} ({type(e).__name__}: {e})")
        return 2
    if not snap or not snap.get("available"):
        why = reply.get("error", {}).get("message") if isinstance(reply.get("error"), dict) else None
        extra = f"; the lookup said: {why}" if why else ""
        print(f"NO WAYBACK COPY: {url} (asked for the copy closest to {target}{extra})")
        return 3
    ts = snap["timestamp"]
    raw = re.sub(r"/web/(\d+)/", r"/web/\1id_/", snap["url"]).replace("http://", "https://", 1)
    try:
        html, _ = fetch(raw, timeout=60)
    except Exception as e:
        print(f"WAYBACK FETCH FAILED: {raw} ({type(e).__name__}: {e})")
        return 2
    lines = html_to_lines(html)
    day = f"{ts[0:4]}-{ts[4:6]}-{ts[6:8]}"
    out = os.path.join(out_folder, f"{day}-wayback.txt")
    money = write_copy(out, {
        "source": url,
        "wayback snapshot": snap["url"],
        "snapshot date": day,
        "asked for": f"{target[0:4]}-{target[4:6]}-{target[6:8]}",
        "saved": dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "kind": "Wayback Machine copy",
    }, lines)
    gap = abs((dt.date(int(ts[0:4]), int(ts[4:6]), int(ts[6:8]))
               - dt.date(int(target[0:4]), int(target[4:6]), int(target[6:8]))).days)
    print(f"SAVED {out} | snapshot {day} ({gap} days from the date asked for) "
          f"| text lines: {len(lines)} | price lines: {money}")
    return 0


def read_body(path):
    with open(path, encoding="utf-8") as f:
        return [l.rstrip("\n") for l in f if not l.startswith("# ") and l.strip()]


def cmd_diff(old, new):
    a, b = read_body(old), read_body(new)
    diff = list(difflib.unified_diff(a, b, fromfile=old, tofile=new, n=2, lineterm=""))
    if not diff:
        print("NO TEXT CHANGES")
        return 0
    print("\n".join(diff))
    return 0


def main(argv):
    if len(argv) >= 3 and argv[0] == "live":
        return cmd_live(argv[1], argv[2])
    if len(argv) >= 4 and argv[0] == "wayback":
        return cmd_wayback(argv[1], argv[2], argv[3])
    if len(argv) >= 3 and argv[0] == "diff":
        return cmd_diff(argv[1], argv[2])
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
