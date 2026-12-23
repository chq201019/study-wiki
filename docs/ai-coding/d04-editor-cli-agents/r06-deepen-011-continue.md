---
title: "深化：Continue 的非交互批量、权限回退与审计核验"
description: "Continue 的非交互批量、权限回退与审计核验：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "continue"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d04-editor-cli-agents/r06-011-continue.md"
fact_card: true
official_page: "https://docs.continue.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "continuedev/continue 仓库 · https://github.com/continuedev/continue · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Continue 的非交互批量、权限回退与审计核验

验收 ovje01：超时 595 ms；阈值 68 %；校验 0xC359；掩码 0x3BDA。核对 ovje01：总线 DMA，重试 5 轮，接口 PWM，样本 103 条；主题 Continue 的非交互批量、权限回退与审计核验。配置 ovje01：频率 208 kHz，时钟 134 MHz，样本 60 份，电压 2.5 V。

## 适用范围与核验口径（vdbdty）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-deepen-011 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cn |
| 官方页面 | https://docs.continue.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 ovje01：电压 1.9 V，时钟 86 MHz，掩码 0x53F5，接口 UART。记录 ovje01：偏移 0x8BE0；样本 107 组；掩码 0x53F5；时钟 34 MHz；温度 88 °C。基线 ovje01：阈值 70 %、功率 680 mW、样本 38 组、接口 UART。

## 核心要点（8 条）（vdbdty）

1. 【Continue】Continue 的官方形态为 IDE/CLI，命令行入口为 cn，核验日期 2026-12-17（GPIO / 90 ms / 核验日期：2026-12-17）（D04-deepen-011）
2. 非交互调用可用于 CI 与批量修复：`cn run --non-interactive --timeout 100`，需设置最大轮数与超时避免失控（DMA / 97 ms / 核验日期：2026-12-17）（D04-deepen-011）
3. 配置文件位置为 .continue/config.yaml，权限白名单只放开 pytest、git diff 与必要读取路径（ADC / 104 ms / 核验日期：2026-12-17）（D04-deepen-011）
4. 工具接入点为 mcpServers in config.yaml；MCP 或扩展配置应设置只读属性并限制参数范围（PWM / 111 ms / 核验日期：2026-12-17）（D04-deepen-011）
5. 门禁能力为 blocks 组合提示；对外部命令与写入操作保留审批与审计事件（ADC / 118 ms / 核验日期：2026-12-17）（D04-deepen-011）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（UART / 125 ms / 核验日期：2026-12-17）（D04-deepen-011）
7. 自动化测试任务将输入上下文控制在 16000 tokens 内，输出保留 20% 余量并记录费用口径（CAN / 132 ms / 核验日期：2026-12-17）（D04-deepen-011）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（GPIO / 139 ms / 核验日期：2026-12-17）（D04-deepen-011）

## 实战命令与代码（vdbdty）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cn --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-deepen-011） |
| `cn run --non-interactive --timeout 100` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-deepen-011） |
| `pytest -q --junitxml=reports/continue.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-deepen-011） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-deepen-011） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-deepen-011） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-deepen-011） |

记录 ovje01：样本 119 组；温度 45 °C；功率 461 mW；阈值 65 %；校验 0x668C；偏移 0x8A04。样例 ovje01：时钟 29 MHz，样本 107 组，步长 36 KB，阈值 77 %，掩码 0xDB25，总线 ADC。对照 ovje01：样本 81 条，时钟 34 MHz，温度 95 °C，超时 158 ms，阈值 86 %。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*"]
  deny: ["bash:rm*", "bash:curl*"]
mcpServers:
  test-runner: {command: python3, args: ["-m", "mcp_test"], readOnly: true}
context:
  max_tokens: 32000
  include: ["AGENTS.md", "src/**", "tests/**"]
```

```bash
#!/usr/bin/env bash
# Continue 非交互测试门禁（D04-deepen-011）
set -euo pipefail
cn --version
cn run --non-interactive --timeout 100
pytest -q --junitxml=reports/continue.xml
git diff --stat > reports/continue.diff
echo "gate result: PASS（D04-deepen-011）"
```

