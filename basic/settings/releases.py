"""Read public release metadata for the three packages produced by release-paid.yml."""
import re
import sys
from dataclasses import dataclass
from pathlib import Path

REPOSITORY = "seemilit/pipeterminal"
GITEE = f"https://gitee.com/api/v5/repos/{REPOSITORY}/releases"
GITHUB = f"https://api.github.com/repos/{REPOSITORY}/releases/latest"


def version_number(value):
    if isinstance(value, str) and re.fullmatch(r"v?[0-9]{1,9}\.[0-9]{1,9}\.[0-9]{1,9}", value):
        return tuple(map(int, value.removeprefix("v").split(".")))
    return ()


def filenames(version):
    stem = f"PipeTerminal-Premium-x64-{version}"
    return (f"PipeTerminal-Premium-Setup-x64-{version}.exe", stem + ".zip", stem + ".exe")


def preferred_package():
    folder = Path(sys.executable).resolve().parent
    if not getattr(sys, "frozen", False) or any(folder.glob("unins[0-9]*.dat")):
        return 0
    return 1 if (folder / "_internal").is_dir() else 2


@dataclass(frozen=True)
class Package:
    url: str
    digest: str


@dataclass
class Release:
    version: str
    notes: str
    packages: dict[str, Package]


def latest_gitee(rows):
    if not isinstance(rows, list):
        return None
    valid = [r for r in rows if isinstance(r, dict) and type(r.get("id")) is int
             and not r.get("prerelease") and not r.get("draft") and version_number(r.get("tag_name"))]
    return max(valid, key=lambda r: version_number(r["tag_name"]), default=None)


def parse_release(row, attachments=None):
    if not isinstance(row, dict) or row.get("draft") or row.get("prerelease"):
        return None
    tag = row.get("tag_name")
    if not version_number(tag):
        return None
    version = tag.removeprefix("v")
    body = row.get("body") if isinstance(row.get("body"), str) else ""
    files = row.get("assets") if attachments is None else attachments
    if not isinstance(files, list):
        return None
    packages = {}
    for item in files:
        if not isinstance(item, dict):
            continue
        name = item.get("name") or item.get("filename")
        if name not in filenames(version):
            continue
        if attachments is None:
            url = f"https://github.com/{REPOSITORY}/releases/download/{tag}/{name}"
            digest = str(item.get("digest", "")).removeprefix("sha256:")
        else:
            if type(item.get("id")) is not int:
                continue
            url = f"{GITEE}/{row['id']}/attach_files/{item['id']}/download"
            match = re.search(re.escape(name) + r".{0,8}?([a-fA-F0-9]{64})\b", body)
            digest = match[1] if match else ""
        if re.fullmatch("[a-fA-F0-9]{64}", digest):
            packages[name] = Package(url, digest.lower())
    notes = body.partition("SHA-256:")[0].strip()
    return Release(version, "" if notes == "Windows downloads" else notes, packages) if packages else None
