"""Theme tokens adapted from official Nord, Catppuccin and Dracula palettes.

https://www.nordtheme.com/docs/colors-and-palettes/
https://catppuccin.com/palette/
https://draculatheme.com/spec
"""

import re
from dataclasses import dataclass

from common.i18n import tr


COLOR_FIELDS = (
    ("background", "窗口背景"), ("surface", "面板底色"), ("sidebar", "侧栏底色"),
    ("foreground", "正文颜色"), ("muted", "次要文字"), ("border", "边框颜色"),
    ("hover", "悬浮底色"), ("accent", "强调色"), ("selection", "选中底色"),
    ("selection_text", "选中文字"),
)


FLOW_FIELDS = (
    ("flow_canvas", "画布背景"), ("flow_node", "节点背景"), ("flow_text", "节点文字"),
    ("flow_border", "节点边框"), ("flow_line", "连线颜色"), ("flow_running", "正在执行"),
    ("flow_waiting", "等待执行"), ("flow_success", "执行成功"), ("flow_failed", "执行失败"),
    ("flow_stopped", "已停止"),
)


def normalize_color(value: object) -> str:
    value = value.strip() if isinstance(value, str) else ""
    if re.fullmatch(r"#[0-9A-Fa-f]{6}", value):
        return value.lower()
    match = re.fullmatch(
        r"rgb\(\s*([0-9]{1,3})\s*,\s*([0-9]{1,3})\s*,\s*([0-9]{1,3})\s*\)", value, re.IGNORECASE
    )
    if match:
        rgb = tuple(map(int, match.groups()))
        if max(rgb) <= 255:
            return "#" + "".join(f"{component:02x}" for component in rgb)
    raise ValueError(tr("请输入 #RRGGBB 或 rgb(r, g, b)，RGB 分量必须在 0 到 255 之间。"))


@dataclass(frozen=True)
class ThemePalette:
    id: str
    name: str
    dark: bool
    background: str
    surface: str
    sidebar: str
    foreground: str
    muted: str
    border: str
    hover: str
    accent: str
    selection: str
    selection_text: str
    flow_canvas: str = ""
    flow_node: str = ""
    flow_text: str = ""
    flow_border: str = ""
    flow_line: str = ""
    flow_running: str = ""
    flow_waiting: str = ""
    flow_success: str = ""
    flow_failed: str = ""
    flow_stopped: str = ""

    def flow_colors(self):
        defaults = dict(flow_canvas=self.hover, flow_node=self.surface, flow_text=self.foreground,
                        flow_border=self.border, flow_line=self.accent, flow_running=self.accent,
                        flow_waiting=self.border, flow_success="#22c55e", flow_failed="#ef4444",
                        flow_stopped="#f59e0b")
        return {key: getattr(self, key) or value for key, value in defaults.items()}

    @property
    def accent_text(self) -> str:
        if self.id == "silver":
            return "#081629"
        return self.background if self.dark else "#ffffff"


THEMES = {
    "white": ThemePalette(
        "white", "晨雾", False,
        "#f5f5f5", "#ffffff", "#fafafa", "#1f1f1f", "#666666",
        "#e5e5e5", "#f5f5f5", "#1677ff", "#e6f4ff", "#0958d9",
    ),
    "silver": ThemePalette(
        "silver", "银霜", False,
        "#f0f3f8", "#f7f9fc", "#e9edf4", "#151e32", "#606d81",
        "#d5dce7", "#dfe5ef", "#008cff", "#cbced5", "#151e32",
    ),
    "nord": ThemePalette(
        "nord", "北境", True,
        "#2e3440", "#3b4252", "#2e3440", "#eceff4", "#d8dee9",
        "#4c566a", "#434c5e", "#88c0d0", "#434c5e", "#eceff4",
    ),
    "catppuccin_latte": ThemePalette(
        "catppuccin_latte", "猫布奇诺·拿铁", False,
        "#e6e9ef", "#eff1f5", "#dce0e8", "#4c4f69", "#6c6f85",
        "#bcc0cc", "#ccd0da", "#8839ef", "#ccd0da", "#4c4f69",
    ),
    "catppuccin_mocha": ThemePalette(
        "catppuccin_mocha", "猫布奇诺·摩卡", True,
        "#181825", "#1e1e2e", "#11111b", "#cdd6f4", "#bac2de",
        "#313244", "#313244", "#cba6f7", "#45475a", "#cdd6f4",
    ),
    "dracula": ThemePalette(
        "dracula", "德古拉", True,
        "#21222c", "#282a36", "#21222c", "#f8f8f2", "#6272a4",
        "#44475a", "#44475a", "#bd93f9", "#44475a", "#f8f8f2",
    ),
}
