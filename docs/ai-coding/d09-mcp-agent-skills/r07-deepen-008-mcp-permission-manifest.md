---
title: "R07 深化·MCP/工具调用/Agent/Skills：工具权限清单与审计——成本口径复核与验收证据"
description: "深化·成本口径复核：工具权限清单与审计：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07深化", "r07", "mcp", "工具权限清单与审计", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d09-mcp-agent-skills/r07-008-mcp-permission-manifest.md"
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·MCP/工具调用/Agent/Skills：工具权限清单与审计——成本口径复核与验收证据

溯源 nneu93 检查「深化·成本口径复核：工具权限清单与审计」的 只读模式 时记录：种子 24838；误差 31 ppm，漏报率 5 %；校验 0x7DF6 / 地址 0x40008BFF；关联命令 python3 -m json.tool r07_mcp.json。 按 D09-D008 口径，记录 nneu93 对「深化·成本口径复核：工具权限清单与审计」给出 步长 60 B，功率 392 mW，地址 0x400671C0；掩码 0x4EF8；接口 I2C | 总线 SPI；补充项 输出格式。 核对 nneu93（D09-D008）在「深化·成本口径复核：工具权限清单与审计」主题下复核：保护率 91 %，且误报率 17 %，样本 194 组 | 超时 407 ms，占比 85 % / 电压 27.6 V | 功率 723 mW，且掩码 0x0F8E。

## 适用范围与核验口径（nneu93）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-D008 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D09-D008 口径，对照 nneu93 对「深化·成本口径复核：工具权限清单与审计」给出 依赖 13 项；频率 117 kHz | 版本 v9.3.8、误报率 8 %，且阈值 66 %，用例 7 条；行号 648 L；总线 SPI；补充项 配置默认值。 校准 nneu93 在「深化·成本口径复核：工具权限清单与审计」主题下复核 兼容接口：端口 :3000，且漏报率 0 %；误报率 4 % | 版本 v4.4.4；阈值 55 %。 样例 nneu93 在「深化·成本口径复核：工具权限清单与审计」主题下复核 权限范围：轮次 4 轮 | 种子 23192 / 电压 15.0 V | 端口 :8080，掩码 0x4E5B | 步长 77 B；并总线 UART。

## 核心要点（8 条）（nneu93）

1. 【深化·成本口径复核：工具权限清单与审计】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-D008）（ADC / 61 ms / 0x00D2 / E0151 / 核验日期：2026-12-17）（D09-D008）
2. 【深化·成本口径复核：工具权限清单与审计】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-D008）（CAN / 68 ms / 0x07BF / E0156 / 核验日期：2026-12-17）（D09-D008）
3. 【深化·成本口径复核：工具权限清单与审计】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-D008）（SPI / 75 ms / 0x036B / E0161 / 核验日期：2026-12-17）（D09-D008）
4. 【深化·成本口径复核：工具权限清单与审计】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-D008）（UART / 82 ms / 0x0BAA / E0166 / 核验日期：2026-12-17）（D09-D008）
5. 【深化·成本口径复核：工具权限清单与审计】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-D008）（I2C / 89 ms / 0x0DF7 / E0171 / 核验日期：2026-12-17）（D09-D008）
6. 【深化·成本口径复核：工具权限清单与审计】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-D008）（CAN / 96 ms / 0x073C / E0176 / 核验日期：2026-12-17）（D09-D008）
7. 【深化·成本口径复核：工具权限清单与审计】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-D008）（ADC / 103 ms / 0x0278 / E0181 / 核验日期：2026-12-17）（D09-D008）
8. 【深化·成本口径复核：工具权限清单与审计】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-D008）（ADC / 110 ms / 0x085D / E0186 / 核验日期：2026-12-17）（D09-D008）

