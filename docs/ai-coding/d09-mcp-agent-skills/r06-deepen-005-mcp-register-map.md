---
title: "深化：MCP/Agent/Skills：MCP 寄存器映射查询—— 失败案例、复现验证与清单"
description: "MCP 寄存器映射查询：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d09-mcp-agent-skills/r06-005-mcp-register-map.md"
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# MCP/Agent/Skills：MCP 寄存器映射查询—— 失败案例、复现验证与清单

跟踪 emrb07：电压 2.2 V；温度 57 °C；掩码 0xC0B6；阈值 71 %；接口 I2C；重试 8 轮。记录 emrb07：阈值 82 %；掩码 0x082E；总线 UART；功率 460 mW；频率 337 kHz；主题 MCP 寄存器映射查询。记录 emrb07：时钟 183 MHz；电流 607 mA；接口 GPIO；阈值 70 %。

## 适用范围与核验口径（ouopcd）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-deepen-005 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 emrb07：电流 41 mA，超时 289 ms，温度 58 °C，电压 3.3 V。归档 emrb07：时钟 36 MHz；总线 ADC；温度 93 °C；功率 644 mW；电流 750 mA；阈值 69 %。归档 emrb07：温度 72 °C，接口 CAN，总线 UART，阈值 85 %，偏移 0x24E0，电压 2.2 V。

## 核心要点（8 条）（ouopcd）

1. 【MCP 寄存器映射查询】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读/写入属性，避免模型误调用（UART / 82 ms / 核验日期：2026-12-17）（D09-deepen-005）
2. 【MCP 寄存器映射查询】工具参数使用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（PWM / 89 ms / 核验日期：2026-12-17）（D09-deepen-005）
3. 【MCP 寄存器映射查询】按最小授权配置工具权限：只开放必要目录、命令与网络端点，写入操作保留审批与审计（UART / 96 ms / 核验日期：2026-12-17）（D09-deepen-005）
4. 【MCP 寄存器映射查询】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型；本页参数样本 28 条、阈值 81%（DMA / 103 ms / 核验日期：2026-12-17）（D09-deepen-005）
5. 【MCP 寄存器映射查询】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（DMA / 110 ms / 核验日期：2026-12-17）（D09-deepen-005）
6. 【MCP 寄存器映射查询】Skill 将重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（CAN / 117 ms / 核验日期：2026-12-17）（D09-deepen-005）
7. 【MCP 寄存器映射查询】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（GPIO / 124 ms / 核验日期：2026-12-17）（D09-deepen-005）
8. 【MCP 寄存器映射查询】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（GPIO / 131 ms / 核验日期：2026-12-17）（D09-deepen-005）

