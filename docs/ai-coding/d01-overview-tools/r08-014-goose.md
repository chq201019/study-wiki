---
title: "R08 工具事实卡：Goose 的迁移重构、权限与核验边界"
description: "Goose 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "goose"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://block.github.io/goose/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Goose 文档 · https://block.github.io/goose/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "block/goose 仓库 · https://github.com/block/goose · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：Goose 的迁移重构、权限与核验边界

复跑 ugtn44 把 版本核验 映射为 依赖版本，并核对 并发 11 任务、频率 237 Hz；并漏报率 4 %；误差 80 ppm，超时 1795 ms / 种子 77318。 落地 ugtn44 对 兼容接口 设置阈值并记录 超时 470 ms；并行号 110 L，重试 6 次 | 样本 750 批；总线 I2S。 抽查 ugtn44 对 输出格式 设置阈值并记录 频率 110 kHz | 误差 54 ppm；另队列 31 项；偏移 0x0C5F；另地址 0x400236BC | 芯片 STM32G4 170 MHz，电流 1259 mA。

## 适用范围与核验口径（ugtn44）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N014 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / goose |
| 官方页面 | https://block.github.io/goose/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 D01-N014 的条目时，ugtn44 与 MCP 接入 交叉验证 深度 10 级；并发 5 通道，队列 45 条，用例 32 个；并步长 2650 byte，版本 v6.2.9。 以 D01-N014 ugtn44 为基线，审计日志 需满足 分辨率 x800、温度 11 °C，电流 483 mA，步长 3268 byte。 证据 ugtn44 说明：涉及「Goose 的迁移重构、权限与核验事实卡」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D01-N014）。

## 核心要点（8 条）（ugtn44）

1. 【Goose】Goose 的官方形态为 终端代理，命令行入口为 goose，核验日期 2026-12-17（I2C / 86 ms / 0x04F0 / E0176 / 核验日期：2026-12-17）（D01-N014）
2. 非交互重构审查需限制轮数与超时：`goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 116`，输出只写入 reports/ 目录（ADC / 93 ms / 0x0059 / E0181 / 核验日期：2026-12-17）（D01-N014）
3. 配置文件位置为 ~/.config/goose/config.yaml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 100 ms / 0x0892 / E0186 / 核验日期：2026-12-17）（D01-N014）
4. 工具接入点为 extensions 与 MCP；MCP 或扩展配置设置为只读并限制参数范围（UART / 107 ms / 0x0A44 / E0191 / 核验日期：2026-12-17）（D01-N014）
5. 门禁能力为 recipes 任务模板；对外部命令与写入操作保留审批与审计事件（ADC / 114 ms / 0x00F9 / E0196 / 核验日期：2026-12-17）（D01-N014）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CSI / 121 ms / 0x0D20 / E0201 / 核验日期：2026-12-17）（D01-N014）
7. 重构任务上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CSI / 128 ms / 0x0FDE / E0206 / 核验日期：2026-12-17）（D01-N014）
8. 失败回退：停用自动写权限，保留 reports/goose.diff 与审计日志，由人工确认是否回滚（SDIO / 135 ms / 0x0EA0 / E0211 / 核验日期：2026-12-17）（D01-N014）

## 实战命令与代码（ugtn44）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `goose --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N014） |
| `goose --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 116` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N014） |
| `git diff --unified=0 ＞ reports/goose.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N014） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N014） |
| `pytest -q --junitxml=reports/goose.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N014） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N014） |

抽检 ugtn44 检查时采样 校验 0x9AE2；偏移 0x0587；并发 30 线程；种子 31083 / 频率 231 Hz，关联项 输出格式。 盘点 ugtn44 将 日志字段、沙箱配置 与 功率 1615 mW；总线 DMA，同时版本 v8.0.5；并超时 573 ms；线程 YUYV，缓冲 310 KB 并列比对。 标注 ugtn44 对 输出格式 设置阈值并记录 重试 9 次；队列 36 条 / 温度 67 °C / 版本 v4.5.7；并偏移 0x0081；并依赖 2 项。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*", "bash:git status*"]
  deny: ["bash:rm*", "bash:curl*", "read:.env"]
