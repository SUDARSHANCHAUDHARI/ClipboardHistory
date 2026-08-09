# ClipboardHistory

Menu-bar clipboard history (SwiftBar/xbar plugin + helper). Polls the text clipboard on each
refresh (5s), keeps the last 30 entries, click one to re-copy it. Stdlib only (pbpaste/pbcopy).

## Privacy
History is stored **plaintext** at `~/Library/Application Support/ClipboardHistory/history.json`.
Entries matching common secret patterns (API keys, tokens, `password`, PEM headers) are **skipped**,
but this is best-effort — don't treat the file as safe for real secrets. "Clear history" wipes it.

## Install (SwiftBar)
```bash
ln -sf "$PWD/clipboardhistory.5s.py" \
  "$HOME/SUDARSHAN_CODE/sudarshan_repos/Config/AILaunchers/cockpit/plugins/clipboardhistory.5s.py"
```
Only `clipboardhistory.5s.py` goes in the plugin dir; it calls `clip_history.py`.

## Use
- 📋 → last 30 copies (newest first). Click one → re-copied to clipboard.
- Clear history.

CLI: `python3 clip_history.py poll|copy N|list|clear|--about`
