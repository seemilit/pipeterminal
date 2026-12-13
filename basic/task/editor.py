"""Shared graph editing primitives and single-undo batch commits on the UI thread."""
from copy import deepcopy

from common.i18n import tr
from .graph import append_node, execution_plan


class WorkflowEditor:
    def __init__(self, page):
        self.page = page

    @staticmethod
    def insert(document, step, source, direction, old=None):
        incoming = {"left": "right", "right": "left", "top": "bottom", "bottom": "top"}[direction]
        if old is not None:
            document["links"].remove(old)
        append_node(document, step, source, direction, incoming)
        if old is not None:
            document["links"].append([step["node_id"], old[1], "", old[3]])

    @staticmethod
    def arrange(document):
        order, parents, _issues = execution_plan(document, check_connections=False, parallel=True)
        levels, layers = {}, {}
        for index in order:
            level = levels[index] = 1 + max((levels[parent] for parent in parents[index]), default=0)
            layers.setdefault(level, []).append(index)
        document["start_position"] = [40, 40]
        for level, indexes in layers.items():
            for column, index in enumerate(indexes):
                x = 40 + (column - (len(indexes) - 1) / 2) * 380
                document["steps"][index]["position"] = [x, 40 + level * 160]
        for link in document["links"]:
            link[2:] = ["", ""]

    def create(self, document, empty, index):
        page = self.page
        base = str(tr("未命名"))
        existing = {name.casefold() for name in page.store.list_names()}
        number = 1
        while True:
            name = base if number == 1 else f"{base} {number}"
            if name.casefold() not in existing:
                try:
                    page.store.create(name, document)
                    break
                except FileExistsError:
                    pass
            number += 1
        page._refresh_directory()
        page._load_task(name, selected=index)
        page._edit_history.remember(empty)

    def capture(self):
        page = self.page
        return page.current_name, page.assistant.context(), deepcopy(page._document)

    def check(self, snapshot):
        page = self.page
        if not page.isVisible() or snapshot != (page.current_name, page.assistant.context(), page._document):
            raise ValueError(tr("流程或选择已变化，请重新提问"))

    def locate(self, node):
        page = self.page
        for index, step in enumerate((page._document or {}).get("steps", [])):
            if step["node_id"] == node:
                page.flow_button.setChecked(True)
                page.parameter_button.setChecked(True)
                page._select_flow_step(index)
                page.flow.select_step(index)
                return
        raise ValueError(tr("流程或选择已变化，请重新提问"))

    def commit(self, snapshot, document, index):
        page = self.page
        self.check(snapshot)
        page.store.validate(document)
        if page._document is None:
            self.create(document, {"version": 3, "steps": [], "links": [], "start_position": [20, 20]}, index)
        else:
            # Keep existing undo/redo intact if the snapshot exceeds the history budget.
            if page._edit_history._snapshot(page._document) is None:
                raise ValueError(tr("无法创建撤销记录"))
            page._remember_edit()
            page._document = document
            page._dirty = True
            page._artifacts = {}
            page._populate_steps(index)
            if not page._autosave():
                page._update_state()
        page.flow_button.setChecked(True)
        page._edit_step()
        page.flow.select_step(index)
        return page._edit_history.undo_stack[-1], page._dirty

    def undo(self, token):
        page = self.page
        stack = page._edit_history.undo_stack
        if not stack or stack[-1] is not token:
            raise ValueError(tr("流程或选择已变化，请重新提问"))
        page._restore_edit()
