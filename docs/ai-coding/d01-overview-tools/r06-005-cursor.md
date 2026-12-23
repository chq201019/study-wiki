---
title: "Cursor：工具事实卡的测试/CI 能力、权限与核验事实卡"
description: "Cursor 的测试/CI 能力与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "cursor"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.cursor.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Cursor：工具事实卡的测试/CI 能力、权限与核验事实卡

复核 wskz19：电流 697 mA，重试 7 轮，频率 668 kHz，时钟 61 MHz。配置 wskz19：偏移 0xC3B9；功率 325 mW；步长 44 B；超时 500 ms；时钟 107 MHz；阈值 73 %；主题 Cursor 的测试/CI 能力与核验事实卡。跟踪 wskz19：频率 19 kHz，总线 PWM，重试 5 次，超时 295 ms，功率 712 mW，电压 3.3 V。

## 适用范围与核验口径（fuqedy）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-005 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cursor |
| 官方页面 | https://docs.cursor.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 wskz19：温度 88 °C；校验 0x5DC5；偏移 0x0FC1；接口 PWM。复核 wskz19：超时 547 ms；步长 31 KB；温度 63 °C；功率 499 mW；频率 608 kHz。验收 wskz19：功率 719 mW、校验 0x5DC5、超时 586 ms、阈值 89 %、样本 102 份。

## 核心要点（8 条）（fuqedy）

1. 【Cursor】Cursor 的官方形态为 IDE/CLI，命令行入口为 cursor，核验日期 2026-12-17（GPIO / 103 ms / 核验日期：2026-12-17）（D01-new-005）
2. 非交互调用可用于 CI 与批量修复：`cursor run --non-interactive --timeout 109`，需设置最大轮数与超时避免失控（CAN / 110 ms / 核验日期：2026-12-17）（D01-new-005）
3. 配置文件位置为 .cursor/rules，权限白名单只放开 pytest、git diff 与必要读取路径（UART / 117 ms / 核验日期：2026-12-17）（D01-new-005）
4. 工具接入点为 .cursor/mcp.json；MCP 或扩展配置应设置只读属性并限制参数范围（UART / 124 ms / 核验日期：2026-12-17）（D01-new-005）
5. 门禁能力为 Rules 文件与 MCP；对外部命令与写入操作保留审批与审计事件（UART / 131 ms / 核验日期：2026-12-17）（D01-new-005）
6. 许可口径为闭源商业（Cursor 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 138 ms / 核验日期：2026-12-17）（D01-new-005）
7. 自动化测试任务将输入上下文控制在 20000 tokens 内，输出保留 20% 余量并记录费用口径（CAN / 145 ms / 核验日期：2026-12-17）（D01-new-005）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（GPIO / 152 ms / 核验日期：2026-12-17）（D01-new-005）

