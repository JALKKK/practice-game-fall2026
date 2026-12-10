#!/bin/zsh
# 在 Finder 中双击此文件，即可启动本地游戏并打开浏览器。
ROOT="${0:A:h}"
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
cd "$ROOT" || exit 1
if ! command -v python3 >/dev/null 2>&1; then
  print '未找到 Python 3。请安装后重新打开此入口。'
  read '?按回车关闭窗口。'
  exit 1
fi
python3 "$ROOT/tools/launcher/open-game-server.py" "$@"
result=$?
if [[ $result -ne 0 && $result -ne 130 ]]; then
  print '启动未完成，请查看上方提示。'
  read '?按回车关闭窗口。'
fi
exit $result
