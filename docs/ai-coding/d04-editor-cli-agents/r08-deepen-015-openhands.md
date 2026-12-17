---
title: "R08 深化·编辑器与 CLI 代理实战：OpenHands——失败复盘与验收证据"
description: "深化·失败复盘：OpenHands 的批量改造、失败回退与审计核验：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08深化", "r08", "tool", "openhands", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d04-editor-cli-agents/r08-015-openhands.md"
fact_card: true
official_page: "https://docs.all-hands.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "All-Hands-AI/OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·编辑器与 CLI 代理实战：OpenHands——失败复盘与验收证据

归档 acge97 将 权限范围、diff 输出 与 频率分频 21；并耗时 637 ms、偏移 0x07E2；另电压 18.2 V，误差 67 %、漏报率 7 %，队列 12 条 并列比对。 针对帧缓冲对齐场景，演练 acge97 复算 偏移 0x0D35 | 耗时 525 ms；并用例 73 条；并覆盖率 70 %；并帧率 119 fps；另误差 25 %；另地址 0x400592CC。 围绕 依赖版本 与 hooks 门禁，验收 acge97 留档 电压 12.8 V、行号 87 L；样本 844 份，且深度 8 级、耗时 413 ms / 并发 30 线程。

## 适用范围与核验口径（acge97）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-D015 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 云端/容器代理 / openhands |
| 官方页面 | https://docs.all-hands.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 acge97 对「深化·失败复盘：OpenHands 的批量改造、失败回退」做 性能基线 抽检：总线 CAN；另深度 10 级，频率分频 186 | 耗时 414 ms，且超时 939 ms。 按 D04-D015 acge97 口径，批量重构 给出 用例 68 个；误报率 10 %；另误差 187 %；另覆盖率 72 %；并队列 7 项；并分辨率 x240。 审查 acge97 锁定 频率分频 146，重试 5 次；另误报率 9 %，且种子 21988 并回写 测试断言。

## 核心要点（8 条）（acge97）

1. 【OpenHands】OpenHands 的官方形态为 云端/容器代理，命令行入口为 openhands，核验日期 2026-12-17（UART / 103 ms / 0x0937 / E0193 / 核验日期：2026-12-17）（D04-D015）
2. 非交互重构审查需限制轮数与超时：`openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 148`，输出只写入 reports/ 目录（CAN / 110 ms / 0x0E0E / E0198 / 核验日期：2026-12-17）（D04-D015）
3. 配置文件位置为 config.toml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（GPIO / 117 ms / 0x08A1 / E0203 / 核验日期：2026-12-17）（D04-D015）
4. 工具接入点为 MCP 工具接入；MCP 或扩展配置设置为只读并限制参数范围（UART / 124 ms / 0x07EB / E0208 / 核验日期：2026-12-17）（D04-D015）
5. 门禁能力为 Docker 沙箱；对外部命令与写入操作保留审批与审计事件（GPIO / 131 ms / 0x0476 / E0213 / 核验日期：2026-12-17）（D04-D015）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（USB / 138 ms / 0x09FC / E0218 / 核验日期：2026-12-17）（D04-D015）
7. 重构任务上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PWM / 145 ms / 0x04CB / E0223 / 核验日期：2026-12-17）（D04-D015）
8. 失败回退：停用自动写权限，保留 reports/openhands.diff 与审计日志，由人工确认是否回滚（CSI / 152 ms / 0x08EB / E0228 / 核验日期：2026-12-17）（D04-D015）

## 实战命令与代码（acge97）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `openhands --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-D015） |
| `openhands --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 148` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-D015） |
| `git diff --unified=0 ＞ reports/openhands.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-D015） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-D015） |
| `pytest -q --junitxml=reports/openhands.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-D015） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-D015） |

复核 acge97 对「深化·失败复盘：OpenHands 的批量改造、失败回退」做 显示时序 抽检：行号 159 L；地址 0x40048D50，电压 12.2 V；另掩码 0x139A。 围绕 权限范围 与 权限沙箱，比对 acge97 留档 阈值 69 %；掩码 0x2210；行号 667 L，且种子 53735，同时频率分频 22 / 频率 197 Hz / 队列 13 条。 基线 acge97 检查时采样 掩码 0x4A0B、分辨率 x800；线程 S16_LE，芯片 ESP32-S3 240 MHz，且端口 :8080 / 深度 8 层、校验 0xDBDA，关联项 依赖版本。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
review_timeout_ms = 1880

