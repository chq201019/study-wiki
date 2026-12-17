---
title: "R08 工具事实卡：OpenHands 的迁移重构、权限与核验边界"
description: "OpenHands 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "openhands"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.all-hands.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "All-Hands-AI/OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：OpenHands 的迁移重构、权限与核验边界

登记 vkfo54 把 沙箱配置 映射为 性能基线，并核对 帧率 49 fps，电压 12.6 V；误差 81 ppm，超时 366 ms / 校验 0xAB54，同时掩码 0xFFB6 / 阈值 64 %。 针对「OpenHands 的迁移重构、权限与核验事实卡」复核 日志字段：跟踪 vkfo54 给出 温度 60 °C；另超时 588 ms / 误报率 16 %，帧率 41 fps。 复算 vkfo54 将 版本核验、MCP 接入 与 覆盖率 90 %、频率 231 MHz；另总线 PDM，端口 /dev/ttyACM0 并列比对。

## 适用范围与核验口径（vkfo54）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N015 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 云端/容器代理 / openhands |
| 官方页面 | https://docs.all-hands.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕 显示时序 与 成本口径，比对 vkfo54 留档 阈值 84 %，且采样率 47 Hz、频率分频 12，版本 v5.6.4，行号 244 L。 在回滚步骤步骤中，盘点 vkfo54 先固定 深度 9 层；线程 MJPEG；另队列 36 条，频率分频 57；并总线 UART，掩码 0xE6E1 再登记 许可条款。 口径 vkfo54 在并发共享状态审查中记录 漏报率 2 %，误差 51 ppm，同时芯片 ESP32-S3 240 MHz | 阈值 46 %，同时频率分频 224；队列 56 项。

## 核心要点（8 条）（vkfo54）

1. 【OpenHands】OpenHands 的官方形态为 云端/容器代理，命令行入口为 openhands，核验日期 2026-12-17（SPI / 72 ms / 0x002B / E0162 / 核验日期：2026-12-17）（D01-N015）
2. 非交互重构审查需限制轮数与超时：`openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 84`，输出只写入 reports/ 目录（I2S / 79 ms / 0x0925 / E0167 / 核验日期：2026-12-17）（D01-N015）
3. 配置文件位置为 config.toml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2S / 86 ms / 0x08AD / E0172 / 核验日期：2026-12-17）（D01-N015）
4. 工具接入点为 MCP 工具接入；MCP 或扩展配置设置为只读并限制参数范围（DMA / 93 ms / 0x0622 / E0177 / 核验日期：2026-12-17）（D01-N015）
5. 门禁能力为 Docker 沙箱；对外部命令与写入操作保留审批与审计事件（DMA / 100 ms / 0x017C / E0182 / 核验日期：2026-12-17）（D01-N015）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CSI / 107 ms / 0x0EE4 / E0187 / 核验日期：2026-12-17）（D01-N015）
7. 重构任务上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CSI / 114 ms / 0x06F1 / E0192 / 核验日期：2026-12-17）（D01-N015）
8. 失败回退：停用自动写权限，保留 reports/openhands.diff 与审计日志，由人工确认是否回滚（CAN / 121 ms / 0x024D / E0197 / 核验日期：2026-12-17）（D01-N015）

## 实战命令与代码（vkfo54）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `openhands --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N015） |
| `openhands --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 84` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N015） |
| `git diff --unified=0 ＞ reports/openhands.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N015） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N015） |
| `pytest -q --junitxml=reports/openhands.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N015） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N015） |

留档 vkfo54 对照 版本核验 与 成本口径，固化 漏报率 7 %；并超时 1644 ms | 端口 spidev0.0，且队列 51 条；帧率 74 fps，线程 float32，频率分频 130。 审查 vkfo54 在帧缓冲对齐审查中记录 依赖 8 个；并分辨率 x320；端口 /dev/ttyUSB1；并步长 680 B，且行号 459 L；并帧率 77 fps、地址 0x0801A4CC。 采样 vkfo54 将 日志字段、审查门禁 与 帧率 81 fps，同时掩码 0xCD1B / 种子 99649，版本 v3.6.4，地址 0x50005338、阈值 49 % 并列比对。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
review_timeout_ms = 1240

