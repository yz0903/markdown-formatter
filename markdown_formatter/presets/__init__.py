"""Preset configurations for the markdown formatter."""

from .definitions import (
    PRESETS,
    PRESET_META,
    get_available_presets,
    get_preset,
    register_all_rules,
)

__all__ = [
    "PRESETS",
    "PRESET_META",
    "get_available_presets",
    "get_preset",
    "register_all_rules",
]

# Backward compatibility alias
list_presets = get_available_presets
