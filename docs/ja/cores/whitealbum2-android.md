---
title: WHITE ALBUM2（Leaf）
description: 手元のゲームデータを使って Leaf ネイティブコアの試作版を確認する方法。
---

# WHITE ALBUM2（Leaf）

候補のコア `whitealbum2-Android` は、エンジンの実験的なネイティブ C++ 実装を利用します。対象として確認した作品は『WHITE ALBUM2』本編と Special Contents です。デスクトップの試作版は ABI v3 コア、モバイルの試作版は単体プレイヤーを使用します。公式コアカタログへの登録はまだ行われていません。

本編は PAK ファイルが直接入ったディレクトリを選び、シナリオ設定の両項目を空にしてタイトル画面から開始します。確認済みの中国語版 Special Contents では、`script_cn.pak` が入ったディレクトリを選び、`entry_scene` を `4000`、`script_bank` を `script_cn` に設定します。アーカイブ名は頒布版によって異なります。ゲームデータは各自で用意してください。

macOS ARM64 の試作版で本編のタイトル画面から会話まで進行しました。Special Contents のシーン 4000 では 60 秒間のリプレイで VX 音声命令のエラー箇所を通過し、12 件の台詞と 10 回の音声開始を確認しました。Special Contents のタイトル画面から起動すると、現在も `T0010.tga` が見つからず停止します。全ルート、セーブとロード、実行中のフィルター切り替え、モバイル実機での動作は未検証です。

デスクトップの試作版でこの入力列を再現するには、ShinkiEMU のリポジトリ直下で次のコマンドを実行します。`CORE` にコアパッケージ、`GAME` に展開済みのゲームディレクトリを指定してください。

```sh
python3 Fixtures/Leaf/voice-replay.py > replay.json
shinki-emu-headless run --core "$CORE" --game-dir "$GAME" --configuration Fixtures/Leaf/special-4000.json --script replay.json --frames 3600 --output leaf-replay
```

[上流エンジン](https://github.com/dorakyuraduang/whitealbum2-Android) · [アダプターのソース](https://github.com/KeepingRunning/whitealbum2-Android/tree/shinki-leaf/shinki)
