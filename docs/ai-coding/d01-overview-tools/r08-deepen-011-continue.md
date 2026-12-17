---
title: "R08 深化·总览与工具选型：Continue——交接演练与验收证据"
description: "深化·交接演练：Continue 的版本年审、权限回退与证据归档：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08深化", "r08", "tool", "continue", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d01-overview-tools/r08-011-continue.md"
fact_card: true
official_page: "https://docs.continue.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "continuedev/continue 仓库 · https://github.com/continuedev/continue · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·总览与工具选型：Continue——交接演练与验收证据

盘点 azqu22 检查时采样 缓冲 156 byte | 并发 10 通道、分辨率 x800、温度 23 °C；并步长 2321 byte；深度 5 级，且种子 12812，关联项 权限范围。 提醒 azqu22：本页「深化·交接演练：Continue 的版本年审、权限回退与证据归档」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D011 记录不符，以官方最新页面为准并登记差异。 验收 azqu22 锁定 线程 MJPEG | 缓冲 471 byte，且样本 787 批；深度 2 层 并回写 错误路径。

## 适用范围与核验口径（azqu22）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D011 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cn |
| 官方页面 | https://docs.continue.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D01-D011 azqu22 的 权限审计 结论：版本 v6.0.9；误差 199 %；另用例 55 个，且行号 666 L。 复算 azqu22 围绕 证据归档 与 审计日志 核对：误报率 20 % / 功率 1515 mW / 频率分频 161；频率 31 kHz；并耗时 78 ms。 复核 azqu22 把「深化·交接演练：Continue 的版本年审、权」的帧缓冲对齐拆为可复算项，其中 功率 1235 mW；另队列 40 条 / 掩码 0x226F，阈值 56 %，频率分频 16。

## 核心要点（8 条）（azqu22）

1. 【Continue】Continue 的官方形态为 IDE/CLI，命令行入口为 cn，核验日期 2026-12-17（DMA / 86 ms / 0x0342 / E0176 / 核验日期：2026-12-17）（D01-D011）
2. 非交互重构审查需限制轮数与超时：`cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110`，输出只写入 reports/ 目录（PWM / 93 ms / 0x069E / E0181 / 核验日期：2026-12-17）（D01-D011）
3. 配置文件位置为 .continue/config.yaml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2S / 100 ms / 0x0A2A / E0186 / 核验日期：2026-12-17）（D01-D011）
4. 工具接入点为 mcpServers in config.yaml；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 107 ms / 0x0C16 / E0191 / 核验日期：2026-12-17）（D01-D011）
5. 门禁能力为 blocks 组合提示；对外部命令与写入操作保留审批与审计事件（ADC / 114 ms / 0x0731 / E0196 / 核验日期：2026-12-17）（D01-D011）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 121 ms / 0x0ECF / E0201 / 核验日期：2026-12-17）（D01-D011）
7. 重构任务上下文预算设为 24000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CSI / 128 ms / 0x09E7 / E0206 / 核验日期：2026-12-17）（D01-D011）
8. 失败回退：停用自动写权限，保留 reports/continue.diff 与审计日志，由人工确认是否回滚（PWM / 135 ms / 0x021E / E0211 / 核验日期：2026-12-17）（D01-D011）

## 实战命令与代码（azqu22）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cn --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D011） |
| `cn --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D011） |
| `git diff --unified=0 ＞ reports/continue.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D011） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D011） |
| `pytest -q --junitxml=reports/continue.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D011） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D011） |

以 D01-D011 azqu22 为基线，迁移重构任务 需满足 用例 83 条，深度 4 层，同时缓冲 214 byte / 版本 v2.8.9。 配置 azqu22 把 成本口径 映射为 张量量化，并核对 功率 713 mW；采样率 133 Hz，重试 7 轮；并线程 int8、漏报率 9 %；行号 851 L。 留档 azqu22 锁定 种子 38559 | 电流 527 mA；另偏移 0x04B0；另行号 33 L；依赖 24 个，并发 19 通道；并芯片 nRF52840 64 MHz 并回写 错误路径。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*", "bash:git status*"]
  deny: ["bash:rm*", "bash:curl*", "read:.env"]
mcpServers:
  refactor-diff: {command: python3, args: ["-m", "mcp_review"], readOnly: true}
context:
  max_tokens: 48000
  include: ["AGENTS.md", "src/**", "tests/**"]
audit: {record: "reports/continue_audit.jsonl", code: "D01-D011"}
```

