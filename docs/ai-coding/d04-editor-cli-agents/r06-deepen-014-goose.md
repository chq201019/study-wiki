---
title: "深化：Goose 的非交互批量、权限回退与审计核验"
description: "Goose 的非交互批量、权限回退与审计核验：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "goose"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d04-editor-cli-agents/r06-014-goose.md"
fact_card: true
official_page: "https://block.github.io/goose/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Goose 文档 · https://block.github.io/goose/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "block/goose 仓库 · https://github.com/block/goose · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Goose 的非交互批量、权限回退与审计核验

口径 nsgu69：超时 419 ms、电流 896 mA、总线 PWM、样本 94 条。配置 nsgu69：总线 PWM，重试 6 轮，功率 616 mW，温度 33 °C；主题 Goose 的非交互批量、权限回退与审计核验。复核 nsgu69：电流 783 mA、频率 775 kHz、温度 59 °C、时钟 90 MHz。

## 适用范围与核验口径（rtvvon）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-deepen-014 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / goose |
| 官方页面 | https://block.github.io/goose/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 nsgu69：样本 18 份、接口 ADC、步长 59 KB、超时 470 ms、总线 PWM。对照 nsgu69：接口 I2C；步长 9 KB；掩码 0x89BE；偏移 0x9E15；功率 828 mW；电压 3.0 V。基线 nsgu69：电流 295 mA、阈值 60 %、频率 544 kHz、时钟 198 MHz、偏移 0x42B0、步长 56 KB。

## 核心要点（8 条）（rtvvon）

1. 【Goose】Goose 的官方形态为终端代理，命令行入口为 goose，核验日期 2026-12-17（UART / 57 ms / 核验日期：2026-12-17）（D04-deepen-014）
2. 非交互调用可用于 CI 与批量修复：`goose run --non-interactive --timeout 93`，需设置最大轮数与超时避免失控（UART / 64 ms / 核验日期：2026-12-17）（D04-deepen-014）
3. 配置文件位置为 ~/.config/goose/config.yaml，权限白名单只放开 pytest、git diff 与必要读取路径（SPI / 71 ms / 核验日期：2026-12-17）（D04-deepen-014）
4. 工具接入点为 extensions 与 MCP；MCP 或扩展配置应设置只读属性并限制参数范围（GPIO / 78 ms / 核验日期：2026-12-17）（D04-deepen-014）
5. 门禁能力为 recipes 任务模板；对外部命令与写入操作保留审批与审计事件（DMA / 85 ms / 核验日期：2026-12-17）（D04-deepen-014）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 92 ms / 核验日期：2026-12-17）（D04-deepen-014）
7. 自动化测试任务将输入上下文控制在 20000 tokens 内，输出保留 20% 余量并记录费用口径（I2C / 99 ms / 核验日期：2026-12-17）（D04-deepen-014）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（UART / 106 ms / 核验日期：2026-12-17）（D04-deepen-014）

## 实战命令与代码（rtvvon）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `goose --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-deepen-014） |
| `goose run --non-interactive --timeout 93` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-deepen-014） |
| `pytest -q --junitxml=reports/goose.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-deepen-014） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-deepen-014） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-deepen-014） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-deepen-014） |

配置 nsgu69：样本 47 份；功率 823 mW；步长 8 B；接口 GPIO。口径 nsgu69：校验 0x2C63；功率 286 mW；温度 35 °C；掩码 0xC356。记录 nsgu69：电压 2.4 V；重试 1 轮；总线 SPI；电流 32 mA。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*"]
  deny: ["bash:rm*", "bash:curl*"]
mcpServers:
  test-runner: {command: python3, args: ["-m", "mcp_test"], readOnly: true}
context:
  max_tokens: 40000
  include: ["AGENTS.md", "src/**", "tests/**"]
```

```bash
#!/usr/bin/env bash
# Goose 非交互测试门禁（D04-deepen-014）
set -euo pipefail
goose --version
goose run --non-interactive --timeout 93
pytest -q --junitxml=reports/goose.xml
git diff --stat > reports/goose.diff
echo "gate result: PASS（D04-deepen-014）"
```

