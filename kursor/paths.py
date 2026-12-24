"""Locate config.json and the source checkout across dev, installed, and exe modes."""
import os
import sys
from pathlib import Path


def is_frozen():
    return getattr(sys, "frozen", False)


def source_dir():
    """Parent directory of the kursor package (the source checkout)."""
    return Path(__file__).resolve().parent.parent


def is_source_checkout():
    return (source_dir() / "main.py").exists() and (source_dir() / "settings_ui.py").exists()


def user_config_dir():
    """A visible, writable folder for the config when installed via pip."""
    if sys.platform == "win32":
        return Path.home() / "Kursor"
    xdg = os.environ.get("XDG_CONFIG_HOME") or (Path.home() / ".config")
    return Path(xdg) / "kursor"


def base_dir():
    if is_frozen():
        return Path(sys.executable).resolve().parent
    if is_source_checkout():
        return source_dir()
    return user_config_dir()


BASE_DIR = base_dir()
CONFIG_PATH = BASE_DIR / "config.json"
