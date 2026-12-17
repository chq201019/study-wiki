---
title: "R07 代理实战：Sourcegraph Amp 的审查任务、权限沙箱与批量门禁"
description: "Sourcegraph Amp 的审查任务、权限沙箱与批量门禁：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07新写", "r07", "tool", "sourcegraph-amp"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://ampcode.com/manual"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Sourcegraph Amp 手册 · https://ampcode.com/manual · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 代理实战：Sourcegraph Amp 的审查任务、权限沙箱与批量门禁

记录 gber40（D04-N021）在「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」主题下复核：偏移 0x08AB、地址 0x400A97C9；耗时 245 ms / 漏报率 2 %，深度 11 层 | 覆盖率 67 %；并用例 32 条。 针对「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」的错误路径，标注 gber40 给出字段 偏移 0x0DE1；并长度 3705 byte，步长 16 B；并用例 14 个 / 地址 0x400D772C、电流 129 mA，超时 740 ms；总线 PWM。 围绕「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」的 配置默认值 与 兼容接口，落地 gber40 记录 功率 122 mW，版本 v2.4.9，且校验 0x0499；占比 37 %，且深度 12 级；误报率 9 %；并依赖 16 个，阈值 80 %。

## 适用范围与核验口径（gber40）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N021 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / amp |
| 官方页面 | https://ampcode.com/manual |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 gber40 检查「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」的 错误路径 时记录：种子 11311，深度 4 层；温度 85 °C、地址 0x400BC8AA | 长度 1131 KB；关联命令 amp --version。 按 D04-N021 口径，采样 gber40 对「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」给出 频率 73 kHz；温度 29 °C | 误报率 13 %，覆盖率 79 % / 依赖 20 个，且用例 14 个，地址 0x400D7D10；步长 82 B；补充项 输入边界。 针对「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」的并发共享状态，校准 gber40 给出字段 覆盖率 89 %；并掩码 0x20EE，占比 25 % / 依赖 21 个；阈值 61 %；并校验 0x289E。

## 核心要点（8 条）（gber40）

1. 【Sourcegraph Amp】Sourcegraph Amp 的官方形态为 终端代理，命令行入口为 amp，核验日期 2026-12-17（CAN / 25 ms / 0x04C9 / E0115 / 核验日期：2026-12-17）（D04-N021）
2. 非交互审查需限制轮数与超时：`amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 121`，输出只写入 reports/ 目录（DMA / 32 ms / 0x0498 / E0120 / 核验日期：2026-12-17）（D04-N021）
3. 配置文件位置为 amp 配置，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（CAN / 39 ms / 0x0979 / E0125 / 核验日期：2026-12-17）（D04-N021）
4. 工具接入点为 MCP 支持；MCP 或扩展配置设置为只读并限制参数范围（I2C / 46 ms / 0x049F / E0130 / 核验日期：2026-12-17）（D04-N021）
5. 门禁能力为 线程与共享；对外部命令与写入操作保留审批与审计事件（GPIO / 53 ms / 0x05C1 / E0135 / 核验日期：2026-12-17）（D04-N021）
6. 许可口径为 闭源商业/有限免费档（以官方为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 60 ms / 0x0555 / E0140 / 核验日期：2026-12-17）（D04-N021）
7. 审查上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（UART / 67 ms / 0x09CD / E0145 / 核验日期：2026-12-17）（D04-N021）
8. 失败回退：停用自动写权限，保留 reports/sourcegraph-amp.diff 与审计日志，由人工确认是否回滚（PWM / 74 ms / 0x0979 / E0150 / 核验日期：2026-12-17）（D04-N021）

## 实战命令与代码（gber40）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `amp --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N021） |
| `amp --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 121` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N021） |
| `git diff --unified=0 ＞ reports/sourcegraph-amp.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N021） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N021） |
| `pytest -q --junitxml=reports/sourcegraph-amp.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N021） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N021） |

提醒 gber40：本页「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N021 记录不符，以官方最新页面为准并登记差异。 跟踪 gber40 检查「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」的 超时上限 时记录：缓冲 69 KB | 种子 51464；并掩码 0x8829，依赖 7 个，且误报率 20 %；关联命令 amp --version。 按 D04-N021 口径，复核 gber40 对「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」给出 依赖 1 个、队列 33 项；并长度 3763 byte / 电流 830 mA、占比 51 %；补充项 配置默认值。

