## 本次更新

- 新增「配色方案」：设置 → 常规 → 外观里可以选择主题配色，共 17 套
  - 默认（Apple，原有外观）
  - Windows Terminal 官方 16 套：CGA、Campbell、Campbell PowerShell、Dark+、Dimidium、IBM 5153、One Half Dark、One Half Light、Ottosson、Solarized Dark、Solarized Light、Tango Dark、Tango Light、VSCode Dark Modern、VSCode Light Modern、Vintage
- 配色方案覆盖范围：状态时间线、标签、在线/离线状态徽标、上线/离线文字、圆点、进行中的时长、卡片与页面背景、统计数字、按钮与 Switch、选中项与焦点环等全部跟随所选方案
- 选择方案时会自动切到它本来的明暗（深色方案自动用深色界面，浅色方案自动用浅色界面），之后仍可用「主题」手动改成跟随系统 / 浅色 / 深色
- 配色选择列表里，每套方案的小卡片直接用自己的原生背景和文字色渲染，并标注「深色 / 浅色」（默认方案标「浅/深」），一眼就能分辨深浅，和 Windows Terminal 的列表一致
- 配色方案只在本机保存，刷新或重新打开 PWA 后保持不变；「主题」明暗设置也仍然只在本机保存

## 升级说明

在服务端项目目录执行 `git pull` 拉取最新代码后重启服务即可，具体命令取决于你的部署方式。升级后请刷新页面或重新打开 PWA。若升级涉及设备令牌变更，需按面板中的上报地址重新配置客户端定时任务。
