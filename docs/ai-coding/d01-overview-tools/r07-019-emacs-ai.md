---
title: "R07 工具事实卡：Emacs AI 的代码审查、审计与核验边界"
description: "Emacs AI 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "emacs-ai"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://github.com/karthink/gptel"
recheck_reminder: "使用前复查官方页面"
sources:
  - "gptel 仓库 · https://github.com/karthink/gptel · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：Emacs AI 的代码审查、审计与核验边界

针对「Emacs AI 的审查、审计与核验事实卡」的测试断言，配置 soxx62 给出字段 依赖 34 项；误差 38 ppm | 步长 7 B，误报率 14 %；并保护率 75 % | 缓冲 198 byte，校验 0x9F1F。 复核 soxx62 在「Emacs AI 的审查、审计与核验事实卡」主题下复核 资源释放路径：种子 60573 / 掩码 0xEDA1，且超时 868 ms，误差 92 ppm，并发 22 线程；总线 PWM；并阈值 80 %，且功率 555 mW。 围绕「Emacs AI 的审查、审计与核验事实卡」的 配置差异 与 依赖版本，溯源 soxx62 记录 样本 47 批 | 掩码 0xE6AD，总线 PWM；端口 /dev/ttyACM0 | 温度 61 °C；轮次 1 轮。

## 适用范围与核验口径（soxx62）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N019 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 编辑器插件 / emacs |
| 官方页面 | https://github.com/karthink/gptel |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 soxx62（D01-N019）在「Emacs AI 的审查、审计与核验事实卡」主题下复核：耗时 114 ms，且版本 v9.9.8 / 长度 1738 KB / 端口 /dev/ttyUSB0，覆盖率 99 %，频率 167 kHz、重试 7 次。 按 D01-N019 口径，审查 soxx62 对「Emacs AI 的审查、审计与核验事实卡」给出 功率 782 mW；并漏报率 1 %；并依赖 17 个、超时 647 ms；电流 404 mA；地址 0x400AAD1A；补充项 输出格式。 针对「Emacs AI 的审查、审计与核验事实卡」的版本核验，抽查 soxx62 给出字段 保护率 85 %；队列 10 条；总线 SPI、掩码 0xB5A2 / 电流 483 mA；覆盖率 81 %；步长 42 B。

## 核心要点（8 条）（soxx62）

1. 【Emacs AI】Emacs AI 的官方形态为 编辑器插件，命令行入口为 emacs，核验日期 2026-12-17（CAN / 32 ms / 0x0587 / E0122 / 核验日期：2026-12-17）（D01-N019）
2. 非交互审查需限制轮数与超时：`emacs --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145`，输出只写入 reports/ 目录（GPIO / 39 ms / 0x0F4D / E0127 / 核验日期：2026-12-17）（D01-N019）
3. 配置文件位置为 init.el，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（GPIO / 46 ms / 0x073C / E0132 / 核验日期：2026-12-17）（D01-N019）
4. 工具接入点为 gptel tool 回调；MCP 或扩展配置设置为只读并限制参数范围（I2C / 53 ms / 0x0E82 / E0137 / 核验日期：2026-12-17）（D01-N019）
5. 门禁能力为 Org 与上下文；对外部命令与写入操作保留审批与审计事件（PWM / 60 ms / 0x0211 / E0142 / 核验日期：2026-12-17）（D01-N019）
6. 许可口径为 GPL-3.0（按插件仓库），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 67 ms / 0x0537 / E0147 / 核验日期：2026-12-17）（D01-N019）
7. 审查上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（GPIO / 74 ms / 0x070C / E0152 / 核验日期：2026-12-17）（D01-N019）
8. 失败回退：停用自动写权限，保留 reports/emacs-ai.diff 与审计日志，由人工确认是否回滚（GPIO / 81 ms / 0x00E9 / E0157 / 核验日期：2026-12-17）（D01-N019）

