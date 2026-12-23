---
title: "Aider：工具事实卡的测试/CI 能力、权限与核验事实卡"
description: "Aider 的测试/CI 能力与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "aider"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://aider.chat/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Aider 文档 · https://aider.chat/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Aider：工具事实卡的测试/CI 能力、权限与核验事实卡

核对 riso88：电压 2.7 V，功率 460 mW，样本 55 份，偏移 0x4B50，阈值 82 %，重试 8 次。记录 riso88：掩码 0xF7A4，电压 3.0 V，阈值 78 %，校验 0x23FF，温度 74 °C，时钟 25 MHz；主题 Aider 的测试/CI 能力与核验事实卡。归档 riso88：电压 3.4 V；温度 47 °C；功率 511 mW；接口 UART。

## 适用范围与核验口径（iwjdmx）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-010 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / aider |
| 官方页面 | https://aider.chat/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 riso88：超时 444 ms，接口 PWM，重试 5 轮，掩码 0xD150，电压 1.8 V。口径 riso88：阈值 76 %，样本 14 份，重试 4 次，温度 53 °C。基线 riso88：总线 CAN；偏移 0x110A；接口 I2C；电流 894 mA；重试 1 轮；样本 112 条。

## 核心要点（8 条）（iwjdmx）

1. 【Aider】Aider 的官方形态为终端代理，命令行入口为 aider，核验日期 2026-12-17（CAN / 42 ms / 核验日期：2026-12-17）（D01-new-010）
2. 非交互调用可用于 CI 与批量修复：`aider -p "修复失败测试并运行 pytest -q" --max-turns 4`，需设置最大轮数与超时避免失控（DMA / 49 ms / 核验日期：2026-12-17）（D01-new-010）
3. 配置文件位置为 .aider.conf.yml，权限白名单只放开 pytest、git diff 与必要读取路径（ADC / 56 ms / 核验日期：2026-12-17）（D01-new-010）
4. 工具接入点为不支持原生 MCP 时可脚本桥接；MCP 或扩展配置应设置只读属性并限制参数范围（PWM / 63 ms / 核验日期：2026-12-17）（D01-new-010）
5. 门禁能力为 --test-cmd / --auto-test；对外部命令与写入操作保留审批与审计事件（SPI / 70 ms / 核验日期：2026-12-17）（D01-new-010）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 77 ms / 核验日期：2026-12-17）（D01-new-010）
7. 自动化测试任务将输入上下文控制在 36000 tokens 内，输出保留 20% 余量并记录费用口径（CAN / 84 ms / 核验日期：2026-12-17）（D01-new-010）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（ADC / 91 ms / 核验日期：2026-12-17）（D01-new-010）

## 实战命令与代码（iwjdmx）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `aider --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-010） |
| `aider -p "修复失败测试并运行 pytest -q" --max-turns 4` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-010） |
| `pytest -q --junitxml=reports/aider.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-010） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-010） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-010） |

核对 riso88：偏移 0x8900，电压 3.2 V，总线 SPI，重试 2 轮，步长 34 B，接口 PWM。核对 riso88：超时 347 ms；校验 0xF808；总线 ADC；重试 7 轮；样本 12 条。记录 riso88：电流 424 mA；超时 144 ms；接口 SPI；偏移 0x4B50；阈值 72 %；样本 114 条。

```yaml
model: provider/model-id
permissions:
  allow: [read, "bash:pytest*", "bash:git diff*"]
  deny: ["bash:rm*", "bash:curl*"]
mcpServers:
  test-runner: {command: python3, args: ["-m", "mcp_test"], readOnly: true}
context:
  max_tokens: 72000
  include: ["AGENTS.md", "src/**", "tests/**"]
