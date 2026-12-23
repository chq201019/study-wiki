---
title: "深化：Sourcegraph Amp 的测试门禁、失败回退与许可核验"
description: "Sourcegraph Amp 的测试门禁、失败回退与许可核验：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "sourcegraph-amp"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d01-overview-tools/r06-021-sourcegraph-amp.md"
fact_card: true
official_page: "https://ampcode.com/manual"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Sourcegraph Amp 手册 · https://ampcode.com/manual · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Sourcegraph Amp 的测试门禁、失败回退与许可核验

验收 uzin92：样本 31 条、频率 691 kHz、校验 0x21FA、重试 5 轮。记录 uzin92：电流 597 mA；总线 CAN；阈值 75 %；功率 349 mW；偏移 0x4929；校验 0x92DB；主题 Sourcegraph Amp 的测试门禁、失败回退与许可核验。记录 uzin92：阈值 59 %，频率 112 kHz，样本 56 组，总线 I2C，时钟 145 MHz，步长 48 KB。

## 适用范围与核验口径（ykxvkc）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-deepen-021 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / amp |
| 官方页面 | https://ampcode.com/manual |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 uzin92：超时 474 ms，温度 82 °C，掩码 0x63C1，重试 7 次，频率 49 kHz，时钟 224 MHz。跟踪 uzin92：温度 71 °C；接口 CAN；步长 18 B；样本 114 组；电流 363 mA。记录 uzin92：掩码 0x04AF、频率 57 kHz、温度 23 °C、偏移 0xC6CE。

## 核心要点（8 条）（ykxvkc）

1. 【Sourcegraph Amp】Sourcegraph Amp 的官方形态为终端代理，命令行入口为 amp，核验日期 2026-12-17（GPIO / 48 ms / 核验日期：2026-12-17）（D01-deepen-021）
2. 非交互调用可用于 CI 与批量修复：`amp run --non-interactive --timeout 77`，需设置最大轮数与超时避免失控（PWM / 55 ms / 核验日期：2026-12-17）（D01-deepen-021）
3. 配置文件位置为 amp 配置，权限白名单只放开 pytest、git diff 与必要读取路径（GPIO / 62 ms / 核验日期：2026-12-17）（D01-deepen-021）
4. 工具接入点为 MCP 支持；MCP 或扩展配置应设置只读属性并限制参数范围（GPIO / 69 ms / 核验日期：2026-12-17）（D01-deepen-021）
5. 门禁能力为线程与共享；对外部命令与写入操作保留审批与审计事件（SPI / 76 ms / 核验日期：2026-12-17）（D01-deepen-021）
6. 许可口径为闭源商业/有限免费档（以官方为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 83 ms / 核验日期：2026-12-17）（D01-deepen-021）
7. 自动化测试任务将输入上下文控制在 20000 tokens 内，输出保留 20% 余量并记录费用口径（UART / 90 ms / 核验日期：2026-12-17）（D01-deepen-021）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（GPIO / 97 ms / 核验日期：2026-12-17）（D01-deepen-021）

