from common.i18n import tr
from common.i18n.widgets import QLabel, QPushButton
from common.licensing.prompt import prompt_activation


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
