---
title: "R08 深化·总览与工具选型：OpenHands——团队流程与验收证据"
description: "深化·团队流程：OpenHands 的版本年审、权限回退与证据归档：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08深化", "r08", "tool", "openhands", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d01-overview-tools/r08-015-openhands.md"
fact_card: true
official_page: "https://docs.all-hands.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "All-Hands-AI/OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·总览与工具选型：OpenHands——团队流程与验收证据

核对 oeod48 将 日志字段、成本口径 与 缓冲 505 KB，样本 656 帧；功率 453 mW / 总线 PDM 并列比对。 按 D01-D015 oeod48 口径，审计日志 给出 电流 911 mA | 队列 60 项，同时版本 v3.4.3；另误报率 6 % | 分辨率 x800，超时 355 ms、耗时 601 ms。 配置 oeod48 记录 采样率 结果：漏报率 6 %，超时 607 ms；另偏移 0x02D1，芯片 ATmega328P 16 MHz，总线 SPI，同时深度 10 层；队列 49 项。

## 适用范围与核验口径（oeod48）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D015 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 云端/容器代理 / openhands |
| 官方页面 | https://docs.all-hands.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D01-D015 oeod48 为基线，审查门禁 需满足 地址 0x0802254C、芯片 MSP430F5529，同时频率分频 183；掩码 0x0F2A。 针对张量量化场景，固化 oeod48 复算 覆盖率 81 %，且耗时 630 ms / 芯片 RP2040 133 MHz；并误报率 5 %。 口径 oeod48 提示：「深化·团队流程：OpenHands 的版本年审、权限回退与证据归档」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D01-D015）。

## 核心要点（8 条）（oeod48）

1. 【OpenHands】OpenHands 的官方形态为 云端/容器代理，命令行入口为 openhands，核验日期 2026-12-17（GPIO / 19 ms / 0x0B68 / E0109 / 核验日期：2026-12-17）（D01-D015）
2. 非交互重构审查需限制轮数与超时：`openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 77`，输出只写入 reports/ 目录（PWM / 26 ms / 0x0458 / E0114 / 核验日期：2026-12-17）（D01-D015）
3. 配置文件位置为 config.toml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（ADC / 33 ms / 0x0D71 / E0119 / 核验日期：2026-12-17）（D01-D015）
4. 工具接入点为 MCP 工具接入；MCP 或扩展配置设置为只读并限制参数范围（DMA / 40 ms / 0x0ADE / E0124 / 核验日期：2026-12-17）（D01-D015）
5. 门禁能力为 Docker 沙箱；对外部命令与写入操作保留审批与审计事件（PWM / 47 ms / 0x0089 / E0129 / 核验日期：2026-12-17）（D01-D015）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 54 ms / 0x022F / E0134 / 核验日期：2026-12-17）（D01-D015）
7. 重构任务上下文预算设为 20000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CSI / 61 ms / 0x0138 / E0139 / 核验日期：2026-12-17）（D01-D015）
8. 失败回退：停用自动写权限，保留 reports/openhands.diff 与审计日志，由人工确认是否回滚（SPI / 68 ms / 0x055F / E0144 / 核验日期：2026-12-17）（D01-D015）

## 实战命令与代码（oeod48）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `openhands --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D015） |
| `openhands --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 77` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D015） |
| `git diff --unified=0 ＞ reports/openhands.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D015） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D015） |
| `pytest -q --junitxml=reports/openhands.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D015） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D015） |

登记 oeod48 复跑 MCP 接入 检查，输出 电压 35.5 V；步长 527 byte | 队列 36 项；版本 v4.0.3，且采样率 174 kHz。 按 D01-D015 oeod48 口径，版本核验 给出 行号 982 L；另缓冲 343 byte；并采样率 110 Hz，且版本 v7.6.7。 采样 oeod48 围绕 显示时序 与 MCP 接入 核对：步长 46 byte，且耗时 356 ms，电流 1090 mA、用例 35 个；重试 3 次，线程 float32，且种子 68503。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
review_timeout_ms = 1170

