#!/usr/bin/env python3
"""PulseDeck Bark 推送。"""
import json, urllib.parse, urllib.request
from config import log


def send_bark(cfg, title, body, level=None, sound=None, icon=None, group=None, url=None, volume=None, call=None):
    if not icon:
        base = (cfg.get("base_url") or "").rstrip("/")
        if base:
            icon = base + ("/icon-online.png" if title.startswith("🟢") else "/icon-offline.png")
    url_base = cfg.get("bark_url", "")
    if not url_base:
        log("BARK 未配置 bark_url，跳过", cfg.get("log_file"), "warn")
        return
    try:
        parts = urllib.parse.urlsplit(url_base.rstrip("/"))
        key = parts.path.strip("/")
        server = "%s://%s" % (parts.scheme, parts.netloc)
        payload_obj = {"device_key": key, "title": title, "body": body, "group": "heartbeat"}
        for k, v in (("level", level), ("sound", sound), ("icon", icon), ("group", group), ("url", url), ("volume", volume), ("call", call)):
            if v:
                payload_obj[k] = v
        payload = json.dumps(payload_obj).encode("utf-8")
        req = urllib.request.Request(
            server + "/push", data=payload,
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=10) as resp:
            resp.read()
        log("BARK 已发送: %s" % title, cfg.get("log_file"))
    except Exception as e:
        log("BARK 发送失败: %s" % e, cfg.get("log_file"), "warn")


