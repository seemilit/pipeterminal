"""Shared editor chat with local help when the AI service is unavailable."""
from PySide6.QtCore import QEvent, QPoint, QSize, Qt, Signal
from PySide6.QtWidgets import QApplication, QComboBox, QFrame, QMenu, QVBoxLayout

from common.i18n import tr
from common.i18n.widgets import QFormLayout, QLabel, QLineEdit, QPushButton
from common.qt.icons import create_icon
from .floating import FloatingPanel, fit_position, place_beside, read_layout, relative_position, save_layout
from .local_answers import COMMANDS, DIAGNOSTICS, PATHS, answer, help_text


class AssistantPanel(FloatingPanel):
    def __init__(self, button):
        super().__init__(button.parentWidget())
        self.button = button
        self.setObjectName("editorAssistant")
        self.setStyleSheet("QFrame#editorAssistant {background: palette(base); border: 1px solid palette(mid); border-radius: 14px;}")
        layout = QVBoxLayout(self)
        self.heading = QLabel()
        self.reply = QLabel()
        self.reply.setWordWrap(True)
        for label in (self.heading, self.reply):
            label.setTextFormat(Qt.TextFormat.PlainText)
            layout.addWidget(label)
        self.attachment = QPushButton(tr("附加选区摘要"))
        self.attachment.clicked.connect(self.attach)
        layout.addWidget(self.attachment)
        self.input = QLineEdit()
        self.input.returnPressed.connect(self.submit)
        layout.addWidget(self.input)
        self.ask = QPushButton(tr("回答"))
        self.ask.clicked.connect(self.submit)
        layout.addWidget(self.ask)
        self.draft = QFrame()
        fields = QFormLayout(self.draft)
        self.path = QComboBox()
        self.command = QComboBox()
        self.path.addItems(("", *PATHS))
        self.command.addItems(("", *COMMANDS))
        fields.addRow(tr("访问路径"), self.path)
        fields.addRow(tr("命令文本"), self.command)
        self.apply_path = QPushButton(tr("应用到主机表单"))
        self.apply_path.setAutoDefault(False)
        self.apply_path.clicked.connect(self.apply_host_draft)
        self.apply_path.setEnabled(False)
        self.path.currentTextChanged.connect(lambda path: self.apply_path.setEnabled(path in PATHS))
        fields.addRow(self.apply_path)
        fields.addRow(QLabel(tr("请选择访问路径。应用后可在主机表单编辑并手动保存。")))
        layout.addWidget(self.draft)
        layout.addStretch()
        close = QPushButton(tr("关闭"))
        close.clicked.connect(self.close)
        layout.addWidget(close)
        for control in (self.attachment, self.ask, close):
            control.setAutoDefault(False)
        self.reset()
        self.setup_handles(self.heading)

    def reset(self):
        self.target = self.button.context()
        kind, title = self.target[:2]
        self.summary = ""
        self.input.setText("")
        self.reply.setText(help_text(kind))
        self.heading.setText(tr("本地配置助手") + " · " + title)
        self.attachment.setVisible(kind == "shell")
        self.path.setCurrentIndex(0)
        self.command.setCurrentIndex(0)
        self.draft.hide()

    def attach(self):
        self.summary = ""
        if self.target != self.button.context() or self.button.selection_summary is None:
            self.reset()
            return
        summary = self.button.selection_summary()
        if summary in DIAGNOSTICS:
            self.summary = summary
            self.reply.setText(tr("已附加摘要") + " · " + tr(DIAGNOSTICS[summary][0]))
        else:
            self.reply.setText(tr("请只选择一条可识别的错误提示。"))

    def submit(self):
        if not self.isVisible() or self.button.panel is not self:
            return
        if self.target != self.button.context():
            self.reset()
            return
        kind = self.target[0]
        result = answer(kind, self.input.text(), self.summary)
        self.input.setText("")
        self.draft.hide()
        self.path.setCurrentIndex(0)
        self.command.setCurrentIndex(0)
        if result.field:
            if not self.button.apply_current_field(self.target, result.field, result.value):
                self.reset()
                return
        if result.draft and kind == "host":
            self.path.setCurrentText(result.draft[0])
            self.command.setCurrentText(result.draft[1])
            self.draft.show()
        self.reply.setText(result.text)

    def apply_host_draft(self):
        if not self.draft.isVisible() or self.target[0] != "host" or self.button.panel is not self:
            return
        value = (self.path.currentText(), self.command.currentText())
        if self.button.apply_current_field(self.target, "access_path", value):
            self.close()
        else:
            self.reset()

    def closeEvent(self, event):
        self.input.setText("")
        self.summary = ""
        super().closeEvent(event)


