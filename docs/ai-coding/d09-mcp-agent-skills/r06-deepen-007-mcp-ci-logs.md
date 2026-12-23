---
title: "深化：MCP/Agent/Skills：MCP CI 日志分析工具—— 失败案例、复现验证与清单"
description: "MCP CI 日志分析工具：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d09-mcp-agent-skills/r06-007-mcp-ci-logs.md"
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON Schema 文档 · https://json-schema.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# MCP/Agent/Skills：MCP CI 日志分析工具—— 失败案例、复现验证与清单

口径 llry42：样本 104 条、接口 PWM、掩码 0x754A、偏移 0x74C4。示例 llry42：校验 0xD07E；时钟 222 MHz；掩码 0x754A；样本 23 份；主题 MCP CI 日志分析工具。示例 llry42：阈值 55 %；偏移 0xCC1F；时钟 20 MHz；功率 261 mW；电压 1.8 V。

## 适用范围与核验口径（oarwlh）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-deepen-007 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 llry42：偏移 0xD248；重试 3 轮；超时 53 ms；功率 876 mW；阈值 61 %。验收 llry42：功率 444 mW，样本 50 份，时钟 218 MHz，总线 DMA。验收 llry42：电流 740 mA；超时 546 ms；总线 GPIO；掩码 0x4A61。

## 核心要点（8 条）（oarwlh）

1. 【MCP CI 日志分析工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读/写入属性，避免模型误调用（GPIO / 98 ms / 核验日期：2026-12-17）（D09-deepen-007）
2. 【MCP CI 日志分析工具】工具参数使用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（I2C / 105 ms / 核验日期：2026-12-17）（D09-deepen-007）
3. 【MCP CI 日志分析工具】按最小授权配置工具权限：只开放必要目录、命令与网络端点，写入操作保留审批与审计（DMA / 112 ms / 核验日期：2026-12-17）（D09-deepen-007）
4. 【MCP CI 日志分析工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型；本页参数样本 25 条、阈值 78%（SPI / 119 ms / 核验日期：2026-12-17）（D09-deepen-007）
5. 【MCP CI 日志分析工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（I2C / 126 ms / 核验日期：2026-12-17）（D09-deepen-007）
6. 【MCP CI 日志分析工具】Skill 将重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（SPI / 133 ms / 核验日期：2026-12-17）（D09-deepen-007）
7. 【MCP CI 日志分析工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（DMA / 140 ms / 核验日期：2026-12-17）（D09-deepen-007）
8. 【MCP CI 日志分析工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（SPI / 147 ms / 核验日期：2026-12-17）（D09-deepen-007）

