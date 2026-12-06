"""Writes notes/meshy-assets.md from assets.json: every Meshy model in the game, when it went in and as what, with its
card (images/meshy/<id>.png, made by make_cards.py: the Meshy model on the left, the cube model on the right).

    python tools/write_asset_page.py"""
import json
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    data = json.load(open(os.path.join(REPO, "assets.json"), encoding="utf-8"))
    used = data["assets"]
    out = ["# Meshy models in Demonic Donut Destruction", "",
           "Every model made with [Meshy](https://www.meshy.ai) that is in the game, when it went in, and what the game "
           "draws from it. Each card shows the **Meshy model on the left** and the **cube model the game draws on the "
           "right** (made from the Meshy model with Voxel CubeKit, Tefa's cube-modelling kit: mixed-size cubes, colours "
           "read from Meshy's own paint).", "",
           "This page is written from [`assets.json`](../assets.json) by `tools/write_asset_page.py`; the cards are "
           "made by `tools/make_cards.py`. A new Meshy model gets a line in `assets.json`, then both tools are run. "
           "The commits named below are in the game's code repository, which is private for now.", "",
           "## At a glance", "",
           "| # | Model | In the game since | Now drawn as | Meshy file |",
           "| --- | --- | --- | --- | --- |"]
    for i, a in enumerate(used, 1):
        out.append("| %d | [%s](#%s) | %s | cubes (`%s`) | `%s` |" % (i, a["name"], a["id"].replace("_", "-"), a["in_game"],
                                                              a["cube"], a["meshy_file"]))
    out += ["", "## Each model", ""]
    for a in used:
        out += ['<a id="%s"></a>' % a["id"].replace("_", "-"), "", "### " + a["name"], "",
                "![%s: Meshy model left, cube model right](../images/meshy/%s.png)" % (a["name"], a["id"]), "",
                "- Meshy file: `%s`" % a["meshy_file"]]
        for h in a["history"]:
            out.append("- **%s** (commit `%s`): %s" % (h["date"], h["commit"], h["what"]))
        out.append("")
    out += ["## Made with Meshy, not in the game (yet)", "",
            "| Meshy file | What it is |", "| --- | --- |"]
    for u in data["not_in_the_game"]:
        out.append("| `%s` | %s |" % (u["meshy_file"], u["what"]))
    out.append("")
    path = os.path.join(REPO, "notes", "meshy-assets.md")
    open(path, "w", encoding="utf-8", newline="\n").write("\n".join(out))
    print("wrote", os.path.relpath(path, REPO))


if __name__ == "__main__":
    main()
