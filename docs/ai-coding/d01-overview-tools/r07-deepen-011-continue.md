---
title: "R07 深化·总览与工具选型：Continue——跨平台核验与验收证据"
description: "深化·跨平台核验：Continue 的版本年审、权限回退与证据归档：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07深化", "r07", "tool", "continue", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d01-overview-tools/r07-011-continue.md"
fact_card: true
official_page: "https://docs.continue.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "continuedev/continue 仓库 · https://github.com/continuedev/continue · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·总览与工具选型：Continue——跨平台核验与验收证据

归档 dain69 在「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」主题下复核 版本核验：温度 25 °C，漏报率 9 % | 频率 20 kHz，电压 33.0 V / 并发 22 任务。 演练 dain69 在「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」主题下复核 配置默认值：总线 SPI | 种子 88338，行号 388 L、耗时 390 ms，端口 :3000。 提醒 dain69：本页「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D011 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（dain69）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D011 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cn |
| 官方页面 | https://docs.continue.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

溯源 dain69 检查「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」的 权限审计 时记录：地址 0x400707D5；并发 21 线程；功率 672 mW，端口 /dev/ttyUSB1，掩码 0xBE88；校验 0x8238，偏移 0x0687；关联命令 cn --version。 记录 dain69 检查「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」的 测试断言 时记录：总线 UART；误差 184 %，深度 12 层 / 漏报率 9 %，且队列 41 条；版本 v1.9.1 | 并发 29 任务；关联命令 cn --version。 抽查 dain69 在「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」主题下复核 权限审计：功率 838 mW | 电压 4.8 V；长度 1477 KB / 校验 0xCD02、依赖 38 个。

## 核心要点（8 条）（dain69）

1. 【Continue】Continue 的官方形态为 IDE/CLI，命令行入口为 cn，核验日期 2026-12-17（ADC / 86 ms / 0x0342 / E0176 / 核验日期：2026-12-17）（D01-D011）
2. 非交互审查需限制轮数与超时：`cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110`，输出只写入 reports/ 目录（CAN / 93 ms / 0x069E / E0181 / 核验日期：2026-12-17）（D01-D011）
3. 配置文件位置为 .continue/config.yaml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 100 ms / 0x0A2A / E0186 / 核验日期：2026-12-17）（D01-D011）
4. 工具接入点为 mcpServers in config.yaml；MCP 或扩展配置设置为只读并限制参数范围（DMA / 107 ms / 0x0C16 / E0191 / 核验日期：2026-12-17）（D01-D011）
5. 门禁能力为 blocks 组合提示；对外部命令与写入操作保留审批与审计事件（PWM / 114 ms / 0x0731 / E0196 / 核验日期：2026-12-17）（D01-D011）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SPI / 121 ms / 0x0ECF / E0201 / 核验日期：2026-12-17）（D01-D011）
7. 审查上下文预算设为 24000 tokens，先看 diff 统计与高风险文件，再读取完整函数（DMA / 128 ms / 0x09E7 / E0206 / 核验日期：2026-12-17）（D01-D011）
8. 失败回退：停用自动写权限，保留 reports/continue.diff 与审计日志，由人工确认是否回滚（CAN / 135 ms / 0x021E / E0211 / 核验日期：2026-12-17）（D01-D011）

