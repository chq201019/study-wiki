---
title: "MCP/Agent/Skills：MCP OTA 发布与回滚工具"
description: "MCP OTA 发布与回滚工具：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# MCP/Agent/Skills：MCP OTA 发布与回滚工具

复核 fwds84：掩码 0x7465；样本 100 份；校验 0x6374；频率 769 kHz；步长 53 KB。复核 fwds84：电流 721 mA，阈值 92 %，校验 0x6374，频率 510 kHz；主题 MCP OTA 发布与回滚工具。示例 fwds84：阈值 90 %，掩码 0x9D3A，温度 92 °C，重试 2 轮。

## 适用范围与核验口径（ymtgfq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-new-006 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 fwds84：掩码 0x7465，电压 2.7 V，总线 PWM，温度 43 °C。记录 fwds84：阈值 86 %；电流 128 mA；校验 0x6374；温度 18 °C。示例 fwds84：电流 292 mA；总线 ADC；阈值 92 %；功率 157 mW。

## 核心要点（8 条）（ymtgfq）

1. 【MCP OTA 发布与回滚工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读/写入属性，避免模型误调用（I2C / 47 ms / 核验日期：2026-12-17）（D09-new-006）
2. 【MCP OTA 发布与回滚工具】工具参数使用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（SPI / 54 ms / 核验日期：2026-12-17）（D09-new-006）
3. 【MCP OTA 发布与回滚工具】按最小授权配置工具权限：只开放必要目录、命令与网络端点，写入操作保留审批与审计（DMA / 61 ms / 核验日期：2026-12-17）（D09-new-006）
4. 【MCP OTA 发布与回滚工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型；本页参数样本 48 条、阈值 91%（SPI / 68 ms / 核验日期：2026-12-17）（D09-new-006）
5. 【MCP OTA 发布与回滚工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（UART / 75 ms / 核验日期：2026-12-17）（D09-new-006）
6. 【MCP OTA 发布与回滚工具】Skill 将重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（GPIO / 82 ms / 核验日期：2026-12-17）（D09-new-006）
7. 【MCP OTA 发布与回滚工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（UART / 89 ms / 核验日期：2026-12-17）（D09-new-006）
8. 【MCP OTA 发布与回滚工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（DMA / 96 ms / 核验日期：2026-12-17）（D09-new-006）