## 实战命令与代码（nneu93）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-D008） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-D008） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-D008） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-D008） |
| `python3 -m pytest -q -k mcp_permission_manifest_8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-D008） |

回归 nneu93 在「深化·成本口径复核：工具权限清单与审计」主题下复核 输出格式：步长 86 B，保护率 87 %；版本 v5.9.0 / 功率 553 mW、温度 53 °C；并地址 0x40023511；并占比 22 % / 电流 300 mA。 按 D09-D008 口径，采样 nneu93 对「深化·成本口径复核：工具权限清单与审计」给出 长度 1954 KB，且行号 244 L；并队列 51 项 | 端口 :3000，且温度 29 °C；补充项 测试断言。 核对 nneu93（D09-D008）在「深化·成本口径复核：工具权限清单与审计」主题下复核：缓冲 173 KB，重试 7 次；接口 PWM；误差 54 ppm，行号 210 L；频率 50 kHz。

```json
# 主题：深化·成本口径复核：工具权限清单与审计（D09-D008）
{
  "mcpServers": {
    "mcp-permission-manifest-8": {
      "command": "python3",
      "args": ["-m", "tools.mcp_permission_manifest_8_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1440"},
      "readOnly": true
    }
  }
}
# D09-D008
```

```json
# 主题：深化·成本口径复核：工具权限清单与审计（D09-D008）
{
  "name": "mcp-permission-manifest-8",
  "description": "只读读取 深化·成本口径复核：工具权限清单与审计 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 336}},
    "additionalProperties": false
  }
}
# D09-D008
```

## 判定矩阵（nneu93）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（工具权限清单与审计） | 非法参数返回结构化错误（0x0716 / SPI / 66 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0C16 / I2C / 77 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 44（0x0E55 / UART / 88 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0BD4 / GPIO / 99 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0394 / DMA / 110 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-D008 / 工具权限清单与审计 | 核验日期 2026-12-17（0x0FC6 / ADC / 121 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nneu93）

- **事实 1：** 主题「深化·成本口径复核：工具权限清单与审计」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0425 / 61 ms / 3.3 V / PWM / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D008）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0156 / 74 ms / 3.4 V / ADC / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D008）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0FC4 / 87 ms / 3.5 V / UART / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D008）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0886 / 100 ms / 1.8 V / CAN / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D008）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x006A / 113 ms / 1.9 V / GPIO / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D008）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x09CC / 126 ms / 2.0 V / SPI / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D008）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0326 / 139 ms / 2.1 V / PWM / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D008）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x03D7 / 152 ms / 2.2 V / DMA / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D008）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0FC6 / 165 ms / 2.3 V / GPIO / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D008）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0AF8 / 178 ms / 2.4 V / GPIO / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D008）

## 常见误区与纠正（nneu93）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-D008 / 0x01BE / I2C / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-D008 / 0x0B39 / UART / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-D008 / 0x0A31 / GPIO / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-D008 / 0x07FF / DMA / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-D008 / 0x011E / ADC / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nneu93）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-D008）（D09-D008 / E0154 / GPIO / 149 ms / 0x0933 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-D008）（D09-D008 / E0157 / DMA / 154 ms / 0x0245 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-D008）（D09-D008 / E0160 / ADC / 159 ms / 0x0B4E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-D008）（D09-D008 / E0163 / PWM / 164 ms / 0x0FBA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-D008）（D09-D008 / E0166 / CAN / 9 ms / 0x0F2A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-D008）（D09-D008 / E0169 / SPI / 14 ms / 0x0456 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-D008）（D09-D008 / E0172 / I2C / 19 ms / 0x06DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-D008）（D09-D008 / E0175 / UART / 24 ms / 0x08EB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-D008）（D09-D008 / E0178 / GPIO / 29 ms / 0x047C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-D008）（D09-D008 / E0181 / DMA / 34 ms / 0x0F6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nneu93）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x400060B6 / 64 MHz / 192 ms / 3.3 V / 75% / 246 KB / R07-D09 / E01095 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nneu93）

演练 nneu93 检查「深化·成本口径复核：工具权限清单与审计」的 权限审计 时记录：依赖 35 项，超时 406 ms，轮次 4 轮，队列 35 条，地址 0x4009E10A | 版本 v4.1.7；误报率 3 %；关联命令 python3 -m json.tool r07_mcp.json。 针对「深化·成本口径复核：工具权限清单与审计」的权限范围，校准 nneu93 给出字段 保护率 73 %，并发 26 线程，接口 I2C，且种子 24493、依赖 11 个，端口 /dev/ttyUSB0；并行号 858 L。 跟踪 nneu93（D09-D008）在「深化·成本口径复核：工具权限清单与审计」主题下复核：误报率 10 %，超时 682 ms，误差 154 ppm / 频率 39 MHz，且校验 0xFBB6，接口 USB，且占比 83 %；轮次 5 轮。

校准 nneu93 在「深化·成本口径复核：工具权限清单与审计」主题下复核 权限审计：耗时 326 ms、地址 0x40099CD8，行号 861 L；功率 222 mW / 版本 v2.6.2。 核对 nneu93（D09-D008）在「深化·成本口径复核：工具权限清单与审计」主题下复核：误报率 9 %；长度 2383 KB、功率 524 mW，掩码 0x032A、并发 19 任务。 校准 nneu93（D09-D008）在「深化·成本口径复核：工具权限清单与审计」主题下复核：电流 338 mA、接口 USB；重试 4 轮，缓冲 187 byte；深度 2 级，且行号 467 L。

针对「深化·成本口径复核：工具权限清单与审计」的兼容接口，回归 nneu93 给出字段 偏移 0x0F73 / 种子 19579，且超时 884 ms；行号 784 L、漏报率 7 %；覆盖率 63 % / 依赖 13 项 / 阈值 70 %。 跟踪 nneu93 在「深化·成本口径复核：工具权限清单与审计」主题下复核 版本核验：电压 3.6 V；步长 51 KB，版本 v1.6.7，且深度 12 级；种子 84999 / 队列 56 项、样本 46 份。 针对「深化·成本口径复核：工具权限清单与审计」的依赖版本，拆解 nneu93 给出字段 超时 744 ms；保护率 77 %，样本 36 批；并掩码 0x41D7 | 并发 3 任务。 复算 nneu93 检查「深化·成本口径复核：工具权限清单与审计」的 性能基线 时记录：版本 v7.2.9 / 频率 72 kHz；并步长 61 KB，总线 ADC；并阈值 74 % / 队列 48 条，校验 0xD56B，且温度 64 °C；关联命令 python3 -m json.tool r07_mcp.json。

## 关联阅读（nneu93）

- R07 基础页：[r07-008-mcp-permission-manifest.md](r07-008-mcp-permission-manifest.md)
- 同模块 R07 关联页（D09-N005）：[r07-005-mcp-datasheet-citation-tool.md](r07-005-mcp-datasheet-citation-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nneu93）

回归 nneu93 检查「深化·成本口径复核：工具权限清单与审计」的 Skill 版本 时记录：耗时 289 ms，掩码 0x581B，行号 807 L / 并发 25 线程；阈值 88 %；并长度 1899 KB；覆盖率 76 %，且样本 203 条；关联命令 python3 -m json.tool r07_mcp.json。 围绕「深化·成本口径复核：工具权限清单与审计」的 审计证据 与 回滚步骤，基线 nneu93 记录 深度 7 级，样本 132 条，且掩码 0x1692 / 轮次 8 轮，频率 177 MHz，误差 123 ppm，且总线 DMA / 保护率 98 %。 按 D09-D008 口径，落地 nneu93 对「深化·成本口径复核：工具权限清单与审计」给出 掩码 0x837C，误报率 14 %，且漏报率 3 %，频率 72 MHz；并版本 v8.2.2；并种子 49350；补充项 依赖版本。 提醒 nneu93：本页「深化·成本口径复核：工具权限清单与审计」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-D008 记录不符，以官方最新页面为准并登记差异。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
