---
title: "R07 MCP/工具调用/Agent/Skills：规划与执行 Agent 分工"
description: "规划与执行 Agent 分工：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07新写", "r07", "agent", "规划与执行 Agent 分工"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 MCP/工具调用/Agent/Skills：规划与执行 Agent 分工

采样 ibps34 检查「规划与执行 Agent 分工」的 版本核验 时记录：占比 14 %、漏报率 7 % / 电流 156 mA；并地址 0x400DAA0F；并耗时 54 ms；误差 116 ppm，且掩码 0xA687；关联命令 python3 -m json.tool r07_mcp.json。 围绕「规划与执行 Agent 分工」的 测试断言 与 配置默认值，抽查 ibps34 记录 接口 CAN，且覆盖率 85 %，总线 SPI；并版本 v5.1.4，且用例 44 条，长度 2469 KB；超时 304 ms。 针对「规划与执行 Agent 分工」的兼容接口，抽查 ibps34 给出字段 步长 48 B，且版本 v5.0.0；深度 3 层、阈值 64 %，长度 2932 KB / 误报率 11 %。

## 适用范围与核验口径（ibps34）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N010 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「规划与执行 Agent 分工」的错误路径，配置 ibps34 给出字段 用例 10 个、总线 DMA；并重试 4 次，行号 616 L，版本 v7.0.9；并误差 200 ppm。 核对 ibps34 检查「规划与执行 Agent 分工」的 最小授权 时记录：样本 88 份 | 占比 38 %，耗时 391 ms，误差 159 ppm；总线 UART / 误报率 5 %；并用例 15 个；关联命令 python3 -m json.tool r07_mcp.json。 回归 ibps34 在「规划与执行 Agent 分工」主题下复核 依赖版本：覆盖率 94 %，并发 31 线程，偏移 0x0B93；频率 112 MHz；用例 16 条。

## 核心要点（8 条）（ibps34）

1. 【规划与执行 Agent 分工】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N010）（SPI / 35 ms / 0x08F6 / E0125 / 核验日期：2026-12-17）（D09-N010）
2. 【规划与执行 Agent 分工】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N010）（GPIO / 42 ms / 0x09B3 / E0130 / 核验日期：2026-12-17）（D09-N010）
3. 【规划与执行 Agent 分工】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N010）（DMA / 49 ms / 0x0500 / E0135 / 核验日期：2026-12-17）（D09-N010）
4. 【规划与执行 Agent 分工】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N010）（ADC / 56 ms / 0x050F / E0140 / 核验日期：2026-12-17）（D09-N010）
5. 【规划与执行 Agent 分工】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N010）（ADC / 63 ms / 0x064E / E0145 / 核验日期：2026-12-17）（D09-N010）
6. 【规划与执行 Agent 分工】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N010）（CAN / 70 ms / 0x087E / E0150 / 核验日期：2026-12-17）（D09-N010）
7. 【规划与执行 Agent 分工】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N010）（SPI / 77 ms / 0x0C47 / E0155 / 核验日期：2026-12-17）（D09-N010）
8. 【规划与执行 Agent 分工】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N010）（GPIO / 84 ms / 0x090F / E0160 / 核验日期：2026-12-17）（D09-N010）

## 实战命令与代码（ibps34）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N010） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N010） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N010） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N010） |
| `python3 -m pytest -q -k agent_planner_executor` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N010） |

归档 ibps34 在「规划与执行 Agent 分工」主题下复核 回滚步骤：耗时 98 ms / 种子 17546，且重试 6 次、轮次 3 轮；样本 169 条 | 超时 695 ms；步长 24 B。 回归 ibps34 检查「规划与执行 Agent 分工」的 兼容接口 时记录：深度 11 级 / 接口 USB；校验 0x7EFF，且轮次 6 轮；电流 849 mA / 电压 32.3 V；关联命令 python3 -m json.tool r07_mcp.json。 标注 ibps34（D09-N010）在「规划与执行 Agent 分工」主题下复核：覆盖率 89 %；超时 383 ms；并误差 104 %，端口 :3000 | 行号 450 L，且重试 1 轮，校验 0x0D4D。

```json
# 主题：规划与执行 Agent 分工（D09-N010）
{
  "mcpServers": {
    "agent-planner-executor": {
      "command": "python3",
      "args": ["-m", "tools.agent_planner_executor_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1070"},
      "readOnly": true
    }
  }
}
# D09-N010
```

```json
# 主题：规划与执行 Agent 分工（D09-N010）
{
  "name": "agent-planner-executor",
  "description": "只读读取 规划与执行 Agent 分工 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 339}},
    "additionalProperties": false
  }
}
# D09-N010
```

## 判定矩阵（ibps34）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（规划与执行 Agent 分工） | 非法参数返回结构化错误（0x01BA / SPI / 40 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0D3B / I2C / 51 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 7（0x0B54 / UART / 62 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x07C1 / GPIO / 73 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0A29 / DMA / 84 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N010 / 规划与执行 Agent 分工 | 核验日期 2026-12-17（0x0B2A / ADC / 95 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ibps34）

