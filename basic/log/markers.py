"""Temporary stopwatch-style markers owned by one live log window."""

from concurrent.futures import Future
from dataclasses import dataclass
from datetime import datetime

from PySide6.QtCore import QSignalBlocker, Signal
from PySide6.QtWidgets import QHBoxLayout, QMessageBox, QWidget

from common.i18n import tr
from common.i18n.widgets import QComboBox, QLabel, QPushButton

from .page import LogPage
from .store import PREVIEW_LIMIT, server_log_title


@dataclass(frozen=True)
class LogMark:
    number: int
    time: str
    offset: Future

    def label(self):
        return f"#{self.number}   {self.time}"


class MarkerBar(QWidget):
    changed = Signal()
    open_requested = Signal()

    def __init__(self, writer, parent):
        super().__init__(parent)
        self.writer = writer
        self.points = {}
        self.counter = 0
        row = QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)
        self.mark = QPushButton(tr("打点"))
        self.mark.clicked.connect(self._add_mark)
        self.open_marks = QPushButton(tr("打点日志"))
        self.open_marks.clicked.connect(lambda: self.open_requested.emit())
        self.latest = QLabel()
        self.latest.setObjectName("secondaryText")
        for button in (self.mark, self.open_marks):
            button.setAutoDefault(False)
            row.addWidget(button)
        row.addWidget(self.latest)
        row.addStretch()
        self._refresh()

    def _add_mark(self):
        offset = self.writer.checkpoint()
        if offset is None:
            QMessageBox.warning(self, tr("日志"), tr("无法打点，请检查日志写入状态后重试。"))
            return
        self.counter += 1
        clock = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        self.points[self.counter] = LogMark(self.counter, clock, offset)
        self._refresh()

    def prune(self):
        closed = self.writer.closed.is_set()
        self.mark.setEnabled(not closed)
        if not self.points:
            return
        try:
            earliest = self.writer.path.stat().st_size - PREVIEW_LIMIT
        except OSError:
            return
        expired = []
        for number, point in self.points.items():
            if point.offset.done():
                if point.offset.result() >= earliest:
                    break
            elif not closed:
                break
            expired.append(number)
        if expired:
            for number in expired:
                del self.points[number]
            self._refresh()

    def _refresh(self):
        self.mark.setEnabled(not self.writer.closed.is_set())
        self.open_marks.setEnabled(bool(self.points))
        self.latest.setText(next(reversed(self.points.values())).label() if self.points else "")
        self.changed.emit()


class MarkedLogPage(LogPage):
    """Search from a chosen marker without changing the live log window."""

    def __init__(self, identifier, marks):
        super().__init__(identifier, format_title=server_log_title, reading_controls=True)
        self.marks = marks
        self.choices = QComboBox()
        self.choices.setPlaceholderText(tr("请选择打点"))
        self.choices.currentIndexChanged.connect(self._select_mark)
        self.layout().insertWidget(1, self.choices)
        marks.changed.connect(self._refresh_marks)
        self._refresh_marks()

    def _refresh_marks(self):
        previous = self.choices.currentData()
        with QSignalBlocker(self.choices):
            self.choices.clear()
            for point in self.marks.points.values():
                self.choices.addItem(point.label(), point.number)
            if previous is not None:
                self.choices.setCurrentIndex(self.choices.findData(previous))
            elif self.choices.count():
                self.choices.setCurrentIndex(self.choices.count() - 1)
        if previous != self.choices.currentData():
            self._select_mark()

    def _select_mark(self):
        self._request += 1
        self._last_error_block = None
        self._raw_text = ""
        self.viewer.clear()
        self.notice.clear()
        self._read_snapshot()

    def _read_snapshot(self):
        if self.service is None or self._reading:
            return
        point = self.marks.points.get(self.choices.currentData())
        if point is None:
            self.notice.setText(tr("打点已超出最近 4 MB 的日志范围。"))
            return
        if not point.offset.done():
            return
        start = point.offset.result()
        store = self.service.store
        self._read_log = lambda identifier: store.read_since(identifier, start)
        super()._read_snapshot()

    def _display_snapshot(self, request, text, truncated, error):
        if request == self._request and truncated:
            self._reading = False
            self.marks.prune()
            return
        super()._display_snapshot(request, text, truncated, error)
