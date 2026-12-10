"""用本地 HTTP 服务打开已有游戏构建；仅依赖 Python 3 标准库。"""
import argparse
import errno
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description="打开《大实践》本地游戏")
    parser.add_argument("--no-browser", action="store_true", help="只启动服务")
    args = parser.parse_args()
    game = Path(__file__).resolve().parents[2] / "game" / "vn-greybox" / "dist"
    if not (game / "index.html").is_file():
        print("找不到游戏运行文件：" + str(game), file=sys.stderr)
        print("请在 vn-greybox 工程中运行 npm run build 后重试。", file=sys.stderr)
        return 1

    handler = partial(SimpleHTTPRequestHandler, directory=str(game))
    try:
        server = ThreadingHTTPServer(("127.0.0.1", 5173), handler)
    except OSError as error:
        if error.errno != errno.EADDRINUSE:
            raise
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)

    url = "http://127.0.0.1:{}/".format(server.server_port)
    print("《大实践》游戏已启动。", flush=True)
    print("游戏地址：" + url, flush=True)
    print("游玩时请保留此终端窗口；结束后按 Control + C 停止服务。", flush=True)
    print("此入口运行 dist 中的已构建版本。修改源码后请重新构建。", flush=True)
    with server:
        if not args.no_browser:
            try:
                subprocess.run(["/usr/bin/open", url], check=True)
            except (OSError, subprocess.CalledProcessError):
                print("请手动在浏览器打开上方游戏地址。", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\n游戏服务已停止。", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