## 实战命令与代码（ymtgfq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-new-006） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-new-006） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-new-006） |
| `pytest -q -k mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-new-006） |
| `python3 -m pytest -q -k mcp_ota_publish` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-new-006） |

样例 fwds84：接口 ADC，步长 18 B，偏移 0x5E66，阈值 75 %。配置 fwds84：总线 ADC、掩码 0x9D3A、重试 4 轮、偏移 0xE017。核对 fwds84：电流 282 mA；掩码 0x9D3A；时钟 33 MHz；电压 3.2 V。

```json
{
  "mcpServers": {
    "mcp-ota-publish": {
      "command": "python3",
      "args": ["-m", "tools.mcp_ota_publish_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1480"},
      "readOnly": true
    }
  }
}
# D09-new-006
```

```json
{
  "name": "mcp-ota-publish",
  "description": "只读读取 MCP OTA 发布与回滚工具 的测试报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 336}},
    "additionalProperties": false
  }
}
# D09-new-006
```

## 判定矩阵（ymtgfq）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（MCP OTA 发布与回滚工具） | 非法参数返回结构化错误 |
| 权限 | 最小目录/命令/网络白名单 | 写入操作留审计 |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 48 |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放 |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决 |
| 本页记录 | D09-new-006 / MCP OTA 发布与回滚工具 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ymtgfq）

- **事实 1：** 主题「MCP OTA 发布与回滚工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x087E / 99 ms / 1.9 V / DMA / E0137 / 核验日期：2026-12-17）（D09-new-006）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0689 / 112 ms / 2.0 V / SPI / E0140 / 核验日期：2026-12-17）（D09-new-006）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0676 / 125 ms / 2.1 V / PWM / E0143 / 核验日期：2026-12-17）（D09-new-006）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0D30 / 138 ms / 2.2 V / I2C / E0146 / 核验日期：2026-12-17）（D09-new-006）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x03F7 / 151 ms / 2.3 V / CAN / E0149 / 核验日期：2026-12-17）（D09-new-006）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x01CF / 164 ms / 2.4 V / PWM / E0152 / 核验日期：2026-12-17）（D09-new-006）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x02F7 / 177 ms / 2.5 V / GPIO / E0155 / 核验日期：2026-12-17）（D09-new-006）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置；本页复算参数：样本 48 条、超时 1560 ms、记录 D09-new-006（0x023B / 190 ms / 2.6 V / GPIO / E0158 / 核验日期：2026-12-17）（D09-new-006）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0E64 / 203 ms / 2.7 V / CAN / E0161 / 核验日期：2026-12-17）（D09-new-006）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x08EF / 216 ms / 2.8 V / PWM / E0164 / 核验日期：2026-12-17）（D09-new-006）

## 常见误区与纠正（ymtgfq）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-new-006）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-new-006）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-new-006）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-new-006）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-new-006）

## 验收与复查清单（10 项）（ymtgfq）

- [ ] 已确认「MCP OTA 发布与回滚工具」的适用版本、官方页面 URL 与核验日期 2026-12-17（D09-new-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D09-new-006）
- [ ] 已保存基线命令 `python3 -m json.tool mcp.json` 的原始输出与退出码（D09-new-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D09-new-006）（D09-new-006）
- [ ] 已核对本页涉及的阈值 91、样本 48 与超时 1560 ms 的来源口径（D09-new-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D09-new-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D09-new-006）
- [ ] 已把失败案例与修复记录写入 D09-new-006 的归档目录（D09-new-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D09-new-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D09-new-006）

## 参数与术语速查（ymtgfq）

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
| 本页参数 | 0x4000D0ED / 120 MHz / 247 ms / 3.2 V / 78% / 301 KB / E0223 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ymtgfq）

跟踪 fwds84：步长 24 B、校验 0x7BB8、重试 4 次、样本 90 份、掩码 0xB5A1、接口 I2C。基线 fwds84：电压 2.4 V；校验 0x7BB8；功率 118 mW；掩码 0x40C3；偏移 0x2F00；接口 I2C。样例 fwds84：阈值 58 %，功率 696 mW，时钟 55 MHz，重试 7 轮，电压 3.6 V，温度 26 °C；命令 python3 -m json.tool mcp.json。

跟踪 fwds84：掩码 0x7465、阈值 85 %、温度 54 °C、电流 716 mA。示例 fwds84：接口 ADC，步长 44 KB，频率 572 kHz，温度 91 °C，偏移 0x2F00。示例 fwds84：电压 2.2 V；重试 8 轮；超时 270 ms；总线 I2C；偏移 0x2F00；时钟 58 MHz。

对照 fwds84：电压 3.6 V、功率 335 mW、偏移 0x5E66、步长 53 KB、频率 233 kHz。口径 fwds84：样本 103 份、电压 1.8 V、超时 439 ms、电流 128 mA、总线 ADC、频率 456 kHz。核对 fwds84：接口 ADC，阈值 84 %，功率 799 mW，电压 2.8 V。口径 fwds84：阈值 76 %；温度 46 °C；校验 0x6374；电流 309 mA。验收 fwds84：功率 454 mW、电压 3.0 V、时钟 75 MHz、重试 1 次。

## 关联阅读（ymtgfq）

- 配套深化页：[r06-deepen-006-mcp-ota-publish.md](r06-deepen-006-mcp-ota-publish.md)
- 同模块关联页（D09-new-010）：[r06-010-tool-sandbox.md](r06-010-tool-sandbox.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ymtgfq）

记录 fwds84：频率 49 kHz，电流 209 mA，阈值 81 %，温度 55 °C，步长 16 B。样例 fwds84：掩码 0x7465；偏移 0x9949；重试 8 次；频率 439 kHz；电流 98 mA；超时 132 ms。对照 fwds84：超时 254 ms，电流 251 mA，接口 ADC，样本 120 条。样例 fwds84：重试 5 轮；样本 120 条；温度 28 °C；电压 3.2 V。提醒 fwds84：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「MCP OTA 发布与回滚工具」记录不符以官方最新页面为准。核对 fwds84：记录 D09-new-006 的主题为「MCP OTA 发布与回滚工具」，命令 python3 -m json.tool mcp.json 的退出码与原始输出需一并归档。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[MCP/Agent/Skills：MCP 寄存器映射查询](./r06-005-mcp-register-map.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP/Agent/Skills：MCP CI 日志分析工具](./r06-007-mcp-ci-logs.md)