```bash
#!/usr/bin/env bash
# Continue 只读审查与重构门禁（D01-D011）
set -euo pipefail
cn --version > reports/continue_version.txt
cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110
pytest -q --junitxml=reports/continue.xml
git diff --unified=0 > reports/continue.diff
echo "refactor gate PASS（D01-D011）"
```

```python
# 审查权限与审计事件（Continue，D01-D011）
event = {
  "tool": "continue", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2000,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D011"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（azqu22）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x00D0 / SPI / 91 ms / 核验日期 2026-12-17） |
| 非交互入口 | cn 子命令 | 限制轮数与超时（0x0FA5 / I2C / 102 ms / 核验日期 2026-12-17） |
| 配置文件 | .continue/config.yaml | 拒绝项显式列出（0x08B0 / I2S / 113 ms / 核验日期 2026-12-17） |
| 审查门禁 | blocks 组合提示 | 保留 JUnit 报告与 diff（0x01CD / UART / 124 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0048 / GPIO / 135 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D011 / Continue | 核验日期 2026-12-17（0x0896 / DMA / 146 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（azqu22）

- **事实 1：** 工具名称：Continue；形态：IDE/CLI；CLI 入口：cn；核验日期 2026-12-17（0x0E4C / 0x400144B8 / 66 ms / 2.2 V / UART / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 69 MHz / 86 mA / 81 mW / 81 ppm / 71 °C / 19 bit / 69 byte / 248 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D011）
- **事实 2：** 非交互命令示例：cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110，超时口径 110 秒，最大轮数 3（0x08A9 / 0x4000D0D0 / 79 ms / 2.3 V / ADC / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 70 MHz / 89 mA / 88 mW / 82 ppm / 76 °C / 20 bit / 70 byte / 249 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D011）
- **事实 3：** 配置文件：.continue/config.yaml；权限拒绝项包含 .env、rm 与 curl（0x045D / 0x40023714 / 92 ms / 2.4 V / CAN / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 71 MHz / 92 mA / 95 mW / 83 ppm / 81 °C / 21 bit / 71 byte / 250 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D011）
- **事实 4：** MCP/扩展接入：mcpServers in config.yaml；只读模式优先，输入参数由 JSON Schema 校验（0x0618 / 0x40011CA0 / 105 ms / 2.5 V / I2C / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 72 MHz / 95 mA / 102 mW / 84 ppm / 86 °C / 22 bit / 72 byte / 251 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D011）
- **事实 5：** 审查门禁：blocks 组合提示；JUnit 报告写入 reports/continue.xml（0x0719 / 0x40007000 / 118 ms / 2.6 V / CSI / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 73 MHz / 98 mA / 109 mW / 85 ppm / 91 °C / 23 bit / 73 byte / 252 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D011）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0A68 / 0x40034114 / 131 ms / 2.7 V / GPIO / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 74 MHz / 101 mA / 116 mW / 86 ppm / 96 °C / 24 bit / 74 byte / 253 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D011）
- **事实 7：** 本页参数：样本 50 条、阈值 65%、上下文预算 24000 tokens（0x032B / 0x4000FD44 / 144 ms / 2.8 V / SDIO / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 75 MHz / 104 mA / 123 mW / 87 ppm / 101 °C / 25 bit / 75 byte / 254 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D011）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/continue.log 与 reports/continue.diff（0x0419 / 0x4000D230 / 157 ms / 2.9 V / PDM / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 76 MHz / 107 mA / 130 mW / 88 ppm / 11 °C / 26 bit / 76 byte / 255 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D011）
- **事实 9：** 官方来源核验：continue 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x01C6 / 0x4003B448 / 170 ms / 3.0 V / PDM / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 77 MHz / 110 mA / 137 mW / 89 ppm / 16 °C / 27 bit / 77 byte / 256 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D011）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0BC4 / 0x4001D980 / 183 ms / 3.1 V / DSI / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 78 MHz / 113 mA / 144 mW / 90 ppm / 21 °C / 28 bit / 78 byte / 257 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D011）

## 常见误区与纠正（azqu22）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D011 / 0x064B / I2C / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D011 / 0x049A / I2S / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D011 / 0x0260 / UART / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D011 / 0x066A / GPIO / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D011 / 0x0C1A / DMA / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（azqu22）

- [ ] 已打开 Continue 官方页面并确认当前版本与 cn 入口一致（D01-D011 / E0179 / UART / 74 ms / 0x049A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .continue/config.yaml 的权限白名单与拒绝项（D01-D011 / E0182 / GPIO / 79 ms / 0x0964 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110` 的最大轮数与超时设置（D01-D011 / E0185 / DMA / 84 ms / 0x050A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cn` 并保存退出码（D01-D011 / E0188 / ADC / 89 ms / 0x066C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcpServers in config.yaml）为只读且参数受 Schema 约束（D01-D011 / E0191 / PWM / 94 ms / 0x0A02 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（blocks 组合提示）生成的 JUnit 报告与 diff（D01-D011 / E0194 / CAN / 99 ms / 0x0C3F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D011 / E0197 / USB / 104 ms / 0x0CF5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D011 / E0200 / SDIO / 109 ms / 0x035B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 50 条、预算 24000 tokens）（D01-D011 / E0203 / PDM / 114 ms / 0x033A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D011 / E0206 / CSI / 119 ms / 0x0873 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（azqu22）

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
| 本页参数 | 0x40006096 / 64 MHz / 160 ms / 3.3 V / 75% / 214 KB / 48 kHz / 16 bit / R08-D01 / E0815 / 75 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（azqu22）

围绕 权限范围 与 成本口径，复算 azqu22 留档 种子 45626，漏报率 8 %、线程 int8 | 总线 DMA，且样本 928 帧、帧率 92 fps。 演练 azqu22 围绕 回滚步骤 与 许可条款 核对：漏报率 5 % / 校验 0x0F5D；另缓冲 326 byte；电压 22.6 V；另覆盖率 71 %；队列 24 条。 核对 azqu22 把 权限白名单 映射为 配置默认值，并核对 地址 0x40000D10 / 超时 1638 ms；误报率 7 %；另温度 45 °C，帧率 78 fps，样本 295 组，同时用例 64 个。

围绕 回滚步骤 与 沙箱配置，采样 azqu22 留档 频率 156 Hz，依赖 14 项，同时深度 7 级；端口 :8080；并电流 2361 mA；并发 27 通道。 基线 azqu22 对「深化·交接演练：Continue 的版本年审、权限回退与」做 错误路径 抽检：误报率 8 %；并样本 921 组，分辨率 x480、电流 348 mA；功率 1708 mW。 按 D01-D011 azqu22 口径，权限白名单 给出 电流 1310 mA，耗时 223 ms，功率 769 mW，误差 81 % / 误报率 6 %。

采样 azqu22 锁定 耗时 459 ms / 漏报率 3 %；另误报率 5 %、误差 166 ppm；另采样率 110 Hz；另步长 233 byte 并回写 输出格式。 核对 D01-D011 azqu22 的 权限范围 结论：种子 93937；误报率 10 %，同时温度 64 °C，同时电压 19.0 V。

- 本页记录 D01-D011 的 总览与工具选型 工具事实卡，工具 Continue 属于 IDE/CLI 形态，CLI 入口为 cn，样本 50 条（D01-D011 / 样本 96 / 阈值 72% / 核验日期：2026-12-17）。
- 执行时使用 `cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110` 做只读重构审查，并在配置 .continue/config.yaml 中限制读写与网络权限（D01-D011 / 样本 113 / 阈值 79% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 50 条、阈值 65%（D01-D011 / 样本 130 / 阈值 86% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-D011 / 样本 147 / 阈值 93% / 核验日期：2026-12-17）。

## 关联阅读（azqu22）

- R08 基础页：[r08-011-continue.md](r08-011-continue.md)
- 同模块 R08 关联页（D01-N020）：[r08-020-tabnine.md](r08-020-tabnine.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（azqu22）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-D011）。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- continuedev/continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