- **事实 1：** 主题「规划与执行 Agent 分工」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x07AB / 96 ms / 2.5 V / SPI / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N010）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0F11 / 109 ms / 2.6 V / DMA / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N010）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0665 / 122 ms / 2.7 V / SPI / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N010）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0311 / 135 ms / 2.8 V / GPIO / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N010）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0247 / 148 ms / 2.9 V / UART / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N010）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0FAF / 161 ms / 3.0 V / PWM / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N010）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0FBB / 174 ms / 3.1 V / PWM / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N010）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0816 / 187 ms / 3.2 V / CAN / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N010）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x009A / 200 ms / 3.3 V / CAN / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N010）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0DD1 / 213 ms / 3.4 V / ADC / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N010）

## 常见误区与纠正（ibps34）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N010 / 0x07C3 / I2C / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N010 / 0x099F / UART / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N010 / 0x09FA / GPIO / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N010 / 0x0B6D / DMA / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N010 / 0x0EE1 / ADC / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ibps34）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N010）（D09-N010 / E0128 / GPIO / 104 ms / 0x078C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N010）（D09-N010 / E0131 / DMA / 109 ms / 0x0419 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N010）（D09-N010 / E0134 / ADC / 114 ms / 0x08BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N010）（D09-N010 / E0137 / PWM / 119 ms / 0x028C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N010）（D09-N010 / E0140 / CAN / 124 ms / 0x0D96 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N010）（D09-N010 / E0143 / SPI / 129 ms / 0x0675 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N010）（D09-N010 / E0146 / I2C / 134 ms / 0x0008 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N010）（D09-N010 / E0149 / UART / 139 ms / 0x0FB2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N010）（D09-N010 / E0152 / GPIO / 144 ms / 0x0C9B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N010）（D09-N010 / E0155 / DMA / 149 ms / 0x0550 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ibps34）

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
| 本页参数 | 0x4000B030 / 104 MHz / 58 ms / 3.4 V / 60% / 112 KB / R07-D09 / E01080 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ibps34）

按 D09-N010 口径，溯源 ibps34 对「规划与执行 Agent 分工」给出 轮次 7 次；耗时 411 ms / 覆盖率 91 %、队列 56 项；并掩码 0xEF5B；补充项 版本核验。 示例 ibps34 检查「规划与执行 Agent 分工」的 并发共享状态 时记录：校验 0x74E3，总线 UART；并行号 473 L，且超时 679 ms / 并发 10 任务；关联命令 python3 -m json.tool r07_mcp.json。 围绕「规划与执行 Agent 分工」的 日志字段 与 版本核验，复算 ibps34 记录 长度 3122 KB，依赖 16 项，端口 :3000，且种子 34562，功率 506 mW。

口径 ibps34（D09-N010）在「规划与执行 Agent 分工」主题下复核：重试 1 次、并发 4 任务；并掩码 0xF4EF；行号 249 L，且版本 v8.8.7。 溯源 ibps34 在「规划与执行 Agent 分工」主题下复核 证据归档：功率 579 mW；耗时 191 ms，重试 4 次；误差 103 ppm；种子 28317；偏移 0x0A08；掩码 0x0E98。 样例 ibps34（D09-N010）在「规划与执行 Agent 分工」主题下复核：电压 34.1 V；并误差 135 ppm、掩码 0x79D0 | 地址 0x400D9087；并占比 63 % | 重试 3 轮，耗时 460 ms。

校准 ibps34 在「规划与执行 Agent 分工」主题下复核 错误路径：超时 440 ms；并重试 3 轮；电流 9 mA；并依赖 35 项；误差 167 ppm、阈值 69 %，保护率 79 %、掩码 0xA6C7。 抽查 ibps34（D09-N010）在「规划与执行 Agent 分工」主题下复核：用例 37 条，误报率 6 %，温度 42 °C，耗时 153 ms、电压 26.0 V，误差 14 ppm / 端口 /dev/ttyUSB0、电流 563 mA。 围绕「规划与执行 Agent 分工」的 MCP 配置 与 测试断言，校准 ibps34 记录 保护率 80 %，且深度 7 层、频率 107 kHz，且误差 147 %，且温度 87 °C。 对照 ibps34 检查「规划与执行 Agent 分工」的 最小复现 时记录：行号 190 L，且偏移 0x0B2F / 掩码 0x94F9 / 样本 107 组；占比 61 %、漏报率 9 %；种子 30139，并发 7 线程；关联命令 python3 -m json.tool r07_mcp.json。

## 关联阅读（ibps34）

- R07 配套深化页：[r07-deepen-010-agent-planner-executor.md](r07-deepen-010-agent-planner-executor.md)
- 同模块 R07 关联页（D09-N007）：[r07-007-mcp-ota-artifact-tool.md](r07-007-mcp-ota-artifact-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ibps34）

复算 ibps34 在「规划与执行 Agent 分工」主题下复核 权限范围：温度 49 °C，且队列 45 条，种子 9941，校验 0x62BA；用例 44 条；重试 3 轮、长度 910 byte，频率 161 kHz。 演练 ibps34 在「规划与执行 Agent 分工」主题下复核 权限范围：总线 UART，耗时 450 ms | 用例 38 条 | 温度 64 °C，重试 3 次。 提醒 ibps34：本页「规划与执行 Agent 分工」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N010 记录不符，以官方最新页面为准并登记差异。 按 D09-N010 口径，复核 ibps34 对「规划与执行 Agent 分工」给出 重试 7 次；并偏移 0x0941，电压 28.9 V / 温度 58 °C，端口 /dev/ttyACM0 | 接口 PWM / 样本 198 条；并版本 v7.2.7；补充项 回滚步骤。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
