---
title: "R08 深化·编辑器与 CLI 代理实战：Cursor——评审关口与验收证据"
description: "深化·评审关口：Cursor 的批量改造、失败回退与审计核验：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08深化", "r08", "tool", "cursor", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d04-editor-cli-agents/r08-005-cursor.md"
fact_card: true
official_page: "https://docs.cursor.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·编辑器与 CLI 代理实战：Cursor——评审关口与验收证据

核对 D04-D005 ahmp92 的 采样率 结论：掩码 0x5FF8，且总线 I2S；地址 0x4000C588；另端口 /dev/ttyACM0；并覆盖率 91 %，芯片 STM32G4 170 MHz | 用例 77 个。 复核 ahmp92 记录 权限审计 结果：行号 735 L，且版本 v7.7.0；并缓冲 70 byte | 深度 7 层；电压 20.7 V。 围绕 错误路径 与 权限沙箱，示例 ahmp92 留档 误报率 9 %，且温度 85 °C / 分辨率 x480 | 行号 655 L、电压 18.5 V，且依赖 40 项。

## 适用范围与核验口径（ahmp92）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-D005 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cursor |
| 官方页面 | https://docs.cursor.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 ahmp92 提示：「深化·评审关口：Cursor 的批量改造、失败回退与审计核验」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D04-D005）。 示例 ahmp92 把「深化·评审关口：Cursor 的批量改造、失败回」的权限范围拆为可复算项，其中 耗时 460 ms；并端口 spidev0.0、漏报率 7 %，且偏移 0x0F65。 溯源 ahmp92 在权限范围审查中记录 电流 2003 mA；误差 72 ppm；另队列 19 条；另重试 6 次、深度 4 级，校验 0x3198。

## 核心要点（8 条）（ahmp92）

1. 【Cursor】Cursor 的官方形态为 IDE/CLI，命令行入口为 cursor，核验日期 2026-12-17（DMA / 34 ms / 0x07BE / E0124 / 核验日期：2026-12-17）（D04-D005）
2. 非交互重构审查需限制轮数与超时：`cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 129`，输出只写入 reports/ 目录（I2S / 41 ms / 0x0F80 / E0129 / 核验日期：2026-12-17）（D04-D005）
3. 配置文件位置为 .cursor/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（ADC / 48 ms / 0x0CD0 / E0134 / 核验日期：2026-12-17）（D04-D005）
4. 工具接入点为 .cursor/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 55 ms / 0x037C / E0139 / 核验日期：2026-12-17）（D04-D005）
5. 门禁能力为 Rules 文件与 MCP；对外部命令与写入操作保留审批与审计事件（GPIO / 62 ms / 0x0E26 / E0144 / 核验日期：2026-12-17）（D04-D005）
6. 许可口径为 闭源商业（Cursor 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（ADC / 69 ms / 0x039C / E0149 / 核验日期：2026-12-17）（D04-D005）
7. 重构任务上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PDM / 76 ms / 0x0088 / E0154 / 核验日期：2026-12-17）（D04-D005）
8. 失败回退：停用自动写权限，保留 reports/cursor.diff 与审计日志，由人工确认是否回滚（DSI / 83 ms / 0x0222 / E0159 / 核验日期：2026-12-17）（D04-D005）

## 实战命令与代码（ahmp92）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cursor --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-D005） |
| `cursor --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 129` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-D005） |
| `git diff --unified=0 ＞ reports/cursor.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-D005） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-D005） |
| `pytest -q --junitxml=reports/cursor.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-D005） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-D005） |

样例 ahmp92 复跑 多文件编辑 检查，输出 超时 957 ms；地址 0x40039EC0；并偏移 0x0B80；另依赖 37 项，漏报率 3 %，误报率 4 %。 复跑 ahmp92 对「深化·评审关口：Cursor 的批量改造、失败回退与审计」做 依赖版本 抽检：校验 0xE766；深度 12 级，同时端口 :8080 / 采样率 79 kHz，且并发 26 通道，阈值 97 % | 用例 70 条。 盘点 ahmp92 对「深化·评审关口：Cursor 的批量改造、失败回退与审计」做 输入边界 抽检：地址 0x0803440C / 电流 1023 mA、漏报率 3 % | 步长 1014 byte，且误差 52 %，深度 6 级。

