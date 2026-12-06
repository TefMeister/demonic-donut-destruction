"""Makes the asset cards in images/meshy/: for every Meshy model used in the game (assets.json), one picture with the
Meshy model on the LEFT and the cube model the game draws (Voxel CubeKit) on the RIGHT (Tefa, 2026-12-06).

    python tools/make_cards.py [asset id ...]        (nothing = every asset)

Needs: Blender (BLENDER, default the newest under Program Files), Godot 4.7 (GODOT, default ~/Tools/godot/...),
the game folder (GAME, default ~/github-backups/abtxxl3k/donuts) with its cube models built, and the Meshy
originals (each asset's "meshy" path in assets.json, under ~; they are not in any repository)."""
import glob
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
HOME = os.path.expanduser("~")
BLENDER = os.environ.get("BLENDER") or sorted(glob.glob(r"C:\Program Files\Blender Foundation\Blender *\blender.exe"))[-1]
GODOT = os.environ.get("GODOT", os.path.join(HOME, "Tools", "godot", "Godot_v4.7.2-stable_win64_console.exe"))
GAME = os.environ.get("GAME", os.path.join(HOME, "github-backups", "abtxxl3k", "donuts"))
OUT = os.path.join(REPO, "images", "meshy")
TMP = os.path.join(os.environ.get("TEMP", "/tmp"), "ddd_cards")
SIZE = 900
BG = (82, 87, 102)


def font(px):
    for f in ("arialbd.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(f, px)
        except OSError:
            pass
    return ImageFont.load_default()


def shot_meshy(a, path):
    src = os.path.join(HOME, *a["meshy"].split("/"))
    subprocess.run([BLENDER, "-b", "--factory-startup", "-P", os.path.join(HERE, "meshy_shot.py"), "--",
                    src, path, a["view"], str(SIZE)], check=True, capture_output=True)


def shot_cubes(a, path):
    subprocess.run([GODOT, "--path", GAME, "-s", os.path.join(HERE, "cube_shot.gd"), "--",
                    path, a["cube"], a["view"], str(SIZE)], check=True, capture_output=True, timeout=120)


def card(a):
    os.makedirs(TMP, exist_ok=True)
    left, right = os.path.join(TMP, a["id"] + "_meshy.png"), os.path.join(TMP, a["id"] + "_cubes.png")
    shot_meshy(a, left)
    shot_cubes(a, right)
    L, R = Image.open(left).convert("RGB"), Image.open(right).convert("RGB")
    h = int(SIZE * 0.78)
    L, R = L.resize((SIZE, h)), R.resize((SIZE, h))
    top, low, gap = 70, 56, 12
    img = Image.new("RGB", (SIZE * 2 + gap * 3, h + top + low), (24, 22, 28))
    img.paste(L, (gap, top))
    img.paste(R, (SIZE + gap * 2, top))
    d = ImageDraw.Draw(img)
    d.text((gap, 18), a["name"], fill=(255, 214, 64), font=font(34))
    d.text((img.width - gap, 26), "in the game since " + a["in_game"], fill=(200, 200, 210), font=font(22), anchor="ra")
    d.text((gap + 8, top + h + 14), "MESHY 3D MODEL", fill=(255, 120, 190), font=font(24))
    d.text((SIZE + gap * 2 + 8, top + h + 14), "VOXEL CUBEKIT (what the game draws)", fill=(120, 220, 255), font=font(24))
    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, a["id"] + ".png")
    img.save(out, optimize=True)
    print("card:", os.path.relpath(out, REPO))


def main(want):
    assets = json.load(open(os.path.join(REPO, "assets.json"), encoding="utf-8"))["assets"]
    for a in assets:
        if a.get("cube") and (not want or a["id"] in want):
            card(a)


if __name__ == "__main__":
    main(sys.argv[1:])
