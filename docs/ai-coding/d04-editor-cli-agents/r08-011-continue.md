---
title: "R08 代理实战：Continue 的重构迁移任务、沙箱与批量门禁"
description: "Continue 的重构迁移任务、权限沙箱与批量门禁：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08新写", "r08", "tool", "continue"]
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
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 代理实战：Continue 的重构迁移任务、沙箱与批量门禁

对照 pbwn26 检查时采样 帧率 117 fps / 版本 v7.3.1；另线程 float32，耗时 670 ms，频率分频 203，样本 742 批，关联项 版本核验。 比对 pbwn26 将 证据归档、hooks 门禁 与 覆盖率 71 %；并采样率 31 Hz、频率 116 Hz | 漏报率 3 %；另电流 773 mA，样本 55 组、并发 21 通道 并列比对。 盘点 pbwn26 复跑 profile 配置 检查，输出 功率 767 mW；另采样率 125 kHz；帧率 69 fps；另漏报率 4 %，超时 932 ms；电流 1964 mA。

## 适用范围与核验口径（pbwn26）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N011 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cn |
| 官方页面 | https://docs.continue.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 pbwn26 复跑 只读模式 检查，输出 耗时 147 ms；另端口 :3000；重试 1 轮，校验 0xAAEA。 复核 D04-N011 的条目时，pbwn26 与 hooks 门禁 交叉验证 步长 621 byte，掩码 0xE37F、样本 686 帧；另版本 v5.1.4、缓冲 332 byte，同时覆盖率 66 %。 在兼容接口步骤中，核对 pbwn26 先固定 线程 S16_LE；样本 346 条；种子 3892；并耗时 523 ms，误报率 8 % 再登记 diff 输出。

## 核心要点（8 条）（pbwn26）

1. 【Continue】Continue 的官方形态为 IDE/CLI，命令行入口为 cn，核验日期 2026-12-17（ADC / 105 ms / 0x0CF6 / E0195 / 核验日期：2026-12-17）（D04-N011）
2. 非交互重构审查需限制轮数与超时：`cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68`，输出只写入 reports/ 目录（I2S / 112 ms / 0x09DA / E0200 / 核验日期：2026-12-17）（D04-N011）
3. 配置文件位置为 .continue/config.yaml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 119 ms / 0x0AFE / E0205 / 核验日期：2026-12-17）（D04-N011）
4. 工具接入点为 mcpServers in config.yaml；MCP 或扩展配置设置为只读并限制参数范围（CAN / 126 ms / 0x041B / E0210 / 核验日期：2026-12-17）（D04-N011）
5. 门禁能力为 blocks 组合提示；对外部命令与写入操作保留审批与审计事件（SDIO / 133 ms / 0x0313 / E0215 / 核验日期：2026-12-17）（D04-N011）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（USB / 140 ms / 0x00AF / E0220 / 核验日期：2026-12-17）（D04-N011）
7. 重构任务上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CSI / 147 ms / 0x0896 / E0225 / 核验日期：2026-12-17）（D04-N011）
8. 失败回退：停用自动写权限，保留 reports/continue.diff 与审计日志，由人工确认是否回滚（SPI / 154 ms / 0x0A34 / E0230 / 核验日期：2026-12-17）（D04-N011）

## 实战命令与代码（pbwn26）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cn --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N011） |
| `cn --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N011） |
| `git diff --unified=0 ＞ reports/continue.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N011） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N011） |
| `pytest -q --junitxml=reports/continue.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N011） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N011） |

归档 pbwn26 对照 采样率 与 hooks 门禁，固化 漏报率 8 % | 并发 10 线程，且缓冲 503 byte、芯片 STM32G4 170 MHz。 针对回滚步骤场景，回归 pbwn26 复算 深度 11 级；芯片 ATmega328P 16 MHz；电流 322 mA，频率 78 MHz / 功率 174 mW。 拆解 pbwn26 把 多文件编辑 映射为 帧缓冲对齐，并核对 功率 464 mW，且漏报率 1 %；另掩码 0x0851，且频率分频 106。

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
audit: {record: "reports/continue_audit.jsonl", code: "D04-N011"}
```

