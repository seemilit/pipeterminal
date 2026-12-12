"""Persist Shell presentation preferences alongside application settings."""

from pathlib import Path
from weakref import WeakValueDictionary

from PySide6.QtCore import QObject, Signal

from common.settings.store import SettingsStore

FILE_PANEL_POSITIONS = {"left": "左侧", "right": "右侧", "top": "上方", "bottom": "下方"}


class ShellPreferences(QObject):
    file_panel_position_changed = Signal(str)
    _instances = WeakValueDictionary()

    @classmethod
    def for_path(cls, path: Path):
        path = path.resolve()
        preferences = cls._instances.get(path)
        if preferences is None:
            preferences = cls(path)
            cls._instances[path] = preferences
        return preferences

    def __init__(self, settings_path: Path):
        super().__init__()
        self.store = SettingsStore(settings_path)

    def read_file_panel_position(self) -> str:
        try:
            position = self.store.read_section("shell").get("file_panel_position")
        except (OSError, ValueError):
            return "bottom"
        return position if isinstance(position, str) and position in FILE_PANEL_POSITIONS else "bottom"

    def save_file_panel_position(self, position: str) -> None:
        if position not in FILE_PANEL_POSITIONS:
            raise ValueError(position)
        self.store.update_section("shell", {"file_panel_position": position})
        self.file_panel_position_changed.emit(position)

    def read_monitor_visible(self) -> bool:
        try:
            visible = self.store.read_section("shell").get("monitor_visible", True)
        except (OSError, ValueError):
            return True
        return visible if isinstance(visible, bool) else True

    def save_monitor_visible(self, visible: bool) -> None:
        self.store.update_section("shell", {"monitor_visible": visible})

    def read_terminal_mode(self) -> bool:
        try:
            focused = self.store.read_section("shell").get("terminal_mode", False)
        except (OSError, ValueError):
            return False
        return focused if isinstance(focused, bool) else False

    def save_terminal_mode(self, focused: bool) -> None:
        self.store.update_section("shell", {"terminal_mode": focused})