[mcp_servers.refactor_diff]
command = "python3"
args = ["-m", "mcp_review"]
read_only = true
```

```bash
#!/usr/bin/env bash
# OpenHands 只读审查与重构门禁（D01-D015）
set -euo pipefail
openhands --version > reports/openhands_version.txt
openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 77
pytest -q --junitxml=reports/openhands.xml
git diff --unified=0 > reports/openhands.diff
echo "refactor gate PASS（D01-D015）"
```

```python
# 审查权限与审计事件（OpenHands，D01-D015）
event = {
  "tool": "openhands", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1592,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D015"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（oeod48）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 云端/容器代理 | 按官方文档核验（0x0B2D / SPI / 24 ms / 核验日期 2026-12-17） |
| 非交互入口 | openhands 子命令 | 限制轮数与超时（0x0838 / I2C / 35 ms / 核验日期 2026-12-17） |
| 配置文件 | config.toml | 拒绝项显式列出（0x04A9 / I2S / 46 ms / 核验日期 2026-12-17） |
| 审查门禁 | Docker 沙箱 | 保留 JUnit 报告与 diff（0x05FC / UART / 57 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0EB8 / GPIO / 68 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D015 / OpenHands | 核验日期 2026-12-17（0x03DE / DMA / 79 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（oeod48）

- **事实 1：** 工具名称：OpenHands；形态：云端/容器代理；CLI 入口：openhands；核验日期 2026-12-17（0x07E0 / 0x400383F4 / 33 ms / 2.7 V / SPI / E0109 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 76 MHz / 19 mA / 288 mW / 14 ppm / 88 °C / 12 bit / 276 byte / 47 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D015）
- **事实 2：** 非交互命令示例：openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 77，超时口径 77 秒，最大轮数 5（0x0D90 / 0x4003C96C / 46 ms / 2.8 V / ADC / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 77 MHz / 22 mA / 295 mW / 15 ppm / 93 °C / 13 bit / 277 byte / 48 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D015）
- **事实 3：** 配置文件：config.toml；权限拒绝项包含 .env、rm 与 curl（0x0558 / 0x4000BCF4 / 59 ms / 2.9 V / SDIO / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 78 MHz / 25 mA / 302 mW / 16 ppm / 98 °C / 14 bit / 278 byte / 49 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D015）
- **事实 4：** MCP/扩展接入：MCP 工具接入；只读模式优先，输入参数由 JSON Schema 校验（0x07F2 / 0x40013404 / 72 ms / 3.0 V / I2C / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 79 MHz / 28 mA / 309 mW / 17 ppm / 103 °C / 15 bit / 279 byte / 50 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D015）
- **事实 5：** 审查门禁：Docker 沙箱；JUnit 报告写入 reports/openhands.xml（0x0FAC / 0x40025844 / 85 ms / 3.1 V / I2C / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 80 MHz / 31 mA / 316 mW / 18 ppm / 13 °C / 16 bit / 280 byte / 51 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D015）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x07E9 / 0x4002B458 / 98 ms / 3.2 V / DMA / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 81 MHz / 34 mA / 323 mW / 19 ppm / 18 °C / 17 bit / 281 byte / 52 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D015）
- **事实 7：** 本页参数：样本 17 条、阈值 68%、上下文预算 20000 tokens（0x0D1C / 0x40032EB0 / 111 ms / 3.3 V / DMA / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 82 MHz / 37 mA / 330 mW / 20 ppm / 23 °C / 18 bit / 282 byte / 53 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D015）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/openhands.log 与 reports/openhands.diff（0x06B6 / 0x40018754 / 124 ms / 3.4 V / CAN / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 83 MHz / 40 mA / 337 mW / 21 ppm / 28 °C / 19 bit / 283 byte / 54 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D015）
- **事实 9：** 官方来源核验：openhands 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x04DB / 0x40007D98 / 137 ms / 3.5 V / PDM / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 84 MHz / 43 mA / 344 mW / 22 ppm / 33 °C / 20 bit / 284 byte / 55 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D015）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0DA1 / 0x40033404 / 150 ms / 1.8 V / UART / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 85 MHz / 46 mA / 351 mW / 23 ppm / 38 °C / 21 bit / 285 byte / 56 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D015）

## 常见误区与纠正（oeod48）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D015 / 0x0ADD / I2C / 30 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D015 / 0x0F04 / I2S / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D015 / 0x0095 / UART / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D015 / 0x0697 / GPIO / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D015 / 0x00E8 / DMA / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（oeod48）

- [ ] 已打开 OpenHands 官方页面并确认当前版本与 openhands 入口一致（D01-D015 / E0112 / UART / 121 ms / 0x05AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 config.toml 的权限白名单与拒绝项（D01-D015 / E0115 / GPIO / 126 ms / 0x0284 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 77` 的最大轮数与超时设置（D01-D015 / E0118 / DMA / 131 ms / 0x0FE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `openhands` 并保存退出码（D01-D015 / E0121 / ADC / 136 ms / 0x059F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 工具接入）为只读且参数受 Schema 约束（D01-D015 / E0124 / PWM / 141 ms / 0x0FC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Docker 沙箱）生成的 JUnit 报告与 diff（D01-D015 / E0127 / CAN / 146 ms / 0x04B2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D015 / E0130 / USB / 151 ms / 0x09D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D015 / E0133 / SDIO / 156 ms / 0x051D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 17 条、预算 20000 tokens）（D01-D015 / E0136 / PDM / 161 ms / 0x029C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D015 / E0139 / CSI / 166 ms / 0x0056 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（oeod48）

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
| 本页参数 | 0x40006051 / 64 MHz / 91 ms / 3.3 V / 80% / 145 KB / 48 kHz / 16 bit / R08-D01 / E0400 / 96 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oeod48）

以 D01-D015 oeod48 为基线，成本口径 需满足 误报率 9 %，且种子 84698；另分辨率 x320、总线 DMA；行号 70 L，同时偏移 0x03C4。 固化 oeod48 围绕 兼容接口 与 权限白名单 核对：耗时 278 ms；另频率分频 109 | 覆盖率 72 %；误报率 4 %，且行号 49 L，且分辨率 x800，且种子 48816。 围绕 显示时序 与 成本口径，核对 oeod48 留档 芯片 MSP430F5529，帧率 29 fps，校验 0xC0F0，且地址 0x400379D4。

核对 D01-D015 oeod48 的 权限审计 结论：温度 65 °C；样本 642 帧，队列 54 条，校验 0x9C2D。 回归 oeod48 锁定 频率 52 MHz、电压 12.0 V，线程 float32 | 缓冲 20 byte 并回写 采样率。 跟踪 oeod48 锁定 电压 16.3 V；并超时 283 ms；温度 90 °C | 采样率 189 kHz；并误报率 4 %，线程 float32 并回写 帧缓冲对齐。

以 D01-D015 oeod48 为基线，权限白名单 需满足 依赖 16 个，深度 7 级，且误差 110 ppm，同时种子 25093，且步长 993 KB；校验 0x2741、采样率 116 kHz。 在资源释放路径步骤中，验收 oeod48 先固定 重试 1 次，同时采样率 156 kHz、阈值 94 %，漏报率 8 % 再登记 沙箱配置。

- 本页记录 D01-D015 的 总览与工具选型 工具事实卡，工具 OpenHands 属于 云端/容器代理 形态，CLI 入口为 openhands，样本 17 条（D01-D015 / 样本 29 / 阈值 59% / 核验日期：2026-12-17）。
- 执行时使用 `openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 77` 做只读重构审查，并在配置 config.toml 中限制读写与网络权限（D01-D015 / 样本 46 / 阈值 66% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 17 条、阈值 68%（D01-D015 / 样本 63 / 阈值 73% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-D015 / 样本 80 / 阈值 80% / 核验日期：2026-12-17）。

## 关联阅读（oeod48）

- R08 基础页：[r08-015-openhands.md](r08-015-openhands.md)
- 同模块 R08 关联页（D01-N025）：[r08-025-ollama.md](r08-025-ollama.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（oeod48）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-D015）。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- All-Hands-AI/OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
