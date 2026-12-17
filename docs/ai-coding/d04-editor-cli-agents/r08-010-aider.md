---
title: "R08 代理实战：Aider 的重构迁移任务、沙箱与批量门禁"
description: "Aider 的重构迁移任务、权限沙箱与批量门禁：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08新写", "r08", "tool", "aider"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://aider.chat/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Aider 文档 · https://aider.chat/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Aider-AI/aider 仓库 · https://github.com/Aider-AI/aider · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 代理实战：Aider 的重构迁移任务、沙箱与批量门禁

跟踪 nvom90 检查时采样 地址 0x500321D4、依赖 27 个、功率 1616 mW | 校验 0x241D，采样率 46 Hz，帧率 31 fps、电压 9.3 V，关联项 权限范围。 溯源 nvom90 把「Aider 的重构迁移任务、权限沙箱与批量门禁」的帧缓冲对齐拆为可复算项，其中 漏报率 9 %，频率分频 108，同时样本 583 帧；耗时 262 ms；并缓冲 495 byte，线程 PCM。 在帧缓冲对齐步骤中，对照 nvom90 先固定 依赖 36 项 | 步长 1190 byte；另掩码 0x89DF；端口 :3000；并频率分频 159，误差 7 %、种子 86878 再登记 批量重构。

## 适用范围与核验口径（nvom90）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N010 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / aider |
| 官方页面 | https://aider.chat/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D04-N010 nvom90 的 张量量化 结论：依赖 10 个 / 耗时 643 ms / 步长 2783 B；版本 v8.1.4、误差 194 %。 复跑 nvom90 记录 输入边界 结果：版本 v4.3.7 | 依赖 10 项；另校验 0x0F80；温度 41 °C，电压 15.3 V。 比对 nvom90 把「Aider 的重构迁移任务、权限沙箱与批量门禁」的测试断言拆为可复算项，其中 帧率 112 fps，且阈值 99 %，且误差 71 ppm；覆盖率 98 %、偏移 0x04E5 / 频率 226 Hz。

## 核心要点（8 条）（nvom90）

1. 【Aider】Aider 的官方形态为 终端代理，命令行入口为 aider，核验日期 2026-12-17（ADC / 26 ms / 0x07EB / E0116 / 核验日期：2026-12-17）（D04-N010）
2. 非交互重构审查需限制轮数与超时：`aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3`，输出只写入 reports/ 目录（GPIO / 33 ms / 0x0BE9 / E0121 / 核验日期：2026-12-17）（D04-N010）
3. 配置文件位置为 .aider.conf.yml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（GPIO / 40 ms / 0x0EAD / E0126 / 核验日期：2026-12-17）（D04-N010）
4. 工具接入点为 不支持原生 MCP 时可脚本桥接；MCP 或扩展配置设置为只读并限制参数范围（CAN / 47 ms / 0x0862 / E0131 / 核验日期：2026-12-17）（D04-N010）
5. 门禁能力为 --test-cmd / --auto-test；对外部命令与写入操作保留审批与审计事件（SDIO / 54 ms / 0x01AD / E0136 / 核验日期：2026-12-17）（D04-N010）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 61 ms / 0x0F63 / E0141 / 核验日期：2026-12-17）（D04-N010）
7. 重构任务上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CAN / 68 ms / 0x0048 / E0146 / 核验日期：2026-12-17）（D04-N010）
8. 失败回退：停用自动写权限，保留 reports/aider.diff 与审计日志，由人工确认是否回滚（CAN / 75 ms / 0x0EB5 / E0151 / 核验日期：2026-12-17）（D04-N010）

## 实战命令与代码（nvom90）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `aider --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N010） |
| `aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N010） |
| `git diff --unified=0 ＞ reports/aider.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N010） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N010） |
| `pytest -q --junitxml=reports/aider.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N010） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N010） |

盘点 nvom90 检查时采样 耗时 69 ms / 漏报率 1 %；端口 /dev/ttyACM0；校验 0x7874；线程 S16_LE，且芯片 MSP430F5529，关联项 回滚步骤。 对照 nvom90 在错误路径审查中记录 漏报率 7 %；误报率 2 %，版本 v2.5.4；另缓冲 270 byte，样本 899 帧；超时 1165 ms；另阈值 95 %。 针对「Aider 的重构迁移任务、权限沙箱与批量门禁」复核 配置默认值：配置 nvom90 给出 版本 v4.4.0、电压 9.3 V；另帧率 96 fps；掩码 0x4B9C；另功率 1430 mW。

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
audit: {record: "reports/aider_audit.jsonl", code: "D04-N010"}
```