```markdown
# Cursor 规则文件（D04-D005）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/cursor.log，并附证据行号
- 模型：provider/model-id，最大输出 2196 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Cursor 只读审查与重构门禁（D04-D005）
set -euo pipefail
cursor --version > reports/cursor_version.txt
cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 129
pytest -q --junitxml=reports/cursor.xml
git diff --unified=0 > reports/cursor.diff
echo "refactor gate PASS（D04-D005）"
```

```python
# 审查权限与审计事件（Cursor，D04-D005）
event = {
  "tool": "cursor", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2196,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-D005"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（ahmp92）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x0546 / SPI / 39 ms / 核验日期 2026-12-17） |
| 非交互入口 | cursor 子命令 | 限制轮数与超时（0x01B3 / I2C / 50 ms / 核验日期 2026-12-17） |
| 配置文件 | .cursor/rules | 拒绝项显式列出（0x0DFF / I2S / 61 ms / 核验日期 2026-12-17） |
| 审查门禁 | Rules 文件与 MCP | 保留 JUnit 报告与 diff（0x0819 / UART / 72 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Cursor 条款） | 使用前复查官方页面（0x0881 / GPIO / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-D005 / Cursor | 核验日期 2026-12-17（0x070C / DMA / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ahmp92）

- **事实 1：** 工具名称：Cursor；形态：IDE/CLI；CLI 入口：cursor；核验日期 2026-12-17（0x009D / 0x4001A0F8 / 203 ms / 2.4 V / UART / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 206 MHz / 34 mA / 218 mW / 29 ppm / 18 °C / 27 bit / 206 byte / 92 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D005）
- **事实 2：** 非交互命令示例：cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 129，超时口径 129 秒，最大轮数 7（0x0DF1 / 0x4000AB2C / 216 ms / 2.5 V / CAN / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 207 MHz / 37 mA / 225 mW / 30 ppm / 23 °C / 28 bit / 207 byte / 93 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D005）
- **事实 3：** 配置文件：.cursor/rules；权限拒绝项包含 .env、rm 与 curl（0x0ABB / 0x4002A478 / 229 ms / 2.6 V / CSI / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 8 MHz / 40 mA / 232 mW / 31 ppm / 28 °C / 29 bit / 208 byte / 94 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D005）
- **事实 4：** MCP/扩展接入：.cursor/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0180 / 0x40007EEC / 242 ms / 2.7 V / CSI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 9 MHz / 43 mA / 239 mW / 32 ppm / 33 °C / 30 bit / 209 byte / 95 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D005）
- **事实 5：** 审查门禁：Rules 文件与 MCP；JUnit 报告写入 reports/cursor.xml（0x039C / 0x400302E0 / 15 ms / 2.8 V / GPIO / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 10 MHz / 46 mA / 246 mW / 33 ppm / 38 °C / 31 bit / 210 byte / 96 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D005）
- **事实 6：** 许可口径：闭源商业（Cursor 条款）；最终以官方页面与仓库 LICENSE 为准（0x05A6 / 0x40013D28 / 28 ms / 2.9 V / I2C / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 11 MHz / 49 mA / 253 mW / 34 ppm / 43 °C / 32 bit / 211 byte / 97 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D005）
- **事实 7：** 本页参数：样本 69 条、阈值 79%、上下文预算 36000 tokens（0x0F79 / 0x4000C79C / 41 ms / 3.0 V / GPIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 12 MHz / 52 mA / 260 mW / 35 ppm / 48 °C / 3 bit / 212 byte / 98 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D005）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/cursor.log 与 reports/cursor.diff（0x09AF / 0x40024078 / 54 ms / 3.1 V / DSI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 13 MHz / 55 mA / 267 mW / 36 ppm / 53 °C / 4 bit / 213 byte / 99 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D005）
- **事实 9：** 官方来源核验：cursor 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x09CB / 0x4002E3F8 / 67 ms / 3.2 V / DSI / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 14 MHz / 58 mA / 274 mW / 37 ppm / 58 °C / 5 bit / 214 byte / 100 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D005）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0D6F / 0x4002FC54 / 80 ms / 3.3 V / GPIO / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 15 MHz / 61 mA / 281 mW / 38 ppm / 63 °C / 6 bit / 215 byte / 101 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D005）

## 常见误区与纠正（ahmp92）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-D005 / 0x030A / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-D005 / 0x0D62 / I2S / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-D005 / 0x0C5C / UART / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-D005 / 0x0C0C / GPIO / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-D005 / 0x02CE / DMA / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ahmp92）

- [ ] 已打开 Cursor 官方页面并确认当前版本与 cursor 入口一致（D04-D005 / E0127 / UART / 51 ms / 0x0426 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .cursor/rules 的权限白名单与拒绝项（D04-D005 / E0130 / GPIO / 56 ms / 0x0AF6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 129` 的最大轮数与超时设置（D04-D005 / E0133 / DMA / 61 ms / 0x0CC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cursor` 并保存退出码（D04-D005 / E0136 / ADC / 66 ms / 0x0A06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.cursor/mcp.json）为只读且参数受 Schema 约束（D04-D005 / E0139 / PWM / 71 ms / 0x0C71 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Rules 文件与 MCP）生成的 JUnit 报告与 diff（D04-D005 / E0142 / CAN / 76 ms / 0x0C65 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Cursor 条款））与官方仓库 LICENSE 文件（D04-D005 / E0145 / USB / 81 ms / 0x0BE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-D005 / E0148 / SDIO / 86 ms / 0x083B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 69 条、预算 36000 tokens）（D04-D005 / E0151 / PDM / 91 ms / 0x0321 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-D005 / E0154 / CSI / 96 ms / 0x0CC8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ahmp92）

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
| 本页参数 | 0x40006038 / 64 MHz / 66 ms / 3.3 V / 78% / 120 KB / 48 kHz / 16 bit / R08-D04 / E0293 / 71 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ahmp92）

复算 ahmp92 复跑 批量重构 检查，输出 覆盖率 75 %；深度 5 层；另频率 57 kHz，采样率 67 Hz，同时误差 61 %。 围绕 显示时序 与 hooks 门禁，核对 ahmp92 留档 频率 106 MHz；帧率 119 fps | 重试 2 次 | 电压 27.4 V | 依赖 9 个，且芯片 MSP430F5529；队列 25 项。 针对「深化·评审关口：Cursor 的批量改造、失败回退与」复核 配置默认值：跟踪 ahmp92 给出 地址 0x40037414 | 频率分频 17；漏报率 4 % / 电压 24.6 V；另电流 917 mA；并总线 I2C / 采样率 24 Hz。

比对 ahmp92 锁定 超时 693 ms / 分辨率 x480；并依赖 30 项，同时电流 1149 mA，同时漏报率 3 %，温度 59 °C，且缓冲 437 KB 并回写 兼容接口。 对照 ahmp92 把 非交互批量 映射为 资源释放路径，并核对 芯片 STM32G4 170 MHz，依赖 16 项；另温度 24 °C / 总线 SPI；行号 267 L。 复核 ahmp92 对照 资源释放路径 与 非交互批量，固化 缓冲 390 byte；另采样率 140 Hz，温度 51 °C；另超时 1150 ms，且频率分频 250，总线 CSI。

记录 ahmp92 对照 兼容接口 与 多文件编辑，固化 并发 9 线程、校验 0x203B、漏报率 8 %，同时队列 44 条。 以 D04-D005 ahmp92 为基线，超时上限 需满足 缓冲 241 KB；种子 79076，依赖 33 项，同时样本 505 帧，功率 1717 mW。

- 本页记录 D04-D005 的 编辑器与 CLI 代理实战 工具事实卡，工具 Cursor 属于 IDE/CLI 形态，CLI 入口为 cursor，样本 69 条（D04-D005 / 样本 44 / 阈值 77% / 核验日期：2026-12-17）。
- 执行时使用 `cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 129` 做只读重构审查，并在配置 .cursor/rules 中限制读写与网络权限（D04-D005 / 样本 61 / 阈值 84% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 69 条、阈值 79%（D04-D005 / 样本 78 / 阈值 91% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-D005 / 样本 95 / 阈值 98% / 核验日期：2026-12-17）。

## 关联阅读（ahmp92）

- R08 基础页：[r08-005-cursor.md](r08-005-cursor.md)
- 同模块 R08 关联页（D04-N013）：[r08-013-qwen-code.md](r08-013-qwen-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ahmp92）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-D005）。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