class AssistantChatPanel(FloatingPanel):
    directory_changed = Signal()
    actions_changed = Signal()

    def __init__(self, button, service):
        editor = button.parentWidget()
        super().__init__(editor)
        self.button = button
        self.target = button.context()
        self.setObjectName("editorAssistant")
        self.setStyleSheet("QFrame#editorAssistant {background: palette(base); border: 1px solid palette(mid); border-radius: 14px;}")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(1, 1, 1, 1)
        self.workflow_editor = getattr(editor, "workflow_editor", None)
        try:
            self.chat = service.create_page(self, assistant=True)
        except Exception:
            self.deleteLater()
            raise
        layout.addWidget(self.chat)
        self.setup_handles(getattr(self.chat, "topic", None))
        if editor.registry.authorization is not None:
            editor.registry.authorization.changed.connect(self.check_access)

    def context(self):
        return self.target[:2]

    def refresh_context(self):
        if self.target[0] == "shell":
            self.close()
            return
        self.target = self.button.context()
        self.chat.refresh_context()

    def terminal_excerpt(self, *, screen=False):
        if self.target != self.button.context() or not self.isVisible() or not self.button.read_terminal:
            return ""
        return self.button.read_terminal(screen=screen)

    def selection_summary(self):
        if self.target != self.button.context() or not self.isVisible():
            return ""
        summary = self.button.selection_summary()
        return tr(DIAGNOSTICS[summary][0]) if summary in DIAGNOSTICS else ""

    def check_access(self):
        if self.parentWidget().registry.get_service("ai_chat") is None:
            self.close()

    def closeEvent(self, event):
        self.chat.stop()
        super().closeEvent(event)


