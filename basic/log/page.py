"""Read-only log viewer with asynchronous snapshots and guarded deletion."""

from pathlib import PurePosixPath
from threading import Thread

from PySide6.QtCore import QEvent, QSignalBlocker, Qt, QTimer, Signal
from PySide6.QtGui import QFont, QTextCursor
from PySide6.QtWidgets import QHBoxLayout, QMessageBox, QPlainTextEdit, QSpinBox, QToolTip, QVBoxLayout

from common.i18n import tr
from common.i18n.widgets import QLabel, QPushButton
from common.qt.module_page import ModulePage
from common.settings.store import SettingsStore

from common.i18n.errors import error_message

from .highlight import LogHighlighter, TIMESTAMP_PREFIX, error_line
from .viewer import LogViewer


class LogPage(ModulePage):
    _loaded = Signal(int, str, bool, str)

    def __init__(
        self, pinned_id: str | None = None, *, external_directory=False, format_title=None, reading_controls=False,
    ) -> None:
        super().__init__()
        self.service = None
        self._external_directory = external_directory
        self._format_title = format_title or (lambda identifier: PurePosixPath(identifier).name)
        self._read_log = None
        self._items: list[tuple[str, str]] = []
        self._pinned_id = pinned_id
        self._selected: str | None = pinned_id
        self._request = 0
        self._reading = False
        self._raw_text = ""
        self._show_timestamps = True
        self._last_error_block = None
        self.file_actions = {"delete": self.delete_log}
        self.setObjectName("logPage")
        layout = QVBoxLayout(self)
        margins = (16, 14, 16, 12) if reading_controls else (24, 24, 24, 24)
        layout.setContentsMargins(*margins)
        layout.setSpacing(10 if reading_controls else 16)
        header = self.toolbar = QHBoxLayout()
        self.title = QLabel()
        self.title.setTextFormat(Qt.TextFormat.PlainText)
        self.title.setObjectName("pageTitle")
        if pinned_id is not None:
            self.title.setText(self._format_title(pinned_id))
            self.title.setToolTip(PurePosixPath(pinned_id).name)
        header.addWidget(self.title, 1)
        self.time_button = QPushButton(tr("隐藏时间"))
        self.time_button.clicked.connect(self._toggle_timestamps)
        header.addWidget(self.time_button)
        refresh = QPushButton(tr("刷新"))
        refresh.clicked.connect(self._poll)
        self.refresh_button = refresh
        header.addWidget(refresh)
        self.log_viewer = LogViewer(self, header)
        layout.addLayout(header)
        self.viewer = self.log_viewer.text
        self._highlighter = None
        self._font_size = None
        self._font_settings = None
        self.viewer.setFont(QFont("Cascadia Mono", 11 if format_title is not None else 10))
        if format_title is not None:
            self._highlighter = LogHighlighter(self.viewer)
            self._font_size = QSpinBox()
            self._font_size.setRange(8, 32)
            self._font_size.setSuffix(" pt")
            self._font_size.setValue(11)
            self._font_size.setKeyboardTracking(False)
            self._font_size.setToolTip(tr("日志字号"))
            self._font_size.setAccessibleName(tr("日志字号"))
            self._font_size.valueChanged.connect(self._save_font_size)
            header.insertWidget(1, self._font_size)
            for label, backwards in (("上一个错误", True), ("下一个错误", False)):
                button = QPushButton(tr(label))
                button.setAutoDefault(False)
                button.clicked.connect(
                    lambda _checked=False, direction=backwards, target=button: self._jump_to_error(direction, target),
                )
                header.addWidget(button)
        if reading_controls:
            wrap = QPushButton(tr("自动换行"))
            wrap.setAutoDefault(False)
            wrap.setCheckable(True)
            wrap.setChecked(True)
            wrap.toggled.connect(self._set_line_wrap)
            header.insertWidget(1, wrap)
            self._set_line_wrap(True)
        elif format_title is not None:
            self.viewer.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
        layout.addWidget(self.log_viewer, 1)
        self.notice = QLabel()
        self.notice.setObjectName("secondaryText")
        layout.addWidget(self.notice)
        self._timer = QTimer(self)
        self._timer.setInterval(1000)
        self._timer.timeout.connect(self._poll)
        self._loaded.connect(self._display_snapshot)

    def changeEvent(self, event):
        super().changeEvent(event)
        if event.type() == QEvent.Type.PaletteChange and getattr(self, "_highlighter", None) is not None:
            self._highlighter.rehighlight()

    def _jump_to_error(self, backwards, button):
        cursor = self.viewer.textCursor()
        block = cursor.block()
        if backwards:
            block = block.previous()
        elif cursor.positionInBlock() > 0 or self._last_error_block == block.blockNumber():
            block = block.next()
        while block.isValid():
            if error_line(block.text()):
                self._last_error_block = block.blockNumber()
                self.viewer.setTextCursor(QTextCursor(block))
                self.viewer.centerCursor()
                return
            block = block.previous() if backwards else block.next()
        QToolTip.showText(button.mapToGlobal(button.rect().bottomLeft()), tr("没有更多错误"), button)

    def _set_line_wrap(self, enabled: bool) -> None:
        mode = QPlainTextEdit.LineWrapMode.WidgetWidth if enabled else QPlainTextEdit.LineWrapMode.NoWrap
        self.viewer.setLineWrapMode(mode)

    def bind_registry(self, registry) -> None:
        super().bind_registry(registry)
        self.service = registry.get_service("log")

    def bind_service(self, service, *, read_log=None) -> None:
        self.service = service
        self._read_log = read_log
        if self._font_size is not None:
            self._font_settings = SettingsStore(service.store.directory.parent / "settings.json")
            try:
                size = self._font_settings.read_section("log").get("font_size")
            except (OSError, ValueError):
                return
            if type(size) is int and self._font_size.minimum() <= size <= self._font_size.maximum():
                with QSignalBlocker(self._font_size):
                    self._font_size.setValue(size)
                self._apply_font_size(size)

    def _apply_font_size(self, size: int) -> None:
        font = self.viewer.font()
        font.setPointSize(size)
        self.viewer.setFont(font)

    def _save_font_size(self, size: int) -> None:
        self._apply_font_size(size)
        if self._font_settings is not None:
            try:
                self._font_settings.update_section("log", {"font_size": size})
            except (OSError, ValueError) as error:
                QToolTip.showText(
                    self._font_size.mapToGlobal(self._font_size.rect().bottomLeft()),
                    error_message(error), self._font_size,
                )

    def activate(self) -> None:
        self._poll()
        self._timer.start()

    def hideEvent(self, event) -> None:
        self._timer.stop()
        super().hideEvent(event)

    def directory_items(self) -> list[tuple[str, str]]:
        return self._items

    def current_item_id(self) -> str | None:
        return self._selected

    def select_item(self, item_id: str | None) -> bool:
        if item_id != self._selected:
            self._selected = item_id
            self._last_error_block = None
            self._request += 1
            self._raw_text = ""
            self.viewer.clear()
            self.notice.clear()
            self.title.setText(self._format_title(item_id) if item_id is not None else "")
            self.title.setToolTip(PurePosixPath(item_id).name if item_id is not None else "")
            self._read_snapshot()
            self.actions_changed.emit()
        return True

    def is_action_enabled(self, action_id: str) -> bool:
        return (
            action_id == "delete" and self._selected is not None and self.service is not None
            and self._pinned_id is None
            and not self.service.is_active(self._selected)
        )

    def _poll(self) -> None:
        if self.service is None:
            return
        if self._pinned_id is not None or self._external_directory:
            self._read_snapshot()
            return
        try:
            items = self.service.store.list_logs()
            if items != self._items:
                self._items = items
                available = {identifier for identifier, _name in items}
                if self._selected not in available:
                    self._selected = None
                    self._request += 1
                    self._raw_text = ""
                    self.viewer.clear()
                    self.title.clear()
                    if items:
                        self.select_item(items[0][0])
                self.directory_changed.emit()
            self.actions_changed.emit()
            self._read_snapshot()
        except (OSError, ValueError) as exc:
            self.notice.setText(error_message(exc))

    def _read_snapshot(self) -> None:
        if self._reading or self._selected is None or self.service is None:
            return
        self._reading = True
        request, identifier = self._request, self._selected
        Thread(target=self._read_worker, args=(request, identifier), name="log-reader", daemon=True).start()

    def _read_worker(self, request: int, identifier: str) -> None:
        try:
            reader = self._read_log or self.service.store.read
            text, truncated = reader(identifier)
            error = ""
        except (OSError, ValueError) as exc:
            text, truncated, error = "", False, error_message(exc)
        try:
            self._loaded.emit(request, text, truncated, error)
        except RuntimeError:
            pass

    def _display_snapshot(self, request: int, text: str, truncated: bool, error: str) -> None:
        self._reading = False
        if request != self._request:
            self._read_snapshot()
            return
        if error:
            self.notice.setText(error)
            return
        self.notice.setText(tr("仅预览最后 4 MB，日志文件完整保留") if truncated else "")
        if text != self._raw_text:
            self._raw_text = text
            self._render_snapshot()

    def _toggle_timestamps(self) -> None:
        self._show_timestamps = not self._show_timestamps
        self.time_button.setText(tr("隐藏时间" if self._show_timestamps else "显示时间"))
        self._render_snapshot()

    def _render_snapshot(self) -> None:
        text = self._raw_text if self._show_timestamps else TIMESTAMP_PREFIX.sub("", self._raw_text)
        if text != self.viewer.toPlainText():
            bar = self.viewer.verticalScrollBar()
            following = bar.value() == bar.maximum() and not self.log_viewer.has_match
            position = bar.value()
            block_number = self.viewer.textCursor().blockNumber()
            self.viewer.setPlainText(text)
            if following:
                self.viewer.moveCursor(QTextCursor.MoveOperation.End)
            else:
                block = self.viewer.document().findBlockByNumber(block_number)
                if block.isValid() and block_number == self._last_error_block:
                    self.viewer.setTextCursor(QTextCursor(block))
                bar.setValue(position)

    def delete_log(self) -> None:
        if not self.is_action_enabled("delete"):
            return
        if QMessageBox.question(
            self, tr("删除"), tr("确定删除日志“{0}”吗？", self._selected),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        ) != QMessageBox.StandardButton.Yes:
            return
        try:
            self.service.store.delete(self._selected)
            self._selected = None
            self._request += 1
            self._poll()
        except (OSError, ValueError) as exc:
            QMessageBox.warning(self, tr("日志"), error_message(exc))
