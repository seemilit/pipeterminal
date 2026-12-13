"""Local, finite vocabulary for the four restricted assistant surfaces."""
import re
from dataclasses import dataclass

from basic.theme.palettes import THEMES
from common.i18n import tr

PATHS = ("/var/log", "/tmp", "/opt", "/srv", "/opt/app", "/srv/app")
COMMANDS = ("pwd", "ls", "ls -la", "df -h")
ERROR_CLASSES = {
    "permission denied": "permission",
    "no such file or directory": "missing_path",
    "no space left on device": "disk_full",
}
DIAGNOSTICS = {
    "permission": ("权限不足", "ls -la"),
    "missing_path": ("路径不存在", "pwd"),
    "disk_full": ("磁盘空间不足", "df -h"),
}
REFUSAL = "不能处理登录凭据或授权信息。"
INVALID = "未填写。请按当前字段提示提供一个有效值。"
PRIVATE = re.compile(r"账号|帐号|账户|用户名|口令|密码|密钥|私钥|授权|激活|凭据|令牌|password|passwd|user\s*name|login|private.key|api.key|credential|secret|token|licen[cs]e|activation", re.I)
INTENT = re.compile(r"(?:请)?(?:帮我|替我)?(?P<action>填入|填写|填|生成|设置|切换|修改|改)(?:为|成|到)?\s*(?P<value>.+)")
NODE_HELP = {
    "MERGE_BRANCH": "源目录、源分支：填要合入的代码位置。\n目标目录、目标分支：填接收变更的位置。",
    "COMMIT_PUSH": "项目目录：选本地仓库。\n提交说明：写本次变更。",
    "PULL": "项目目录：选要更新的本地仓库。",
    "MAVEN_BUILD": "项目目录：选 Maven 项目。\n产物名称：填后续节点引用的名称。",
    "LOCAL_COMMAND": "解释器：选本机解释器。\n执行命令：填命令文本。",
    "LOCAL_SCRIPT": "解释器：选本机解释器。\n脚本内容：填要运行的脚本。",
    "REMOTE_COMMAND": "工作目录：填远端目录。\n执行命令：填命令文本。",
    "REMOTE_SCRIPT": "工作目录：填远端目录。\n脚本内容：填要运行的脚本。",
    "OPEN_SHELL": "服务器配置：选择目标主机。\n工作目录：填写远端目录。\n脚本内容：按需填写。",
    "UPLOAD_FILE": "本地来源：选文件。\n服务器目录：填远端目录。",
    "UPLOAD_FOLDER": "本地来源：选文件夹。\n服务器目录：填远端目录。",
    "UPLOAD_JAR": "产物名称：选择构建结果。\n服务器目录：填远端目录。",
    "HEALTH_CHECK": "检查命令：填探测命令。\n检查间隔（秒）：填两次检查的间隔。\n连续成功次数：填判定成功所需次数。",
}
HELP = {
    "WAIT": "等待\n节点名称（选填）：可留空\n等待时间（秒）：填 1～86400 的整数，例如 5",
    "workflow": "先选择要配置的流程节点。",
    "host": "访问路径：例如 /var/log\n命令文本：例如 pwd\n说“生成 /var/log pwd”可预览草稿。",
    "appearance": "主界面主题：选择内置主题，例如北境。\n说“切换主题为北境”可预览。",
    "general": "界面语言：从语言列表中选择。主题在“外观”中修改。",
    "privacy": "隐藏登录账号：可在本页手动切换。",
    "lan": "局域网协作：在本页查看队列选项。",
    "help": "帮助与诊断：在本页查看软件信息。",
    "shell": "选择当前会话的一条错误提示，点击“附加选区摘要”。",
}

@dataclass(frozen=True)
class Answer:
    text: str
    field: str = ""
    value: str = ""
    draft: tuple = ()


def diagnostic(selection):
    if len(selection) > 128 or not selection.isascii():
        return ""
    # A whole known message only. No paths, prompts, identifiers or ANSI escapes.
    key = selection.strip(" \r\n").lower()
    return ERROR_CLASSES.get(key, "")


