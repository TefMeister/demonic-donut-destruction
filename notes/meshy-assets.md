# Meshy models in Demonic Donut Destruction

Every model made with [Meshy](https://www.meshy.ai) that is in the game, when it went in, and what the game draws from it. Each card shows the **Meshy model on the left** and the **cube model the game draws on the right** (made from the Meshy model with Voxel CubeKit, Tefa's cube-modelling kit: mixed-size cubes, colours read from Meshy's own paint).

This page is written from [`assets.json`](../assets.json) by `tools/write_asset_page.py`; the cards are made by `tools/make_cards.py`. A new Meshy model gets a line in `assets.json`, then both tools are run. The commits named below are in the game's code repository, which is private for now.

## At a glance

| # | Model | In the game since | Now drawn as | Meshy file |
| --- | --- | --- | --- | --- |
| 1 | [Gun 1 of 18: PISTOL](#gun-glock) | 2026-12-05 | cubes (`gun_glock`) | `Meshy_AI_please_make_this_little_rust_on_the_20261127_texture.glb` |
| 2 | [Gun 2 of 18: SILVER PISTOL](#gun-silver) | 2026-12-05 | cubes (`gun_silver`) | `Meshy_AI_please_make_a_pistol_with_a_silver_20261127_texture.glb` |
| 3 | [Gun 3 of 18: REVOLVER](#gun-revolver) | 2026-12-05 | cubes (`gun_revolver`) | `Meshy_AI_please_make_a_revolver_like_on_the_20261127_texture.glb` |
| 4 | [Gun 4 of 18: TAPED SAWN-OFF](#gun-taped) | 2026-12-05 | cubes (`gun_taped`) | `Meshy_AI_please_make_a_worn_and_weathered_tape_on_20261127_texture.glb` |
| 5 | [Gun 5 of 18: DOUBLE BARREL](#gun-sawnoff) | 2026-12-05 | cubes (`gun_sawnoff`) | `Meshy_AI_model_20261127_texture.glb` |
| 6 | [Gun 6 of 18: MACHINE PISTOL](#gun-mac) | 2026-12-05 | cubes (`gun_mac`) | `Meshy_AI_MQ11_Submachine_Gun_3D_20261115_image-to-3d-texture.glb` |
| 7 | [Gun 7 of 18: UZI](#gun-uzi) | 2026-12-05 | cubes (`gun_uzi`) | `Meshy_AI_please_make_a_large_uzi_machine_gun_20261127_texture.glb` |
| 8 | [Gun 8 of 18: PUMP SHOTGUN](#gun-pump) | 2026-12-05 | cubes (`gun_pump`) | `Meshy_AI_please_make_a_pump_action_shotgun_with_20261127_texture.glb` |
| 9 | [Gun 9 of 18: TOMMY GUN](#gun-tommy) | 2026-12-05 | cubes (`gun_tommy`) | `Meshy_AI_please_make_a_tommy_gun_that_has_seen_20261127_texture.glb` |
| 10 | [Gun 10 of 18: BATTLE RIFLE](#gun-fal) | 2026-12-05 | cubes (`gun_fal`) | `Meshy_AI_ashes_fal_rifle_3d_20261115_image-to-3d-texture.glb` |
| 11 | [Gun 11 of 18: BURST RIFLE](#gun-m16) | 2026-12-05 | cubes (`gun_m16`) | `Meshy_AI_please_make_a_military_rifle_that_has_20261127_texture.glb` |
| 12 | [Gun 12 of 18: ASSAULT RIFLE](#gun-m4) | 2026-12-05 | cubes (`gun_m4`) | `Meshy_AI_please_make_a_military_rifle_that_has_20261127_texture (1).glb` |
| 13 | [Gun 13 of 18: FLAMETHROWER](#gun-steamflamer) | 2026-12-05 | cubes (`gun_steamflamer`) | `Meshy_AI_napalm_gun_model_20261115_image-to-3d-texture.glb` |
| 14 | [Gun 14 of 18: DRUM SHOTGUN](#gun-drum) | 2026-12-05 | cubes (`gun_drum`) | `Meshy_AI_please_make_a_cyborg_cyberpunk_weapon_20261129_texture_remesh_tri.glb` |
| 15 | [Gun 15 of 18: SMART RIFLE](#gun-cyber) | 2026-12-05 | cubes (`gun_cyber`) | `Meshy_AI_please_create_a_futuristic_cyberpunk_20261128_texture.glb` |
| 16 | [Gun 16 of 18: NAPALM CANNON](#gun-napalm) | 2026-12-05 | cubes (`gun_napalm`) | `Meshy_AI_please_create_a_robust_metal_napalm_20261127_texture.glb` |
| 17 | [Gun 17 of 18: ARC CANNON](#gun-cannon) | 2026-12-05 | cubes (`gun_cannon`) | `Meshy_AI_please_make_a_futuristic_weapon_called_a_20261128_texture.glb` |
| 18 | [Gun 18 of 18: LASER](#gun-laser) | 2026-12-05 | cubes (`gun_laser`) | `Meshy_AI_please_make_a_black_lazer_gun_with_red_20261127_texture.glb` |
| 19 | [The street donut (Tefa's drawing, made 3D)](#baddie-glazed) | 2026-12-06 | cubes (`baddie_glazed`) | `glazed-donut-character.glb` |

## Each model

<a id="gun-glock"></a>

### Gun 1 of 18: PISTOL

![Gun 1 of 18: PISTOL: Meshy model left, cube model right](../images/meshy/gun_glock.png)

- Meshy file: `Meshy_AI_please_make_this_little_rust_on_the_20261127_texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-silver"></a>

### Gun 2 of 18: SILVER PISTOL

![Gun 2 of 18: SILVER PISTOL: Meshy model left, cube model right](../images/meshy/gun_silver.png)

- Meshy file: `Meshy_AI_please_make_a_pistol_with_a_silver_20261127_texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-revolver"></a>

### Gun 3 of 18: REVOLVER

![Gun 3 of 18: REVOLVER: Meshy model left, cube model right](../images/meshy/gun_revolver.png)

- Meshy file: `Meshy_AI_please_make_a_revolver_like_on_the_20261127_texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-taped"></a>

### Gun 4 of 18: TAPED SAWN-OFF

![Gun 4 of 18: TAPED SAWN-OFF: Meshy model left, cube model right](../images/meshy/gun_taped.png)

- Meshy file: `Meshy_AI_please_make_a_worn_and_weathered_tape_on_20261127_texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-sawnoff"></a>

### Gun 5 of 18: DOUBLE BARREL

![Gun 5 of 18: DOUBLE BARREL: Meshy model left, cube model right](../images/meshy/gun_sawnoff.png)

- Meshy file: `Meshy_AI_model_20261127_texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-mac"></a>

### Gun 6 of 18: MACHINE PISTOL

![Gun 6 of 18: MACHINE PISTOL: Meshy model left, cube model right](../images/meshy/gun_mac.png)

- Meshy file: `Meshy_AI_MQ11_Submachine_Gun_3D_20261115_image-to-3d-texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-uzi"></a>

### Gun 7 of 18: UZI

![Gun 7 of 18: UZI: Meshy model left, cube model right](../images/meshy/gun_uzi.png)

- Meshy file: `Meshy_AI_please_make_a_large_uzi_machine_gun_20261127_texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-pump"></a>

### Gun 8 of 18: PUMP SHOTGUN

![Gun 8 of 18: PUMP SHOTGUN: Meshy model left, cube model right](../images/meshy/gun_pump.png)

- Meshy file: `Meshy_AI_please_make_a_pump_action_shotgun_with_20261127_texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-tommy"></a>

### Gun 9 of 18: TOMMY GUN

![Gun 9 of 18: TOMMY GUN: Meshy model left, cube model right](../images/meshy/gun_tommy.png)

- Meshy file: `Meshy_AI_please_make_a_tommy_gun_that_has_seen_20261127_texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-fal"></a>

### Gun 10 of 18: BATTLE RIFLE

![Gun 10 of 18: BATTLE RIFLE: Meshy model left, cube model right](../images/meshy/gun_fal.png)

- Meshy file: `Meshy_AI_ashes_fal_rifle_3d_20261115_image-to-3d-texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-m16"></a>

### Gun 11 of 18: BURST RIFLE

![Gun 11 of 18: BURST RIFLE: Meshy model left, cube model right](../images/meshy/gun_m16.png)

- Meshy file: `Meshy_AI_please_make_a_military_rifle_that_has_20261127_texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-m4"></a>

### Gun 12 of 18: ASSAULT RIFLE

![Gun 12 of 18: ASSAULT RIFLE: Meshy model left, cube model right](../images/meshy/gun_m4.png)

- Meshy file: `Meshy_AI_please_make_a_military_rifle_that_has_20261127_texture (1).glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-steamflamer"></a>

### Gun 13 of 18: FLAMETHROWER

![Gun 13 of 18: FLAMETHROWER: Meshy model left, cube model right](../images/meshy/gun_steamflamer.png)

- Meshy file: `Meshy_AI_napalm_gun_model_20261115_image-to-3d-texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-drum"></a>

### Gun 14 of 18: DRUM SHOTGUN

![Gun 14 of 18: DRUM SHOTGUN: Meshy model left, cube model right](../images/meshy/gun_drum.png)

- Meshy file: `Meshy_AI_please_make_a_cyborg_cyberpunk_weapon_20261129_texture_remesh_tri.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-cyber"></a>

### Gun 15 of 18: SMART RIFLE

![Gun 15 of 18: SMART RIFLE: Meshy model left, cube model right](../images/meshy/gun_cyber.png)

- Meshy file: `Meshy_AI_please_create_a_futuristic_cyberpunk_20261128_texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-napalm"></a>

### Gun 16 of 18: NAPALM CANNON

![Gun 16 of 18: NAPALM CANNON: Meshy model left, cube model right](../images/meshy/gun_napalm.png)

- Meshy file: `Meshy_AI_please_create_a_robust_metal_napalm_20261127_texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-cannon"></a>

### Gun 17 of 18: ARC CANNON

![Gun 17 of 18: ARC CANNON: Meshy model left, cube model right](../images/meshy/gun_cannon.png)

- Meshy file: `Meshy_AI_please_make_a_futuristic_weapon_called_a_20261128_texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="gun-laser"></a>

### Gun 18 of 18: LASER

![Gun 18 of 18: LASER: Meshy model left, cube model right](../images/meshy/gun_laser.png)

- Meshy file: `Meshy_AI_please_make_a_black_lazer_gun_with_red_20261127_texture.glb`
- **2026-12-05** (commit `fb4ede6`): put in the game as the Meshy model itself, cleaned in Blender (logos and engravings painted over, the shell guard kept on the right side only, slimmed for a browser)
- **2026-12-06** (commit `273eb87`): remade in mixed-size cubes with Voxel CubeKit (5 mm cubes, colours read from the Meshy paint): what the game draws from then on

<a id="baddie-glazed"></a>

### The street donut (Tefa's drawing, made 3D)

![The street donut (Tefa's drawing, made 3D): Meshy model left, cube model right](../images/meshy/baddie_glazed.png)

- Meshy file: `glazed-donut-character.glb`
- **2026-12-06** (commit `fb475a3`): put in the game in mixed-size cubes (3 cm) as every street baddie: the same body for all six kinds, each with its own glaze; split into body, eyes, arms and legs so it walks and swings a hand weapon; the miniboss BIG GLAZE and the truck gunner use it too for now

## Made with Meshy, not in the game (yet)

| Meshy file | What it is |
| --- | --- |
| `Meshy_AI_Ashes_Bootknife_20261115_image-to-3d-texture.glb` | a boot knife |
| `Meshy_AI_left_hand_HR_20261127_texture (1).glb` | a glove (left hand) |
| `Meshy_AI_please_add_some_wear_and_tear_to_this_20261127_texture.glb` | a worn object (see the file) |
| `Meshy_AI_please_create_bundle_of_dynamite_with_20261127_texture.glb` | a bundle of dynamite |
| `Meshy_AI_please_make_a_pipe_bomb_fit_for_a_game_20261127_texture.glb` | a pipe bomb |
| `Meshy_AI_model_20261130_generate.glb` | an untitled model of 2026-11-30 |
| `Meshy_AI_model_20261130_image-to-3d-texture.glb` | an untitled model of 2026-11-30 |
| `Meshy_AI_model_20261130_image-to-3d-texture (1).glb` | an untitled model of 2026-11-30 |
