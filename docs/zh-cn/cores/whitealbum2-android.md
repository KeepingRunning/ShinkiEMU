---
title: 白色相簿 2（Leaf）
description: 使用自己的游戏文件复现 Leaf 原生核心试玩。
---

# 白色相簿 2（Leaf）

候选核心 `whitealbum2-Android` 使用引擎的实验性原生 C++ 实现。已试验的作品包括《白色相簿 2》本篇和 Special Contents。电脑版试玩使用 ABI v3 核心，移动版试玩使用独立播放器。正式核心目录尚未收录这项适配。

本篇选择直接包含 PAK 文件的目录，两项场景设置留空，从标题画面启动。对于已测试的中文 Special Contents 发行版，选择含 `script_cn.pak` 的目录，将 `entry_scene` 设为 `4000`、`script_bank` 设为 `script_cn`。其他发行版的归档名称可能不同。游戏文件由玩家自行提供。

macOS ARM64 试玩已从本篇标题进入对白。Special Contents 场景 4000 的 60 秒回放越过了 VX 配音指令的旧报错点，记录到 12 条对白及 10 次语音启动。Special Contents 的完整标题流程仍会请求缺失的 `T0010.tga`。全剧情、存档往返、运行中切换滤镜和移动真机运行尚未验证。

在 ShinkiEMU 仓库根目录运行以下命令，可使用桌面试玩核心复现上述输入。将 `CORE` 指向对应的核心包，`GAME` 指向解压后的游戏目录。

```sh
python3 Fixtures/Leaf/voice-replay.py > replay.json
shinki-emu-headless run --core "$CORE" --game-dir "$GAME" --configuration Fixtures/Leaf/special-4000.json --script replay.json --frames 3600 --output leaf-replay
```

[上游引擎](https://github.com/dorakyuraduang/whitealbum2-Android) · [适配源码](https://github.com/KeepingRunning/whitealbum2-Android/tree/shinki-leaf/shinki)
