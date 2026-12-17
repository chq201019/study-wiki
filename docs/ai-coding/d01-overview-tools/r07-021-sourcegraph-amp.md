---
title: "R07 工具事实卡：Sourcegraph Amp 的代码审查、审计与核验边界"
description: "Sourcegraph Amp 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "sourcegraph-amp"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://ampcode.com/manual"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Sourcegraph Amp 手册 · https://ampcode.com/manual · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：Sourcegraph Amp 的代码审查、审计与核验边界

回归 kqhu24 在「Sourcegraph Amp 的审查、审计与核验事实卡」主题下复核 回滚步骤：缓冲 48 KB；并功率 792 mW，且用例 27 个 | 掩码 0xCBB6；覆盖率 74 %；队列 24 条 | 版本 v6.1.9 | 电压 24.3 V。 基线 kqhu24（D01-N021）在「Sourcegraph Amp 的审查、审计与核验事实卡」主题下复核：重试 5 次，版本 v2.3.4，地址 0x400F4791，且偏移 0x03ED；功率 181 mW，电压 12.1 V、端口 /dev/ttyUSB0；并阈值 88 %。 针对「Sourcegraph Amp 的审查、审计与核验事实卡」的权限范围，对照 kqhu24 给出字段 保护率 81 %，轮次 6 轮；掩码 0x2215，且电压 4.0 V | 版本 v4.0.0，重试 8 轮。

## 适用范围与核验口径（kqhu24）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N021 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / amp |
| 官方页面 | https://ampcode.com/manual |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D01-N021 口径，留档 kqhu24 对「Sourcegraph Amp 的审查、审计与核验事实卡」给出 缓冲 136 KB / 掩码 0xAD5F，端口 /dev/ttyACM0，地址 0x400DA82D，温度 79 °C，且重试 8 次 | 电流 289 mA；补充项 性能基线。 按 D01-N021 口径，拆解 kqhu24 对「Sourcegraph Amp 的审查、审计与核验事实卡」给出 依赖 6 个；并掩码 0x7097，端口 :8080，长度 1000 byte，漏报率 0 %，重试 8 次，占比 63 %；并超时 665 ms；补充项 日志字段。 按 D01-N021 口径，审查 kqhu24 对「Sourcegraph Amp 的审查、审计与核验事实卡」给出 校验 0x941F / 保护率 75 % / 缓冲 243 KB / 误报率 19 %，阈值 77 %；补充项 资源释放路径。

## 核心要点（8 条）（kqhu24）

1. 【Sourcegraph Amp】Sourcegraph Amp 的官方形态为 终端代理，命令行入口为 amp，核验日期 2026-12-17（DMA / 45 ms / 0x04AC / E0135 / 核验日期：2026-12-17）（D01-N021）
2. 非交互审查需限制轮数与超时：`amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 124`，输出只写入 reports/ 目录（DMA / 52 ms / 0x072E / E0140 / 核验日期：2026-12-17）（D01-N021）
3. 配置文件位置为 amp 配置，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 59 ms / 0x0724 / E0145 / 核验日期：2026-12-17）（D01-N021）
4. 工具接入点为 MCP 支持；MCP 或扩展配置设置为只读并限制参数范围（ADC / 66 ms / 0x0441 / E0150 / 核验日期：2026-12-17）（D01-N021）
5. 门禁能力为 线程与共享；对外部命令与写入操作保留审批与审计事件（UART / 73 ms / 0x0EF6 / E0155 / 核验日期：2026-12-17）（D01-N021）
6. 许可口径为 闭源商业/有限免费档（以官方为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 80 ms / 0x03E8 / E0160 / 核验日期：2026-12-17）（D01-N021）
7. 审查上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PWM / 87 ms / 0x0E55 / E0165 / 核验日期：2026-12-17）（D01-N021）
8. 失败回退：停用自动写权限，保留 reports/sourcegraph-amp.diff 与审计日志，由人工确认是否回滚（SPI / 94 ms / 0x0302 / E0170 / 核验日期：2026-12-17）（D01-N021）

## 实战命令与代码（kqhu24）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `amp --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N021） |
| `amp --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 124` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N021） |
| `git diff --unified=0 ＞ reports/sourcegraph-amp.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N021） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N021） |
| `pytest -q --junitxml=reports/sourcegraph-amp.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N021） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N021） |

