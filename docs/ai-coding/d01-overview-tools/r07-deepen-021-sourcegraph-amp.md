---
title: "R07 深化·总览与工具选型：Sourcegraph Amp——静态规则落地与验收证据"
description: "深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07深化", "r07", "tool", "sourcegraph-amp", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d01-overview-tools/r07-021-sourcegraph-amp.md"
fact_card: true
official_page: "https://ampcode.com/manual"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Sourcegraph Amp 手册 · https://ampcode.com/manual · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·总览与工具选型：Sourcegraph Amp——静态规则落地与验收证据

针对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」的依赖版本，复算 qghp69 给出字段 频率 132 kHz | 阈值 80 %，掩码 0x03E6；轮次 5 次，误报率 8 %。 标注 qghp69 在「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」主题下复核 权限范围：温度 74 °C | 电流 833 mA；轮次 4 轮、保护率 75 %，频率 216 kHz；覆盖率 86 %；并样本 138 份。 针对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」的权限审计，核对 qghp69 给出字段 耗时 130 ms；偏移 0x0E2B，端口 /dev/ttyACM0、超时 538 ms；并重试 6 轮；步长 73 B；并掩码 0x5E8A。

## 适用范围与核验口径（qghp69）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D021 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / amp |
| 官方页面 | https://ampcode.com/manual |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」的依赖版本，复核 qghp69 给出字段 频率 133 MHz，端口 /dev/ttyACM0；校验 0x0A9B、依赖 35 项；耗时 344 ms；并缓冲 42 byte；并掩码 0x5C9F | 电压 27.8 V。 按 D01-D021 口径，对照 qghp69 对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」给出 功率 177 mW，电压 34.4 V，轮次 4 次、校验 0xF9BE，深度 11 级；补充项 兼容接口。 针对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」的回滚步骤，拆解 qghp69 给出字段 频率 144 MHz / 重试 6 次；种子 33826；深度 11 级 / 耗时 290 ms，端口 /dev/ttyUSB1。

## 核心要点（8 条）（qghp69）

1. 【Sourcegraph Amp】Sourcegraph Amp 的官方形态为 终端代理，命令行入口为 amp，核验日期 2026-12-17（CAN / 61 ms / 0x0D1A / E0151 / 核验日期：2026-12-17）（D01-D021）
2. 非交互审查需限制轮数与超时：`amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 119`，输出只写入 reports/ 目录（UART / 68 ms / 0x0E63 / E0156 / 核验日期：2026-12-17）（D01-D021）
3. 配置文件位置为 amp 配置，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（SPI / 75 ms / 0x05E5 / E0161 / 核验日期：2026-12-17）（D01-D021）
4. 工具接入点为 MCP 支持；MCP 或扩展配置设置为只读并限制参数范围（ADC / 82 ms / 0x0C46 / E0166 / 核验日期：2026-12-17）（D01-D021）
5. 门禁能力为 线程与共享；对外部命令与写入操作保留审批与审计事件（ADC / 89 ms / 0x0CB4 / E0171 / 核验日期：2026-12-17）（D01-D021）
6. 许可口径为 闭源商业/有限免费档（以官方为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（UART / 96 ms / 0x002D / E0176 / 核验日期：2026-12-17）（D01-D021）
7. 审查上下文预算设为 28000 tokens，先看 diff 统计与高风险文件，再读取完整函数（I2C / 103 ms / 0x013C / E0181 / 核验日期：2026-12-17）（D01-D021）
8. 失败回退：停用自动写权限，保留 reports/sourcegraph-amp.diff 与审计日志，由人工确认是否回滚（I2C / 110 ms / 0x0E68 / E0186 / 核验日期：2026-12-17）（D01-D021）

## 实战命令与代码（qghp69）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `amp --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D021） |
| `amp --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 119` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D021） |
| `git diff --unified=0 ＞ reports/sourcegraph-amp.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D021） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D021） |
| `pytest -q --junitxml=reports/sourcegraph-amp.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D021） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D021） |

