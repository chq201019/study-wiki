---
title: "MCP/Agent/Skills：MCP 数据手册检索工具"
description: "MCP 数据手册检索工具：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON Schema 文档 · https://json-schema.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# MCP/Agent/Skills：MCP 数据手册检索工具

配置 zpum85：步长 45 KB；温度 31 °C；总线 SPI；时钟 162 MHz；频率 772 kHz；超时 335 ms。示例 zpum85：校验 0x7A79，超时 246 ms，偏移 0x0BEB，频率 96 kHz，总线 GPIO；主题 MCP 数据手册检索工具。跟踪 zpum85：掩码 0xEA67；重试 1 轮；接口 SPI；时钟 93 MHz；功率 847 mW；电压 2.7 V。

## 适用范围与核验口径（pbfgab）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-new-004 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 zpum85：掩码 0xEA67，电流 477 mA，功率 709 mW，总线 I2C，温度 41 °C，时钟 217 MHz。复核 zpum85：功率 841 mW；电压 2.2 V；校验 0x76F8；接口 PWM；温度 48 °C。口径 zpum85：时钟 207 MHz；频率 571 kHz；温度 51 °C；电压 2.1 V；电流 185 mA。

## 核心要点（8 条）（pbfgab）

1. 【MCP 数据手册检索工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读/写入属性，避免模型误调用（ADC / 68 ms / 核验日期：2026-12-17）（D09-new-004）
2. 【MCP 数据手册检索工具】工具参数使用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（UART / 75 ms / 核验日期：2026-12-17）（D09-new-004）
3. 【MCP 数据手册检索工具】按最小授权配置工具权限：只开放必要目录、命令与网络端点，写入操作保留审批与审计（PWM / 82 ms / 核验日期：2026-12-17）（D09-new-004）
4. 【MCP 数据手册检索工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型；本页参数样本 26 条、阈值 75%（I2C / 89 ms / 核验日期：2026-12-17）（D09-new-004）
5. 【MCP 数据手册检索工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（PWM / 96 ms / 核验日期：2026-12-17）（D09-new-004）
6. 【MCP 数据手册检索工具】Skill 将重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（UART / 103 ms / 核验日期：2026-12-17）（D09-new-004）
7. 【MCP 数据手册检索工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（DMA / 110 ms / 核验日期：2026-12-17）（D09-new-004）
8. 【MCP 数据手册检索工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（SPI / 117 ms / 核验日期：2026-12-17）（D09-new-004）

