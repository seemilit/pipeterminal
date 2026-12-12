"""Lazy log writers and shutdown flushing for all registered producers."""

import time
from collections.abc import Callable
from datetime import datetime
from pathlib import Path

from PySide6.QtCore import QObject, Signal
from PySide6.QtWidgets import QApplication

from .store import LogStore, server_log_title
from .writer import LogWriter


class LogService(QObject):
    write_failed = Signal(object, str)

    def __init__(self, store: LogStore) -> None:
        super().__init__(QApplication.instance())
        self.store = store
        self._writers: list[LogWriter] = []
        self._producers: list[Callable[[], None]] = []
        self._daily_writers: dict[tuple[str, str | None, str], LogWriter] = {}
        self._viewers: dict[tuple[str, bool], object] = {}
        QApplication.instance().aboutToQuit.connect(self.shutdown)

    def register_producer(self, stop: Callable[[], None]) -> None:
        if stop not in self._producers:
            self._producers.append(stop)

    def unregister_producer(self, stop: Callable[[], None]) -> None:
        if stop in self._producers:
            self._producers.remove(stop)

    def open_session(self, category: str, name: str, *, resource: str | None = None) -> LogWriter:
        self._writers = [writer for writer in self._writers if not writer.closed.is_set()]
        if category == "task":
            writer = LogWriter.for_task(self.store, name, error_callback=self.write_failed.emit)
        else:
            writer = LogWriter(self.store.new_path(category, name, resource=resource), error_callback=self.write_failed.emit)
        self._writers.append(writer)
        return writer

    def is_active(self, identifier: str) -> bool:
        path = self.store.path_for(identifier)
        return any(writer.path == path and not writer.closed.is_set() for writer in self._writers)

    def record_event(self, category: str, kind: str, message: str, *, resource: str | None = None) -> LogWriter:
        key = category, resource, datetime.now().strftime("%Y%m%d")
        for previous in list(self._daily_writers):
            if previous[:2] == key[:2] and previous != key:
                self._daily_writers.pop(previous).close()
        writer = self._daily_writers.get(key)
        if writer is None or writer.closed.is_set():
            writer = self.open_session(category, resource or "operations", resource=resource)
            self._daily_writers[key] = writer
        writer.event(kind, message)
        return writer

    def open_viewer(self, path: Path, parent=None) -> None:
        """GUI-thread entry point for one pinned, automatically refreshed log."""
        self._show_viewer(path, parent)

    def _show_viewer(self, path, parent, marks=None):
        from PySide6.QtCore import Qt
        from PySide6.QtGui import QKeySequence, QShortcut
        from PySide6.QtWidgets import QVBoxLayout
        from common.i18n import tr
        from common.i18n.widgets import QDialog, QPushButton
        from .page import LogPage

        identifier = path.resolve().relative_to(self.store.directory).as_posix()
        self.store.path_for(identifier)
        key = (identifier, marks is not None)
        dialog = self._viewers.get(key)
        if dialog is None:
            dialog = QDialog(parent)
            title = tr("会话日志：{0}", server_log_title(identifier))
            dialog.setWindowTitle(title if marks is None else tr("打点日志") + " · " + title)
            dialog.setWindowFlag(Qt.WindowType.MSWindowsFixedSizeDialogHint, False)
            dialog.setWindowFlag(Qt.WindowType.WindowMaximizeButtonHint)
            dialog.setSizeGripEnabled(True)
            dialog.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
            available = dialog.screen().availableGeometry()
            dialog.resize(min(1280, available.width() * 9 // 10), min(820, available.height() * 9 // 10))
            layout = QVBoxLayout(dialog)
            layout.setContentsMargins(0, 0, 0, 0)
            if marks is None:
                viewer = LogPage(identifier, format_title=server_log_title, reading_controls=True)
                viewer.bind_service(self)
                writer = next((item for item in self._writers if item.path == path and path.name.startswith("shell_")), None)
                if writer is not None:
                    from .markers import MarkerBar

                    bar = MarkerBar(writer, viewer)
                    bar.open_requested.connect(lambda: self._show_viewer(path, dialog, bar))
                    viewer.layout().insertWidget(1, bar)
                    viewer._timer.timeout.connect(bar.prune)
            else:
                from .markers import MarkedLogPage

                viewer = MarkedLogPage(identifier, marks)
                viewer.bind_service(self)
            layout.addWidget(viewer, 1)
            fullscreen = QPushButton(tr("全屏"))
            fullscreen.setAutoDefault(False)
            viewer.toolbar.addWidget(fullscreen)
            restore_maximized = False

            def toggle_fullscreen():
                nonlocal restore_maximized
                if dialog.isFullScreen():
                    if restore_maximized:
                        dialog.showMaximized()
                    else:
                        dialog.showNormal()
                else:
                    restore_maximized = dialog.isMaximized()
                    dialog.showFullScreen()
                fullscreen.setText(tr("退出全屏" if dialog.isFullScreen() else "全屏"))

            fullscreen.clicked.connect(toggle_fullscreen)
            shortcut = QShortcut(QKeySequence("F11"), dialog)
            shortcut.activated.connect(toggle_fullscreen)
            dialog.finished.connect(lambda _result: viewer._timer.stop())
            dialog.destroyed.connect(lambda: self._viewers.pop(key, None))
            self._viewers[key] = dialog
            dialog.show()
            viewer.activate()
        else:
            dialog.show()
        dialog.raise_()
        dialog.activateWindow()

    def shutdown(self) -> None:
        for stop in list(self._producers):
            stop()
        for writer in self._writers:
            writer.close()
        deadline = time.monotonic() + 3
        for writer in self._writers:
            writer.wait(max(0, deadline - time.monotonic()))
