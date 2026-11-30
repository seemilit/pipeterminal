"""Inline editor for the selected workflow step."""

from PySide6.QtCore import Signal, Qt
from PySide6.QtWidgets import QFormLayout, QFrame, QHBoxLayout, QPlainTextEdit, QScrollArea, QStackedWidget, QVBoxLayout

from common.qt.file_dialog import choose_directory
from common.i18n import tr
from common.i18n.widgets import QComboBox, QLabel, QLineEdit, QPushButton

from .git.schema import FIELD_LABELS, POLICIES, STEP_FIELDS
from .execution.editor import ExecutionParameterEditor
from .shell_panel import ShellPanelEditor
from .health import HealthParameterEditor
from .wait import WaitParameterEditor
from .upload import STEP_LABELS as UPLOAD_LABELS, UploadParameterEditor
from .execution.schema import STEP_LABELS as EXECUTION_LABELS
from .schema import node_display_name
from .validation import missing_parameters_message
from .views import parameter_summary


class TaskParameterEditor(QFrame):
    changed = Signal(object)
    name_changed = Signal(str)

    def __init__(self, parent=None, services=None, *, inline=False):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self.required_notice = None
        if inline:
            self.setObjectName("taskInspectorForm")
            layout.setContentsMargins(14, 14, 14, 14)
            layout.setSpacing(14)
            self.required_notice = QLabel()
            self.required_notice.setObjectName("taskInspectorWarning")
            self.required_notice.setTextFormat(Qt.TextFormat.PlainText)
            self.required_notice.setWordWrap(True)
            self.required_notice.hide()
            layout.addWidget(self.required_notice)
        self.notice = QLabel(tr("选择节点后可直接修改参数"))
        self.notice.setWordWrap(True)
        layout.addWidget(self.notice)
        self.name_form = QFrame()
        name_layout = QFormLayout(self.name_form)
        name_layout.setContentsMargins(0, 0, 0, 0)
        name_layout.setRowWrapPolicy(QFormLayout.RowWrapPolicy.WrapAllRows)
        self.name_field = QLineEdit()
        self.name_field.textEdited.connect(self.name_changed.emit)
        name_label = QLabel(tr("节点名称（选填）"))
        name_label.setBuddy(self.name_field)
        name_layout.addRow(name_label, self.name_field)
        layout.addWidget(self.name_form)
        self.form_widget = QFrame()
        form = QFormLayout(self.form_widget)
        form.setContentsMargins(0, 0, 0, 0)
        form.setRowWrapPolicy(QFormLayout.RowWrapPolicy.WrapAllRows)
        if inline:
            form.setVerticalSpacing(10)
        self.fields = {}
        self.rows = {}
        self._step_type = None
        for key, label in FIELD_LABELS.items():
            if key == "CONFLICT_POLICY":
                continue
            field = QLineEdit()
            if key.endswith("BRANCH"):
                field.setPlaceholderText(tr("选填，留空使用对应目录的当前分支"))
            self.fields[key] = field
            field.textEdited.connect(self._changed)
            row = QHBoxLayout()
            row.addWidget(field, 1)
            if key.endswith("PROJECT_PATH"):
                button = QPushButton(tr("选择目录"))
                button.clicked.connect(lambda _checked=False, control=field: self._choose(control))
                row.addWidget(button)
            container = QFrame()
            container.setLayout(row)
            row.setContentsMargins(0, 0, 0, 0)
            caption = QLabel(tr(label))
            self.rows[key] = (caption, container)
            form.addRow(caption, container)
        self.policy = QComboBox()
        for value, label in POLICIES.items():
            self.policy.addItem(tr(label), value)
        self.policy.currentIndexChanged.connect(self._changed)
        self.policy_label = QLabel(tr("冲突处理"))
        form.addRow(self.policy_label, self.policy)
        layout.addWidget(self.form_widget)
        self.execution = ExecutionParameterEditor(services, self, stacked=inline)
        self.execution.changed.connect(self.changed.emit)
        if inline:
            self.execution_section = self.execution
        else:
            self.execution_section = QScrollArea()
            self.execution_section.setWidgetResizable(True)
            self.execution_section.setWidget(self.execution)
        layout.addWidget(self.execution_section, 1)
        self.upload = UploadParameterEditor(services, self)
        self.upload.changed.connect(self.changed.emit)
        layout.addWidget(self.upload)
        self.wait = WaitParameterEditor(self)
        self.wait.changed.connect(self.changed.emit)
        layout.addWidget(self.wait)
        self.health = HealthParameterEditor(services, self)
        self.health.changed.connect(self.changed.emit)
        layout.addWidget(self.health)
        self.shell_panel = ShellPanelEditor(services, self)
        self.shell_panel.changed.connect(self.changed.emit)
        layout.addWidget(self.shell_panel)
        layout.addStretch()
        self.display_step(None)

    def set_required_notice(self, message):
        if self.required_notice is not None:
            self.required_notice.setText(message)
            self.required_notice.setVisible(bool(message))

    def display_step(self, step, editable=True):
        self._step_type = step["type"] if step is not None else None
        name = step.get("name") if step is not None else None
        self.name_form.setVisible(step is not None)
        self.name_field.setEnabled(editable)
        self.name_field.setText(name if isinstance(name, str) else "")
        remote_step = self._step_type in EXECUTION_LABELS
        self.execution_section.setVisible(remote_step)
        self.execution.setEnabled(editable)
        upload_step = self._step_type in UPLOAD_LABELS
        self.upload.setVisible(upload_step)
        self.upload.setEnabled(editable)
        wait_step = self._step_type == "WAIT"
        self.wait.setVisible(wait_step)
        self.wait.setEnabled(editable)
        health_step = self._step_type == "HEALTH_CHECK"
        self.health.setVisible(health_step)
        self.health.setEnabled(editable)
        shell_step = self._step_type == "OPEN_SHELL"
        self.shell_panel.setVisible(shell_step)
        self.shell_panel.setEnabled(editable)
        if shell_step:
            self.shell_panel.display_step(step)
            self.form_widget.hide()
            self.notice.hide()
            return
        if health_step:
            self.health.display_step(step)
            self.form_widget.hide()
            self.notice.hide()
            return
        if wait_step:
            self.wait.display_step(step)
            self.form_widget.hide()
            self.notice.hide()
            return
        if upload_step:
            self.upload.display_step(step)
            self.form_widget.hide()
            self.notice.hide()
            return
        if remote_step:
            self.execution.display_step(step)
            self.form_widget.hide()
            self.notice.hide()
            return
        self.policy_label.setVisible(self._step_type != "MAVEN_BUILD")
        self.policy.setVisible(self._step_type != "MAVEN_BUILD")
        supported = self._step_type in STEP_FIELDS
        self.form_widget.setVisible(supported)
        self.form_widget.setEnabled(editable)
        self.notice.setVisible(not supported)
        for key, field in self.fields.items():
            for widget in self.rows[key]:
                widget.setVisible(key in STEP_FIELDS.get(self._step_type, ()))
            value = step.get("properties", {}).get(key, "600" if key == "BUILD_TIMEOUT" else "artifact" if key == "ARTIFACT_NAME" else "") if supported else ""
            field.setText(value if isinstance(value, str) else "")
        self.policy.blockSignals(True)
        policy = step.get("properties", {}).get("CONFLICT_POLICY", "rollback") if supported else "rollback"
        self.policy.setCurrentIndex(max(0, self.policy.findData(policy)))
        self.policy.blockSignals(False)

    def values(self):
        if self._step_type == "OPEN_SHELL":
            return self.shell_panel.values()
        if self._step_type == "HEALTH_CHECK":
            return self.health.values()
        if self._step_type == "WAIT":
            return self.wait.values()
        if self._step_type in UPLOAD_LABELS:
            return self.upload.values()
        if self._step_type in EXECUTION_LABELS:
            return self.execution.values()
        values = {key: self.fields[key].text().strip() for key in STEP_FIELDS.get(self._step_type, ())}
        if self._step_type != "MAVEN_BUILD":
            values["CONFLICT_POLICY"] = self.policy.currentData()
        return values

    def _choose(self, field):
        directory = choose_directory(self, tr("选择目录"), field.text())
        if directory:
            field.setText(directory)
            self._changed()

    def _changed(self, *_args):
        if self._step_type in STEP_FIELDS:
            self.changed.emit(self.values())


