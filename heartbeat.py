#!/usr/bin/env python3
"""PulseDeck — 设备在线脉搏台。轻量心跳监控服务，仅用标准库。"""

import argparse
import json
import os
import secrets
import signal
import sqlite3
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
VERSION = "1.1.2"


import re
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


SCHEMA = """
CREATE TABLE IF NOT EXISTS devices (
    token TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    period INTEGER NOT NULL,
    grace INTEGER NOT NULL,
    last_seen REAL NOT NULL DEFAULT 0,
    status TEXT NOT NULL DEFAULT 'new',
    tags TEXT NOT NULL DEFAULT '[]',
    description TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    token TEXT NOT NULL,
    kind TEXT NOT NULL,
    ts REAL NOT NULL,
    duration REAL
);
CREATE INDEX IF NOT EXISTS idx_events_token_ts ON events(token, ts DESC);
CREATE TABLE IF NOT EXISTS deleted_devices (
    token TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    deleted_at REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS strays (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    token TEXT NOT NULL,
    ts REAL NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_strays_token_ts ON strays(token, ts DESC);
CREATE TABLE IF NOT EXISTS tag_library (
    name TEXT PRIMARY KEY
);
"""


class Store:
    def __init__(self, path):
        self.path = path
        conn = sqlite3.connect(path)
        try:
            conn.execute("PRAGMA journal_mode=WAL")
            conn.executescript(SCHEMA)
            cols = [r[1] for r in conn.execute("PRAGMA table_info(devices)").fetchall()]
            if "tags" not in cols:
                conn.execute("ALTER TABLE devices ADD COLUMN tags TEXT NOT NULL DEFAULT '[]'")
            if "description" not in cols:
                conn.execute("ALTER TABLE devices ADD COLUMN description TEXT NOT NULL DEFAULT ''")
            conn.commit()
        finally:
            conn.close()

    def _conn(self):
        conn = sqlite3.connect(self.path, timeout=10)
        conn.row_factory = sqlite3.Row
        return conn

    def ping(self, token):
        conn = self._conn()
        try:
            cur = conn.execute("UPDATE devices SET last_seen=? WHERE token=?", (time.time(), token))
            conn.commit()
            return cur.rowcount > 0
        finally:
            conn.close()

    def all(self):
        conn = self._conn()
        try:
            return [dict(r) for r in conn.execute("SELECT * FROM devices ORDER BY name")]
        finally:
            conn.close()

    def set_status(self, token, status):
        conn = self._conn()
        try:
            conn.execute("UPDATE devices SET status=? WHERE token=?", (status, token))
            conn.commit()
        finally:
            conn.close()

    def add_device(self, token, name, period, grace, tags=None):
        conn = self._conn()
        try:
            conn.execute("INSERT INTO devices(token,name,period,grace,last_seen,status,tags) VALUES(?,?,?,?,0,'new',?)",
                         (token, name, period, grace, json.dumps(tags or [], ensure_ascii=False)))
            conn.commit()
        finally:
            conn.close()

    def delete_device(self, token):
        conn = self._conn()
        try:
            row = conn.execute("SELECT name FROM devices WHERE token=?", (token,)).fetchone()
            if not row:
                return None
            conn.execute("INSERT OR REPLACE INTO deleted_devices(token,name,deleted_at) VALUES(?,?,?)",
                         (token, row["name"], time.time()))
            conn.execute("DELETE FROM devices WHERE token=?", (token,))
            conn.execute("DELETE FROM events WHERE token=?", (token,))
            conn.commit()
            return row["name"]
        finally:
            conn.close()

    def has_device(self, token):
        conn = self._conn()
        try:
            return conn.execute("SELECT 1 FROM devices WHERE token=?", (token,)).fetchone() is not None
        finally:
            conn.close()

    def add_stray(self, token):
        conn = self._conn()
        try:
            conn.execute("INSERT INTO strays(token,ts) VALUES(?,?)", (token, time.time()))
            conn.execute("DELETE FROM strays WHERE ts < ?", (time.time() - 30 * 86400,))
            conn.commit()
        finally:
            conn.close()

    def stray_stats(self):
        conn = self._conn()
        try:
            rows = conn.execute("""
                SELECT s.token, COALESCE(d.name,'(未知设备)') AS name,
                       COUNT(*) AS cnt, MAX(s.ts) AS last_ts
                FROM strays s LEFT JOIN deleted_devices d ON d.token=s.token
                GROUP BY s.token ORDER BY last_ts DESC
            """).fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()

    def stray_detail(self, token, limit=50):
        conn = self._conn()
        try:
            rows = conn.execute("SELECT ts FROM strays WHERE token=? ORDER BY ts DESC LIMIT ?",
                                (token, limit)).fetchall()
            return [r["ts"] for r in rows]
        finally:
            conn.close()

    def update_settings(self, token, period, grace):
        conn = self._conn()
        try:
            cur = conn.execute("UPDATE devices SET period=?, grace=? WHERE token=?",
                               (period, grace, token))
            conn.commit()
            return cur.rowcount > 0
        finally:
            conn.close()

    def add_event(self, token, kind, ts=None, duration=None):
        conn = self._conn()
        try:
            conn.execute("INSERT INTO events(token, kind, ts, duration) VALUES(?,?,?,?)",
                         (token, kind, ts if ts is not None else time.time(), duration))
            conn.execute("DELETE FROM events WHERE ts < ?", (time.time() - 30 * 86400,))
            conn.commit()
        finally:
            conn.close()

    def close_open_event(self, token, end_ts):
        conn = self._conn()
        try:
            row = conn.execute(
                "SELECT id, ts FROM events WHERE token=? AND kind='down' AND duration IS NULL "
                "ORDER BY ts DESC LIMIT 1", (token,)).fetchone()
            if row:
                conn.execute("UPDATE events SET duration=? WHERE id=?",
                             (end_ts - row["ts"], row["id"]))
                conn.commit()
        finally:
            conn.close()

    def token_in_use_by_name(self, token, name):
        conn = self._conn()
        try:
            row = conn.execute("SELECT 1 FROM devices WHERE name=? AND token<>?", (name, token)).fetchone()
            return row is not None
        finally:
            conn.close()

    def rename_device(self, token, name):
        conn = self._conn()
        try:
            cur = conn.execute("UPDATE devices SET name=? WHERE token=?", (name, token))
            conn.commit()
            return cur.rowcount > 0
        finally:
            conn.close()

    def reset_token(self, old_token, new_token):
        conn = self._conn()
        try:
            cur = conn.execute("UPDATE devices SET token=? WHERE token=?", (new_token, old_token))
            if cur.rowcount:
                conn.execute("UPDATE events SET token=? WHERE token=?", (new_token, old_token))
                conn.execute("UPDATE strays SET token=? WHERE token=?", (new_token, old_token))
            conn.commit()
            return cur.rowcount > 0
        finally:
            conn.close()

    def set_description(self, token, desc):
        conn = self._conn()
        try:
            conn.execute("UPDATE devices SET description=? WHERE token=?", (desc, token))
            conn.commit()
        finally:
            conn.close()

    def set_tags(self, token, tags):
        conn = self._conn()
        try:
            conn.execute("UPDATE devices SET tags=? WHERE token=?",
                         (json.dumps(tags, ensure_ascii=False), token))
            conn.commit()
        finally:
            conn.close()

    def all_tags(self):
        conn = self._conn()
        try:
            return [r[0] for r in conn.execute("SELECT name FROM tag_library ORDER BY name")]
        finally:
            conn.close()

    def add_tag(self, name):
        conn = self._conn()
        try:
            conn.execute("INSERT OR IGNORE INTO tag_library(name) VALUES(?)", (name,))
            conn.commit()
        finally:
            conn.close()

    def clear_strays(self):
        conn = self._conn()
        try:
            conn.execute("DELETE FROM strays")
            conn.commit()
        finally:
            conn.close()

    def clear_events(self):
        conn = self._conn()
        try:
            conn.execute("DELETE FROM events")
            conn.commit()
        finally:
            conn.close()

    def events(self, token=None, limit=100):
        conn = self._conn()
        try:
            if token:
                rows = conn.execute(
                    "SELECT * FROM events WHERE token=? ORDER BY ts DESC LIMIT ?",
                    (token, limit)).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM events ORDER BY ts DESC LIMIT ?", (limit,)).fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()


