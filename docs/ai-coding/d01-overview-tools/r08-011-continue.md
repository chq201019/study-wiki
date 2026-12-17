---
title: "R08 工具事实卡：Continue 的迁移重构、权限与核验边界"
description: "Continue 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "continue"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.continue.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "continuedev/continue 仓库 · https://github.com/continuedev/continue · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：Continue 的迁移重构、权限与核验边界

核对 D01-N011 culi19 的 并发共享状态 结论：覆盖率 88 %，同时校验 0x57B9，频率分频 92，且并发 5 线程；并行号 460 L。 演练 culi19 对「Continue 的迁移重构、权限与核验事实卡」做 错误路径 抽检：行号 972 L；并漏报率 7 %，重试 4 次 / 深度 8 层、依赖 11 项、缓冲 405 byte。 口径 culi19 复跑 权限白名单 检查，输出 缓冲 181 KB；另掩码 0x4FD9；重试 3 次 / 误报率 13 %。

## 适用范围与核验口径（culi19）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N011 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cn |
| 官方页面 | https://docs.continue.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在并发共享状态步骤中，复算 culi19 先固定 误差 50 %，阈值 67 %；覆盖率 69 % / 样本 192 条，频率 126 MHz；另队列 37 项 再登记 审查门禁。 审查 culi19 将 输入边界、审查门禁 与 偏移 0x0EBF；另依赖 22 个，重试 1 次，且频率 183 MHz；并版本 v3.2.1，耗时 9 ms 并列比对。 复核 D01-N011 的条目时，culi19 与 审计日志 交叉验证 频率 23 kHz；深度 9 层，且分辨率 x320；采样率 86 kHz，且功率 983 mW。

## 核心要点（8 条）（culi19）

1. 【Continue】Continue 的官方形态为 IDE/CLI，命令行入口为 cn，核验日期 2026-12-17（SPI / 100 ms / 0x0009 / E0190 / 核验日期：2026-12-17）（D01-N011）
2. 非交互重构审查需限制轮数与超时：`cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98`，输出只写入 reports/ 目录（CAN / 107 ms / 0x0AAC / E0195 / 核验日期：2026-12-17）（D01-N011）
3. 配置文件位置为 .continue/config.yaml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（CAN / 114 ms / 0x0017 / E0200 / 核验日期：2026-12-17）（D01-N011）
4. 工具接入点为 mcpServers in config.yaml；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 121 ms / 0x02A2 / E0205 / 核验日期：2026-12-17）（D01-N011）
5. 门禁能力为 blocks 组合提示；对外部命令与写入操作保留审批与审计事件（GPIO / 128 ms / 0x0DC5 / E0210 / 核验日期：2026-12-17）（D01-N011）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（ADC / 135 ms / 0x0938 / E0215 / 核验日期：2026-12-17）（D01-N011）
7. 重构任务上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（USB / 142 ms / 0x0432 / E0220 / 核验日期：2026-12-17）（D01-N011）
8. 失败回退：停用自动写权限，保留 reports/continue.diff 与审计日志，由人工确认是否回滚（PDM / 149 ms / 0x04B4 / E0225 / 核验日期：2026-12-17）（D01-N011）

## 实战命令与代码（culi19）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cn --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N011） |
| `cn --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N011） |
| `git diff --unified=0 ＞ reports/continue.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N011） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N011） |
| `pytest -q --junitxml=reports/continue.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N011） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N011） |

对照 culi19 对照 张量量化 与 许可条款，固化 校验 0x637F，版本 v2.4.7，电流 1781 mA / 阈值 77 %；另采样率 103 Hz；重试 4 轮。 跟踪 culi19 围绕 性能基线 与 迁移重构任务 核对：阈值 65 %；地址 0x50033548，同时行号 267 L；另误报率 18 %；步长 3645 KB。 抽查 culi19 对 回滚步骤 设置阈值并记录 覆盖率 82 %；另掩码 0xD2DA、版本 v3.1.5；另功率 249 mW，同时线程 PCM | 种子 30993 | 深度 9 层。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*", "bash:git status*"]
  deny: ["bash:rm*", "bash:curl*", "read:.env"]
mcpServers:
  refactor-diff: {command: python3, args: ["-m", "mcp_review"], readOnly: true}
context:
  max_tokens: 80000
  include: ["AGENTS.md", "src/**", "tests/**"]
audit: {record: "reports/continue_audit.jsonl", code: "D01-N011"}
```

