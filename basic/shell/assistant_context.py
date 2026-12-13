"""Read terminal history or visible text on demand, without recording keystrokes."""
import re


_SENSITIVE = re.compile(
    r"password|passwd|passphrase|secret|token|api[-_ ]?key|authorization|cookie|"
    r"密码|口令|密钥|令牌|凭据|://[^/\s]+:[^/\s]+@|(?:^|\s)-p\S+|"
    r"\b(?:sk-|ghp_|github_pat_|AKIA)[\w-]{10,}|[A-Za-z0-9+/=_-]{48,}",
    re.IGNORECASE,
)
_PROMPT = re.compile(r"^(?:\[[^\]]+@[^\]]+\]|[^\s@]+@[^\s:]+:[^#$]*)[#$]\s*")


def terminal_screen(engine, first):
    """Use the same rows as the terminal viewport, including alternate screens."""
    screen = engine.screen
    first = min(max(0, first), len(screen.history))
    cursor = len(screen.history) + engine.cursor.row
    lines, parts = [], []
    for index in range(first, first + screen.rows):
        row = screen.row_at(index)
        text = "".join(c.text for c in row.cells if not c.continuation).rstrip()
        # Do not send a shell prompt's unfinished input.
        if (engine.path_links_enabled and index == cursor
                and (row.input_start is not None or _PROMPT.match("".join(parts) + text))):
            parts.clear()
            break
        parts.append(text)
        if not row.wrapped:
            lines.append("".join(parts))
            parts.clear()
    if parts:
        lines.append("".join(parts))
    result = "\n".join(_redacted_lines(lines))
    return result if len(result) <= 16000 else result[:16000] + "\n[…]"


def terminal_excerpt(engine):
    if not engine.path_links_enabled:
        return ""
    screen = engine.screen
    end = len(screen.history) + engine.cursor.row
    while end and screen.row_at(end - 1).wrapped:
        end -= 1
    start = max(0, end - 80)
    while start and start < end and screen.row_at(start - 1).wrapped:
        start += 1

    lines = []
    parts = []
    for index in range(start, end):
        row = screen.row_at(index)
        parts.append("".join(c.text for c in row.cells if not c.continuation).rstrip())
        if not row.wrapped:
            lines.append("".join(parts))
            parts.clear()
    # Look for an older command only when the recent output contains no prompt.
    if lines and not any(_PROMPT.match(line) for line in lines):
        for index in range(start - 1, -1, -1):
            row = screen.row_at(index)
            if row.input_start is not None:
                if not row.wrapped:
                    command = "".join(c.text for c in row.cells[row.input_start:] if not c.continuation).strip()
                    if command:
                        lines[:0] = ["$ " + command, "[…]"]
                break

    result = _redacted_lines(lines)
    text = "\n".join(result)
    if len(text) <= 6000:
        return text
    tail = text[-4900:].partition("\n")[2]
    if not any(line.startswith("$ ") for line in tail.splitlines()):
        command = next((line for line in reversed(result) if line.startswith("$ ")), "")
        if command:
            return f"{command}\n[…]\n{tail}"
    return "[…]\n" + tail


def _redacted_lines(lines):
    result = []
    private = False
    for line in lines:
        if "-----BEGIN " in line and "PRIVATE KEY-----" in line:
            private = True
        if private or _SENSITIVE.search(line):
            if not result or result[-1] != "[…]":
                result.append("[…]")
            if "-----END " in line and "PRIVATE KEY-----" in line:
                private = False
            continue
        line = _PROMPT.sub("$ ", line)
        if line.strip():
            result.append(line[:1000])
    return result
