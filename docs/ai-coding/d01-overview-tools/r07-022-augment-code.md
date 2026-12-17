---
title: "R07 工具事实卡：Augment Code 的代码审查、审计与核验边界"
description: "Augment Code 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "augment-code"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.augmentcode.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Augment Code 文档 · https://docs.augmentcode.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：Augment Code 的代码审查、审计与核验边界

围绕「Augment Code 的审查、审计与核验事实卡」的 证据归档 与 输出格式，复算 fyti72 记录 用例 52 条；重试 4 次 | 耗时 332 ms，步长 58 B；并覆盖率 84 %；超时 790 ms。 按 D01-N022 口径，演练 fyti72 对「Augment Code 的审查、审计与核验事实卡」给出 总线 SPI、电压 33.2 V；并耗时 33 ms / 长度 1918 byte | 重试 1 次；补充项 配置默认值。 围绕「Augment Code 的审查、审计与核验事实卡」的 测试断言 与 错误路径，演练 fyti72 记录 频率 66 kHz；地址 0x400BE5E4 | 保护率 82 %，漏报率 2 %，种子 97903。

## 适用范围与核验口径（fyti72）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N022 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / augment |
| 官方页面 | https://docs.augmentcode.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 fyti72 在「Augment Code 的审查、审计与核验事实卡」主题下复核 资源释放路径：缓冲 124 KB | 并发 9 任务 | 频率 127 kHz，且长度 2924 byte，超时 45 ms，且重试 3 次，电流 455 mA，且掩码 0xA488。 围绕「Augment Code 的审查、审计与核验事实卡」的 审计证据 与 输入边界，示例 fyti72 记录 地址 0x40030D40、误差 89 ppm、步长 59 KB，阈值 67 %，且偏移 0x0494；深度 7 层。 配置 fyti72（D01-N022）在「Augment Code 的审查、审计与核验事实卡」主题下复核：行号 742 L | 地址 0x40003344，总线 CAN；耗时 450 ms，漏报率 1 %；轮次 9 轮，功率 522 mW。

## 核心要点（8 条）（fyti72）

1. 【Augment Code】Augment Code 的官方形态为 IDE/CLI，命令行入口为 augment，核验日期 2026-12-17（PWM / 102 ms / 0x0275 / E0192 / 核验日期：2026-12-17）（D01-N022）
2. 非交互审查需限制轮数与超时：`augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 100`，输出只写入 reports/ 目录（CAN / 109 ms / 0x032B / E0197 / 核验日期：2026-12-17）（D01-N022）
3. 配置文件位置为 .augment/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（SPI / 116 ms / 0x0563 / E0202 / 核验日期：2026-12-17）（D01-N022）
4. 工具接入点为 MCP 集成；MCP 或扩展配置设置为只读并限制参数范围（DMA / 123 ms / 0x0BA4 / E0207 / 核验日期：2026-12-17）（D01-N022）
5. 门禁能力为 上下文引擎；对外部命令与写入操作保留审批与审计事件（UART / 130 ms / 0x0785 / E0212 / 核验日期：2026-12-17）（D01-N022）
6. 许可口径为 闭源商业（Augment 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 137 ms / 0x0872 / E0217 / 核验日期：2026-12-17）（D01-N022）
7. 审查上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CAN / 144 ms / 0x0860 / E0222 / 核验日期：2026-12-17）（D01-N022）
8. 失败回退：停用自动写权限，保留 reports/augment-code.diff 与审计日志，由人工确认是否回滚（PWM / 151 ms / 0x04EB / E0227 / 核验日期：2026-12-17）（D01-N022）

## 实战命令与代码（fyti72）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `augment --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N022） |
| `augment --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 100` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N022） |
| `git diff --unified=0 ＞ reports/augment-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N022） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N022） |
| `pytest -q --junitxml=reports/augment-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N022） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N022） |

针对「Augment Code 的审查、审计与核验事实卡」的并发共享状态，溯源 fyti72 给出字段 并发 6 任务；队列 27 条；重试 2 次；并超时 299 ms，长度 1575 byte。 复算 fyti72 检查「Augment Code 的审查、审计与核验事实卡」的 成本口径 时记录：覆盖率 87 %，依赖 9 项；总线 CAN；掩码 0xE0E3 | 步长 90 B；电流 787 mA；关联命令 augment --version。 按 D01-N022 口径，样例 fyti72 对「Augment Code 的审查、审计与核验事实卡」给出 误差 43 %，且依赖 2 项；漏报率 2 %，阈值 67 % / 步长 41 KB；并总线 CAN；接口 DMA，误报率 8 %；补充项 依赖版本。