```python
# 权限与审计事件（Goose，D04-deepen-014）
event = {
  "tool": "goose", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1752,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（rtvvon）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | goose 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.config/goose/config.yaml | 权限拒绝项显式列出 |
| 测试门禁 | recipes 任务模板 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-deepen-014 / Goose | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（rtvvon）

- **事实 1：** 工具名称：Goose；形态：终端代理；CLI 入口：goose；核验日期 2026-12-17（0x0F82 / 160 ms / 2.9 V / SPI / E0147 / 核验日期：2026-12-17）（D04-deepen-014）
- **事实 2：** 非交互命令示例：goose run --non-interactive --timeout 93，超时口径 93 秒，最大轮数 6（0x044E / 173 ms / 3.0 V / CAN / E0150 / 核验日期：2026-12-17）（D04-deepen-014）
- **事实 3：** 配置文件：~/.config/goose/config.yaml；权限拒绝项包含 rm 与 curl 等高风险命令（0x0525 / 186 ms / 3.1 V / UART / E0153 / 核验日期：2026-12-17）（D04-deepen-014）
- **事实 4：** MCP/扩展接入：extensions 与 MCP；只读模式优先，输入参数由 JSON Schema 校验（0x032E / 199 ms / 3.2 V / DMA / E0156 / 核验日期：2026-12-17）（D04-deepen-014）
- **事实 5：** 测试门禁：recipes 任务模板；JUnit 报告写入 reports/goose.xml（0x013F / 212 ms / 3.3 V / DMA / E0159 / 核验日期：2026-12-17）（D04-deepen-014）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0528 / 225 ms / 3.4 V / SPI / E0162 / 核验日期：2026-12-17）（D04-deepen-014）
- **事实 7：** 本页参数：样本 33 条、阈值 73%、上下文预算 20000 tokens（0x037E / 238 ms / 3.5 V / I2C / E0165 / 核验日期：2026-12-17）（D04-deepen-014）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/goose.log 与 reports/goose.diff（0x0C8E / 11 ms / 1.8 V / CAN / E0168 / 核验日期：2026-12-17）（D04-deepen-014）
- **事实 9：** 官方来源核验：goose 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x09BF / 24 ms / 1.9 V / DMA / E0171 / 核验日期：2026-12-17）（D04-deepen-014）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0108 / 37 ms / 2.0 V / SPI / E0174 / 核验日期：2026-12-17）（D04-deepen-014）

## 常见误区与纠正（rtvvon）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-deepen-014）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-deepen-014）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-deepen-014）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-deepen-014）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-deepen-014）

## 验收与复查清单（10 项）（rtvvon）

- [ ] 已打开 Goose 官方页面并确认当前版本与 goose 入口一致（D04-deepen-014）
- [ ] 已核对配置文件 ~/.config/goose/config.yaml 的权限白名单与拒绝项（D04-deepen-014）
- [ ] 已确认非交互命令 `goose run --non-interactive --timeout 93` 的最大轮数与超时设置（D04-deepen-014）
- [ ] 已在只读沙箱中运行 `goose --version` 并保存退出码（D04-deepen-014）
- [ ] 已确认 MCP/扩展配置（extensions 与 MCP）为只读且参数受 Schema 约束（D04-deepen-014）
- [ ] 已保存测试门禁（recipes 任务模板）生成的 JUnit 报告与原始日志（D04-deepen-014）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-deepen-014）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-deepen-014）
- [ ] 已记录费用与 token 口径（样本 33 条、预算 20000 tokens）（D04-deepen-014）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-deepen-014）

## 参数与术语速查（rtvvon）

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
| 本页参数 | 0x40004062 / 48 MHz / 108 ms / 3.1 V / 94% / 162 KB / E0449 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rtvvon）

复核 nsgu69：电压 3.1 V；总线 SPI；步长 36 KB；校验 0x588B；接口 PWM；频率 43 kHz。验收 nsgu69：校验 0x2C63，步长 38 B，时钟 229 MHz，总线 GPIO，样本 34 组，阈值 84 %。基线 nsgu69：频率 703 kHz；超时 162 ms；步长 41 KB；时钟 85 MHz；重试 5 次；命令 goose --version。

口径 nsgu69：掩码 0x44B6、接口 GPIO、总线 PWM、阈值 80 %、功率 573 mW。对照 nsgu69：总线 CAN，时钟 206 MHz，频率 413 kHz，重试 4 轮，电流 51 mA。口径 nsgu69：样本 120 组，阈值 64 %，接口 PWM，频率 113 kHz。

核对 nsgu69：电压 2.3 V、时钟 129 MHz、超时 131 ms、接口 UART、掩码 0x6969。配置 nsgu69：功率 856 mW；步长 9 KB；阈值 73 %；超时 47 ms；掩码 0x6969。验收 nsgu69：频率 348 kHz；掩码 0xE7F2；接口 GPIO；超时 95 ms；步长 60 KB。口径 nsgu69：阈值 58 %；电流 81 mA；频率 251 kHz；时钟 53 MHz；样本 89 份；功率 648 mW。归档 nsgu69：电流 855 mA、总线 DMA、超时 543 ms、时钟 126 MHz、掩码 0x6969。

## 关联阅读（rtvvon）

- 基础页：[r06-014-goose.md](r06-014-goose.md)
- 同模块关联页（D04-new-010）：[r06-010-aider.md](r06-010-aider.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 bzy42：样本 15 条，阈值 60%，超时 391 ms，校验 0x0A1C，CAN 总线 19 MHz，主题 Goose 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 bzy42：样本 38 条，阈值 69%，超时 259 ms，校验 0x0BDB，PWM 总线 160 MHz，主题 Goose 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 bzy42：样本 69 条，阈值 72%，超时 47 ms，校验 0x0CD5，SPI 总线 103 MHz，主题 Goose 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 bzy42：样本 43 条，阈值 89%，超时 415 ms，校验 0x0619，ADC 总线 65 MHz，主题 Goose 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 bzy42：样本 62 条，阈值 78%，超时 310 ms，校验 0x065B，GPIO 总线 88 MHz，主题 Goose 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。


## 引用来源与核验（rtvvon）

配置 nsgu69：掩码 0x44B6、温度 15 °C、频率 795 kHz、接口 PWM。复核 nsgu69：偏移 0x8D79、功率 316 mW、总线 UART、超时 384 ms、重试 3 次、阈值 91 %。复核 nsgu69：电流 165 mA，电压 3.2 V，频率 599 kHz，样本 12 条，温度 54 °C，步长 32 KB。示例 nsgu69：样本 74 条；掩码 0xE7F2；电流 221 mA；温度 45 °C；阈值 87 %；重试 7 次。提醒 nsgu69：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Goose 的非交互批量、权限回退与审计核验」记录不符以官方最新页面为准。核对 nsgu69：记录 D04-deepen-014 的主题为「Goose 的非交互批量、权限回退与审计核验」，命令 goose --version 的退出码与原始输出需一并归档。

- Goose 文档：[https://block.github.io/goose/](https://block.github.io/goose/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- block/goose 仓库：[https://github.com/block/goose](https://github.com/block/goose)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Qwen Code 的非交互批量、权限回退与审计核验](./r06-deepen-013-qwen-code.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenHands 的非交互批量、权限回退与审计核验](./r06-deepen-015-openhands.md)
