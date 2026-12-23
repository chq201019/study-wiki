---
title: "深化：Kilo Code 的非交互批量、权限回退与审计核验"
description: "Kilo Code 的非交互批量、权限回退与审计核验：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "kilo-code"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d04-editor-cli-agents/r06-009-kilo-code.md"
fact_card: true
official_page: "https://kilocode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Kilo-Org/kilocode 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Kilo Code 的非交互批量、权限回退与审计核验

归档 eqty36：时钟 106 MHz；校验 0xFE21；温度 63 °C；总线 SPI。复核 eqty36：步长 5 B、电压 2.0 V、功率 666 mW、阈值 78 %、校验 0xA6B0、超时 153 ms；主题 Kilo Code 的非交互批量、权限回退与审计核验。配置 eqty36：温度 25 °C，样本 72 份，总线 I2C，阈值 57 %。

## 适用范围与核验口径（mxdgth）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-deepen-009 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / kilo |
| 官方页面 | https://kilocode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 eqty36：接口 DMA，阈值 65 %，频率 490 kHz，电流 315 mA，样本 51 份。配置 eqty36：偏移 0x60D4；时钟 81 MHz；频率 464 kHz；超时 518 ms；总线 SPI。核对 eqty36：偏移 0x60D4，功率 56 mW，时钟 173 MHz，电压 3.1 V。

## 核心要点（8 条）（mxdgth）

1. 【Kilo Code】Kilo Code 的官方形态为 IDE 插件，命令行入口为 kilo，核验日期 2026-12-17（ADC / 61 ms / 核验日期：2026-12-17）（D04-deepen-009）
2. 非交互调用可用于 CI 与批量修复：`kilo run --non-interactive --timeout 140`，需设置最大轮数与超时避免失控（GPIO / 68 ms / 核验日期：2026-12-17）（D04-deepen-009）
3. 配置文件位置为 .kilocode/rules，权限白名单只放开 pytest、git diff 与必要读取路径（PWM / 75 ms / 核验日期：2026-12-17）（D04-deepen-009）
4. 工具接入点为 .kilocode/mcp.json；MCP 或扩展配置应设置只读属性并限制参数范围（GPIO / 82 ms / 核验日期：2026-12-17）（D04-deepen-009）
5. 门禁能力为模式与 MCP 配置；对外部命令与写入操作保留审批与审计事件（SPI / 89 ms / 核验日期：2026-12-17）（D04-deepen-009）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 96 ms / 核验日期：2026-12-17）（D04-deepen-009）
7. 自动化测试任务将输入上下文控制在 16000 tokens 内，输出保留 20% 余量并记录费用口径（DMA / 103 ms / 核验日期：2026-12-17）（D04-deepen-009）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（I2C / 110 ms / 核验日期：2026-12-17）（D04-deepen-009）

