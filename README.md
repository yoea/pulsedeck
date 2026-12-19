# PulseDeck

设备在线脉搏台。轻量心跳监控服务，检测设备存活状态，超时自动推送告警。

设备按周期向服务端上报，服务端超过 `period + grace` 未收到上报即判定离线。关机、断网、进程停止都能被检测到——设备无法主动说话，就是确定的失联信号。

![PulseDeck 仪表盘](docs/dashboard.png)

## 特性

- **单文件部署**：Python 3 标准库，零第三方依赖，SQLite 存储
- **单端口**：Web 面板、管理 API、上报接口全部复用 14600
- **反向监控**：设备主动出站上报，NAT 后无需开端口、无需装 agent
- **Bark 告警**：离线/恢复推送，支持级别、提示音、分组、图标、点击跳转自定义
- **设备通知开关**：可按设备关闭推送，也可一键全部开关
- **防刷节流**：高频重复上报被忽略，不影响正常周期上报
- **单屏仪表盘**：卡片式设备状态、最近动态、历史日历视图
- **移动端适配**：响应式布局、触摸目标、iOS 输入框适配
- **主题切换**：跟随系统 / 浅色 / 深色
- **无障碍语义化**：`role` / `aria-*` 完整，便于读屏器与 Agent 浏览器操控

## 快速开始

```bash
# 首次运行：自动从 config.example.json 生成 config.json，并提示填写
python3 app.py

# 编辑 config.json，至少填写 admin_token 和 bark_url
# 再运行一次
python3 app.py
```

打开 `http://127.0.0.1:14600/`，输入 `admin_token` 进入面板。令牌保存在浏览器 localStorage，后续请求通过 `X-AUTH-TOKEN` 请求头传递，不出现在 URL 中。

生成随机令牌：

```bash
openssl rand -hex 24
```

## 配置

`config.json` 只保存服务级配置，设备数据全部在 SQLite：

| 字段 | 说明 |
|---|---|
| `host` | 监听地址，默认 `0.0.0.0` |
| `port` | 监听端口，默认 `14600` |
| `check_interval` | 看门狗扫描周期（秒），默认 30 |
| `admin_token` | 面板与 API 的访问令牌，必须修改 |
| `bark_url` | Bark 推送地址，必须填写 |
| `db_file` | SQLite 数据库路径，默认 `heartbeat.db` |
| `base_url` | 生成上报 URL 的前缀，留空用当前访问地址 |
| `repo_url` | 源代码仓库地址，用于关于页按钮，可空 |

Bark 可选参数（`bark_level` / `bark_sound` / `bark_group` / `bark_icon_offline` / `bark_icon_online` / `bark_click_url`）可在设置页修改，会写入配置文件。

日志文件按系统自动选择，不写入配置：

- Windows：`%APPDATA%\PulseDeck\pulsedeck.log`
- Linux：优先 `/var/log/pulsedeck/pulsedeck.log`，不可写则退回脚本目录 `logs/`

单文件超过 1 MB 自动轮转，保留 3 份。

## 上报协议

在面板「新增设备」创建设备后，得到专属上报 URL：

```
http://<host>:<port>/ping/<设备名>/<16位ID>
```

设备端定时 GET 这个 URL 即可。成功返回：

```json
{"success": true, "version": "2.2.0", "time": "2026-12-19T22:47:00"}
```

失败返回 HTTP 404：

```json
{"success": false, "error": "unknown device", "version": "2.2.0", "time": "..."}
```

设备名和 ID 必须同时匹配。同一设备在 `max(3s, period/4)` 内的重复上报会被忽略，不计入失联记录。

## 客户端配置示例

Linux（cron，每 5 分钟）：

```cron
*/5 * * * * curl -fsS --max-time 10 'http://<host>:14600/ping/MyDevice/abcd1234' >/dev/null 2>&1
```

Windows（任务计划程序，每 5 分钟）：

```powershell
Invoke-RestMethod -Uri "http://<host>:14600/ping/MyDevice/abcd1234" | Out-Null
```

##  systemd 部署

```ini
[Unit]
Description=PulseDeck
After=network-online.target

[Service]
Type=simple
WorkingDirectory=/opt/pulsedeck
ExecStart=/usr/bin/python3 /opt/pulsedeck/app.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now pulsedeck
curl http://127.0.0.1:14600/health
```

公网暴露时，在安全组只放行可信 IP；用域名 + HTTPS 时在反向代理里配置 TLS 和 `X-Forwarded-*`。

### 更新服务端

进入项目目录拉代码并重启服务：

```bash
cd /opt/pulsedeck
git pull --ff-only
sudo systemctl restart pulsedeck
```

想简化成一条命令，可以在 `~/.local/bin/` 下建个脚本并加入 PATH：

```bash
cat > ~/.local/bin/pulsedeck-update <<'EOF'
#!/bin/bash
set -e
cd /opt/pulsedeck
git pull --ff-only
sudo systemctl restart pulsedeck
systemctl status pulsedeck --no-pager --lines=6
EOF
chmod +x ~/.local/bin/pulsedeck-update
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
```

之后执行 `pulsedeck-update` 即可。若用用户级服务（`systemctl --user`），把脚本里的 `sudo systemctl` 换成 `systemctl --user`，并开启 linger 以保证退出登录后服务仍运行：

```bash
sudo loginctl enable-linger $USER
```

## 项目结构

```
app.py          主入口：参数解析、配置校验、装配与启动
config.py       常量、路径、日志
storage.py      SQLite 存储层
notify.py       Bark 推送
watchdog.py     看门狗线程
web.py          HTTP 路由与 API
templates.py    登录页与仪表盘 HTML
```

详细的架构说明、设计决策与设备清单见 `PROJECT.md`。

## API

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/` | 面板（无 token 显示登录页） |
| GET | `/health` | 健康检查 |
| GET | `/ping/<名称>/<ID>` | 设备上报告警 |
| GET | `/api/dashboard` | 设备状态汇总 |
| GET | `/api/config` | 服务配置 |
| GET | `/api/events?token2=<设备ID>` | 设备全部历史动态 |
| GET | `/api/strays` | 失联上报记录 |
| POST | `/api/register` | 新增设备 |
| POST | `/api/settings` | 修改周期与标签 |
| POST | `/api/rename` | 修改设备名 |
| POST | `/api/reset-token` | 重设上报 ID |
| POST | `/api/delete` | 删除设备 |
| POST | `/api/notify` | 设备通知开关 |
| POST | `/api/config` | 修改服务配置 |
| POST | `/api/test-notify` | 发送测试推送 |
| POST | `/api/clear-events` / `/api/clear-strays` | 清空历史 |

除 `/`、`/health`、`/ping/*` 外，所有接口都需要 `X-AUTH-TOKEN` 请求头携带 `admin_token`。令牌不通过 URL query 传递，避免进入浏览器历史、Referer 和代理日志。
