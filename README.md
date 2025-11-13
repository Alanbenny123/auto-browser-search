# Auto Browser Search

Automation snippets for blasting through long search lists in Microsoft Edge with PyAutoGUI.

## Features
- Drives a focused Edge tab via `autosearch`, typing each term from `searchstrings`, submitting it, and clearing the omnibar.
- Includes an alternate (commented) routine `auto_search_in_two_edge_windows` showing how to split work across two Edge windows if you want concurrent queues.
- Adjustable delay between submissions for throttling or rate limiting search traffic.

## Requirements
- Python 3.8+
- `pyautogui`

Install dependencies:

```bash
pip install pyautogui
```

## Running the single-window workflow
1. Open the Edge window you want to target and make sure its address bar is active.
2. Launch the script:
   ```bash
   python virus.py
   ```
3. Keep your hands off the keyboard/mouse while it runs—the script toggles back into Edge with `Alt+Tab`, writes each query, hits Enter, then resets the location bar with `Ctrl+L`.

## Customizing
- Edit `searchstrings` for your own keywords. The list can hold any number of entries.
- Tweak the `delay` argument in the `autosearch` call to slow down or speed up submissions (seconds).
- To experiment with the two-window flow, uncomment the block at the bottom of `virus.py`, adjust `search_strings_1` / `search_strings_2`, and call `auto_search_in_two_edge_windows`.

> **Heads-up:** PyAutoGUI sends raw keyboard events to the active OS window. Close the script or move the mouse to a corner (failsafe) if you need to stop it mid-run.
