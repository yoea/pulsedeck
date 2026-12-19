#!/usr/bin/env python3
"""PulseDeck 配置与日志工具。"""
import os, re
from datetime import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
VERSION = "1.4.0"

SAFE_NAME_RE = re.compile(r"^[A-Za-z0-9_-]{1,40}$")


def valid_name(name):
    return bool(SAFE_NAME_RE.match(name or ""))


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


def log(msg, log_file=None):
    line = "%s %s" % (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), msg)
    print(line, flush=True)
    if log_file:
        try:
            with open(log_file, "a", encoding="utf-8") as f:
                f.write(line + "\n")
            rotate_log(log_file)
        except OSError:
            pass
