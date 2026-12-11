#!/usr/bin/env python3
# <xbar.title>ClipboardHistory</xbar.title>
# <xbar.version>1.0</xbar.version>
# <xbar.author>Sudarshan</xbar.author>
# <xbar.desc>Menu-bar clipboard history; click an entry to re-copy it. Skips likely secrets.</xbar.desc>
# <xbar.dependencies>python3</xbar.dependencies>
"""ClipboardHistory — SwiftBar/xbar plugin. Polls on each refresh, lists entries, click to re-copy."""
import os
import sys
import json
import subprocess
from pathlib import Path

HELPER = os.path.join(os.path.dirname(os.path.realpath(__file__)), "clip_history.py")
PY = sys.executable or "/usr/bin/python3"
HIST = Path.home() / "Library" / "Application Support" / "ClipboardHistory" / "history.json"

sys.path.insert(0, os.path.dirname(HELPER))
from clip_history import key  # noqa: E402  same id the helper's `copy` matches on


def esc(s: str) -> str:
    # one-line, SwiftBar-safe (| and newlines break menu lines)
    return s.replace("\n", " ").replace("\r", " ").replace("|", "¦").strip()


# capture current clipboard before rendering
subprocess.run([PY, HELPER, "poll"], check=False)

try:
    items = json.loads(HIST.read_text())
except Exception:
    items = []

print("📋")
print("---")
if not items:
    print("Clipboard history empty")
for x in items:
    label = esc(x)
    if len(label) > 50:
        label = label[:50] + "…"
    print(f"{label} | shell={PY} param1={HELPER} param2=copy param3={key(x)} terminal=false refresh=true")
print("---")
print(f"Clear history | shell={PY} param1={HELPER} param2=clear terminal=false refresh=true")
print("About ClipboardHistory")
print("-- Version: 1.0")
print("-- Author: Sudarshan Chaudhari")
print("-- Company: SudarshanTechLabs")
print("-- © 2026 SudarshanTechLabs. All rights reserved.")
print("-- sunny.sudarshan@gmail.com | href=mailto:sunny.sudarshan@gmail.com")
print("Refresh | refresh=true")
