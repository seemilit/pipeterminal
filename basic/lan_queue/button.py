"""Workflow-scoped entry point shared by editors and execution snapshots."""
from PySide6.QtCore import QEvent, QSize, Qt, Signal
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap

from common.i18n import tr
from common.i18n.widgets import QPushButton
from common.licensing.prompt import prompt_activation


class QueueButton(QPushButton):
    binding_changed = Signal(dict)

    def __init__(self, registry=None, *, editable=False, service=None):
        super().__init__()
        self.editable = editable
        self.binding = {}
        self.name = ""
        self.service = None
        self.color = None
        self.setIconSize(QSize(10, 10))
        self.clicked.connect(self.open_dialog)
        self.bind_registry(registry, service)

    def bind_registry(self, registry, service=None):
        if self.service is not None:
            self.service.changed.disconnect(self.refresh)
        self.registry = registry
        self.service = registry.get_service("lan_collaboration") if registry else service
        if self.service is not None:
            self.service.changed.connect(self.refresh)
        self.refresh()

    def set_workflow(self, name, document):
        self.name = name or ""
        self.binding = (document or {}).get("lan_queue", {})
        self.refresh()

    def refresh(self):
        service = self.service
        key = self.binding.get("id")
        color = "#94a3b8"
        state = tr("未绑定")
        if key:
            if not service or not service.online or not service.allowed():
                state = tr("离线")
            elif key not in service.queues:
                state = tr("未加入")
            else:
                rows = service.items.get(key, [])
                waiting = sum(row["state"] != "running" for row in rows)
                if waiting:
                    color, state = "#2580ef", tr("{0} 项等待", waiting)
                elif rows:
                    color, state = "#dc870c", tr("正在执行")
                else:
                    color, state = "#16a579", tr("空闲")
        title = self.binding.get("name") or tr("队列")
        short = self.fontMetrics().elidedText(title, Qt.TextElideMode.ElideRight, 116)
        self.setText(f"{short} · {state}")
        self.setToolTip(f"{tr('队列')} · {title} · {key[:8]}\n{state}" if key else tr("队列"))
        if self.color != color:
            self.color = color
            dot = QPixmap(20, 20)
            dot.fill(Qt.GlobalColor.transparent)
            painter = QPainter(dot)
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(color))
            painter.drawEllipse(2, 2, 16, 16)
            painter.end()
            self.setIcon(QIcon(dot))

    def changeEvent(self, event):
        super().changeEvent(event)
        if event.type() == QEvent.Type.LanguageChange and hasattr(self, "binding"):
            self.refresh()

    def open_dialog(self):
        if not self.service or not self.service.allowed():
            if self.registry:
                prompt_activation(self.registry, self, tr("局域网协作"))
            return
        name = self.name
        binding = self.service.choose_queue(self.window(), self.binding, name, editable=self.editable)
        if self.editable and binding is not None and name == self.name:
            self.binding_changed.emit(binding)