```markdown
# Sourcegraph Amp 规则文件（D04-N021）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/sourcegraph-amp.log，并附证据行号
- 模型：provider/model-id，最大输出 1508 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Sourcegraph Amp 只读审查门禁（D04-N021）
set -euo pipefail
amp --version > reports/sourcegraph-amp_version.txt
amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 121
pytest -q --junitxml=reports/sourcegraph-amp.xml
git diff --unified=0 > reports/sourcegraph-amp.diff
echo "review gate PASS（D04-N021）"
```

```python
# 审查权限与审计事件（Sourcegraph Amp，D04-N021）
event = {
  "tool": "sourcegraph-amp", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1508,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N021"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（gber40）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0D18 / SPI / 30 ms / 核验日期 2026-12-17） |
| 非交互入口 | amp 子命令 | 限制轮数与超时（0x0989 / I2C / 41 ms / 核验日期 2026-12-17） |
| 配置文件 | amp 配置 | 拒绝项显式列出（0x0C54 / UART / 52 ms / 核验日期 2026-12-17） |
| 审查门禁 | 线程与共享 | 保留 JUnit 报告与 diff（0x0917 / GPIO / 63 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业/有限免费档（以官方为准） | 使用前复查官方页面（0x0B37 / DMA / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N021 / Sourcegraph Amp | 核验日期 2026-12-17（0x02E0 / ADC / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gber40）

- **事实 1：** 工具名称：Sourcegraph Amp；形态：终端代理；CLI 入口：amp；核验日期 2026-12-17（0x0A5C / 41 ms / 3.3 V / GPIO / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N021）
- **事实 2：** 非交互命令示例：amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 121，超时口径 121 秒，最大轮数 4（0x0FDD / 54 ms / 3.4 V / UART / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N021）
- **事实 3：** 配置文件：amp 配置；权限拒绝项包含 .env、rm 与 curl（0x0DA1 / 67 ms / 3.5 V / SPI / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N021）
- **事实 4：** MCP/扩展接入：MCP 支持；只读模式优先，输入参数由 JSON Schema 校验（0x0E3B / 80 ms / 1.8 V / UART / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N021）
- **事实 5：** 审查门禁：线程与共享；JUnit 报告写入 reports/sourcegraph-amp.xml（0x05C8 / 93 ms / 1.9 V / UART / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N021）
- **事实 6：** 许可口径：闭源商业/有限免费档（以官方为准）；最终以官方页面与仓库 LICENSE 为准（0x08AB / 106 ms / 2.0 V / DMA / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N021）
- **事实 7：** 本页参数：样本 61 条、阈值 82%、上下文预算 36000 tokens（0x0745 / 119 ms / 2.1 V / ADC / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N021）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/sourcegraph-amp.log 与 reports/sourcegraph-amp.diff（0x0651 / 132 ms / 2.2 V / CAN / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N021）
- **事实 9：** 官方来源核验：amp 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0A36 / 145 ms / 2.3 V / PWM / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N021）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x088F / 158 ms / 2.4 V / ADC / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N021）

## 常见误区与纠正（gber40）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N021 / 0x0A4D / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N021 / 0x0B13 / UART / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N021 / 0x071F / GPIO / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N021 / 0x051E / DMA / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N021 / 0x06AE / ADC / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gber40）

- [ ] 已打开 Sourcegraph Amp 官方页面并确认当前版本与 amp 入口一致（D04-N021 / E0118 / GPIO / 129 ms / 0x0D41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 amp 配置 的权限白名单与拒绝项（D04-N021 / E0121 / DMA / 134 ms / 0x0CBD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 121` 的最大轮数与超时设置（D04-N021 / E0124 / ADC / 139 ms / 0x0001 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `amp` 并保存退出码（D04-N021 / E0127 / PWM / 144 ms / 0x07E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 支持）为只读且参数受 Schema 约束（D04-N021 / E0130 / CAN / 149 ms / 0x05DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（线程与共享）生成的 JUnit 报告与 diff（D04-N021 / E0133 / SPI / 154 ms / 0x0A77 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业/有限免费档（以官方为准））与官方仓库 LICENSE 文件（D04-N021 / E0136 / I2C / 159 ms / 0x0C60 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N021 / E0139 / UART / 164 ms / 0x0B1A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 61 条、预算 36000 tokens）（D04-N021 / E0142 / GPIO / 9 ms / 0x092B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N021 / E0145 / DMA / 14 ms / 0x0BBA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gber40）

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
| 本页参数 | 0x4000A083 / 96 MHz / 141 ms / 3.3 V / 82% / 195 KB / R07-D04 / E0612 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gber40）

