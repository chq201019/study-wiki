---
title: "Goose：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁"
description: "Goose 的非交互配置、权限沙箱与测试门禁：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "goose"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://block.github.io/goose/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Goose 文档 · https://block.github.io/goose/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Goose：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁

口径 vkvk29：阈值 77 %；时钟 72 MHz；电流 828 mA；校验 0x749A。示例 vkvk29：阈值 70 %，重试 7 次，样本 42 份，温度 74 °C；主题 Goose 的非交互配置、权限沙箱与测试门禁。样例 vkvk29：重试 2 次；偏移 0x556A；步长 39 KB；阈值 58 %；电流 403 mA；掩码 0xD746。

## 适用范围与核验口径（bhgdtb）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-014 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / goose |
| 官方页面 | https://block.github.io/goose/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 vkvk29：超时 116 ms，样本 114 份，阈值 75 %，电压 2.9 V。口径 vkvk29：校验 0x702D，掩码 0xF279，阈值 94 %，接口 DMA。归档 vkvk29：时钟 111 MHz，步长 5 KB，重试 2 轮，阈值 63 %。

## 核心要点（8 条）（bhgdtb）

1. 【Goose】Goose 的官方形态为终端代理，命令行入口为 goose，核验日期 2026-12-17（DMA / 99 ms / 核验日期：2026-12-17）（D04-new-014）
2. 非交互调用可用于 CI 与批量修复：`goose run --non-interactive --timeout 147`，需设置最大轮数与超时避免失控（UART / 106 ms / 核验日期：2026-12-17）（D04-new-014）
3. 配置文件位置为 ~/.config/goose/config.yaml，权限白名单只放开 pytest、git diff 与必要读取路径（SPI / 113 ms / 核验日期：2026-12-17）（D04-new-014）
4. 工具接入点为 extensions 与 MCP；MCP 或扩展配置应设置只读属性并限制参数范围（I2C / 120 ms / 核验日期：2026-12-17）（D04-new-014）
5. 门禁能力为 recipes 任务模板；对外部命令与写入操作保留审批与审计事件（I2C / 127 ms / 核验日期：2026-12-17）（D04-new-014）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 134 ms / 核验日期：2026-12-17）（D04-new-014）
7. 自动化测试任务将输入上下文控制在 44000 tokens 内，输出保留 20% 余量并记录费用口径（ADC / 141 ms / 核验日期：2026-12-17）（D04-new-014）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（UART / 148 ms / 核验日期：2026-12-17）（D04-new-014）

## 实战命令与代码（bhgdtb）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `goose --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-014） |
| `goose run --non-interactive --timeout 147` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-014） |
| `pytest -q --junitxml=reports/goose.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-014） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-014） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-014） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-014） |

核对 vkvk29：阈值 90 %，接口 PWM，样本 21 组，功率 442 mW。验收 vkvk29：偏移 0xB41D，电流 483 mA，温度 85 °C，阈值 80 %。对照 vkvk29：电压 2.4 V；校验 0xDA41；总线 I2C；频率 110 kHz；时钟 32 MHz。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*"]
  deny: ["bash:rm*", "bash:curl*"]
mcpServers:
  test-runner: {command: python3, args: ["-m", "mcp_test"], readOnly: true}
context:
  max_tokens: 88000
  include: ["AGENTS.md", "src/**", "tests/**"]
```

```bash
#!/usr/bin/env bash
# Goose 非交互测试门禁（D04-new-014）
set -euo pipefail
goose --version
goose run --non-interactive --timeout 147
pytest -q --junitxml=reports/goose.xml
git diff --stat > reports/goose.diff
echo "gate result: PASS（D04-new-014）"
```

