# 客户端心跳上报配置

每台设备只需定时 GET 自己的上报 URL，不需要安装 agent，不需要开放任何入站端口。

## 一、确认上报地址

面板里每台设备的「编辑设备信息」弹窗会显示完整上报 URL，格式：

```
<BASE_URL>/ping/<设备名>/<8位ID>
```

`<BASE_URL>` 来自服务端设置的「基础 URL」。未设置时取浏览器当前访问地址。推荐在服务端设置成固定域名，避免每台设备用不同地址。

三种可选方式：

| 方式 | 地址 | 前提 | 适用 |
|---|---|---|---|
| 反向代理（推荐） | `https://pulse.ewing.top` | 已配 TLS 与代理 | 所有公网设备 |
| 直接端口 | `http://101.132.172.82:14600` | 安全组放行 14600 | 临时或内网环境 |
| 本机回环 | `http://127.0.0.1:14600` | 设备就是服务端本身 | FischerECS |

下文用 `<BASE>` 代表选定的地址，`<TOKEN>` 代表面板显示的 8 位 ID。

## 二、Linux / Armbian（FischerECS、X96max、tencent-xhit-OS）

### cron 方式

```bash
sudo crontab -e
```

加入一行（每 5 分钟）：

```cron
*/5 * * * * curl -fsS --max-time 10 '<BASE>/ping/<设备名>/<TOKEN>' >/dev/null 2>&1
```

FischerECS 是服务端自身，用回环地址最稳：

```cron
*/5 * * * * curl -fsS --max-time 10 'http://127.0.0.1:14600/ping/FischerECS/<TOKEN>' >/dev/null 2>&1
```

HP800G4DM-2 是 Windows，见下一节。

### systemd timer 方式（可选，比 cron 更可观测）

`/etc/systemd/system/pulsedeck-heartbeat.service`：

```ini
[Unit]
Description=PulseDeck Heartbeat

[Service]
Type=oneshot
ExecStart=/usr/bin/curl -fsS --max-time 10 '<BASE>/ping/<设备名>/<TOKEN>'
```

`/etc/systemd/system/pulsedeck-heartbeat.timer`：

```ini
[Unit]
Description=PulseDeck Heartbeat Timer

[Timer]
OnBootSec=1min
OnUnitActiveSec=5min
AccuracySec=30s

[Install]
WantedBy=timers.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now pulsedeck-heartbeat.timer
systemctl list-timers pulsedeck-heartbeat
```

## 三、Windows（Ethan-Station、XHEF-R2D2、HP800G4DM-2）

用任务计划程序以 SYSTEM 账户运行隐藏的 PowerShell 请求。不弹黑窗，也不依赖用户登录。

在目标机器上以管理员身份打开 PowerShell，替换 `$u` 和 `$interval` 后执行：

```powershell
$u='<BASE>/ping/<设备名>/<TOKEN>';
$interval=New-TimeSpan -Minutes 5;
$a=New-ScheduledTaskAction -Execute 'powershell.exe' -Argument "-NoProfile -NonInteractive -WindowStyle Hidden -Command `"Invoke-RestMethod -Uri '$u' | Out-Null`"";
$p=New-ScheduledTaskPrincipal -UserId 'SYSTEM' -LogonType ServiceAccount -RunLevel Highest;
$t=New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval $interval -RepetitionDuration (New-TimeSpan -Days 3650);
Register-ScheduledTask -TaskName 'PulseDeck-Heartbeat' -Action $a -Trigger $t -Principal $p -Force;
Start-ScheduledTask -TaskName 'PulseDeck-Heartbeat';
Start-Sleep -Seconds 2;
Get-ScheduledTaskInfo -TaskName 'PulseDeck-Heartbeat' | Select-Object LastRunTime,LastTaskResult,NextRunTime
```

注册后立即触发一次，不用等到 1 分钟后。`LastTaskResult` 为 0 表示这次心跳发送成功。

| 设备 | 上报 URL | 间隔 |
| --- | --- | --- |
| Ethan-Station | `<BASE>/ping/Ethan-Station/7f3a9c2e` | 5 分钟 |
| XHEF-R2D2 | `<BASE>/ping/XHEF-R2D2/2c8e4b7a` | 5 分钟 |
| HP800G4DM-2 | `<BASE>/ping/HP800G4DM-2/9d1f6a3c` | 2 小时（period 7200 秒） |

### 验证

```powershell
Invoke-RestMethod -Uri '<BASE>/ping/<设备名>/<TOKEN>'
```

预期返回：

```json
{"success": true, "version": "1.6.3", "time": "..."}
```

查看已创建的任务：

```powershell
Get-ScheduledTask -TaskName 'PulseDeck-Heartbeat' | Get-ScheduledTaskInfo
```

## 四、Period 与 Grace 的取值

| 设备 | Period | Grace | 上报间隔 | 理由 |
|---|---|---|---|---|
| Ethan-Station | 300 | 180 | 5 分钟 | 台式机可能休眠，8 分钟阈值容忍唤醒延迟 |
| XHEF-R2D2 | 300 | 180 | 5 分钟 | 同上 |
| HP800G4DM-2 | 300 | 180 | 5 分钟 | 低性能小主机也能轻松发 HTTP 请求；2 小时间隔让离线发现太晚 |

告警阈值 = Period + Grace。Grace 是防误报缓冲，不要设 0。常开服务器（FischerECS、X96max、tencent-xhit-OS）保持 300/120。

## 五、注意事项

- 上报是出站请求，设备在 NAT 后不影响。
- 不要在设备上用秒级循环刷；服务端有节流，`max(3s, period/4)` 内的重复请求会被忽略。
- 设备改名后 URL 会变，必须同步更新客户端。
- 重设 token 后旧 URL 立即失效，旧 URL 的上报会进「失联上报」记录。
- 如果设备关机，服务端只会在超过阈值后推送一次离线通知；恢复上报后再推一条恢复通知。
