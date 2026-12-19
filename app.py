#!/usr/bin/env python3
"""PulseDeck 主入口：解析参数、装配服务并启动。"""
import argparse, json, os, signal, sys, threading
from http.server import ThreadingHTTPServer

from config import ROOT, default_log_path, log
from storage import Store
from watchdog import Watchdog
from web import Handler


PLACEHOLDER = ("CHANGE_ME", "CHANGE_ME_", "your_key", "example.com")


def load_config(path):
    """读取配置。不存在时从 config.example.json 生成一份，并校验必需项。"""
    if not os.path.exists(path):
        example = os.path.join(os.path.dirname(os.path.abspath(path)), "config.example.json")
        if not os.path.exists(example):
            example = os.path.join(ROOT, "config.example.json")
        if os.path.exists(example):
            with open(example, encoding="utf-8") as f:
                sample = f.read()
            with open(path, "w", encoding="utf-8") as f:
                f.write(sample)
            print("未找到配置文件，已从 config.example.json 复制到：%s" % path, flush=True)
            print("请先编辑该文件，填写 admin_token（必须为随机长串）和 bark_url。", flush=True)
        else:
            raise SystemExit(
                "错误：未找到配置文件 %s，且没有 config.example.json 可供复制。\n"
                "请手动创建 config.json，至少包含 host/port/admin_token/bark_url。" % path)

    try:
        with open(path, encoding="utf-8") as f:
            cfg = json.load(f)
    except json.JSONDecodeError as e:
        raise SystemExit("错误：配置文件 %s 不是合法 JSON：%s" % (path, e))

    token = str(cfg.get("admin_token", "")).strip()
    bark = str(cfg.get("bark_url", "")).strip()
    problems = []
    if not token or any(m in token for m in PLACEHOLDER):
        problems.append("admin_token 仍是占位值，请改成随机长串（建议 32 位以上，如 `openssl rand -hex 24` 生成）")
    if not bark or any(m in bark for m in PLACEHOLDER):
        problems.append("bark_url 仍是占位值，请填写你实际的 Bark 推送地址")

    if not problems:
        return cfg

    print("\n配置校验未通过，无法继续启动：", flush=True)
    for p in problems:
        print("  - %s" % p, flush=True)
    print("请编辑 %s 后重新运行。" % path, flush=True)
    if sys.stdin.isatty():
        ans = input("输入 Y 仍以当前配置启动（通知可能无效），其他任意键退出：").strip().lower()
        if ans != "y":
            raise SystemExit(1)
        return cfg
    raise SystemExit(1)


def main():
    ap = argparse.ArgumentParser(description="PulseDeck 设备在线脉搏台")
    ap.add_argument("--config", default=os.path.join(ROOT, "config.json"))
    ap.add_argument("--host")
    ap.add_argument("--port", type=int)
    args = ap.parse_args()

    cfg = load_config(args.config)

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