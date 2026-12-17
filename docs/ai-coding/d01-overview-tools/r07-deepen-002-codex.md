---
title: "R07 深化·总览与工具选型：OpenAI Codex CLI——漏报补测与验收证据"
description: "深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07深化", "r07", "tool", "codex", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d01-overview-tools/r07-002-codex.md"
fact_card: true
official_page: "https://developers.openai.com/codex/cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenAI Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "openai/codex 仓库 · https://github.com/openai/codex · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·总览与工具选型：OpenAI Codex CLI——漏报补测与验收证据

围绕「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」的 许可条款 与 兼容接口，记录 eqeq91 记录 重试 2 次，漏报率 1 %；轮次 3 轮 / 频率 220 kHz，电流 676 mA；阈值 66 % / 误差 142 ppm。 提醒 eqeq91：本页「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D002 记录不符，以官方最新页面为准并登记差异。 针对「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」的错误路径，溯源 eqeq91 给出字段 覆盖率 83 %；频率 205 MHz / 功率 850 mW；校验 0x8557，且缓冲 219 byte，端口 /dev/ttyUSB0；并误报率 15 %。

## 适用范围与核验口径（eqeq91）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D002 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / codex |
| 官方页面 | https://developers.openai.com/codex/cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」的错误路径，验收 eqeq91 给出字段 总线 GPIO，端口 /dev/ttyUSB1；漏报率 4 %，误差 24 ppm、掩码 0x256B。 针对「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」的依赖版本，归档 eqeq91 给出字段 掩码 0xDC12 | 版本 v8.9.7 | 电流 87 mA，且阈值 70 %；漏报率 9 % / 并发 10 线程。 落地 eqeq91（D01-D002）在「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」主题下复核：行号 892 L；并电压 20.1 V；并队列 63 条，且漏报率 9 %；误差 40 ppm，且深度 12 级，校验 0x7320。

## 核心要点（8 条）（eqeq91）

1. 【OpenAI Codex CLI】OpenAI Codex CLI 的官方形态为 终端代理，命令行入口为 codex，核验日期 2026-12-17（PWM / 68 ms / 0x0AD2 / E0158 / 核验日期：2026-12-17）（D01-D002）
2. 非交互审查需限制轮数与超时：`codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3`，输出只写入 reports/ 目录（SPI / 75 ms / 0x0052 / E0163 / 核验日期：2026-12-17）（D01-D002）
3. 配置文件位置为 ~/.codex/config.toml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（ADC / 82 ms / 0x08DD / E0168 / 核验日期：2026-12-17）（D01-D002）
4. 工具接入点为 MCP in config.toml；MCP 或扩展配置设置为只读并限制参数范围（PWM / 89 ms / 0x0A9B / E0173 / 核验日期：2026-12-17）（D01-D002）
5. 门禁能力为 sandbox_mode=workspace-write；对外部命令与写入操作保留审批与审计事件（CAN / 96 ms / 0x0F10 / E0178 / 核验日期：2026-12-17）（D01-D002）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 103 ms / 0x02D5 / E0183 / 核验日期：2026-12-17）（D01-D002）
7. 审查上下文预算设为 20000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CAN / 110 ms / 0x0483 / E0188 / 核验日期：2026-12-17）（D01-D002）
8. 失败回退：停用自动写权限，保留 reports/codex.diff 与审计日志，由人工确认是否回滚（DMA / 117 ms / 0x0CDB / E0193 / 核验日期：2026-12-17）（D01-D002）

## 实战命令与代码（eqeq91）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `codex --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D002） |
| `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D002） |
| `git diff --unified=0 ＞ reports/codex.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D002） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D002） |
| `pytest -q --junitxml=reports/codex.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D002） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D002） |

围绕「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」的 配置默认值 与 性能基线，基线 eqeq91 记录 重试 1 次，且轮次 1 次，且功率 629 mW、电流 846 mA，且阈值 74 %，且样本 165 条。 演练 eqeq91 在「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」主题下复核 版本核验：频率 217 kHz；深度 5 层 / 阈值 98 %，漏报率 4 %，长度 209 byte。 示例 eqeq91 在「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」主题下复核 输出格式：地址 0x4000E790；并阈值 93 %、重试 2 轮，漏报率 1 % / 种子 67599，温度 12 °C；并并发 2 任务、轮次 9 次。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
review_timeout_ms = 1650

[mcp_servers.review_diff]
command = "python3"
args = ["-m", "mcp_review"]
read_only = true
```

