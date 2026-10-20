# AirStrike 3D II on Hanatoka Engine

A native rebuild of DivoGames' **AirStrike 3D II** on [Hanatoka Engine](https://github.com/aidisumairu/hanatoka-engine), from the reverse
engineering of the original. **Nothing of the game is in this repo**: you need your own installed copy (a full
version); the game's files are read from its folder at run time.

Status: H2 (the engine skeleton): the first start finds and identifies your game folder and mounts its archives; the
game itself follows (the engine's TASKS.md).

## Build

Hanatoka Engine is a git submodule (`hanatoka/`, https://github.com/aidisumairu/hanatoka-engine); after cloning:
`git submodule update --init --recursive` (the engine has libhanahanu as its own submodule). Without it, the sibling checkout `../hanatoka-engine` is used. Milestones: TASKS.md.

    cmake --preset msvc
    cmake --build --preset msvc-debug
    build/msvc/bin/Debug/airstrike3d-ii.exe

At the first start, choose the folder the game is installed in (or drop it on the window); it is remembered.
`-gamefolder=<folder>` uses a folder for one run, `-dev` the developer mode.

## License

MIT, by aidisumairu (LICENSE). AirStrike 3D II is DivoGames'; this project contains none of its files.
