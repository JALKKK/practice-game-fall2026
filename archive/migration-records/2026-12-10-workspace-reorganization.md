# 2026-12-10 Workspace Reorganization

## Scope

本次重组针对根目录中除 `vn-greybox` 内部代码外的文档、素材、工具、归档和启动入口。游戏源码内容未在此次外层迁移中修改。

## Top-Level Moves

| Previous | Current |
| --- | --- |
| `00_文件说明.md` | `README.md` |
| `00_打开游戏.command` | `launch-game.command` |
| `01_文档/` | `docs/` |
| `02_游戏工程/` | `game/` |
| `03_美术素材/` | `assets/` |
| `99_归档/` | `archive/` |
| `02_游戏工程.zip` | `archive/game-snapshots/game-project-legacy-full.zip` |

## Document Moves

- Current screenplay: `docs/screenplay/`.
- Historical screenplay V1–V6 and Chapter 3 V0.5–V0.6: `archive/screenplay-legacy/`.
- Design, UI and flowchart documents: `docs/design/`.
- Formal PDFs: `docs/pdf/`.
- Asset requirements: `docs/asset-notes/asset-requirements.md`.
- Unrelated manifestation research: `external-documents/manifestation-essay/`.
- Payment authorization: `external-documents/payment/`.

## Asset Moves

- Source images: `assets/source/`.
- Characters: `assets/source/characters/`.
- Scenes and endings: `assets/source/scenes/`.
- Hearing cards: `assets/source/hearing-cards/`.
- Contact sheets: `assets/thumbnails/`.
- Original image pixels and formats were retained.

## Tool and Archive Moves

- Current flow editor: `tools/story-editor/index.html`.
- Hearing demo: `tools/hearing-demo/`.
- Simplified flow page: `tools/simple-flow/`.
- Local server launcher: `tools/launcher/open-game-server.py`.
- PDF scripts: `scripts/pdf/`.
- Previous flow editor versions: `archive/legacy-tools/`.
- Old portable build: `archive/legacy-builds/portable-2026-12-10/`.
- Historical Git project and source packages: `archive/game-snapshots/`.
- Generated PDF renders and working files: `archive/pdf-generation/`.

## Removed

- Operating-system `.DS_Store` metadata.
- Empty root `.openai/` directory.
- Obsolete Vite preview metadata under `99_归档/旧预览缓存/`.
- Broken documentation symlinks that pointed to paths renamed during the greybox refactor.

No source image, screenplay, PDF, historical project snapshot, or external document was deleted.