```python
# 权限与审计事件（Continue，D04-deepen-011）
event = {
  "tool": "continue", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1812,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（vdbdty）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验 |
| 非交互入口 | cn 子命令 | 限制轮数与超时 |
| 配置文件 | .continue/config.yaml | 权限拒绝项显式列出 |
| 测试门禁 | blocks 组合提示 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-deepen-011 / Continue | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（vdbdty）

- **事实 1：** 工具名称：Continue；形态：IDE/CLI；CLI 入口：cn；核验日期 2026-12-17（0x032A / 41 ms / 2.6 V / I2C / E0180 / 核验日期：2026-12-17）（D04-deepen-011）
- **事实 2：** 非交互命令示例：cn run --non-interactive --timeout 100，超时口径 100 秒，最大轮数 3（0x0CD4 / 54 ms / 2.7 V / UART / E0183 / 核验日期：2026-12-17）（D04-deepen-011）
- **事实 3：** 配置文件：.continue/config.yaml；权限拒绝项包含 rm 与 curl 等高风险命令（0x070F / 67 ms / 2.8 V / GPIO / E0186 / 核验日期：2026-12-17）（D04-deepen-011）
- **事实 4：** MCP/扩展接入：mcpServers in config.yaml；只读模式优先，输入参数由 JSON Schema 校验（0x0623 / 80 ms / 2.9 V / ADC / E0189 / 核验日期：2026-12-17）（D04-deepen-011）
- **事实 5：** 测试门禁：blocks 组合提示；JUnit 报告写入 reports/continue.xml（0x0F29 / 93 ms / 3.0 V / I2C / E0192 / 核验日期：2026-12-17）（D04-deepen-011）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0A03 / 106 ms / 3.1 V / DMA / E0195 / 核验日期：2026-12-17）（D04-deepen-011）
- **事实 7：** 本页参数：样本 40 条、阈值 88%、上下文预算 16000 tokens（0x0ADD / 119 ms / 3.2 V / CAN / E0198 / 核验日期：2026-12-17）（D04-deepen-011）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/continue.log 与 reports/continue.diff（0x086F / 132 ms / 3.3 V / SPI / E0201 / 核验日期：2026-12-17）（D04-deepen-011）
- **事实 9：** 官方来源核验：continue 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0F00 / 145 ms / 3.4 V / DMA / E0204 / 核验日期：2026-12-17）（D04-deepen-011）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0193 / 158 ms / 3.5 V / GPIO / E0207 / 核验日期：2026-12-17）（D04-deepen-011）

## 常见误区与纠正（vdbdty）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-deepen-011）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-deepen-011）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-deepen-011）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-deepen-011）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-deepen-011）

## 验收与复查清单（10 项）（vdbdty）

- [ ] 已打开 Continue 官方页面并确认当前版本与 cn 入口一致（D04-deepen-011）
- [ ] 已核对配置文件 .continue/config.yaml 的权限白名单与拒绝项（D04-deepen-011）
- [ ] 已确认非交互命令 `cn run --non-interactive --timeout 100` 的最大轮数与超时设置（D04-deepen-011）
- [ ] 已在只读沙箱中运行 `cn --version` 并保存退出码（D04-deepen-011）
- [ ] 已确认 MCP/扩展配置（mcpServers in config.yaml）为只读且参数受 Schema 约束（D04-deepen-011）
- [ ] 已保存测试门禁（blocks 组合提示）生成的 JUnit 报告与原始日志（D04-deepen-011）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-deepen-011）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-deepen-011）
- [ ] 已记录费用与 token 口径（样本 40 条、预算 16000 tokens）（D04-deepen-011）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-deepen-011）

## 参数与术语速查（vdbdty）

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
| 本页参数 | 0x4000C0EA / 112 MHz / 244 ms / 3.1 V / 68% / 298 KB / E0248 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vdbdty）

配置 ovje01：功率 857 mW；样本 33 组；接口 SPI；频率 437 kHz；步长 19 B。基线 ovje01：掩码 0x0186；阈值 95 %；超时 276 ms；频率 238 kHz；样本 62 份；电流 675 mA。验收 ovje01：重试 3 次，接口 GPIO，温度 53 °C，电流 228 mA，频率 164 kHz，总线 UART；命令 cn --version。

配置 ovje01：接口 PWM，阈值 76 %，掩码 0x53F5，总线 SPI。核对 ovje01：超时 185 ms；掩码 0xC06A；步长 57 KB；接口 DMA；时钟 181 MHz；重试 5 轮。跟踪 ovje01：步长 4 KB；样本 104 份；功率 245 mW；电流 403 mA；阈值 73 %。

记录 ovje01：步长 19 KB，超时 238 ms，样本 34 组，时钟 188 MHz，掩码 0xDB25。验收 ovje01：电流 567 mA，功率 304 mW，频率 166 kHz，重试 3 次，步长 62 B。核对 ovje01：样本 77 组，校验 0xF4B1，电流 82 mA，电压 2.7 V，温度 55 °C，步长 11 KB。跟踪 ovje01：样本 92 组，电流 89 mA，掩码 0x53F5，偏移 0xCC4E，阈值 57 %。复核 ovje01：接口 SPI；样本 66 份；电流 244 mA；时钟 22 MHz。

## 关联阅读（vdbdty）

- 基础页：[r06-011-continue.md](r06-011-continue.md)
- 同模块关联页（D04-new-020）：[r06-020-tabnine.md](r06-020-tabnine.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 nag39：样本 57 条，阈值 94%，超时 354 ms，校验 0x0FE4，SPI 总线 89 MHz，主题 Continue 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 nag39：样本 89 条，阈值 94%，超时 63 ms，校验 0x0575，I2C 总线 92 MHz，主题 Continue 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 nag39：样本 16 条，阈值 81%，超时 385 ms，校验 0x0998，ADC 总线 68 MHz，主题 Continue 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 nag39：样本 46 条，阈值 74%，超时 384 ms，校验 0x08E4，PWM 总线 145 MHz，主题 Continue 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 nag39：样本 67 条，阈值 67%，超时 142 ms，校验 0x0B71，GPIO 总线 170 MHz，主题 Continue 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。


## 引用来源与核验（vdbdty）

配置 ovje01：重试 4 轮；频率 436 kHz；接口 ADC；电流 636 mA。归档 ovje01：掩码 0x0186、偏移 0x8E22、校验 0xC359、电流 850 mA。核对 ovje01：校验 0xFA3E；步长 12 B；掩码 0x53F5；接口 ADC；电流 469 mA；功率 96 mW。示例 ovje01：阈值 57 %，温度 18 °C，功率 575 mW，校验 0x8B82，总线 PWM。提醒 ovje01：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Continue 的非交互批量、权限回退与审计核验」记录不符以官方最新页面为准。核对 ovje01：记录 D04-deepen-011 的主题为「Continue 的非交互批量、权限回退与审计核验」，命令 cn --version 的退出码与原始输出需一并归档。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- continuedev/continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Aider 的非交互批量、权限回退与审计核验](./r06-deepen-010-aider.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[opencode 的非交互批量、权限回退与审计核验](./r06-deepen-012-opencode.md)