def send_bark(cfg, title, body, level=None, sound=None, icon=None, group=None, url=None):
    url_base = cfg.get("bark_url", "")
    if not url_base:
        log("[Bark] 未配置 bark_url，跳过", cfg.get("log_file"))
        return
    try:
        parts = urllib.parse.urlsplit(url_base.rstrip("/"))
        key = parts.path.strip("/")
        server = "%s://%s" % (parts.scheme, parts.netloc)
        payload_obj = {"device_key": key, "title": title, "body": body, "group": "heartbeat"}
        for k, v in (("level", level), ("sound", sound), ("icon", icon), ("group", group), ("url", url)):
            if v:
                payload_obj[k] = v
        payload = json.dumps(payload_obj).encode("utf-8")
        req = urllib.request.Request(
            server + "/push", data=payload,
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=10) as resp:
            resp.read()
        log("[Bark] 已发送: %s" % title, cfg.get("log_file"))
    except Exception as e:
        log("[Bark] 发送失败: %s" % e, cfg.get("log_file"))


class Watchdog(threading.Thread):
    def __init__(self, cfg, store):
        super().__init__(daemon=True)
        self.cfg = cfg
        self.store = store
        self.stop_event = threading.Event()

    def run(self):
        while not self.stop_event.is_set():
            interval = self.cfg.get("check_interval", 30)
            try:
                now = time.time()
                for d in self.store.all():
                    if d["last_seen"] == 0:
                        continue
                    threshold = d["period"] + d["grace"]
                    elapsed = now - d["last_seen"]
                    if elapsed > threshold and d["status"] != "down":
                        self.store.set_status(d["token"], "down")
                        self.store.add_event(d["token"], "down", ts=d["last_seen"] + threshold)
                        log("DOWN %s (last seen %ds ago)" % (d["name"], int(elapsed)), self.cfg.get("log_file"))
                        send_bark(self.cfg, "%s 离线" % d["name"], "超过 %d 秒未收到心跳" % int(threshold),
                                  level=self.cfg.get("bark_level", "timeSensitive"),
                                  sound=self.cfg.get("bark_sound", "alarm"),
                                  group=self.cfg.get("bark_group", "pulsesdeck"),
                                  icon=self.cfg.get("bark_icon_offline", ""),
                                  url=self.cfg.get("bark_click_url", ""))
                    elif elapsed <= threshold and d["status"] == "down":
                        self.store.set_status(d["token"], "up")
                        self.store.close_open_event(d["token"], now)
                        log("UP %s" % d["name"], self.cfg.get("log_file"))
                        send_bark(self.cfg, "%s 恢复" % d["name"], "心跳已恢复",
                                  level="active", sound="birdsong",
                                  group=self.cfg.get("bark_group", "pulsesdeck"),
                                  icon=self.cfg.get("bark_icon_online", ""),
                                  url=self.cfg.get("bark_click_url", ""))
            except Exception as e:
                log("[Watchdog] 异常: %s" % e, self.cfg.get("log_file"))
            self.stop_event.wait(interval)

    def stop(self):
        self.stop_event.set()


