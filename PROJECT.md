# PulseDeck 项目说明

## 背景

原来用 frp 代理状态判断设备在线：服务读 frps 管理 API，看某条映射在不在。这套逻辑测不出「机器关机但 frpc 没装/没跑」，也无法区分「设备关机」和「网络断了」——因为读的是 frps 看到的映射，不是设备本身有没有说话。曾因此漏报两天。

PulseDeck 换成心跳模型：设备主动出站上报，服务端只看「有没有按时说话」。关机时设备不可能上报，所以「超时未收到」是确定的失联信号。

原 frp 监控服务已于 2026-12-19 停止并禁用，脚本与配置归档在 `D:\Develope\project\frp-device-online-monitor\`。

## 架构

```
设备A ─┐
设备B ─┼─ GET /ping/<id> ─→ PulseDeck (14600)
设备C ─┘                              │
                                      ├─ Watchdog 线程（每 check_interval 秒扫描）
                                      ├─ SQLite（devices / events / strays / deleted_devices / tag_library）
                                      └─ Bark 推送
```

依赖单向：`config ← storage/notify ← watchdog/web ← app`。`storage.py` 无业务依赖，可单独测试。

| 文件 | 职责 |
|---|---|
| `app.py` | 配置校验、装配、启动、信号处理 |
| `config.py` | 常量、名称校验、日志路径与轮转、彩色终端输出 |
| `storage.py` | SQLite 全部访问 |
| `notify.py` | Bark 推送封装 |
| `watchdog.py` | 超时判定与状态翻转 |
| `web.py` | HTTP 路由与 API |
| `templates.py` | 登录页与仪表盘 HTML/CSS/JS |

## 数据模型

- `devices`：token（主键）、name、period、grace、last_seen、status、tags、description、notify、created_at
- `events`：kind（up/down）、ts、duration；永久保留，前端默认显示 5 条，历史弹窗按日期查看
- `deleted_devices`：删除设备的 token 与名称，用于识别旧 URL 上报
- `strays`：未知 token 的上报记录，保留 30 天
- 事件永久保留，不按时间清理
- `tag_library`：标签库，按使用频率排序

配置只存服务级参数；设备数据全部在 SQLite。`config.json` 被 gitignore 排除（含令牌），仓库内是 `config.example.json`。

## 关键设计决策

1. **心跳而非探测**：关机检测只能靠「没按时上报」，外部探测分不清关机和断网。
2. **不自注册**：允许设备自注册会毁掉 token 认证的意义，任何人都能往面板塞数据。改为面板创建设备后生成专属 URL。
3. **16 位短 ID**：URL 格式 `/ping/<16位ID>`，只认 ID 不认名称，改名不影响客户端。旧格式 `/ping/<设备名>/<ID>` 仍兼容。
4. **防刷节流**：最小接受间隔 `max(3s, period/4)`，正常按周期上报不会被拦，高频重复请求被忽略且不写失联记录。
5. **状态机去重**：`status` 只在 watchdog 和首次上报时改，DOWN/UP 翻转才发通知，不重复轰炸。
6. **无障碍优先**：完整 `role` / `aria-*` 语义，Agent 浏览器操控可直接定位元素，无需额外 MCP 或 API 接入。
7. **移动端适配**：输入框 16px 防 iOS 聚焦缩放，`100dvh` 避免地址栏遮挡，设置与历史弹窗窄屏改纵向布局。

## 设备清单

| 设备 | 系统 | Period / Grace | 说明 |
|---|---|---|---|
| FischerECS | Ubuntu | 300 / 120 | 阿里云 ECS，PulseDeck 服务端、Gitea、Bark、frps 宿主 |
| X96max | Armbian | 300 / 120 | ARM 盒子，办公室穿透节点 + AI 网关 |
| tencent-xhit-OS | TencentOS | 300 / 120 | 腾讯云 CVM，MySQL / maxkb |
| XHEF-R2D2 | Windows | 300 / 120 | 办公室台式，主通道 yun.xhef.org:33389 |
| Ethan-Station | Windows | 300 / 120 | 昆明主力 PC |
| HP800G4DM-2 | Windows 11 | 7200 / 1800 | 昆明惠普小主机，偶尔开机，长周期避免误报 |

设备 token 不在本文档中，以数据库和面板显示为准。

## 部署拓扑

服务端部署在 FischerECS（`/home/ewing/craft/pulsedeck`），监听 `0.0.0.0:14600`。各设备通过公网地址或反向代理域名上报。本机开发时用 SSH 隧道：

```powershell
ssh -N -L 14600:127.0.0.1:14600 fischerecs
```

## 客户端上报方案

各设备只需定时 GET 自己的上报 URL，无需安装 agent。具体命令按系统生成，见心跳上报配置章节。