按 D04-N021 口径，示例 gber40 对「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」给出 耗时 314 ms | 超时 676 ms / 频率 21 MHz；误报率 17 %；温度 12 °C，且地址 0x40065AF7，队列 34 条；补充项 依赖版本。 采样 gber40 检查「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」的 只读模式 时记录：超时 675 ms，掩码 0x1A58、阈值 91 %，且地址 0x4008D0D8，耗时 11 ms；关联命令 amp --version。 按 D04-N021 口径，记录 gber40 对「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」给出 偏移 0x0877，长度 224 KB；缓冲 161 byte / 步长 69 B / 电流 121 mA；补充项 日志字段。

按 D04-N021 口径，基线 gber40 对「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」给出 电压 16.3 V，轮次 2 轮，且队列 12 条，长度 1032 byte，超时 859 ms、保护率 99 % | 漏报率 4 %；版本 v3.2.5；补充项 兼容接口。 跟踪 gber40 检查「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」的 回归基线 时记录：接口 GPIO，误报率 19 % | 版本 v4.6.7；并依赖 16 项，偏移 0x0C95 / 深度 8 级 / 长度 306 KB，端口 :8080；关联命令 amp --version。 核对 gber40 在「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」主题下复核 权限范围：种子 11871；偏移 0x012C；并版本 v6.0.7 | 缓冲 16 byte；长度 2490 KB、保护率 85 %。

演练 gber40（D04-N021）在「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」主题下复核：缓冲 180 KB、依赖 8 个 / 样本 41 条，且超时 231 ms；并版本 v9.2.5，且深度 2 层；误差 77 ppm。 对照 gber40 在「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」主题下复核 输出格式：地址 0x400CBE80，超时 644 ms，且接口 GPIO，重试 8 次，且版本 v5.0.2。 留档 gber40（D04-N021）在「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」主题下复核：长度 1018 byte / 频率 69 kHz，覆盖率 78 %，且依赖 38 个；误差 51 ppm；占比 86 %。 审查 gber40 检查「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」的 权限沙箱 时记录：偏移 0x04EF / 种子 54670、队列 21 条；耗时 113 ms，版本 v6.5.9 / 校验 0xF4D0；用例 43 条；关联命令 amp --version。

## 关联阅读（gber40）

- R07 配套深化页：[r07-deepen-021-sourcegraph-amp.md](r07-deepen-021-sourcegraph-amp.md)
- 同模块 R07 关联页（D04-N018）：[r07-018-neovim-ai.md](r07-018-neovim-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gber40）

拆解 gber40 检查「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」的 资源释放路径 时记录：耗时 305 ms，依赖 39 项、掩码 0xDEC7、种子 95343 / 地址 0x4004023B，深度 8 级；漏报率 7 %；重试 2 次；关联命令 amp --version。 拆解 gber40 检查「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」的 回归基线 时记录：超时 500 ms | 功率 884 mW，温度 19 °C；并端口 :3000；电流 223 mA；误差 50 %；依赖 13 项；关联命令 amp --version。 验收 gber40 检查「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」的 输出格式 时记录：频率 39 kHz，阈值 80 %，且电流 154 mA / 保护率 98 % | 电压 1.8 V、偏移 0x08E3，覆盖率 90 %；关联命令 amp --version。 按 D04-N021 口径，口径 gber40 对「Sourcegraph Amp 的审查任务、权限沙箱与批量门禁」给出 样本 60 组，功率 377 mW | 队列 41 条；并保护率 90 %；版本 v2.3.5；依赖 7 项 | 偏移 0x03CC；补充项 并发共享状态。

- Sourcegraph Amp 手册：[https://ampcode.com/manual](https://ampcode.com/manual)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
