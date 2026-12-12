"""Offline manual with a searchable chapter tree and one topic per page."""

import re
from pathlib import Path

from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QBrush, QColor, QDesktopServices, QFont, QTextBlockFormat, QTextCharFormat, QTextCursor, QTextFormat, QTextLength
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QSplitter, QTextBrowser, QTextEdit, QTreeWidget, QTreeWidgetItem,
    QVBoxLayout, QWidget,
)

from common.i18n import current_language, tr
from common.i18n.widgets import QDialog, QLabel, QLineEdit, QPushButton


class GuideDialog(QDialog):
    def __init__(self, directory: Path, parent: QWidget) -> None:
        super().__init__(parent)
        self.setWindowTitle(tr("使用手册"))
        self.setWindowFlag(Qt.WindowType.WindowMaximizeButtonHint)
        self.resize(1120, 760)
        localized = directory / current_language()
        pages = ("README", "workflows", "nodes", "hosts", "settings", "troubleshooting")
        self.directory = localized if all((localized / f"{page}.md").is_file() for page in pages) else directory
        self.topics = []
        self.anchors = {}
        self.sections = {}
        self.anchor = ""
        self._heading_position = 0
        self.history = []
        self.current = None
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        split = QSplitter(Qt.Orientation.Horizontal)
        split.setChildrenCollapsible(False)
        layout.addWidget(split)

        sidebar = QWidget()
        sidebar.setMinimumWidth(215)
        nav = QVBoxLayout(sidebar)
        nav.setContentsMargins(14, 18, 10, 14)
        nav.setSpacing(12)
        self.search = QLineEdit()
        self.search.setPlaceholderText(tr("搜索章节或正文"))
        self.search.setClearButtonEnabled(True)
        nav.addWidget(self.search)
        self.empty = QLabel(tr("没有匹配的章节"))
        self.empty.hide()
        nav.addWidget(self.empty)
        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.tree.setExpandsOnDoubleClick(False)
        self.tree.setIndentation(13)
        self.tree.setFrameShape(QFrame.Shape.NoFrame)
        self.tree.setStyleSheet("""
            QTreeWidget { background: transparent; border: none; outline: none; font-size: 13px; }
            QTreeWidget::item { height: 28px; padding-left: 4px; border-radius: 5px; }
            QTreeWidget::item:hover { background: rgba(64, 135, 245, 22); }
            QTreeWidget::item:selected { background: palette(highlight); color: palette(highlighted-text); }
        """)
        nav.addWidget(self.tree, 1)
        split.addWidget(sidebar)

        article = QWidget()
        body = QVBoxLayout(article)
        body.setContentsMargins(26, 16, 26, 16)
        body.setSpacing(14)
        header = QHBoxLayout()
        self.back = QPushButton(tr("返回"))
        self.back.clicked.connect(self._back)
        header.addWidget(self.back)
        self.chapter = QLabel()
        header.addWidget(self.chapter)
        header.addStretch()
        self.position = QLabel()
        header.addWidget(self.position)
        body.addLayout(header)
        self.reader = QTextBrowser()
        self.reader.setOpenLinks(False)
        self.reader.anchorClicked.connect(self._follow)
        self.reader.setFrameShape(QFrame.Shape.NoFrame)
        self.reader.setStyleSheet("QTextBrowser { border: none; border-radius: 8px; background: palette(base); }")
        font = self.reader.font()
        font.setPixelSize(14)
        self.reader.document().setDefaultFont(font)
        self.reader.document().setDocumentMargin(20)
        body.addWidget(self.reader, 1)
        footer = QHBoxLayout()
        self.previous = QPushButton()
        self.next = QPushButton()
        self.previous.clicked.connect(lambda: self._open(self.current - 1))
        self.next.clicked.connect(lambda: self._open(self.current + 1))
        footer.addWidget(self.previous)
        footer.addStretch()
        footer.addWidget(self.next)
        body.addLayout(footer)
        for button in (self.previous, self.next, self.back):
            button.setAutoDefault(False)
        split.addWidget(article)
        split.setSizes([302, 818])
        split.setStretchFactor(1, 1)
        self._index()
        self.tree.itemClicked.connect(self._activate)
        self.tree.itemActivated.connect(self._activate_page)
        self.search.textChanged.connect(self._filter)
        if self.topics:
            self._open(0)
        else:
            self.reader.setPlainText(tr("找不到使用手册"))
            self.previous.hide()
            self.next.hide()
            self.back.hide()

    def _index(self) -> None:
        chapters = (
            ("入门", "README.md"),
            ("流程", "workflows.md"),
            ("主机", "hosts.md"),
            ("设置", "settings.md"),
        )
        for title, name in chapters:
            path = self.directory / name
            if not path.is_file():
                continue
            group = QTreeWidgetItem(self.tree, [tr(title)])
            font = group.font(0)
            font.setWeight(QFont.Weight.DemiBold)
            group.setFont(0, font)
            self._sections(group, path)

    def _sections(self, group, path, ancestors=()) -> None:
        _, *sections = re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)
        for section in sections:
            title, _, body = section.partition("\n")
            parts = re.split(r"^### ", body, flags=re.M)
            parent = group
            if len(parts) > 1:
                parent = QTreeWidgetItem(group, [title])
                pages = parts[1:]
            else:
                pages = [section]
            for page in pages:
                heading, _, text = page.partition("\n")
                # Linked headings insert a separate chapter at its reading position.
                link = re.fullmatch(r"\[([^\]]+)\]\(([\w-]+\.md)\)", heading)
                if link:
                    child = path.with_name(link[2])
                    if child.is_file() and child not in (*ancestors, path):
                        branch = QTreeWidgetItem(parent, [link[1]])
                        self._sections(branch, child, (*ancestors, path))
                    continue
                item = QTreeWidgetItem(parent, [heading])
                item.setToolTip(0, heading)
                index = len(self.topics)
                item.setData(0, Qt.ItemDataRole.UserRole, index)
                self.topics.append((path, item, text.strip()))
                self.anchors[path, self._slug(heading)] = (index, "")
                # Keep the whole article in the reader. Children only change its scroll position.
                lead, *subsections = re.split(r"^#### ", text, flags=re.M)
                item.setData(0, Qt.ItemDataRole.UserRole + 1, lead.casefold())
                for subsection in subsections:
                    title, _, content = subsection.partition("\n")
                    anchor = self._slug(title)
                    child = QTreeWidgetItem(item, [title])
                    child.setToolTip(0, title)
                    child.setData(0, Qt.ItemDataRole.UserRole, index)
                    child.setData(0, Qt.ItemDataRole.UserRole + 1, content.casefold())
                    self.sections[index, anchor] = child
                    self.anchors[path, anchor] = (index, anchor)

    @staticmethod
    def _slug(title):
        return re.sub(r"[^\w -]", "", title.casefold()).replace(" ", "-")

    @staticmethod
    def _parents(item):
        parent = item.parent()
        while parent is not None:
            yield parent
            parent = parent.parent()

    def _filter(self, query: str) -> None:
        query = query.strip().casefold()
        dark = self.tree.palette().base().color().lightness() < 128
        match_color = QBrush(QColor("#ffd580" if dark else "#924000"))

        def filter_branch(item, prefix):
            label = prefix + " " + item.text(0).casefold()
            matches = [filter_branch(item.child(i), label) for i in range(item.childCount())]
            content = item.data(0, Qt.ItemDataRole.UserRole + 1) or ""
            visible = any(matches) or query in label or query in content
            direct = bool(query) and (query in item.text(0).casefold() or query in content)
            font = item.font(0)
            normal = QFont.Weight.DemiBold if item.parent() is None else self.tree.font().weight()
            font.setWeight(QFont.Weight.Bold if direct else normal)
            item.setFont(0, font)
            item.setForeground(0, match_color if direct else QBrush())
            if matches:
                item.setExpanded(visible and (bool(query) or item in active))
            item.setHidden(not visible)
            return visible

        active = []
        if self.current is not None:
            page = self.topics[self.current][1]
            active = [page, *self._parents(page)]
        results = [filter_branch(self.tree.topLevelItem(i), "") for i in range(self.tree.topLevelItemCount())]
        self.empty.setVisible(not any(results))
        self._highlight_matches()

    def _activate(self, item, _column) -> None:
        if item.data(0, Qt.ItemDataRole.UserRole) is None:
            item.setExpanded(not item.isExpanded())
        else:
            self._activate_page(item, _column)

    def _activate_page(self, item, _column) -> None:
        index = item.data(0, Qt.ItemDataRole.UserRole)
        if index is not None:
            anchor = "" if item is self.topics[index][1] else self._slug(item.text(0))
            self._open(index, anchor)

    def _open(self, index: int, anchor: str = "", remember: bool = True) -> None:
        if not 0 <= index < len(self.topics):
            return
        changed = index != self.current
        if remember and self.current is not None and (changed or anchor != self.anchor):
            self.history.append((self.current, self.anchor, self.reader.verticalScrollBar().value()))
        self.current = index
        self.anchor = anchor
        path, item, text = self.topics[index]
        selected = self.sections.get((index, anchor), item)
        if selected.isHidden():
            self.search.clear()
        parents = list(self._parents(item))
        for parent in reversed(parents):
            parent.setExpanded(True)
        item.setExpanded(True)
        self.tree.setCurrentItem(selected)
        self.tree.scrollToItem(selected)
        self.chapter.setText("   /   ".join(parent.text(0) for parent in reversed(parents)))
        self.position.setText(f"{index + 1}  /  {len(self.topics)}")
        self.back.setEnabled(bool(self.history))
        for button, target, label in (
            (self.previous, index - 1, tr("上一节")),
            (self.next, index + 1, tr("下一节")),
        ):
            valid = 0 <= target < len(self.topics)
            button.setVisible(valid)
            if valid:
                button.setText(f"{label}  ·  {self.topics[target][1].text(0)}")
        if changed:
            self._render(path, f"# {item.text(0)}\n\n{text}")
        self._jump(anchor)

    def _back(self) -> None:
        if self.history:
            index, anchor, scroll = self.history.pop()
            self._open(index, anchor, remember=False)
            self.reader.verticalScrollBar().setValue(scroll)

    def _follow(self, link: QUrl) -> None:
        url = self.reader.document().baseUrl().resolved(link)
        if url.scheme() in ("https", "http"):
            QDesktopServices.openUrl(url)
            return
        path = Path(url.toLocalFile()).resolve()
        fragment = url.fragment().casefold()
        if (path, fragment) in self.anchors:
            self._open(*self.anchors[path, fragment])
            return
        for index, (source, _, _) in enumerate(self.topics):
            if source == path and not fragment:
                self._open(index)
                return
        if path.suffix != ".md" or not path.is_relative_to(self.directory.parents[1]) or not path.is_file():
            return
        if self.current is not None:
            self.history.append((self.current, self.anchor, self.reader.verticalScrollBar().value()))
        self.current = None
        self.tree.setCurrentItem(None)
        self.chapter.setText(path.name)
        self.position.clear()
        self.previous.hide()
        self.next.hide()
        self.back.setEnabled(True)
        self._render(path, path.read_text(encoding="utf-8"))
        self._jump(fragment)

    def _render(self, path: Path, markdown: str) -> None:
        doc = self.reader.document()
        doc.setBaseUrl(QUrl.fromLocalFile(str(path)))
        self.reader.setMarkdown(markdown)
        full_width = QTextLength(QTextLength.Type.PercentageLength, 100)
        self.heading_positions = {}
        block = doc.begin()
        while block.isValid():
            cursor = QTextCursor(block)
            fmt = block.blockFormat()
            if fmt.headingLevel():
                self.heading_positions[self._slug(block.text())] = block.position()
                heading = QTextCharFormat()
                heading.setProperty(QTextFormat.Property.FontPixelSize, 20 if fmt.headingLevel() == 1 else 15)
                cursor.select(QTextCursor.SelectionType.BlockUnderCursor)
                cursor.mergeCharFormat(heading)
                cursor.clearSelection()
                fmt.setBottomMargin(8)
                fmt.setTopMargin(0 if block == doc.begin() else 16)
            else:
                fmt.setBottomMargin(6)
                fmt.setLineHeight(140, QTextBlockFormat.LineHeightTypes.ProportionalHeight.value)
            cursor.setBlockFormat(fmt)
            table = cursor.currentTable()
            if table and table.firstCursorPosition().block() == block:
                style = table.format()
                style.setWidth(full_width)
                style.setCellPadding(8)
                style.setCellSpacing(0)
                style.setBorder(0.5)
                style.setBorderBrush(self.reader.palette().mid())
                table.setFormat(style)
            for offset, char in enumerate(block.text()):
                if char == "\ufffc":
                    cursor.setPosition(block.position() + offset)
                    cursor.movePosition(QTextCursor.MoveOperation.NextCharacter, QTextCursor.MoveMode.KeepAnchor)
                    image = cursor.charFormat().toImageFormat()
                    if image.isValid():
                        image.setMaximumWidth(full_width)
                        cursor.setCharFormat(image)
            block = block.next()

    def _jump(self, anchor: str) -> None:
        doc = self.reader.document()
        destination = self.heading_positions.get(anchor, 0)
        self._heading_position = destination
        target = QTextCursor(doc)
        target.setPosition(destination)
        self.reader.setTextCursor(target)
        self._highlight_matches()
        top = doc.documentLayout().blockBoundingRect(target.block()).top() if destination else 0
        self.reader.verticalScrollBar().setValue(max(0, int(top) - 12))

    def _highlight_matches(self) -> None:
        doc = self.reader.document()
        query = self.search.text().strip()
        highlights = []
        if query:
            dark = self.reader.palette().base().color().lightness() < 128
            fmt = QTextCharFormat()
            fmt.setBackground(QColor("#744900" if dark else "#ffe394"))
            fmt.setForeground(QColor("#fff3cd" if dark else "#592d00"))
            cursor = doc.find(query)
            while not cursor.isNull():
                match = QTextEdit.ExtraSelection()
                match.cursor = cursor
                match.format = fmt
                highlights.append(match)
                cursor = doc.find(query, cursor.selectionEnd())
        elif self._heading_position:
            highlight = QTextEdit.ExtraSelection()
            highlight.cursor = QTextCursor(doc)
            highlight.cursor.setPosition(self._heading_position)
            highlight.cursor.movePosition(QTextCursor.MoveOperation.EndOfBlock, QTextCursor.MoveMode.KeepAnchor)
            color = self.reader.palette().highlight().color()
            color.setAlpha(38)
            highlight.format.setBackground(color)
            highlights.append(highlight)
        self.reader.setExtraSelections(highlights)
