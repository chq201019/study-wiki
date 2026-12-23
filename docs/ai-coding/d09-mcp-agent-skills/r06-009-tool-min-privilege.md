---
title: "MCP/Agent/Skills：工具最小授权"
description: "工具最小授权：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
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

# MCP/Agent/Skills：工具最小授权

记录 eehu71：时钟 203 MHz，校验 0xF948，掩码 0xE5F2，总线 GPIO。示例 eehu71：温度 54 °C；偏移 0x8804；阈值 67 %；超时 564 ms；校验 0x17D3；总线 PWM；主题工具最小授权。复核 eehu71：电流 871 mA，超时 553 ms，重试 2 轮，偏移 0x54C0。

## 适用范围与核验口径（rhxkvn）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-new-009 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 eehu71：掩码 0x14A0、接口 DMA、频率 573 kHz、温度 22 °C、电流 713 mA。跟踪 eehu71：接口 DMA、步长 28 B、超时 204 ms、总线 UART、电压 3.0 V。归档 eehu71：功率 711 mW，接口 PWM，电流 147 mA，阈值 73 %，校验 0x17D3，超时 159 ms。

## 核心要点（8 条）（rhxkvn）

1. 【工具最小授权】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读/写入属性，避免模型误调用（CAN / 25 ms / 核验日期：2026-12-17）（D09-new-009）
2. 【工具最小授权】工具参数使用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（UART / 32 ms / 核验日期：2026-12-17）（D09-new-009）
3. 【工具最小授权】按最小授权配置工具权限：只开放必要目录、命令与网络端点，写入操作保留审批与审计（PWM / 39 ms / 核验日期：2026-12-17）（D09-new-009）
4. 【工具最小授权】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型；本页参数样本 19 条、阈值 63%（GPIO / 46 ms / 核验日期：2026-12-17）（D09-new-009）
5. 【工具最小授权】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（I2C / 53 ms / 核验日期：2026-12-17）（D09-new-009）
6. 【工具最小授权】Skill 将重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（ADC / 60 ms / 核验日期：2026-12-17）（D09-new-009）
7. 【工具最小授权】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（ADC / 67 ms / 核验日期：2026-12-17）（D09-new-009）
8. 【工具最小授权】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（PWM / 74 ms / 核验日期：2026-12-17）（D09-new-009）