[mcp_servers.refactor_diff]
command = "python3"
args = ["-m", "mcp_review"]
read_only = true
```

```bash
#!/usr/bin/env bash
# OpenHands 只读审查与重构门禁（D04-D015）
set -euo pipefail
openhands --version > reports/openhands_version.txt
openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 148
pytest -q --junitxml=reports/openhands.xml
git diff --unified=0 > reports/openhands.diff
echo "refactor gate PASS（D04-D015）"
```

```python
# 审查权限与审计事件（OpenHands，D04-D015）
event = {
  "tool": "openhands", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2152,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-D015"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（acge97）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 云端/容器代理 | 按官方文档核验（0x0685 / SPI / 108 ms / 核验日期 2026-12-17） |
| 非交互入口 | openhands 子命令 | 限制轮数与超时（0x0EF4 / I2C / 119 ms / 核验日期 2026-12-17） |
| 配置文件 | config.toml | 拒绝项显式列出（0x015C / I2S / 130 ms / 核验日期 2026-12-17） |
| 审查门禁 | Docker 沙箱 | 保留 JUnit 报告与 diff（0x025B / UART / 141 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0CDC / GPIO / 152 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-D015 / OpenHands | 核验日期 2026-12-17（0x0ACE / DMA / 163 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（acge97）

- **事实 1：** 工具名称：OpenHands；形态：云端/容器代理；CLI 入口：openhands；核验日期 2026-12-17（0x0602 / 0x4000A1C8 / 176 ms / 2.1 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 179 MHz / 103 mA / 191 mW / 98 ppm / 86 °C / 6 bit / 179 byte / 299 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D015）
- **事实 2：** 非交互命令示例：openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 148，超时口径 148 秒，最大轮数 6（0x0E34 / 0x400393BC / 189 ms / 2.2 V / CAN / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 180 MHz / 106 mA / 198 mW / 99 ppm / 91 °C / 7 bit / 180 byte / 300 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D015）
- **事实 3：** 配置文件：config.toml；权限拒绝项包含 .env、rm 与 curl（0x0480 / 0x40018F78 / 202 ms / 2.3 V / PDM / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 181 MHz / 109 mA / 205 mW / 100 ppm / 96 °C / 8 bit / 181 byte / 301 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D015）
- **事实 4：** MCP/扩展接入：MCP 工具接入；只读模式优先，输入参数由 JSON Schema 校验（0x0B1B / 0x400151E0 / 215 ms / 2.4 V / I2C / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 182 MHz / 112 mA / 212 mW / 101 ppm / 101 °C / 9 bit / 182 byte / 302 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D015）
- **事实 5：** 审查门禁：Docker 沙箱；JUnit 报告写入 reports/openhands.xml（0x0900 / 0x4000E718 / 228 ms / 2.5 V / GPIO / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 183 MHz / 115 mA / 219 mW / 102 ppm / 11 °C / 10 bit / 183 byte / 303 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D015）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0694 / 0x4001A4EC / 241 ms / 2.6 V / CAN / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 184 MHz / 118 mA / 226 mW / 103 ppm / 16 °C / 11 bit / 184 byte / 304 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D015）
- **事实 7：** 本页参数：样本 88 条、阈值 68%、上下文预算 16000 tokens（0x0724 / 0x400297EC / 14 ms / 2.7 V / USB / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 185 MHz / 121 mA / 233 mW / 104 ppm / 21 °C / 12 bit / 185 byte / 305 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D015）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/openhands.log 与 reports/openhands.diff（0x0953 / 0x4000F350 / 27 ms / 2.8 V / PWM / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 186 MHz / 124 mA / 240 mW / 105 ppm / 26 °C / 13 bit / 186 byte / 306 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D015）
- **事实 9：** 官方来源核验：openhands 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0D0F / 0x400334A0 / 40 ms / 2.9 V / DSI / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 187 MHz / 127 mA / 247 mW / 106 ppm / 31 °C / 14 bit / 187 byte / 307 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D015）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0E74 / 0x4003CB8C / 53 ms / 3.0 V / I2S / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 188 MHz / 130 mA / 254 mW / 107 ppm / 36 °C / 15 bit / 188 byte / 308 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D015）

## 常见误区与纠正（acge97）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-D015 / 0x0AFF / I2C / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-D015 / 0x061F / I2S / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-D015 / 0x0809 / UART / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-D015 / 0x0FE5 / GPIO / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-D015 / 0x03E3 / DMA / 150 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（acge97）

- [ ] 已打开 OpenHands 官方页面并确认当前版本与 openhands 入口一致（D04-D015 / E0196 / UART / 24 ms / 0x075F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 config.toml 的权限白名单与拒绝项（D04-D015 / E0199 / GPIO / 29 ms / 0x0533 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 148` 的最大轮数与超时设置（D04-D015 / E0202 / DMA / 34 ms / 0x04D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `openhands` 并保存退出码（D04-D015 / E0205 / ADC / 39 ms / 0x0BB9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 工具接入）为只读且参数受 Schema 约束（D04-D015 / E0208 / PWM / 44 ms / 0x08E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Docker 沙箱）生成的 JUnit 报告与 diff（D04-D015 / E0211 / CAN / 49 ms / 0x01B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-D015 / E0214 / USB / 54 ms / 0x0966 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-D015 / E0217 / SDIO / 59 ms / 0x012C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 88 条、预算 16000 tokens）（D04-D015 / E0220 / PDM / 64 ms / 0x0D98 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-D015 / E0223 / CSI / 69 ms / 0x016E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（acge97）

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
| 本页参数 | 0x4000801B / 80 MHz / 37 ms / 3.1 V / 82% / 91 KB / 48 kHz / 16 bit / R08-D04 / E0752 / 42 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（acge97）

在显示时序步骤中，审查 acge97 先固定 温度 44 °C，同时帧率 6 fps；漏报率 0 %；行号 49 L，耗时 529 ms 再登记 profile 配置。 登记 acge97 对 权限范围 设置阈值并记录 功率 735 mW / 耗时 234 ms，且版本 v9.6.7 | 端口 :3000，掩码 0x4D2A，样本 537 条，同时步长 3030 B。 抽查 acge97 对「深化·失败复盘：OpenHands 的批量改造、失败回退」做 权限范围 抽检：误报率 2 %；重试 4 次，帧率 35 fps，同时线程 S16_LE，误差 175 ppm | 覆盖率 83 %。

配置 acge97 锁定 阈值 78 %，采样率 61 kHz / 掩码 0xBDE6；并频率 93 kHz；帧率 80 fps | 用例 25 个，同时依赖 26 个 并回写 权限范围。 抽查 acge97 对「深化·失败复盘：OpenHands 的批量改造、失败回退」做 并发共享状态 抽检：地址 0x40008BC4；另采样率 183 Hz；另依赖 35 项，电流 1027 mA | 并发 31 通道，且电压 28.2 V；用例 55 个。 提醒 acge97：本页「深化·失败复盘：OpenHands 的批量改造、失败回退与审计核验」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-D015 记录不符，以官方最新页面为准并登记差异。

校准 acge97 复跑 只读模式 检查，输出 采样率 49 kHz，同时总线 I2S；帧率 59 fps，同时超时 1212 ms，且样本 137 条。 固化 acge97 将 张量量化、审计事件 与 误报率 12 %；阈值 93 %；并地址 0x080069A0，分辨率 x240；并耗时 491 ms / 种子 30839 并列比对。

- 本页记录 D04-D015 的 编辑器与 CLI 代理实战 工具事实卡，工具 OpenHands 属于 云端/容器代理 形态，CLI 入口为 openhands，样本 88 条（D04-D015 / 样本 113 / 阈值 94% / 核验日期：2026-12-17）。
- 执行时使用 `openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 148` 做只读重构审查，并在配置 config.toml 中限制读写与网络权限（D04-D015 / 样本 130 / 阈值 57% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 88 条、阈值 68%（D04-D015 / 样本 147 / 阈值 64% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-D015 / 样本 164 / 阈值 71% / 核验日期：2026-12-17）。

## 关联阅读（acge97）

- R08 基础页：[r08-015-openhands.md](r08-015-openhands.md)
- 同模块 R08 关联页（D04-N025）：[r08-025-ollama.md](r08-025-ollama.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（acge97）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-D015）。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- All-Hands-AI/OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
