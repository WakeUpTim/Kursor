# Kursor

[English](README.md) | [ภาษาไทย](README.th.md)

A Windows keyboard-to-mouse controller with a settings UI. Hold an activation key and use your keyboard to move the cursor, click, and scroll — the control keys are swallowed so they aren't typed into other apps.

## Requirements

- Windows 10/11 (the controller uses a Windows low-level keyboard hook)
- Python 3.10+ (tested on 3.14)

## Install from a terminal

In a virtual environment (recommended):

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install .
kursor
```

`pip install .` installs the `kursor` command along with `pynput`, `pystray`, and `pillow`. If you're offline and the build tools are already in the venv, use `.venv\Scripts\python -m pip install --no-build-isolation .`.

To install globally for your user instead: `python -m pip install --user .` (make sure `%APPDATA%\Python\Python3xx\Scripts` is on your PATH).

### Running from a source checkout

```powershell
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python main.py
```

This opens the **Kursor settings** window and automatically starts the controller. Changes take effect after clicking **Save & start**.

To run the headless controller by itself (useful for debugging startup errors):

```powershell
kursor --controller
# or, from a source checkout:
.venv\Scripts\python main.py --controller
```

`python -m kursor` also opens the settings UI.

## Default controls

| Action | Key |
| --- | --- |
| Activate (hold) | Right Alt |
| Emergency stop | End |
| Move up / down / left / right | I / K / J / L |
| Left click / right click | N / M |
| Scroll up / down | P / `;` |

All keys can be changed in the UI. Click a key button, then press the new key; conflicts swap the two bindings automatically. Presets (IJKL, WASD, Vim HJKL, Arrow keys) and custom named layouts are supported.

## Settings (`config.json`)

Where `config.json` lives depends on how you run Kursor:

- Installed with `pip install .`: `%USERPROFILE%\Kursor\config.json` (a normal visible folder in your home directory)
- Built exe (`dist/main.exe`): in the same folder as `main.exe`
- Source checkout: beside `main.py`

The settings UI shows the exact path and has a **Show config file** button that opens the folder with `config.json` selected. The file is created with defaults if it doesn't exist.

| Field | Meaning |
| --- | --- |
| `activation_key`, `emergency_stop_key` | Hold-to-activate key and stop key |
| `movement_keys` | `up`, `down`, `left`, `right` key names |
| `left_click_key`, `right_click_key` | Mouse button keys |
| `scroll_up_key`, `scroll_down_key` | Scroll keys |
| `speed` | Top cursor speed (px/sec) |
| `acceleration`, `direction_change_braking` | Rate of speed-up and braking / direction reversal |
| `inertia_enabled`, `inertia_deceleration` | Optional glide-to-stop and its deceleration rate |
| `diagonal_normalization` | Keep diagonal speed equal to straight speed |
| `scroll_speed`, `scroll_interval` | Lines per scroll step and seconds between steps |
| `debug` | Print key block/pass-through decisions (only visible in a terminal) |

Supported key names: `a`–`z`, `0`–`9`, `; = , - . / \` [ \ ] '`, `backspace`, `tab`, `enter`, `esc`, `space`, `page_up`, `page_down`, `end`, `home`, arrow keys, `insert`, `delete`, `caps_lock`, `cmd`/`cmd_l`/`cmd_r`, `menu`, `shift_l`/`shift_r`, `ctrl_l`/`ctrl_r`, `alt_l`/`alt_r`, and `f1`–`f24`.

## System tray

**Minimize to tray** uses `pystray` and `pillow` (installed automatically by `pip install .` and listed in `requirements.txt`).

## Build a standalone executable

```powershell
.venv\Scripts\python -m PyInstaller --noconfirm main.spec
```

`dist/main.exe` is a one-file build. Ship it together with `config.json` in the same folder — `config.json` is read from (and written to) the directory containing the executable, and is created with defaults if absent.

## Troubleshooting

- **"The controller stopped right after starting"**: the UI hides controller output. Run `kursor --controller` (or `.venv\Scripts\python main.py --controller`) in a terminal to see the actual error.
- **Keys aren't blocked / activation doesn't work**: make sure no other tool is also hooking the keyboard, and check that all control keys are distinct.
- **This version only runs on Windows**: the controller explicitly requires `win32` for `WH_KEYBOARD_LL`.
- **Uninstall**: `.venv\Scripts\python -m pip uninstall kursor`; optionally delete `%USERPROFILE%\Kursor`.
