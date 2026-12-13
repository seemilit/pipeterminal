from PySide6.QtCore import Qt
from PySide6.QtWidgets import QVBoxLayout, QWidget

from common.i18n import tr
from common.i18n.widgets import QLabel, QPushButton
from common.licensing.prompt import prompt_activation
from common.qt.module_page import ModulePage


class AIPage(ModulePage):
    def __init__(self):
        super().__init__()
        self.chat = None
        layout = QVBoxLayout(self)
        self.intro = QWidget()
        welcome = QVBoxLayout(self.intro)
        welcome.addStretch()
        for text in ("✧  PipeTerminal AI", tr("使用自己的 API Key，开始与 AI 对话")):
            label = QLabel(text)
            label.setObjectName("pageTitle" if text.startswith("✧") else "secondaryText")
            welcome.addWidget(label, 0, Qt.AlignmentFlag.AlignCenter)
        setup = QPushButton(tr("配置 AI 服务"))
        setup.clicked.connect(self._locked)
        welcome.addWidget(setup, 0, Qt.AlignmentFlag.AlignCenter)
        welcome.addStretch()
        layout.addWidget(self.intro)
        self.file_actions = {"new": self._locked}

    def _locked(self):
        prompt_activation(self.registry, self, tr("AI 对话"))

    def bind_registry(self, registry):
        super().bind_registry(registry)
        if registry.authorization is not None:
            registry.authorization.changed.connect(self._sync_access)
        self._sync_access()

    def _sync_access(self):
        service = self.registry.get_service("ai_chat")
        if service is not None and self.chat is None:
            self.chat = service.create_page(self)
            self.layout().addWidget(self.chat)
        self.intro.setVisible(service is None)
        if self.chat is not None:
            self.chat.setVisible(service is not None)
            if service is None:
                self.chat.stop()
        self.file_actions = self.chat.actions if service else {"new": self._locked}
        self.directory_changed.emit()
        self.actions_changed.emit()

    def directory_items(self):
        return self.chat.entries() if self.chat and self.registry.get_service("ai_chat") else []

    def current_item_id(self):
        return self.chat.current_id if self.chat and self.registry.get_service("ai_chat") else None

    def select_item(self, item_id):
        return bool(self.chat and self.registry.get_service("ai_chat") and self.chat.select(item_id))

    def is_action_enabled(self, action_id):
        if self.chat is None:
            return action_id == "new"
        return action_id in self.file_actions and self.chat.can_use(action_id)