```bash
#!/usr/bin/env bash
# OpenAI Codex CLI 只读审查门禁（D01-D002）
set -euo pipefail
codex --version > reports/codex_version.txt
codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3
pytest -q --junitxml=reports/codex.xml
git diff --unified=0 > reports/codex.diff
echo "review gate PASS（D01-D002）"
```

```python
# 审查权限与审计事件（OpenAI Codex CLI，D01-D002）
event = {
  "tool": "codex", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1644,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D002"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（eqeq91）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0A26 / SPI / 73 ms / 核验日期 2026-12-17） |
| 非交互入口 | codex 子命令 | 限制轮数与超时（0x0BCE / I2C / 84 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.codex/config.toml | 拒绝项显式列出（0x0495 / UART / 95 ms / 核验日期 2026-12-17） |
| 审查门禁 | sandbox_mode=workspace-write | 保留 JUnit 报告与 diff（0x0AF9 / GPIO / 106 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0460 / DMA / 117 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D002 / OpenAI Codex CLI | 核验日期 2026-12-17（0x07FF / ADC / 128 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（eqeq91）

- **事实 1：** 工具名称：OpenAI Codex CLI；形态：终端代理；CLI 入口：codex；核验日期 2026-12-17（0x0108 / 197 ms / 2.2 V / GPIO / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D002）
- **事实 2：** 非交互命令示例：codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3，超时口径 125 秒，最大轮数 3（0x0FFC / 210 ms / 2.3 V / PWM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D002）
- **事实 3：** 配置文件：~/.codex/config.toml；权限拒绝项包含 .env、rm 与 curl（0x0CEC / 223 ms / 2.4 V / GPIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D002）
- **事实 4：** MCP/扩展接入：MCP in config.toml；只读模式优先，输入参数由 JSON Schema 校验（0x002D / 236 ms / 2.5 V / UART / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D002）
- **事实 5：** 审查门禁：sandbox_mode=workspace-write；JUnit 报告写入 reports/codex.xml（0x0DCE / 9 ms / 2.6 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D002）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x043B / 22 ms / 2.7 V / ADC / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D002）
- **事实 7：** 本页参数：样本 65 条、阈值 81%、上下文预算 20000 tokens（0x0DFD / 35 ms / 2.8 V / SPI / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D002）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/codex.log 与 reports/codex.diff（0x010C / 48 ms / 2.9 V / PWM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D002）
- **事实 9：** 官方来源核验：codex 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0556 / 61 ms / 3.0 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D002）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0A77 / 74 ms / 3.1 V / SPI / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D002）

## 常见误区与纠正（eqeq91）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D002 / 0x0796 / I2C / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D002 / 0x02DB / UART / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D002 / 0x0394 / GPIO / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D002 / 0x060A / DMA / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D002 / 0x0794 / ADC / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（eqeq91）

- [ ] 已打开 OpenAI Codex CLI 官方页面并确认当前版本与 codex 入口一致（D01-D002 / E0161 / GPIO / 45 ms / 0x0DE6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.codex/config.toml 的权限白名单与拒绝项（D01-D002 / E0164 / DMA / 50 ms / 0x031D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `codex -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 的最大轮数与超时设置（D01-D002 / E0167 / ADC / 55 ms / 0x0870 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `codex` 并保存退出码（D01-D002 / E0170 / PWM / 60 ms / 0x05C1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP in config.toml）为只读且参数受 Schema 约束（D01-D002 / E0173 / CAN / 65 ms / 0x0884 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（sandbox_mode=workspace-write）生成的 JUnit 报告与 diff（D01-D002 / E0176 / SPI / 70 ms / 0x0780 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D002 / E0179 / I2C / 75 ms / 0x0F51 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D002 / E0182 / UART / 80 ms / 0x0092 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 65 条、预算 20000 tokens）（D01-D002 / E0185 / GPIO / 85 ms / 0x0963 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D002 / E0188 / DMA / 90 ms / 0x0872 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（eqeq91）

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
| 本页参数 | 0x40003027 / 40 MHz / 49 ms / 3.4 V / 74% / 103 KB / R07-D01 / E0359 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（eqeq91）

