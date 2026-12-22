#!/bin/zsh
set -eu
cd "${0:A:h}"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
if ! python3 -c 'import sys; sys.exit(sys.version_info < (3,11))' 2>/dev/null; then
    /usr/bin/osascript -e 'display alert "构建工具需要 Python 3.11 或更新版本" message "只想玩游戏可以直接下载 Mac DMG。自行构建请先安装 Python 3.11 或更新版本。"'
    exit 1
fi
exec python3 -u update_mac.py
