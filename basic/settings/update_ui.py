"""Review release notes and download a checked package without executing it."""
import hashlib
from pathlib import Path

from PySide6.QtCore import QSignalBlocker, QStandardPaths, QTemporaryFile, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtNetwork import QNetworkReply
from PySide6.QtWidgets import QHBoxLayout, QPlainTextEdit, QProgressBar, QVBoxLayout, QWidget

from common.i18n import tr
from common.i18n.widgets import QCheckBox, QComboBox, QDialog, QLabel, QPushButton
from .releases import REPOSITORY, filenames, preferred_package, version_number
from .updates import request


class UpdateSettings(QWidget):
    def __init__(self, service, parent):
        super().__init__(parent)
        self.service = service
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(16)
        layout.addWidget(QLabel(tr("当前版本：{0}", service.current or "—")))
        self.latest = QLabel()
        layout.addWidget(self.latest)
        self.automatic = QCheckBox(tr("启动时自动检查更新"))
        self.automatic.clicked.connect(lambda checked: service.save(automatic=checked))
        layout.addWidget(self.automatic)
        row = QHBoxLayout()
        self.check = QPushButton(tr("检查更新"))
        self.check.setObjectName("primaryButton")
        self.check.clicked.connect(lambda: service.check())
        row.addWidget(self.check)
        history = QPushButton(tr("查看更新记录"))
        history.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(f"https://github.com/{REPOSITORY}/releases")))
        row.addWidget(history)
        row.addStretch()
        layout.addLayout(row)
        self.restore = QPushButton()
        self.restore.clicked.connect(lambda: service.save(ignored=""))
        layout.addWidget(self.restore)
        service.changed.connect(self.refresh)
        self.refresh()

    def refresh(self):
        service = self.service
        with QSignalBlocker(self.automatic):
            self.automatic.setChecked(service.automatic)
        self.check.setEnabled(not service.busy)
        self.restore.setVisible(bool(service.ignored))
        self.restore.setText(tr("恢复版本 {0} 的提醒", service.ignored))
        if service.busy:
            self.latest.setText(tr("正在检查更新…"))
        elif service.failed:
            self.latest.setText(tr("检查更新失败，请稍后重试"))
        elif service.latest and version_number(service.latest.version) <= version_number(service.current):
            self.latest.setText(tr("已是最新版本"))
        else:
            self.latest.setText(tr("最新版本：{0}", service.latest.version if service.latest else "—"))


class UpdateDialog(QDialog):
    def __init__(self, service, parent):
        super().__init__(parent)
        self.service = service
        self.release = service.latest
        self.reply = self.file = None
        self.setWindowTitle(tr("软件更新"))
        self.resize(540, 380)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(22, 20, 22, 18)
        layout.setSpacing(12)
        title = QLabel(tr("发现新版本 {0}", "v" + self.release.version))
        title.setObjectName("pageTitle")
        layout.addWidget(title)
        layout.addWidget(QLabel(tr("当前版本：{0}", service.current)))
        notes = QPlainTextEdit()
        notes.setReadOnly(True)
        notes.setPlainText(self.release.notes or tr("暂无更新说明"))
        layout.addWidget(notes, 1)
        self.packages = QComboBox()
        names = filenames(self.release.version)
        for label, name in zip(("安装版", "便携版", "独立运行版"), names):
            if name in self.release.packages:
                self.packages.addItem(f"{tr(label)}  ·  {name}", name)
        self.packages.setCurrentIndex(max(0, self.packages.findData(names[preferred_package()])))
        layout.addWidget(self.packages)
        self.progress = QProgressBar()
        self.progress.hide()
        layout.addWidget(self.progress)
        self.status = QLabel()
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        row = QHBoxLayout()
        layout.addLayout(row)
        self.ignore = QPushButton(tr("忽略此版本"))
        self.ignore.clicked.connect(self.ignore_version)
        row.addWidget(self.ignore)
        row.addStretch()
        self.download = QPushButton(tr("立即更新"))
        self.download.setObjectName("primaryButton")
        self.download.clicked.connect(self.start_download)
        row.addWidget(self.download)
        self.later = QPushButton(tr("稍后提醒"))
        self.later.setDefault(True)
        self.later.clicked.connect(self.reject)
        row.addWidget(self.later)
        self.finished.connect(self.cancel_download)

    def ignore_version(self):
        if self.service.save(ignored=self.release.version):
            self.accept()

    def start_download(self):
        if self.reply:
            return
        self.name = self.packages.currentData()
        self.package = self.release.packages[self.name]
        github = self.service.results["github"]
        self.fallback = github.packages.get(self.name) if github and github.version == self.release.version else None
        if self.fallback == self.package:
            self.fallback = None
        directory = QStandardPaths.writableLocation(QStandardPaths.StandardLocation.DownloadLocation)
        self.folder = Path(directory) if directory else Path.home()
        self.file = QTemporaryFile(str(self.folder / ".pipeterminal-XXXXXX"), self)
        if not self.file.open():
            self.status.setText(tr("无法写入下载目录"))
            return
        self.status.setText(self.name)
        self.ignore.setEnabled(False)
        self.download.setEnabled(False)
        self.packages.setEnabled(False)
        self.later.setText(tr("取消"))
        self.fetch()

    def fetch(self):
        self.digest = hashlib.sha256()
        self.progress.setRange(0, 0)
        self.progress.show()
        self.reply = self.service.network.get(request(self.package.url, 30000))
        self.reply.setParent(self)
        self.reply.setReadBufferSize(1024 * 1024)
        self.reply.readyRead.connect(self.read_chunk)
        self.reply.downloadProgress.connect(self.progress_changed)
        self.reply.finished.connect(self.download_finished)

    def progress_changed(self, received, total):
        if total > 0:
            self.progress.setRange(0, 100)
            self.progress.setValue(int(received * 100 / total))

    def read_chunk(self):
        while self.reply and self.reply.bytesAvailable():
            chunk = bytes(self.reply.read(256 * 1024))
            if not chunk or self.file.size() + len(chunk) > 512 * 1024 * 1024 or self.file.write(chunk) != len(chunk):
                self.reply.abort()
                return
            self.digest.update(chunk)

    def cancel_download(self):
        if self.reply:
            reply, self.reply = self.reply, None
            reply.abort()
            reply.deleteLater()
            self.file.remove()

    def download_finished(self):
        if not self.reply:
            return
        reply, self.reply = self.reply, None
        reply.deleteLater()
        self.progress.hide()
        ok = (reply.error() == QNetworkReply.NetworkError.NoError
              and self.digest.hexdigest() == self.package.digest and self.file.flush())
        if not ok and self.fallback and self.file.resize(0) and self.file.seek(0):
            self.package, self.fallback = self.fallback, None
            self.fetch()
            return
        self.file.close()
        if ok:
            target = self.folder / self.name
            index = 1
            while target.exists():
                target = self.folder / f"{Path(self.name).stem} ({index}){target.suffix}"
                index += 1
            if self.file.rename(str(target)):
                self.file.setAutoRemove(False)
                self.ignore.hide()
                self.download.hide()
                self.later.setText(tr("关闭"))
                self.status.setText(tr("已下载到 {0}", str(target)))
                QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.folder)))
                return
        self.file.remove()
        self.download.setEnabled(True)
        self.ignore.setEnabled(True)
        self.packages.setEnabled(True)
        self.later.setText(tr("稍后提醒"))
        self.status.setText(tr("下载或校验失败，请重试"))