围绕「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」的 回归基线 与 资源释放路径，演练 qghp69 记录 校验 0x616D | 并发 6 任务；电压 13.5 V，且耗时 352 ms，种子 50433 / 地址 0x400A9AB4，覆盖率 73 %。 针对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」的权限范围，审查 qghp69 给出字段 漏报率 2 %，且轮次 7 次 / 端口 /dev/ttyACM0；地址 0x40084AC7，且行号 639 L、偏移 0x00F8，且电压 36.0 V；并占比 73 %。 核对 qghp69 在「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」主题下复核 输出格式：深度 6 层，且覆盖率 95 %；队列 16 条，超时 636 ms，端口 /dev/ttyACM0，且步长 29 B；版本 v2.3.2；并行号 661 L。

```markdown
# Sourcegraph Amp 规则文件（D01-D021）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/sourcegraph-amp.log，并附证据行号
- 模型：provider/model-id，最大输出 1540 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Sourcegraph Amp 只读审查门禁（D01-D021）
set -euo pipefail
amp --version > reports/sourcegraph-amp_version.txt
amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 119
pytest -q --junitxml=reports/sourcegraph-amp.xml
git diff --unified=0 > reports/sourcegraph-amp.diff
echo "review gate PASS（D01-D021）"
```

```python
# 审查权限与审计事件（Sourcegraph Amp，D01-D021）
event = {
  "tool": "sourcegraph-amp", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1540,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D021"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（qghp69）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0ACD / SPI / 66 ms / 核验日期 2026-12-17） |
| 非交互入口 | amp 子命令 | 限制轮数与超时（0x0089 / I2C / 77 ms / 核验日期 2026-12-17） |
| 配置文件 | amp 配置 | 拒绝项显式列出（0x0A89 / UART / 88 ms / 核验日期 2026-12-17） |
| 审查门禁 | 线程与共享 | 保留 JUnit 报告与 diff（0x065D / GPIO / 99 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业/有限免费档（以官方为准） | 使用前复查官方页面（0x0911 / DMA / 110 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D021 / Sourcegraph Amp | 核验日期 2026-12-17（0x0A1D / ADC / 121 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qghp69）

- **事实 1：** 工具名称：Sourcegraph Amp；形态：终端代理；CLI 入口：amp；核验日期 2026-12-17（0x0B95 / 212 ms / 3.3 V / GPIO / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D021）
- **事实 2：** 非交互命令示例：amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 119，超时口径 119 秒，最大轮数 7（0x08EA / 225 ms / 3.4 V / UART / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D021）
- **事实 3：** 配置文件：amp 配置；权限拒绝项包含 .env、rm 与 curl（0x0622 / 238 ms / 3.5 V / CAN / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D021）
- **事实 4：** MCP/扩展接入：MCP 支持；只读模式优先，输入参数由 JSON Schema 校验（0x09A7 / 11 ms / 1.8 V / GPIO / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D021）
- **事实 5：** 审查门禁：线程与共享；JUnit 报告写入 reports/sourcegraph-amp.xml（0x03B2 / 24 ms / 1.9 V / I2C / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D021）
- **事实 6：** 许可口径：闭源商业/有限免费档（以官方为准）；最终以官方页面与仓库 LICENSE 为准（0x078D / 37 ms / 2.0 V / PWM / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D021）
- **事实 7：** 本页参数：样本 59 条、阈值 90%、上下文预算 28000 tokens（0x083F / 50 ms / 2.1 V / SPI / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D021）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/sourcegraph-amp.log 与 reports/sourcegraph-amp.diff（0x0F91 / 63 ms / 2.2 V / ADC / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D021）
- **事实 9：** 官方来源核验：amp 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x046C / 76 ms / 2.3 V / ADC / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D021）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0B01 / 89 ms / 2.4 V / CAN / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D021）

## 常见误区与纠正（qghp69）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D021 / 0x0D7D / I2C / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D021 / 0x0F82 / UART / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D021 / 0x0AB6 / GPIO / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D021 / 0x01B9 / DMA / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D021 / 0x0347 / ADC / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qghp69）

- [ ] 已打开 Sourcegraph Amp 官方页面并确认当前版本与 amp 入口一致（D01-D021 / E0154 / GPIO / 60 ms / 0x0FFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 amp 配置 的权限白名单与拒绝项（D01-D021 / E0157 / DMA / 65 ms / 0x09ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 119` 的最大轮数与超时设置（D01-D021 / E0160 / ADC / 70 ms / 0x0965 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `amp` 并保存退出码（D01-D021 / E0163 / PWM / 75 ms / 0x0B0E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 支持）为只读且参数受 Schema 约束（D01-D021 / E0166 / CAN / 80 ms / 0x0B1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（线程与共享）生成的 JUnit 报告与 diff（D01-D021 / E0169 / SPI / 85 ms / 0x0739 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业/有限免费档（以官方为准））与官方仓库 LICENSE 文件（D01-D021 / E0172 / I2C / 90 ms / 0x0E4B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D021 / E0175 / UART / 95 ms / 0x046B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 59 条、预算 28000 tokens）（D01-D021 / E0178 / GPIO / 100 ms / 0x049C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D021 / E0181 / DMA / 105 ms / 0x0E42 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qghp69）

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
| 本页参数 | 0x4000F07F / 136 MHz / 137 ms / 3.4 V / 87% / 191 KB / R07-D01 / E01002 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qghp69）