class AssistantButton(QPushButton):
    OPPOSITE = {
        "left": "right", "right": "left", "top": "bottom", "bottom": "top",
        "top-left": "bottom-right", "top-right": "bottom-left",
        "bottom-left": "top-right", "bottom-right": "top-left",
    }

    def __init__(self, editor, context, *, apply_field=None, selection_summary=None, read_terminal=None):
        super().__init__(editor)
        self._read_context = context
        self._revision = 0
        self.apply_field = apply_field
        self.selection_summary = selection_summary
        self.read_terminal = read_terminal
        self.panel = None
        self._panel_side = None
        self.preferences = {}
        self._press = None
        self._moving = False
        self.setIcon(create_icon("ai"))
        self.setText("AI")
        self.setToolTip(tr("拖动移动 AI 按钮，右键调整大小"))
        self.setAccessibleName(tr("AI 配置助手"))
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setAutoDefault(False)
        self.clicked.connect(self.toggle_panel)
        editor.installEventFilter(self)
        self._set_button_size(36)

    def _set_button_size(self, height):
        height = height if height in (30, 36, 44) else 36
        width = height + 26
        self.setFixedSize(width, height)
        self.setIconSize(QSize(height // 2, height // 2))
        self.setStyleSheet("""
            QPushButton {background: palette(base); color: palette(text); border: 1px solid palette(highlight);
                         border-radius: %dpx; padding: 0; min-width: %dpx; min-height: %dpx;}
            QPushButton:hover {background: palette(alternate-base);}
        """ % (height // 2, width, height))

    def contextMenuEvent(self, event):
        menu = QMenu(self)
        sizes = {}
        for height in (30, 36, 44):
            action = menu.addAction(f"{height + 26} × {height}")
            action.setCheckable(True)
            action.setChecked(height == self.height())
            sizes[action] = height
        menu.addSeparator()
        reset = menu.addAction(tr("重置助手布局"))
        choice = menu.exec(event.globalPos())
        if choice is reset:
            changes = dict(button_height=36, button_position=None, panel_position=None, panel_size=None, panel_side=None)
        elif choice in sizes:
            changes = dict(button_height=sizes[choice])
        else:
            return
        self.preferences.update(changes)
        save_layout(**changes)
        self._set_button_size(changes["button_height"])
        self.position_panel()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._press = event.globalPosition().toPoint(), self.pos()
            self._moving = False
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self._press and event.buttons() & Qt.MouseButton.LeftButton:
            origin, position = self._press
            delta = event.globalPosition().toPoint() - origin
            if self._moving or delta.manhattanLength() >= QApplication.startDragDistance():
                self._moving = True
                self.setDown(False)
                self.move(fit_position(self.parentWidget(), self.size(), None, position + delta))
                return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._press = None
            if self._moving:
                self._moving = False
                self.remember_position(self)
                event.accept()
                return
        super().mouseReleaseEvent(event)

    def follow_panel(self):
        side = place_beside(self.panel, self, self.OPPOSITE.get(self._panel_side))
        self._panel_side = self.OPPOSITE.get(side)
        if side is None:
            self.move(fit_position(self.parentWidget(), self.size(), relative_position(self.panel), self.pos()))

    def _place_panel(self, preferred=None):
        self._panel_side = place_beside(self, self.panel, preferred)
        if self._panel_side is None:
            self.panel.move(fit_position(self.parentWidget(), self.panel.size(), relative_position(self), self.pos()))
        self.panel.raise_()

    def remember_position(self, widget, *, resized=False):
        changes = dict(button_position=relative_position(self), panel_position=None,
                       panel_side=self._panel_side if self.panel is not None else None)
        if resized:
            changes["panel_size"] = [widget.width(), widget.height()]
        self.preferences.update(changes)
        save_layout(**changes)

    def eventFilter(self, watched, event):
        if watched is self.parentWidget() and event.type() == QEvent.Type.Show:
            self.preferences = read_layout()
            self._set_button_size(self.preferences.get("button_height"))
        if watched is self.parentWidget() and event.type() in (QEvent.Type.Resize, QEvent.Type.Show):
            self.position_panel()
        if watched is self.parentWidget() and event.type() == QEvent.Type.Hide and self.panel is not None:
            self.panel.close()
        return super().eventFilter(watched, event)

    def position_panel(self):
        editor = self.parentWidget()
        # Use a single relative position, including layouts saved before linking.
        position = self.preferences.get("button_position") or self.preferences.get("panel_position")
        fallback = QPoint(editor.width() - self.width() - 24, editor.height() - self.height() - 24)
        self.move(fit_position(editor, self.size(), position, fallback))
        self.raise_()
        if self.panel is not None:
            size = self.preferences.get("panel_size")
            if not isinstance(size, list) or len(size) != 2 or not all(isinstance(v, int) and 0 < v < 65536 for v in size):
                size = [440, 570]
            requested = QSize(*size).expandedTo(self.panel.minimumSizeHint())
            self.panel.resize(requested.boundedTo(editor.size()))
            self._place_panel(self.preferences.get("panel_side"))

    def context(self):
        return (*self._read_context(), self._revision)

    def apply_current_field(self, expected, field, value):
        if self.apply_field is None or expected != self.context():
            return False
        return self.apply_field(expected[:-1], field, value)

    def refresh_context(self, *_args):
        self._revision += 1
        available = bool(self.context()[0])
        self.setVisible(available and self.panel is None)
        if self.panel is not None:
            if not available:
                self.panel.close()
            elif isinstance(self.panel, AssistantPanel):
                self.panel.reset()
            else:
                try:
                    self.panel.refresh_context()
                except Exception:
                    # A faulty optional provider must not interrupt field edits or autosave.
                    self.panel.deleteLater()

    def toggle_panel(self):
        if not self.context()[0]:
            return
        if self.panel is not None:
            self.panel.close()
            return
        registry = getattr(self.parentWidget(), "registry", None)
        try:
            service = registry.get_service("ai_chat") if registry is not None else None
            self.panel = AssistantChatPanel(self, service) if service is not None else AssistantPanel(self)
        except Exception:
            self.panel = AssistantPanel(self)
            self.panel.reply.setText(tr("无法读取 AI 配置或对话记录"))
        self.panel.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.panel.destroyed.connect(self.panel_closed)
        self.hide()
        self.position_panel()
        self.panel.show()
        if isinstance(self.panel, AssistantChatPanel):
            if self.panel.chat.control:
                self.panel.chat.input.setFocus()
        else:
            self.panel.input.setFocus()

    def panel_closed(self):
        self.panel = None
        self.setVisible(bool(self.context()[0]))
        self.raise_()
