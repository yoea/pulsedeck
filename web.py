#!/usr/bin/env python3
"""PulseDeck HTTP 路由与接口。"""
import hmac, ipaddress, json, os, re, secrets, time, urllib.parse
from datetime import datetime
from http.server import BaseHTTPRequestHandler

from config import ROOT, VERSION, log, valid_name, valid_tag
from notify import send_bark
from templates import PAGE


DEFAULT_PERIOD = 60
DEFAULT_GRACE = 90


class Handler(BaseHTTPRequestHandler):
    cfg = None
    store = None
    watchdog = None

    def _respond(self, code, text, ctype="text/plain; charset=utf-8"):
        data = text.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://unpkg.com https://esm.sh; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self' https:; object-src 'none'; base-uri 'self'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(data)

    def _json(self, code, obj):
        self._respond(code, json.dumps(obj, ensure_ascii=False), "application/json; charset=utf-8")

    def _auth(self, token):
        expected = self.cfg.get("admin_token", "")
        return bool(expected) and hmac.compare_digest(str(token), str(expected))

    def _private_url(self, url):
        host = urllib.parse.urlsplit(url).hostname or ""
        if host.lower() in ("localhost", "::1"):
            return True
        try:
            ip = ipaddress.ip_address(host)
            return ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast
        except ValueError:
            return False

    def _htoken(self):
        return self.headers.get("X-AUTH-TOKEN", "")

    def _client_ip(self):
        def ipv4_only(raw):
            try:
                ip = ipaddress.ip_address(raw.strip())
                return str(ip) if ip.version == 4 else ""
            except ValueError:
                return ""
        xr = self.headers.get("X-Real-IP", "")
        for part in xr.split(","):
            v = ipv4_only(part)
            if v:
                return v
        xff = self.headers.get("X-Forwarded-For", "")
        for part in xff.split(","):
            v = ipv4_only(part)
            if v:
                return v
        return ipv4_only(self.client_address[0]) if self.client_address else ""

    @staticmethod
    def _mask(tok):
        s = str(tok or "")
        return (s[:4] + "****" + s[-2:]) if len(s) > 8 else "****"

    def do_GET(self):
        parts = urllib.parse.urlsplit(self.path)
        path = parts.path
        if path == "/":
            self._respond(200, PAGE, "text/html; charset=utf-8")
        elif path == "/icon.svg":
            with open(os.path.join(ROOT, "pulsedeck-icon.svg"), encoding="utf-8") as f:
                self._respond(200, f.read(), "image/svg+xml; charset=utf-8")
        elif path == "/manifest.webmanifest":
            with open(os.path.join(ROOT, "manifest.webmanifest"), encoding="utf-8") as f:
                self._respond(200, f.read(), "application/manifest+json; charset=utf-8")
        elif path == "/sw.js":
            # 缓存名由 VERSION 注入：发版后自动产生新缓存，旧缓存在 activate 阶段被清掉，无需手工改版本号
            with open(os.path.join(ROOT, "sw.js"), encoding="utf-8") as f:
                js = f.read().replace("__CACHE_VERSION__", VERSION)
            self._respond(200, js, "application/javascript; charset=utf-8")
        elif path in ("/icon-offline.png", "/icon-online.png", "/icon-192.png", "/icon-512.png"):
            with open(os.path.join(ROOT, path.lstrip("/")), "rb") as f:
                data = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "image/png")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "public, max-age=86400")
            self.end_headers()
            self.wfile.write(data)
        elif path.startswith("/ping/"):
            # 只接受心跳客户端（curl / WindowsPowerShell），拒绝浏览器、搜索引擎与爬虫误触
            ua = self.headers.get("User-Agent", "")
            accept = self.headers.get("Accept", "")
            ok_client = ua.startswith("curl/") or ("WindowsPowerShell/" in ua)
            if (not ok_client) or self.headers.get("Referer") or "text/html" in accept.lower():
                self._json(403, {"success": False, "error": "invalid ping client"})
                return
            rest = [urllib.parse.unquote(x) for x in path[len("/ping/"):].strip("/").split("/")]
            # 新格式：/ping/<16位ID>       —— 只按 ID 上报，改名不影响客户端
            # 旧格式：/ping/<任意名>/<ID>  —— 保留兼容，名称仅忽略，只认 ID
            token = rest[-1] if rest else ""
            dev_name = None
            ok = False
            throttled = False
            if token:
                row = self.store.device_by_token(token)
                if row:
                    # 节流：最小接受间隔为 period 的 1/4（至少 3 秒），
                    # 正常按 period 上报不会被拦，高频刷才会被忽略
                    floor = max(3, row["period"] // 4)
                    ip = self._client_ip()
                    # 服务端设备由本机 cron 走 127.0.0.1 上报，回环/私网来源不覆盖启动查到的公网 IP
                    if int(row.get("is_local", 0)) == 1 and ip:
                        try:
                            if ipaddress.ip_address(ip).is_private or ipaddress.ip_address(ip).is_loopback:
                                ip = ""
                        except ValueError:
                            pass
                    ok, throttled = self.store.ping(token, dev_name, min_interval=floor, ip=ip)
            if ok:
                row = self.store.device_by_token(token)
                if row and row["status"] != "up":
                    was_down = (row["status"] == "down")
                    # 是否首次上线：以 events 表里有没有这台设备的上线/离线记录为准，
                    # 不能只看 status —— 清空事件后 status 可能已不是 new，但记录确实为空。
                    first_time = not self.store.has_events(token)
                    # 首次上报（new→up）或从 down 恢复：统一走 recover，
                    # 关闭所有未结束的 down 并写一条 up，保证事件成对出现
                    self.store.set_status(token, "up")
                    off_dur = self.store.recover(token, time.time())
                    if int(row.get("notify", 1)) == 1:
                        if first_time:
                            send_bark(self.cfg, "🆕 %s 首次上线" % row["name"],
                                      "已收到第一条心跳 —— 发自 PulseDeck",
                                      level="active", sound="birdsong",
                                      group=self.cfg.get("bark_group", "pulsesdeck"),
                                      icon=self.cfg.get("bark_icon_online", ""),
                                      url=self.cfg.get("bark_click_url", ""),
                                      volume=self.cfg.get("bark_volume"),
                                      call=self.cfg.get("bark_call", ""))
                        elif was_down:
                            send_bark(self.cfg, "🟢 %s 已恢复" % row["name"],
                                      "心跳已恢复 —— 发自 PulseDeck",
                                      level="active", sound="birdsong",
                                      group=self.cfg.get("bark_group", "pulsesdeck"),
                                      icon=self.cfg.get("bark_icon_online", ""),
                                      url=self.cfg.get("bark_click_url", ""),
                                      volume=self.cfg.get("bark_volume"),
                                      call=self.cfg.get("bark_call", ""))
                self._json(200, {
                    "success": True,
                    "version": VERSION,
                    "time": datetime.now().isoformat(timespec="seconds"),
                })
            else:
                self._json(404, {
                    "success": False,
                    "error": "unknown device",
                    "version": VERSION,
                    "time": datetime.now().isoformat(timespec="seconds"),
                })
        elif path == "/api/dashboard":
            if not self._auth(self._htoken()):
                self._json(401, {"error": "unauthorized"})
                return
            devices = []
            for d in self.store.all():
                is_local = int(d.get("is_local", 0)) == 1
                devices.append({
                    "token": d["token"], "name": d["name"],
                    "status": "up" if is_local else d["status"],
                    "period": d["period"], "grace": d["grace"],
                    "tags": json.loads(d.get("tags") or "[]"),
                    "description": d.get("description", ""),
                    "notify": int(d.get("notify", 1)),
                    "created_at": d.get("created_at", 0),
                    "added_seq": int(d.get("added_seq") or 0),
                    "is_local": is_local,
                    "hidden": int(d.get("hidden", 0)),
                    "sort_order": int(d.get("sort_order") or 0),
                    "age_seconds": 0 if is_local else (int(time.time() - d["last_seen"]) if d["last_seen"] else None),
                    "last_ip": d.get("last_ip", ""),
                    "baseline": self.store.baseline(d["token"]),
                    "events": [{"kind": e["kind"], "ts": e["ts"], "duration": e["duration"]}
                               for e in sorted(self.store.events(d["token"], limit=100), key=lambda x: x["ts"])],
                })
            self._json(200, {"devices": devices})
        elif path == "/api/events":
            if not self._auth(self._htoken()):
                self._json(401, {"error": "unauthorized"})
                return
            q = urllib.parse.parse_qs(parts.query)
            tok = q.get("token2", [""])[0]
            if not tok:
                self._json(400, {"error": "missing token2"})
                return
            self._json(200, self.store.events_history(tok))
        elif path == "/api/config":
            if not self._auth(self._htoken()):
                self._json(401, {"error": "unauthorized"})
                return
            self._json(200, {
                "version": VERSION,
                "check_interval": self.cfg.get("check_interval", 10),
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
                "bark_volume": self.cfg.get("bark_volume", 5),
                "bark_call": self.cfg.get("bark_call", ""),
                "tag_library": self.store.all_tags(),
                "sort_mode": self.cfg.get("sort_mode") if self.cfg.get("sort_mode") in ("added", "status", "name", "custom") else "added",
                "sort_dir": {
                    "added": self.cfg.get("sort_dir", {}).get("added", "desc") if isinstance(self.cfg.get("sort_dir"), dict) else "desc",
                    "status": self.cfg.get("sort_dir", {}).get("status", "online") if isinstance(self.cfg.get("sort_dir"), dict) else "online",
                    "name": self.cfg.get("sort_dir", {}).get("name", "asc") if isinstance(self.cfg.get("sort_dir"), dict) else "asc",
                },
                "card_fold": self.cfg.get("card_fold", "expanded"),
                "show_ip": self.cfg.get("show_ip", True) is not False,
            })
        elif path == "/robots.txt":
            self._respond(200, "User-agent: *\nDisallow: /ping/\n", "text/plain; charset=utf-8")
        elif path == "/health":
            self._respond(200, "ok")
        else:
            self._respond(404, "not found")

    def _body(self):
        length = int(self.headers.get("Content-Length", 0))
        if length <= 0 or length > 1024 * 1024:
            raise ValueError("请求体过大或为空")
        return json.loads(self.rfile.read(length).decode("utf-8"))

    def do_POST(self):
        path = urllib.parse.urlsplit(self.path).path
        if not self._auth(self._htoken()):
            self._json(403, {"ok": False, "error": "令牌错误"})
            return
        try:
            body = self._body()
        except Exception as e:
            self._json(400, {"ok": False, "error": str(e)})
            return
        if path == "/api/register":
            name = body.get("name", "").strip()
            # 不传就用默认值：心跳 60 秒、宽限 90 秒
            period = int(body.get("period") or DEFAULT_PERIOD)
            grace = int(body.get("grace") if body.get("grace") is not None else DEFAULT_GRACE)
            if not valid_name(name):
                self._json(400, {"ok": False, "error": "设备名 1-24 位，支持中文、字母、数字、空格、点、括号、下划线、连字符，不支持 < > \" ' / \\ 等符号"})
                return
            if self.store.name_exists(name):
                self._json(400, {"ok": False, "error": "设备名已存在，请换一个"})
                return
            if period < 10 or grace < 0:
                self._json(400, {"ok": False, "error": "period 至少 10，grace 不能为负"})
                return
            token = secrets.token_hex(8)
            while self.store.has_device(token):
                token = secrets.token_hex(8)
            tags = body.get("tags", [])
            tags = [str(t).strip() for t in tags if str(t).strip()]
            if not all(valid_tag(t) for t in tags):
                self._json(400, {"ok": False, "error": "标签只能包含中文、字母、数字、下划线、连字符，长度 1-20"})
                return
            tags = tags[:10]
            for t in tags:
                self.store.add_tag(t)
            self.store.add_device(token, name, period, grace, tags)
            log("REGISTER %s (%s)" % (name, self._mask(token)), self.cfg.get("log_file"), "ok")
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
                tags = [str(t).strip() for t in body["tags"] if str(t).strip()]
                if not all(valid_tag(t) for t in tags):
                    self._json(400, {"ok": False, "error": "标签只能包含中文、字母、数字、下划线、连字符，长度 1-20"})
                    return
                tags = tags[:10]
                for t in tags:
                    self.store.add_tag(t)
                self.store.set_tags(token, tags)
            log("SETTINGS %s period=%ds grace=%ds" % (self._mask(token), period, grace), self.cfg.get("log_file"))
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
                self._json(400, {"ok": False, "error": "设备名 1-24 位，支持中文、字母、数字、空格、点、括号、下划线、连字符，不支持 < > \" ' / \\ 等符号"})
                return
            if self.store.token_in_use_by_name(token, name):
                self._json(400, {"ok": False, "error": "设备名已存在"})
                return
            if not self.store.rename_device(token, name):
                self._json(404, {"ok": False, "error": "设备不存在"})
                return
            log("RENAME %s -> %s" % (self._mask(token), name), self.cfg.get("log_file"), "ok")
            self._json(200, {"ok": True})
        elif path == "/api/reset-token":
            old = body.get("token", "")
            new = secrets.token_hex(8)
            while self.store.has_device(new):
                new = secrets.token_hex(8)
            if not self.store.reset_token(old, new):
                self._json(404, {"ok": False, "error": "设备不存在"})
                return
            log("RESET  %s -> %s" % (self._mask(old), self._mask(new)), self.cfg.get("log_file"), "warn")
            self._json(200, {"ok": True, "token": new})
        elif path == "/api/delete":
            token = body.get("token", "")
            name = self.store.delete_device(token)
            if not name:
                self._json(404, {"ok": False, "error": "设备不存在"})
                return
            log("DELETE %s (%s)" % (name, self._mask(token)), self.cfg.get("log_file"), "ok")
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
                if bu and self._private_url(bu):
                    self._json(400, {"ok": False, "error": "bark_url 不能指向内网或本机地址"})
                    return
                self.cfg["bark_url"] = bu
            for bk in ("bark_level", "bark_sound", "bark_group", "bark_icon_offline", "bark_icon_online", "bark_click_url", "bark_call"):
                if bk in body:
                    self.cfg[bk] = body[bk].strip() if isinstance(body[bk], str) else body[bk]
            if "bark_volume" in body:
                v = int(body["bark_volume"])
                if v < 0 or v > 10:
                    self._json(400, {"ok": False, "error": "音量范围 0-10"})
                    return
                self.cfg["bark_volume"] = v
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
            if "sort_mode" in body:
                sm = body["sort_mode"]
                if sm not in ("added", "status", "name", "custom"):
                    self._json(400, {"ok": False, "error": "排序方式无效"})
                    return
                self.cfg["sort_mode"] = sm
            if "sort_dir" in body:
                sd = body["sort_dir"]
                allowed = {"added": ("asc", "desc"), "status": ("online", "offline"), "name": ("asc", "desc")}
                if not isinstance(sd, dict) or any(k not in allowed or v not in allowed[k] for k, v in sd.items()):
                    self._json(400, {"ok": False, "error": "排序方向无效"})
                    return
                cur = self.cfg.get("sort_dir") if isinstance(self.cfg.get("sort_dir"), dict) else {}
                cur.update(sd)
                self.cfg["sort_dir"] = cur
            if "card_fold" in body:
                cf = body["card_fold"]
                if cf not in ("expanded", "collapsed"):
                    self._json(400, {"ok": False, "error": "卡片默认显示方式无效"})
                    return
                self.cfg["card_fold"] = cf
            if "show_ip" in body:
                self.cfg["show_ip"] = bool(body["show_ip"])
            self._save_config()
            log("CONFIG check_interval=%ss" % self.cfg.get("check_interval"), self.cfg.get("log_file"))
            self._json(200, {"ok": True})
        elif path == "/api/reorder":
            tokens = body.get("tokens")
            if not isinstance(tokens, list) or len(tokens) > 500:
                self._json(400, {"ok": False, "error": "参数无效"})
                return
            n = self.store.reorder(tokens)
            log("REORDER %d devices" % n, self.cfg.get("log_file"))
            self._json(200, {"ok": True, "count": n})
        elif path == "/api/hide":
            token = body.get("token", "")
            dev = self.store.device_by_token(token)
            if not dev or not dev.get("is_local"):
                self._json(404, {"ok": False, "error": "仅服务端设备可隐藏"})
                return
            self.store.set_hidden(token, bool(body.get("hidden", True)))
            self._json(200, {"ok": True})
        elif path == "/api/notify":
            token = body.get("token", "")
            if "enabled" in body:
                if not self.store.device_by_token(token):
                    self._json(404, {"ok": False, "error": "设备不存在"})
                    return
                self.store.set_notify(token, bool(body["enabled"]))
                self._json(200, {"ok": True})
            else:
                self.store.set_all_notify(bool(body.get("all_enabled", False)))
                self._json(200, {"ok": True})
        elif path == "/api/test-notify":
            send_bark(self.cfg, "PulseDeck 测试", "如果你收到这条，说明通知通道正常",
                      level=self.cfg.get("bark_level", "active"),
                      sound=self.cfg.get("bark_sound", ""),
                      group=self.cfg.get("bark_group", "pulsesdeck"),
                      url=self.cfg.get("bark_click_url", ""),
                      volume=self.cfg.get("bark_volume"),
                      call=self.cfg.get("bark_call", ""))
            self._json(200, {"ok": True})
        elif path == "/api/clear-events":
            self.store.clear_events()
            log("CLEAR events", self.cfg.get("log_file"), "warn")
            self._json(200, {"ok": True})
        elif path == "/api/check":
            n = self.watchdog.check_once() if self.watchdog else 0
            log("MANUAL check, %d change(s)" % n, self.cfg.get("log_file"))
            self._json(200, {"ok": True, "changed": n})
        elif path == "/api/change-token":
            new = body.get("new_token", "").strip()
            if not re.fullmatch(r"[A-Za-z0-9]{24}", new):
                self._json(400, {"ok": False, "error": "新令牌必须为 24 位数字或大小写字母"})
                return
            self.cfg["admin_token"] = new
            self._save_config()
            log("CHANGE admin_token", self.cfg.get("log_file"), "warn")
            self._json(200, {"ok": True, "token": new})
        else:
            self._respond(404, "not found")

    def _save_config(self):
        with open(self.cfg["_config_path"], "w", encoding="utf-8") as f:
            json.dump({k: v for k, v in self.cfg.items() if not k.startswith("_") and k != "log_file"},
                      f, ensure_ascii=False, indent=2)

    def log_message(self, fmt, *args):
        pass


