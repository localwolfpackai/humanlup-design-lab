#!/usr/bin/env python3
"""Check the Design Lab before you push. python3 _tools/check.py

Reads the files git tracks (so private folders like 001 and 022 on your laptop are skipped)
and looks for things that break quietly:
  - every page has a language, a title, a viewport tag and alt text on every image
  - every local link, script, stylesheet and image points at a file that exists
  - every #link on a page points at an id on that page
  - every piece folder has its preview, card and caption, and a row in the README table
  - every lab has its files, a row in the README table and a row in the showcase
  - every showcase row has its screenshot
  - the JSON files parse

Problems print as FAIL and the script exits 1. Things worth a look print as NOTE and do not fail.
Standard library only, nothing to install. Run it from anywhere in the repo."""
import html.parser, json, os, re, subprocess, sys
from urllib.parse import unquote, urlsplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIVATE = {"001-wise-guys", "022-halfway"}
fails, notes = [], []


def tracked():
    try:
        out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        return sorted(set(out.split("\n")) - {""})
    except (OSError, subprocess.CalledProcessError):  # not a git checkout: walk the folder instead
        files = []
        for d, dirs, names in os.walk(ROOT):
            dirs[:] = [x for x in dirs if not x.startswith(".") and x not in PRIVATE and x != "node_modules"]
            files += [os.path.relpath(os.path.join(d, n), ROOT) for n in names]
        return sorted(files)


FILES = tracked()
FILESET = set(FILES)


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = self.title = self.viewport = False
        self.ids, self.refs, self.anchors, self.no_alt = set(), [], [], []
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        if tag == "html" and a.get("lang"):
            self.lang = True
        if tag == "title":
            self._in_title = True
        if tag == "meta" and a.get("name") == "viewport":
            self.viewport = True
        if tag == "img" and "alt" not in a:
            self.no_alt.append(a.get("src", "?"))
        for key in ("href", "src", "poster"):
            v = a.get(key)
            if not v or (tag == "link" and a.get("rel") in ("preconnect", "dns-prefetch", "canonical", "author", "me")):
                continue
            if v.startswith("#"):
                self.anchors.append(v[1:])
            else:
                self.refs.append(v)

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title and data.strip():
            self.title = True


def resolve(page, ref):
    """Local file a link points at, or None when it is not a local file (web, mail, data, template)."""
    u = urlsplit(ref)
    if u.scheme or ref.startswith("//") or "${" in ref or "{{" in ref:
        return None
    p = unquote(u.path)
    if not p:
        return None
    base = "" if p.startswith("/") else os.path.dirname(page)
    p = os.path.normpath(os.path.join(base, p.lstrip("/")))
    if p in FILESET:
        return p
    if os.path.join(p, "index.html") in FILESET or p in (".", ""):
        return p
    return False


# Pages: each piece, each lab, each recipe, the showcase.
pages = [f for f in FILES if f.endswith(".html") and (re.match(r"\d{3}-[^/]+/[^/]+\.html$", f) or re.match(r"(labs|recipes)/[^/]+/[^/]+\.html$", f) or f == "showcase/index.html")]
pages = [p for p in pages if p.split("/")[0] not in PRIVATE and ".v1." not in p]

for page in pages:
    p = Page()
    with open(os.path.join(ROOT, page), encoding="utf-8") as fh:
        p.feed(fh.read())
    if not p.lang:
        fails.append(f"{page}: <html> has no lang")
    if not p.title:
        fails.append(f"{page}: no <title>")
    if not p.viewport:
        fails.append(f"{page}: no viewport meta, so phones will zoom out")
    for src in p.no_alt:
        fails.append(f"{page}: <img src={src}> has no alt text")
    for ref in p.refs:
        if resolve(page, ref) is False:
            fails.append(f"{page}: links to {ref}, which is not in the repo")
    missing = sorted({a for a in p.anchors if a and a not in p.ids})
    if missing:  # ids made by script do not show up here, so this is a note
        notes.append(f"{page}: #{', #'.join(missing)} not found in the HTML (fine if the page's script adds them)")

# favicon.ico at the root covers every page without a link tag, so it has to stay.
for need in ("favicon.ico", "favicon.svg", "apple-touch-icon.png", "vercel.json"):
    if need not in FILESET:
        fails.append(f"{need} is missing from the root")

# Piece folders: their files and their README row.
pieces = sorted({f.split("/")[0] for f in FILES if re.match(r"\d{3}-", f)} - PRIVATE)
for d in pieces:
    for need in ("index.html", "preview.jpg", "card.jpg", "POST.md"):
        if f"{d}/{need}" not in FILESET:
            (fails if need == "index.html" else notes).append(f"{d}/: no {need}")

readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
rows = set(re.findall(r"^\|\s*(\d{2})\s*\|", readme, re.M))
labs = sorted({f.split("/")[1] for f in FILES if f.startswith("labs/")})
nums = {d[1:3] for d in pieces} | {lab.split("-")[0] for lab in labs}
for n in sorted(nums - rows):
    fails.append(f"README.md: number {n} has a folder but no row in the table")
for n in sorted(rows - nums):
    fails.append(f"README.md: row {n} has no folder")
for lab in labs:
    for need in ("index.html", "preview.jpg", "card.jpg", "SKILL.md", "PROMPT.md"):
        if f"labs/{lab}/{need}" not in FILESET:
            (fails if need == "index.html" else notes).append(f"labs/{lab}/: no {need}")

# Showcase rows and their screenshots.
build = open(os.path.join(ROOT, "showcase", "build.py"), encoding="utf-8").read()
shown = re.findall(r'^\s*\("(\d{3}-[^"]+|labs/[^"]+)"', build, re.M)
folders = pieces + [f"labs/{lab}" for lab in labs]
for d in folders:
    if d not in shown:
        fails.append(f"showcase/build.py: {d} has a folder but no row in PIECES, so the showcase leaves it out")
for slug in shown:
    shot = f"showcase/shots/{slug.split('/')[-1]}.jpg"
    if shot not in FILESET:
        fails.append(f"showcase/build.py: {slug} has no {shot}")
    if slug not in folders:
        fails.append(f"showcase/build.py: {slug} has no folder")

# JSON that something reads.
for f in FILES:
    if f.endswith(".json"):
        try:
            json.load(open(os.path.join(ROOT, f), encoding="utf-8"))
        except ValueError as e:
            fails.append(f"{f}: not valid JSON ({e})")

print(f"Checked {len(pages)} pages, {len(pieces)} piece folders, {len(labs)} labs, {len(FILES)} tracked files.")
for n in notes:
    print("NOTE", n)
for f in fails:
    print("FAIL", f)
print("PASS" if not fails else f"{len(fails)} problem(s)")
sys.exit(1 if fails else 0)