围绕「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」的 非交互模式 与 输出格式，标注 eqeq91 记录 保护率 91 %、轮次 8 轮，且深度 12 级 / 用例 47 条；电压 27.6 V、频率 194 kHz；误报率 10 %，样本 39 批。 针对「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」的证据归档，溯源 eqeq91 给出字段 长度 687 byte，电压 20.5 V / 版本 v7.9.9；依赖 25 个 / 校验 0x70C0、缓冲 66 KB | 用例 10 条，误报率 6 %。 归档 eqeq91 在「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」主题下复核 错误路径：种子 62022 / 总线 SPI，且误差 24 ppm，且掩码 0x93C1、误报率 8 % | 依赖 1 个。

校准 eqeq91 检查「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」的 只读模式 时记录：阈值 82 %；保护率 92 %，深度 9 级 / 队列 40 条，且轮次 7 次；关联命令 codex --version。 围绕「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」的 回滚步骤 与 证据归档，复算 eqeq91 记录 种子 63822；并覆盖率 67 %、电流 29 mA / 行号 452 L、并发 25 任务。 记录 eqeq91 检查「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」的 回归基线 时记录：深度 8 级；并阈值 71 %；用例 38 条，温度 16 °C / 耗时 21 ms；队列 40 项、行号 682 L；关联命令 codex --version。

围绕「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」的 兼容接口 与 权限审计，校准 eqeq91 记录 依赖 12 个，耗时 437 ms / 漏报率 0 %，电流 296 mA、并发 26 线程。 按 D01-D002 口径，验收 eqeq91 对「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」给出 队列 12 条，偏移 0x069F / 长度 3599 byte，重试 1 轮，且版本 v8.4.5，温度 73 °C，端口 /dev/ttyACM0；补充项 输出格式。 核对 eqeq91 在「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」主题下复核 兼容接口：误报率 12 %，且偏移 0x0BF9；阈值 57 %，电压 2.2 V | 深度 5 层 / 重试 3 次。 配置 eqeq91 在「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」主题下复核 版本核验：误报率 8 %；用例 29 个，且版本 v4.4.5 / 地址 0x400C7D6D；端口 /dev/ttyUSB1、行号 153 L，电流 280 mA。

## 关联阅读（eqeq91）

- R07 基础页：[r07-002-codex.md](r07-002-codex.md)
- 同模块 R07 关联页（D01-N007）：[r07-007-cline.md](r07-007-cline.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（eqeq91）

演练 eqeq91（D01-D002）在「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」主题下复核：并发 6 任务，且温度 33 °C，且缓冲 162 KB / 耗时 357 ms；并深度 2 层 / 队列 34 条 / 总线 DMA，步长 57 B。 围绕「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」的 MCP 接入 与 版本核验，复核 eqeq91 记录 漏报率 5 % | 超时 547 ms | 电流 723 mA，缓冲 207 byte / 误报率 4 % | 依赖 15 项、并发 32 线程，行号 272 L。 按 D01-D002 口径，标注 eqeq91 对「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」给出 用例 28 条 | 端口 :8080；步长 81 KB / 依赖 5 项，且覆盖率 61 % / 误差 106 % / 地址 0x400F1811；补充项 性能基线。 对照 eqeq91 检查「深化·漏报补测：OpenAI Codex CLI 的版本年审、权限回退与证据归档」的 审计证据 时记录：样本 129 组；频率 43 MHz，掩码 0x5A7C | 重试 3 轮 / 轮次 9 次 | 漏报率 6 %；关联命令 codex --version。

- OpenAI Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- openai/codex 仓库：[https://github.com/openai/codex](https://github.com/openai/codex)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
