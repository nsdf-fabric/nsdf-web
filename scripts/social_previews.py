#!/usr/bin/env python3
"""Social previews (LinkedIn, Slack, ...) for the NSDF website.

    python3 scripts/social_previews.py

then open http://localhost:4001 . That one command:
  1. for every news post, use case and newsletter WITHOUT `og_image:` in its front matter,
     creates a 1200x627 preview picture in assets/nsdf/og/ and adds `og_image:` to the page
     (pages that already have `og_image:` are left alone; the page itself is not changed);
  2. builds the site and shows every page as a LinkedIn-style card, with problems flagged.
Press Ctrl-C to stop. Commit the changed files afterwards.

To use your own preview picture, just set `og_image: /assets/...` (ideally 1200x627).
To regenerate a preview, delete the page's `og_image:` line and run the command again.

Options: --no-images (only preview), --port N.
Needs Python 3 and Jekyll. Pillow is installed automatically in ~/.cache if missing.
"""
import argparse
import functools
import http.server
import json
import os
import re
import subprocess
import sys
import tempfile
import venv
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
BUILD = Path(tempfile.gettempdir()) / "nsdf-social-previews-site"
SITE_HOST = "nationalsciencedatafabric.org"
COLLECTIONS = ["_news", "_use_cases", "_newsletters"]
IMAGE_KEYS = ["headerimage", "image", "cover_image"]  # same priority as _includes/head.html
OG_URL = "/assets/nsdf/og/"
OUT_DIR = ROOT / OG_URL.strip("/")
LOGO = ROOT / "assets/nsdf/nsdf-horizontal.png"

W, H = 1200, 627
BAR = 84            # white logo strip at the bottom
PAD = 28            # padding around the image in the top area
MAX_UPSCALE = 2.5   # don't blow small images up more than this
NAVY = (0, 23, 47)


# ---------------------------------------------------------------- Pillow bootstrap
def ensure_pillow():
    """Import Pillow; if missing, install it in a private venv and re-run this script there."""
    try:
        import PIL  # noqa: F401
        return
    except ImportError:
        pass
    env = Path.home() / ".cache" / "nsdf-social-previews-venv"
    py = env / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if os.environ.get("NSDF_SP_BOOTSTRAPPED"):
        sys.exit("Pillow could not be installed. Try:  python3 -m pip install pillow")
    if not py.exists():
        print(f"Installing Pillow (one time) in {env} ...")
        try:
            venv.create(env, with_pip=True)
        except Exception as e:
            sys.exit(f"Could not create a Python venv ({e}).\n"
                     "On Ubuntu/WSL run:  sudo apt install python3-venv   and try again.")
    if subprocess.run([str(py), "-c", "import PIL"], capture_output=True).returncode:
        subprocess.run([str(py), "-m", "pip", "install", "-q", "pillow"], check=True)
    os.environ["NSDF_SP_BOOTSTRAPPED"] = "1"
    os.execv(str(py), [str(py), __file__, *sys.argv[1:]])


# ---------------------------------------------------------------- front matter
def front_matter(text):
    m = re.match(r"^---[ \t]*\n(.*?\n)?---[ \t]*\n", text, re.S)
    return (m.group(1) or "", m.end()) if m else (None, 0)


def get_key(fm, key):
    m = re.search(rf"^{key}:[ \t]*(\S.*?)[ \t]*$", fm, re.M)
    return m.group(1).strip("\"'") if m else None


