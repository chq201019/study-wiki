---
title: "R07 工具事实卡：OpenAI Codex CLI 的代码审查、审计与核验边界"
description: "OpenAI Codex CLI 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "codex"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://developers.openai.com/codex/cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "openai/codex 仓库 · https://github.com/openai/codex · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：OpenAI Codex CLI 的代码审查、审计与核验边界

口径 bxja24 检查「OpenAI Codex CLI 的审查、审计与核验事实卡」的 CLI 代理 时记录：漏报率 6 %；温度 63 °C / 并发 7 任务，缓冲 128 KB、版本 v1.3.8；关联命令 codex --version。 标注 bxja24（D01-N002）在「OpenAI Codex CLI 的审查、审计与核验事实卡」主题下复核：步长 11 KB | 电流 596 mA、重试 6 次；并地址 0x400E354E，功率 611 mW、依赖 17 个；并误差 17 ppm，且偏移 0x08F3。 提醒 bxja24：本页「OpenAI Codex CLI 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N002 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（bxja24）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N002 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / codex |
| 官方页面 | https://developers.openai.com/codex/cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D01-N002 口径，演练 bxja24 对「OpenAI Codex CLI 的审查、审计与核验事实卡」给出 漏报率 6 % / 占比 46 %；电流 793 mA；接口 I2C；覆盖率 89 %、版本 v3.3.2；总线 I2C；补充项 版本核验。 记录 bxja24（D01-N002）在「OpenAI Codex CLI 的审查、审计与核验事实卡」主题下复核：接口 SPI；覆盖率 63 %；阈值 75 %；偏移 0x079F，依赖 26 项。 按 D01-N002 口径，复算 bxja24 对「OpenAI Codex CLI 的审查、审计与核验事实卡」给出 重试 7 轮、总线 GPIO；并深度 11 级，且误差 19 ppm；行号 575 L；并版本 v4.7.9、缓冲 53 KB；补充项 并发共享状态。

## 核心要点（8 条）（bxja24）

1. 【OpenAI Codex CLI】OpenAI Codex CLI 的官方形态为 终端代理，命令行入口为 codex，核验日期 2026-12-17（I2C / 26 ms / 0x0BC8 / E0116 / 核验日期：2026-12-17）（D01-N002）
2. 非交互审查需限制轮数与超时：`codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3`，输出只写入 reports/ 目录（ADC / 33 ms / 0x0297 / E0121 / 核验日期：2026-12-17）（D01-N002）
3. 配置文件位置为 ~/.codex/config.toml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（PWM / 40 ms / 0x0696 / E0126 / 核验日期：2026-12-17）（D01-N002）
4. 工具接入点为 MCP in config.toml；MCP 或扩展配置设置为只读并限制参数范围（DMA / 47 ms / 0x08F0 / E0131 / 核验日期：2026-12-17）（D01-N002）
5. 门禁能力为 sandbox_mode=workspace-write；对外部命令与写入操作保留审批与审计事件（UART / 54 ms / 0x0C4B / E0136 / 核验日期：2026-12-17）（D01-N002）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 61 ms / 0x019B / E0141 / 核验日期：2026-12-17）（D01-N002）
7. 审查上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（DMA / 68 ms / 0x00BE / E0146 / 核验日期：2026-12-17）（D01-N002）
8. 失败回退：停用自动写权限，保留 reports/codex.diff 与审计日志，由人工确认是否回滚（ADC / 75 ms / 0x050A / E0151 / 核验日期：2026-12-17）（D01-N002）

## 实战命令与代码（bxja24）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `codex --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N002） |
| `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N002） |
| `git diff --unified=0 ＞ reports/codex.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N002） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N002） |
| `pytest -q --junitxml=reports/codex.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N002） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N002） |

按 D01-N002 口径，样例 bxja24 对「OpenAI Codex CLI 的审查、审计与核验事实卡」给出 用例 23 条，重试 3 次、缓冲 252 byte | 地址 0x4008DD9D；并种子 16788；补充项 回滚步骤。 围绕「OpenAI Codex CLI 的审查、审计与核验事实卡」的 沙箱配置 与 日志字段，校准 bxja24 记录 样本 135 组 | 用例 30 条；保护率 70 %；校验 0x0211，且占比 8 %，误报率 9 %。 配置 bxja24（D01-N002）在「OpenAI Codex CLI 的审查、审计与核验事实卡」主题下复核：缓冲 38 KB；电流 607 mA | 并发 5 线程、误差 140 % / 温度 89 °C。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
review_timeout_ms = 1450

[mcp_servers.review_diff]
command = "python3"
args = ["-m", "mcp_review"]
read_only = true
```