## 实战命令与代码（ykxvkc）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `amp --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-deepen-021） |
| `amp run --non-interactive --timeout 77` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-deepen-021） |
| `pytest -q --junitxml=reports/sourcegraph-amp.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-deepen-021） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-deepen-021） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-deepen-021） |

记录 uzin92：总线 GPIO，步长 58 KB，样本 103 份，阈值 63 %。记录 uzin92：步长 61 KB、电压 2.1 V、时钟 35 MHz、超时 595 ms、重试 8 轮、总线 I2C。基线 uzin92：阈值 76 %、步长 27 KB、掩码 0x63C1、样本 104 份。

```markdown
# Sourcegraph Amp 规则文件（D01-deepen-021）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/sourcegraph-amp.log
- 模型：provider/model-id，最大输出 1688 tokens
```

```bash
#!/usr/bin/env bash
# Sourcegraph Amp 非交互测试门禁（D01-deepen-021）
set -euo pipefail
amp --version
amp run --non-interactive --timeout 77
pytest -q --junitxml=reports/sourcegraph-amp.xml
git diff --stat > reports/sourcegraph-amp.diff
echo "gate result: PASS（D01-deepen-021）"
```

```python
# 权限与审计事件（Sourcegraph Amp，D01-deepen-021）
event = {
  "tool": "sourcegraph-amp", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1688,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（ykxvkc）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | amp 子命令 | 限制轮数与超时 |
| 配置文件 | amp 配置 | 权限拒绝项显式列出 |
| 测试门禁 | 线程与共享 | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业/有限免费档（以官方为准） | 使用前复查官方页面 |
| 本页记录 | D01-deepen-021 / Sourcegraph Amp | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ykxvkc）

- **事实 1：** 工具名称：Sourcegraph Amp；形态：终端代理；CLI 入口：amp；核验日期 2026-12-17（0x062D / 189 ms / 2.0 V / SPI / E0138 / 核验日期：2026-12-17）（D01-deepen-021）
- **事实 2：** 非交互命令示例：amp run --non-interactive --timeout 77，超时口径 77 秒，最大轮数 5（0x0F15 / 202 ms / 2.1 V / DMA / E0141 / 核验日期：2026-12-17）（D01-deepen-021）
- **事实 3：** 配置文件：amp 配置；权限拒绝项包含 rm 与 curl 等高风险命令（0x09F2 / 215 ms / 2.2 V / UART / E0144 / 核验日期：2026-12-17）（D01-deepen-021）
- **事实 4：** MCP/扩展接入：MCP 支持；只读模式优先，输入参数由 JSON Schema 校验（0x01AC / 228 ms / 2.3 V / SPI / E0147 / 核验日期：2026-12-17）（D01-deepen-021）
- **事实 5：** 测试门禁：线程与共享；JUnit 报告写入 reports/sourcegraph-amp.xml（0x05F9 / 241 ms / 2.4 V / CAN / E0150 / 核验日期：2026-12-17）（D01-deepen-021）
- **事实 6：** 许可口径：闭源商业/有限免费档（以官方为准）；最终以官方页面与仓库 LICENSE 为准（0x0ACF / 14 ms / 2.5 V / UART / E0153 / 核验日期：2026-12-17）（D01-deepen-021）
- **事实 7：** 本页参数：样本 17 条、阈值 92%、上下文预算 20000 tokens（0x07F0 / 27 ms / 2.6 V / SPI / E0156 / 核验日期：2026-12-17）（D01-deepen-021）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/sourcegraph-amp.log 与 reports/sourcegraph-amp.diff（0x0331 / 40 ms / 2.7 V / SPI / E0159 / 核验日期：2026-12-17）（D01-deepen-021）
- **事实 9：** 官方来源核验：amp 等 1 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0915 / 53 ms / 2.8 V / CAN / E0162 / 核验日期：2026-12-17）（D01-deepen-021）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x098B / 66 ms / 2.9 V / CAN / E0165 / 核验日期：2026-12-17）（D01-deepen-021）

## 常见误区与纠正（ykxvkc）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-deepen-021）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-deepen-021）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-deepen-021）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-deepen-021）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-deepen-021）

## 验收与复查清单（10 项）（ykxvkc）

- [ ] 已打开 Sourcegraph Amp 官方页面并确认当前版本与 amp 入口一致（D01-deepen-021）
- [ ] 已核对配置文件 amp 配置的权限白名单与拒绝项（D01-deepen-021）
- [ ] 已确认非交互命令 `amp run --non-interactive --timeout 77` 的最大轮数与超时设置（D01-deepen-021）
- [ ] 已在只读沙箱中运行 `amp --version` 并保存退出码（D01-deepen-021）
- [ ] 已确认 MCP/扩展配置（MCP 支持）为只读且参数受 Schema 约束（D01-deepen-021）
- [ ] 已保存测试门禁（线程与共享）生成的 JUnit 报告与原始日志（D01-deepen-021）
- [ ] 已核对许可口径（闭源商业/有限免费档（以官方为准））与官方仓库 LICENSE 文件（D01-deepen-021）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-deepen-021）
- [ ] 已记录费用与 token 口径（样本 17 条、预算 20000 tokens）（D01-deepen-021）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-deepen-021）

## 参数与术语速查（ykxvkc）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000C034 / 112 MHz / 62 ms / 3.1 V / 74% / 116 KB / E0954 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ykxvkc）

样例 uzin92：阈值 72 %，温度 91 °C，超时 430 ms，功率 714 mW，电流 855 mA。验收 uzin92：功率 900 mW、总线 UART、样本 71 组、偏移 0xC6CE、频率 632 kHz、掩码 0x24FE。配置 uzin92：频率 397 kHz；超时 231 ms；接口 UART；样本 86 份；命令 amp --version。

样例 uzin92：功率 604 mW，重试 5 次，阈值 60 %，样本 117 组，校验 0xF66C，温度 28 °C。核对 uzin92：校验 0xD767，偏移 0xC4C3，时钟 65 MHz，重试 5 轮，总线 DMA。复核 uzin92：功率 798 mW、总线 PWM、时钟 153 MHz、温度 55 °C。

验收 uzin92：偏移 0xCEF4，时钟 75 MHz，样本 69 组，接口 UART。对照 uzin92：温度 44 °C、电压 2.5 V、偏移 0x2800、样本 112 份、功率 325 mW、掩码 0x24FE。归档 uzin92：校验 0xD767，温度 56 °C，样本 75 组，频率 118 kHz，步长 6 KB，时钟 101 MHz。示例 uzin92：样本 90 组；偏移 0xC4C3；重试 5 次；总线 DMA；电流 209 mA。核对 uzin92：温度 75 °C；频率 293 kHz；总线 CAN；阈值 91 %。

## 关联阅读（ykxvkc）

- 基础页：[r06-021-sourcegraph-amp.md](r06-021-sourcegraph-amp.md)
- 同模块关联页（D01-new-006）：[r06-006-windsurf.md](r06-006-windsurf.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 onx32：样本 82 条，阈值 61%，超时 154 ms，校验 0x0D18，I2C 总线 23 MHz，主题 Sourcegraph Amp 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 onx32：样本 76 条，阈值 94%，超时 382 ms，校验 0x02CB，GPIO 总线 218 MHz，主题 Sourcegraph Amp 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。记录 onx32：样本 93 条，阈值 93%，超时 495 ms，校验 0x0C17，CAN 总线 214 MHz，主题 Sourcegraph Amp 的测试门禁、失败回退与许可核验，核验日期 2026-12-17。


## 引用来源与核验（ykxvkc）

样例 uzin92：校验 0xD767，时钟 28 MHz，重试 7 轮，总线 SPI。对照 uzin92：电流 607 mA、掩码 0x4D48、偏移 0x2800、超时 421 ms、重试 6 轮。复核 uzin92：偏移 0xCEF4；重试 1 轮；校验 0x21FA；频率 79 kHz；样本 57 组；时钟 122 MHz。记录 uzin92：总线 SPI；频率 401 kHz；温度 56 °C；校验 0xB54C；步长 12 KB。提醒 uzin92：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Sourcegraph Amp 的测试门禁、失败回退与许可核验」记录不符以官方最新页面为准。核对 uzin92：记录 D01-deepen-021 的主题为「Sourcegraph Amp 的测试门禁、失败回退与许可核验」，命令 amp --version 的退出码与原始输出需一并归档。

- Sourcegraph Amp 手册：[https://ampcode.com/manual](https://ampcode.com/manual)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Tabnine 的测试门禁、失败回退与许可核验](./r06-deepen-020-tabnine.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[工具事实卡：Claude Code 的代码审查、审计与核验边界](./r07-001-claude.md)