def help_text(kind):
    return tr(HELP.get(kind) or NODE_HELP.get(kind, "请选择当前字段。"))


def valid_wait_name(value):
    return isinstance(value, str) and re.fullmatch(r"等待|暂停|部署等待|重试等待|等待[0-9]{1,5}秒", value) is not None


def answer(kind, question, summary=""):
    if len(question) > 256 or PRIVATE.search(question):
        return Answer(tr(REFUSAL))
    text = question.strip()
    if kind == "shell":
        if re.search(r"执行|运行|粘贴|按键|发送|输入|贴进|run\b|paste", text, re.I):
            return Answer(tr("命令建议仅显示在浮窗。"))
        if summary in DIAGNOSTICS:
            label, command = DIAGNOSTICS[summary]
            return Answer(tr("{0}。可手动检查：{1}", tr(label), command))
        return Answer(help_text(kind))
    if text.rstrip("？?！!。.…").rstrip() in ("为什么", "详细说明", "继续解释", "怎么理解"):
        detail = {
            "WAIT": "流程在这里暂停指定秒数，再继续下一步。节点名称只用于识别。",
            "host": "点击应用可填入主机表单；手动保存后，如需连接时执行，还需开启该路径的执行命令选项。",
            "appearance": "预览改变当前外观。在主题页点击保存可保留选择。",
        }
        return Answer(tr(detail[kind]) if kind in detail else help_text(kind))
    # Recognise complete affirmative requests. Questions never apply a value.
    if text.endswith(("?", "？", "吗", "吗。")):
        return Answer(help_text(kind))
    directed = re.fullmatch(r"(?:请)?(?:帮我|替我)?把(等待(?:时间|秒数)?|节点名称|主题)(?:改|设|填)(?:为|成)\s*(.+)", text)
    if directed:
        text = "设置" + directed[1] + "为" + directed[2]
    request = INTENT.fullmatch(text)
    if not request:
        return Answer(help_text(kind))
    value = request["value"].strip()
    preview = request["action"] == "生成"
    if kind == "WAIT":
        seconds = re.fullmatch(r"(?:等待(?:时间|秒数)?(?:为|成)?\s*)?([0-9]{1,5})\s*秒?", value)
        if seconds and 1 <= int(seconds[1]) <= 86400:
            if preview:
                return Answer(tr("候选等待时间（秒）：{0}", int(seconds[1])))
            return Answer(tr("已填写等待时间。"), "seconds", str(int(seconds[1])))
        name = re.fullmatch(r"节点名称(?:为|成|[：:])?\s*(.+)", value)
        if name and valid_wait_name(name[1]):
            if preview:
                return Answer(tr("候选节点名称：{0}", name[1]))
            return Answer(tr("已填写节点名称。"), "name", name[1])
    elif kind == "appearance":
        theme = re.sub(r"^(?:主界面)?主题(?:为|成|到|[：:])?\s*", "", value)
        for key, palette in THEMES.items():
            if theme in (key, palette.name):
                if preview:
                    return Answer(tr("候选主界面主题：{0}", tr(palette.name)))
                return Answer(tr("已预览主题，可在外观页保存。"), "theme", key)
    elif kind == "host":
        descriptions = {"查看当前目录": "pwd", "列出文件": "ls", "查看磁盘空间": "df -h"}
        command_text = value.removeprefix("命令文本").removeprefix("命令").lstrip("：: ")
        command_text = descriptions.get(command_text.removesuffix("的命令"), command_text)
        if command_text in COMMANDS:
            return Answer(tr("命令待确认草稿"), draft=("", command_text))
        parts = value.removeprefix("访问路径").lstrip("：: ").partition(" ")
        path, command = parts[0], parts[2].strip()
        if path in PATHS and (not command or command in COMMANDS):
            return Answer(tr("待确认草稿"), draft=(path, command))
        return Answer(tr("可生成的路径：{0}\n可生成的命令：{1}", ", ".join(PATHS), ", ".join(COMMANDS)))
    return Answer(tr(INVALID))
