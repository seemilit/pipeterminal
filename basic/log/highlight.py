"""Highlight log metadata and recognize errors for navigation."""

import re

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
    "time": ("#64748b", None), "source": ("#6b4a94", None), "stack": ("#59687e", None),
    "info": ("#155c88", "#e1f1fb"), "warn": ("#7c4100", "#ffedc7"),
    "error": ("#a1162f", "#fde3e8"), "debug": ("#4c5f72", "#eaf0f5"),
}
_DARK = {
    "time": ("#96a7bc", None), "source": ("#c4a7ed", None), "stack": ("#a2b0c3", None),
    "info": ("#a4d9fb", "#173a53"), "warn": ("#ffdb92", "#52381c"),
    "error": ("#ffb9c8", "#582637"), "debug": ("#b9c8d9", "#293747"),
}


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

    def highlightBlock(self, line):
        dark = self._viewer.palette().color(QPalette.ColorRole.Base).lightness() < 128
        if dark != self._dark:
            self._dark = dark
            self._formats.clear()
            for role, (foreground, background) in (_DARK if dark else _LIGHT).items():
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
            self._color(line, tag.span(), "source")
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