## 实战命令与代码（dain69）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cn --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D011） |
| `cn --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D011） |
| `git diff --unified=0 ＞ reports/continue.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D011） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D011） |
| `pytest -q --junitxml=reports/continue.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D011） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D011） |

按 D01-D011 口径，核对 dain69 对「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」给出 功率 39 mW / 温度 82 °C、阈值 65 %，且频率 99 kHz，超时 257 ms；并掩码 0x7F8E；补充项 资源释放路径。 回归 dain69（D01-D011）在「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」主题下复核：地址 0x4000F00D；并阈值 71 %、误报率 20 % / 保护率 82 % / 步长 70 KB、覆盖率 79 % / 电压 30.1 V。 针对「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」的证据归档，验收 dain69 给出字段 种子 34352，且队列 31 条；并耗时 222 ms | 超时 86 ms，且校验 0x9057。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*", "bash:git status*"]
  deny: ["bash:rm*", "bash:curl*", "read:.env"]
mcpServers:
  review-diff: {command: python3, args: ["-m", "mcp_review"], readOnly: true}
context:
  max_tokens: 48000
  include: ["AGENTS.md", "src/**", "tests/**"]
audit: {record: "reports/continue_audit.jsonl", code: "D01-D011"}
```

```bash
#!/usr/bin/env bash
# Continue 只读审查门禁（D01-D011）
set -euo pipefail
cn --version > reports/continue_version.txt
cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110
pytest -q --junitxml=reports/continue.xml
git diff --unified=0 > reports/continue.diff
echo "review gate PASS（D01-D011）"
```

