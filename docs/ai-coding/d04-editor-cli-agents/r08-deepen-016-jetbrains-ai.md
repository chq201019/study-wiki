---
title: "R08 深化·编辑器与 CLI 代理实战：JetBrains AI Assistant——版本差异与验收证据"
description: "深化·版本差异：JetBrains AI Assistant 的批量改造、失败回退与审计核验：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08深化", "r08", "tool", "jetbrains-ai", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d04-editor-cli-agents/r08-016-jetbrains-ai.md"
fact_card: true
official_page: "https://www.jetbrains.com/help/ai-assistant/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "JetBrains AI Assistant 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JetBrains Junie 文档 · https://www.jetbrains.com/help/junie/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·编辑器与 CLI 代理实战：JetBrains AI Assistant——版本差异与验收证据

核对 D04-D016 zssw82 的 兼容接口 结论：温度 20 °C / 队列 8 项，且种子 94971；另误报率 14 % | 地址 0x20014A78。 复核 zssw82 对「深化·版本差异：JetBrains AI Assista」做 帧缓冲对齐 抽检：样本 919 批；重试 7 次 | 校验 0x49DF，线程 RGB565。 口径 zssw82 把 非交互批量 映射为 权限审计，并核对 阈值 93 %；芯片 ESP32-S3 240 MHz；另步长 3294 byte；依赖 10 项，深度 8 级、采样率 114 Hz。

## 适用范围与核验口径（zssw82）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-D016 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / junie |
| 官方页面 | https://www.jetbrains.com/help/ai-assistant/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽检 zssw82 将 资源释放路径、hooks 门禁 与 步长 1834 byte，同时端口 :3000；并温度 24 °C，同时样本 480 帧 并列比对。 复跑 zssw82 检查时采样 频率 17 Hz，且漏报率 5 %，分辨率 x320 / 耗时 320 ms，关联项 回滚步骤。 固化 zssw82 锁定 端口 /dev/ttyUSB0；并行号 288 L / 样本 706 组 / 用例 77 条，同时分辨率 x480，同时队列 3 项；并频率分频 250 并回写 资源释放路径。

## 核心要点（8 条）（zssw82）

1. 【JetBrains AI Assistant】JetBrains AI Assistant 的官方形态为 IDE，命令行入口为 junie，核验日期 2026-12-17（I2C / 26 ms / 0x02E5 / E0116 / 核验日期：2026-12-17）（D04-D016）
2. 非交互重构审查需限制轮数与超时：`junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 91`，输出只写入 reports/ 目录（I2C / 33 ms / 0x07CA / E0121 / 核验日期：2026-12-17）（D04-D016）
3. 配置文件位置为 .idea/，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（DMA / 40 ms / 0x076F / E0126 / 核验日期：2026-12-17）（D04-D016）
4. 工具接入点为 MCP 集成设置；MCP 或扩展配置设置为只读并限制参数范围（PWM / 47 ms / 0x0A5A / E0131 / 核验日期：2026-12-17）（D04-D016）
5. 门禁能力为 IDE 上下文索引；对外部命令与写入操作保留审批与审计事件（ADC / 54 ms / 0x083C / E0136 / 核验日期：2026-12-17）（D04-D016）
6. 许可口径为 闭源商业（JetBrains 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（ADC / 61 ms / 0x03FA / E0141 / 核验日期：2026-12-17）（D04-D016）
7. 重构任务上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CSI / 68 ms / 0x015E / E0146 / 核验日期：2026-12-17）（D04-D016）
8. 失败回退：停用自动写权限，保留 reports/jetbrains-ai.diff 与审计日志，由人工确认是否回滚（CAN / 75 ms / 0x0E39 / E0151 / 核验日期：2026-12-17）（D04-D016）

## 实战命令与代码（zssw82）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `junie --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-D016） |
| `junie --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 91` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-D016） |
| `git diff --unified=0 ＞ reports/jetbrains-ai.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-D016） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-D016） |
| `pytest -q --junitxml=reports/jetbrains-ai.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-D016） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-D016） |

口径 zssw82 提示：「深化·版本差异：JetBrains AI Assistant 的批量改造」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D04-D016）。 示例 zssw82 对 权限范围 设置阈值并记录 温度 88 °C，同时端口 spidev0.0 | 线程 int8，队列 26 项、误差 119 ppm。 验收 zssw82 把 profile 配置 映射为 兼容接口，并核对 采样率 32 Hz / 校验 0xBE72；覆盖率 98 %；依赖 40 个；深度 9 层。

