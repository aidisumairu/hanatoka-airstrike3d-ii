# AirStrike 3D II on Hanatoka Engine — tasks

Milestones of this game; the engine's (the AirStrike module, the core) are in the engine's TASKS.md
(`hanatoka/TASKS.md`), whose H4 – H7 these follow. This game comes first (the first playable level is this game's).

Supported: 2.51, and its other data release under the same version (different `pak1` / `pak2`: the player and end-of-level scripts); 20 levels.

## G0 — Repo (2026-10-19)
- [x] The repo: CMake on the engine (`hanatoka` submodule), the title's description, its supported versions by their
      archives' SHA-1, README, CLAUDE.md, MIT license (aidisumairu)
- [x] The first start: the game folder chosen, identified, mounted; a stand-in picture (engine H2)

## G1 — First playable level (engine H4)
- [ ] The level runs as the original: entities, scripts, the player's helicopter, weapons, enemies, collision, scoring
- [ ] Drawn and heard as the original: terrain, models, effects, HUD, sound effects, music
- [ ] Checked against the original in Windows Sandbox (input recordings, state captures, screenshots)

## G2 — The whole game (engine H5)
- [ ] Every level, the bosses, the menus as the original draws them, the saves and high scores (`game.bin`)
- [ ] Its differences from the other two games (as data or in this repo)

## G3 — Enhancements (engine H6; each off by default, in the game's own options menus)
- [ ] Widescreen without a stretched UI, the display's resolution, higher frame rates, gamepads and rebinding

## G4 — Releases (engine H7)
- [ ] Packages for Windows, then Linux and Android; the player points them at their installed copy

## Notes
- The first playable level: mission 1 (`maps\level1_tutor.hsc`): 465 objects, 155 scripts, 66 built-ins reached (engine CHECKPOINT.md)
- The other data release's differences checked level by level