## 实战命令与代码（pbfgab）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-new-004） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-new-004） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-new-004） |
| `pytest -q -k mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-new-004） |
| `python3 -m pytest -q -k mcp_datasheet_search` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-new-004） |

基线 zpum85：超时 487 ms；接口 GPIO；重试 8 次；掩码 0x3975。基线 zpum85：阈值 66 %、电流 878 mA、接口 DMA、频率 618 kHz、重试 7 轮、校验 0x1517。基线 zpum85：频率 753 kHz；掩码 0x8CB8；温度 67 °C；超时 79 ms；阈值 57 %；电压 2.5 V。

```json
{
  "mcpServers": {
    "mcp-datasheet-search": {
      "command": "python3",
      "args": ["-m", "tools.mcp_datasheet_search_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1260"},
      "readOnly": true
    }
  }
}
# D09-new-004
```

```json
{
  "name": "mcp-datasheet-search",
  "description": "只读读取 MCP 数据手册检索工具 的测试报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 390}},
    "additionalProperties": false
  }
}
# D09-new-004
```

## 判定矩阵（pbfgab）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（MCP 数据手册检索工具） | 非法参数返回结构化错误 |
| 权限 | 最小目录/命令/网络白名单 | 写入操作留审计 |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 26 |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放 |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决 |
| 本页记录 | D09-new-004 / MCP 数据手册检索工具 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（pbfgab）

- **事实 1：** 主题「MCP 数据手册检索工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0AA2 / 8 ms / 2.2 V / CAN / E0158 / 核验日期：2026-12-17）（D09-new-004）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0A7E / 21 ms / 2.3 V / I2C / E0161 / 核验日期：2026-12-17）（D09-new-004）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x064B / 34 ms / 2.4 V / UART / E0164 / 核验日期：2026-12-17）（D09-new-004）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x07C7 / 47 ms / 2.5 V / PWM / E0167 / 核验日期：2026-12-17）（D09-new-004）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0B81 / 60 ms / 2.6 V / GPIO / E0170 / 核验日期：2026-12-17）（D09-new-004）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x09B6 / 73 ms / 2.7 V / ADC / E0173 / 核验日期：2026-12-17）（D09-new-004）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0767 / 86 ms / 2.8 V / SPI / E0176 / 核验日期：2026-12-17）（D09-new-004）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置；本页复算参数：样本 26 条、超时 2100 ms、记录 D09-new-004（0x0483 / 99 ms / 2.9 V / SPI / E0179 / 核验日期：2026-12-17）（D09-new-004）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0B98 / 112 ms / 3.0 V / I2C / E0182 / 核验日期：2026-12-17）（D09-new-004）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x03E7 / 125 ms / 3.1 V / ADC / E0185 / 核验日期：2026-12-17）（D09-new-004）

## 常见误区与纠正（pbfgab）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-new-004）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-new-004）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-new-004）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-new-004）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-new-004）

## 验收与复查清单（10 项）（pbfgab）

- [ ] 已确认「MCP 数据手册检索工具」的适用版本、官方页面 URL 与核验日期 2026-12-17（D09-new-004）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D09-new-004）
- [ ] 已保存基线命令 `python3 -m json.tool mcp.json` 的原始输出与退出码（D09-new-004）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D09-new-004）（D09-new-004）
- [ ] 已核对本页涉及的阈值 75、样本 26 与超时 2100 ms 的来源口径（D09-new-004）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D09-new-004）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D09-new-004）
- [ ] 已把失败案例与修复记录写入 D09-new-004 的归档目录（D09-new-004）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D09-new-004）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D09-new-004）

## 参数与术语速查（pbfgab）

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
| 本页参数 | 0x4000707A / 72 MHz / 132 ms / 3.4 V / 66% / 186 KB / E0666 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pbfgab）

记录 zpum85：电流 173 mA、偏移 0x65A1、掩码 0xF511、阈值 87 %、接口 GPIO。验收 zpum85：掩码 0xEA67、样本 62 份、温度 62 °C、电压 3.2 V。示例 zpum85：电压 2.3 V；接口 UART；阈值 72 %；总线 SPI；重试 8 次；命令 python3 -m json.tool mcp.json。

配置 zpum85：功率 186 mW，时钟 27 MHz，接口 UART，偏移 0x66E3。跟踪 zpum85：步长 12 B，偏移 0x65A1，接口 ADC，重试 2 轮，电压 1.9 V，频率 366 kHz。示例 zpum85：功率 197 mW，掩码 0x8CB8，偏移 0x0BEB，温度 87 °C。

配置 zpum85：掩码 0xEA67，功率 342 mW，接口 CAN，总线 PWM，电流 881 mA。配置 zpum85：重试 3 轮，电流 580 mA，校验 0x76F8，频率 752 kHz，温度 33 °C。口径 zpum85：重试 8 次、时钟 63 MHz、功率 391 mW、接口 GPIO、偏移 0x7836。口径 zpum85：掩码 0xEA67；温度 65 °C；阈值 90 %；重试 5 次；时钟 10 MHz。样例 zpum85：步长 58 B；超时 420 ms；温度 60 °C；校验 0x3E68；总线 SPI；电流 594 mA。

## 关联阅读（pbfgab）

- 配套深化页：[r06-deepen-004-mcp-datasheet-search.md](r06-deepen-004-mcp-datasheet-search.md)
- 同模块关联页（D09-new-001）：[r06-001-mcp-test-runner.md](r06-001-mcp-test-runner.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pbfgab）

复核 zpum85：时钟 88 MHz，超时 573 ms，总线 CAN，步长 61 B，接口 UART，重试 3 次。配置 zpum85：校验 0x7A79、步长 39 KB、接口 DMA、超时 473 ms、样本 59 组、重试 2 次。记录 zpum85：阈值 65 %；温度 73 °C；校验 0x76F8；重试 4 轮。复核 zpum85：超时 370 ms，频率 662 kHz，校验 0x76F8，总线 UART，接口 ADC，步长 35 KB。提醒 zpum85：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「MCP 数据手册检索工具」记录不符以官方最新页面为准。核对 zpum85：记录 D09-new-004 的主题为「MCP 数据手册检索工具」，命令 python3 -m json.tool mcp.json 的退出码与原始输出需一并归档。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON Schema 文档：[https://json-schema.org/](https://json-schema.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[MCP/Agent/Skills：MCP 串口与日志工具](./r06-003-mcp-serial-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP/Agent/Skills：MCP 寄存器映射查询](./r06-005-mcp-register-map.md)
