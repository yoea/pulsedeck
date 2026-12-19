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

    def ping(self, token, name=None):
        conn = self._conn()
        try:
            if name is not None:
                cur = conn.execute("UPDATE devices SET last_seen=? WHERE token=? AND name=?",
                                   (time.time(), token, name))
            else:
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
        """关闭最近一条未结束的 down 事件，填入时长并返回该时长（秒）。"""
        conn = self._conn()
        try:
            row = conn.execute(
                "SELECT id, ts FROM events WHERE token=? AND kind='down' AND duration IS NULL "
                "ORDER BY ts DESC LIMIT 1", (token,)).fetchone()
            if row:
                dur = end_ts - row["ts"]
                conn.execute("UPDATE events SET duration=? WHERE id=?", (dur, row["id"]))
                conn.commit()
                return dur
            return None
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
