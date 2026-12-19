#!/usr/bin/env python3
"""PulseDeck SQLite 存储层。"""
import json, sqlite3, time

SCHEMA = """
CREATE TABLE IF NOT EXISTS devices (
    token TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    period INTEGER NOT NULL,
    grace INTEGER NOT NULL,
    last_seen REAL NOT NULL DEFAULT 0,
    status TEXT NOT NULL DEFAULT 'new',
    tags TEXT NOT NULL DEFAULT '[]',
    description TEXT NOT NULL DEFAULT '',
    notify INTEGER NOT NULL DEFAULT 1,
    created_at REAL NOT NULL DEFAULT 0,
    is_local INTEGER NOT NULL DEFAULT 0,
    hidden INTEGER NOT NULL DEFAULT 0,
    sort_order INTEGER NOT NULL DEFAULT 0,
    os TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    token TEXT NOT NULL,
    kind TEXT NOT NULL,
    ts REAL NOT NULL,
    duration REAL
);
CREATE INDEX IF NOT EXISTS idx_events_token_ts ON events(token, ts DESC);
CREATE TABLE IF NOT EXISTS tag_library (
    name TEXT PRIMARY KEY
);
CREATE TABLE IF NOT EXISTS state_baseline (
    token TEXT PRIMARY KEY,
    ts REAL NOT NULL,
    kind TEXT NOT NULL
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
            if "notify" not in cols:
                conn.execute("ALTER TABLE devices ADD COLUMN notify INTEGER NOT NULL DEFAULT 1")
            if "created_at" not in cols:
                conn.execute("ALTER TABLE devices ADD COLUMN created_at REAL NOT NULL DEFAULT 0")
            if "is_local" not in cols:
                conn.execute("ALTER TABLE devices ADD COLUMN is_local INTEGER NOT NULL DEFAULT 0")
            if "hidden" not in cols:
                conn.execute("ALTER TABLE devices ADD COLUMN hidden INTEGER NOT NULL DEFAULT 0")
            if "sort_order" not in cols:
                conn.execute("ALTER TABLE devices ADD COLUMN sort_order INTEGER NOT NULL DEFAULT 0")
            if "os" not in cols:
                conn.execute("ALTER TABLE devices ADD COLUMN os TEXT NOT NULL DEFAULT ''")
            # 首次启用排序字段时，按「服务端优先 + 名称」初始化顺序
            if not conn.execute("SELECT 1 FROM devices WHERE sort_order<>0 LIMIT 1").fetchone():
                rows = conn.execute("SELECT token FROM devices ORDER BY is_local DESC, name").fetchall()
                for i, r in enumerate(rows):
                    conn.execute("UPDATE devices SET sort_order=? WHERE token=?", (i, r[0]))
            # 老设备没有添加时间：用最早一条事件或状态基线的时刻补齐，只补一次
            for r in conn.execute("SELECT token FROM devices WHERE created_at<=0").fetchall():
                ts = None
                ev = conn.execute("SELECT MIN(ts) FROM events WHERE token=?", (r[0],)).fetchone()
                if ev and ev[0]:
                    ts = ev[0]
                else:
                    bl = conn.execute("SELECT ts FROM state_baseline WHERE token=?", (r[0],)).fetchone()
                    if bl and bl[0]:
                        ts = bl[0]
                if ts:
                    conn.execute("UPDATE devices SET created_at=? WHERE token=?", (ts, r[0]))
            conn.commit()
        finally:
            conn.close()

    def _conn(self):
        conn = sqlite3.connect(self.path, timeout=10)
        conn.row_factory = sqlite3.Row
        return conn

    def ensure_local(self, hostname):
        """确保服务端设备存在：首次创建，之后仅更新名称。返回该设备。"""
        conn = self._conn()
        try:
            row = conn.execute("SELECT * FROM devices WHERE is_local=1").fetchone()
            if row:
                if row["name"] != hostname:
                    conn.execute("UPDATE devices SET name=? WHERE token=?", (hostname, row["token"]))
                    conn.commit()
                return dict(conn.execute("SELECT * FROM devices WHERE is_local=1").fetchone())
            row = conn.execute("SELECT 1 FROM devices WHERE token='local'").fetchone()
            if row:
                conn.execute("UPDATE devices SET is_local=1, name=?, last_seen=0, status='up' WHERE token='local'", (hostname,))
            else:
                conn.execute("INSERT INTO devices(token,name,period,grace,last_seen,status,tags,description,notify,created_at,is_local,hidden) "
                             "VALUES('local',?,300,120,0,'up','[]','',1,?,1,0)", (hostname, time.time()))
            conn.commit()
            return dict(conn.execute("SELECT * FROM devices WHERE is_local=1").fetchone())
        finally:
            conn.close()

    def local_device(self):
        conn = self._conn()
        try:
            r = conn.execute("SELECT * FROM devices WHERE is_local=1").fetchone()
            return dict(r) if r else None
        finally:
            conn.close()

    def set_hidden(self, token, hidden):
        conn = self._conn()
        try:
            conn.execute("UPDATE devices SET hidden=? WHERE token=?", (1 if hidden else 0, token))
            conn.commit()
        finally:
            conn.close()

    def device_by_token(self, token):
        conn = self._conn()
        try:
            r = conn.execute("SELECT * FROM devices WHERE token=?", (token,)).fetchone()
            return dict(r) if r else None
        finally:
            conn.close()

    def ping(self, token, name=None, min_interval=0):
        """更新 last_seen。min_interval>0 时距上次更新不足该秒数的重复请求被忽略，
        返回 (ok, throttled)。ok 表示设备存在（名/token 匹配）。"""
        conn = self._conn()
        try:
            row = conn.execute("SELECT last_seen, period, grace FROM devices WHERE token=?", (token,)).fetchone()
            if not row:
                return False, False
            if name is not None:
                nm = conn.execute("SELECT name FROM devices WHERE token=?", (token,)).fetchone()
                if not nm or nm["name"] != name:
                    return False, False
            now = time.time()
            last = row["last_seen"]
            floor = max(min_interval, 0)
            if last and floor and (now - last) < floor:
                return True, True
            conn.execute("UPDATE devices SET last_seen=? WHERE token=?", (now, token))
            conn.commit()
            return True, False
        finally:
            conn.close()

    def set_notify(self, token, enabled):
        conn = self._conn()
        try:
            conn.execute("UPDATE devices SET notify=? WHERE token=?", (1 if enabled else 0, token))
            conn.commit()
        finally:
            conn.close()

    def set_all_notify(self, enabled):
        conn = self._conn()
        try:
            conn.execute("UPDATE devices SET notify=?", (1 if enabled else 0,))
            conn.commit()
        finally:
            conn.close()

    def all(self):
        conn = self._conn()
        try:
            return [dict(r) for r in conn.execute("SELECT rowid AS added_seq, * FROM devices ORDER BY name")]
        finally:
            conn.close()

    def set_status(self, token, status):
        conn = self._conn()
        try:
            conn.execute("UPDATE devices SET status=? WHERE token=?", (status, token))
            conn.commit()
        finally:
            conn.close()

    def add_device(self, token, name, period, grace, tags=None, os_type=""):
        conn = self._conn()
        try:
            conn.execute("INSERT INTO devices(token,name,period,grace,last_seen,status,tags,created_at,sort_order,os) "
                         "VALUES(?,?,?,?,0,'new',?,?,(SELECT COALESCE(MAX(sort_order),-1)+1 FROM devices),?)",
                         (token, name, period, grace, json.dumps(tags or [], ensure_ascii=False), time.time(), os_type or ""))
            conn.commit()
        finally:
            conn.close()

    def set_os(self, token, os_type):
        conn = self._conn()
        try:
            conn.execute("UPDATE devices SET os=? WHERE token=?", (os_type or "", token))
            conn.commit()
        finally:
            conn.close()

    def set_os_if_empty(self, token, os_type):
        """仅在设备尚未设置系统类型时写入（用于按上报请求自动识别）。"""
        conn = self._conn()
        try:
            cur = conn.execute("UPDATE devices SET os=? WHERE token=? AND (os IS NULL OR os='')", (os_type, token))
            conn.commit()
            return cur.rowcount > 0
        finally:
            conn.close()

    def reorder(self, tokens):
        """按给定顺序重排设备；未列出的设备保持相对顺序排在后面。"""
        conn = self._conn()
        try:
            known = [r["token"] for r in conn.execute("SELECT token FROM devices ORDER BY sort_order, name").fetchall()]
            known_set = set(known)
            seen, seq = set(), []
            for t in (tokens or []):
                if isinstance(t, str) and t in known_set and t not in seen:
                    seen.add(t)
                    seq.append(t)
            seq += [t for t in known if t not in seen]
            for i, t in enumerate(seq):
                conn.execute("UPDATE devices SET sort_order=? WHERE token=?", (i, t))
            conn.commit()
            return len(seq)
        finally:
            conn.close()

    def delete_device(self, token):
        conn = self._conn()
        try:
            row = conn.execute("SELECT name, is_local FROM devices WHERE token=?", (token,)).fetchone()
            if not row or row["is_local"]:
                return None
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
            conn.commit()
        finally:
            conn.close()

    def close_open_event(self, token, end_ts, kind="down"):
        """关闭所有未结束的指定类型事件，填入时长，返回最后一条的时长（秒）。"""
        conn = self._conn()
        try:
            rows = conn.execute(
                "SELECT id, ts FROM events WHERE token=? AND kind=? AND duration IS NULL "
                "ORDER BY ts ASC", (token, kind)).fetchall()
            last = None
            for row in rows:
                dur = max(0, end_ts - row["ts"])
                conn.execute("UPDATE events SET duration=? WHERE id=?", (dur, row["id"]))
                last = dur
            if rows:
                conn.commit()
            return last
        finally:
            conn.close()

    def local_boot(self, ts=None):
        """本机服务启动：闭合上次遗留的未结束事件，写一条新 up。"""
        ts = ts if ts is not None else time.time()
        conn = self._conn()
        try:
            conn.execute("UPDATE events SET duration=MAX(0,?-ts) WHERE token='local' AND duration IS NULL", (ts,))
            conn.execute("INSERT INTO events(token,kind,ts,duration) VALUES('local','up',?,NULL)", (ts,))
            conn.commit()
        finally:
            conn.close()

    def local_stop(self, ts=None):
        """本机服务关闭：闭合未结束的 up，写一条 down。"""
        ts = ts if ts is not None else time.time()
        conn = self._conn()
        try:
            conn.execute("UPDATE events SET duration=MAX(0,?-ts) WHERE token='local' AND duration IS NULL", (ts,))
            conn.execute("INSERT INTO events(token,kind,ts,duration) VALUES('local','down',?,NULL)", (ts,))
            conn.commit()
        finally:
            conn.close()

    def recover(self, token, ts=None):
        """恢复：关闭所有未结束的 down 事件，写一条 up，返回离线时长。原子事务。"""
        ts = ts if ts is not None else time.time()
        conn = self._conn()
        try:
            rows = conn.execute(
                "SELECT id, ts FROM events WHERE token=? AND kind='down' AND duration IS NULL "
                "ORDER BY ts ASC", (token,)).fetchall()
            dur = None
            for row in rows:
                d = max(0, ts - row["ts"])
                conn.execute("UPDATE events SET duration=? WHERE id=?", (d, row["id"]))
                dur = d
            conn.execute("INSERT INTO events(token, kind, ts, duration) VALUES(?, 'up', ?, NULL)",
                         (token, ts))
            conn.commit()
            return dur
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
        """按使用频率（在 devices.tags 里出现次数）降序排列，同频按名称。"""
        conn = self._conn()
        try:
            rows = conn.execute("SELECT name FROM tag_library").fetchall()
            lib = [r["name"] for r in rows]
            usage = {}
            for r in conn.execute("SELECT tags FROM devices"):
                try:
                    for t in json.loads(r["tags"] or "[]"):
                        usage[t] = usage.get(t, 0) + 1
                except Exception:
                    pass
            lib.sort(key=lambda t: (-usage.get(t, 0), t))
            return lib
        finally:
            conn.close()

    def add_tag(self, name):
        conn = self._conn()
        try:
            conn.execute("INSERT OR IGNORE INTO tag_library(name) VALUES(?)", (name,))
            conn.commit()
        finally:
            conn.close()

    def _baseline_kind(self, status, is_local):
        if int(is_local or 0) == 1:
            return "up"
        if status == "up":
            return "up"
        if status == "down":
            return "down"
        return None

    def set_baseline(self, token, ts=None, kind="up"):
        conn = self._conn()
        try:
            conn.execute(
                "INSERT INTO state_baseline(token,ts,kind) VALUES(?,?,?) "
                "ON CONFLICT(token) DO UPDATE SET ts=excluded.ts, kind=excluded.kind",
                (token, ts if ts is not None else time.time(), kind))
            conn.commit()
        finally:
            conn.close()

    def baseline(self, token):
        conn = self._conn()
        try:
            r = conn.execute("SELECT ts, kind FROM state_baseline WHERE token=?", (token,)).fetchone()
            return dict(r) if r else None
        finally:
            conn.close()

    def seed_baselines(self, ts=None):
        """为既没有事件也没有基线的设备建立基线：从此刻起记录状态。"""
        conn = self._conn()
        try:
            now = ts if ts is not None else time.time()
            rows = conn.execute("SELECT token, status, is_local, last_seen FROM devices").fetchall()
            n = 0
            for r in rows:
                if int(r["is_local"] or 0) != 1 and not r["last_seen"]:
                    continue
                if conn.execute("SELECT 1 FROM events WHERE token=? LIMIT 1", (r["token"],)).fetchone():
                    continue
                if conn.execute("SELECT 1 FROM state_baseline WHERE token=?", (r["token"],)).fetchone():
                    continue
                kind = self._baseline_kind(r["status"], r["is_local"])
                if not kind:
                    continue
                conn.execute("INSERT INTO state_baseline(token,ts,kind) VALUES(?,?,?)", (r["token"], now, kind))
                n += 1
            conn.commit()
            return n
        finally:
            conn.close()

    def clear_events(self):
        """清空事件，并记录每台设备此刻的状态作为基线，用于填补之后的时间线空白。"""
        conn = self._conn()
        try:
            now = time.time()
            rows = conn.execute("SELECT token, status, is_local FROM devices").fetchall()
            conn.execute("DELETE FROM events")
            for r in rows:
                kind = self._baseline_kind(r["status"], r["is_local"])
                if not kind:
                    continue
                conn.execute(
                    "INSERT INTO state_baseline(token,ts,kind) VALUES(?,?,?) "
                    "ON CONFLICT(token) DO UPDATE SET ts=excluded.ts, kind=excluded.kind",
                    (r["token"], now, kind))
            conn.commit()
        finally:
            conn.close()

    def events_history(self, token):
        conn = self._conn()
        try:
            rows = conn.execute(
                "SELECT kind, ts, duration FROM events WHERE token=? ORDER BY ts ASC", (token,)).fetchall()
            return [dict(r) for r in rows]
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
