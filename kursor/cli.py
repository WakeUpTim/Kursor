"""Command-line entry point for Kursor."""
import json
import sys

from . import settings_ui
from .controller import main as run_controller


def main(argv=None):
    args = sys.argv[1:] if argv is None else list(argv)
    if "--controller" in args:
        try:
            run_controller()
        except (OSError, ValueError, json.JSONDecodeError) as error:
            print(f"Startup or configuration error: {error}")
    else:
        settings_ui.main()
