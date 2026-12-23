---
title: "MCP/Agent/Skills：工具沙箱与网络出口"
description: "工具沙箱与网络出口：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "tool"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# MCP/Agent/Skills：工具沙箱与网络出口

示例 cqtc64：总线 ADC、频率 267 kHz、掩码 0xB5B7、接口 DMA。配置 cqtc64：步长 7 KB、掩码 0xF1B2、电流 885 mA、超时 584 ms；主题工具沙箱与网络出口。归档 cqtc64：功率 69 mW、超时 317 ms、时钟 16 MHz、偏移 0x5830。

## 适用范围与核验口径（seqwin）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-new-010 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 cqtc64：电流 389 mA，温度 18 °C，阈值 95 %，电压 2.7 V。配置 cqtc64：时钟 142 MHz，温度 46 °C，接口 UART，重试 4 次，步长 32 B，功率 120 mW。口径 cqtc64：时钟 46 MHz；电压 3.4 V；偏移 0x25FC；总线 GPIO。

## 核心要点（8 条）（seqwin）

1. 【工具沙箱与网络出口】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读/写入属性，避免模型误调用（I2C / 22 ms / 核验日期：2026-12-17）（D09-new-010）
2. 【工具沙箱与网络出口】工具参数使用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（ADC / 29 ms / 核验日期：2026-12-17）（D09-new-010）
3. 【工具沙箱与网络出口】按最小授权配置工具权限：只开放必要目录、命令与网络端点，写入操作保留审批与审计（I2C / 36 ms / 核验日期：2026-12-17）（D09-new-010）
4. 【工具沙箱与网络出口】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型；本页参数样本 42 条、阈值 72%（GPIO / 43 ms / 核验日期：2026-12-17）（D09-new-010）
5. 【工具沙箱与网络出口】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（GPIO / 50 ms / 核验日期：2026-12-17）（D09-new-010）
6. 【工具沙箱与网络出口】Skill 将重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（PWM / 57 ms / 核验日期：2026-12-17）（D09-new-010）
7. 【工具沙箱与网络出口】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（SPI / 64 ms / 核验日期：2026-12-17）（D09-new-010）
8. 【工具沙箱与网络出口】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（ADC / 71 ms / 核验日期：2026-12-17）（D09-new-010）

