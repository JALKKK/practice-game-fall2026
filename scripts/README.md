# Scripts

当前脚本位于 `scripts/pdf/`：

- `build-summary-pdf.py`：由 `docs/design/chapter-summary-and-flowcharts.md` 生成章节总结与流程图 PDF。
- `export-screenplay-pdf.py`：由 `docs/screenplay/compiled/condensed-v7.md` 生成剧本 PDF。

脚本从工作区根目录解析 `docs/` 和 `archive/`，运行环境需要 Python 3、ReportLab 和 pypdf。生成的中间文件写入 `archive/pdf-generation/working/`，正式 PDF 写入 `docs/pdf/`。