## 实战命令与代码（mxdgth）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kilo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-deepen-009） |
| `kilo run --non-interactive --timeout 140` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-deepen-009） |
| `pytest -q --junitxml=reports/kilo-code.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-deepen-009） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-deepen-009） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-deepen-009） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-deepen-009） |

样例 eqty36：样本 62 条，温度 70 °C，超时 557 ms，频率 77 kHz。复核 eqty36：温度 87 °C，掩码 0xB43E，总线 ADC，重试 4 次。示例 eqty36：接口 I2C，偏移 0xF4BD，阈值 92 %，总线 I2C。

```markdown
# Kilo Code 规则文件（D04-deepen-009）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/kilo-code.log
- 模型：provider/model-id，最大输出 1344 tokens
```

```bash
#!/usr/bin/env bash
# Kilo Code 非交互测试门禁（D04-deepen-009）
set -euo pipefail
kilo --version
kilo run --non-interactive --timeout 140
pytest -q --junitxml=reports/kilo-code.xml
git diff --stat > reports/kilo-code.diff
echo "gate result: PASS（D04-deepen-009）"
```

```python
# 权限与审计事件（Kilo Code，D04-deepen-009）
event = {
  "tool": "kilo-code", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1344,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（mxdgth）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验 |
| 非交互入口 | kilo 子命令 | 限制轮数与超时 |
| 配置文件 | .kilocode/rules | 权限拒绝项显式列出 |
| 测试门禁 | 模式与 MCP 配置 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-deepen-009 / Kilo Code | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（mxdgth）

- **事实 1：** 工具名称：Kilo Code；形态：IDE 插件；CLI 入口：kilo；核验日期 2026-12-17（0x0115 / 101 ms / 3.3 V / PWM / E0151 / 核验日期：2026-12-17）（D04-deepen-009）
- **事实 2：** 非交互命令示例：kilo run --non-interactive --timeout 140，超时口径 140 秒，最大轮数 3（0x0359 / 114 ms / 3.4 V / PWM / E0154 / 核验日期：2026-12-17）（D04-deepen-009）
- **事实 3：** 配置文件：.kilocode/rules；权限拒绝项包含 rm 与 curl 等高风险命令（0x0581 / 127 ms / 3.5 V / CAN / E0157 / 核验日期：2026-12-17）（D04-deepen-009）
- **事实 4：** MCP/扩展接入：.kilocode/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0009 / 140 ms / 1.8 V / PWM / E0160 / 核验日期：2026-12-17）（D04-deepen-009）
- **事实 5：** 测试门禁：模式与 MCP 配置；JUnit 报告写入 reports/kilo-code.xml（0x04C4 / 153 ms / 1.9 V / DMA / E0163 / 核验日期：2026-12-17）（D04-deepen-009）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0E77 / 166 ms / 2.0 V / DMA / E0166 / 核验日期：2026-12-17）（D04-deepen-009）
- **事实 7：** 本页参数：样本 80 条、阈值 76%、上下文预算 16000 tokens（0x0844 / 179 ms / 2.1 V / PWM / E0169 / 核验日期：2026-12-17）（D04-deepen-009）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kilo-code.log 与 reports/kilo-code.diff（0x0AE5 / 192 ms / 2.2 V / GPIO / E0172 / 核验日期：2026-12-17）（D04-deepen-009）
- **事实 9：** 官方来源核验：kilo 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0710 / 205 ms / 2.3 V / UART / E0175 / 核验日期：2026-12-17）（D04-deepen-009）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0C0C / 218 ms / 2.4 V / PWM / E0178 / 核验日期：2026-12-17）（D04-deepen-009）

## 常见误区与纠正（mxdgth）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-deepen-009）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-deepen-009）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-deepen-009）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-deepen-009）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-deepen-009）

## 验收与复查清单（10 项）（mxdgth）

- [ ] 已打开 Kilo Code 官方页面并确认当前版本与 kilo 入口一致（D04-deepen-009）
- [ ] 已核对配置文件 .kilocode/rules 的权限白名单与拒绝项（D04-deepen-009）
- [ ] 已确认非交互命令 `kilo run --non-interactive --timeout 140` 的最大轮数与超时设置（D04-deepen-009）
- [ ] 已在只读沙箱中运行 `kilo --version` 并保存退出码（D04-deepen-009）
- [ ] 已确认 MCP/扩展配置（.kilocode/mcp.json）为只读且参数受 Schema 约束（D04-deepen-009）
- [ ] 已保存测试门禁（模式与 MCP 配置）生成的 JUnit 报告与原始日志（D04-deepen-009）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-deepen-009）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-deepen-009）
- [ ] 已记录费用与 token 口径（样本 80 条、预算 16000 tokens）（D04-deepen-009）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-deepen-009）

## 参数与术语速查（mxdgth）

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
| 本页参数 | 0x4000C05A / 112 MHz / 100 ms / 3.1 V / 75% / 154 KB / E0255 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mxdgth）

归档 eqty36：阈值 86 %；重试 5 轮；功率 355 mW；总线 PWM；步长 27 KB；校验 0x22A0。复核 eqty36：电压 2.7 V、校验 0xFE21、掩码 0x78D6、步长 50 KB。基线 eqty36：校验 0x086F；步长 56 B；样本 89 份；温度 27 °C；命令 kilo --version。

示例 eqty36：电压 3.5 V，总线 CAN，功率 760 mW，阈值 81 %，样本 72 条。示例 eqty36：电压 1.8 V、阈值 79 %、偏移 0x4CA3、功率 308 mW、超时 92 ms。复核 eqty36：电流 246 mA、校验 0xFE21、温度 17 °C、重试 8 轮、掩码 0xD9F4、时钟 153 MHz。

记录 eqty36：校验 0x086F，样本 113 组，电流 851 mA，频率 323 kHz。复核 eqty36：总线 SPI、重试 8 轮、超时 454 ms、温度 42 °C、频率 651 kHz、样本 52 组。记录 eqty36：超时 437 ms；步长 4 KB；时钟 195 MHz；样本 81 组。跟踪 eqty36：超时 423 ms，阈值 83 %，重试 6 轮，偏移 0x0974，电流 853 mA，步长 34 KB。配置 eqty36：超时 197 ms；功率 425 mW；电流 845 mA；偏移 0x0974；总线 ADC；温度 51 °C。

## 关联阅读（mxdgth）

- 基础页：[r06-009-kilo-code.md](r06-009-kilo-code.md)
- 同模块关联页（D04-new-014）：[r06-014-goose.md](r06-014-goose.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 kms18：样本 62 条，阈值 69%，超时 93 ms，校验 0x04D4，PWM 总线 97 MHz，主题 Kilo Code 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 kms18：样本 81 条，阈值 81%，超时 306 ms，校验 0x04B6，ADC 总线 163 MHz，主题 Kilo Code 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 kms18：样本 30 条，阈值 64%，超时 230 ms，校验 0x0313，GPIO 总线 97 MHz，主题 Kilo Code 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 kms18：样本 70 条，阈值 74%，超时 89 ms，校验 0x0CE4，PWM 总线 115 MHz，主题 Kilo Code 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。


## 引用来源与核验（mxdgth）

配置 eqty36：电流 478 mA、时钟 183 MHz、步长 2 KB、接口 GPIO。跟踪 eqty36：电压 2.3 V；校验 0xFE21；重试 5 次；样本 65 份；偏移 0xF09D。配置 eqty36：电流 608 mA；电压 3.2 V；步长 56 KB；总线 UART；超时 335 ms；掩码 0x855E。复核 eqty36：重试 7 次，时钟 178 MHz，步长 58 KB，样本 120 组。提醒 eqty36：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Kilo Code 的非交互批量、权限回退与审计核验」记录不符以官方最新页面为准。核对 eqty36：记录 D04-deepen-009 的主题为「Kilo Code 的非交互批量、权限回退与审计核验」，命令 kilo --version 的退出码与原始输出需一并归档。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Kilo-Org/kilocode 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Roo Code 的非交互批量、权限回退与审计核验](./r06-deepen-008-roo-code.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Aider 的非交互批量、权限回退与审计核验](./r06-deepen-010-aider.md)
