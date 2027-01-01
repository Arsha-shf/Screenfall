"""Tells Windows not to stretch our window on scaled displays."""

import ctypes
import sys


def make_dpi_aware() -> None:
    """Call this BEFORE creating any window."""
    if sys.platform != "win32":
        return
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)  # per monitor
    except (AttributeError, OSError):
        ctypes.windll.user32.SetProcessDPIAware()  # older Windows