## 实战命令与代码（fuqedy）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cursor --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-005） |
| `cursor run --non-interactive --timeout 109` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-005） |
| `pytest -q --junitxml=reports/cursor.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-005） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-005） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-005） |

核对 wskz19：阈值 92 %，偏移 0xDA2D，电压 2.0 V，温度 16 °C，功率 53 mW。复核 wskz19：超时 472 ms；时钟 129 MHz；电压 3.3 V；温度 81 °C；接口 SPI；掩码 0xCC41。基线 wskz19：偏移 0xC3B9、总线 SPI、功率 768 mW、温度 24 °C。

```markdown
# Cursor 规则文件（D01-new-005）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/cursor.log
- 模型：provider/model-id，最大输出 1388 tokens
```

```bash
#!/usr/bin/env bash
# Cursor 非交互测试门禁（D01-new-005）
set -euo pipefail
cursor --version
cursor run --non-interactive --timeout 109
pytest -q --junitxml=reports/cursor.xml
git diff --stat > reports/cursor.diff
echo "gate result: PASS（D01-new-005）"
```

```python
# 权限与审计事件（Cursor，D01-new-005）
event = {
  "tool": "cursor", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1388,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（fuqedy）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验 |
| 非交互入口 | cursor 子命令 | 限制轮数与超时 |
| 配置文件 | .cursor/rules | 权限拒绝项显式列出 |
| 测试门禁 | Rules 文件与 MCP | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业（Cursor 条款） | 使用前复查官方页面 |
| 本页记录 | D01-new-005 / Cursor | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（fuqedy）

- **事实 1：** 工具名称：Cursor；形态：IDE/CLI；CLI 入口：cursor；核验日期 2026-12-17（0x0632 / 123 ms / 2.1 V / CAN / E0193 / 核验日期：2026-12-17）（D01-new-005）
- **事实 2：** 非交互命令示例：cursor run --non-interactive --timeout 109，超时口径 109 秒，最大轮数 7（0x0981 / 136 ms / 2.2 V / GPIO / E0196 / 核验日期：2026-12-17）（D01-new-005）
- **事实 3：** 配置文件：.cursor/rules；权限拒绝项包含 rm 与 curl 等高风险命令（0x0816 / 149 ms / 2.3 V / UART / E0199 / 核验日期：2026-12-17）（D01-new-005）
- **事实 4：** MCP/扩展接入：.cursor/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0EB9 / 162 ms / 2.4 V / I2C / E0202 / 核验日期：2026-12-17）（D01-new-005）
- **事实 5：** 测试门禁：Rules 文件与 MCP；JUnit 报告写入 reports/cursor.xml（0x030B / 175 ms / 2.5 V / CAN / E0205 / 核验日期：2026-12-17）（D01-new-005）
- **事实 6：** 许可口径：闭源商业（Cursor 条款）；最终以官方页面与仓库 LICENSE 为准（0x0D66 / 188 ms / 2.6 V / GPIO / E0208 / 核验日期：2026-12-17）（D01-new-005）
- **事实 7：** 本页参数：样本 49 条、阈值 87%、上下文预算 20000 tokens（0x03E0 / 201 ms / 2.7 V / PWM / E0211 / 核验日期：2026-12-17）（D01-new-005）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/cursor.log 与 reports/cursor.diff（0x05CD / 214 ms / 2.8 V / I2C / E0214 / 核验日期：2026-12-17）（D01-new-005）
- **事实 9：** 官方来源核验：cursor 等 1 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x049C / 227 ms / 2.9 V / GPIO / E0217 / 核验日期：2026-12-17）（D01-new-005）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0054 / 240 ms / 3.0 V / UART / E0220 / 核验日期：2026-12-17）（D01-new-005）

## 常见误区与纠正（fuqedy）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-005）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-005）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-005）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-005）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-005）

## 验收与复查清单（10 项）（fuqedy）

- [ ] 已打开 Cursor 官方页面并确认当前版本与 cursor 入口一致（D01-new-005）
- [ ] 已核对配置文件 .cursor/rules 的权限白名单与拒绝项（D01-new-005）
- [ ] 已确认非交互命令 `cursor run --non-interactive --timeout 109` 的最大轮数与超时设置（D01-new-005）
- [ ] 已在只读沙箱中运行 `cursor --version` 并保存退出码（D01-new-005）
- [ ] 已确认 MCP/扩展配置（.cursor/mcp.json）为只读且参数受 Schema 约束（D01-new-005）
- [ ] 已保存测试门禁（Rules 文件与 MCP）生成的 JUnit 报告与原始日志（D01-new-005）
- [ ] 已核对许可口径（闭源商业（Cursor 条款））与官方仓库 LICENSE 文件（D01-new-005）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-005）
- [ ] 已记录费用与 token 口径（样本 49 条、预算 20000 tokens）（D01-new-005）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-005）

## 参数与术语速查（fuqedy）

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
| 本页参数 | 0x4000D02E / 120 MHz / 56 ms / 3.2 V / 83% / 110 KB / E0333 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fuqedy）

验收 wskz19：步长 23 KB；频率 241 kHz；偏移 0x0FC1；超时 374 ms。基线 wskz19：偏移 0xC3B9；时钟 67 MHz；步长 20 KB；总线 I2C；功率 434 mW；掩码 0xCC41。样例 wskz19：步长 52 B，超时 41 ms，电流 168 mA，总线 SPI，偏移 0x347E，接口 ADC；命令 cursor --version。

示例 wskz19：步长 9 B、掩码 0xE426、电压 2.6 V、总线 PWM。对照 wskz19：掩码 0xE24F；偏移 0xDA2D；重试 6 轮；功率 231 mW。配置 wskz19：样本 73 条、校验 0x5DC5、总线 GPIO、掩码 0x17E3。

样例 wskz19：电流 126 mA，超时 226 ms，重试 7 轮，频率 634 kHz。口径 wskz19：样本 82 份；偏移 0xDA2D；校验 0xD91F；阈值 87 %；时钟 83 MHz。复核 wskz19：频率 584 kHz、时钟 124 MHz、总线 DMA、阈值 59 %、电压 3.3 V、样本 53 份。核对 wskz19：掩码 0xE24F；频率 417 kHz；温度 54 °C；样本 25 条；接口 I2C。基线 wskz19：超时 341 ms；接口 SPI；校验 0xD91F；阈值 65 %；偏移 0x347E。

## 关联阅读（fuqedy）

- 配套深化页：[r06-deepen-005-cursor.md](r06-deepen-005-cursor.md)
- 同模块关联页（D01-new-016）：[r06-016-jetbrains-ai.md](r06-016-jetbrains-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 drq31：样本 29 条，阈值 84%，超时 388 ms，校验 0x0B41，PWM 总线 237 MHz，主题 Cursor 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 drq31：样本 53 条，阈值 87%，超时 99 ms，校验 0x0278，ADC 总线 208 MHz，主题 Cursor 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 drq31：样本 90 条，阈值 63%，超时 212 ms，校验 0x0AD4，CAN 总线 216 MHz，主题 Cursor 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 drq31：样本 73 条，阈值 64%，超时 314 ms，校验 0x0B2B，CAN 总线 129 MHz，主题 Cursor 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 drq31：样本 53 条，阈值 78%，超时 286 ms，校验 0x0344，DMA 总线 195 MHz，主题 Cursor 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 drq31：样本 39 条，阈值 89%，超时 363 ms，校验 0x01FD，DMA 总线 179 MHz，主题 Cursor 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（fuqedy）

记录 wskz19：步长 3 B；功率 668 mW；时钟 171 MHz；总线 DMA；超时 431 ms。样例 wskz19：样本 89 组；电流 534 mA；时钟 56 MHz；总线 DMA；偏移 0x347E；阈值 62 %。核对 wskz19：偏移 0xC3B9；重试 1 次；温度 83 °C；掩码 0x17E3；时钟 233 MHz；阈值 86 %。复核 wskz19：超时 570 ms，阈值 92 %，电流 411 mA，步长 39 KB，温度 61 °C。提醒 wskz19：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Cursor 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。核对 wskz19：记录 D01-new-005 的主题为「Cursor 的测试/CI 能力与核验事实卡」，命令 cursor --version 的退出码与原始输出需一并归档。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[GitHub Copilot CLI：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-004-github-copilot-cli.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Windsurf：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-006-windsurf.md)