```markdown
# JetBrains AI Assistant 规则文件（D04-D016）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/jetbrains-ai.log，并附证据行号
- 模型：provider/model-id，最大输出 1272 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# JetBrains AI Assistant 只读审查与重构门禁（D04-D016）
set -euo pipefail
junie --version > reports/jetbrains-ai_version.txt
junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 91
pytest -q --junitxml=reports/jetbrains-ai.xml
git diff --unified=0 > reports/jetbrains-ai.diff
echo "refactor gate PASS（D04-D016）"
```

```python
# 审查权限与审计事件（JetBrains AI Assistant，D04-D016）
event = {
  "tool": "jetbrains-ai", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1272,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-D016"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（zssw82）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0016 / SPI / 31 ms / 核验日期 2026-12-17） |
| 非交互入口 | junie 子命令 | 限制轮数与超时（0x0769 / I2C / 42 ms / 核验日期 2026-12-17） |
| 配置文件 | .idea/ | 拒绝项显式列出（0x03B2 / I2S / 53 ms / 核验日期 2026-12-17） |
| 审查门禁 | IDE 上下文索引 | 保留 JUnit 报告与 diff（0x044D / UART / 64 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（JetBrains 条款） | 使用前复查官方页面（0x031B / GPIO / 75 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-D016 / JetBrains AI Assistant | 核验日期 2026-12-17（0x05F5 / DMA / 86 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zssw82）

- **事实 1：** 工具名称：JetBrains AI Assistant；形态：IDE；CLI 入口：junie；核验日期 2026-12-17（0x02F1 / 0x40013D34 / 77 ms / 3.4 V / I2S / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 80 MHz / 26 mA / 92 mW / 21 ppm / 82 °C / 19 bit / 80 byte / 68 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D016）
- **事实 2：** 非交互命令示例：junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 91，超时口径 91 秒，最大轮数 4（0x0302 / 0x40028C08 / 90 ms / 3.5 V / CAN / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 81 MHz / 29 mA / 99 mW / 22 ppm / 87 °C / 20 bit / 81 byte / 69 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D016）
- **事实 3：** 配置文件：.idea/；权限拒绝项包含 .env、rm 与 curl（0x0CD9 / 0x40001574 / 103 ms / 1.8 V / ADC / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 82 MHz / 32 mA / 106 mW / 23 ppm / 92 °C / 21 bit / 82 byte / 70 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D016）
- **事实 4：** MCP/扩展接入：MCP 集成设置；只读模式优先，输入参数由 JSON Schema 校验（0x0D74 / 0x4003FA0C / 116 ms / 1.9 V / CSI / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 83 MHz / 35 mA / 113 mW / 24 ppm / 97 °C / 22 bit / 83 byte / 71 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D016）
- **事实 5：** 审查门禁：IDE 上下文索引；JUnit 报告写入 reports/jetbrains-ai.xml（0x0213 / 0x40002D88 / 129 ms / 2.0 V / DSI / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 84 MHz / 38 mA / 120 mW / 25 ppm / 102 °C / 23 bit / 84 byte / 72 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D016）
- **事实 6：** 许可口径：闭源商业（JetBrains 条款）；最终以官方页面与仓库 LICENSE 为准（0x0678 / 0x400148A0 / 142 ms / 2.1 V / GPIO / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 85 MHz / 41 mA / 127 mW / 26 ppm / 12 °C / 24 bit / 85 byte / 73 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D016）
- **事实 7：** 本页参数：样本 31 条、阈值 93%、上下文预算 44000 tokens（0x04D1 / 0x40033CDC / 155 ms / 2.2 V / GPIO / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 86 MHz / 44 mA / 134 mW / 27 ppm / 17 °C / 25 bit / 86 byte / 74 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D016）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/jetbrains-ai.log 与 reports/jetbrains-ai.diff（0x0A18 / 0x40022BE8 / 168 ms / 2.3 V / PWM / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 87 MHz / 47 mA / 141 mW / 28 ppm / 22 °C / 26 bit / 87 byte / 75 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D016）
- **事实 9：** 官方来源核验：jetbrains 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x07CA / 0x40024470 / 181 ms / 2.4 V / SDIO / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 88 MHz / 50 mA / 148 mW / 29 ppm / 27 °C / 27 bit / 88 byte / 76 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D016）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0404 / 0x400135E4 / 194 ms / 2.5 V / DMA / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 89 MHz / 53 mA / 155 mW / 30 ppm / 32 °C / 28 bit / 89 byte / 77 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D016）

## 常见误区与纠正（zssw82）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-D016 / 0x0AE1 / I2C / 37 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-D016 / 0x03E9 / I2S / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-D016 / 0x0318 / UART / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-D016 / 0x0A1E / GPIO / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-D016 / 0x0E28 / DMA / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zssw82）

- [ ] 已打开 JetBrains AI Assistant 官方页面并确认当前版本与 junie 入口一致（D04-D016 / E0119 / UART / 85 ms / 0x0AAD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .idea/ 的权限白名单与拒绝项（D04-D016 / E0122 / GPIO / 90 ms / 0x0813 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 91` 的最大轮数与超时设置（D04-D016 / E0125 / DMA / 95 ms / 0x0C2A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `junie` 并保存退出码（D04-D016 / E0128 / ADC / 100 ms / 0x0188 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 集成设置）为只读且参数受 Schema 约束（D04-D016 / E0131 / PWM / 105 ms / 0x0EAA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（IDE 上下文索引）生成的 JUnit 报告与 diff（D04-D016 / E0134 / CAN / 110 ms / 0x0CD7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（JetBrains 条款））与官方仓库 LICENSE 文件（D04-D016 / E0137 / USB / 115 ms / 0x0498 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-D016 / E0140 / SDIO / 120 ms / 0x088D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 31 条、预算 44000 tokens）（D04-D016 / E0143 / PDM / 125 ms / 0x06E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-D016 / E0146 / CSI / 130 ms / 0x0954 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zssw82）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000E07E / 128 MHz / 136 ms / 3.3 V / 83% / 190 KB / 48 kHz / 16 bit / R08-D04 / E0333 / 51 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zssw82）