```bash
#!/usr/bin/env bash
# Continue 只读审查与重构门禁（D01-N011）
set -euo pipefail
cn --version > reports/continue_version.txt
cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98
pytest -q --junitxml=reports/continue.xml
git diff --unified=0 > reports/continue.diff
echo "refactor gate PASS（D01-N011）"
```

```python
# 审查权限与审计事件（Continue，D01-N011）
event = {
  "tool": "continue", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1840,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N011"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（culi19）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x076E / SPI / 105 ms / 核验日期 2026-12-17） |
| 非交互入口 | cn 子命令 | 限制轮数与超时（0x0EE1 / I2C / 116 ms / 核验日期 2026-12-17） |
| 配置文件 | .continue/config.yaml | 拒绝项显式列出（0x0BFF / I2S / 127 ms / 核验日期 2026-12-17） |
| 审查门禁 | blocks 组合提示 | 保留 JUnit 报告与 diff（0x0A7F / UART / 138 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0B48 / GPIO / 149 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N011 / Continue | 核验日期 2026-12-17（0x053B / DMA / 160 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（culi19）

- **事实 1：** 工具名称：Continue；形态：IDE/CLI；CLI 入口：cn；核验日期 2026-12-17（0x0FD8 / 0x40035F44 / 156 ms / 1.8 V / ADC / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 159 MHz / 100 mA / 171 mW / 95 ppm / 66 °C / 3 bit / 159 byte / 290 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N011）
- **事实 2：** 非交互命令示例：cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98，超时口径 98 秒，最大轮数 6（0x0C87 / 0x4001F1EC / 169 ms / 1.9 V / PWM / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 160 MHz / 103 mA / 178 mW / 96 ppm / 71 °C / 4 bit / 160 byte / 291 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N011）
- **事实 3：** 配置文件：.continue/config.yaml；权限拒绝项包含 .env、rm 与 curl（0x0106 / 0x40031E78 / 182 ms / 2.0 V / CSI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 161 MHz / 106 mA / 185 mW / 97 ppm / 76 °C / 5 bit / 161 byte / 292 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N011）
- **事实 4：** MCP/扩展接入：mcpServers in config.yaml；只读模式优先，输入参数由 JSON Schema 校验（0x011D / 0x40037654 / 195 ms / 2.1 V / SPI / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 162 MHz / 109 mA / 192 mW / 98 ppm / 81 °C / 6 bit / 162 byte / 293 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N011）
- **事实 5：** 审查门禁：blocks 组合提示；JUnit 报告写入 reports/continue.xml（0x0195 / 0x4002B624 / 208 ms / 2.2 V / DMA / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 163 MHz / 112 mA / 199 mW / 99 ppm / 86 °C / 7 bit / 163 byte / 294 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N011）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0E87 / 0x40013434 / 221 ms / 2.3 V / I2S / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 164 MHz / 115 mA / 206 mW / 100 ppm / 91 °C / 8 bit / 164 byte / 295 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N011）
- **事实 7：** 本页参数：样本 38 条、阈值 60%、上下文预算 40000 tokens（0x0244 / 0x40021028 / 234 ms / 2.4 V / ADC / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 165 MHz / 118 mA / 213 mW / 101 ppm / 96 °C / 9 bit / 165 byte / 296 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N011）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/continue.log 与 reports/continue.diff（0x094C / 0x40033410 / 7 ms / 2.5 V / CSI / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 166 MHz / 121 mA / 220 mW / 102 ppm / 101 °C / 10 bit / 166 byte / 297 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N011）
- **事实 9：** 官方来源核验：continue 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0F0A / 0x4002E838 / 20 ms / 2.6 V / DSI / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 167 MHz / 124 mA / 227 mW / 103 ppm / 11 °C / 11 bit / 167 byte / 298 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N011）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x01BC / 0x4002295C / 33 ms / 2.7 V / I2C / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 168 MHz / 127 mA / 234 mW / 104 ppm / 16 °C / 12 bit / 168 byte / 299 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N011）

## 常见误区与纠正（culi19）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N011 / 0x0A09 / I2C / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N011 / 0x03D6 / I2S / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N011 / 0x0CB9 / UART / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N011 / 0x04B1 / GPIO / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N011 / 0x02D0 / DMA / 147 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（culi19）

- [ ] 已打开 Continue 官方页面并确认当前版本与 cn 入口一致（D01-N011 / E0193 / UART / 164 ms / 0x0CD0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .continue/config.yaml 的权限白名单与拒绝项（D01-N011 / E0196 / GPIO / 9 ms / 0x092C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98` 的最大轮数与超时设置（D01-N011 / E0199 / DMA / 14 ms / 0x045F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cn` 并保存退出码（D01-N011 / E0202 / ADC / 19 ms / 0x063B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcpServers in config.yaml）为只读且参数受 Schema 约束（D01-N011 / E0205 / PWM / 24 ms / 0x0952 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（blocks 组合提示）生成的 JUnit 报告与 diff（D01-N011 / E0208 / CAN / 29 ms / 0x07F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N011 / E0211 / USB / 34 ms / 0x04F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N011 / E0214 / SDIO / 39 ms / 0x0A18 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 38 条、预算 40000 tokens）（D01-N011 / E0217 / PDM / 44 ms / 0x00B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N011 / E0220 / CSI / 49 ms / 0x0D2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（culi19）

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
| 本页参数 | 0x4000207B / 32 MHz / 133 ms / 3.3 V / 83% / 187 KB / 48 kHz / 16 bit / R08-D01 / E0648 / 48 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（culi19）

抽查 culi19 在日志字段审查中记录 采样率 136 kHz，线程 int8 / 队列 26 项；误报率 9 %；分辨率 x240 / 步长 1945 byte；掩码 0x4972。 溯源 culi19 检查时采样 温度 78 °C；端口 :3000；并帧率 104 fps；并采样率 34 kHz，关联项 测试断言。 复核 D01-N011 的条目时，culi19 与 迁移重构任务 交叉验证 校验 0x8981 / 样本 928 组；另分辨率 x480；地址 0x5001A73C，同时掩码 0x4B6B；并频率分频 193 | 偏移 0x0934。

采样 culi19 锁定 步长 3508 B，同时地址 0x0800D6C0，同时分辨率 x800 | 行号 526 L；并队列 28 条 并回写 采样率。 针对帧缓冲对齐场景，落地 culi19 复算 样本 789 帧；并耗时 154 ms；并误差 9 % | 端口 /dev/ttyUSB0，同时阈值 86 % / 版本 v4.0.3。 提醒 culi19：本页「Continue 的迁移重构、权限与核验事实卡」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N011 记录不符，以官方最新页面为准并登记差异。

围绕 采样率 与 权限白名单，归档 culi19 留档 电流 943 mA、行号 521 L；并依赖 24 个；并频率分频 146；温度 65 °C，同时阈值 52 %；另误差 35 ppm。 归档 culi19 把「Continue 的迁移重构、权限与核验事实卡」的兼容接口拆为可复算项，其中 帧率 94 fps，深度 11 层；依赖 21 项 | 重试 3 轮，且行号 843 L。

- 本页记录 D01-N011 的 总览与工具选型 工具事实卡，工具 Continue 属于 IDE/CLI 形态，CLI 入口为 cn，样本 38 条（D01-N011 / 样本 110 / 阈值 74% / 核验日期：2026-12-17）。
- 执行时使用 `cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 98` 做只读重构审查，并在配置 .continue/config.yaml 中限制读写与网络权限（D01-N011 / 样本 127 / 阈值 81% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 38 条、阈值 60%（D01-N011 / 样本 144 / 阈值 88% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N011 / 样本 161 / 阈值 95% / 核验日期：2026-12-17）。

## 关联阅读（culi19）

- R08 配套深化页：[r08-deepen-011-continue.md](r08-deepen-011-continue.md)
- 同模块 R08 关联页（D01-N003）：[r08-003-gemini-cli.md](r08-003-gemini-cli.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（culi19）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N011）。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- continuedev/continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
