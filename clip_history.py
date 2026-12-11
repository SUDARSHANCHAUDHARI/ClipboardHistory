#!/usr/bin/env python3
"""
clip_history.py — ClipboardHistory helper (SudarshanTechLabs)

Polls the macOS text clipboard and keeps a rolling history; lets you re-copy any entry.
Skips likely secrets so credentials aren't persisted, including anything a password manager marks
concealed/transient on the pasteboard. Stdlib only (pbpaste/pbcopy, osascript for pasteboard types).

Usage:
  python3 clip_history.py poll        # capture current clipboard into history (called by the plugin)
  python3 clip_history.py copy ID     # re-copy the history entry with this ID (shown by `list`)
  python3 clip_history.py list        # print history (debug)
  python3 clip_history.py clear
  python3 clip_history.py --about

History file: ~/Library/Application Support/ClipboardHistory/history.json  (plain text — see README)
"""
import re
import sys
import hashlib
import json
import subprocess
from pathlib import Path

STORE = Path.home() / "Library" / "Application Support" / "ClipboardHistory"
HIST = STORE / "history.json"
MAX = 30

ABOUT = ("\n  ClipboardHistory v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")

SECRET = re.compile(r'((AKIA|ASIA)[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|'
                    r'sk-[A-Za-z0-9\-]{20,}|(sk|rk)_(live|test)_[A-Za-z0-9]{10,}|xox[abpr]-[A-Za-z0-9\-]{10,}|'
                    r'eyJ[A-Za-z0-9_\-]{5,}\.[A-Za-z0-9_\-]{5,}\.[A-Za-z0-9_\-]+|'
                    r'-----BEGIN|AIza[0-9A-Za-z\-_]{20,}|password|secret|api[_-]?key)', re.I)
# nspasteboard.org markers set by password managers (1Password, Bitwarden) on copied secrets
SKIP_TYPES = {"org.nspasteboard.ConcealedType", "org.nspasteboard.TransientType"}
PB_TYPES_JS = 'ObjC.import("AppKit"); ObjC.deepUnwrap($.NSPasteboard.generalPasteboard.types).join("\\n")'


def key(text: str) -> str:
    # stable id for a menu item: the index shifts on every poll, the text hash does not
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def load() -> list:
    try:
        return json.loads(HIST.read_text())
    except (OSError, json.JSONDecodeError):
        return []


def save(items: list):
    STORE.mkdir(parents=True, exist_ok=True)
    HIST.write_text(json.dumps(items[:MAX]), encoding="utf-8")


def pbpaste() -> str:
    try:
        return subprocess.run(["pbpaste"], capture_output=True, text=True, timeout=5).stdout
    except (OSError, subprocess.TimeoutExpired):
        return ""


def pb_types() -> set:
    try:
        out = subprocess.run(["osascript", "-l", "JavaScript", "-e", PB_TYPES_JS],
                             capture_output=True, text=True, timeout=5).stdout
    except (OSError, subprocess.TimeoutExpired):
        return set()
    return set(out.split())


def pbcopy(text: str):
    try:
        subprocess.run(["pbcopy"], input=text, text=True, timeout=5)
    except (OSError, subprocess.TimeoutExpired):
        pass


def poll():
    cur = pbpaste()
    if not cur.strip() or len(cur) > 20000 or SECRET.search(cur) or pb_types() & SKIP_TYPES:
        return
    items = load()
    if items and items[0] == cur:
        return
    items = [cur] + [x for x in items if x != cur]
    save(items)


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "poll"
    if arg == "--about":
        print(ABOUT)
    elif arg == "poll":
        poll()
    elif arg == "list":
        for x in load():
            print(f"{key(x)}: {x[:60]!r}")
    elif arg == "clear":
        save([])
    elif arg == "copy" and len(sys.argv) > 2:
        match = next((x for x in load() if key(x) == sys.argv[2]), None)
        if match is None:
            sys.exit(f"no history entry with id {sys.argv[2]}")
        pbcopy(match)
    else:
        print("usage: clip_history.py poll|copy ID|list|clear|--about")


if __name__ == "__main__":
    main()