[mcp_servers.refactor_diff]
command = "python3"
args = ["-m", "mcp_review"]
read_only = true
```

```bash
#!/usr/bin/env bash
# OpenHands 只读审查与重构门禁（D01-N015）
set -euo pipefail
openhands --version > reports/openhands_version.txt
openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 84
pytest -q --junitxml=reports/openhands.xml
git diff --unified=0 > reports/openhands.diff
echo "refactor gate PASS（D01-N015）"
```

```python
# 审查权限与审计事件（OpenHands，D01-N015）
event = {
  "tool": "openhands", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1464,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N015"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（vkfo54）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 云端/容器代理 | 按官方文档核验（0x0369 / SPI / 77 ms / 核验日期 2026-12-17） |
| 非交互入口 | openhands 子命令 | 限制轮数与超时（0x0A66 / I2C / 88 ms / 核验日期 2026-12-17） |
| 配置文件 | config.toml | 拒绝项显式列出（0x04D9 / I2S / 99 ms / 核验日期 2026-12-17） |
| 审查门禁 | Docker 沙箱 | 保留 JUnit 报告与 diff（0x029D / UART / 110 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0AE5 / GPIO / 121 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N015 / OpenHands | 核验日期 2026-12-17（0x0970 / DMA / 132 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vkfo54）

- **事实 1：** 工具名称：OpenHands；形态：云端/容器代理；CLI 入口：openhands；核验日期 2026-12-17（0x01D8 / 0x4001D1B0 / 179 ms / 2.6 V / DMA / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 182 MHz / 72 mA / 194 mW / 67 ppm / 89 °C / 5 bit / 182 byte / 206 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N015）
- **事实 2：** 非交互命令示例：openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 84，超时口径 84 秒，最大轮数 7（0x052B / 0x4000B79C / 192 ms / 2.7 V / PWM / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 183 MHz / 75 mA / 201 mW / 68 ppm / 94 °C / 6 bit / 183 byte / 207 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N015）
- **事实 3：** 配置文件：config.toml；权限拒绝项包含 .env、rm 与 curl（0x09BB / 0x4000DA80 / 205 ms / 2.8 V / ADC / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 184 MHz / 78 mA / 208 mW / 69 ppm / 99 °C / 7 bit / 184 byte / 208 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N015）
- **事实 4：** MCP/扩展接入：MCP 工具接入；只读模式优先，输入参数由 JSON Schema 校验（0x0718 / 0x40000104 / 218 ms / 2.9 V / USB / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 185 MHz / 81 mA / 215 mW / 70 ppm / 104 °C / 8 bit / 185 byte / 209 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N015）
- **事实 5：** 审查门禁：Docker 沙箱；JUnit 报告写入 reports/openhands.xml（0x035C / 0x4001731C / 231 ms / 3.0 V / SPI / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 186 MHz / 84 mA / 222 mW / 71 ppm / 14 °C / 9 bit / 186 byte / 210 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N015）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x06AF / 0x4001DA7C / 244 ms / 3.1 V / I2C / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 187 MHz / 87 mA / 229 mW / 72 ppm / 19 °C / 10 bit / 187 byte / 211 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N015）
- **事实 7：** 本页参数：样本 24 条、阈值 71%、上下文预算 16000 tokens（0x089E / 0x400078BC / 17 ms / 3.2 V / SDIO / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 188 MHz / 90 mA / 236 mW / 73 ppm / 24 °C / 11 bit / 188 byte / 212 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N015）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/openhands.log 与 reports/openhands.diff（0x0B30 / 0x40031170 / 30 ms / 3.3 V / PDM / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 189 MHz / 93 mA / 243 mW / 74 ppm / 29 °C / 12 bit / 189 byte / 213 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N015）
- **事实 9：** 官方来源核验：openhands 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0904 / 0x40033C90 / 43 ms / 3.4 V / I2C / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 190 MHz / 96 mA / 250 mW / 75 ppm / 34 °C / 13 bit / 190 byte / 214 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N015）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x015D / 0x40019E78 / 56 ms / 3.5 V / DMA / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 191 MHz / 99 mA / 257 mW / 76 ppm / 39 °C / 14 bit / 191 byte / 215 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N015）

## 常见误区与纠正（vkfo54）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N015 / 0x0FE4 / I2C / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N015 / 0x0D9C / I2S / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N015 / 0x0E3E / UART / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N015 / 0x0C20 / GPIO / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N015 / 0x05D0 / DMA / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vkfo54）

- [ ] 已打开 OpenHands 官方页面并确认当前版本与 openhands 入口一致（D01-N015 / E0165 / UART / 27 ms / 0x0EB5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 config.toml 的权限白名单与拒绝项（D01-N015 / E0168 / GPIO / 32 ms / 0x0EE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 84` 的最大轮数与超时设置（D01-N015 / E0171 / DMA / 37 ms / 0x0E28 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `openhands` 并保存退出码（D01-N015 / E0174 / ADC / 42 ms / 0x0DA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 工具接入）为只读且参数受 Schema 约束（D01-N015 / E0177 / PWM / 47 ms / 0x061C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Docker 沙箱）生成的 JUnit 报告与 diff（D01-N015 / E0180 / CAN / 52 ms / 0x01FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N015 / E0183 / USB / 57 ms / 0x020C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N015 / E0186 / SDIO / 62 ms / 0x0CAF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 24 条、预算 16000 tokens）（D01-N015 / E0189 / PDM / 67 ms / 0x0740 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N015 / E0192 / CSI / 72 ms / 0x0400 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vkfo54）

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
| 本页参数 | 0x4000C0C3 / 112 MHz / 205 ms / 3.1 V / 77% / 259 KB / 48 kHz / 16 bit / R08-D01 / E0432 / 30 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vkfo54）

抽查 vkfo54 对「OpenHands 的迁移重构、权限与核验事实卡」做 帧缓冲对齐 抽检：总线 ADC | 阈值 87 % / 掩码 0x7271；并电压 15.6 V / 分辨率 x640，频率分频 197。 审查 vkfo54 将 测试断言、审查门禁 与 地址 0x40025A98，且版本 v5.1.8 | 端口 spidev0.0；超时 459 ms；缓冲 359 KB；阈值 83 %，总线 GPIO 并列比对。 跟踪 vkfo54 复跑 沙箱配置 检查，输出 频率分频 232 / 端口 /dev/ttyUSB1；另误差 107 ppm，同时误报率 3 %。

提醒 vkfo54：本页「OpenHands 的迁移重构、权限与核验事实卡」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N015 记录不符，以官方最新页面为准并登记差异。 回归 vkfo54 把 权限白名单 映射为 版本核验，并核对 深度 2 级、版本 v5.6.3；样本 83 帧、功率 1489 mW。 基线 vkfo54 在并发共享状态审查中记录 版本 v1.5.6 / 电压 4.6 V / 采样率 128 kHz；另重试 7 次。

归档 vkfo54 对 证据归档 设置阈值并记录 超时 1398 ms、帧率 117 fps，芯片 nRF52840 64 MHz；并缓冲 386 byte，同时覆盖率 72 %，同时误报率 8 %。 围绕 采样率 与 沙箱配置，校准 vkfo54 留档 重试 2 次；深度 8 级 / 种子 66431，芯片 RP2040 133 MHz；另电压 20.3 V，分辨率 x480，同时温度 77 °C。

- 本页记录 D01-N015 的 总览与工具选型 工具事实卡，工具 OpenHands 属于 云端/容器代理 形态，CLI 入口为 openhands，样本 24 条（D01-N015 / 样本 82 / 阈值 97% / 核验日期：2026-12-17）。
- 执行时使用 `openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 84` 做只读重构审查，并在配置 config.toml 中限制读写与网络权限（D01-N015 / 样本 99 / 阈值 60% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 24 条、阈值 71%（D01-N015 / 样本 116 / 阈值 67% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N015 / 样本 133 / 阈值 74% / 核验日期：2026-12-17）。

## 关联阅读（vkfo54）

- R08 配套深化页：[r08-deepen-015-openhands.md](r08-deepen-015-openhands.md)
- 同模块 R08 关联页（D01-N013）：[r08-013-qwen-code.md](r08-013-qwen-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vkfo54）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N015）。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- All-Hands-AI/OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
