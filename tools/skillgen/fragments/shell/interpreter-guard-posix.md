```bash
if [ ! -f nestiy-out/.nestiy_python ]; then
    NESTIY_BIN=$(which nestiy 2>/dev/null)
    if [ -n "$NESTIY_BIN" ]; then
        PYTHON=$(head -1 "$NESTIY_BIN" | tr -d '#!')
        case "$PYTHON" in *[!a-zA-Z0-9/_.@-]*) PYTHON="python3" ;; esac
    else
        PYTHON="python3"
    fi
    mkdir -p nestiy-out
    "$PYTHON" -c "import sys; open('nestiy-out/.nestiy_python', 'w', encoding='utf-8').write(sys.executable)"
fi
```
