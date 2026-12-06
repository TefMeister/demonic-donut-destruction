# Demonic Donut Destruction

Evil donuts have taken over the Earth. You walk down a wrecked city street and shoot them as they come out of
everything: bins, windows, manholes, car boots, power lines, time rifts and hell itself. A mouse-only shooter for
the browser, made by Tefa with Claude (Anthropic's AI), Meshy and Voxel CubeKit, in Godot 4.

> **Work in progress.** Nothing is released yet. This repository holds the **project notes**: what the game is,
> how it is made, and every Meshy model that went into it.

## What is in here

| Where | What |
| --- | --- |
| [notes/meshy-assets.md](notes/meshy-assets.md) | **Every Meshy model in the game**: when it went in and what the game draws from it, each with a card: the Meshy model on the left, the cube model on the right. |
| [notes/project-log.md](notes/project-log.md) | The game's story so far, day by day. |
| [notes/how-it-is-made.md](notes/how-it-is-made.md) | How the game is built: the engine, the cube look, the pipeline from a Meshy model to a cube model. |
| [assets.json](assets.json) | The list the Meshy page and the cards are made from. |
| [tools/](tools/) | `make_cards.py` (the side-by-side cards), `meshy_shot.py` (Blender), `cube_shot.gd` (Godot), `write_asset_page.py`. |

## The look

Everything in the game is made of cubes in mixed sizes: big cubes on flat stretches, small ones on curves, every
cube a shade lighter or darker than its neighbour. The guns and the donuts started as Meshy models and were turned
into cubes with Voxel CubeKit, so the game keeps Meshy's shapes and paint in its own blocky style.

![The street donut: Meshy model left, cube model right](images/meshy/baddie_glazed.png)

## Credits

- Game design and art direction: Tefa
- Code, cube models and tools: Claude (Anthropic), working with Tefa
- 3D models: made with [Meshy](https://www.meshy.ai)
- Engine: [Godot](https://godotengine.org)

If you should be credited here and are not, please open an issue.