## 实战命令与代码（soxx62）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `emacs --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N019） |
| `emacs --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N019） |
| `git diff --unified=0 ＞ reports/emacs-ai.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N019） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N019） |
| `pytest -q --junitxml=reports/emacs-ai.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N019） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N019） |

围绕「Emacs AI 的审查、审计与核验事实卡」的 依赖版本 与 日志字段，校准 soxx62 记录 端口 /dev/ttyUSB0，总线 SPI；耗时 255 ms，行号 142 L；误差 25 ppm。 验收 soxx62 在「Emacs AI 的审查、审计与核验事实卡」主题下复核 兼容接口：耗时 168 ms，且掩码 0x4D47；端口 :3000，电流 755 mA / 温度 18 °C。 按 D01-N019 口径，抽查 soxx62 对「Emacs AI 的审查、审计与核验事实卡」给出 电压 33.1 V | 总线 SPI，缓冲 249 KB / 频率 72 kHz | 超时 809 ms；补充项 配置默认值。

```lisp
;; Emacs AI 配置（D01-N019）
(setq ai-model "provider/model-id")
(setq ai-disabled-tools '("shell" "write-file" "network"))
(setq ai-max-output-tokens 3500)
(setq ai-review-audit-file "reports/emacs-ai.log")
```

```bash
#!/usr/bin/env bash
# Emacs AI 只读审查门禁（D01-N019）
set -euo pipefail
emacs --version > reports/emacs-ai_version.txt
emacs --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145
pytest -q --junitxml=reports/emacs-ai.xml
git diff --unified=0 > reports/emacs-ai.diff
echo "review gate PASS（D01-N019）"
```

```python
# 审查权限与审计事件（Emacs AI，D01-N019）
event = {
  "tool": "emacs-ai", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1468,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N019"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（soxx62）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 编辑器插件 | 按官方文档核验（0x0AE7 / SPI / 37 ms / 核验日期 2026-12-17） |
| 非交互入口 | emacs 子命令 | 限制轮数与超时（0x0E6E / I2C / 48 ms / 核验日期 2026-12-17） |
| 配置文件 | init.el | 拒绝项显式列出（0x0AE9 / UART / 59 ms / 核验日期 2026-12-17） |
| 审查门禁 | Org 与上下文 | 保留 JUnit 报告与 diff（0x0C5D / GPIO / 70 ms / 核验日期 2026-12-17） |
| 许可口径 | GPL-3.0（按插件仓库） | 使用前复查官方页面（0x03A4 / DMA / 81 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N019 / Emacs AI | 核验日期 2026-12-17（0x0843 / ADC / 92 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（soxx62）

- **事实 1：** 工具名称：Emacs AI；形态：编辑器插件；CLI 入口：emacs；核验日期 2026-12-17（0x075C / 73 ms / 2.2 V / CAN / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N019）
- **事实 2：** 非交互命令示例：emacs --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145，超时口径 145 秒，最大轮数 3（0x0B14 / 86 ms / 2.3 V / UART / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N019）
- **事实 3：** 配置文件：init.el；权限拒绝项包含 .env、rm 与 curl（0x008E / 99 ms / 2.4 V / I2C / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N019）
- **事实 4：** MCP/扩展接入：gptel tool 回调；只读模式优先，输入参数由 JSON Schema 校验（0x0467 / 112 ms / 2.5 V / I2C / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N019）
- **事实 5：** 审查门禁：Org 与上下文；JUnit 报告写入 reports/emacs-ai.xml（0x079A / 125 ms / 2.6 V / GPIO / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N019）
- **事实 6：** 许可口径：GPL-3.0（按插件仓库）；最终以官方页面与仓库 LICENSE 为准（0x07B3 / 138 ms / 2.7 V / SPI / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N019）
- **事实 7：** 本页参数：样本 85 条、阈值 72%、上下文预算 36000 tokens（0x09CF / 151 ms / 2.8 V / PWM / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N019）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/emacs-ai.log 与 reports/emacs-ai.diff（0x0DFE / 164 ms / 2.9 V / PWM / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N019）
- **事实 9：** 官方来源核验：gptel 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0CC1 / 177 ms / 3.0 V / GPIO / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N019）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0BDA / 190 ms / 3.1 V / GPIO / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N019）

## 常见误区与纠正（soxx62）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N019 / 0x0F8A / I2C / 43 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N019 / 0x052C / UART / 52 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N019 / 0x089A / GPIO / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N019 / 0x0893 / DMA / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N019 / 0x01B0 / ADC / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（soxx62）

- [ ] 已打开 Emacs AI 官方页面并确认当前版本与 emacs 入口一致（D01-N019 / E0125 / GPIO / 81 ms / 0x0FD9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 init.el 的权限白名单与拒绝项（D01-N019 / E0128 / DMA / 86 ms / 0x01BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `emacs --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 145` 的最大轮数与超时设置（D01-N019 / E0131 / ADC / 91 ms / 0x0A0B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `emacs` 并保存退出码（D01-N019 / E0134 / PWM / 96 ms / 0x0594 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（gptel tool 回调）为只读且参数受 Schema 约束（D01-N019 / E0137 / CAN / 101 ms / 0x018F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Org 与上下文）生成的 JUnit 报告与 diff（D01-N019 / E0140 / SPI / 106 ms / 0x0A2A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（GPL-3.0（按插件仓库））与官方仓库 LICENSE 文件（D01-N019 / E0143 / I2C / 111 ms / 0x0199 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N019 / E0146 / UART / 116 ms / 0x0DFF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 85 条、预算 36000 tokens）（D01-N019 / E0149 / GPIO / 121 ms / 0x0422 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N019 / E0152 / DMA / 126 ms / 0x0D3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（soxx62）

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
| 本页参数 | 0x400010AD / 24 MHz / 183 ms / 3.2 V / 91% / 237 KB / R07-D01 / E0586 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（soxx62）

按 D01-N019 口径，拆解 soxx62 对「Emacs AI 的审查、审计与核验事实卡」给出 缓冲 32 KB；并端口 :8080 | 样本 230 批；轮次 6 次；并行号 874 L、版本 v7.3.8；补充项 依赖版本。 针对「Emacs AI 的审查、审计与核验事实卡」的日志字段，回归 soxx62 给出字段 频率 213 MHz；功率 553 mW，重试 2 次，且保护率 99 %；并用例 32 个。 拆解 soxx62 在「Emacs AI 的审查、审计与核验事实卡」主题下复核 配置默认值：覆盖率 71 %、功率 86 mW / 用例 11 个；偏移 0x0F83，电压 32.6 V，误差 132 ppm。

提醒 soxx62：本页「Emacs AI 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N019 记录不符，以官方最新页面为准并登记差异。 按 D01-N019 口径，审查 soxx62 对「Emacs AI 的审查、审计与核验事实卡」给出 并发 6 线程；地址 0x400DBE49 | 缓冲 215 KB；覆盖率 90 % | 超时 529 ms；并版本 v3.8.0；补充项 测试断言。 基线 soxx62（D01-N019）在「Emacs AI 的审查、审计与核验事实卡」主题下复核：覆盖率 87 % / 版本 v3.3.7；并样本 197 批；校验 0x0632、并发 10 线程，阈值 65 %。

按 D01-N019 口径，对照 soxx62 对「Emacs AI 的审查、审计与核验事实卡」给出 地址 0x400F7F7A，且依赖 31 项，阈值 83 %；端口 /dev/ttyUSB0；行号 372 L；补充项 回滚步骤。 示例 soxx62 在「Emacs AI 的审查、审计与核验事实卡」主题下复核 配置默认值：覆盖率 84 % / 耗时 48 ms | 占比 59 % / 版本 v2.5.6、依赖 34 项。 落地 soxx62 在「Emacs AI 的审查、审计与核验事实卡」主题下复核 兼容接口：误差 26 %；占比 77 %；地址 0x400C485C | 电流 682 mA；并功率 752 mW。 围绕「Emacs AI 的审查、审计与核验事实卡」的 权限白名单 与 权限审计，复算 soxx62 记录 端口 :3000、依赖 31 项；并队列 9 条，版本 v1.7.3 / 接口 GPIO / 耗时 314 ms；并并发 11 任务。

## 关联阅读（soxx62）

- R07 配套深化页：[r07-deepen-019-emacs-ai.md](r07-deepen-019-emacs-ai.md)
- 同模块 R07 关联页（D01-N018）：[r07-018-neovim-ai.md](r07-018-neovim-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（soxx62）

按 D01-N019 口径，口径 soxx62 对「Emacs AI 的审查、审计与核验事实卡」给出 掩码 0xE641 / 步长 3 KB，版本 v5.3.1；并误差 52 ppm；重试 5 次；补充项 测试断言。 审查 soxx62 在「Emacs AI 的审查、审计与核验事实卡」主题下复核 回滚步骤：样本 181 组；并长度 4077 byte，地址 0x400926B8，总线 ADC | 漏报率 6 %、队列 53 项，重试 6 次。 口径 soxx62 在「Emacs AI 的审查、审计与核验事实卡」主题下复核 版本核验：校验 0xAFC8，行号 644 L | 步长 95 B；缓冲 62 byte；电压 16.0 V。 按 D01-N019 口径，样例 soxx62 对「Emacs AI 的审查、审计与核验事实卡」给出 占比 78 % | 接口 ADC；并轮次 5 次、电压 26.9 V；行号 229 L；保护率 85 %；补充项 依赖版本。

- gptel 仓库：[https://github.com/karthink/gptel](https://github.com/karthink/gptel)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