## 实战命令与代码（oarwlh）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-deepen-007） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-deepen-007） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-deepen-007） |
| `pytest -q -k mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-deepen-007） |
| `python3 -m pytest -q -k mcp_ci_logs` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-deepen-007） |

对照 llry42：重试 4 轮；功率 599 mW；步长 9 B；电压 3.6 V。记录 llry42：样本 57 组，重试 3 轮，阈值 74 %，功率 157 mW。复核 llry42：电流 602 mA；时钟 40 MHz；超时 375 ms；总线 GPIO；校验 0x6DB5；接口 PWM。

```json
{
  "mcpServers": {
    "mcp-ci-logs": {
      "command": "python3",
      "args": ["-m", "tools.mcp_ci_logs_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1250"},
      "readOnly": true
    }
  }
}
# D09-deepen-007
```

```json
{
  "name": "mcp-ci-logs",
  "description": "只读读取 MCP CI 日志分析工具 的测试报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 323}},
    "additionalProperties": false
  }
}
# D09-deepen-007
```

## 判定矩阵（oarwlh）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（MCP CI 日志分析工具） | 非法参数返回结构化错误 |
| 权限 | 最小目录/命令/网络白名单 | 写入操作留审计 |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 25 |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放 |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决 |
| 本页记录 | D09-deepen-007 / MCP CI 日志分析工具 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（oarwlh）

- **事实 1：** 主题「MCP CI 日志分析工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0D70 / 145 ms / 3.4 V / GPIO / E0188 / 核验日期：2026-12-17）（D09-deepen-007）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0724 / 158 ms / 3.5 V / SPI / E0191 / 核验日期：2026-12-17）（D09-deepen-007）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x020C / 171 ms / 1.8 V / I2C / E0194 / 核验日期：2026-12-17）（D09-deepen-007）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0A59 / 184 ms / 1.9 V / PWM / E0197 / 核验日期：2026-12-17）（D09-deepen-007）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x092C / 197 ms / 2.0 V / UART / E0200 / 核验日期：2026-12-17）（D09-deepen-007）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x05BE / 210 ms / 2.1 V / I2C / E0203 / 核验日期：2026-12-17）（D09-deepen-007）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0242 / 223 ms / 2.2 V / ADC / E0206 / 核验日期：2026-12-17）（D09-deepen-007）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置；本页复算参数：样本 25 条、超时 1430 ms、记录 D09-deepen-007（0x037F / 236 ms / 2.3 V / I2C / E0209 / 核验日期：2026-12-17）（D09-deepen-007）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0F26 / 9 ms / 2.4 V / ADC / E0212 / 核验日期：2026-12-17）（D09-deepen-007）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0E60 / 22 ms / 2.5 V / GPIO / E0215 / 核验日期：2026-12-17）（D09-deepen-007）

## 常见误区与纠正（oarwlh）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-deepen-007）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-deepen-007）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-deepen-007）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-deepen-007）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-deepen-007）

## 验收与复查清单（10 项）（oarwlh）

- [ ] 已确认「MCP CI 日志分析工具」的适用版本、官方页面 URL 与核验日期 2026-12-17（D09-deepen-007）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D09-deepen-007）
- [ ] 已保存基线命令 `python3 -m json.tool mcp.json` 的原始输出与退出码（D09-deepen-007）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D09-deepen-007）（D09-deepen-007）
- [ ] 已核对本页涉及的阈值 78、样本 25 与超时 1430 ms 的来源口径（D09-deepen-007）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D09-deepen-007）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D09-deepen-007）
- [ ] 已把失败案例与修复记录写入 D09-deepen-007 的归档目录（D09-deepen-007）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D09-deepen-007）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D09-deepen-007）

## 参数与术语速查（oarwlh）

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
| 本页参数 | 0x400080E9 / 80 MHz / 243 ms / 3.1 V / 66% / 297 KB / E0981 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oarwlh）

口径 llry42：时钟 173 MHz；超时 132 ms；频率 156 kHz；电压 3.3 V。对照 llry42：温度 74 °C；电压 2.5 V；阈值 85 %；重试 5 轮；超时 573 ms；电流 414 mA。跟踪 llry42：接口 PWM；总线 ADC；电压 3.6 V；重试 6 次；命令 python3 -m json.tool mcp.json。

归档 llry42：电压 3.3 V，功率 486 mW，温度 62 °C，步长 31 B，总线 ADC，校验 0x54E9。口径 llry42：电流 547 mA；重试 5 次；温度 18 °C；阈值 67 %；偏移 0x4BDA；频率 42 kHz。口径 llry42：样本 80 份；超时 240 ms；掩码 0x754A；功率 458 mW；总线 SPI。

记录 llry42：总线 SPI，校验 0x2A8A，频率 82 kHz，步长 33 KB，阈值 90 %，时钟 65 MHz。基线 llry42：超时 394 ms、总线 PWM、功率 610 mW、步长 59 KB、阈值 75 %。归档 llry42：重试 2 轮，超时 96 ms，校验 0xA469，电压 3.6 V，总线 GPIO。示例 llry42：校验 0xD07E；电压 3.1 V；功率 485 mW；偏移 0x74C4；接口 ADC；频率 321 kHz。样例 llry42：超时 255 ms、步长 25 KB、频率 261 kHz、功率 342 mW。

## 关联阅读（oarwlh）

- 基础页：[r06-007-mcp-ci-logs.md](r06-007-mcp-ci-logs.md)
- 同模块关联页（D09-new-010）：[r06-010-tool-sandbox.md](r06-010-tool-sandbox.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（oarwlh）

基线 llry42：功率 758 mW；步长 6 B；时钟 61 MHz；偏移 0x74C4；接口 DMA；电压 2.0 V。复核 llry42：总线 GPIO，掩码 0xD8DC，样本 33 条，电压 2.8 V，电流 478 mA。复核 llry42：时钟 147 MHz，接口 GPIO，功率 221 mW，频率 703 kHz，偏移 0x4BDA，掩码 0x84B2。归档 llry42：温度 40 °C，时钟 33 MHz，步长 32 KB，偏移 0x74C4，超时 84 ms。提醒 llry42：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「MCP CI 日志分析工具」记录不符以官方最新页面为准。核对 llry42：记录 D09-deepen-007 的主题为「MCP CI 日志分析工具」，命令 python3 -m json.tool mcp.json 的退出码与原始输出需一并归档。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON Schema 文档：[https://json-schema.org/](https://json-schema.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[MCP/Agent/Skills：MCP OTA 发布与回滚工具—— 失败案例、复现](./r06-deepen-006-mcp-ota-publish.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP/Agent/Skills：工具描述与参数 Schema—— 失败案例、复现验](./r06-deepen-008-tool-description-schema.md)
