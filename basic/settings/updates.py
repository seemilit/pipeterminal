"""Asynchronous release checks shared by startup and Settings."""
import json

from PySide6.QtCore import QObject, QTimer, QUrl, Signal
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkReply, QNetworkRequest
from PySide6.QtWidgets import QApplication, QMessageBox

from common.i18n import tr
from common.settings.store import SettingsStore
from .releases import GITEE, GITHUB, latest_gitee, parse_release, version_number


def request(url, timeout):
    req = QNetworkRequest(QUrl(url))
    req.setRawHeader(b"User-Agent", b"PipeTerminal-Updater")
    req.setTransferTimeout(timeout)
    return req


class UpdateService(QObject):
    changed = Signal()

    def __init__(self, window, settings_path):
        super().__init__(window)
        self.window = window
        self.store = SettingsStore(settings_path)
        self.current = QApplication.applicationVersion()
        self.network = QNetworkAccessManager(self)
        self.latest = None
        self.busy = self.failed = False
        self.prompt = None
        self.manual = False
        try:
            options = self.store.read_section("updates")
        except (OSError, ValueError):
            options = {"automatic": False}
        self.automatic = options.get("automatic", True) is True
        self.ignored = options["ignored"] if version_number(options.get("ignored")) else ""

    def save(self, **changes):
        try:
            self.store.update_section("updates", changes)
        except (OSError, ValueError):
            QMessageBox.warning(QApplication.activeWindow(), tr("软件更新"), tr("保存失败"))
            self.changed.emit()
            return False
        self.automatic = changes.get("automatic", self.automatic)
        self.ignored = changes.get("ignored", self.ignored)
        self.changed.emit()
        return True

    def startup(self):
        if self.automatic and not self.busy and not self.manual and version_number(self.current):
            self.check(manual=False)

    def check(self, *, manual=True):
        if self.prompt:
            self.prompt.raise_()
            self.prompt.activateWindow()
            return
        self.manual = manual
        if self.busy:
            return
        self.busy = True
        self.failed = False
        self.results = {}
        self.changed.emit()
        # The mirror may still be uploading when GitHub publishes a new tag.
        self._json(GITEE + "?page=1&per_page=10", self._gitee)
        self._json(GITHUB, lambda row: self._received("github", parse_release(row)))

    def _json(self, url, callback):
        reply = self.network.get(request(url, 5000))
        limit = 2 * 1024 * 1024
        reply.setReadBufferSize(limit + 1)
        reply.readyRead.connect(lambda: reply.abort() if reply.bytesAvailable() > limit else None)
        deadline = QTimer(reply)
        deadline.setSingleShot(True)
        deadline.timeout.connect(reply.abort)
        deadline.start(7000)

        def finish():
            deadline.stop()
            reply.deleteLater()
            data = None
            if reply.error() == QNetworkReply.NetworkError.NoError and reply.bytesAvailable() <= limit:
                try:
                    data = json.loads(bytes(reply.readAll()).decode("utf-8"))
                except (ValueError, RecursionError):
                    pass
            callback(data)

        reply.finished.connect(finish)

    def _gitee(self, rows):
        release = latest_gitee(rows)
        if release is None:
            self._received("gitee", None)
            return
        self._json(f"{GITEE}/{release['id']}/attach_files",
                   lambda files: self._received("gitee", parse_release(release, files or [])))

    def _received(self, source, release):
        self.results[source] = release
        if len(self.results) < 2:
            return
        mirror, github = self.results["gitee"], self.results["github"]
        self.busy = False
        self.latest = max((r for r in (mirror, github) if r),
                          key=lambda r: version_number(r.version), default=None)
        if mirror and github and mirror.version == github.version:
            mirror.notes = github.notes or mirror.notes
            for name, package in github.packages.items():
                if name not in mirror.packages or mirror.packages[name].digest != package.digest:
                    mirror.packages[name] = package
        self.failed = self.latest is None or not version_number(self.current)
        self.changed.emit()
        if self.failed or version_number(self.latest.version) <= version_number(self.current):
            return
        if self.manual or (self.automatic and self.latest.version != self.ignored):
            self.show_release()

    def show_release(self):
        from .update_ui import UpdateDialog
        if self.prompt or not self.latest:
            return
        parent = QApplication.activeModalWidget() or self.window
        self.prompt = UpdateDialog(self, parent)
        self.prompt.finished.connect(self._closed)
        self.prompt.destroyed.connect(self._destroyed)
        self.prompt.show()

    def _closed(self, _result):
        self.prompt.destroyed.disconnect(self._destroyed)
        self.prompt.deleteLater()
        self.prompt = None

    def _destroyed(self):
        self.prompt = None