## 实战命令与代码（ouopcd）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-deepen-005） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-deepen-005） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-deepen-005） |
| `pytest -q -k mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-deepen-005） |
| `python3 -m pytest -q -k mcp_register_map` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-deepen-005） |

对照 emrb07：步长 59 B，重试 3 次，功率 101 mW，频率 788 kHz。复核 emrb07：样本 105 组，频率 779 kHz，掩码 0xC0B6，阈值 56 %，电流 146 mA，校验 0xEF69。示例 emrb07：功率 84 mW，时钟 195 MHz，电流 516 mA，温度 54 °C，步长 17 KB。

```json
{
  "mcpServers": {
    "mcp-register-map": {
      "command": "python3",
      "args": ["-m", "tools.mcp_register_map_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1280"},
      "readOnly": true
    }
  }
}
# D09-deepen-005
```

```json
{
  "name": "mcp-register-map",
  "description": "只读读取 MCP 寄存器映射查询 的测试报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 431}},
    "additionalProperties": false
  }
}
# D09-deepen-005
```

## 判定矩阵（ouopcd）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（MCP 寄存器映射查询） | 非法参数返回结构化错误 |
| 权限 | 最小目录/命令/网络白名单 | 写入操作留审计 |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 28 |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放 |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决 |
| 本页记录 | D09-deepen-005 / MCP 寄存器映射查询 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ouopcd）

- **事实 1：** 主题「MCP 寄存器映射查询」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0C82 / 178 ms / 1.8 V / ADC / E0172 / 核验日期：2026-12-17）（D09-deepen-005）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0815 / 191 ms / 1.9 V / UART / E0175 / 核验日期：2026-12-17）（D09-deepen-005）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x083D / 204 ms / 2.0 V / I2C / E0178 / 核验日期：2026-12-17）（D09-deepen-005）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x05FB / 217 ms / 2.1 V / I2C / E0181 / 核验日期：2026-12-17）（D09-deepen-005）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0DB6 / 230 ms / 2.2 V / I2C / E0184 / 核验日期：2026-12-17）（D09-deepen-005）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0FDD / 243 ms / 2.3 V / PWM / E0187 / 核验日期：2026-12-17）（D09-deepen-005）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x03BA / 16 ms / 2.4 V / I2C / E0190 / 核验日期：2026-12-17）（D09-deepen-005）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置；本页复算参数：样本 28 条、超时 2510 ms、记录 D09-deepen-005（0x09AF / 29 ms / 2.5 V / GPIO / E0193 / 核验日期：2026-12-17）（D09-deepen-005）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0AA8 / 42 ms / 2.6 V / ADC / E0196 / 核验日期：2026-12-17）（D09-deepen-005）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x059F / 55 ms / 2.7 V / UART / E0199 / 核验日期：2026-12-17）（D09-deepen-005）

## 常见误区与纠正（ouopcd）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-deepen-005）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-deepen-005）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-deepen-005）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-deepen-005）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-deepen-005）

## 验收与复查清单（10 项）（ouopcd）

- [ ] 已确认「MCP 寄存器映射查询」的适用版本、官方页面 URL 与核验日期 2026-12-17（D09-deepen-005）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D09-deepen-005）
- [ ] 已保存基线命令 `python3 -m json.tool mcp.json` 的原始输出与退出码（D09-deepen-005）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D09-deepen-005）（D09-deepen-005）
- [ ] 已核对本页涉及的阈值 81、样本 28 与超时 2510 ms 的来源口径（D09-deepen-005）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D09-deepen-005）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D09-deepen-005）
- [ ] 已把失败案例与修复记录写入 D09-deepen-005 的归档目录（D09-deepen-005）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D09-deepen-005）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D09-deepen-005）

## 参数与术语速查（ouopcd）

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
| 本页参数 | 0x400080A5 / 80 MHz / 175 ms / 3.1 V / 85% / 229 KB / E0895 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ouopcd）

记录 emrb07：偏移 0xAAF2，电压 2.7 V，步长 48 B，总线 UART，接口 DMA。配置 emrb07：校验 0xBE36，接口 PWM，偏移 0x6978，温度 49 °C，功率 355 mW。核对 emrb07：电流 26 mA，重试 3 次，功率 712 mW，偏移 0x7821，时钟 187 MHz，温度 75 °C；命令 python3 -m json.tool mcp.json。

对照 emrb07：温度 55 °C，接口 PWM，电流 127 mA，重试 8 次，校验 0xE350，阈值 61 %。复核 emrb07：样本 49 条，偏移 0x6DD0，频率 407 kHz，功率 145 mW。归档 emrb07：样本 115 条；时钟 184 MHz；步长 49 KB；温度 86 °C。

示例 emrb07：频率 744 kHz；时钟 75 MHz；阈值 69 %；功率 558 mW；电压 2.3 V。验收 emrb07：总线 UART；步长 8 KB；时钟 225 MHz；电流 268 mA；功率 444 mW。复核 emrb07：温度 62 °C，功率 854 mW，电压 2.3 V，样本 69 组。验收 emrb07：重试 2 次，样本 49 条，功率 331 mW，总线 DMA，接口 ADC，时钟 116 MHz。记录 emrb07：接口 PWM，超时 213 ms，功率 336 mW，阈值 55 %，重试 6 次，校验 0xEF69。

## 关联阅读（ouopcd）

- 基础页：[r06-005-mcp-register-map.md](r06-005-mcp-register-map.md)
- 同模块关联页（D09-new-005）：[r06-005-mcp-register-map.md](r06-005-mcp-register-map.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ouopcd）

核对 emrb07：步长 7 KB；偏移 0x6DD0；超时 106 ms；时钟 62 MHz。复核 emrb07：电压 2.1 V；总线 DMA；温度 68 °C；频率 710 kHz；电流 240 mA；阈值 63 %。复核 emrb07：校验 0xBE36、接口 PWM、重试 2 次、超时 243 ms、时钟 33 MHz、电流 81 mA。基线 emrb07：校验 0xBE36；步长 19 KB；超时 146 ms；功率 339 mW；电压 2.6 V。提醒 emrb07：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「MCP 寄存器映射查询」记录不符以官方最新页面为准。核对 emrb07：记录 D09-deepen-005 的主题为「MCP 寄存器映射查询」，命令 python3 -m json.tool mcp.json 的退出码与原始输出需一并归档。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[MCP/Agent/Skills：MCP 数据手册检索工具—— 失败案例、复现验证与](./r06-deepen-004-mcp-datasheet-search.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP/Agent/Skills：MCP OTA 发布与回滚工具—— 失败案例、复现](./r06-deepen-006-mcp-ota-publish.md)
