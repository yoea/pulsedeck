#!/usr/bin/env python3
"""PulseDeck 配置与日志工具。"""
import os, re, sys
from datetime import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(ROOT, "VERSION"), encoding="utf-8") as _f:
    VERSION = _f.read().strip()

SAFE_NAME_RE = re.compile(r"^[A-Za-z0-9_-]{1,40}$")
SAFE_TAG_RE = re.compile(r"^[\w\u4e00-\u9fff-]{1,20}$")
TIMELINE_MODES = ("both", "24h", "1h")


def valid_name(name):
    return bool(SAFE_NAME_RE.match(name or ""))


def valid_tag(name):
    return bool(SAFE_TAG_RE.match(name or ""))


def default_log_path():
    if os.name == "nt":
        base = os.environ.get("APPDATA") or os.path.expanduser("~")
        d = os.path.join(base, "PulseDeck")
    else:
        d = "/var/log/pulsedeck" if os.access("/var/log", os.W_OK) else os.path.join(ROOT, "logs")
    try:
        os.makedirs(d, exist_ok=True)
        return os.path.join(d, "pulsedeck.log")
    except OSError:
        return os.path.join(ROOT, "pulsedeck.log")


def rotate_log(log_file):
    try:
        if not os.path.exists(log_file) or os.path.getsize(log_file) <= 1048576:
            return
        for i in (2, 1):
            src = log_file if i == 1 else "%s.1" % log_file
            dst = "%s.%d" % (log_file, i)
            if os.path.exists(src):
                if os.path.exists(dst):
                    os.remove(dst)
                os.rename(src, dst)
    except OSError:
        pass


class C:
    """终端 ANSI 颜色；非 TTY 或 NO_COLOR 时全部为空串。"""
    _on = sys.stdout.isatty() and not os.environ.get("NO_COLOR")
    RED = "\033[31m" if _on else ""
    GREEN = "\033[32m" if _on else ""
    YELLOW = "\033[33m" if _on else ""
    CYAN = "\033[36m" if _on else ""
    DIM = "\033[2m" if _on else ""
    BOLD = "\033[1m" if _on else ""
    RESET = "\033[0m" if _on else ""


def log(msg, log_file=None, level="info"):
    """level: info(默认) / ok / warn / error。终端带颜色，文件纯文本。"""
    color = {"ok": C.GREEN, "warn": C.YELLOW, "error": C.RED}.get(level, "")
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = "%s %s" % (ts, msg)
    print("%s%s%s%s %s%s" % (C.DIM, ts, C.RESET, color, msg, C.RESET), flush=True)
    if log_file:
        try:
            with open(log_file, "a", encoding="utf-8") as f:
                f.write(line + "\n")
            rotate_log(log_file)
        except OSError:
            pass