# ---------------------------------------------------------------- image generation
def load_font(size):
    from PIL import ImageFont
    for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", "DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf"]:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def render(src):
    from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps
    img = ImageOps.exif_transpose(Image.open(src)).convert("RGBA")
    flat = Image.new("RGB", img.size, NAVY)
    flat.paste(img, mask=img.split()[3])  # transparent areas -> navy
    img = flat

    top_h = H - BAR
    canvas = Image.new("RGB", (W, H), "white")

    # backdrop: the image itself, cover-cropped, blurred and darkened
    bg = ImageOps.fit(img, (W, top_h), Image.LANCZOS)
    bg = bg.filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(bg).enhance(0.45)
    bg = Image.blend(bg, Image.new("RGB", bg.size, NAVY), 0.35)
    canvas.paste(bg, (0, 0))

    # foreground: whole image, contained
    box_w, box_h = W - 2 * PAD, top_h - 2 * PAD
    scale = min(box_w / img.width, box_h / img.height, MAX_UPSCALE)
    fg = img.resize((max(1, round(img.width * scale)), max(1, round(img.height * scale))), Image.LANCZOS)
    x, y = (W - fg.width) // 2, (top_h - fg.height) // 2
    shadow = Image.new("RGBA", (fg.width + 40, fg.height + 40), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle([20, 20, fg.width + 20, fg.height + 20], fill=(0, 0, 0, 140))
    shadow = shadow.filter(ImageFilter.GaussianBlur(12))
    canvas.paste(shadow, (x - 20, y - 14), shadow)
    canvas.paste(fg, (x, y))

    # bottom strip with logo + domain
    logo = Image.open(LOGO).convert("RGBA")
    lh = 50
    logo = logo.resize((round(logo.width * lh / logo.height), lh), Image.LANCZOS)
    canvas.paste(logo, (32, top_h + (BAR - lh) // 2), logo)
    d = ImageDraw.Draw(canvas)
    font = load_font(22)
    text = "nationalsciencedatafabric.org"
    tw = d.textlength(text, font=font)
    d.text((W - 32 - tw, top_h + BAR // 2), text, fill=NAVY, font=font, anchor="lm")
    return canvas


PAGE = """<!doctype html><html><head><meta charset="utf-8"><title>NSDF social previews</title>
<style>
body{font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;background:#f4f2ee;margin:0;padding:24px;color:#191919}
h1{margin:0 0 4px}.sub{color:#555;margin-bottom:16px}
.bar{position:sticky;top:0;background:#f4f2ee;padding:8px 0 12px;z-index:2;display:flex;gap:12px;flex-wrap:wrap;align-items:center}
.bar input{padding:6px 10px;width:280px}.bar label{font-size:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(380px,1fr));gap:20px}
.card{background:#fff;border-radius:8px;box-shadow:0 0 0 1px rgba(0,0,0,.08);overflow:hidden;display:flex;flex-direction:column}
.img{aspect-ratio:1.91/1;background:#ddd;overflow:hidden}
.img img{width:100%;height:100%;object-fit:cover;display:block}
.body{padding:10px 12px;background:#eef3f8}
.t{font-weight:600;font-size:14px;line-height:1.3;max-height:2.6em;overflow:hidden}
.d{font-size:12px;color:#666;margin-top:4px}
.meta{padding:8px 12px;font-size:12px;color:#444;border-top:1px solid #eee;display:flex;flex-direction:column;gap:3px}
.meta a{color:#0a66c2}.tag{display:inline-block;padding:1px 6px;border-radius:4px;font-size:11px;margin-right:4px}
.gen{background:#e7f3e8;color:#1d6b26}.orig{background:#eee;color:#555}
.bad{color:#b3261e;font-weight:600}.warn{color:#a15c00;font-weight:600}
.small{color:#666}
</style></head><body>
<h1>NSDF social previews</h1>
<div class="sub">How each page should appear when its link is shared on LinkedIn (image cropped to 1.91:1, like LinkedIn's large card).
Newest first within each section. Green tag = generated 1200&times;627 image in <code>assets/nsdf/og/</code>.
After deploying, use the <em>Post Inspector</em> link on a card to make LinkedIn refresh its cached preview.</div>
<div class="bar">
<input id="q" placeholder="Filter by title or path...">
<label><input type="checkbox" id="onlyProb"> only pages with problems</label>
<select id="sec"><option value="">all sections</option></select>
<span id="count" class="small"></span>
</div>
<div class="grid" id="grid"></div>
<script>
const PAGES = __DATA__;
const grid = document.getElementById('grid'), q = document.getElementById('q'),
      onlyProb = document.getElementById('onlyProb'), sec = document.getElementById('sec');
[...new Set(PAGES.map(p => p.section))].sort().forEach(s => sec.add(new Option(s, s)));
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
PAGES.forEach((p, i) => {
  const el = document.createElement('div'); el.className = 'card'; p.el = el;
  el.innerHTML = `
    <div class="img">${p.image ? `<img src="${esc(p.image)}" alt="">` : ''}</div>
    <div class="body"><div class="t">${esc(p.title)}</div><div class="d">nationalsciencedatafabric.org</div></div>
    <div class="meta">
      <div><span class="tag ${p.generated ? 'gen' : 'orig'}">${p.generated ? 'generated' : 'original image'}</span>
           <span class="small">${esc(p.date)}</span> <span class="dim small"></span></div>
      <div class="small" title="${esc(p.desc)}">${esc(p.desc.slice(0, 140))}${p.desc.length > 140 ? '…' : ''}</div>
      <div class="small"><a href="/${esc(p.file)}" target="_blank">local page</a> ·
        <a href="${esc(p.image)}" target="_blank">image</a> ·
        <a href="https://www.linkedin.com/post-inspector/inspect/${encodeURIComponent(p.url)}" target="_blank">Post Inspector (live)</a></div>
      <div class="probs">${p.problems.map(x => `<div class="bad">⚠ ${esc(x)}</div>`).join('')}</div>
    </div>`;
  const img = el.querySelector('img');
  if (img) {
    img.onload = () => {
      const w = img.naturalWidth, h = img.naturalHeight, r = w / h;
      el.querySelector('.dim').textContent = `${w}×${h}`;
      if (w < 1200) addProb(p, 'warn', `image only ${w}px wide (LinkedIn wants ≥1200)`);
      else if (r < 1.6 || r > 2.1) addProb(p, 'warn', `aspect ${r.toFixed(2)}:1 will be cropped (ideal 1.91:1)`);
    };
    img.onerror = () => addProb(p, 'bad', 'image failed to load');
  }
  grid.appendChild(el);
});
function addProb(p, cls, msg) {
  p.problems.push(msg);
  p.el.querySelector('.probs').insertAdjacentHTML('beforeend', `<div class="${cls}">⚠ ${esc(msg)}</div>`);
  filter();
}
function filter() {
  const s = q.value.toLowerCase(); let n = 0;
  PAGES.forEach(p => {
    const show = (!s || (p.title + ' ' + p.file).toLowerCase().includes(s)) &&
                 (!onlyProb.checked || p.problems.length) && (!sec.value || p.section === sec.value);
    p.el.style.display = show ? '' : 'none'; n += show;
  });
  const probs = PAGES.filter(p => p.problems.length).length;
  document.getElementById('count').textContent = `${n} of ${PAGES.length} pages shown · ${probs} with problems`;
}
[q, onlyProb, sec].forEach(e => e.addEventListener('input', filter));
filter();
</script></body></html>"""


def make_images():
    """For every page without `og_image:`, generate a preview from its picture and add the line.
    Pages that already have `og_image:` are never touched, and existing files are never overwritten."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    pages = []
    for coll in COLLECTIONS:
        for page in sorted((ROOT / coll).glob("*.md")) + sorted((ROOT / coll).glob("*.html")):
            text = page.read_text()
            fm, fm_end = front_matter(text)
            if fm is None:
                continue
            src_url = next((v for k in IMAGE_KEYS if (v := get_key(fm, k))), None)
            pages.append((page, text, fm, fm_end, src_url))

    # source picture -> preview file, so pages sharing a picture share one preview,
    # including previews generated in earlier runs (recognised by their file name)
    made = {}
    for page, text, fm, fm_end, src_url in pages:
        og = get_key(fm, "og_image") or ""
        if og.startswith(OG_URL) and src_url and "://" not in src_url:
            stem = Path(src_url).stem
            if re.fullmatch(rf"{re.escape(stem)}(-\d+)?\.jpg", Path(og).name):
                made.setdefault(ROOT / src_url.lstrip("/"), og)

    created = kept = 0
    for page, text, fm, fm_end, src_url in pages:
        if get_key(fm, "og_image"):
            kept += 1
            continue
        rel = page.relative_to(ROOT)
        if not src_url or "://" in src_url:
            print(f"  - {rel}: no local picture, uses the site default")
            continue
        src = ROOT / src_url.lstrip("/")
        if not src.is_file():
            print(f"  ! {rel}: picture not found: {src_url}")
            continue
        if src not in made:
            out = OUT_DIR / f"{src.stem}.jpg"
            n = 2
            while out.exists():  # name taken by another picture: never overwrite, pick a new one
                out = OUT_DIR / f"{src.stem}-{n}.jpg"
                n += 1
            render(src).save(out, "JPEG", quality=88, optimize=True, progressive=True)
            made[src] = f"{OG_URL}{out.name}"
            created += 1
            print(f"  + {made[src]}  (from {src_url})")
        else:
            print(f"  = {rel}: reuses {made[src]}")
        head = re.sub(r"^og_image:.*\n", "", text[:fm_end], flags=re.M)  # drop an empty og_image: line
        page.write_text(head.rstrip()[:-3].rstrip() + f"\nog_image: {made[src]}\n---\n" + text[fm_end:])
    print(f"Preview images: {created} created, {kept} pages already have og_image.")


# ---------------------------------------------------------------- preview
class MetaParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta = {}

    def handle_starttag(self, tag, attrs):
        if tag == "meta":
            a = dict(attrs)
            key = a.get("property") or a.get("name")
            if key and key.startswith(("og:", "article:published_time")) and key not in self.meta:
                self.meta[key] = a.get("content", "")


def collect():
    pages = []
    for f in sorted(BUILD.rglob("*.html")):
        rel = f.relative_to(BUILD).as_posix()
        if rel == "index.html" and f.read_text(errors="replace").startswith("<!-- social previews"):
            continue
        p = MetaParser()
        p.feed(f.read_text(errors="replace"))
        m = p.meta
        if not m:
            continue
        img = m.get("og:image", "")
        u = urlparse(img)
        local = u.netloc in ("", SITE_HOST, "www." + SITE_HOST)
        problems = [f"missing {k}" for k in ("og:title", "og:description", "og:image", "og:url") if not m.get(k)]
        if img and local and not (BUILD / u.path.lstrip("/")).is_file():
            problems.append(f"image file not found: {u.path}")
        pages.append({
            "section": rel.split("/")[0] if "/" in rel else "(top)", "file": rel,
            "title": m.get("og:title", ""), "desc": m.get("og:description", ""), "url": m.get("og:url", ""),
            "date": m.get("article:published_time", "")[:10], "image": u.path if local else img, "problems": problems, "generated": OG_URL in u.path,
        })
    order = {"news": 0, "use-cases": 1, "newsletters": 2}
    pages.sort(key=lambda p: p["file"])
    pages.sort(key=lambda p: p["date"], reverse=True)
    pages.sort(key=lambda p: order.get(p["section"], 9))  # stable: keeps date order inside a section
    return pages


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-images", action="store_true", help="don't create images, only preview")
    ap.add_argument("--no-serve", action="store_true", help="build the preview but don't start the server")
    ap.add_argument("--port", type=int, default=4001)
    args = ap.parse_args()

    if not args.no_images:
        ensure_pillow()
        make_images()

    print("Building the site ...")
    if subprocess.run(["bundle", "exec", "jekyll", "build", "-q", "-d", str(BUILD)], cwd=ROOT).returncode:
        sys.exit("Jekyll build failed (see above). Did you run `bundle` first?")
    pages = collect()
    # The gallery replaces the home page of the temporary build, so it opens at http://localhost:PORT/
    (BUILD / "home.html").write_bytes((BUILD / "index.html").read_bytes())
    for p in pages:
        if p["file"] == "index.html":
            p["file"] = "home.html"
    data = json.dumps(pages).replace("</", "<\\/")
    (BUILD / "index.html").write_text("<!-- social previews -->\n" + PAGE.replace("__DATA__", data))

    bad = [p for p in pages if p["problems"]]
    print(f"{len(pages)} pages checked, {len(bad)} with missing tags or images.")
    for p in bad:
        print(f"  ! {p['file']}: {'; '.join(p['problems'])}")
    if args.no_serve:
        print(f"Preview written to {BUILD / 'index.html'}")
        return
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

    handler = functools.partial(Quiet, directory=str(BUILD))
    try:
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    except OSError:
        sys.exit(f"Port {args.port} is busy; try  --port {args.port + 1}")
    print(f"\n  Open http://localhost:{args.port}   (Ctrl-C to stop)\n", flush=True)
    with srv:
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