LOGIN_PAGE = r"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 128 128'%3E%3Crect x='6' y='6' width='116' height='116' rx='28' fill='%232f7cf6'/%3E%3Cpath d='M18 66H36L44 44L56 88L66 58L72 66H110' fill='none' stroke='%23fff' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/%3E%3Ccircle cx='110' cy='66' r='8' fill='%2334c759'/%3E%3C/svg%3E">
<title>PulseDeck · 登录</title>
<style>
:root{color-scheme:light dark;--bg:#f2f2f7;--card:#fff;--ink:#1c1c1e;--sub:#6e6e73;--line:#e3e3e8;--blue:#007aff}
@media(prefers-color-scheme:dark){:root{--bg:#000;--card:#1c1c1e;--ink:#f5f5f7;--sub:#98989f;--line:#38383a;--blue:#0a84ff}}
*{box-sizing:border-box}body{margin:0;height:100vh;display:flex;align-items:center;justify-content:center;background:var(--bg);color:var(--ink);font:14px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC",sans-serif}
.box{background:var(--card);border-radius:16px;padding:28px 30px;width:100%;max-width:360px}
h1{font-size:20px;font-weight:700;margin:0 0 4px}p{color:var(--sub);font-size:12px;margin:0 0 20px}
input{width:100%;padding:9px 11px;border:1px solid var(--line);border-radius:9px;background:var(--bg);color:var(--ink);font:inherit;font-size:13px}
button{margin-top:14px;width:100%;background:var(--blue);color:#fff;border:0;border-radius:9px;padding:10px;font-size:13px;font-weight:600;cursor:pointer}
.err{color:#ff3b30;font-size:12px;margin-top:10px;min-height:16px}
</style></head><body><div class="box">
<h1>PulseDeck</h1><p>设备在线脉搏台 · 请输入访问令牌</p>
<input type="password" id="t" placeholder="admin_token" autofocus><div class="err" id="e"></div>
<button onclick="go()">进入</button>
</div><script>
function go(){var t=document.getElementById('t').value.trim();if(!t){document.getElementById('e').textContent='请输入令牌';return;}location.href='/?token='+encodeURIComponent(t);}
document.getElementById('t').addEventListener('keydown',function(e){if(e.key==='Enter')go();});
</script></body></html>"""

PAGE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 128 128'%3E%3Crect x='6' y='6' width='116' height='116' rx='28' fill='%232f7cf6'/%3E%3Cpath d='M18 66H36L44 44L56 88L66 58L72 66H110' fill='none' stroke='%23fff' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/%3E%3Ccircle cx='110' cy='66' r='8' fill='%2334c759'/%3E%3C/svg%3E">
<title>PulseDeck · 设备在线脉搏台</title>
<script src="https://cdn.jsdelivr.net/npm/lucide@0.468.0/dist/umd/lucide.min.js"></script>
<style>
:root{color-scheme:light dark;--bg:#f2f2f7;--card:#fff;--ink:#1c1c1e;--sub:#6e6e73;--line:#e3e3e8;
--blue:#007aff;--green:#34c759;--orange:#ff9500;--red:#ff3b30;--green-bg:rgba(52,199,89,.12);--red-bg:rgba(255,59,48,.11);--orange-bg:rgba(255,149,0,.13);--blue-bg:rgba(0,122,255,.10)}
@media(prefers-color-scheme:dark){:root{--bg:#000;--card:#1c1c1e;--ink:#f5f5f7;--sub:#98989f;--line:#38383a;--blue:#0a84ff;--green:#30d158;--orange:#ff9f0a;--red:#ff453a;--green-bg:rgba(48,209,88,.15);--red-bg:rgba(255,69,58,.15);--orange-bg:rgba(255,159,10,.15);--blue-bg:rgba(10,132,255,.16)}}
*{box-sizing:border-box}html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased;overflow:hidden}
.app{height:100vh;display:flex;flex-direction:column;padding:18px 24px 10px;max-width:1500px;margin:0 auto}
.top{display:flex;align-items:center;gap:12px;flex-shrink:0;margin-bottom:12px}
h1{font-size:24px;font-weight:700;letter-spacing:-.02em;margin:0}
.brand .tag{font-size:13px;color:var(--sub);margin-left:9px}
.spacer{flex:1}
.stats{display:flex;gap:7px}
.stat{background:var(--card);border-radius:10px;padding:6px 11px;display:flex;align-items:baseline;gap:6px}
.stat .num{font-size:21px;font-weight:700;line-height:1}
.stat .lbl{font-size:12px;color:var(--sub)}
.iconbtn{background:var(--card);border:0;border-radius:9px;width:32px;height:32px;display:flex;align-items:center;justify-content:center;cursor:pointer;color:var(--ink);flex-shrink:0;position:relative}
.iconbtn:hover{opacity:.8}
.iconbtn[data-tip]:hover::after{content:attr(data-tip);position:absolute;bottom:calc(100% + 6px);right:0;background:var(--ink);color:var(--bg);font-size:10.5px;white-space:nowrap;padding:4px 8px;border-radius:6px;pointer-events:none;z-index:5}
.btn{background:var(--blue);color:#fff;border:0;border-radius:9px;padding:8px 13px;font-size:13px;cursor:pointer;font-weight:600;white-space:nowrap;display:inline-flex;align-items:center;gap:6px}
.btn:hover{opacity:.9}.btn.ghost{background:transparent;color:var(--blue)}
.btn.danger{background:var(--red)}
.btn.sm{padding:6px 11px;font-size:12px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;flex:1;min-height:0;grid-auto-rows:256px;align-content:start;overflow-y:auto;padding-right:2px}
.card{background:var(--card);border-radius:12px;padding:11px 13px;display:flex;flex-direction:column;min-height:0;overflow:hidden}
.card-head{display:flex;justify-content:space-between;align-items:flex-start;gap:6px}
.card-name{font-size:15px;font-weight:600;line-height:1.3;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.badge{font-size:11.5px;font-weight:600;padding:3px 9px;border-radius:999px;white-space:nowrap;flex-shrink:0}
.badge.up{background:var(--green-bg);color:var(--green)}.badge.down{background:var(--red-bg);color:var(--red)}
.badge.new,.badge.late{background:var(--orange-bg);color:var(--orange)}
.tags{display:flex;flex-wrap:wrap;gap:4px;margin-top:7px;overflow:hidden;max-height:74px;line-height:1.5}
.tag{font-size:12px;padding:2px 7px;border-radius:5px;background:hsl(var(--h,210) 70% 92%);color:hsl(var(--h,210) 65% 28%);white-space:nowrap}
@media(prefers-color-scheme:dark){.tag{background:hsl(var(--h,210) 45% 22%);color:hsl(var(--h,210) 75% 82%)}}
.meta{font-size:12px;color:var(--sub);margin-top:6px;font-variant-numeric:tabular-nums;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bars{margin-top:auto;padding-top:5px;min-height:0;overflow:hidden}
.bars-label{font-size:11px;color:var(--sub);margin-bottom:4px}
.bar{display:flex;align-items:center;gap:5px;font-size:11px;margin:1px 0;font-variant-numeric:tabular-nums}
.bar .t{color:var(--sub);width:62px;flex-shrink:0}
.bar .track{flex:1;height:5px;background:var(--line);border-radius:4px;overflow:hidden}
.bar .fill{display:block;height:100%;background:var(--red);border-radius:4px;min-width:3px}
.bar .d{width:50px;text-align:right;color:var(--sub);flex-shrink:0}
.nohistory{font-size:11px;color:var(--sub);opacity:.65;margin-top:auto}
.card-foot{display:flex;justify-content:flex-end;margin-top:5px;flex-shrink:0}
.foot{flex-shrink:0;text-align:center;font-size:11px;color:var(--label-3,var(--sub));opacity:.6;padding:6px 0 2px}
.overlay{position:fixed;inset:0;background:rgba(0,0,0,.4);backdrop-filter:blur(12px);display:flex;align-items:center;justify-content:center;padding:20px;opacity:0;visibility:hidden;transition:opacity .18s,visibility .18s;z-index:10}
.overlay.open{opacity:1;visibility:visible}
.modal{background:var(--card);border-radius:16px;padding:20px 22px;width:100%;max-width:480px;max-height:88vh;overflow:auto;transform:scale(.96);transition:transform .2s cubic-bezier(.2,.8,.2,1)}
.overlay.open .modal{transform:scale(1)}
.modal h2{font-size:18px;font-weight:700;margin:0 0 3px}
.modal .desc{font-size:13px;color:var(--sub);margin:0 0 12px}
.modal label{display:block;font-size:12px;color:var(--sub);margin:10px 0 4px}
.modal input{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font:inherit;font-size:12.5px}
.set-pane select{padding:7px 9px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font:inherit;font-size:12.5px}
.modal textarea{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font:inherit;font-size:12.5px;resize:vertical}
.urlrow input{flex:1;min-width:0}
.modal .actions{display:flex;justify-content:flex-end;gap:8px;margin-top:14px;flex-wrap:wrap}
.urlrow{display:flex;gap:5px;align-items:center;margin-top:4px}
.linkbox{flex:1;background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:8px 10px;font:12px/1.5 ui-monospace,Consolas,monospace;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;user-select:all;cursor:pointer}
.err{color:var(--red);font-size:12.5px;margin-top:8px;min-height:16px}
.tagpicker{display:flex;flex-wrap:wrap;gap:5px;margin-top:5px}
.tagopt{font-size:11.5px;padding:4px 9px;border-radius:6px;border:1px solid hsl(var(--h,210) 55% 80%);background:hsl(var(--h,210) 70% 94%);color:hsl(var(--h,210) 65% 28%);cursor:pointer;user-select:none}
@media(prefers-color-scheme:dark){.tagopt{border-color:hsl(var(--h,210) 40% 35%);background:hsl(var(--h,210) 40% 20%);color:hsl(var(--h,210) 70% 82%)}}
.tagopt:hover{border-color:var(--blue)}
.tagopt.on{background:hsl(var(--h,210) 70% 45%);border-color:hsl(var(--h,210) 70% 45%);color:#fff}
@media(prefers-color-scheme:dark){.tagopt.on{background:hsl(var(--h,210) 65% 42%);border-color:hsl(var(--h,210) 65% 42%);color:#fff}}
.tagnew{display:flex;gap:5px;margin-top:8px}
.tagnew input{flex:1}
.settings-modal{max-width:760px;padding:0;display:flex;flex-direction:column;height:min(560px,86vh)}
.set-head{padding:18px 20px 14px;border-bottom:1px solid var(--line);display:flex;align-items:center}
.set-head h2{font-size:18px;font-weight:700;margin:0}
.set-body{display:flex;flex:1;min-height:0}
.set-nav{width:150px;flex-shrink:0;border-right:1px solid var(--line);padding:12px 10px;overflow:auto}
.set-nav-item{display:flex;align-items:center;gap:9px;padding:10px 11px;border-radius:8px;cursor:pointer;font-size:13px;color:var(--sub);margin-bottom:2px}
.set-nav-item:hover{background:var(--bg)}
.set-nav-item.active{background:var(--blue);color:#fff;font-weight:600}
.set-pane{flex:1;padding:20px 24px;overflow:auto;min-width:0}
.set-pane h3{font-size:17px;font-weight:700;margin:0 0 4px}
.set-pane .hint{font-size:13px;color:var(--sub);margin:0 0 18px}
.set-row{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:12px 0;border-bottom:1px solid var(--line)}
.set-row .k{font-size:14px;font-weight:600}
.set-row .d{font-size:12px;color:var(--sub);margin-top:2px}
.set-row input{max-width:230px}
.set-actions{display:flex;justify-content:flex-end;gap:8px;margin-top:18px}
.stray-row{display:flex;align-items:center;gap:10px;padding:10px 0;border-bottom:1px solid var(--line);cursor:pointer;font-size:13px}
.stray-row:hover{opacity:.75}
.stray-row .nm{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.stray-row .cnt{background:var(--red-bg);color:var(--red);font-size:11px;font-weight:600;padding:2px 7px;border-radius:999px}
.stray-detail{font:11px/1.7 ui-monospace,Consolas,monospace;color:var(--sub);max-height:180px;overflow:auto;background:var(--bg);border-radius:8px;padding:9px 11px;margin-top:8px}
.about-card{background:var(--bg);border-radius:12px;padding:18px}
.about-logo{font-size:22px;font-weight:700;letter-spacing:-.02em;margin:0}
.about-ver{font-size:13px;color:var(--label-3,var(--sub));font-weight:400;opacity:.8}
.about-card p{font-size:13px;color:var(--sub);margin:6px 0;line-height:1.7}
.about-card .spec{font:12px/1.9 ui-monospace,Consolas,monospace;margin-top:14px;padding-top:12px;border-top:1px solid var(--line)}
.toast{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:var(--ink);color:var(--bg);padding:9px 16px;border-radius:9px;font-size:13px;opacity:0;transition:opacity .2s;pointer-events:none;z-index:20}
.toast.show{opacity:1}
svg.lucide{width:15px;height:15px;stroke-width:2}
@media(max-width:640px){.app{padding:12px}.stats{display:none}.brand .tag{display:none}.cards{grid-template-columns:1fr}.set-nav{width:100px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</head>
<body>
<div class="app">
  <div class="top">
    <div class="brand"><img src="/icon.svg" alt="" style="width:30px;height:30px;border-radius:8px;flex-shrink:0"><h1>PulseDeck</h1></div>
    <span class="spacer"></span>
    <div class="stats" id="stats"></div>
    <button class="iconbtn" onclick="openSettings()" data-tip="设置" title="设置"><i data-lucide="settings"></i></button>
    <button class="btn" onclick="openAdd()"><i data-lucide="plus"></i>新增设备</button>
  </div>
  <div class="cards" id="cards"></div>
  <div class="foot" id="foot"></div>
</div>

<div class="overlay" id="editOverlay"><div class="modal">
  <h2>编辑设备信息</h2><p class="desc" id="editName"></p>
  <label>设备名称</label><input type="text" id="eName" maxlength="60" data-enter="saveSettings()">
  <label>上报 URL</label>
  <div class="urlrow"><input type="text" id="eUrl" readonly onfocus="this.select()" onclick="this.select()"><button class="iconbtn" onclick="copyText(document.getElementById('eUrl').value)" data-tip="复制" title="复制"><i data-lucide="copy"></i></button><button class="iconbtn" onclick="resetUrl()" data-tip="重设" title="重设"><i data-lucide="refresh-cw"></i></button></div>
  <label>设备描述（100 字内）</label>
  <textarea id="eDesc" maxlength="100" rows="2" placeholder="例如：办公室文件服务器" data-enter="saveSettings()"></textarea>
  <label>Period（秒）</label><input type="number" id="ePeriod" min="10" data-enter="saveSettings()">
  <label>Grace（秒）</label><input type="number" id="eGrace" min="0" data-enter="saveSettings()">
  <label>标签（至少 1 个，含操作系统；最多 10 个）</label>
  <div class="tagpicker" id="eTagsSel" style="margin-bottom:8px;padding-bottom:8px;border-bottom:1px solid var(--line)"></div>
  <label style="margin-top:2px">待选标签（点击添加）</label>
  <div class="tagpicker" id="eTags"></div>
  <div class="tagnew"><input type="text" id="eNewTag" placeholder="新建标签" maxlength="20" data-enter="addNewTag()"><button class="btn sm" onclick="addNewTag()">添加</button></div>
  <div class="err" id="eErr"></div>
  <div class="actions">
    <button class="btn ghost" onclick="askDelete()"><i data-lucide="trash-2"></i>删除设备</button>
    <span style="flex:1"></span>
    <button class="btn ghost" onclick="closeModal('editOverlay')">取消</button>
    <button class="btn" onclick="saveSettings()">保存</button>
  </div>
</div></div>

<div class="overlay" id="addOverlay"><div class="modal">
  <h2>新增设备</h2><p class="desc">创建后生成专属上报 URL，复制到新设备的定时任务。</p>
  <label>设备名称</label><input type="text" id="aName" placeholder="例如：书房 NAS" data-enter="addDevice()">
  <label>Period（秒）</label><input type="number" id="aPeriod" value="300" min="10" data-enter="addDevice()">
  <label>Grace（秒）</label><input type="number" id="aGrace" value="120" min="0" data-enter="addDevice()">
  <div class="err" id="aErr"></div>
  <div id="aResult" style="display:none">
    <label>上报 URL</label>
    <div class="urlrow"><input type="text" id="aUrl" readonly onfocus="this.select()" onclick="this.select()"><button class="iconbtn" onclick="copyText(document.getElementById('aUrl').value)" data-tip="复制" title="复制"><i data-lucide="copy"></i></button></div>
  </div>
  <div class="actions"><button class="btn ghost" onclick="closeModal('addOverlay')">关闭</button><button class="btn" id="aSubmit" onclick="addDevice()">创建</button></div>
</div></div>

<div class="overlay" id="delOverlay"><div class="modal" style="max-width:360px">
  <h2>删除设备</h2><p class="desc" id="dName"></p>
  <div id="dStep1">
    <p class="desc">删除后该设备从面板移除，旧 URL 的上报会被单独记录。</p>
    <div class="actions"><button class="btn ghost" onclick="closeModal('delOverlay')">取消</button><button class="btn danger" onclick="delStep2()">继续</button></div>
  </div>
  <div id="dStep2" style="display:none">
    <p class="desc">再次确认：确定删除这台设备？</p>
    <div class="actions"><button class="btn ghost" onclick="closeModal('delOverlay')">取消</button><button class="btn danger" onclick="doDelete()">确认删除</button></div>
  </div>
</div></div>

<div class="overlay" id="setOverlay"><div class="modal settings-modal">
  <div class="set-head"><h2>设置</h2><span class="spacer"></span><button class="iconbtn" onclick="closeModal('setOverlay')"><i data-lucide="x"></i></button></div>
  <div class="set-body">
    <div class="set-nav">
      <div class="set-nav-item active" data-sec="general" onclick="showSec('general')"><i data-lucide="sliders-horizontal"></i>常规</div>
      <div class="set-nav-item" data-sec="notify" onclick="showSec('notify')"><i data-lucide="bell"></i>通知</div>
      <div class="set-nav-item" data-sec="data" onclick="showSec('data')"><i data-lucide="database"></i>数据</div>
      <div class="set-nav-item" data-sec="info" onclick="showSec('info')"><i data-lucide="file-text"></i>信息</div>
      <div class="set-nav-item" data-sec="security" onclick="showSec('security')"><i data-lucide="shield"></i>安全</div>
      <div class="set-nav-item" data-sec="about" onclick="showSec('about')"><i data-lucide="info"></i>关于</div>
    </div>
    <div class="set-pane" id="setPane"></div>
  </div>
</div></div>

<div class="toast" id="toast"></div>
<script>
const AUTH="__AUTH_TOKEN__";
const OS_TAGS=['Windows','Ubuntu','Linux','TencentOS','Armbian','macOS','Android'];
const $=s=>document.querySelector(s);
let DATA=null, EDIT_TOKEN='', CFG=null, SEL_TAGS=[];
function api(path,opt){var sep=path.indexOf('?')>=0?'&':'?';return fetch(path+sep+'token='+encodeURIComponent(AUTH),opt);}
function fmtDur(sec){if(sec==null)return'进行中';sec=Math.round(sec);if(sec<60)return sec+'s';if(sec<3600)return Math.floor(sec/60)+'m';if(sec<86400)return Math.floor(sec/3600)+'h'+Math.floor(sec%3600/60)+'m';return Math.floor(sec/86400)+'d'+Math.floor(sec%86400/3600)+'h';}
function fmtTime(ts){var d=new Date(ts*1000);return(d.getMonth()+1)+'/'+d.getDate()+' '+String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0');}
function toast(m){var t=$('#toast');t.textContent=m;t.classList.add('show');setTimeout(function(){t.classList.remove('show');},1800);}
function icons(){if(window.lucide)lucide.createIcons();}
function hashHue(t){var h=0;for(var i=0;i<t.length;i++)h=(h*31+t.charCodeAt(i))>>>0;return h%360;}
function tagStyle(t){return '--h:'+hashHue(t);}
function baseUrl(){return (CFG&&CFG.base_url)?CFG.base_url.replace(/\/$/,''):location.origin;}
function reportUrl(d){return baseUrl()+'/ping/'+encodeURIComponent(d.name)+'/'+d.token;}
function copyText(t){if(navigator.clipboard){navigator.clipboard.writeText(t).then(function(){toast('已复制');},function(){fallbackCopy(t);});}else fallbackCopy(t);}
function fallbackCopy(t){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');toast('已复制');}catch(e){toast('复制失败，请手动选择');}document.body.removeChild(a);}
function statusOf(d){if(d.status==='down')return'down';if(d.age_seconds==null)return'new';if(d.age_seconds>d.period+d.grace)return'late';return'up';}
function render(){
  if(!DATA)return;
  var devs=DATA.devices;
  var up=devs.filter(function(d){return statusOf(d)==='up';}).length;
  var down=devs.filter(function(d){return['down','late'].indexOf(statusOf(d))>=0;}).length;
  $('#stats').innerHTML='<div class="stat"><span class="num" style="color:var(--blue)">'+devs.length+'</span><span class="lbl">设备</span></div><div class="stat"><span class="num" style="color:var(--green)">'+up+'</span><span class="lbl">在线</span></div><div class="stat"><span class="num" style="color:var(--red)">'+down+'</span><span class="lbl">离线</span></div>';
  var v=(CFG&&CFG.version)?CFG.version:'1.1.2';
  $('#foot').innerHTML='© 2026 PulseDeck · v'+v+' · 设备在线脉搏台';
  var maxDur=Math.max.apply(null,[1].concat(devs.map(function(d){return (d.events[0]&&d.events[0].duration)||0;})));
  $('#cards').innerHTML=devs.map(function(d){
    var st=statusOf(d);var evs=d.events.slice(0,2);
    var tags=(d.tags||[]).slice(0,8).map(function(t){return '<span class="tag" style="'+tagStyle(t)+'">'+t+'</span>';}).join('');
    var bars='<div class="nohistory">暂无掉线记录</div>';
    if(evs.length){bars='<div class="bars"><div class="bars-label">最近掉线</div>'+evs.map(function(e){var w=Math.max(4,Math.round((e.duration||0)/maxDur*100));return'<div class="bar"><span class="t">'+fmtTime(e.ts)+'</span><span class="track"><span class="fill" style="width:'+w+'%"></span></span><span class="d">'+fmtDur(e.duration)+'</span></div>';}).join('')+'</div>';}
    return'<div class="card"><div class="card-head"><span class="card-name" title="'+d.name+'">'+d.name+'</span><span class="badge '+st+'">'+(st==='up'?'在线':st==='down'?'离线':st==='late'?'迟到':'未上报')+'</span></div><div class="tags">'+tags+'</div><div class="meta">'+(d.age_seconds==null?'从未上报':'心跳 '+fmtDur(d.age_seconds)+' 前')+' · '+d.period+'s / '+d.grace+'s</div>'+bars+'<div class="card-foot"><button class="iconbtn" onclick="openEdit(\''+d.token+'\')" data-tip="编辑设备信息" title="编辑设备信息"><i data-lucide="settings-2"></i></button></div></div>';
  }).join('');
  icons();
}
function openModal(id){$('#'+id).classList.add('open');icons();}
function closeModal(id){$('#'+id).classList.remove('open');}
document.querySelectorAll('.overlay').forEach(function(o){o.addEventListener('click',function(e){if(e.target===o)closeModal(o.id);});});
document.addEventListener('keydown',function(e){
  if(e.key==='Escape'){document.querySelectorAll('.overlay.open').forEach(function(o){closeModal(o.id);});return;}
  var t=e.target;
  if(!t||!t.dataset||!t.dataset.enter)return;
  if(t.tagName==='TEXTAREA'){if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();eval(t.dataset.enter);}return;}
  if(e.key==='Enter'){e.preventDefault();eval(t.dataset.enter);}
});
function renderTags(){
  var sel=$('#eTagsSel'), box=$('#eTags');if(!sel||!box)return;
  var lib=(CFG&&CFG.tag_library)||[];
  sel.innerHTML=SEL_TAGS.length?SEL_TAGS.map(function(t){return'<span class="tagopt on" style="'+tagStyle(t)+'" onclick="toggleTag(\''+t.replace(/'/g,"\\'")+'\',this)">'+t+' ×</span>';}).join(''):'<span style="font-size:12px;color:var(--sub)">未选择</span>';
  box.innerHTML=lib.filter(function(t){return SEL_TAGS.indexOf(t)<0;}).map(function(t){return'<span class="tagopt" style="'+tagStyle(t)+'" onclick="toggleTag(\''+t.replace(/'/g,"\\'")+'\',this)">+ '+t+'</span>';}).join('');
}
function toggleTag(t){var i=SEL_TAGS.indexOf(t);if(i>=0){SEL_TAGS.splice(i,1);}else{if(SEL_TAGS.length>=10){toast('最多 10 个标签');return;}SEL_TAGS.push(t);}renderTags();}
async function addNewTag(){
  var inp=$('#eNewTag'),n=inp.value.trim();
  if(!n){toast('请输入标签名');return;}
  if(SEL_TAGS.indexOf(n)>=0){toast('已选择');return;}
  if(SEL_TAGS.length>=10){toast('最多 10 个标签');return;}
  var r=await api('/api/tag',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({admin_token:AUTH,name:n})});
  var j=await r.json();
  if(j.ok){CFG.tag_library=j.tags;SEL_TAGS.push(n);inp.value='';renderTags();toast('已添加');}
  else toast(j.error||'失败');
}
function openEdit(token){
  var d=DATA.devices.find(function(x){return x.token===token;});if(!d)return;
  EDIT_TOKEN=token;SEL_TAGS=(d.tags||[]).slice();
  $('#editName').textContent='ID: '+d.token;
  $('#eName').value=d.name;
  $('#eUrl').value=reportUrl(d);$('#eDesc').value=d.description||'';
  $('#ePeriod').value=d.period;$('#eGrace').value=d.grace;$('#eErr').textContent='';
  renderTags();openModal('editOverlay');
}
async function saveSettings(){
  var p=parseInt($('#ePeriod').value),g=parseInt($('#eGrace').value);
  if(!(p>=10)||!(g>=0)){$('#eErr').textContent='period 至少 10，grace 不能为负';return;}
  if(SEL_TAGS.length<1){$('#eErr').textContent='至少选择 1 个标签';return;}
  if(SEL_TAGS.length>10){$('#eErr').textContent='最多 10 个标签';return;}
  var hasOS=SEL_TAGS.some(function(t){return OS_TAGS.indexOf(t)>=0;});
  if(!hasOS){$('#eErr').textContent='至少包含 1 个操作系统标签';return;}
  try{
    var nm=$('#eName').value.trim();
    if(!/^[A-Za-z0-9_-]{1,40}$/.test(nm)){$('#eErr').textContent='设备名只能字母数字下划线连字符，1-40 位';return;}
    var r=await api('/api/settings',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,period:p,grace:g,tags:SEL_TAGS,admin_token:AUTH})});
    var j=await r.json();
    if(!j.ok){$('#eErr').textContent=j.error||('失败 '+r.status);return;}
    if(nm!==DATA.devices.find(function(x){return x.token===EDIT_TOKEN;}).name){
      var r2=await api('/api/rename',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,name:nm,admin_token:AUTH})});
      var j2=await r2.json();
      if(!j2.ok){$('#eErr').textContent=j2.error||'改名失败';return;}
    }
    var desc=$('#eDesc').value.trim();
    var r3=await api('/api/description',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,description:desc,admin_token:AUTH})});
    var j3=await r3.json();if(!j3.ok){$('#eErr').textContent=j3.error||'描述保存失败';return;}
    closeModal('editOverlay');toast('已保存');await load();
  }catch(e){$('#eErr').textContent='网络错误';}
}
async function resetUrl(){
  if(!confirm('重设后旧 URL 立即失效，已配置在设备上的定时任务需同步更新。确定继续？'))return;
  var r=await api('/api/reset-token',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,admin_token:AUTH})});
  var j=await r.json();
  if(j.ok){EDIT_TOKEN=j.token;var d=DATA.devices.find(function(x){return x.token===j.token;});$('#eUrl').value=d?reportUrl(d):'';toast('已生成新 URL');await load();}
  else toast(j.error||'失败');
}
function openAdd(){$('#aName').value='';$('#aPeriod').value=300;$('#aGrace').value=120;$('#aErr').textContent='';$('#aResult').style.display='none';$('#aSubmit').style.display='';openModal('addOverlay');}
async function addDevice(){
  var name=$('#aName').value.trim(),p=parseInt($('#aPeriod').value),g=parseInt($('#aGrace').value);
  if(!/^[A-Za-z0-9_-]{1,40}$/.test(name)){$('#aErr').textContent='设备名只能字母数字下划线连字符，1-40 位';return;}
  if(!(p>=10)||!(g>=0)){$('#aErr').textContent='period 至少 10，grace 不能为负';return;}
  try{
    var r=await api('/api/register',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:name,period:p,grace:g,admin_token:AUTH})});
    var j=await r.json();
    if(j.ok){
      $('#aUrl').value=baseUrl()+'/ping/'+encodeURIComponent(name)+'/'+j.token;
      $('#aResult').style.display='block';$('#aSubmit').style.display='none';$('#aErr').textContent='';toast('已创建，请在编辑中补充标签');await load();
    }else $('#aErr').textContent=j.error||('失败 '+r.status);
  }catch(e){$('#aErr').textContent='网络错误';}
}
function askDelete(){
  var d=DATA.devices.find(function(x){return x.token===EDIT_TOKEN;});
  $('#dName').textContent=d?d.name:'';$('#dStep1').style.display='';$('#dStep2').style.display='none';openModal('delOverlay');
}
function delStep2(){$('#dStep1').style.display='none';$('#dStep2').style.display='';}
async function doDelete(){
  try{
    var r=await api('/api/delete',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:EDIT_TOKEN,admin_token:AUTH})});
    var j=await r.json();
    if(j.ok){closeModal('delOverlay');closeModal('editOverlay');toast('已删除');await load();}
    else toast(j.error||'删除失败');
  }catch(e){toast('网络错误');}
}
async function openSettings(){
  try{var r=await api('/api/config');CFG=await r.json();}catch(e){CFG={version:'?',check_interval:30,bark_url:'',tag_library:[]};}
  showSec('general');openModal('setOverlay');render();
}
function nav(sec){document.querySelectorAll('.set-nav-item').forEach(function(x){x.classList.toggle('active',x.dataset.sec===sec);});}
async function showSec(sec){
  nav(sec);var p=$('#setPane');
  if(sec==='general'){
    p.innerHTML='<h3>常规</h3><p class="hint">服务运行参数，修改后立即生效。</p>'+
      '<div class="set-row"><div><div class="k">探测间隔</div><div class="d">看门狗扫描周期，秒</div></div><input type="number" id="gCi" min="10" data-enter="saveGeneral()" value="'+(CFG.check_interval||30)+'"></div>'+
      '<div class="set-row"><div><div class="k">基础 URL</div><div class="d">上报地址前缀，留空用当前访问地址</div></div><input type="text" id="gBase" data-enter="saveGeneral()" value="'+((CFG.base_url||'').replace(/"/g,'&quot;'))+'" placeholder="http://本机IP:端口"></div>'+
      '<div class="set-actions"><button class="btn" onclick="saveGeneral()">保存</button></div>';
  }else if(sec==='notify'){
    p.innerHTML='<h3>通知</h3><p class="hint">设备离线或恢复时通过 Bark 推送到手机。</p>'+
      '<label>Bark URL</label><input type="text" id="nBark" value="'+(CFG.bark_url||'').replace(/"/g,'&quot;')+'" placeholder="https://push.example.com/yourkey" data-enter="saveBark()">'+
      '<div class="set-row"><div><div class="k">通知级别</div><div class="d">离线通知的送达级别</div></div><select id="nLevel"><option value="timeSensitive">timeSensitive（时效性）</option><option value="active">active（普通）</option><option value="passive">passive（静默）</option></select></div>'+
      '<div class="set-row"><div><div class="k">离线提示音</div><div class="d">on 设备离线时的提示音</div></div><input type="text" id="nSound" value="'+(CFG.bark_sound||'').replace(/"/g,'&quot;')+'" placeholder="alarm"></div>'+
      '<div class="set-row"><div><div class="k">通知分组</div><div class="d">手机通知折叠分组名</div></div><input type="text" id="nGroup" value="'+(CFG.bark_group||'').replace(/"/g,'&quot;')+'" placeholder="pulsesdeck"></div>'+
      '<div class="set-row"><div><div class="k">离线图标</div><div class="d">离线通知的图标 URL（可空）</div></div><input type="text" id="nIconOff" value="'+(CFG.bark_icon_offline||'').replace(/"/g,'&quot;')+'"></div>'+
      '<div class="set-row"><div><div class="k">在线图标</div><div class="d">恢复通知的图标 URL（可空）</div></div><input type="text" id="nIconOn" value="'+(CFG.bark_icon_online||'').replace(/"/g,'&quot;')+'"></div>'+
      '<div class="set-row"><div><div class="k">点击跳转</div><div class="d">点击通知打开的页面（可空）</div></div><input type="text" id="nClick" value="'+(CFG.bark_click_url||'').replace(/"/g,'&quot;')+'" placeholder="https://..."></div>'+
      '<div class="set-actions"><button class="btn ghost" onclick="saveBark()">保存</button><button class="btn" onclick="testNotify()">发送测试推送</button></div>';
  }else if(sec==='data'){
    p.innerHTML='<h3>数据</h3><p class="hint">事件与失联记录按 30 天自动清理，也可手动清空。</p>'+
      '<div class="set-row"><div><div class="k">掉线事件历史</div><div class="d">设备 UP/DOWN 与掉线时长</div></div><button class="btn ghost sm" onclick="clearEvents()">清空</button></div>'+
      '<div class="set-row"><div><div class="k">设备数量</div><div class="d">当前在管设备</div></div><div style="font-size:16px;font-weight:700">'+(DATA?DATA.devices.length:'-')+'</div></div>'+
      '<h3 style="margin-top:20px">失联上报</h3><p class="hint">已删除设备仍用旧 URL 上报的记录，点击展开明细。</p><div id="setStrays">加载中…</div>'+
      '<div class="set-actions"><button class="btn ghost" onclick="clearStrays()">清空失联记录</button></div>';
    loadStrays();
  }else if(sec==='info'){
    p.innerHTML='<h3>信息</h3><p class="hint">服务运行信息，只读展示。</p>'+
      '<div class="set-row"><div><div class="k">配置文件</div><div class="d">服务级设置存放位置</div></div><div style="font:11px ui-monospace,monospace;color:var(--sub)">'+(CFG.config_path||'')+'</div></div>'+
      '<div class="set-row"><div><div class="k">数据库</div><div class="d">设备与事件数据</div></div><div style="font:11px ui-monospace,monospace;color:var(--sub)">'+(CFG.db_path||'')+'</div></div>'+
      '<div class="set-row"><div><div class="k">日志</div><div class="d">按系统自动选择</div></div><div style="font:11px ui-monospace,monospace;color:var(--sub)">'+(CFG.log_path||'')+'</div></div>'+
      '<div class="set-row"><div><div class="k">版本</div><div class="d">当前运行版本</div></div><div style="font-size:16px;font-weight:700">v'+(CFG.version||'?')+'</div></div>';
  }else if(sec==='security'){
    p.innerHTML='<h3>安全</h3><p class="hint">管理令牌用于访问控制面板与所有设置接口。</p>'+
      '<div class="set-row"><div><div class="k">当前令牌</div><div class="d">修改后需用新令牌重新登录</div></div></div>'+
      '<input type="password" id="sNew" placeholder="新令牌（至少 12 位）" data-enter="changeToken()">'+
      '<div class="set-actions"><button class="btn danger" onclick="changeToken()">修改令牌</button></div>'+
      '<div class="err" id="sErr"></div>';
  }else if(sec==='about'){
    var repo=(CFG.repo_url||'').replace(/"/g,'&quot;');
    p.innerHTML='<div class="about-card"><div style="display:flex;align-items:center;gap:10px;margin-bottom:10px"><img src="/icon.svg" style="width:40px;height:40px;border-radius:10px"><div class="about-logo" style="margin:0">PulseDeck</div><span class="about-ver">v'+(CFG.version||'?')+'</span></div>'+
      '<p>设备在线脉搏台。通过心跳上报检测设备存活状态，超时自动推送告警，提供轻量单屏仪表盘与设备管理。</p>'+
      '<p>不依赖第三方协调服务，仅用 Python 标准库实现，可部署在任意低配 Linux 主机。</p>'+
      '<div class="spec">Python 标准库 · SQLite · Bark 推送<br>单文件部署 · 无外部数据库</div>'+
      (repo?'<div style="margin-top:16px"><a class="btn" href="'+repo+'" target="_blank" rel="noopener"><i data-lucide="github"></i>源代码 · Gitea</a></div>':'')+
      '</div>';
  }
  icons();
}
async function saveGeneral(){
  var ci=parseInt($('#gCi').value);
  if(!(ci>=10)){toast('探测间隔至少 10 秒');return;}
  var base=$('#gBase')?$('#gBase').value.trim():'';
  var body={admin_token:AUTH,check_interval:ci};
  if(base||CFG.base_url) body.base_url=base;
  var r=await api('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  var j=await r.json();if(j.ok){CFG.check_interval=ci;CFG.base_url=base;toast('已保存');}else toast(j.error||'失败');
}
async function saveBark(){
  var u=$('#nBark').value.trim();
  var body={admin_token:AUTH,bark_url:u,bark_level:$('#nLevel').value,bark_sound:$('#nSound').value.trim(),bark_group:$('#nGroup').value.trim(),bark_icon_offline:$('#nIconOff').value.trim(),bark_icon_online:$('#nIconOn').value.trim(),bark_click_url:$('#nClick').value.trim()};
  var r=await api('/api/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  var j=await r.json();if(j.ok){Object.assign(CFG,body);delete CFG.admin_token;toast('已保存');}else toast(j.error||'失败');
}
async function testNotify(){
  var r=await api('/api/test-notify',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({admin_token:AUTH})});
  if(r.ok)toast('测试推送已发出');else toast('推送失败');
}
async function loadStrays(){
  var r=await api('/api/strays');var j=await r.json();
  var box=$('#setStrays');if(!box)return;
  if(!j.length){box.innerHTML='<div class="desc">暂无失联上报记录</div>';return;}
  box.innerHTML=j.map(function(s){return'<div class="stray-row" onclick="showStray(\''+s.token+'\',this)"><span class="nm">'+s.name+' · '+fmtTime(s.last_ts)+'</span><span class="cnt">'+s.cnt+' 次</span></div>';}).join('');
}
async function showStray(token,row){
  var old=row.parentNode.querySelector('.stray-detail');if(old){old.remove();return;}
  var r=await api('/api/strays?token2='+encodeURIComponent(token));var j=await r.json();
  var div=document.createElement('div');div.className='stray-detail';
  div.innerHTML=j.length?j.map(function(ts){return fmtTime(ts);}).join(' · '):'无明细';
  row.parentNode.insertBefore(div,row.nextSibling);
}
async function clearStrays(){
  var r=await api('/api/clear-strays',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({admin_token:AUTH})});
  if(r.ok){toast('已清空');showSec('data');load();}else toast('失败');
}
async function clearEvents(){
  var r=await api('/api/clear-events',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({admin_token:AUTH})});
  if(r.ok){toast('已清空');load();}else toast('失败');
}
async function changeToken(){
  var n=$('#sNew').value.trim();
  if(n.length<12){$('#sErr').textContent='新令牌至少 12 位';return;}
  var r=await api('/api/change-token',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({admin_token:AUTH,new_token:n})});
  var j=await r.json();
  if(j.ok){toast('已修改，请用新令牌重新登录');setTimeout(function(){location.href='/';},1200);}
  else $('#sErr').textContent=j.error||'失败';
}
async function load(){
  try{
    var r=await api('/api/dashboard');
    if(r.status===401){location.href='/';return;}
    DATA=await r.json();render();
  }catch(e){}
}
async function boot(){
  try{var r=await api('/api/config');CFG=await r.json();}catch(e){CFG={version:'?',check_interval:30,bark_url:'',tag_library:[],repo_url:''};}
  await load();
}
boot();setInterval(load,15000);setInterval(function(){if(DATA)render();},1000);
</script>
</body>
</html>"""


class Handler(BaseHTTPRequestHandler):
    cfg = None
    store = None

    def _respond(self, code, text, ctype="text/plain; charset=utf-8"):
        data = text.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _json(self, code, obj):
        self._respond(code, json.dumps(obj, ensure_ascii=False), "application/json; charset=utf-8")

    def _auth(self, token):
        expected = self.cfg.get("admin_token", "")
        return bool(expected) and token == expected

    def _qtoken(self):
        q = urllib.parse.parse_qs(urllib.parse.urlsplit(self.path).query)
        return q.get("token", [""])[0]

    def do_GET(self):
        parts = urllib.parse.urlsplit(self.path)
        path = parts.path
        if path == "/":
            t = self._qtoken()
            if self._auth(t):
                self._respond(200, PAGE.replace("__AUTH_TOKEN__", t), "text/html; charset=utf-8")
            else:
                self._respond(200, LOGIN_PAGE, "text/html; charset=utf-8")
        elif path == "/icon.svg":
            with open(os.path.join(ROOT, "pulsedeck-icon.svg"), encoding="utf-8") as f:
                self._respond(200, f.read(), "image/svg+xml; charset=utf-8")
        elif path.startswith("/ping/"):
            rest = [urllib.parse.unquote(x) for x in path[len("/ping/"):].strip("/").split("/")]
            token = rest[-1] if len(rest) >= 2 else ""
            if token and self.store.ping(token):
                self._json(200, {
                    "ok": True,
                    "status": "received",
                    "version": VERSION,
                    "device": rest[0] if len(rest) >= 2 else "",
                    "time": datetime.now().isoformat(timespec="seconds"),
                })
            else:
                self.store.add_stray(token)
                self._respond(404, "unknown token")
        elif path == "/api/dashboard":
            if not self._auth(self._qtoken()):
                self._json(401, {"error": "unauthorized"})
                return
            devices = []
            for d in self.store.all():
                devices.append({
                    "token": d["token"], "name": d["name"], "status": d["status"],
                    "period": d["period"], "grace": d["grace"],
                    "tags": json.loads(d.get("tags") or "[]"),
                    "description": d.get("description", ""),
                    "age_seconds": int(time.time() - d["last_seen"]) if d["last_seen"] else None,
                    "events": [{"ts": e["ts"], "duration": e["duration"]}
                               for e in self.store.events(d["token"], limit=3)],
                })
            self._json(200, {
                "devices": devices,
                "stray_count": sum(s["cnt"] for s in self.store.stray_stats()),
            })
        elif path == "/api/strays":
            if not self._auth(self._qtoken()):
                self._json(401, {"error": "unauthorized"})
                return
            q = urllib.parse.parse_qs(parts.query)
            token = q.get("token2", [""])[0]
            if token:
                self._json(200, self.store.stray_detail(token))
            else:
                self._json(200, self.store.stray_stats())
        elif path == "/api/config":
            if not self._auth(self._qtoken()):
                self._json(401, {"error": "unauthorized"})
                return
            self._json(200, {
                "version": VERSION,
                "check_interval": self.cfg.get("check_interval", 30),
                "bark_url": self.cfg.get("bark_url", ""),
                "config_path": self.cfg.get("_config_path", ""),
                "db_path": self.cfg.get("_db_path", ""),
                "log_path": self.cfg.get("log_file", ""),
                "repo_url": self.cfg.get("repo_url", ""),
                "base_url": self.cfg.get("base_url", ""),
                "bark_level": self.cfg.get("bark_level", "timeSensitive"),
                "bark_sound": self.cfg.get("bark_sound", "alarm"),
                "bark_group": self.cfg.get("bark_group", "pulsesdeck"),
                "bark_icon_offline": self.cfg.get("bark_icon_offline", ""),
                "bark_icon_online": self.cfg.get("bark_icon_online", ""),
                "bark_click_url": self.cfg.get("bark_click_url", ""),
                "tag_library": self.store.all_tags(),
            })
        elif path == "/health":
            self._respond(200, "ok")
        else:
            self._respond(404, "not found")

    def _body(self):
        length = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(length).decode("utf-8"))

    def do_POST(self):
        path = urllib.parse.urlsplit(self.path).path
        try:
            body = self._body()
        except Exception as e:
            self._json(400, {"ok": False, "error": str(e)})
            return
        if not self._auth(body.get("admin_token", "")):
            self._json(403, {"ok": False, "error": "令牌错误"})
            return
        if path == "/api/register":
            name = body.get("name", "").strip()
            period = int(body.get("period", 0))
            grace = int(body.get("grace", -1))
            if not valid_name(name):
                self._json(400, {"ok": False, "error": "设备名只能字母数字下划线连字符，1-40 位，不能中文"})
                return
            if period < 10 or grace < 0:
                self._json(400, {"ok": False, "error": "period 至少 10，grace 不能为负"})
                return
            token = secrets.token_hex(4)
            while self.store.has_device(token):
                token = secrets.token_hex(4)
            tags = body.get("tags", [])
            tags = [str(t).strip() for t in tags if str(t).strip()][:10]
            for t in tags:
                self.store.add_tag(t)
            self.store.add_device(token, name, period, grace, tags)
            log("REGISTER %s token=%s" % (name, token), self.cfg.get("log_file"))
            self._json(200, {"ok": True, "token": token})
        elif path == "/api/settings":
            token = body.get("token", "")
            period = int(body.get("period", 0))
            grace = int(body.get("grace", -1))
            if period < 10 or grace < 0:
                self._json(400, {"ok": False, "error": "period 至少 10，grace 不能为负"})
                return
            if not self.store.update_settings(token, period, grace):
                self._json(404, {"ok": False, "error": "设备不存在"})
                return
            if "tags" in body:
                tags = [str(t).strip() for t in body["tags"] if str(t).strip()][:10]
                if len(tags) < 1:
                    self._json(400, {"ok": False, "error": "至少 1 个标签"})
                    return
                for t in tags:
                    self.store.add_tag(t)
                self.store.set_tags(token, tags)
            log("SETTINGS %s period=%d grace=%d" % (token, period, grace), self.cfg.get("log_file"))
            self._json(200, {"ok": True})
        elif path == "/api/description":
            token = body.get("token", "")
            desc = body.get("description", "").strip()[:100]
            if not self.store.has_device(token):
                self._json(404, {"ok": False, "error": "设备不存在"})
                return
            self.store.set_description(token, desc)
            self._json(200, {"ok": True})
        elif path == "/api/rename":
            token = body.get("token", "")
            name = body.get("name", "").strip()
            if not valid_name(name):
                self._json(400, {"ok": False, "error": "设备名只能字母数字下划线连字符，1-40 位，不能中文"})
                return
            if self.store.token_in_use_by_name(token, name):
                self._json(400, {"ok": False, "error": "设备名已存在"})
                return
            if not self.store.rename_device(token, name):
                self._json(404, {"ok": False, "error": "设备不存在"})
                return
            log("RENAME %s -> %s" % (token, name), self.cfg.get("log_file"))
            self._json(200, {"ok": True})
        elif path == "/api/reset-token":
            old = body.get("token", "")
            new = secrets.token_hex(4)
            while self.store.has_device(new):
                new = secrets.token_hex(4)
            if not self.store.reset_token(old, new):
                self._json(404, {"ok": False, "error": "设备不存在"})
                return
            log("RESET TOKEN %s -> %s" % (old, new), self.cfg.get("log_file"))
            self._json(200, {"ok": True, "token": new})
        elif path == "/api/delete":
            token = body.get("token", "")
            name = self.store.delete_device(token)
            if not name:
                self._json(404, {"ok": False, "error": "设备不存在"})
                return
            log("DELETE %s token=%s" % (name, token), self.cfg.get("log_file"))
            self._json(200, {"ok": True})
        elif path == "/api/config":
            ci = body.get("check_interval")
            bu = body.get("bark_url")
            if ci is not None:
                ci = int(ci)
                if ci < 10:
                    self._json(400, {"ok": False, "error": "探测间隔至少 10 秒"})
                    return
                self.cfg["check_interval"] = ci
            if bu is not None:
                bu = bu.strip()
                if bu and not bu.startswith("https://"):
                    self._json(400, {"ok": False, "error": "bark_url 必须是 https:// 开头"})
                    return
                self.cfg["bark_url"] = bu
            for bk in ("bark_level", "bark_sound", "bark_group", "bark_icon_offline", "bark_icon_online", "bark_click_url"):
                if bk in body:
                    self.cfg[bk] = body[bk].strip() if isinstance(body[bk], str) else body[bk]
            if "base_url" in body:
                bu2 = body["base_url"].strip().rstrip("/")
                if bu2 and not re.match(r"^https?://", bu2):
                    self._json(400, {"ok": False, "error": "base_url 必须以 http:// 或 https:// 开头"})
                    return
                self.cfg["base_url"] = bu2
            if "repo_url" in body:
                ru = body["repo_url"].strip()
                if ru and not ru.startswith("https://"):
                    self._json(400, {"ok": False, "error": "仓库地址必须是 https:// 开头"})
                    return
                self.cfg["repo_url"] = ru
            self._save_config()
            log("CONFIG check_interval=%s" % self.cfg.get("check_interval"), self.cfg.get("log_file"))
            self._json(200, {"ok": True})
        elif path == "/api/test-notify":
            send_bark(self.cfg, "PulseDeck 测试", "如果你收到这条，说明通知通道正常",
                      level=self.cfg.get("bark_level", "active"),
                      sound=self.cfg.get("bark_sound", ""),
                      group=self.cfg.get("bark_group", "pulsesdeck"),
                      url=self.cfg.get("bark_click_url", ""))
            self._json(200, {"ok": True})
        elif path == "/api/clear-strays":
            self.store.clear_strays()
            log("CLEAR strays", self.cfg.get("log_file"))
            self._json(200, {"ok": True})
        elif path == "/api/clear-events":
            self.store.clear_events()
            log("CLEAR events", self.cfg.get("log_file"))
            self._json(200, {"ok": True})
        elif path == "/api/tag":
            name = body.get("name", "").strip()
            if not name or len(name) > 20:
                self._json(400, {"ok": False, "error": "标签名 1-20 字符"})
                return
            self.store.add_tag(name)
            self._json(200, {"ok": True, "tags": self.store.all_tags()})
        elif path == "/api/change-token":
            new = body.get("new_token", "").strip()
            if len(new) < 12:
                self._json(400, {"ok": False, "error": "新令牌至少 12 位"})
                return
            self.cfg["admin_token"] = new
            self._save_config()
            log("CHANGE admin_token", self.cfg.get("log_file"))
            self._json(200, {"ok": True, "token": new})
        else:
            self._respond(404, "not found")

    def _save_config(self):
        with open(self.cfg["_config_path"], "w", encoding="utf-8") as f:
            json.dump({k: v for k, v in self.cfg.items() if not k.startswith("_") and k != "log_file"},
                      f, ensure_ascii=False, indent=2)

    def log_message(self, fmt, *args):
        pass


def main():
    ap = argparse.ArgumentParser(description="PulseDeck 设备在线脉搏台")
    ap.add_argument("--config", default=os.path.join(ROOT, "config.json"))
    ap.add_argument("--host")
    ap.add_argument("--port", type=int)
    args = ap.parse_args()

    with open(args.config, encoding="utf-8") as f:
        cfg = json.load(f)

    host = args.host or cfg.get("host", "127.0.0.1")
    port = args.port or cfg.get("port", 14600)
    log_file = default_log_path()
    cfg["log_file"] = log_file
    db_file = cfg.get("db_file", "heartbeat.db")
    if not os.path.isabs(db_file):
        db_file = os.path.join(ROOT, db_file)

    cfg["_config_path"] = args.config
    cfg["_db_path"] = db_file
    store = Store(db_file)
    Handler.cfg = cfg
    Handler.store = store

    watchdog = Watchdog(cfg, store)
    watchdog.start()
    server = ThreadingHTTPServer((host, port), Handler)
    log("PulseDeck 启动 %s:%d · %d 台设备" % (host, port, len(store.all())), log_file)

    def shutdown(signum, frame):
        log("收到退出信号", log_file)
        threading.Thread(target=server.shutdown, daemon=True).start()

    signal.signal(signal.SIGTERM, shutdown)
    signal.signal(signal.SIGINT, shutdown)

    try:
        server.serve_forever()
    finally:
        watchdog.stop()
        server.server_close()
        log("服务已停止", log_file)


if __name__ == "__main__":
    main()