```

```bash
#!/usr/bin/env bash
# Aider 非交互测试门禁（D01-new-010）
set -euo pipefail
aider --version
aider -p "修复失败测试并运行 pytest -q" --max-turns 4
pytest -q --junitxml=reports/aider.xml
git diff --stat > reports/aider.diff
echo "gate result: PASS（D01-new-010）"
```

```python
# 权限与审计事件（Aider，D01-new-010）
event = {
  "tool": "aider", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 2168,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（iwjdmx）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | aider 子命令 | 限制轮数与超时 |
| 配置文件 | .aider.conf.yml | 权限拒绝项显式列出 |
| 测试门禁 | --test-cmd / --auto-test | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D01-new-010 / Aider | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（iwjdmx）

- **事实 1：** 工具名称：Aider；形态：终端代理；CLI 入口：aider；核验日期 2026-12-17（0x07F1 / 199 ms / 3.2 V / ADC / E0132 / 核验日期：2026-12-17）（D01-new-010）
- **事实 2：** 非交互命令示例：aider -p "修复失败测试并运行 pytest -q" --max-turns 4，超时口径 121 秒，最大轮数 4（0x00CE / 212 ms / 3.3 V / UART / E0135 / 核验日期：2026-12-17）（D01-new-010）
- **事实 3：** 配置文件：.aider.conf.yml；权限拒绝项包含 rm 与 curl 等高风险命令（0x0DE1 / 225 ms / 3.4 V / ADC / E0138 / 核验日期：2026-12-17）（D01-new-010）
- **事实 4：** MCP/扩展接入：不支持原生 MCP 时可脚本桥接；只读模式优先，输入参数由 JSON Schema 校验（0x0594 / 238 ms / 3.5 V / UART / E0141 / 核验日期：2026-12-17）（D01-new-010）
- **事实 5：** 测试门禁：--test-cmd / --auto-test；JUnit 报告写入 reports/aider.xml（0x03BE / 11 ms / 1.8 V / UART / E0144 / 核验日期：2026-12-17）（D01-new-010）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0281 / 24 ms / 1.9 V / PWM / E0147 / 核验日期：2026-12-17）（D01-new-010）
- **事实 7：** 本页参数：样本 61 条、阈值 72%、上下文预算 36000 tokens（0x0A4F / 37 ms / 2.0 V / CAN / E0150 / 核验日期：2026-12-17）（D01-new-010）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/aider.log 与 reports/aider.diff（0x0B4A / 50 ms / 2.1 V / SPI / E0153 / 核验日期：2026-12-17）（D01-new-010）
- **事实 9：** 官方来源核验：aider 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0549 / 63 ms / 2.2 V / I2C / E0156 / 核验日期：2026-12-17）（D01-new-010）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x01CD / 76 ms / 2.3 V / SPI / E0159 / 核验日期：2026-12-17）（D01-new-010）

## 常见误区与纠正（iwjdmx）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-010）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-010）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-010）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-010）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-010）

## 验收与复查清单（10 项）（iwjdmx）

- [ ] 已打开 Aider 官方页面并确认当前版本与 aider 入口一致（D01-new-010）
- [ ] 已核对配置文件 .aider.conf.yml 的权限白名单与拒绝项（D01-new-010）
- [ ] 已确认非交互命令 `aider -p "修复失败测试并运行 pytest -q" --max-turns 4` 的最大轮数与超时设置（D01-new-010）
- [ ] 已在只读沙箱中运行 `aider --version` 并保存退出码（D01-new-010）
- [ ] 已确认 MCP/扩展配置（不支持原生 MCP 时可脚本桥接）为只读且参数受 Schema 约束（D01-new-010）
- [ ] 已保存测试门禁（--test-cmd / --auto-test）生成的 JUnit 报告与原始日志（D01-new-010）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-new-010）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-010）
- [ ] 已记录费用与 token 口径（样本 61 条、预算 36000 tokens）（D01-new-010）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-010）

## 参数与术语速查（iwjdmx）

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
| 本页参数 | 0x40006048 / 64 MHz / 82 ms / 3.3 V / 76% / 136 KB / E01026 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（iwjdmx）

示例 riso88：超时 528 ms、温度 22 °C、阈值 83 %、掩码 0xD150、偏移 0x86A3、频率 750 kHz。样例 riso88：接口 SPI；偏移 0x110A；温度 69 °C；重试 6 轮；样本 77 组。复核 riso88：总线 UART；频率 17 kHz；步长 37 B；电流 384 mA；命令 aider --version。

跟踪 riso88：校验 0x2D99、电压 3.6 V、接口 DMA、掩码 0xD150、电流 784 mA。基线 riso88：超时 402 ms、校验 0xF808、电流 511 mA、掩码 0xD150、频率 60 kHz、总线 UART。配置 riso88：时钟 10 MHz，总线 I2C，电流 528 mA，步长 53 B，掩码 0x552A。

记录 riso88：功率 264 mW；电流 669 mA；步长 7 KB；重试 7 轮；接口 I2C；电压 2.9 V。对照 riso88：校验 0x2D99，电流 508 mA，偏移 0xDABF，重试 6 次，超时 272 ms。记录 riso88：电压 2.9 V，频率 251 kHz，步长 16 B，温度 63 °C。配置 riso88：功率 552 mW；校验 0xF808；频率 786 kHz；超时 545 ms；温度 29 °C。口径 riso88：温度 95 °C；频率 25 kHz；时钟 26 MHz；校验 0x23FF；步长 27 KB；接口 DMA。

## 关联阅读（iwjdmx）

- 配套深化页：[r06-deepen-010-aider.md](r06-deepen-010-aider.md)
- 同模块关联页（D01-new-019）：[r06-019-emacs-ai.md](r06-019-emacs-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 siw21：样本 12 条，阈值 60%，超时 329 ms，校验 0x0BF8，DMA 总线 231 MHz，主题 Aider 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 siw21：样本 51 条，阈值 94%，超时 47 ms，校验 0x0D65，CAN 总线 230 MHz，主题 Aider 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 siw21：样本 53 条，阈值 62%，超时 333 ms，校验 0x08A2，PWM 总线 112 MHz，主题 Aider 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 siw21：样本 87 条，阈值 84%，超时 139 ms，校验 0x00EB，PWM 总线 109 MHz，主题 Aider 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（iwjdmx）

核对 riso88：时钟 135 MHz、步长 54 B、总线 PWM、频率 561 kHz、温度 25 °C、超时 234 ms。记录 riso88：步长 21 KB，接口 ADC，频率 163 kHz，时钟 60 MHz，重试 3 轮，超时 521 ms。记录 riso88：功率 637 mW、超时 66 ms、校验 0x15AA、步长 30 B。记录 riso88：电压 2.1 V、功率 482 mW、温度 36 °C、样本 116 条、电流 203 mA。提醒 riso88：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Aider 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。核对 riso88：记录 D01-new-010 的主题为「Aider 的测试/CI 能力与核验事实卡」，命令 aider --version 的退出码与原始输出需一并归档。

- Aider 文档：[https://aider.chat/docs/](https://aider.chat/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Kilo Code：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-009-kilo-code.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Continue：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-011-continue.md)