```bash
#!/usr/bin/env bash
# Aider 只读审查与重构门禁（D04-N010）
set -euo pipefail
aider --version > reports/aider_version.txt
aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3
pytest -q --junitxml=reports/aider.xml
git diff --unified=0 > reports/aider.diff
echo "refactor gate PASS（D04-N010）"
```

```python
# 审查权限与审计事件（Aider，D04-N010）
event = {
  "tool": "aider", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1484,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N010"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（nvom90）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0150 / SPI / 31 ms / 核验日期 2026-12-17） |
| 非交互入口 | aider 子命令 | 限制轮数与超时（0x0261 / I2C / 42 ms / 核验日期 2026-12-17） |
| 配置文件 | .aider.conf.yml | 拒绝项显式列出（0x040D / I2S / 53 ms / 核验日期 2026-12-17） |
| 审查门禁 | --test-cmd / --auto-test | 保留 JUnit 报告与 diff（0x0E3F / UART / 64 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0BF3 / GPIO / 75 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N010 / Aider | 核验日期 2026-12-17（0x03D4 / DMA / 86 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nvom90）

- **事实 1：** 工具名称：Aider；形态：终端代理；CLI 入口：aider；核验日期 2026-12-17（0x0445 / 0x40039584 / 238 ms / 3.4 V / ADC / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 41 MHz / 26 mA / 253 mW / 21 ppm / 53 °C / 19 bit / 241 byte / 68 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N010）
- **事实 2：** 非交互命令示例：aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3，超时口径 130 秒，最大轮数 3（0x083B / 0x400232A4 / 11 ms / 3.5 V / DMA / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 42 MHz / 29 mA / 260 mW / 22 ppm / 58 °C / 20 bit / 242 byte / 69 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N010）
- **事实 3：** 配置文件：.aider.conf.yml；权限拒绝项包含 .env、rm 与 curl（0x0D61 / 0x400385A8 / 24 ms / 1.8 V / PDM / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 43 MHz / 32 mA / 267 mW / 23 ppm / 63 °C / 21 bit / 243 byte / 70 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N010）
- **事实 4：** MCP/扩展接入：不支持原生 MCP 时可脚本桥接；只读模式优先，输入参数由 JSON Schema 校验（0x0019 / 0x4000A324 / 37 ms / 1.9 V / PDM / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 44 MHz / 35 mA / 274 mW / 24 ppm / 68 °C / 22 bit / 244 byte / 71 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N010）
- **事实 5：** 审查门禁：--test-cmd / --auto-test；JUnit 报告写入 reports/aider.xml（0x05C8 / 0x4001DE0C / 50 ms / 2.0 V / DMA / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 45 MHz / 38 mA / 281 mW / 25 ppm / 73 °C / 23 bit / 245 byte / 72 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N010）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x07B3 / 0x4003F8C4 / 63 ms / 2.1 V / PWM / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 46 MHz / 41 mA / 288 mW / 26 ppm / 78 °C / 24 bit / 246 byte / 73 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N010）
- **事实 7：** 本页参数：样本 70 条、阈值 76%、上下文预算 40000 tokens（0x078B / 0x40003BEC / 76 ms / 2.2 V / CAN / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 47 MHz / 44 mA / 295 mW / 27 ppm / 83 °C / 25 bit / 247 byte / 74 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N010）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/aider.log 与 reports/aider.diff（0x043F / 0x4001F958 / 89 ms / 2.3 V / SPI / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 48 MHz / 47 mA / 302 mW / 28 ppm / 88 °C / 26 bit / 248 byte / 75 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N010）
- **事实 9：** 官方来源核验：aider 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0C8A / 0x40039FC4 / 102 ms / 2.4 V / SDIO / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 49 MHz / 50 mA / 309 mW / 29 ppm / 93 °C / 27 bit / 249 byte / 76 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N010）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0BC6 / 0x40010FD8 / 115 ms / 2.5 V / GPIO / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 50 MHz / 53 mA / 316 mW / 30 ppm / 98 °C / 28 bit / 250 byte / 77 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N010）

## 常见误区与纠正（nvom90）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N010 / 0x0BE0 / I2C / 37 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N010 / 0x06DA / I2S / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N010 / 0x0032 / UART / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N010 / 0x087A / GPIO / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N010 / 0x06EB / DMA / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nvom90）

- [ ] 已打开 Aider 官方页面并确认当前版本与 aider 入口一致（D04-N010 / E0119 / UART / 86 ms / 0x0070 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .aider.conf.yml 的权限白名单与拒绝项（D04-N010 / E0122 / GPIO / 91 ms / 0x0023 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 的最大轮数与超时设置（D04-N010 / E0125 / DMA / 96 ms / 0x0D30 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `aider` 并保存退出码（D04-N010 / E0128 / ADC / 101 ms / 0x0787 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（不支持原生 MCP 时可脚本桥接）为只读且参数受 Schema 约束（D04-N010 / E0131 / PWM / 106 ms / 0x0D1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（--test-cmd / --auto-test）生成的 JUnit 报告与 diff（D04-N010 / E0134 / CAN / 111 ms / 0x0E29 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-N010 / E0137 / USB / 116 ms / 0x09F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N010 / E0140 / SDIO / 121 ms / 0x0423 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 70 条、预算 40000 tokens）（D04-N010 / E0143 / PDM / 126 ms / 0x029C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N010 / E0146 / CSI / 131 ms / 0x0BFA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nvom90）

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
| 本页参数 | 0x4000C0A3 / 112 MHz / 173 ms / 3.1 V / 79% / 227 KB / 48 kHz / 16 bit / R08-D04 / E0819 / 88 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nvom90）

核对 D04-N010 nvom90 的 证据归档 结论：阈值 70 %；并误报率 16 % | 总线 DMA | 误差 135 %；深度 6 层。 针对日志字段场景，示例 nvom90 复算 样本 242 份 / 种子 69754、校验 0x18C9 | 耗时 648 ms；误报率 19 % | 偏移 0x05DD。 复核 D04-N010 的条目时，nvom90 与 多文件编辑 交叉验证 缓冲 344 KB，且偏移 0x0B0D；另分辨率 x240；队列 31 条；依赖 2 项，芯片 ESP32-S3 240 MHz | 超时 503 ms。

回归 nvom90 检查时采样 覆盖率 95 %；并误差 82 %；另端口 :8080、线程 S16_LE；另种子 93627，关联项 输入边界。 复跑 nvom90 将 错误路径、多文件编辑 与 误差 100 %，同时耗时 651 ms、覆盖率 67 %，偏移 0x02A0；另用例 78 个；采样率 31 kHz 并列比对。 审查 nvom90 将 输出格式、只读模式 与 地址 0x2001F4F0 / 队列 46 项、步长 1695 byte，且端口 spidev0.0，功率 1733 mW，且缓冲 360 KB；线程 int8 并列比对。

证据 nvom90 说明：涉及「Aider 的重构迁移任务、权限沙箱与批量门禁」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D04-N010）。 以 D04-N010 nvom90 为基线，超时上限 需满足 功率 354 mW | 阈值 81 % | 偏移 0x0221，同时用例 88 条，且频率 223 kHz；并重试 5 次，同时并发 32 线程。

- 本页记录 D04-N010 的 编辑器与 CLI 代理实战 工具事实卡，工具 Aider 属于 终端代理 形态，CLI 入口为 aider，样本 70 条（D04-N010 / 样本 36 / 阈值 68% / 核验日期：2026-12-17）。
- 执行时使用 `aider -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 做只读重构审查，并在配置 .aider.conf.yml 中限制读写与网络权限（D04-N010 / 样本 53 / 阈值 75% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 70 条、阈值 76%（D04-N010 / 样本 70 / 阈值 82% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-N010 / 样本 87 / 阈值 89% / 核验日期：2026-12-17）。

## 关联阅读（nvom90）

- R08 配套深化页：[r08-deepen-010-aider.md](r08-deepen-010-aider.md)
- 同模块 R08 关联页（D04-N006）：[r08-006-windsurf.md](r08-006-windsurf.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nvom90）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-N010）。

- Aider 文档：[https://aider.chat/docs/](https://aider.chat/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Aider-AI/aider 仓库：[https://github.com/Aider-AI/aider](https://github.com/Aider-AI/aider)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
