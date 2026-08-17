<h1 align="center">ClipboardHistory</h1>

<p align="center">Polls the macOS text clipboard and keeps a rolling history; lets you re-copy any entry</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Polls the macOS text clipboard and keeps a rolling history; lets you re-copy any entry. Skips likely secrets so credentials aren't persisted. Stdlib only (pbpaste/pbcopy).

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="ClipboardHistory screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Requires [SwiftBar](https://github.com/swiftbar/SwiftBar) (or xbar). Clone the repo, symlink the plugin into your SwiftBar plugins folder, then refresh SwiftBar.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/ClipboardHistory.git
# use your SwiftBar plugins folder (set in SwiftBar → Preferences)
ln -sf "$PWD/ClipboardHistory/clipboardhistory.5s.py" "$HOME/Library/Application Support/SwiftBar/Plugins/clipboardhistory.5s.py"
```

## Usage

```bash
python3 clip_history.py poll        # capture current clipboard into history (called by the plugin)
python3 clip_history.py copy N      # re-copy history entry N to the clipboard
python3 clip_history.py list        # print history (debug)
python3 clip_history.py clear
python3 clip_history.py --about
```

## Requirements

- Python 3 (standard library only — no dependencies)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**ClipboardHistory** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
