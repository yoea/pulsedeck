#!/usr/bin/env python3
"""PulseDeck 主入口：解析参数、装配服务并启动。"""
import argparse, json, os, signal, threading
from http.server import ThreadingHTTPServer

from config import ROOT, default_log_path, log
from storage import Store
from watchdog import Watchdog
from web import Handler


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