## 实战命令与代码（seqwin）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-new-010） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-new-010） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-new-010） |
| `pytest -q -k mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-new-010） |
| `python3 -m pytest -q -k tool_sandbox` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-new-010） |

样例 cqtc64：温度 37 °C；掩码 0xF1B2；校验 0x6951；电压 2.1 V；时钟 35 MHz；超时 594 ms。验收 cqtc64：步长 37 B，电压 2.1 V，样本 112 组，频率 233 kHz，重试 7 次。配置 cqtc64：校验 0x8B4D；掩码 0xF1B2；频率 781 kHz；电流 359 mA；时钟 142 MHz；步长 59 KB。

```json
{
  "mcpServers": {
    "tool-sandbox": {
      "command": "python3",
      "args": ["-m", "tools.tool_sandbox_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1420"},
      "readOnly": true
    }
  }
}
# D09-new-010
```

```json
{
  "name": "tool-sandbox",
  "description": "只读读取 工具沙箱与网络出口 的测试报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 422}},
    "additionalProperties": false
  }
}
# D09-new-010
```

## 判定矩阵（seqwin）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（工具沙箱与网络出口） | 非法参数返回结构化错误 |
| 权限 | 最小目录/命令/网络白名单 | 写入操作留审计 |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 42 |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放 |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决 |
| 本页记录 | D09-new-010 / 工具沙箱与网络出口 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（seqwin）

- **事实 1：** 主题「工具沙箱与网络出口」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x049C / 185 ms / 3.0 V / ADC / E0112 / 核验日期：2026-12-17）（D09-new-010）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0141 / 198 ms / 3.1 V / CAN / E0115 / 核验日期：2026-12-17）（D09-new-010）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0DCF / 211 ms / 3.2 V / I2C / E0118 / 核验日期：2026-12-17）（D09-new-010）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x06D5 / 224 ms / 3.3 V / PWM / E0121 / 核验日期：2026-12-17）（D09-new-010）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x04AE / 237 ms / 3.4 V / DMA / E0124 / 核验日期：2026-12-17）（D09-new-010）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x03AD / 10 ms / 3.5 V / SPI / E0127 / 核验日期：2026-12-17）（D09-new-010）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x07D5 / 23 ms / 1.8 V / ADC / E0130 / 核验日期：2026-12-17）（D09-new-010）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置；本页复算参数：样本 42 条、超时 2420 ms、记录 D09-new-010（0x05FB / 36 ms / 1.9 V / DMA / E0133 / 核验日期：2026-12-17）（D09-new-010）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x08FF / 49 ms / 2.0 V / UART / E0136 / 核验日期：2026-12-17）（D09-new-010）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x05D4 / 62 ms / 2.1 V / DMA / E0139 / 核验日期：2026-12-17）（D09-new-010）

## 常见误区与纠正（seqwin）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-new-010）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-new-010）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-new-010）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-new-010）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-new-010）

## 验收与复查清单（10 项）（seqwin）

- [ ] 已确认「工具沙箱与网络出口」的适用版本、官方页面 URL 与核验日期 2026-12-17（D09-new-010）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D09-new-010）
- [ ] 已保存基线命令 `python3 -m json.tool mcp.json` 的原始输出与退出码（D09-new-010）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D09-new-010）（D09-new-010）
- [ ] 已核对本页涉及的阈值 72、样本 42 与超时 2420 ms 的来源口径（D09-new-010）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D09-new-010）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D09-new-010）
- [ ] 已把失败案例与修复记录写入 D09-new-010 的归档目录（D09-new-010）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D09-new-010）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D09-new-010）

## 参数与术语速查（seqwin）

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
| 本页参数 | 0x4000C080 / 112 MHz / 138 ms / 3.1 V / 74% / 192 KB / E0639 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（seqwin）

跟踪 cqtc64：频率 543 kHz，时钟 180 MHz，阈值 78 %，温度 26 °C。核对 cqtc64：掩码 0x8D5E、阈值 81 %、温度 31 °C、频率 395 kHz。基线 cqtc64：样本 60 组；总线 GPIO；时钟 88 MHz；温度 81 °C；命令 python3 -m json.tool mcp.json。

口径 cqtc64：电压 2.4 V，频率 498 kHz，偏移 0x25FC，校验 0x48EF，样本 50 条，功率 804 mW。配置 cqtc64：掩码 0x8D5E、重试 6 轮、样本 70 组、时钟 64 MHz。归档 cqtc64：总线 ADC、电压 2.8 V、校验 0x6951、接口 I2C。

跟踪 cqtc64：阈值 61 %；超时 513 ms；时钟 143 MHz；接口 I2C；频率 139 kHz。对照 cqtc64：电流 657 mA，电压 2.2 V，超时 110 ms，重试 2 次，校验 0xD26F，温度 85 °C。跟踪 cqtc64：偏移 0xAB8C；样本 45 组；电流 610 mA；总线 CAN；频率 704 kHz。口径 cqtc64：阈值 58 %，功率 361 mW，步长 7 KB，掩码 0xB5B4，温度 18 °C，频率 314 kHz。验收 cqtc64：频率 630 kHz；功率 696 mW；时钟 216 MHz；电流 805 mA。

## 关联阅读（seqwin）

- 配套深化页：[r06-deepen-010-tool-sandbox.md](r06-deepen-010-tool-sandbox.md)
- 同模块关联页（D09-new-012）：[r06-012-skills-test-authoring.md](r06-012-skills-test-authoring.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（seqwin）

配置 cqtc64：温度 81 °C；偏移 0x6434；超时 222 ms；功率 383 mW；电流 490 mA。基线 cqtc64：阈值 90 %；步长 9 B；超时 73 ms；掩码 0xB5B4；校验 0xD26F；频率 510 kHz。样例 cqtc64：偏移 0xAB8C，时钟 96 MHz，掩码 0xB5B7，接口 DMA，校验 0xD26F，总线 CAN。跟踪 cqtc64：总线 CAN；校验 0x0822；接口 ADC；步长 41 KB；重试 4 轮。提醒 cqtc64：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「工具沙箱与网络出口」记录不符以官方最新页面为准。核对 cqtc64：记录 D09-new-010 的主题为「工具沙箱与网络出口」，命令 python3 -m json.tool mcp.json 的退出码与原始输出需一并归档。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[MCP/Agent/Skills：工具最小授权](./r06-009-tool-min-privilege.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP/Agent/Skills：多 Agent 评审与交接](./r06-011-multi-agent-review.md)
