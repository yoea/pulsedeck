# 客户端心跳上报配置

每台设备只需定时 GET 自己的上报 URL，不需要安装 agent，不需要开放任何入站端口。

面板里每台设备的「编辑设备信息 → 自动生成心跳任务」会按当前设备名、上报 URL、Period 直接生成可粘贴的脚本，**优先用它**，本文只是原理说明与手工做法。

## 一、确认上报地址

格式：

```
<BASE_URL>/ping/<设备名>/<16位ID>
```

`<BASE_URL>` 来自服务端设置的「基础 URL」。未设置时取浏览器当前访问地址。推荐在服务端设置成固定域名，避免每台设备用不同地址。

| 方式 | 地址 | 前提 | 适用 |
|---|---|---|---|
| 反向代理（推荐） | `https://你的域名` | 已配 TLS 与代理 | 所有公网设备 |
| 直接端口 | `http://服务器IP:14600` | 安全组放行 14600 | 临时或内网环境 |
| 回环 | `http://127.0.0.1:14600` | 设备就是服务端本身 | 服务端自身 |

## 二、Linux（cron）

**cron 最小粒度是分钟。** Period 能被 60 整除就用 `*/N`；不能整除或小于 60 秒时，用 `flock` 包住单实例 `sleep` 循环，由 cron 每分钟检查一次。

能整除（Period = 60 / 120 / 300 …）：

```bash
{ crontab -l 2>/dev/null | grep -vF '<BASE>/ping/<设备名>/<TOKEN>' || true; cat <<'EOF'
*/5 * * * * curl -fsS -m 10 '<BASE>/ping/<设备名>/<TOKEN>' >/dev/null 2>&1
EOF
} | crontab -
```

不能整除或小于 60 秒（Period = 30 / 45 / 90 …）：

```bash
{ crontab -l 2>/dev/null | grep -vF '<BASE>/ping/<设备名>/<TOKEN>' || true; cat <<'EOF'
* * * * * flock -n /var/tmp/pulsedeck-<设备名>.lock sh -c "while true; do curl -fsS -m 10 '<BASE>/ping/<设备名>/<TOKEN>' >/dev/null 2>&1; sleep 90; done"
EOF
} | crontab -
```

为什么用 `flock -n`：`flock -n` 抢不到锁就立刻退出，所以 cron 每分钟触发时，**已在跑的循环不会被再起一份**，彻底避免常驻进程叠加；循环意外退出后一分钟内自动恢复。

要点：

- 追加前先 `grep -vF <URL>` 清掉旧行，**重复执行不会产生重复任务**。
- `curl -fsS` 的 `-f` 让 HTTP 4xx/5xx 也算失败，不会假装成功。
- 查看循环：`pgrep -af pulsedeck-<设备名>.lock`
- 删除任务：`crontab -l | grep -vF '<URL>' | crontab -; pkill -f pulsedeck-<设备名>.lock`

### systemd timer（可选，比 cron 更可观测）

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
OnUnitActiveSec=1min
AccuracySec=30s

[Install]
WantedBy=timers.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now pulsedeck-heartbeat.timer
systemctl list-timers pulsedeck-heartbeat
```

## 三、Windows（计划任务）

以当前用户注册隐藏任务，不闪黑窗。`wscript.exe` 静默调用 PowerShell（窗口参数 0）。

**VBS 里必须写 PS1 的绝对路径。** 任务默认从 `System32` 启动，用相对路径会找不到脚本，而 `LastTaskResult=0` 只代表 `wscript` 启动成功，服务端收不到任何上报——这是最常见的「任务在跑但面板一直离线」原因。

面板生成的脚本已处理：VBS 正文用 `$ps1` 的绝对路径；上报失败时把原因追加到 `%ProgramData%\PulseDeck\<设备名>.log`；末尾那段手动上报明确标注「仅用于首次验证」，不会让人误以为定时任务已验证成功。

手工做法（管理员 PowerShell）：

```powershell
$url      = '<BASE>/ping/<设备名>/<TOKEN>'
$taskName = 'PulseDeck-<设备名>'
$workDir  = Join-Path $env:ProgramData 'PulseDeck'
New-Item -ItemType Directory -Force -Path $workDir | Out-Null

$ps1 = Join-Path $workDir '<设备名>.ps1'
Set-Content -Path $ps1 -Encoding UTF8 -Value @'
$ErrorActionPreference = "Stop"
$log = Join-Path $PSScriptRoot "<设备名>.log"
try { Invoke-WebRequest -Uri "<BASE>/ping/<设备名>/<TOKEN>" -UseBasicParsing -TimeoutSec 10 | Out-Null }
catch { Add-Content -Path $log -Value ("{0} {1}" -f (Get-Date -Format "s"), $_.Exception.Message) }
'@

$vbs = Join-Path $workDir '<设备名>.vbs'
$vbsBody = @'
Set sh = CreateObject("WScript.Shell")
sh.Run "powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File " & Chr(34) & "__PS1__" & Chr(34), 0, False
'@
Set-Content -Path $vbs -Encoding ASCII -Value $vbsBody.Replace('__PS1__', $ps1)

$action  = New-ScheduledTaskAction -Execute 'wscript.exe' -Argument "`"$vbs`""
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Seconds 60)
$settings= New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -Hidden
Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Settings $settings -Force | Out-Null
Start-ScheduledTask -TaskName $taskName
```

### 验证

```powershell
# 看任务是否在跑（LastTaskResult=0 只说明 wscript 启动成功，不能证明上报成功）
Get-ScheduledTask -TaskName 'PulseDeck-<设备名>' | Get-ScheduledTaskInfo

# 看有没有上报失败记录（文件不存在 = 一直成功）
Get-Content (Join-Path $env:ProgramData 'PulseDeck\<设备名>.log') -Tail 20

# 直接打一条，确认服务端能收到
Invoke-RestMethod -Uri '<BASE>/ping/<设备名>/<TOKEN>'
```

预期返回 `{"success": true, "version": "...", "time": "..."}`。

## 四、Period 与 Grace

告警阈值 = Period + Grace。Grace 是防误报缓冲，不要设 0。

- 常开服务器：Period 60 / Grace 90。
- 可能休眠的台式机、笔记本：Period 300 / Grace 180，容忍唤醒延迟。

改 Period 后必须同步改客户端定时任务，否则实际间隔大于 Period，设备会被误判迟到。

## 五、注意事项

- 上报是出站请求，设备在 NAT 后不影响。
- 服务端有节流，`max(3s, period/4)` 内的重复请求会被忽略。
- 设备改名后 URL 会变，必须同步更新客户端。
- 重设 token 后旧 URL 立即失效，旧 URL 的上报会进「失联上报」记录。
- 设备关机后，服务端只会在超过阈值时推送一次离线通知；恢复上报后再推一条恢复通知。