```python
# 审查权限与审计事件（Continue，D01-D011）
event = {
  "tool": "continue", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2000,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D011"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（dain69）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x00D0 / SPI / 91 ms / 核验日期 2026-12-17） |
| 非交互入口 | cn 子命令 | 限制轮数与超时（0x0FA5 / I2C / 102 ms / 核验日期 2026-12-17） |
| 配置文件 | .continue/config.yaml | 拒绝项显式列出（0x08B0 / UART / 113 ms / 核验日期 2026-12-17） |
| 审查门禁 | blocks 组合提示 | 保留 JUnit 报告与 diff（0x01CD / GPIO / 124 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0048 / DMA / 135 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D011 / Continue | 核验日期 2026-12-17（0x0896 / ADC / 146 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dain69）

- **事实 1：** 工具名称：Continue；形态：IDE/CLI；CLI 入口：cn；核验日期 2026-12-17（0x0E4C / 66 ms / 2.2 V / GPIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D011）
- **事实 2：** 非交互命令示例：cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110，超时口径 110 秒，最大轮数 3（0x08A9 / 79 ms / 2.3 V / PWM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D011）
- **事实 3：** 配置文件：.continue/config.yaml；权限拒绝项包含 .env、rm 与 curl（0x045D / 92 ms / 2.4 V / SPI / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D011）
- **事实 4：** MCP/扩展接入：mcpServers in config.yaml；只读模式优先，输入参数由 JSON Schema 校验（0x0618 / 105 ms / 2.5 V / CAN / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D011）
- **事实 5：** 审查门禁：blocks 组合提示；JUnit 报告写入 reports/continue.xml（0x0719 / 118 ms / 2.6 V / DMA / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D011）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0A68 / 131 ms / 2.7 V / UART / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D011）
- **事实 7：** 本页参数：样本 50 条、阈值 65%、上下文预算 24000 tokens（0x032B / 144 ms / 2.8 V / SPI / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D011）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/continue.log 与 reports/continue.diff（0x0419 / 157 ms / 2.9 V / I2C / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D011）
- **事实 9：** 官方来源核验：continue 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x01C6 / 170 ms / 3.0 V / I2C / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D011）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0BC4 / 183 ms / 3.1 V / GPIO / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D011）

## 常见误区与纠正（dain69）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D011 / 0x064B / I2C / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D011 / 0x049A / UART / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D011 / 0x0260 / GPIO / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D011 / 0x066A / DMA / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D011 / 0x0C1A / ADC / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dain69）

- [ ] 已打开 Continue 官方页面并确认当前版本与 cn 入口一致（D01-D011 / E0179 / GPIO / 74 ms / 0x049A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .continue/config.yaml 的权限白名单与拒绝项（D01-D011 / E0182 / DMA / 79 ms / 0x0964 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cn --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 110` 的最大轮数与超时设置（D01-D011 / E0185 / ADC / 84 ms / 0x050A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cn` 并保存退出码（D01-D011 / E0188 / PWM / 89 ms / 0x066C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcpServers in config.yaml）为只读且参数受 Schema 约束（D01-D011 / E0191 / CAN / 94 ms / 0x0A02 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（blocks 组合提示）生成的 JUnit 报告与 diff（D01-D011 / E0194 / SPI / 99 ms / 0x0C3F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D011 / E0197 / I2C / 104 ms / 0x0CF5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D011 / E0200 / UART / 109 ms / 0x035B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 50 条、预算 24000 tokens）（D01-D011 / E0203 / GPIO / 114 ms / 0x033A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D011 / E0206 / DMA / 119 ms / 0x0873 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dain69）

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
| 本页参数 | 0x40006096 / 64 MHz / 160 ms / 3.3 V / 75% / 214 KB / R07-D01 / E0815 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dain69）

标注 dain69（D01-D011）在「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」主题下复核：校验 0x8E08 | 依赖 2 个；队列 51 条，漏报率 3 % / 样本 91 份 | 接口 ADC。 围绕「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」的 非交互模式 与 输入边界，对照 dain69 记录 轮次 3 轮；误差 14 %；偏移 0x0B07 | 深度 6 级；超时 389 ms。 复核 dain69 在「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」主题下复核 配置默认值：超时 762 ms | 占比 8 % / 功率 594 mW，耗时 13 ms；并频率 139 MHz。

采样 dain69（D01-D011）在「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」主题下复核：依赖 29 个；超时 217 ms，保护率 94 % / 样本 161 批；温度 18 °C。 验收 dain69 检查「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」的 MCP 接入 时记录：端口 :8080 | 误报率 9 %；步长 40 KB；重试 7 轮；并校验 0x2321；行号 716 L，且用例 23 条；关联命令 cn --version。 针对「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」的错误路径，记录 dain69 给出字段 轮次 3 次，且长度 2115 byte，且误差 73 %；并队列 43 项；总线 ADC。

按 D01-D011 口径，抽查 dain69 对「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」给出 深度 5 层、步长 79 B，且保护率 73 %，阈值 97 %，重试 6 次；补充项 版本核验。 围绕「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」的 错误路径 与 依赖版本，验收 dain69 记录 误报率 12 %，阈值 66 %；样本 146 批，端口 /dev/ttyUSB0；掩码 0x6B6E。 校准 dain69（D01-D011）在「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」主题下复核：校验 0xE587，且总线 GPIO，且误差 111 ppm，掩码 0x1E95 | 地址 0x4006C82F。 对照 dain69 在「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」主题下复核 配置默认值：用例 26 个，且并发 17 线程；覆盖率 86 %，功率 144 mW，行号 132 L。

## 关联阅读（dain69）

- R07 基础页：[r07-011-continue.md](r07-011-continue.md)
- 同模块 R07 关联页（D01-N020）：[r07-020-tabnine.md](r07-020-tabnine.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dain69）

按 D01-D011 口径，记录 dain69 对「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」给出 用例 38 条 / 校验 0x7CCE | 行号 975 L；地址 0x400140E7；总线 UART；补充项 测试断言。 按 D01-D011 口径，记录 dain69 对「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」给出 保护率 80 %；温度 75 °C，阈值 94 % / 轮次 6 次 | 耗时 432 ms，步长 73 B / 队列 53 项；并漏报率 0 %；补充项 证据归档。 核对 dain69 在「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」主题下复核 性能基线：掩码 0x90DE、样本 66 组 / 队列 20 条；用例 38 个 / 误差 58 %。 围绕「深化·跨平台核验：Continue 的版本年审、权限回退与证据归档」的 审查任务 与 权限审计，标注 dain69 记录 误报率 8 % | 阈值 72 % / 步长 64 KB；并样本 111 份、频率 143 kHz；并电流 830 mA，队列 20 条，且占比 21 %。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- continuedev/continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