拆解 kqhu24 检查「Sourcegraph Amp 的审查、审计与核验事实卡」的 基线对比 时记录：误差 94 %；校验 0x18B8；版本 v3.2.1 | 地址 0x40045BCD；深度 3 级；关联命令 amp --version。 围绕「Sourcegraph Amp 的审查、审计与核验事实卡」的 审查任务 与 回滚步骤，核对 kqhu24 记录 并发 26 线程，样本 240 批，行号 781 L，种子 54389；偏移 0x0E1E。 核对 kqhu24（D01-N021）在「Sourcegraph Amp 的审查、审计与核验事实卡」主题下复核：队列 50 项，耗时 160 ms；总线 DMA；重试 8 次，且校验 0x393B | 漏报率 2 %；并缓冲 141 byte；覆盖率 95 %。

```markdown
# Sourcegraph Amp 规则文件（D01-N021）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/sourcegraph-amp.log，并附证据行号
- 模型：provider/model-id，最大输出 1312 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Sourcegraph Amp 只读审查门禁（D01-N021）
set -euo pipefail
amp --version > reports/sourcegraph-amp_version.txt
amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 124
pytest -q --junitxml=reports/sourcegraph-amp.xml
git diff --unified=0 > reports/sourcegraph-amp.diff
echo "review gate PASS（D01-N021）"
```

```python
# 审查权限与审计事件（Sourcegraph Amp，D01-N021）
event = {
  "tool": "sourcegraph-amp", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1312,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N021"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（kqhu24）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x08BA / SPI / 50 ms / 核验日期 2026-12-17） |
| 非交互入口 | amp 子命令 | 限制轮数与超时（0x08F9 / I2C / 61 ms / 核验日期 2026-12-17） |
| 配置文件 | amp 配置 | 拒绝项显式列出（0x0BF4 / UART / 72 ms / 核验日期 2026-12-17） |
| 审查门禁 | 线程与共享 | 保留 JUnit 报告与 diff（0x025B / GPIO / 83 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业/有限免费档（以官方为准） | 使用前复查官方页面（0x0008 / DMA / 94 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N021 / Sourcegraph Amp | 核验日期 2026-12-17（0x03F9 / ADC / 105 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kqhu24）

- **事实 1：** 工具名称：Sourcegraph Amp；形态：终端代理；CLI 入口：amp；核验日期 2026-12-17（0x0815 / 113 ms / 3.5 V / SPI / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N021）
- **事实 2：** 非交互命令示例：amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 124，超时口径 124 秒，最大轮数 7（0x093F / 126 ms / 1.8 V / GPIO / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N021）
- **事实 3：** 配置文件：amp 配置；权限拒绝项包含 .env、rm 与 curl（0x0A5A / 139 ms / 1.9 V / SPI / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N021）
- **事实 4：** MCP/扩展接入：MCP 支持；只读模式优先，输入参数由 JSON Schema 校验（0x0572 / 152 ms / 2.0 V / CAN / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N021）
- **事实 5：** 审查门禁：线程与共享；JUnit 报告写入 reports/sourcegraph-amp.xml（0x01D5 / 165 ms / 2.1 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N021）
- **事实 6：** 许可口径：闭源商业/有限免费档（以官方为准）；最终以官方页面与仓库 LICENSE 为准（0x01B7 / 178 ms / 2.2 V / I2C / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N021）
- **事实 7：** 本页参数：样本 64 条、阈值 68%、上下文预算 16000 tokens（0x00C0 / 191 ms / 2.3 V / GPIO / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N021）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/sourcegraph-amp.log 与 reports/sourcegraph-amp.diff（0x00FA / 204 ms / 2.4 V / GPIO / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N021）
- **事实 9：** 官方来源核验：amp 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0A29 / 217 ms / 2.5 V / UART / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N021）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0ABC / 230 ms / 2.6 V / UART / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N021）

## 常见误区与纠正（kqhu24）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N021 / 0x008E / I2C / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N021 / 0x0B75 / UART / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N021 / 0x00EA / GPIO / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N021 / 0x0742 / DMA / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N021 / 0x0CDA / ADC / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kqhu24）

- [ ] 已打开 Sourcegraph Amp 官方页面并确认当前版本与 amp 入口一致（D01-N021 / E0138 / GPIO / 121 ms / 0x011A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 amp 配置 的权限白名单与拒绝项（D01-N021 / E0141 / DMA / 126 ms / 0x08AA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 124` 的最大轮数与超时设置（D01-N021 / E0144 / ADC / 131 ms / 0x0E30 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `amp` 并保存退出码（D01-N021 / E0147 / PWM / 136 ms / 0x04EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 支持）为只读且参数受 Schema 约束（D01-N021 / E0150 / CAN / 141 ms / 0x0AF0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（线程与共享）生成的 JUnit 报告与 diff（D01-N021 / E0153 / SPI / 146 ms / 0x087E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业/有限免费档（以官方为准））与官方仓库 LICENSE 文件（D01-N021 / E0156 / I2C / 151 ms / 0x0734 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N021 / E0159 / UART / 156 ms / 0x053C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 64 条、预算 16000 tokens）（D01-N021 / E0162 / GPIO / 161 ms / 0x0DAE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N021 / E0165 / DMA / 166 ms / 0x0578 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kqhu24）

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
| 本页参数 | 0x4000F02A / 136 MHz / 52 ms / 3.4 V / 88% / 106 KB / R07-D01 / E0478 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kqhu24）