class TaskParameterInspector(QFrame):
    changed = Signal(object)
    name_changed = Signal(str)

    def __init__(self, parent=None, *, services=None):
        super().__init__(parent)
        self.setObjectName("taskPanel")
        self.setFrameShape(QFrame.Shape.StyledPanel)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(1, 1, 1, 1)
        layout.setSpacing(0)

        header = QFrame()
        header.setObjectName("taskInspectorHeader")
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(14, 12, 14, 12)
        header_layout.setSpacing(4)
        self._heading = QLabel(tr("编辑参数"))
        self._heading.setObjectName("taskInspectorContext")
        header_layout.addWidget(self._heading)
        self._title = QLabel()
        self._title.setTextFormat(Qt.TextFormat.PlainText)
        self._title.setObjectName("taskInspectorTitle")
        self._title.setWordWrap(True)
        header_layout.addWidget(self._title)
        self._type = QLabel()
        self._type.setObjectName("taskInspectorContext")
        self._type.setWordWrap(True)
        header_layout.addWidget(self._type)
        layout.addWidget(header)

        self._editor = TaskParameterEditor(services=services, inline=True)
        self._editor.changed.connect(self.changed.emit)
        self._editor.name_changed.connect(self.name_changed.emit)
        self._scroll = QScrollArea()
        self._scroll.setObjectName("taskInspectorScroll")
        self._scroll.setFrameShape(QFrame.Shape.NoFrame)
        self._scroll.setWidgetResizable(True)
        self._scroll.setWidget(self._editor)
        self._overview = QPlainTextEdit()
        self._overview.setObjectName("taskParameterPreview")
        self._overview.setReadOnly(True)
        self._body = QStackedWidget()
        self._body.addWidget(self._scroll)
        self._body.addWidget(self._overview)
        layout.addWidget(self._body, 1)
        self._node_id = None

    def display_step(self, step, index=None, *, artifact_options=None, artifact_results=None):
        if artifact_options is not None:
            self._editor.upload.artifact_options = artifact_options
        if artifact_results is not None:
            self._editor.upload.artifact_results = artifact_results
        self._editor.display_step(step)
        self.refresh_step(step, index)

    def refresh_step(self, step, index):
        node_id = step.get("node_id") if step is not None else None
        if node_id != self._node_id:
            self._node_id = node_id
            self._scroll.verticalScrollBar().setValue(0)
            self._scroll.horizontalScrollBar().setValue(0)
        if step is None or index is None:
            return
        self._heading.setText(tr("编辑参数"))
        self._title.setText(tr("{0}. {1}", index + 1, node_display_name(step)))
        custom_name = bool(step.get("name"))
        if custom_name:
            self._type.setText(node_display_name({"type": step["type"]}))
        self._type.setVisible(custom_name)
        self._editor.set_required_notice(missing_parameters_message(step))
        self._body.setCurrentWidget(self._scroll)

    def show_overview(self, steps):
        self._heading.setText(tr("流程概览"))
        self._title.setText(tr("全部步骤"))
        self._type.setText(tr("步骤数量：{0}", len(steps)))
        self._type.show()
        summary = parameter_summary(steps)
        if self._overview.toPlainText() != summary:
            self._overview.setPlainText(summary)
        self._body.setCurrentWidget(self._overview)

    def values(self):
        return self._editor.values()

    def refresh_artifacts(self, artifacts):
        self._editor.upload.artifact_results = artifacts
        self._editor.upload.refresh_jars()
