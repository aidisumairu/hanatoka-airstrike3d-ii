# AirStrike 3D II on Hanatoka Engine

The game repo for AirStrike 3D II: its supported versions (data-file SHA-1s), differences, enhancements and packaging;
the engine and the AirStrike module are in hanatoka-engine (`E:\Code\hanatoka-engine`): read its CHECKPOINT.md first,
it holds the standing rules and the next steps.

- Never commit or distribute the game's files or anything generated from them; the player's installed copy is the only
  source.
- Don't commit unless asked; give the commit message at the end of a session.
- MIT; credit the user as "aidisumairu".
- Milestones: TASKS.md (keep it up to date). The engine is the `hanatoka` submodule: after engine commits, move it
  forward with `git -C hanatoka pull` (or `git submodule update --remote`) and commit the new pointer here.