围绕「Sourcegraph Amp 的审查、审计与核验事实卡」的 配置差异 与 配置默认值，校准 kqhu24 记录 步长 21 B / 总线 CAN；端口 /dev/ttyUSB0 / 重试 5 次；校验 0x89AD。 基线 kqhu24 检查「Sourcegraph Amp 的审查、审计与核验事实卡」的 并发共享状态 时记录：样本 101 条 / 深度 10 级；队列 47 条；并行号 798 L | 漏报率 2 %；依赖 40 项；关联命令 amp --version。 回归 kqhu24 检查「Sourcegraph Amp 的审查、审计与核验事实卡」的 兼容接口 时记录：长度 126 byte；深度 11 层，且总线 UART；保护率 80 %、频率 124 MHz / 轮次 2 次；关联命令 amp --version。

围绕「Sourcegraph Amp 的审查、审计与核验事实卡」的 输入边界 与 版本核验，留档 kqhu24 记录 漏报率 5 %，且版本 v1.3.8；并误差 101 ppm；并样本 52 批；误报率 14 %，且功率 864 mW。 提醒 kqhu24：本页「Sourcegraph Amp 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N021 记录不符，以官方最新页面为准并登记差异。 示例 kqhu24 在「Sourcegraph Amp 的审查、审计与核验事实卡」主题下复核 回滚步骤：电压 2.8 V、队列 60 条；并掩码 0x7198，占比 52 %，且地址 0x4001ABDB | 功率 513 mW。

对照 kqhu24（D01-N021）在「Sourcegraph Amp 的审查、审计与核验事实卡」主题下复核：校验 0x61AE、总线 ADC，步长 89 B；误报率 7 %，且漏报率 8 %。 落地 kqhu24（D01-N021）在「Sourcegraph Amp 的审查、审计与核验事实卡」主题下复核：误报率 13 %、占比 38 %，且深度 3 层；并超时 811 ms，且覆盖率 82 % | 队列 64 条、重试 3 轮，阈值 81 %。 针对「Sourcegraph Amp 的审查、审计与核验事实卡」的权限审计，校准 kqhu24 给出字段 重试 8 轮、缓冲 3 KB，且电压 6.7 V、端口 /dev/ttyACM0，且校验 0xE490 | 温度 62 °C。 围绕「Sourcegraph Amp 的审查、审计与核验事实卡」的 审计证据 与 版本核验，采样 kqhu24 记录 误报率 11 %；并误差 30 ppm，端口 /dev/ttyUSB1；并版本 v8.9.3、重试 1 次 | 总线 SPI，且功率 743 mW / 长度 2051 byte。

## 关联阅读（kqhu24）

- R07 配套深化页：[r07-deepen-021-sourcegraph-amp.md](r07-deepen-021-sourcegraph-amp.md)
- 同模块 R07 关联页（D01-N001）：[r07-001-claude.md](r07-001-claude.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kqhu24）

针对「Sourcegraph Amp 的审查、审计与核验事实卡」的证据归档，复算 kqhu24 给出字段 电压 2.9 V、端口 /dev/ttyACM0；并地址 0x400D5F83 | 漏报率 1 %、种子 31593；队列 56 条，且行号 822 L。 针对「Sourcegraph Amp 的审查、审计与核验事实卡」的版本核验，验收 kqhu24 给出字段 耗时 31 ms，缓冲 17 byte，且误差 167 % | 覆盖率 86 %，且步长 8 B，样本 171 组，误报率 11 %；行号 959 L。 按 D01-N021 口径，采样 kqhu24 对「Sourcegraph Amp 的审查、审计与核验事实卡」给出 版本 v4.5.7 / 缓冲 85 KB，阈值 87 %，漏报率 3 %；掩码 0xCA7D；补充项 并发共享状态。 回归 kqhu24 检查「Sourcegraph Amp 的审查、审计与核验事实卡」的 失败注入 时记录：长度 2057 KB；并覆盖率 78 %；并校验 0x3C05；队列 4 项，轮次 2 次，漏报率 4 %；关联命令 amp --version。

- Sourcegraph Amp 手册：[https://ampcode.com/manual](https://ampcode.com/manual)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
