from PySide6.QtWidgets import QVBoxLayout
from common.i18n import tr
from common.i18n.widgets import QLabel, QPushButton
from common.licensing.prompt import prompt_activation
from common.qt.module_page import ModulePage


def attach_queue_ui(layout, registry, *, settings=False):
    service = registry.get_service("lan_collaboration")
    if service is not None:
        widget = service.create_widget(settings)
        layout.addWidget(widget)
        return widget
    label = QLabel(tr("共享局域网部署记录，让同一队列中的流程依次执行。"))
    label.setWordWrap(True)
    layout.addWidget(label)
    button = QPushButton(tr("开启局域网协作"))
    button.clicked.connect(lambda: prompt_activation(registry, button, tr("局域网协作")))
    layout.addWidget(button)
    layout.addStretch()


class QueuePage(ModulePage):
    def bind_registry(self, registry):
        super().bind_registry(registry)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 20)
        self.dashboard = attach_queue_ui(layout, registry)
        if self.dashboard is not None:
            self.dashboard.directory_changed.connect(self.directory_changed.emit)

    def directory_items(self):
        return self.dashboard.directory_items() if self.dashboard is not None else []

    def current_item_id(self):
        return self.dashboard.selected if self.dashboard is not None else None

    def select_item(self, item_id):
        if self.dashboard is None:
            return False
        self.dashboard.selected = item_id
        self.dashboard.refresh()
        return True