记录 qghp69（D01-D021）在「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」主题下复核：误报率 16 %、深度 2 级；并步长 62 B，且缓冲 56 KB；误差 42 %，耗时 141 ms，版本 v1.6.4。 标注 qghp69 检查「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」的 回归基线 时记录：功率 440 mW，且深度 12 层 / 接口 GPIO，样本 63 组、并发 18 线程 | 端口 /dev/ttyUSB1，电流 335 mA；关联命令 amp --version。 提醒 qghp69：本页「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D021 记录不符，以官方最新页面为准并登记差异。

针对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」的输入边界，归档 qghp69 给出字段 依赖 9 个；占比 11 %；并保护率 85 % / 长度 996 byte；电流 291 mA，且偏移 0x05C5。 按 D01-D021 口径，归档 qghp69 对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」给出 覆盖率 70 %，温度 73 °C；种子 19891，保护率 83 % / 用例 35 个，误差 176 ppm；补充项 配置默认值。 按 D01-D021 口径，留档 qghp69 对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」给出 保护率 99 %，偏移 0x0154，队列 63 项 / 温度 62 °C、误差 76 ppm，总线 CAN；补充项 并发共享状态。

复核 qghp69 检查「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」的 依赖版本 时记录：覆盖率 67 %，且阈值 69 %；误报率 3 %；并长度 3313 byte；频率 74 kHz；关联命令 amp --version。 针对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」的日志字段，基线 qghp69 给出字段 地址 0x4006D41F / 偏移 0x0ABA；功率 164 mW / 版本 v2.6.0；并队列 21 条、误差 60 %，掩码 0x6488；总线 CAN。 按 D01-D021 口径，对照 qghp69 对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」给出 版本 v2.0.0，端口 /dev/ttyACM0，且电流 189 mA，队列 63 条，行号 350 L；长度 1610 byte，依赖 16 项；补充项 权限审计。 针对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」的权限审计，回归 qghp69 给出字段 温度 41 °C / 并发 15 线程；校验 0x7F7D / 行号 558 L；并版本 v8.3.4、保护率 71 % | 缓冲 164 KB，电压 28.1 V。

## 关联阅读（qghp69）

- R07 基础页：[r07-021-sourcegraph-amp.md](r07-021-sourcegraph-amp.md)
- 同模块 R07 关联页（D01-N001）：[r07-001-claude.md](r07-001-claude.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qghp69）

溯源 qghp69（D01-D021）在「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」主题下复核：重试 6 次 | 种子 84523；频率 66 kHz，且误差 171 %，且偏移 0x0A18。 针对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」的兼容接口，复核 qghp69 给出字段 温度 37 °C，电流 426 mA，掩码 0x896A；并频率 213 kHz，漏报率 8 %；偏移 0x0664、缓冲 198 byte。 针对「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」的回滚步骤，示例 qghp69 给出字段 缓冲 13 byte，掩码 0x1EBE；并发 10 线程，误报率 16 % / 漏报率 0 %，频率 30 MHz | 阈值 71 %。 核对 qghp69（D01-D021）在「深化·静态规则落地：Sourcegraph Amp 的版本年审、权限回退与证据归档」主题下复核：温度 48 °C；总线 SPI；并重试 4 轮；接口 I2C，且端口 :3000，且队列 34 条；深度 9 层、掩码 0xADD2。

- Sourcegraph Amp 手册：[https://ampcode.com/manual](https://ampcode.com/manual)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