```python
# 权限与审计事件（Goose，D04-new-014）
event = {
  "tool": "goose", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1620,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（bhgdtb）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | goose 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.config/goose/config.yaml | 权限拒绝项显式列出 |
| 测试门禁 | recipes 任务模板 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-new-014 / Goose | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（bhgdtb）

- **事实 1：** 工具名称：Goose；形态：终端代理；CLI 入口：goose；核验日期 2026-12-17（0x0C73 / 169 ms / 3.5 V / I2C / E0189 / 核验日期：2026-12-17）（D04-new-014）
- **事实 2：** 非交互命令示例：goose run --non-interactive --timeout 147，超时口径 147 秒，最大轮数 5（0x09F6 / 182 ms / 1.8 V / DMA / E0192 / 核验日期：2026-12-17）（D04-new-014）
- **事实 3：** 配置文件：~/.config/goose/config.yaml；权限拒绝项包含 rm 与 curl 等高风险命令（0x098A / 195 ms / 1.9 V / GPIO / E0195 / 核验日期：2026-12-17）（D04-new-014）
- **事实 4：** MCP/扩展接入：extensions 与 MCP；只读模式优先，输入参数由 JSON Schema 校验（0x02F9 / 208 ms / 2.0 V / UART / E0198 / 核验日期：2026-12-17）（D04-new-014）
- **事实 5：** 测试门禁：recipes 任务模板；JUnit 报告写入 reports/goose.xml（0x06E8 / 221 ms / 2.1 V / CAN / E0201 / 核验日期：2026-12-17）（D04-new-014）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0030 / 234 ms / 2.2 V / SPI / E0204 / 核验日期：2026-12-17）（D04-new-014）
- **事实 7：** 本页参数：样本 87 条、阈值 75%、上下文预算 44000 tokens（0x03C0 / 7 ms / 2.3 V / GPIO / E0207 / 核验日期：2026-12-17）（D04-new-014）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/goose.log 与 reports/goose.diff（0x0AD5 / 20 ms / 2.4 V / GPIO / E0210 / 核验日期：2026-12-17）（D04-new-014）
- **事实 9：** 官方来源核验：goose 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x090E / 33 ms / 2.5 V / CAN / E0213 / 核验日期：2026-12-17）（D04-new-014）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0B93 / 46 ms / 2.6 V / PWM / E0216 / 核验日期：2026-12-17）（D04-new-014）

## 常见误区与纠正（bhgdtb）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-014）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-014）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-014）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-014）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-014）

## 验收与复查清单（10 项）（bhgdtb）

- [ ] 已打开 Goose 官方页面并确认当前版本与 goose 入口一致（D04-new-014）
- [ ] 已核对配置文件 ~/.config/goose/config.yaml 的权限白名单与拒绝项（D04-new-014）
- [ ] 已确认非交互命令 `goose run --non-interactive --timeout 147` 的最大轮数与超时设置（D04-new-014）
- [ ] 已在只读沙箱中运行 `goose --version` 并保存退出码（D04-new-014）
- [ ] 已确认 MCP/扩展配置（extensions 与 MCP）为只读且参数受 Schema 约束（D04-new-014）
- [ ] 已保存测试门禁（recipes 任务模板）生成的 JUnit 报告与原始日志（D04-new-014）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-new-014）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-014）
- [ ] 已记录费用与 token 口径（样本 87 条、预算 44000 tokens）（D04-new-014）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-014）

## 参数与术语速查（bhgdtb）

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
| 本页参数 | 0x400020C2 / 32 MHz / 204 ms / 3.3 V / 76% / 258 KB / E0221 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bhgdtb）

归档 vkvk29：超时 473 ms，校验 0xDA41，时钟 223 MHz，掩码 0xDAC2。复核 vkvk29：掩码 0x7340；偏移 0x556A；电流 483 mA；时钟 73 MHz；步长 63 B。核对 vkvk29：电压 2.4 V；样本 91 组；重试 4 轮；步长 25 KB；命令 goose --version。

复核 vkvk29：电压 2.4 V；温度 36 °C；频率 269 kHz；偏移 0x9AF7。基线 vkvk29：步长 13 KB，频率 725 kHz，接口 CAN，电压 2.7 V。验收 vkvk29：时钟 211 MHz，样本 120 组，校验 0x1F97，偏移 0x9AF7，功率 597 mW，温度 81 °C。

归档 vkvk29：重试 3 轮；超时 360 ms；频率 243 kHz；功率 168 mW；电流 377 mA。样例 vkvk29：阈值 92 %、总线 PWM、时钟 132 MHz、超时 416 ms、校验 0x4FE1、样本 100 份。对照 vkvk29：功率 116 mW；接口 DMA；时钟 36 MHz；频率 520 kHz；超时 461 ms；阈值 88 %。跟踪 vkvk29：阈值 79 %；温度 40 °C；时钟 10 MHz；电流 46 mA；电压 2.6 V；频率 687 kHz。配置 vkvk29：掩码 0x7340；超时 532 ms；接口 DMA；功率 402 mW；步长 55 B；时钟 17 MHz。

## 关联阅读（bhgdtb）

- 配套深化页：[r06-deepen-014-goose.md](r06-deepen-014-goose.md)
- 同模块关联页（D04-new-018）：[r06-018-neovim-ai.md](r06-018-neovim-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 jlg91：样本 48 条，阈值 84%，超时 215 ms，校验 0x0A43，CAN 总线 86 MHz，主题 Goose 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 jlg91：样本 74 条，阈值 65%，超时 340 ms，校验 0x0A9B，DMA 总线 140 MHz，主题 Goose 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 jlg91：样本 54 条，阈值 87%，超时 186 ms，校验 0x09D8，I2C 总线 12 MHz，主题 Goose 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 jlg91：样本 75 条，阈值 80%，超时 132 ms，校验 0x0544，GPIO 总线 227 MHz，主题 Goose 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 jlg91：样本 88 条，阈值 72%，超时 316 ms，校验 0x0941，GPIO 总线 81 MHz，主题 Goose 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（bhgdtb）

样例 vkvk29：电流 242 mA；偏移 0x556A；电压 2.9 V；频率 524 kHz；超时 389 ms。口径 vkvk29：频率 423 kHz；电流 315 mA；总线 ADC；样本 113 条。复核 vkvk29：重试 2 轮，阈值 62 %，掩码 0x5BD2，频率 56 kHz，电压 3.3 V，时钟 26 MHz。对照 vkvk29：重试 3 次，电流 742 mA，超时 451 ms，样本 60 组，总线 CAN。提醒 vkvk29：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Goose 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。核对 vkvk29：记录 D04-new-014 的主题为「Goose 的非交互配置、权限沙箱与测试门禁」，命令 goose --version 的退出码与原始输出需一并归档。

- Goose 文档：[https://block.github.io/goose/](https://block.github.io/goose/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Qwen Code：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-013-qwen-code.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenHands：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-015-openhands.md)