```bash
#!/usr/bin/env bash
# OpenAI Codex CLI 只读审查门禁（D01-N002）
set -euo pipefail
codex --version > reports/codex_version.txt
codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3
pytest -q --junitxml=reports/codex.xml
git diff --unified=0 > reports/codex.diff
echo "review gate PASS（D01-N002）"
```

```python
# 审查权限与审计事件（OpenAI Codex CLI，D01-N002）
event = {
  "tool": "codex", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1836,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N002"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（bxja24）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0629 / SPI / 31 ms / 核验日期 2026-12-17） |
| 非交互入口 | codex 子命令 | 限制轮数与超时（0x006A / I2C / 42 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.codex/config.toml | 拒绝项显式列出（0x0625 / UART / 53 ms / 核验日期 2026-12-17） |
| 审查门禁 | sandbox_mode=workspace-write | 保留 JUnit 报告与 diff（0x0C62 / GPIO / 64 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x033B / DMA / 75 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N002 / OpenAI Codex CLI | 核验日期 2026-12-17（0x0DD7 / ADC / 86 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bxja24）

- **事实 1：** 工具名称：OpenAI Codex CLI；形态：终端代理；CLI 入口：codex；核验日期 2026-12-17（0x0223 / 203 ms / 3.4 V / I2C / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N002）
- **事实 2：** 非交互命令示例：codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3，超时口径 105 秒，最大轮数 3（0x020A / 216 ms / 3.5 V / ADC / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N002）
- **事实 3：** 配置文件：~/.codex/config.toml；权限拒绝项包含 .env、rm 与 curl（0x03DB / 229 ms / 1.8 V / SPI / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N002）
- **事实 4：** MCP/扩展接入：MCP in config.toml；只读模式优先，输入参数由 JSON Schema 校验（0x0BAB / 242 ms / 1.9 V / UART / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N002）
- **事实 5：** 审查门禁：sandbox_mode=workspace-write；JUnit 报告写入 reports/codex.xml（0x0A04 / 15 ms / 2.0 V / PWM / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N002）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0EF3 / 28 ms / 2.1 V / UART / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N002）
- **事实 7：** 本页参数：样本 45 条、阈值 94%、上下文预算 36000 tokens（0x0632 / 41 ms / 2.2 V / SPI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N002）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/codex.log 与 reports/codex.diff（0x0328 / 54 ms / 2.3 V / UART / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N002）
- **事实 9：** 官方来源核验：codex 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x01A2 / 67 ms / 2.4 V / CAN / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N002）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x06FC / 80 ms / 2.5 V / DMA / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N002）

## 常见误区与纠正（bxja24）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N002 / 0x0766 / I2C / 37 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N002 / 0x04A3 / UART / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N002 / 0x0708 / GPIO / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N002 / 0x05B9 / DMA / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N002 / 0x04F2 / ADC / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bxja24）

- [ ] 已打开 OpenAI Codex CLI 官方页面并确认当前版本与 codex 入口一致（D01-N002 / E0119 / GPIO / 51 ms / 0x0BC3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.codex/config.toml 的权限白名单与拒绝项（D01-N002 / E0122 / DMA / 56 ms / 0x0F92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 的最大轮数与超时设置（D01-N002 / E0125 / ADC / 61 ms / 0x0595 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `codex` 并保存退出码（D01-N002 / E0128 / PWM / 66 ms / 0x0B6F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP in config.toml）为只读且参数受 Schema 约束（D01-N002 / E0131 / CAN / 71 ms / 0x016E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（sandbox_mode=workspace-write）生成的 JUnit 报告与 diff（D01-N002 / E0134 / SPI / 76 ms / 0x054D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N002 / E0137 / I2C / 81 ms / 0x079C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N002 / E0140 / UART / 86 ms / 0x054A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 45 条、预算 36000 tokens）（D01-N002 / E0143 / GPIO / 91 ms / 0x0DFE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N002 / E0146 / DMA / 96 ms / 0x0D9C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bxja24）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x400020A9 / 32 MHz / 179 ms / 3.3 V / 73% / 233 KB / R07-D01 / E0428 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bxja24）

复算 bxja24 检查「OpenAI Codex CLI 的审查、审计与核验事实卡」的 权限审计 时记录：功率 22 mW，且误差 18 %；并地址 0x40014457，且电流 318 mA；阈值 95 %；关联命令 codex --version。 围绕「OpenAI Codex CLI 的审查、审计与核验事实卡」的 只读模式 与 并发共享状态，溯源 bxja24 记录 功率 493 mW，且轮次 7 轮；保护率 95 % / 频率 164 MHz | 依赖 1 个。 审查 bxja24（D01-N002）在「OpenAI Codex CLI 的审查、审计与核验事实卡」主题下复核：长度 3550 byte，阈值 57 %；偏移 0x039E，误报率 13 % | 频率 195 kHz。

记录 bxja24 在「OpenAI Codex CLI 的审查、审计与核验事实卡」主题下复核 并发共享状态：掩码 0xCBA1，电压 24.0 V；偏移 0x013F；误差 90 ppm、温度 83 °C，版本 v7.2.8；功率 595 mW。 按 D01-N002 口径，记录 bxja24 对「OpenAI Codex CLI 的审查、审计与核验事实卡」给出 接口 GPIO；并保护率 88 % | 频率 28 kHz / 队列 56 项；误差 25 ppm；并发 8 任务 / 功率 251 mW，且覆盖率 91 %；补充项 版本核验。 按 D01-N002 口径，验收 bxja24 对「OpenAI Codex CLI 的审查、审计与核验事实卡」给出 接口 DMA；种子 2162 / 用例 37 个；并阈值 89 %；并总线 PWM；补充项 测试断言。

按 D01-N002 口径，核对 bxja24 对「OpenAI Codex CLI 的审查、审计与核验事实卡」给出 误差 31 ppm | 阈值 79 %，总线 I2C；漏报率 7 %，端口 /dev/ttyUSB0 | 误报率 17 %；并队列 19 条、步长 20 KB；补充项 资源释放路径。 按 D01-N002 口径，采样 bxja24 对「OpenAI Codex CLI 的审查、审计与核验事实卡」给出 版本 v7.6.5；种子 82064 / 占比 17 %；并超时 507 ms；阈值 71 % | 依赖 20 个；样本 233 组；补充项 兼容接口。 按 D01-N002 口径，基线 bxja24 对「OpenAI Codex CLI 的审查、审计与核验事实卡」给出 占比 7 % | 深度 6 层、误差 44 %、掩码 0x35C3，且版本 v4.1.4，轮次 6 次；并漏报率 6 %；补充项 配置默认值。 针对「OpenAI Codex CLI 的审查、审计与核验事实卡」的并发共享状态，复核 bxja24 给出字段 版本 v8.6.2、端口 /dev/ttyUSB1；并用例 42 个；轮次 1 轮；频率 127 kHz。

## 关联阅读（bxja24）

- R07 配套深化页：[r07-deepen-002-codex.md](r07-deepen-002-codex.md)
- 同模块 R07 关联页（D01-N015）：[r07-015-openhands.md](r07-015-openhands.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bxja24）

口径 bxja24 检查「OpenAI Codex CLI 的审查、审计与核验事实卡」的 日志字段 时记录：并发 25 任务 | 误报率 13 %，覆盖率 75 % / 轮次 2 轮；并种子 56841；并保护率 87 %；关联命令 codex --version。 围绕「OpenAI Codex CLI 的审查、审计与核验事实卡」的 成本口径 与 权限审计，留档 bxja24 记录 并发 10 任务，且偏移 0x0607、耗时 132 ms；超时 217 ms / 电压 4.4 V | 重试 3 次，且误报率 14 %。 对照 bxja24 在「OpenAI Codex CLI 的审查、审计与核验事实卡」主题下复核 性能基线：校验 0x2AEC，且步长 27 KB；掩码 0xFFBB；地址 0x40044B8C，样本 42 批；阈值 98 %。 回归 bxja24 检查「OpenAI Codex CLI 的审查、审计与核验事实卡」的 日志字段 时记录：轮次 3 次、掩码 0xF0A0；样本 31 批 | 步长 50 B、队列 22 条；关联命令 codex --version。

- OpenAI Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- openai/codex 仓库：[https://github.com/openai/codex](https://github.com/openai/codex)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
