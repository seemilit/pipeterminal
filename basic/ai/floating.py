"""Geometry for the assistant overlays, relative to the current editor."""
from PySide6.QtCore import QEvent, QPoint, QRect, Qt
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import QFrame, QWidget

from basic.theme.manager import get_manager
from common.i18n import tr
from common.settings.store import SettingsStore


def read_layout():
    try:
        return SettingsStore(get_manager().settings_path).read_section("ai_overlay")
    except (OSError, ValueError, RuntimeError):
        return {}


def save_layout(**values):
    try:
        SettingsStore(get_manager().settings_path).update_section("ai_overlay", values)
    except (OSError, ValueError, RuntimeError):
        # Keep the overlay usable when the settings file is read-only.
        pass


def relative_position(widget):
    parent = widget.parentWidget()
    return [widget.x() / max(1, parent.width() - widget.width()),
            widget.y() / max(1, parent.height() - widget.height())]


def fit_position(parent, size, position, fallback):
    width = max(0, parent.width() - size.width())
    height = max(0, parent.height() - size.height())
    if (isinstance(position, list) and len(position) == 2
            and all(isinstance(v, (float, int)) and 0 <= v <= 1 for v in position)):
        return QPoint(round(width * position[0]), round(height * position[1]))
    return QPoint(min(width, max(0, fallback.x())), min(height, max(0, fallback.y())))


def place_beside(anchor, moving, preferred=None):
    """Place either overlay beside the other, returning the side actually used."""
    parent = anchor.parentWidget()
    rect = anchor.geometry()
    gap = 10
    right = rect.center().x() >= parent.width() / 2
    bottom = rect.center().y() >= parent.height() / 2
    # Align along the available edge when a diagonal placement cannot fit.
    x = rect.right() + 1 - moving.width() if right else rect.left()
    x = max(0, min(x, parent.width() - moving.width()))
    aligned = fit_position(parent, moving.size(), relative_position(anchor), moving.pos())
    y = aligned.y() if rect.height() < parent.height() else moving.y()
    candidates = {
        "left": QPoint(rect.left() - gap - moving.width(), y),
        "right": QPoint(rect.right() + 1 + gap, y),
        "top": QPoint(x, rect.top() - gap - moving.height()),
        "bottom": QPoint(x, rect.bottom() + 1 + gap),
    }
    horizontal = ("left", "right") if right else ("right", "left")
    vertical = ("top", "bottom") if bottom else ("bottom", "top")
    # Keep both gaps whenever possible, including when moving the button back.
    diagonals = {}
    for v in vertical:
        for h in horizontal:
            diagonals[f"{v}-{h}"] = QPoint(candidates[h].x(), candidates[v].y())
    if isinstance(preferred, str) and preferred in diagonals:
        diagonals = {preferred: diagonals[preferred], **diagonals}
    candidates.update(diagonals)
    if preferred == vertical[1]:
        vertical = vertical[::-1]
    if preferred == horizontal[1]:
        horizontal = horizontal[::-1]
    for side in (*diagonals, *vertical, *horizontal):
        point = candidates[side]
        if parent.rect().contains(QRect(point, moving.size())):
            moving.move(point)
            return side
    return None


class BottomRightHandle(QWidget):
    def paintEvent(self, event):
        with QPainter(self) as painter:
            painter.setPen(self.palette().mid().color())
            painter.drawLine(1, 9, 9, 1)
            painter.drawLine(5, 9, 9, 5)


class FloatingPanel(QFrame):
    def setup_handles(self, title):
        self._drag = None
        self._handles = {}
        if title is not None:
            title.setCursor(Qt.CursorShape.SizeAllCursor)
            title.setToolTip(tr("拖动标题移动，拖动四角调整大小"))
            title.installEventFilter(self)
        for corner in ("tl", "tr", "bl", "br"):
            grip = BottomRightHandle(self) if corner == "br" else QWidget(self)
            grip.setFixedSize(14, 14)
            grip.setCursor(Qt.CursorShape.SizeFDiagCursor if corner in ("tl", "br") else Qt.CursorShape.SizeBDiagCursor)
            grip.setToolTip(tr("拖动标题移动，拖动四角调整大小"))
            grip.installEventFilter(self)
            self._handles[grip] = corner

    def resizeEvent(self, event):
        super().resizeEvent(event)
        for grip, corner in self._handles.items():
            grip.move(self.width() - grip.width() if "r" in corner else 0,
                      self.height() - grip.height() if "b" in corner else 0)
            grip.raise_()

    def eventFilter(self, watched, event):
        if event.type() == QEvent.Type.MouseButtonPress and event.button() == Qt.MouseButton.LeftButton:
            self._drag = (event.globalPosition().toPoint(), self.geometry(), self._handles.get(watched))
            self.raise_()
            return True
        if self._drag and event.type() == QEvent.Type.MouseMove:
            origin, rect, corner = self._drag
            delta = event.globalPosition().toPoint() - origin
            parent = self.parentWidget()
            previous = self.geometry()
            if corner is None:
                self.move(fit_position(parent, rect.size(), None, rect.topLeft() + delta))
            else:
                bounds = parent.rect()
                minimum = self.minimumSizeHint().expandedTo(self.minimumSize())
                w = min(rect.width(), max(350, minimum.width()))
                h = min(rect.height(), max(340, minimum.height()))
                target = QRect(rect)
                if "l" in corner:
                    target.setLeft(max(0, min(rect.right() - w + 1, rect.left() + delta.x())))
                else:
                    target.setRight(min(bounds.right(), max(rect.left() + w - 1, rect.right() + delta.x())))
                if "t" in corner:
                    target.setTop(max(0, min(rect.bottom() - h + 1, rect.top() + delta.y())))
                else:
                    target.setBottom(min(bounds.bottom(), max(rect.top() + h - 1, rect.bottom() + delta.y())))
                self.setGeometry(target)
            if self.geometry() != previous:
                self.button.follow_panel()
            return True
        if self._drag and event.type() == QEvent.Type.MouseButtonRelease and event.button() == Qt.MouseButton.LeftButton:
            _, rect, corner = self._drag
            self._drag = None
            if self.geometry() != rect:
                self.button.remember_position(self, resized=corner is not None)
            return True
        return super().eventFilter(watched, event)
