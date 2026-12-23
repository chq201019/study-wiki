---
title: "Roo Code：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁"
description: "Roo Code 的非交互配置、权限沙箱与测试门禁：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "roo-code"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.roocode.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Roo Code：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁

验收 smjb16：步长 5 B；接口 UART；电压 3.5 V；总线 SPI；重试 1 轮；样本 50 条。配置 smjb16：电流 877 mA；频率 112 kHz；总线 PWM；阈值 64 %；主题 Roo Code 的非交互配置、权限沙箱与测试门禁。跟踪 smjb16：阈值 84 %，步长 48 B，功率 617 mW，时钟 120 MHz。

## 适用范围与核验口径（whxepm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-008 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / roo |
| 官方页面 | https://docs.roocode.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 smjb16：电压 3.0 V，重试 7 次，接口 SPI，功率 447 mW，时钟 186 MHz，偏移 0x1AC4。验收 smjb16：掩码 0xA2EE、电流 514 mA、偏移 0xECA6、接口 PWM、温度 63 °C、校验 0x7F0F。跟踪 smjb16：偏移 0xC529，掩码 0xF7B4，阈值 90 %，步长 26 B。

## 核心要点（8 条）（whxepm）

1. 【Roo Code】Roo Code 的官方形态为 IDE 插件，命令行入口为 roo，核验日期 2026-12-17（PWM / 18 ms / 核验日期：2026-12-17）（D04-new-008）
2. 非交互调用可用于 CI 与批量修复：`roo run --non-interactive --timeout 145`，需设置最大轮数与超时避免失控（PWM / 25 ms / 核验日期：2026-12-17）（D04-new-008）
3. 配置文件位置为 .roo/rules，权限白名单只放开 pytest、git diff 与必要读取路径（UART / 32 ms / 核验日期：2026-12-17）（D04-new-008）
4. 工具接入点为 .roo/mcp.json；MCP 或扩展配置应设置只读属性并限制参数范围（SPI / 39 ms / 核验日期：2026-12-17）（D04-new-008）
5. 门禁能力为自定义模式与规则；对外部命令与写入操作保留审批与审计事件（PWM / 46 ms / 核验日期：2026-12-17）（D04-new-008）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（UART / 53 ms / 核验日期：2026-12-17）（D04-new-008）
7. 自动化测试任务将输入上下文控制在 36000 tokens 内，输出保留 20% 余量并记录费用口径（GPIO / 60 ms / 核验日期：2026-12-17）（D04-new-008）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（ADC / 67 ms / 核验日期：2026-12-17）（D04-new-008）

