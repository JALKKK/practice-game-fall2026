# 大实践

《大实践》视觉小说原型及配套文档、素材和工具的统一工作区。

## 快速开始

- macOS：双击根目录 `launch-game.command`，通过本地服务打开已构建的游戏。
- 便携版：直接打开 `game/vn-greybox/release/great-practice-portable/game.html`。
- 开发主工程：[`game/vn-greybox`](game/vn-greybox)，入口说明见其 [README](game/vn-greybox/README.md)。

根目录启动器依赖 Python 3 和 `game/vn-greybox/dist/`，适合保持现有 localhost 存档。便携版适用于文件传输，两者使用不同的浏览器存储，不要混用。

## 目录

```text
大实践/
├── game/
│   └── vn-greybox/                 当前主游戏工程
├── docs/
│   ├── design/                     游戏设计、流程与 UI 规范
│   ├── screenplay/
│   │   ├── chapters/               当前分章剧本
│   │   └── compiled/               当前完整稿与精简 V7
│   ├── asset-notes/                原图与运行素材对照
│   └── pdf/                        正式 PDF 成品
├── assets/
│   ├── source/
│   │   ├── characters/             人物原图
│   │   ├── scenes/                 场景与结局原图
│   │   └── hearing-cards/          听证题图与指标图
│   └── thumbnails/                 素材缩略总览
├── tools/
│   ├── hearing-demo/               独立听证演示
│   ├── simple-flow/                简化流程页面
│   ├── story-editor/               当前流程编辑器
│   └── launcher/                   本地服务启动器
├── scripts/
│   └── pdf/                        PDF 生成与校对脚本
├── archive/
│   ├── game-snapshots/             旧工程快照和历史版本
│   ├── legacy-builds/              旧便携构建
│   ├── legacy-tools/               旧流程编辑器
│   ├── pdf-generation/             PDF 中间文件和校对截图
│   ├── migration-records/          历次文件迁移记录
│   └── empty-repositories/         已确认无内容的旧 Git 脚手架
└── external-documents/             与本游戏无关或需隔离的文档
```

## 文档入口

- 当前剧情精简稿：[`condensed-v7.md`](docs/screenplay/compiled/condensed-v7.md)
- 完整整理稿：[`complete-edition.md`](docs/screenplay/compiled/complete-edition.md)
- 游戏设计与流程图：[`chapter-summary-and-flowcharts.md`](docs/design/chapter-summary-and-flowcharts.md)
- UI 设计规范：[`tucson-prologue-ui-spec.md`](docs/design/tucson-prologue-ui-spec.md)
- 素材需求对照：[`asset-requirements.md`](docs/asset-notes/asset-requirements.md)
- 历史验证与整理记录，见主工程的 `docs/`。

## 工具入口

- 当前流程编辑器：[`tools/story-editor/index.html`](tools/story-editor/index.html)
- 独立听证演示：[`tools/hearing-demo/dist/index.html`](tools/hearing-demo/dist/index.html)
- 简化流程页面：[`tools/simple-flow/dist/index.html`](tools/simple-flow/dist/index.html)

## 归档与隔离

`archive/` 保存旧剧本、旧构建、历史 Git 快照和 PDF 校对产物。无法确认用途但可能需要回看的内容均在此保留，不参与当前游戏运行。

`external-documents/` 集中存放与游戏无直接关系的材料，其中可能包含付款授权等私人信息。该目录已排除在版本管理之外，不应随游戏包分发。

## 修改流程

1. 游戏代码只在 `game/vn-greybox` 内修改，并遵循其 `AGENTS.md`。
2. 当前剧本文档放入 `docs/screenplay/`，旧版本放入 `archive/`。
3. 新原图放入 `assets/source/` 对应分类，不覆盖运行中的 WebP。
4. 构建脚本放入 `scripts/`，开发辅助工具放入 `tools/`。
5. 移动文件后检查 README、设计文档、HTML 链接和启动脚本。
