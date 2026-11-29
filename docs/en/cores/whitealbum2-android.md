---
title: White Album 2 (Leaf)
description: Reproduce the Leaf native adapter trial with an existing White Album 2 installation.
---

# White Album 2 (Leaf)

The proposed `whitealbum2-Android` adapter uses the engine’s experimental native C++ implementation. The investigation covers *White Album 2* and *Special Contents*. The downloadable trial uses a desktop ABI v3 core or a standalone mobile player. The official core catalog does not yet contain this adapter.

For the main game, select the directory directly containing its PAK archives. Leave both scenario settings empty to use the title screen. For the tested Chinese Special Contents installation, choose the directory containing `script_cn.pak`, set `entry_scene` to `4000` and `script_bank` to `script_cn`. Other distributions can have different archives. Game files must be supplied by the player.

The macOS ARM64 trial reached dialogue from the main title screen. A 60-second replay of Special Contents scene 4000 advanced past the failing VX voice command and observed 12 dialogue messages and 10 voice starts. The full Special Contents title path still requested a missing `T0010.tga`. Full routes, save round trips, live filter switching and mobile device playback remain unverified.

To reproduce the Special Contents input sequence with a desktop trial core, run these commands from the ShinkiEMU repository. Set `CORE` to the matching core package and `GAME` to your extracted game directory.

```sh
python3 Fixtures/Leaf/voice-replay.py > replay.json
shinki-emu-headless run --core "$CORE" --game-dir "$GAME" --configuration Fixtures/Leaf/special-4000.json --script replay.json --frames 3600 --output leaf-replay
```

[Upstream engine](https://github.com/dorakyuraduang/whitealbum2-Android) · [Adapter source](https://github.com/KeepingRunning/whitealbum2-Android/tree/shinki-leaf/shinki)