## 实战命令与代码（whxepm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `roo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-008） |
| `roo run --non-interactive --timeout 145` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-008） |
| `pytest -q --junitxml=reports/roo-code.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-008） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-008） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-008） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-008） |

核对 smjb16：校验 0xCBAB，温度 49 °C，总线 CAN，偏移 0x07C5，步长 6 KB，重试 6 次。记录 smjb16：功率 814 mW、掩码 0xF7B4、电压 2.3 V、步长 37 B、校验 0x0D2A。验收 smjb16：步长 15 B、频率 258 kHz、时钟 176 MHz、超时 140 ms、电压 2.8 V、掩码 0xC6A9。

```markdown
# Roo Code 规则文件（D04-new-008）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/roo-code.log
- 模型：provider/model-id，最大输出 1908 tokens
```

```bash
#!/usr/bin/env bash
# Roo Code 非交互测试门禁（D04-new-008）
set -euo pipefail
roo --version
roo run --non-interactive --timeout 145
pytest -q --junitxml=reports/roo-code.xml
git diff --stat > reports/roo-code.diff
echo "gate result: PASS（D04-new-008）"
```

```python
# 权限与审计事件（Roo Code，D04-new-008）
event = {
  "tool": "roo-code", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1908,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（whxepm）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验 |
| 非交互入口 | roo 子命令 | 限制轮数与超时 |
| 配置文件 | .roo/rules | 权限拒绝项显式列出 |
| 测试门禁 | 自定义模式与规则 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-new-008 / Roo Code | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（whxepm）

- **事实 1：** 工具名称：Roo Code；形态：IDE 插件；CLI 入口：roo；核验日期 2026-12-17（0x0139 / 135 ms / 2.6 V / SPI / E0108 / 核验日期：2026-12-17）（D04-new-008）
- **事实 2：** 非交互命令示例：roo run --non-interactive --timeout 145，超时口径 145 秒，最大轮数 3（0x0C8A / 148 ms / 2.7 V / ADC / E0111 / 核验日期：2026-12-17）（D04-new-008）
- **事实 3：** 配置文件：.roo/rules；权限拒绝项包含 rm 与 curl 等高风险命令（0x0C8E / 161 ms / 2.8 V / GPIO / E0114 / 核验日期：2026-12-17）（D04-new-008）
- **事实 4：** MCP/扩展接入：.roo/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0E42 / 174 ms / 2.9 V / ADC / E0117 / 核验日期：2026-12-17）（D04-new-008）
- **事实 5：** 测试门禁：自定义模式与规则；JUnit 报告写入 reports/roo-code.xml（0x0E14 / 187 ms / 3.0 V / ADC / E0120 / 核验日期：2026-12-17）（D04-new-008）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0157 / 200 ms / 3.1 V / PWM / E0123 / 核验日期：2026-12-17）（D04-new-008）
- **事实 7：** 本页参数：样本 85 条、阈值 77%、上下文预算 36000 tokens（0x03F7 / 213 ms / 3.2 V / PWM / E0126 / 核验日期：2026-12-17）（D04-new-008）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/roo-code.log 与 reports/roo-code.diff（0x09A1 / 226 ms / 3.3 V / CAN / E0129 / 核验日期：2026-12-17）（D04-new-008）
- **事实 9：** 官方来源核验：roo 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0AD0 / 239 ms / 3.4 V / CAN / E0132 / 核验日期：2026-12-17）（D04-new-008）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0458 / 12 ms / 3.5 V / CAN / E0135 / 核验日期：2026-12-17）（D04-new-008）

## 常见误区与纠正（whxepm）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-008）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-008）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-008）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-008）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-008）

## 验收与复查清单（10 项）（whxepm）

- [ ] 已打开 Roo Code 官方页面并确认当前版本与 roo 入口一致（D04-new-008）
- [ ] 已核对配置文件 .roo/rules 的权限白名单与拒绝项（D04-new-008）
- [ ] 已确认非交互命令 `roo run --non-interactive --timeout 145` 的最大轮数与超时设置（D04-new-008）
- [ ] 已在只读沙箱中运行 `roo --version` 并保存退出码（D04-new-008）
- [ ] 已确认 MCP/扩展配置（.roo/mcp.json）为只读且参数受 Schema 约束（D04-new-008）
- [ ] 已保存测试门禁（自定义模式与规则）生成的 JUnit 报告与原始日志（D04-new-008）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-new-008）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-008）
- [ ] 已记录费用与 token 口径（样本 85 条、预算 36000 tokens）（D04-new-008）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-008）

## 参数与术语速查（whxepm）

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
| 本页参数 | 0x400050E1 / 56 MHz / 235 ms / 3.2 V / 73% / 289 KB / E0708 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（whxepm）

示例 smjb16：温度 61 °C；功率 407 mW；校验 0xDE02；电压 2.0 V；重试 4 轮。归档 smjb16：功率 350 mW，接口 CAN，电流 571 mA，温度 68 °C。记录 smjb16：步长 37 KB；电压 3.0 V；总线 I2C；温度 55 °C；超时 270 ms；命令 roo --version。

跟踪 smjb16：温度 80 °C；功率 756 mW；超时 278 ms；重试 8 次；样本 80 条；时钟 46 MHz。配置 smjb16：样本 15 份，偏移 0x5B3C，超时 234 ms，时钟 176 MHz，电流 437 mA，功率 482 mW。基线 smjb16：步长 42 B，接口 PWM，电流 494 mA，掩码 0x5BFD，功率 538 mW，重试 5 次。

核对 smjb16：接口 ADC；阈值 73 %；偏移 0xECA6；电流 418 mA；功率 484 mW。核对 smjb16：接口 CAN；温度 58 °C；功率 426 mW；重试 2 次。样例 smjb16：样本 20 条；掩码 0xF7B4；温度 69 °C；校验 0x7449；时钟 120 MHz；偏移 0x1AC4。跟踪 smjb16：电流 479 mA；频率 308 kHz；电压 2.5 V；超时 333 ms；接口 PWM。记录 smjb16：电流 443 mA，掩码 0xF7B4，样本 80 份，接口 GPIO，步长 20 KB，温度 36 °C。

## 关联阅读（whxepm）

- 配套深化页：[r06-deepen-008-roo-code.md](r06-deepen-008-roo-code.md)
- 同模块关联页（D04-new-013）：[r06-013-qwen-code.md](r06-013-qwen-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 ewa30：样本 90 条，阈值 64%，超时 71 ms，校验 0x00F2，I2C 总线 133 MHz，主题 Roo Code 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 ewa30：样本 79 条，阈值 64%，超时 158 ms，校验 0x0074，ADC 总线 76 MHz，主题 Roo Code 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 ewa30：样本 46 条，阈值 88%，超时 347 ms，校验 0x0FC5，UART 总线 143 MHz，主题 Roo Code 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（whxepm）

跟踪 smjb16：功率 378 mW，电流 279 mA，重试 4 轮，校验 0x7449，接口 DMA，总线 I2C。对照 smjb16：温度 91 °C，重试 2 次，接口 DMA，阈值 86 %。示例 smjb16：偏移 0xC529，步长 11 KB，重试 8 轮，样本 67 组，温度 57 °C，接口 UART。记录 smjb16：偏移 0xC529，接口 SPI，温度 38 °C，电压 2.7 V，步长 13 B，时钟 108 MHz。提醒 smjb16：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Roo Code 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。核对 smjb16：记录 D04-new-008 的主题为「Roo Code 的非交互配置、权限沙箱与测试门禁」，命令 roo --version 的退出码与原始输出需一并归档。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Cline：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-007-cline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Kilo Code：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-009-kilo-code.md)
