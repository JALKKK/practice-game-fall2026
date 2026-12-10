#!/bin/sh
# This launcher uses only macOS's built-in browser opener.
game_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
exec /usr/bin/open "$game_dir/game.html"
