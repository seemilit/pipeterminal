"""Application settings and the public license-activation entry point."""

from PySide6.QtCore import QSignalBlocker, Qt
from PySide6.QtWidgets import QButtonGroup, QFrame, QHBoxLayout, QMessageBox, QScrollArea, QStackedWidget, QVBoxLayout, QWidget

from basic.ai.assistant import AssistantButton
from basic.log.color_settings import LogColorSettings
from basic.shell.preferences import FILE_PANEL_POSITIONS, ShellPreferences
from basic.theme.manager import get_manager as get_theme_manager
from basic.theme.dialog import ThemeDialog
from common.i18n import LANGUAGES, current_language, tr
from common.i18n.manager import get_manager as get_language_manager
from common.i18n.widgets import QCheckBox, QComboBox, QDialog, QGroupBox, QLabel, QLineEdit, QPushButton
from common.licensing.model import LicenseError
from common.licensing.translations import EXCHANGE_ERRORS

from common.i18n.errors import error_message


_STATUS_TEXT = {
    **EXCHANGE_ERRORS,
    "free": "未激活", "valid": "授权有效", "expired": "授权已过期",
    "not_yet_valid": "授权尚未生效", "invalid": "授权码无效", "unconfigured": "尚未配置授权验证公钥",
}


class SettingsDialog(QDialog):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle(tr("设置"))
        self.setObjectName("settingsDialog")
        self.resize(840, 620)
        self.setMinimumSize(600, 420)
        self._authorization = None
        self.assistant = None
        self._connection_preferences = None
        self._log_service = None
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        body = QHBoxLayout()
        body.setContentsMargins(0, 0, 0, 0)
        body.setSpacing(0)
        layout.addLayout(body, 1)
        navigation = QFrame()
        navigation.setObjectName("settingsNavigation")
        navigation.setMinimumWidth(172)
        self._navigation = QVBoxLayout(navigation)
        self._navigation.setContentsMargins(10, 16, 10, 16)
        self._navigation.setSpacing(4)
        self._navigation.addStretch(1)
        body.addWidget(navigation)
        self._pages = QStackedWidget()
        self._pages.setObjectName("settingsPages")
        body.addWidget(self._pages, 1)
        self._section_buttons = QButtonGroup(self)
        self._section_buttons.idClicked.connect(self._select_section)
        general, general_button = self._add_section("常规")
        language_group = QGroupBox(tr("语言"))
        language_row = QHBoxLayout(language_group)
        language_label = QLabel(tr("语言："))
        self._languages = QComboBox()
        for code, name in LANGUAGES.items():
            self._languages.addItem(name, code)
        language_label.setBuddy(self._languages)
        language_row.addWidget(language_label)
        language_row.addStretch(1)
        language_row.addWidget(self._languages)
        self._refresh_language()
        self._languages.activated.connect(self._save_language)
        get_language_manager().language_changed.connect(self._refresh_language)
        general.addWidget(language_group)
        appearance_page, _ = self._add_section("外观")
        self._theme_editor = ThemeDialog(self, embedded=True)
        appearance_page.addWidget(self._theme_editor)
        self._shell_preferences = ShellPreferences.for_path(get_theme_manager().settings_path)
        shell_group = QGroupBox(tr("Shell 文件面板"))
        shell_row = QHBoxLayout(shell_group)
        label = QLabel(tr("面板位置"))
        self.file_panel_position = QComboBox()
        for position, label_text in FILE_PANEL_POSITIONS.items():
            self.file_panel_position.addItem(tr(label_text), position)
        label.setBuddy(self.file_panel_position)
        shell_row.addWidget(label)
        shell_row.addStretch(1)
        shell_row.addWidget(self.file_panel_position)
        self._refresh_file_panel_position(self._shell_preferences.read_file_panel_position())
        self.file_panel_position.activated.connect(self._save_file_panel_position)
        self._shell_preferences.file_panel_position_changed.connect(self._refresh_file_panel_position)
        appearance_page.addWidget(shell_group)
        appearance_page.addWidget(LogColorSettings())
        self._plus_settings = QWidget()
        plus_layout = QVBoxLayout(self._plus_settings)
        plus_layout.setContentsMargins(0, 0, 0, 0)
        # The appearance provider inserts its controls before this anchor.
        self._plus_settings.help_group = QWidget()
        self._plus_settings.help_group.hide()
        plus_layout.addWidget(self._plus_settings.help_group)
        appearance_page.addWidget(self._plus_settings)
        self._plus_settings.hide()
        privacy_page, self._privacy_button = self._add_section("隐私")
        self.login_group = QGroupBox(tr("登录信息"))
        login_layout = QVBoxLayout(self.login_group)
        self.hide_username = QCheckBox(tr("隐藏登录账号"))
        self.hide_username.toggled.connect(self._save_username_visibility)
        login_layout.addWidget(self.hide_username)
        self.login_group.hide()
        privacy_page.addWidget(self.login_group)
        self._lan_page, _ = self._add_section("局域网协作")
        authorization_page, self._authorization_button = self._add_section("授权")
        group = QGroupBox(tr("授权"))
        self.authorization_group = group
        self.authorization_group.hide()
        content = QVBoxLayout(group)
        content.setSpacing(12)
        self.state = QLabel()
        self.development = QLabel()
        self.holder = QLabel()
        self.expiration = QLabel()
        self.restart = QLabel(tr("授权变化将在重启后生效"))
        self.restart.setObjectName("secondaryText")
        for label in (self.state, self.development, self.holder, self.expiration, self.restart):
            label.setWordWrap(True)
            content.addWidget(label)
        content.addWidget(QLabel(tr("授权码")))
        self.code = QLineEdit()
        self.code.setMaxLength(12000)
        self.code.setPlaceholderText(tr("请输入 16 位兑换码或离线授权码"))
        content.addWidget(self.code)
        actions = QHBoxLayout()
        self.activate_button = QPushButton(tr("激活"))
        self.remove_button = QPushButton(tr("移除授权"))
        self.activate_button.clicked.connect(self._activate)
        self.remove_button.clicked.connect(self._remove)
        actions.addStretch(1)
        actions.addWidget(self.activate_button)
        actions.addWidget(self.remove_button)
        content.addLayout(actions)
        authorization_page.addWidget(group)
        self._updates_page, self._updates_button = self._add_section("软件更新")
        self._updates_widget = None
        self._updates_button.hide()
        help_page, _ = self._add_section("帮助与诊断")
        self.help_group = QGroupBox(tr("帮助"))
        help_layout = QHBoxLayout(self.help_group)
        self.about_button = QPushButton(tr("关于 PipeTerminal"))
        help_layout.addWidget(self.about_button)
        help_layout.addStretch(1)
        help_page.addWidget(self.help_group)
        self.help_group.hide()
        self.diagnostics_group = QGroupBox(tr("诊断"))
        diagnostics_layout = QHBoxLayout(self.diagnostics_group)
        diagnostics = QPushButton(tr("查看诊断日志"))
        diagnostics.clicked.connect(self._open_diagnostics)
        diagnostics_layout.addWidget(diagnostics)
        diagnostics_layout.addStretch(1)
        self.diagnostics_group.hide()
        help_page.addWidget(self.diagnostics_group)
        self._privacy_button.hide()
        self._authorization_button.hide()
        general_button.setChecked(True)
        self._refresh()

    def _add_section(self, title):
        page = QWidget()
        content = QVBoxLayout(page)
        content.setContentsMargins(24, 20, 24, 24)
        content.setSpacing(16)
        heading = QLabel(tr(title))
        heading.setObjectName("settingsSectionTitle")
        content.addWidget(heading)
        content.setAlignment(Qt.AlignmentFlag.AlignTop)
        scroll = QScrollArea()
        scroll.setObjectName("settingsScroll")
        scroll.setProperty("assistantSection", title)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setWidgetResizable(True)
        scroll.setWidget(page)
        index = self._pages.addWidget(scroll)
        button = QPushButton(tr(title))
        button.setObjectName("settingsNavButton")
        button.setCheckable(True)
        button.setAutoDefault(False)
        self._section_buttons.addButton(button, index)
        self._navigation.insertWidget(self._navigation.count() - 1, button)
        return content, button

    def _assistant_context(self):
        section = self._pages.currentWidget().property("assistantSection")
        if getattr(self, "registry", None) is not None and self.registry.get_service("ai_chat") is not None:
            return f"settings:{section}", tr(section)
        if section == "外观":
            return "appearance", tr("外观"), self._theme_editor.choices.currentIndex()
        ordinary = {"常规": "general", "隐私": "privacy", "局域网协作": "lan", "帮助与诊断": "help"}
        if section in ordinary:
            return ordinary[section], tr(section)
        return "", ""

    def _apply_assistant_field(self, target, field, value):
        from basic.theme.palettes import THEMES

        if target != self._assistant_context() or target[0] != "appearance" or field != "theme" or value not in THEMES:
            return False
        choices = self._theme_editor.choices
        index = choices.findData(value)
        if index < 0:
            return False
        choices.setCurrentIndex(index)
        return True

    def _select_section(self, index):
        if index != self._pages.currentIndex() and self._theme_editor.isVisible():
            self._theme_editor.restore_preview()
        self._pages.setCurrentIndex(index)

    def done(self, result):
        if self.assistant is not None and self.assistant.panel is not None:
            self.assistant.panel.close()
        if self._theme_editor.isVisible():
            self._theme_editor.restore_preview()
        super().done(result)

    def _refresh_language(self, _language=None):
        with QSignalBlocker(self._languages):
            self._languages.setCurrentIndex(self._languages.findData(current_language()))

    def _save_language(self, _index):
        try:
            get_language_manager().set_language(self._languages.currentData())
        except OSError as error:
            self._refresh_language()
            QMessageBox.critical(self, tr("保存失败"), tr("无法保存语言设置") + f"\n{error_message(error)}")

    def bind_registry(self, registry) -> None:
        from basic.lan_queue.page import attach_queue_ui
        from .update_ui import UpdateSettings

        self.registry = registry
        updates = registry.get_service("updates")
        if updates is not None and self._updates_widget is None:
            self._updates_widget = UpdateSettings(updates, self)
            self._updates_page.addWidget(self._updates_widget)
            self._updates_button.show()
        if self.assistant is None:
            self.assistant = AssistantButton(self, self._assistant_context, apply_field=self._apply_assistant_field)
            self.assistant.setAutoDefault(False)
            self._pages.currentChanged.connect(self.assistant.refresh_context)
            self._theme_editor.choices.currentIndexChanged.connect(self.assistant.refresh_context)
            self.assistant.refresh_context()
        self._lan_preferences = attach_queue_ui(self._lan_page, registry, settings=True)
        self._connection_preferences = registry.get_service("connection")
        self._log_service = registry.get_service("log")
        self.diagnostics_group.setVisible(self._log_service is not None)
        if self._connection_preferences is not None:
            with QSignalBlocker(self.hide_username):
                self.hide_username.setChecked(self._connection_preferences.read_username_hidden())
            self.login_group.show()
            self._privacy_button.show()
        show_about = registry.get_service("show_about")
        if show_about is not None:
            self.about_button.clicked.connect(lambda: show_about(self))
            self.help_group.show()
        appearance = registry.get_service("window_appearance")
        if appearance is not None:
            appearance.attach_settings(self._plus_settings, has_help=False)
            self._plus_settings.show()
        self._authorization = registry.get_service("authorization") if registry.has_paid_features else None
        self.authorization_group.setVisible(self._authorization is not None)
        self._authorization_button.setVisible(self._authorization is not None)
        if self._authorization is not None:
            self._authorization.changed.connect(self._refresh)
        self._refresh()

    def _open_diagnostics(self) -> None:
        from app import crash_log
        from basic.log.browser import LogBrowserDialog
        from basic.log.store import LogStore

        service = self._log_service
        conf = service.store.directory.parent
        path = crash_log.crash_log_path or conf.parent / "logs" / "error.log"
        errors = LogStore(path.parent)
        task_logs = LogStore(conf / "task_history" / "logs")
        sources = {
            "应用报错": (lambda: [(path.name, path.name)] if path.is_file() else [], errors.read, errors.directory),
            "日志归档": (service.store.list_logs, service.store.read, service.store.directory),
            "旧任务日志": (task_logs.list_logs, task_logs.read, task_logs.directory),
        }
        dialog = LogBrowserDialog(
            tr("诊断"), service, sources, self, show_folder=True,
            deletions={"日志归档": (service.store.delete, service.is_active), "旧任务日志": (task_logs.delete, None)},
        )
        try:
            dialog.exec()
        finally:
            dialog.deleteLater()

    def _refresh_file_panel_position(self, position):
        self.file_panel_position.setCurrentIndex(self.file_panel_position.findData(position))

    def _save_file_panel_position(self, index):
        try:
            self._shell_preferences.save_file_panel_position(self.file_panel_position.itemData(index))
        except (OSError, ValueError) as error:
            self._refresh_file_panel_position(self._shell_preferences.read_file_panel_position())
            QMessageBox.warning(self, tr("保存失败"), tr("操作失败：{0}", error_message(error)))

    def _save_username_visibility(self, hidden: bool) -> None:
        if self._connection_preferences is None:
            return
        try:
            self._connection_preferences.save_username_hidden(hidden)
        except (OSError, ValueError) as error:
            with QSignalBlocker(self.hide_username):
                self.hide_username.setChecked(self._connection_preferences.read_username_hidden())
            QMessageBox.warning(self, tr("设置"), tr("操作失败：{0}", error_message(error)))

    def _refresh(self) -> None:
        manager = self._authorization
        self.activate_button.setEnabled(manager is not None)
        self.remove_button.setEnabled(manager is not None)
        if manager is None:
            self.state.setText(tr("授权不可用"))
            for label in (self.development, self.holder, self.expiration, self.restart):
                label.hide()
            return
        status = manager.active_status if manager.development is not None and not manager.restart_required else manager.saved_status
        self.state.setText(tr("授权状态：{0}", tr(_STATUS_TEXT[status])))
        self.development.setVisible(manager.development is not None)
        if manager.development is not None:
            mode = {"all": "全部功能", "free": "模拟免费", "licensed": "模拟有效", "expired": "模拟过期"}
            self.development.setText(tr("开发模式：{0}", tr(mode[manager.development.mode])))
        grant = manager.displayed_grant
        for label in (self.holder, self.expiration):
            label.setVisible(grant is not None)
        if grant is not None:
            self.holder.setText(tr("授权用户：{0}", grant.holder))
            self.expiration.setText(tr("到期时间：{0}", grant.expires_at.astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")))
        self.restart.setVisible(manager.restart_required)

    def _activate(self) -> None:
        if self._authorization is None:
            return
        try:
            self._authorization.activate(self.code.text())
        except LicenseError as exc:
            QMessageBox.warning(self, tr("授权"), tr(_STATUS_TEXT.get(exc.reason, "授权码无效")))
        except (OSError, ValueError) as exc:
            QMessageBox.warning(self, tr("授权"), tr("操作失败：{0}", error_message(exc)))
        else:
            self.code.clear()
            QMessageBox.information(self, tr("授权"), tr("授权已保存，请重启应用后生效"))

    def _remove(self) -> None:
        if self._authorization is None:
            return
        try:
            self._authorization.remove()
        except OSError as exc:
            QMessageBox.warning(self, tr("授权"), tr("操作失败：{0}", error_message(exc)))
        else:
            self.code.clear()
            QMessageBox.information(self, tr("授权"), tr("授权已移除，请重启应用后生效"))
