"""Entry point for running Kursor from a source checkout.

The implementation lives in the ``kursor`` package so the project can also be
installed with ``pip install .`` and launched with ``kursor``.
"""
from kursor.cli import main
from kursor.controller import CONFIG_PATH, load_config, resolve_vk

if __name__ == "__main__":
    main()
