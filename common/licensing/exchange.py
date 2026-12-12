"""Shared transport for the issuer and short-code activation."""

import hashlib
import json
import os
import re

from PySide6.QtCore import QTimer, QUrl, Qt
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkReply, QNetworkRequest
from PySide6.QtWidgets import QMessageBox, QProgressDialog

from common.i18n import tr
from .model import LicenseError
from .token import encode_bytes


def short_code(value: str) -> str | None:
    compact = "".join(value.split()).replace("-", "").upper()
    return compact if re.fullmatch(r"[A-HJ-NP-Z2-9]{16}", compact) else None


def device_digest() -> bytes:
    # Do not transmit the Windows installation ID itself.
    if os.name != "nt":
        raise LicenseError("device")
    import winreg

    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Cryptography",
                            0, winreg.KEY_READ | winreg.KEY_WOW64_64KEY) as key:
            value, _ = winreg.QueryValueEx(key, "MachineGuid")
    except OSError as exc:
        raise LicenseError("device") from exc
    if not isinstance(value, str) or not value.strip():
        raise LicenseError("device")
    return hashlib.sha256(b"PipeTerminal/device/v1\0" + value.strip().lower().encode()).digest()


def redeem(parent, keys_path, code: str, label: str) -> str:
    try:
        trust = json.loads(keys_path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        raise LicenseError("unconfigured") from exc
    if not isinstance(trust, dict) or not isinstance(trust.get("keys"), dict) or not trust["keys"]:
        raise LicenseError("unconfigured")
    base = trust.get("redemption_url")
    if not isinstance(base, str) or not base.strip():
        raise LicenseError("endpoint")
    result = request_json(parent, base, "redeem", {"code": code, "device": encode_bytes(device_digest())}, label)
    credential = result.get("credential")
    if not isinstance(credential, str):
        raise LicenseError("invalid")
    return credential


def request_json(parent, base: str, route: str, payload: dict, label: str, *, admin="") -> dict:
    url = QUrl(base.strip(), QUrl.ParsingMode.StrictMode)
    allow_http = (route == "redeem" and not admin) or (admin and route.startswith("admin/"))
    schemes = ("https", "http") if allow_http else ("https",)
    if (not url.isValid() or url.scheme() not in schemes or not url.host() or url.port() == 0
            or url.userInfo() or url.hasQuery() or url.hasFragment()):
        raise LicenseError("endpoint")
    if route == "redeem" and url.scheme() == "http":
        answer = QMessageBox.warning(
            parent, tr("授权"),
            tr("将通过 HTTP 连接 {0}。兑换码、设备摘要和授权凭证可能被截获。是否继续？", url.authority()),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            raise LicenseError("cancelled")
    url.setPath(url.path().rstrip("/") + "/v1/" + route)
    request = QNetworkRequest(url)
    request.setAttribute(QNetworkRequest.Attribute.RedirectPolicyAttribute,
                         QNetworkRequest.RedirectPolicy.ManualRedirectPolicy)
    request.setRawHeader(b"Content-Type", b"application/json")
    if admin:
        if not re.fullmatch(r"[A-Za-z0-9_-]{43}", admin):
            raise LicenseError("unauthorized")
        request.setRawHeader(b"Authorization", b"Bearer " + admin.encode("ascii"))
    network = QNetworkAccessManager()
    progress = QProgressDialog(label, "", 0, 0, parent)
    progress.setCancelButton(None)
    progress.setWindowModality(Qt.WindowModality.ApplicationModal)
    progress.setMinimumDuration(0)
    reply = network.post(request, json.dumps(payload).encode("utf-8"))
    timer = QTimer(progress)
    timer.setSingleShot(True)
    timer.timeout.connect(reply.abort)
    reply.finished.connect(progress.accept)
    reply.downloadProgress.connect(lambda size, total: reply.abort() if max(size, total) > 16384 else None)
    timer.start(15000)
    try:
        if not reply.isFinished():
            progress.exec()
        if not reply.isFinished():
            reply.abort()
            raise LicenseError("network")
        status = reply.attribute(QNetworkRequest.Attribute.HttpStatusCodeAttribute)
        if status == 401:
            raise LicenseError("unauthorized")
        if status == 429:
            raise LicenseError("rate_limit")
        if status not in (200, 400, 403, 404, 409):
            raise LicenseError("network")
        if status == 200 and reply.error() != QNetworkReply.NetworkError.NoError:
            raise LicenseError("network")
        try:
            result = json.loads(bytes(reply.readAll()))
        except ValueError as exc:
            raise LicenseError("network") from exc
        if not isinstance(result, dict):
            raise LicenseError("network")
        if status != 200:
            reason = result.get("error")
            if reason in ("expired", "not_yet_valid", "limit", "disabled", "used", "invalid", "duplicate"):
                raise LicenseError(reason)
            raise LicenseError("network")
        return result
    finally:
        timer.stop()
        progress.deleteLater()