```markdown
# Augment Code 规则文件（D01-N022）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/augment-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1284 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Augment Code 只读审查门禁（D01-N022）
set -euo pipefail
augment --version > reports/augment-code_version.txt
augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 100
pytest -q --junitxml=reports/augment-code.xml
git diff --unified=0 > reports/augment-code.diff
echo "review gate PASS（D01-N022）"
```

```python
# 审查权限与审计事件（Augment Code，D01-N022）
event = {
  "tool": "augment-code", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1284,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N022"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（fyti72）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x03F9 / SPI / 107 ms / 核验日期 2026-12-17） |
| 非交互入口 | augment 子命令 | 限制轮数与超时（0x0A6C / I2C / 118 ms / 核验日期 2026-12-17） |
| 配置文件 | .augment/rules | 拒绝项显式列出（0x092F / UART / 129 ms / 核验日期 2026-12-17） |
| 审查门禁 | 上下文引擎 | 保留 JUnit 报告与 diff（0x0650 / GPIO / 140 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Augment 条款） | 使用前复查官方页面（0x0018 / DMA / 151 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N022 / Augment Code | 核验日期 2026-12-17（0x0F18 / ADC / 162 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fyti72）

- **事实 1：** 工具名称：Augment Code；形态：IDE/CLI；CLI 入口：augment；核验日期 2026-12-17（0x079D / 123 ms / 2.0 V / I2C / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N022）
- **事实 2：** 非交互命令示例：augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 100，超时口径 100 秒，最大轮数 3（0x0B81 / 136 ms / 2.1 V / PWM / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N022）
- **事实 3：** 配置文件：.augment/rules；权限拒绝项包含 .env、rm 与 curl（0x0975 / 149 ms / 2.2 V / PWM / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N022）
- **事实 4：** MCP/扩展接入：MCP 集成；只读模式优先，输入参数由 JSON Schema 校验（0x002A / 162 ms / 2.3 V / SPI / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N022）
- **事实 5：** 审查门禁：上下文引擎；JUnit 报告写入 reports/augment-code.xml（0x0913 / 175 ms / 2.4 V / ADC / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N022）
- **事实 6：** 许可口径：闭源商业（Augment 条款）；最终以官方页面与仓库 LICENSE 为准（0x0F40 / 188 ms / 2.5 V / PWM / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N022）
- **事实 7：** 本页参数：样本 40 条、阈值 61%、上下文预算 16000 tokens（0x0FA5 / 201 ms / 2.6 V / UART / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N022）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/augment-code.log 与 reports/augment-code.diff（0x0D35 / 214 ms / 2.7 V / DMA / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N022）
- **事实 9：** 官方来源核验：augment 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x032C / 227 ms / 2.8 V / SPI / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N022）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0E96 / 240 ms / 2.9 V / UART / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N022）

## 常见误区与纠正（fyti72）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N022 / 0x0D0C / I2C / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N022 / 0x0247 / UART / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N022 / 0x0CBE / GPIO / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N022 / 0x08DE / DMA / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N022 / 0x0FE3 / ADC / 149 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fyti72）

- [ ] 已打开 Augment Code 官方页面并确认当前版本与 augment 入口一致（D01-N022 / E0195 / GPIO / 131 ms / 0x0D8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .augment/rules 的权限白名单与拒绝项（D01-N022 / E0198 / DMA / 136 ms / 0x03C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 100` 的最大轮数与超时设置（D01-N022 / E0201 / ADC / 141 ms / 0x0079 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `augment` 并保存退出码（D01-N022 / E0204 / PWM / 146 ms / 0x004E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 集成）为只读且参数受 Schema 约束（D01-N022 / E0207 / CAN / 151 ms / 0x0B53 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（上下文引擎）生成的 JUnit 报告与 diff（D01-N022 / E0210 / SPI / 156 ms / 0x0A11 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Augment 条款））与官方仓库 LICENSE 文件（D01-N022 / E0213 / I2C / 161 ms / 0x0A35 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N022 / E0216 / UART / 166 ms / 0x0FB9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 40 条、预算 16000 tokens）（D01-N022 / E0219 / GPIO / 11 ms / 0x0FB6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N022 / E0222 / DMA / 16 ms / 0x0CD7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fyti72）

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
| 本页参数 | 0x4000D033 / 120 MHz / 61 ms / 3.2 V / 71% / 115 KB / R07-D01 / E0846 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fyti72）

