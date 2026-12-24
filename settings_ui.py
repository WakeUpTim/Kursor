"""Compatibility shim for the settings UI; see ``kursor.settings_ui``."""
from kursor.settings_ui import (
    BASE_DIR,
    CONFIG_PATH,
    MAIN_PATH,
    SettingsApp,
    VALID_KEYS,
    load_settings,
    main,
    write_config,
)

if __name__ == "__main__":
    main()
