# How the game is made

## The engine

Godot 4.7, exported for the web (single-threaded, so it runs on itch.io without special headers). Mouse only.
Nearly everything is made in code: the street is built in 20-metre pieces ahead of the player and thrown away behind,
the sounds and music are generated when the game starts, the sky turns from sunset to a stormy night as you walk.

## The cube look

Every model is a `.cubes` file: cubes in mixed sizes (whole cubes where a face is flat, half cubes on curves, big
cubes inside), every cube a shade lighter or darker than its neighbour. Every flat stretch of cubes is stored as ONE
rectangle with its cubes' colours as a small picture, so a wall of a thousand cubes costs two triangles and the
whole game stays small enough for a browser.

| What | Cube size |
| --- | --- |
| Ground and houses | 20 cm (up to 80 cm on flat stretches) |
| Cars, dumpsters, shops, the Donfather | 10 cm |
| Bins, doors, windows, lamps, signs | 5 cm |
| Street donuts | 3 cm |
| Hand weapons | 1.5 cm |
| Guns | 5 mm |

## From a Meshy model to a cube model

1. **Meshy** makes the model from a prompt or a picture (Tefa's drawings, for the donuts).
2. **Blender** (no window, run by a script) cleans it when needed: for the guns, logos and engravings are painted
   over and the shell guard is kept on the right side only; the model is slimmed and its size set to real life.
3. **Voxel CubeKit** fills the model with cubes: a cube is solid when most of six rays through the model say it is
   inside; its colour is read from Meshy's own paint at the nearest point of the surface.
4. For a character, the cubes are **split into parts the game moves**: the street donut is body, eyes, two arms
   (turning at the shoulders) and two legs (turning at the hips), so it walks and swings its weapon. Every kind of
   donut uses the same body; only the glaze colour changes.

Each Meshy model in the game, with a picture of both, is on [meshy-assets.md](meshy-assets.md).

## Checking it with nobody at the PC

`--selftest` proves the rules (the gun ladder, the powerups, shooting, the bat, every way a donut comes into the
street, the minibosses) and then has a robot play the whole game to the dead boss. Pictures of models and of the
game itself are taken with no window showing.