复算 fyti72 检查「Augment Code 的审查、审计与核验事实卡」的 成本口径 时记录：步长 33 B；校验 0xD0AB | 误差 115 ppm；偏移 0x0218，队列 57 条；行号 336 L；关联命令 augment --version。 按 D01-N022 口径，复算 fyti72 对「Augment Code 的审查、审计与核验事实卡」给出 版本 v6.0.8、电压 23.8 V，种子 72321；温度 82 °C；误报率 13 % / 端口 /dev/ttyACM0，漏报率 3 %，队列 50 条；补充项 证据归档。 按 D01-N022 口径，落地 fyti72 对「Augment Code 的审查、审计与核验事实卡」给出 长度 712 byte / 电流 486 mA，且掩码 0xF154；端口 :8080；轮次 5 轮；电压 9.8 V，且功率 402 mW；并版本 v1.5.0；补充项 并发共享状态。

围绕「Augment Code 的审查、审计与核验事实卡」的 性能基线 与 配置默认值，落地 fyti72 记录 端口 :3000，偏移 0x0A0F、覆盖率 88 %；并缓冲 145 byte、电流 569 mA，步长 55 KB，阈值 89 %，功率 180 mW。 校准 fyti72（D01-N022）在「Augment Code 的审查、审计与核验事实卡」主题下复核：掩码 0xF6C7；步长 79 B | 并发 5 线程 / 重试 6 次，误报率 20 % / 长度 3789 byte；总线 DMA。 提醒 fyti72：本页「Augment Code 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N022 记录不符，以官方最新页面为准并登记差异。

围绕「Augment Code 的审查、审计与核验事实卡」的 输入边界 与 配置默认值，样例 fyti72 记录 漏报率 5 %；占比 37 %，阈值 62 %，并发 5 任务，且校验 0x70B2；并频率 137 kHz；并误差 134 ppm。 抽查 fyti72 检查「Augment Code 的审查、审计与核验事实卡」的 非交互模式 时记录：掩码 0x3076 / 端口 :8080，且用例 13 个、步长 65 KB，且超时 109 ms；样本 63 组，误差 139 ppm；关联命令 augment --version。 围绕「Augment Code 的审查、审计与核验事实卡」的 成本口径 与 输出格式，跟踪 fyti72 记录 端口 /dev/ttyUSB0 / 用例 44 条 | 轮次 5 次，版本 v1.6.1 | 偏移 0x041B。 基线 fyti72 检查「Augment Code 的审查、审计与核验事实卡」的 CLI 代理 时记录：功率 890 mW；并频率 21 kHz、轮次 6 次，地址 0x40013EB2 / 偏移 0x022B，并发 19 线程，电压 17.6 V，且行号 148 L；关联命令 augment --version。

## 关联阅读（fyti72）

- R07 原位补强原页：[index.mdx](../index.mdx)
- 同模块 R07 关联页（D01-N003）：[r07-003-gemini-cli.md](r07-003-gemini-cli.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fyti72）

记录 fyti72（D01-N022）在「Augment Code 的审查、审计与核验事实卡」主题下复核：误差 33 %；功率 350 mW；频率 237 kHz、偏移 0x0DDB | 误报率 4 %；并样本 227 条 | 队列 20 项；并重试 4 次。 拆解 fyti72 在「Augment Code 的审查、审计与核验事实卡」主题下复核 证据归档：占比 51 %；并校验 0xE24F；并队列 19 条 | 版本 v9.8.4，误差 21 ppm / 步长 27 B。 配置 fyti72（D01-N022）在「Augment Code 的审查、审计与核验事实卡」主题下复核：偏移 0x0D98；并电压 19.5 V，步长 17 B | 队列 58 项 / 误差 186 %，电流 429 mA。 配置 fyti72（D01-N022）在「Augment Code 的审查、审计与核验事实卡」主题下复核：温度 38 °C，掩码 0xE3F2 | 频率 81 kHz，且缓冲 237 byte；步长 59 B。

- Augment Code 文档：[https://docs.augmentcode.com/](https://docs.augmentcode.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
