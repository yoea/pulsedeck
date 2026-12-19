#!/usr/bin/env python3
"""PulseDeck 看门狗线程。"""
import threading, time
from config import log
from notify import send_bark


class Watchdog(threading.Thread):
    def __init__(self, cfg, store):
        super().__init__(daemon=True)
        self.cfg = cfg
        self.store = store
        self.stop_event = threading.Event()
        self.lock = threading.Lock()

    def check_once(self):
        """执行一次超时检查，返回状态变化数量。加锁避免与定时检查并发。"""
        changed = 0
        with self.lock:
            try:
                now = time.time()
                for d in self.store.all():
                    if int(d.get("is_local", 0)) == 1:
                        continue
                    if d["last_seen"] == 0:
                        continue
                    threshold = d["period"] + d["grace"]
                    elapsed = now - d["last_seen"]
                    notify_on = int(d.get("notify", 1)) == 1
                    if elapsed > threshold and d["status"] != "down":
                        self.store.set_status(d["token"], "down")
                        self.store.close_open_event(d["token"], now, kind="up")
                        self.store.add_event(d["token"], "down", ts=now)
                        changed += 1
                        log("DOWN  %s  (last seen %ds ago)" % (d["name"], int(elapsed)), self.cfg.get("log_file"), "error")
                        if notify_on:
                            send_bark(self.cfg, "🔴 %s 已关机" % d["name"],
                                      "已超过 %d 秒未收到心跳 —— 发自 PulseDeck" % int(threshold),
                                      level=self.cfg.get("bark_level", "timeSensitive"),
                                      sound=self.cfg.get("bark_sound", "alarm"),
                                      group=self.cfg.get("bark_group", "pulsesdeck"),
                                      icon=self.cfg.get("bark_icon_offline", ""),
                                      url=self.cfg.get("bark_click_url", ""),
                                      volume=self.cfg.get("bark_volume"),
                                      call=self.cfg.get("bark_call", ""))
                    elif elapsed <= threshold and d["status"] == "down":
                        self.store.set_status(d["token"], "up")
                        self.store.recover(d["token"], now)
                        changed += 1
                        log("UP    %s" % d["name"], self.cfg.get("log_file"), "ok")
                        if notify_on:
                            send_bark(self.cfg, "🟢 %s 已恢复" % d["name"],
                                      "心跳已恢复 —— 发自 PulseDeck",
                                      level="active", sound="birdsong",
                                      group=self.cfg.get("bark_group", "pulsesdeck"),
                                      icon=self.cfg.get("bark_icon_online", ""),
                                      url=self.cfg.get("bark_click_url", ""))
            except Exception as e:
                log("WATCHDOG 异常: %s" % e, self.cfg.get("log_file"), "warn")
        return changed

    def run(self):
        while not self.stop_event.is_set():
            self.check_once()
            self.stop_event.wait(self.cfg.get("check_interval", 30))

    def stop(self):
        self.stop_event.set()


