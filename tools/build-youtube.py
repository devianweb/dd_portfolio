"""Render the Duskwood Design YouTube banner, profile picture and video watermark.

Run from the repo root:  python tools/build-youtube.py
Writes to exports/youtube/: duskwood-banner.png (2560x1440),
duskwood-profile.png (800x800), and transparent 150x150 watermarks
duskwood-watermark.png (teal) and duskwood-watermark-white.png. Needs Chrome installed
and an internet connection (for the Cinzel and Roboto Mono fonts).
"""
import pathlib
import random
import re
import subprocess
import sys

TAGLINE = "Indie game development"
CHROME = pathlib.Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "exports" / "youtube"
SRC = OUT / "src"
SRC.mkdir(parents=True, exist_ok=True)

def gen_mark(name, min_twig, ring):
    path = SRC / f"{name}.svg"
    subprocess.run(
        [sys.executable, "-I", str(ROOT / "tools" / "duskwood-oak.py"), "7", "6", str(path),
         "moon", str(min_twig), str(ring)],
        check=True,
        stdout=subprocess.DEVNULL,
    )
    return re.search(r"<svg[^>]*>(.*)</svg>", path.read_text(), re.S).group(1)


# the full-detail mark, with a slightly heavier moon ring for these sizes
mark_inner = gen_mark("mark", 0, 4)
# the watermark shows at ~60px over video: prune twigs, heavy ring
small_inner = gen_mark("mark-small", 1.8, 7)
tree_bg = (ROOT / "src" / "assets" / "tree.svg").as_uri()

FONTS = (
    '<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700'
    '&family=Roboto+Mono:wght@300&display=block" rel="stylesheet">'
)


def stars(w, h, n, seed):
    rng = random.Random(seed)
    dots = []
    for _ in range(n):
        x, y = rng.uniform(0, w), rng.uniform(0, h * 0.75)
        r = rng.choice([1.2, 1.5, 2, 2.6])
        o = rng.uniform(0.15, 0.55)
        dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#ccd6f6" opacity="{o:.2f}"/>')
    return f'<svg class="stars" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(dots)}</svg>'


def mark_svg(height, inner=None, color="#64ffda"):
    # crop the viewBox to the moon and tree (x 30..170, y 14..176)
    return (
        f'<svg viewBox="30 14 140 162" height="{height}" style="color:{color};display:block">'
        f"{inner or mark_inner}</svg>"
    )


BASE_CSS = """
* { margin: 0; box-sizing: border-box; }
body { position: relative; overflow: hidden; background: #0a192f; }
.bg { position: absolute; inset: 0; background-image: url('%s'); background-repeat: repeat;
      background-position: center; }
.stars { position: absolute; inset: 0; }
.glow { position: absolute; border-radius: 50%%;
        background: radial-gradient(circle, rgba(100,255,218,0.13) 0%%, rgba(100,255,218,0.04) 45%%, rgba(10,25,47,0) 70%%); }
""" % tree_bg

banner = f"""<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>
{BASE_CSS}
body {{ width: 2560px; height: 1440px; }}
.bg {{ background-size: auto 1900px; }}
.glow {{ width: 1100px; height: 1100px; left: 210px; top: 170px; }}
/* YouTube's always-visible safe area: 1546 x 423, centred */
.safe {{ position: absolute; left: 507px; top: 508px; width: 1546px; height: 423px;
         display: flex; align-items: center; justify-content: center; gap: 64px; }}
.words {{ display: flex; flex-direction: column; align-items: center; }}
.dw {{ font-family: Cinzel, serif; font-weight: 700; font-size: 132px; line-height: 1;
       letter-spacing: 0.12em; margin-right: -0.12em; color: #ccd6f6; }}
.ds {{ display: flex; align-items: center; gap: 28px; margin-top: 22px; font-family: Cinzel, serif;
       font-weight: 500; font-size: 40px; letter-spacing: 0.55em; margin-right: -0.55em; color: #64ffda; }}
.ds::before, .ds::after {{ content: ""; width: 150px; height: 2px; background: #64ffda; }}
.tag {{ margin-top: 34px; font-family: 'Roboto Mono', monospace; font-weight: 300; font-size: 30px;
        letter-spacing: 0.08em; color: #8892b0; }}
</style></head><body>
<div class="bg"></div>{stars(2560, 1440, 140, 11)}<div class="glow"></div>
<div class="safe">{mark_svg(400)}<div class="words"><div class="dw">DUSKWOOD</div>
<div class="ds">DESIGN</div><div class="tag">{TAGLINE}</div></div></div>
</body></html>"""

profile = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{BASE_CSS}
body {{ width: 800px; height: 800px; }}
.bg {{ background-size: auto 1100px; opacity: 0.9; }}
.glow {{ width: 760px; height: 760px; left: 20px; top: 20px; }}
/* moon centre (100, 84) in mark units lands on the image centre */
.mark {{ position: absolute; left: 400px; top: 400px; transform: translate(-50%, -{(84 - 14) / 162 * 100:.2f}%); }}
</style></head><body>
<div class="bg"></div>{stars(800, 800, 40, 3)}<div class="glow"></div>
<div class="mark">{mark_svg(640)}</div>
</body></html>"""


def watermark(color):
    # YouTube branding watermark: 150x150, transparent, sits over the video's
    # bottom-right corner; the dark halo keeps it readable on bright footage
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
* {{ margin: 0; }}
html, body {{ background: transparent; width: 150px; height: 150px; overflow: hidden; }}
body {{ display: flex; align-items: center; justify-content: center; }}
svg {{ filter: drop-shadow(0 0 2px rgba(2,12,27,0.9)) drop-shadow(0 0 5px rgba(2,12,27,0.6)); }}
</style></head><body>{mark_svg(140, small_inner, color)}</body></html>"""


def render(html, name, w, h):
    page = SRC / f"{name}.html"
    page.write_text(html, encoding="utf-8")
    out = OUT / f"{name}.png"
    subprocess.run(
        [
            str(CHROME), "--headless=new", "--disable-gpu", "--hide-scrollbars",
            "--force-device-scale-factor=1", f"--window-size={w},{h}",
            "--default-background-color=00000000",
            "--virtual-time-budget=8000", f"--screenshot={out}", page.as_uri(),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print("wrote", out.relative_to(ROOT), f"{out.stat().st_size // 1024} KB")


render(banner, "duskwood-banner", 2560, 1440)
render(profile, "duskwood-profile", 800, 800)
render(watermark("#64ffda"), "duskwood-watermark", 150, 150)
render(watermark("#ffffff"), "duskwood-watermark-white", 150, 150)
