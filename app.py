#!/usr/bin/env python3
"""PulseDeck 主入口：解析参数、装配服务并启动。"""
import argparse, ipaddress, json, os, signal, socket, sys, threading, urllib.request
from http.server import ThreadingHTTPServer

from config import C, ROOT, VERSION, default_log_path, log
from storage import Store
from watchdog import Watchdog
from web import Handler
from templates import DEFAULT_TAG_GROUPS


PLACEHOLDER = ("CHANGE_ME", "CHANGE_ME_", "your_key", "example.com")


def detect_public_ipv4():
    """启动时向公开服务查询本机公网 IPv4，失败返回空字符串。"""
    for url in ("https://api.ipify.org", "https://ipv4.icanhazip.com", "https://ifconfig.me/ip"):
        try:
            with urllib.request.urlopen(url, timeout=2) as resp:
                raw = resp.read(64).decode("utf-8", "ignore").strip()
            ip = ipaddress.ip_address(raw)
            if ip.version == 4:
                return str(ip)
        except Exception:
            continue
    return ""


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
            print("%s!%s 未找到配置文件，已从 config.example.json 复制到：%s" % (C.YELLOW, C.RESET, path), flush=True)
            print("%s  请编辑该文件，填写 admin_token（随机长串）和 bark_url。%s" % (C.DIM, C.RESET), flush=True)
        else:
            print("%s✗%s 未找到配置文件 %s，也没有 config.example.json 可复制。\n"
                  "%s  请手动创建 config.json（至少 host/port/admin_token/bark_url）。%s"
                  % (C.RED, C.RESET, path, C.DIM, C.RESET), file=sys.stderr)
            raise SystemExit(1)

    try:
        with open(path, encoding="utf-8") as f:
            cfg = json.load(f)
    except json.JSONDecodeError as e:
        print("%s✗%s 配置文件 %s 不是合法 JSON：%s" % (C.RED, C.RESET, path, e), file=sys.stderr)
        raise SystemExit(1)

    token = str(cfg.get("admin_token", "")).strip()
    bark = str(cfg.get("bark_url", "")).strip()
    problems = []
    if not token or any(m in token for m in PLACEHOLDER):
        problems.append("admin_token 仍是占位值，请改成随机长串（建议 32 位以上，如 `openssl rand -hex 24` 生成）")
    if not bark or any(m in bark for m in PLACEHOLDER):
        problems.append("bark_url 仍是占位值，请填写你实际的 Bark 推送地址")

    if not problems:
        return cfg

    print("%s✗%s 配置校验未通过：%s" % (C.RED, C.RESET, path), file=sys.stderr)
    for p in problems:
        print("  %s- %s%s" % (C.YELLOW, p, C.RESET), file=sys.stderr)
    print("%s  编辑 %s 后重新运行。%s" % (C.DIM, path, C.RESET), file=sys.stderr)
    if sys.stdin.isatty():
        ans = input("%s  输入 Y 仍以当前配置启动（通知可能无效），其他键退出：%s" % (C.DIM, C.RESET)).strip().lower()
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
    fresh = not os.path.exists(db_file)
    store = Store(db_file)
    if fresh or store.is_fresh_db():
        print("%s!%s 数据库是空的（新建或被删除），设备记录全部丢失。" % (C.YELLOW, C.RESET), flush=True)
        print("%s  之前添加过的设备需要重新在「设置 → 数据 → 新增设备」里添加。%s" % (C.DIM, C.RESET), flush=True)
    local = store.ensure_local(socket.gethostname())
    store.local_boot()
    store.seed_baselines()
    for _group in DEFAULT_TAG_GROUPS:
        for _tag in _group:
            store.add_tag(_tag)
    store.remove_library_tags(["有线", "无线"])

    def _refresh_local_ip():
        pub = detect_public_ipv4()
        if pub:
            store.set_last_ip(local["token"], pub)
    threading.Thread(target=_refresh_local_ip, daemon=True).start()
    Handler.cfg = cfg
    Handler.store = store

    watchdog = Watchdog(cfg, store)
    Handler.watchdog = watchdog
    watchdog.start()
    server = ThreadingHTTPServer((host, port), Handler)
    log("PulseDeck v%s 启动  http://%s:%d  设备 %d 台（服务端 %s）" % (VERSION, host, port, len(store.all()), local["name"]), log_file, "ok")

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
        store.local_stop()
        log("服务已停止", log_file)


if __name__ == "__main__":
    main()