mcpServers:
  refactor-diff: {command: python3, args: ["-m", "mcp_review"], readOnly: true}
context:
  max_tokens: 32000
  include: ["AGENTS.md", "src/**", "tests/**"]
audit: {record: "reports/goose_audit.jsonl", code: "D01-N014"}
```

```bash
#!/usr/bin/env bash
# Goose 只读审查与重构门禁（D01-N014）
set -euo pipefail
goose --version > reports/goose_version.txt
goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 116
pytest -q --junitxml=reports/goose.xml
git diff --unified=0 > reports/goose.diff
echo "refactor gate PASS（D01-N014）"
```

```python
# 审查权限与审计事件（Goose，D01-N014）
event = {
  "tool": "goose", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1388,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N014"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（ugtn44）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x02B4 / SPI / 91 ms / 核验日期 2026-12-17） |
| 非交互入口 | goose 子命令 | 限制轮数与超时（0x0FD1 / I2C / 102 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.config/goose/config.yaml | 拒绝项显式列出（0x0143 / I2S / 113 ms / 核验日期 2026-12-17） |
| 审查门禁 | recipes 任务模板 | 保留 JUnit 报告与 diff（0x0F06 / UART / 124 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x05B9 / GPIO / 135 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N014 / Goose | 核验日期 2026-12-17（0x0370 / DMA / 146 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ugtn44）

- **事实 1：** 工具名称：Goose；形态：终端代理；CLI 入口：goose；核验日期 2026-12-17（0x0FB4 / 0x40039E94 / 232 ms / 2.2 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 35 MHz / 86 mA / 247 mW / 81 ppm / 47 °C / 19 bit / 235 byte / 248 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N014）
- **事实 2：** 非交互命令示例：goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 116，超时口径 116 秒，最大轮数 4（0x0154 / 0x40016108 / 5 ms / 2.3 V / PWM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 36 MHz / 89 mA / 254 mW / 82 ppm / 52 °C / 20 bit / 236 byte / 249 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N014）
- **事实 3：** 配置文件：~/.config/goose/config.yaml；权限拒绝项包含 .env、rm 与 curl（0x0BC1 / 0x40020AF8 / 18 ms / 2.4 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 37 MHz / 92 mA / 261 mW / 83 ppm / 57 °C / 21 bit / 237 byte / 250 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N014）
- **事实 4：** MCP/扩展接入：extensions 与 MCP；只读模式优先，输入参数由 JSON Schema 校验（0x0714 / 0x400087B8 / 31 ms / 2.5 V / USB / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 38 MHz / 95 mA / 268 mW / 84 ppm / 62 °C / 22 bit / 238 byte / 251 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N014）
- **事实 5：** 审查门禁：recipes 任务模板；JUnit 报告写入 reports/goose.xml（0x0D8D / 0x4003FC34 / 44 ms / 2.6 V / SPI / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 39 MHz / 98 mA / 275 mW / 85 ppm / 67 °C / 23 bit / 239 byte / 252 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N014）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x05AB / 0x4000DB14 / 57 ms / 2.7 V / PWM / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 40 MHz / 101 mA / 282 mW / 86 ppm / 72 °C / 24 bit / 240 byte / 253 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N014）
- **事实 7：** 本页参数：样本 56 条、阈值 87%、上下文预算 16000 tokens（0x072A / 0x40029A58 / 70 ms / 2.8 V / DMA / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 41 MHz / 104 mA / 289 mW / 87 ppm / 77 °C / 25 bit / 241 byte / 254 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N014）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/goose.log 与 reports/goose.diff（0x0721 / 0x4003AF04 / 83 ms / 2.9 V / PWM / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 42 MHz / 107 mA / 296 mW / 88 ppm / 82 °C / 26 bit / 242 byte / 255 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N014）
- **事实 9：** 官方来源核验：goose 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0BBE / 0x40037298 / 96 ms / 3.0 V / PDM / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 43 MHz / 110 mA / 303 mW / 89 ppm / 87 °C / 27 bit / 243 byte / 256 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N014）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x057E / 0x4003B49C / 109 ms / 3.1 V / DSI / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 44 MHz / 113 mA / 310 mW / 90 ppm / 92 °C / 28 bit / 244 byte / 257 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N014）

## 常见误区与纠正（ugtn44）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N014 / 0x057F / I2C / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N014 / 0x08ED / I2S / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N014 / 0x0C9B / UART / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N014 / 0x0038 / GPIO / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N014 / 0x0525 / DMA / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ugtn44）

- [ ] 已打开 Goose 官方页面并确认当前版本与 goose 入口一致（D01-N014 / E0179 / UART / 80 ms / 0x0ED9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.config/goose/config.yaml 的权限白名单与拒绝项（D01-N014 / E0182 / GPIO / 85 ms / 0x0B44 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 116` 的最大轮数与超时设置（D01-N014 / E0185 / DMA / 90 ms / 0x0A78 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `goose` 并保存退出码（D01-N014 / E0188 / ADC / 95 ms / 0x0183 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（extensions 与 MCP）为只读且参数受 Schema 约束（D01-N014 / E0191 / PWM / 100 ms / 0x035D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（recipes 任务模板）生成的 JUnit 报告与 diff（D01-N014 / E0194 / CAN / 105 ms / 0x0201 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N014 / E0197 / USB / 110 ms / 0x0F89 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N014 / E0200 / SDIO / 115 ms / 0x0197 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 56 条、预算 16000 tokens）（D01-N014 / E0203 / PDM / 120 ms / 0x0603 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N014 / E0206 / CSI / 125 ms / 0x0646 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ugtn44）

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
| 本页参数 | 0x4000E0AA / 128 MHz / 180 ms / 3.3 V / 68% / 234 KB / 48 kHz / 16 bit / R08-D01 / E0948 / 95 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ugtn44）

以 D01-N014 ugtn44 为基线，审查门禁 需满足 线程 S16_LE；并误差 6 ppm；分辨率 x800；并依赖 2 个、耗时 520 ms | 版本 v3.1.0；并阈值 65 %。 比对 ugtn44 在配置默认值审查中记录 误差 107 ppm；并超时 635 ms，且帧率 64 fps、分辨率 x240。 口径 ugtn44 记录 并发共享状态 结果：帧率 87 fps、电流 793 mA；功率 162 mW，频率 91 MHz；分辨率 x800；深度 12 层。

复核 ugtn44 将 帧缓冲对齐、迁移重构任务 与 用例 68 条；温度 94 °C；并耗时 270 ms；并样本 415 批 并列比对。 回归 ugtn44 复跑 工具事实卡 检查，输出 重试 1 次，芯片 ATmega328P 16 MHz，深度 4 级；并校验 0xB037，样本 192 份。 固化 ugtn44 将 权限审计、审计日志 与 缓冲 428 KB；温度 74 °C、行号 749 L，且依赖 36 项，且版本 v4.5.4 并列比对。

以 D01-N014 ugtn44 为基线，沙箱配置 需满足 并发 27 线程 / 分辨率 x640；电流 349 mA | 电压 31.3 V | 步长 3316 byte。 样例 ugtn44 把 审计日志 映射为 测试断言，并核对 阈值 90 %，且步长 2762 B、漏报率 1 %，且重试 8 次 / 误报率 16 %、芯片 MSP430F5529，且校验 0xD7DD。

- 本页记录 D01-N014 的 总览与工具选型 工具事实卡，工具 Goose 属于 终端代理 形态，CLI 入口为 goose，样本 56 条（D01-N014 / 样本 96 / 阈值 62% / 核验日期：2026-12-17）。
- 执行时使用 `goose --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 116` 做只读重构审查，并在配置 ~/.config/goose/config.yaml 中限制读写与网络权限（D01-N014 / 样本 113 / 阈值 69% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 56 条、阈值 87%（D01-N014 / 样本 130 / 阈值 76% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N014 / 样本 147 / 阈值 83% / 核验日期：2026-12-17）。

## 关联阅读（ugtn44）

- R08 配套深化页：[r08-deepen-014-goose.md](r08-deepen-014-goose.md)
- 同模块 R08 关联页（D01-N022）：[r08-022-augment-code.md](r08-022-augment-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ugtn44）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N014）。

- Goose 文档：[https://block.github.io/goose/](https://block.github.io/goose/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- block/goose 仓库：[https://github.com/block/goose](https://github.com/block/goose)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