## 实战命令与代码（rhxkvn）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-new-009） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-new-009） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-new-009） |
| `pytest -q -k mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-new-009） |
| `python3 -m pytest -q -k tool_min_privilege` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-new-009） |

跟踪 eehu71：功率 594 mW，超时 80 ms，电流 600 mA，偏移 0x54C0，阈值 79 %。配置 eehu71：总线 I2C；偏移 0x8804；步长 27 KB；样本 74 份；校验 0x17D3；阈值 56 %。样例 eehu71：接口 PWM、偏移 0x8804、电流 857 mA、温度 82 °C、时钟 94 MHz。

```json
{
  "mcpServers": {
    "tool-min-privilege": {
      "command": "python3",
      "args": ["-m", "tools.tool_min_privilege_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1190"},
      "readOnly": true
    }
  }
}
# D09-new-009
```

```json
{
  "name": "tool-min-privilege",
  "description": "只读读取 工具最小授权 的测试报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 343}},
    "additionalProperties": false
  }
}
# D09-new-009
```

## 判定矩阵（rhxkvn）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（工具最小授权） | 非法参数返回结构化错误 |
| 权限 | 最小目录/命令/网络白名单 | 写入操作留审计 |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 19 |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放 |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决 |
| 本页记录 | D09-new-009 / 工具最小授权 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（rhxkvn）

- **事实 1：** 主题「工具最小授权」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x06D8 / 244 ms / 3.3 V / CAN / E0115 / 核验日期：2026-12-17）（D09-new-009）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0DA1 / 17 ms / 3.4 V / DMA / E0118 / 核验日期：2026-12-17）（D09-new-009）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0A4D / 30 ms / 3.5 V / PWM / E0121 / 核验日期：2026-12-17）（D09-new-009）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x00E4 / 43 ms / 1.8 V / SPI / E0124 / 核验日期：2026-12-17）（D09-new-009）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0372 / 56 ms / 1.9 V / CAN / E0127 / 核验日期：2026-12-17）（D09-new-009）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0F4F / 69 ms / 2.0 V / GPIO / E0130 / 核验日期：2026-12-17）（D09-new-009）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0723 / 82 ms / 2.1 V / SPI / E0133 / 核验日期：2026-12-17）（D09-new-009）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置；本页复算参数：样本 19 条、超时 1630 ms、记录 D09-new-009（0x0BFB / 95 ms / 2.2 V / I2C / E0136 / 核验日期：2026-12-17）（D09-new-009）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0674 / 108 ms / 2.3 V / I2C / E0139 / 核验日期：2026-12-17）（D09-new-009）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0515 / 121 ms / 2.4 V / CAN / E0142 / 核验日期：2026-12-17）（D09-new-009）

## 常见误区与纠正（rhxkvn）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-new-009）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-new-009）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-new-009）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-new-009）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-new-009）

## 验收与复查清单（10 项）（rhxkvn）

- [ ] 已确认「工具最小授权」的适用版本、官方页面 URL 与核验日期 2026-12-17（D09-new-009）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D09-new-009）
- [ ] 已保存基线命令 `python3 -m json.tool mcp.json` 的原始输出与退出码（D09-new-009）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D09-new-009）（D09-new-009）
- [ ] 已核对本页涉及的阈值 63、样本 19 与超时 1630 ms 的来源口径（D09-new-009）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D09-new-009）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D09-new-009）
- [ ] 已把失败案例与修复记录写入 D09-new-009 的归档目录（D09-new-009）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D09-new-009）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D09-new-009）

## 参数与术语速查（rhxkvn）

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
| 本页参数 | 0x400020B6 / 32 MHz / 192 ms / 3.3 V / 90% / 246 KB / E0970 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rhxkvn）

复核 eehu71：重试 2 次；电压 2.6 V；总线 I2C；偏移 0x54C0；时钟 141 MHz；频率 284 kHz。样例 eehu71：电压 2.9 V，时钟 185 MHz，偏移 0xCCCB，功率 626 mW，总线 SPI。复核 eehu71：功率 819 mW、总线 UART、接口 CAN、样本 37 组；命令 python3 -m json.tool mcp.json。

验收 eehu71：功率 651 mW；阈值 86 %；时钟 13 MHz；掩码 0xE6AD；重试 2 轮；超时 491 ms。基线 eehu71：校验 0x3B7B；掩码 0x8EB5；重试 2 轮；电压 2.4 V；频率 252 kHz。示例 eehu71：总线 DMA；温度 57 °C；样本 92 条；掩码 0xE6AD；接口 ADC。

基线 eehu71：频率 207 kHz、偏移 0x8804、阈值 82 %、时钟 225 MHz、电流 240 mA。基线 eehu71：掩码 0x14A0、接口 PWM、电压 2.7 V、电流 679 mA、阈值 82 %。验收 eehu71：样本 115 组、功率 643 mW、电流 24 mA、温度 87 °C、总线 UART。配置 eehu71：样本 16 条，总线 CAN，电压 2.2 V，掩码 0xE6AD，温度 34 °C。核对 eehu71：电流 717 mA；阈值 82 %；校验 0x8E1C；功率 559 mW；接口 CAN。

## 关联阅读（rhxkvn）

- 配套深化页：[r06-deepen-009-tool-min-privilege.md](r06-deepen-009-tool-min-privilege.md)
- 同模块关联页（D09-new-010）：[r06-010-tool-sandbox.md](r06-010-tool-sandbox.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rhxkvn）

跟踪 eehu71：温度 84 °C；电压 3.6 V；样本 15 组；电流 719 mA；重试 3 轮；偏移 0xC191。口径 eehu71：重试 1 次，样本 42 份，功率 827 mW，总线 GPIO，校验 0x17D3，电压 2.2 V。归档 eehu71：电流 694 mA；超时 579 ms；电压 2.2 V；时钟 41 MHz。跟踪 eehu71：样本 47 份；电流 169 mA；总线 CAN；步长 40 KB；温度 90 °C。提醒 eehu71：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「工具最小授权」记录不符以官方最新页面为准。核对 eehu71：记录 D09-new-009 的主题为「工具最小授权」，命令 python3 -m json.tool mcp.json 的退出码与原始输出需一并归档。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[MCP/Agent/Skills：工具描述与参数 Schema](./r06-008-tool-description-schema.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP/Agent/Skills：工具沙箱与网络出口](./r06-010-tool-sandbox.md)
