"""Edit foreground colors for each log background mode."""
from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QColorDialog, QMessageBox

from basic.theme.manager import get_manager
from common.i18n import tr
from common.i18n.errors import error_message
from common.i18n.widgets import QComboBox, QFormLayout, QGroupBox, QPushButton
from .highlight import log_palette


class LogColorSettings(QGroupBox):
    def __init__(self):
        super().__init__(tr("日志颜色"))
        self.manager = get_manager()
        form = QFormLayout(self)
        self.mode = QComboBox()
        self.mode.addItem(tr("浅色背景"), "light")
        self.mode.addItem(tr("深色背景"), "dark")
        self.mode.setCurrentIndex(int(self.palette().color(QPalette.ColorRole.Base).lightness() < 128))
        form.addRow(self.mode)
        self.buttons = {}
        for key, label in (("time", "时间戳"), ("source", "来源标签"), ("stack", "调用栈"),
                           ("debug", "DEBUG / TRACE"), ("info", "INFO"), ("warn", "WARN"), ("error", "ERROR")):
            button = QPushButton()
            button.setAutoDefault(False)
            button.clicked.connect(lambda checked=False, role=key: self.choose(role))
            form.addRow(tr(label), button)
            self.buttons[key] = button
        reset = QPushButton(tr("恢复当前配色默认值"))
        reset.setAutoDefault(False)
        reset.clicked.connect(lambda: self.save({}))
        form.addRow(reset)
        self.mode.currentIndexChanged.connect(self.refresh)
        self.manager.log_colors_changed.connect(self.refresh)
        self.refresh()

    def refresh(self):
        colors = log_palette(self.mode.currentData(), self.manager.log_colors)
        for role, button in self.buttons.items():
            foreground, background = colors[role]
            surface = background or ("#232832" if self.mode.currentData() == "dark" else "#ffffff")
            button.setText(foreground)
            button.setStyleSheet(f"color: {foreground}; background-color: {surface};")

    def choose(self, role):
        mode = self.mode.currentData()
        initial = log_palette(mode, self.manager.log_colors)[role][0]
        color = QColorDialog.getColor(QColor(initial), self, tr("日志颜色"))
        if color.isValid():
            current = self.manager.log_colors.get(mode)
            self.save({**(current if isinstance(current, dict) else {}), role: color.name()})

    def save(self, colors):
        try:
            self.manager.save_log_colors(self.mode.currentData(), colors)
        except (OSError, ValueError) as error:
            QMessageBox.warning(self, tr("保存失败"), tr("操作失败：{0}", error_message(error)))
