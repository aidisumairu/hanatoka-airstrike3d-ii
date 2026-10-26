# AirStrike 3D II on Hanatoka Engine

**Powered by [Hanatoka Engine](https://github.com/aidisumairu/hanatoka-engine)**

A native rebuild of DivoGames' **AirStrike 3D II** on [Hanatoka Engine](https://github.com/aidisumairu/hanatoka-engine),
from the reverse engineering of the original. **Nothing of the game is in this repo**: you need your own copy of the
full version.

## The game

AirStrike 3D II is a top-down helicopter shoot 'em up by DivoGames (2003–2007, v2.51), the sequel to AirStrike 3D on
the same engine (its Direct3D 8 branch). It has 18 missions with the pilot's radio talk, comic intros and endings, and
co-op for two players. It was the first game rebuilt on Hanatoka.

Supported (identified by the SHA-1 of the data archives): **2.51**, and **2.51 from another data release** (other
`pak1` / `pak2`). The setup also needs the executable `AirStrike3D II.exe` (2.51, SHA-1 `2a079c4a…`), whose texts (the
radio talk, the information pages, the game's end) are read from it.

## Where it stands (2026-10-25)

Played on the engine's AirStrike module: the levels with the 3D pass, HUD, sound effects and MO3 music; all its menus
(main, start game, Choose Helicopter with its 3D preview, Options with Configure Controls in three tabs, pause,
Mission Complete, Game Over, top scores, the name entry, information, credits), the radio talk, the game's end and
the loading comics. Input: keyboard, mouse, gamepads (360° movement, Trigger Fire Rate), each player on their own
device. Enhancements in Options: the FPS limit, Mirrored Panels and the renderer (Direct3D 12 / 11, OpenGL, Vulkan).
Still to come: checks against the original, widescreen, packages. The engine's
[TASKS.md](https://github.com/aidisumairu/hanatoka-engine/blob/main/TASKS.md) and this repo's TASKS.md have the
milestones.

## Build and run

Hanatoka Engine is a git submodule (`hanatoka/`), which has libhanahanu as its own submodule. After cloning, run
`git submodule update --init --recursive`. Without it, the sibling checkout `../hanatoka-engine` is used.

    cmake --preset msvc
    cmake --build --preset msvc-debug
    build/msvc/bin/Debug/airstrike3d-ii.exe

The player package, a zip in `build/msvc/package/` (the executable, the Direct3D 12 runtime in `D3D12\`, LICENSE.txt
and THIRD_PARTY_NOTICES.txt; nothing of the game):

    cmake --build --preset msvc-release
    cpack --config build/msvc/CPackConfig.cmake -C Release

On Linux (CMake 4.2+, with `appimagetool` and `patchelf` on the PATH) the same makes an AppImage in
`build/linux/package/`:

    cmake --preset linux && cmake --build --preset linux-release
    cpack --config build/linux/CPackConfig.cmake -C Release

**The first start** asks for your game: the folder it is installed in, or a zip of that folder (or drop either on the
window). Hanatoka checks the version and copies the game's `data` folder into its own user folder
(`%APPDATA%\Hanatoka\airstrike3d-ii`, or `user\` next to the executable with `-portable`), then plays from that copy.
Later starts play straight away. Options: `-setup=<folder or zip>` sets the data up again, `-dev` opens the developer
mode.

## Credits

This rebuild is by **aidisumairu**. **AirStrike 3D II** is by **DivoGames** (project leader: Dmitry Zakharov;
programming: Anton Petrov; 3D modelling and level design: Evgeny Yakhin, Anton Vakhlachev; 2D art and texturing: Ilya
Borisov; additional art: Evgeny Khlunev; music: Alexander Khomutovskiy; sound effects: Konstantin Elgazin, as the
game's credits list them). The game, its name and its data belong to their owners. This project is not affiliated
with or endorsed by them, and contains none of their files.

Third-party code comes with the engine: SDL3 (zlib license), Dear ImGui (MIT), libopenmpt (BSD-3-Clause, with minimp3
and stb_vorbis) for the music, zlib (zlib license), the Vulkan headers (Apache-2.0 or MIT), VulkanMemoryAllocator and
D3D12MemoryAllocator (MIT), the DirectX 12 Agility SDK (Microsoft's license), and libhanahanu (MIT). Versions and
links: [the engine's README](https://github.com/aidisumairu/hanatoka-engine#credits).

## License

MIT, by aidisumairu ([LICENSE](LICENSE)).
