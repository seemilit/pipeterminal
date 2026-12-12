"""Highlight log metadata and recognize errors for navigation."""

import re

from PySide6.QtCore import QEvent
from basic.theme.manager import get_manager
from PySide6.QtGui import QColor, QPalette, QSyntaxHighlighter, QTextCharFormat


_MILLIS_TIMESTAMP = r"\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2}(?:[.,]\d+)?"
TIMESTAMP_PREFIX = re.compile(r"^\[\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{3}\] ?", re.MULTILINE)
_LEVEL = re.compile(
    rf"[ \t]*(?:\[?{_MILLIS_TIMESTAMP}\]?[ \t]+)?"
    r"(?:\[[^\]\n]+\][ \t]+)*?"
    r"\[?(?P<level>TRACE|DEBUG|INFO|WARN(?:ING)?|ERROR|FATAL|CRITICAL)\]?(?=\s|:|$)",
    re.IGNORECASE,
)
_EXCEPTION = re.compile(
    r"\s*(?:Caused by:\s*|Suppressed:\s*|Exception in thread \"[^\"]+\"\s+)?"
    r"(?P<type>(?:[\w$]+\.)*[\w$]*(?:Exception|Error))(?=\s*:|\s*$)"
)
_ERROR_LEVELS = {"ERROR", "FATAL", "CRITICAL"}
_EVENT_TAG = re.compile(r"\[(?:connection|target|directory|shell-init|error|task|stdout|stderr)\](?=\s|$)", re.IGNORECASE)
_OUTPUT_TIME = re.compile(rf"\[?(?P<time>{_MILLIS_TIMESTAMP})\]?(?=\s|$)")
_STACK_FRAME = re.compile(r"\s*(?:at\s+[\w.$/<>-]+\([^)]*\)|\.\.\. \d+ more)\s*$")

# Foreground, optional badge background. Keep the log message itself in the viewer's palette.
_LIGHT = {
    "time": ("#536278", None), "source": ("#6b4a94", None), "stack": ("#59687e", None),
    "info": ("#155c88", "#e1f1fb"), "warn": ("#7c4100", "#ffedc7"),
    "error": ("#a1162f", "#fde3e8"), "debug": ("#4c5f72", "#eaf0f5"),
}
_DARK = {
    "time": ("#b7c7dc", None), "source": ("#c4a7ed", None), "stack": ("#a2b0c3", None),
    "info": ("#a4d9fb", "#173a53"), "warn": ("#ffdb92", "#52381c"),
    "error": ("#ffb9c8", "#582637"), "debug": ("#b9c8d9", "#293747"),
}


def log_palette(mode, preferences):
    defaults = _DARK if mode == "dark" else _LIGHT
    overrides = preferences.get(mode)
    result = defaults.copy()
    if isinstance(overrides, dict):
        for role, color in overrides.items():
            if role in defaults and isinstance(color, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", color):
                result[role] = (color, defaults[role][1])
    return result


def error_line(line):
    timestamp = TIMESTAMP_PREFIX.match(line)
    start = timestamp.end() if timestamp else 0
    level = _LEVEL.match(line, start)
    return bool((level is not None and level["level"].upper() in _ERROR_LEVELS)
                or _EXCEPTION.match(line, start))


class LogHighlighter(QSyntaxHighlighter):
    def __init__(self, viewer):
        super().__init__(viewer.document())
        self._viewer = viewer
        self._dark = None
        self._formats = {}
        try:
            self._manager = get_manager()
        except RuntimeError:
            self._manager = None
        if self._manager is not None:
            self._manager.log_colors_changed.connect(self.refresh_colors)
        viewer.installEventFilter(self)

    def refresh_colors(self):
        self._dark = None
        self.rehighlight()

    def eventFilter(self, target, event):
        if target is self._viewer and event.type() == QEvent.Type.PaletteChange:
            self.refresh_colors()
        return super().eventFilter(target, event)

    def highlightBlock(self, line):
        dark = self._viewer.palette().color(QPalette.ColorRole.Base).lightness() < 128
        if dark != self._dark:
            self._dark = dark
            self._formats.clear()
            preferences = self._manager.log_colors if self._manager else {}
            for role, (foreground, background) in log_palette("dark" if dark else "light", preferences).items():
                style = QTextCharFormat()
                style.setForeground(QColor(foreground))
                if background:
                    style.setBackground(QColor(background))
                self._formats[role] = style
        timestamp = TIMESTAMP_PREFIX.match(line)
        if timestamp:
            self._color(line, timestamp.span(), "time")
        start = timestamp.end() if timestamp else 0
        tag = _EVENT_TAG.match(line, start)
        body_start = start
        if tag:
            self._color(line, tag.span(), "error" if tag.group().lower() == "[error]" else "source")
            body_start = tag.end()
            while body_start < len(line) and line[body_start] in " \t":
                body_start += 1
        output_time = _OUTPUT_TIME.match(line, body_start)
        if output_time:
            self._color(line, output_time.span("time"), "time")
        if _STACK_FRAME.match(line, body_start):
            self._color(line, (body_start, len(line)), "stack")
        level = _LEVEL.match(line, start)
        if level is None and tag:
            level = _LEVEL.match(line, body_start)
        if level:
            name = level["level"].upper()
            if name in _ERROR_LEVELS:
                role = "error"
            elif name.startswith("WARN"):
                role = "warn"
            elif name == "INFO":
                role = "info"
            else:
                role = "debug"
            self._color(line, level.span("level"), role)
        exception = _EXCEPTION.match(line, body_start)
        if exception:
            self._color(line, exception.span("type"), "error")

    def _color(self, line, span, role):
        start, end = span
        offset = len(line[:start].encode("utf-16-le", errors="surrogatepass")) // 2
        length = len(line[start:end].encode("utf-16-le", errors="surrogatepass")) // 2
        self.setFormat(offset, length, self._formats[role])