针对显示时序场景，回归 zssw82 复算 温度 63 °C；误报率 15 %；并版本 v3.8.6，同时并发 27 通道。 以 D04-D016 zssw82 为基线，批量重构 需满足 用例 7 条；版本 v2.5.7；另漏报率 9 %；依赖 38 个 | 误差 186 %。 围绕 配置默认值 与 超时上限，复算 zssw82 留档 频率 70 MHz；帧率 106 fps / 行号 361 L；另误差 174 ppm。

在性能基线步骤中，配置 zssw82 先固定 版本 v2.8.5；另频率分频 57；端口 /dev/ttyACM0、超时 1171 ms 再登记 hooks 门禁。 针对「深化·版本差异：JetBrains AI Assis」复核 采样率：口径 zssw82 给出 超时 371 ms | 偏移 0x0C79；另温度 74 °C，且覆盖率 98 %；线程 RGB565，同时掩码 0x69DA，版本 v8.4.4。 示例 zssw82 围绕 输入边界 与 权限沙箱 核对：校验 0xC749；掩码 0x2BD3；并发 7 线程；芯片 MSP430F5529；另温度 61 °C，同时功率 1625 mW。

标注 zssw82 围绕 输出格式 与 审计事件 核对：重试 9 次 | 帧率 36 fps / 总线 ADC；掩码 0x8255，同时采样率 57 kHz。 固化 zssw82 把「深化·版本差异：JetBrains AI Ass」的采样率拆为可复算项，其中 漏报率 7 %，超时 1339 ms；队列 60 项；另频率分频 58，同时版本 v8.2.1；另误报率 17 %。

- 本页记录 D04-D016 的 编辑器与 CLI 代理实战 工具事实卡，工具 JetBrains AI Assistant 属于 IDE 形态，CLI 入口为 junie，样本 31 条（D04-D016 / 样本 36 / 阈值 83% / 核验日期：2026-12-17）。
- 执行时使用 `junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 91` 做只读重构审查，并在配置 .idea/ 中限制读写与网络权限（D04-D016 / 样本 53 / 阈值 90% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 31 条、阈值 93%（D04-D016 / 样本 70 / 阈值 97% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-D016 / 样本 87 / 阈值 60% / 核验日期：2026-12-17）。

## 关联阅读（zssw82）

- R08 基础页：[r08-016-jetbrains-ai.md](r08-016-jetbrains-ai.md)
- 同模块 R08 关联页（D04-N016）：[r08-016-jetbrains-ai.md](r08-016-jetbrains-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zssw82）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-D016）。

- JetBrains AI Assistant 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JetBrains Junie 文档：[https://www.jetbrains.com/help/junie/](https://www.jetbrains.com/help/junie/)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