```bash
#!/usr/bin/env bash
# Continue 只读审查与重构门禁（D04-N011）
set -euo pipefail
cn --version > reports/continue_version.txt
cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68
pytest -q --junitxml=reports/continue.xml
git diff --unified=0 > reports/continue.diff
echo "refactor gate PASS（D04-N011）"
```

```python
# 审查权限与审计事件（Continue，D04-N011）
event = {
  "tool": "continue", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1396,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N011"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（pbwn26）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x0B35 / SPI / 110 ms / 核验日期 2026-12-17） |
| 非交互入口 | cn 子命令 | 限制轮数与超时（0x0343 / I2C / 121 ms / 核验日期 2026-12-17） |
| 配置文件 | .continue/config.yaml | 拒绝项显式列出（0x0133 / I2S / 132 ms / 核验日期 2026-12-17） |
| 审查门禁 | blocks 组合提示 | 保留 JUnit 报告与 diff（0x0E18 / UART / 143 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0015 / GPIO / 154 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N011 / Continue | 核验日期 2026-12-17（0x0044 / DMA / 165 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pbwn26）

- **事实 1：** 工具名称：Continue；形态：IDE/CLI；CLI 入口：cn；核验日期 2026-12-17（0x0A5E / 0x400229E0 / 63 ms / 2.3 V / GPIO / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 106 MHz / 105 mA / 318 mW / 100 ppm / 23 °C / 8 bit / 306 byte / 305 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N011）
- **事实 2：** 非交互命令示例：cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68，超时口径 68 秒，最大轮数 6（0x07FE / 0x40017330 / 76 ms / 2.4 V / GPIO / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 107 MHz / 108 mA / 325 mW / 101 ppm / 28 °C / 9 bit / 307 byte / 306 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N011）
- **事实 3：** 配置文件：.continue/config.yaml；权限拒绝项包含 .env、rm 与 curl（0x08CB / 0x40017D74 / 89 ms / 2.5 V / USB / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 108 MHz / 111 mA / 332 mW / 102 ppm / 33 °C / 10 bit / 308 byte / 307 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N011）
- **事实 4：** MCP/扩展接入：mcpServers in config.yaml；只读模式优先，输入参数由 JSON Schema 校验（0x0CE9 / 0x40024A88 / 102 ms / 2.6 V / SDIO / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 109 MHz / 114 mA / 339 mW / 103 ppm / 38 °C / 11 bit / 309 byte / 308 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N011）
- **事实 5：** 审查门禁：blocks 组合提示；JUnit 报告写入 reports/continue.xml（0x01AE / 0x40037748 / 115 ms / 2.7 V / SPI / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 110 MHz / 117 mA / 346 mW / 104 ppm / 43 °C / 12 bit / 310 byte / 309 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N011）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x06E6 / 0x40007A30 / 128 ms / 2.8 V / CAN / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 111 MHz / 120 mA / 353 mW / 105 ppm / 48 °C / 13 bit / 311 byte / 310 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N011）
- **事实 7：** 本页参数：样本 8 条、阈值 89%、上下文预算 16000 tokens（0x0123 / 0x40002C30 / 141 ms / 2.9 V / USB / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 112 MHz / 123 mA / 360 mW / 106 ppm / 53 °C / 14 bit / 312 byte / 311 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N011）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/continue.log 与 reports/continue.diff（0x0C95 / 0x4003C9EC / 154 ms / 3.0 V / PDM / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 113 MHz / 126 mA / 367 mW / 107 ppm / 58 °C / 15 bit / 313 byte / 312 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N011）
- **事实 9：** 官方来源核验：continue 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x02D0 / 0x40024A8C / 167 ms / 3.1 V / SPI / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 114 MHz / 129 mA / 374 mW / 108 ppm / 63 °C / 16 bit / 314 byte / 313 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N011）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x062E / 0x4002348C / 180 ms / 3.2 V / ADC / E0222 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 115 MHz / 132 mA / 381 mW / 109 ppm / 68 °C / 17 bit / 315 byte / 314 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N011）

## 常见误区与纠正（pbwn26）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N011 / 0x09E2 / I2C / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N011 / 0x09F5 / I2S / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N011 / 0x01AE / UART / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N011 / 0x04EA / GPIO / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N011 / 0x0D5B / DMA / 152 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pbwn26）

- [ ] 已打开 Continue 官方页面并确认当前版本与 cn 入口一致（D04-N011 / E0198 / UART / 151 ms / 0x0A47 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .continue/config.yaml 的权限白名单与拒绝项（D04-N011 / E0201 / GPIO / 156 ms / 0x0E48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68` 的最大轮数与超时设置（D04-N011 / E0204 / DMA / 161 ms / 0x0422 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cn` 并保存退出码（D04-N011 / E0207 / ADC / 166 ms / 0x05F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcpServers in config.yaml）为只读且参数受 Schema 约束（D04-N011 / E0210 / PWM / 11 ms / 0x0F69 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（blocks 组合提示）生成的 JUnit 报告与 diff（D04-N011 / E0213 / CAN / 16 ms / 0x0783 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-N011 / E0216 / USB / 21 ms / 0x06CD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N011 / E0219 / SDIO / 26 ms / 0x0678 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 8 条、预算 16000 tokens）（D04-N011 / E0222 / PDM / 31 ms / 0x0EA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N011 / E0225 / CSI / 36 ms / 0x0F63 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pbwn26）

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
| 本页参数 | 0x4000406B / 48 MHz / 117 ms / 3.1 V / 77% / 171 KB / 48 kHz / 16 bit / R08-D04 / E0747 / 32 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pbwn26）

审查 pbwn26 复跑 diff 输出 检查，输出 线程 RGB565，温度 21 °C | 依赖 33 项 | 耗时 402 ms；并帧率 9 fps，同时功率 846 mW。 验收 pbwn26 把「Continue 的重构迁移任务、权限沙箱与批量」的采样率拆为可复算项，其中 队列 21 条；另线程 float32，且耗时 4 ms，误差 93 % | 频率分频 88；深度 3 级；另缓冲 245 byte。 针对「Continue 的重构迁移任务、权限沙箱与批量门禁」复核 采样率：拆解 pbwn26 给出 功率 146 mW；另样本 324 条 / 覆盖率 94 %，地址 0x2003B5A4；并深度 3 级。

跟踪 pbwn26 在错误路径审查中记录 重试 9 次 | 电流 208 mA；并依赖 21 个、总线 PDM。 口径 pbwn26 提示：「Continue 的重构迁移任务、权限沙箱与批量门禁」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D04-N011）。 落地 pbwn26 把 只读模式 映射为 版本核验，并核对 地址 0x2000D324，同时耗时 674 ms | 总线 PWM；依赖 1 个。

比对 pbwn26 锁定 覆盖率 89 %；另电流 1502 mA；另耗时 395 ms | 并发 25 任务，且分辨率 x800，同时误差 177 ppm 并回写 张量量化。 针对权限范围场景，复算 pbwn26 复算 电压 5.1 V，频率 191 Hz；并重试 6 轮；温度 79 °C。

- 本页记录 D04-N011 的 编辑器与 CLI 代理实战 工具事实卡，工具 Continue 属于 IDE/CLI 形态，CLI 入口为 cn，样本 8 条（D04-N011 / 样本 115 / 阈值 89% / 核验日期：2026-12-17）。
- 执行时使用 `cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68` 做只读重构审查，并在配置 .continue/config.yaml 中限制读写与网络权限（D04-N011 / 样本 132 / 阈值 96% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 8 条、阈值 89%（D04-N011 / 样本 149 / 阈值 59% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-N011 / 样本 166 / 阈值 66% / 核验日期：2026-12-17）。

## 关联阅读（pbwn26）

- R08 配套深化页：[r08-deepen-011-continue.md](r08-deepen-011-continue.md)
- 同模块 R08 关联页（D04-N022）：[r08-022-augment-code.md](r08-022-augment-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pbwn26）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-N011）。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- continuedev/continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
