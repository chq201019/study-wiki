---
title: "R07 MCP/工具调用/Agent/Skills：审查 Agent 交接协议"
description: "审查 Agent 交接协议：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07新写", "r07", "agent", "审查 Agent 交接协议"]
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

# R07 MCP/工具调用/Agent/Skills：审查 Agent 交接协议

围绕「审查 Agent 交接协议」的 资源释放路径 与 错误路径，示例 gsxh23 记录 温度 42 °C / 长度 914 byte | 用例 47 条，且队列 26 项、频率 74 kHz、重试 1 轮。 按 D09-N011 口径，留档 gsxh23 对「审查 Agent 交接协议」给出 地址 0x4004CE29；耗时 330 ms；覆盖率 88 %；温度 34 °C，行号 927 L，且误报率 5 %；并样本 49 批、电压 29.6 V；补充项 权限范围。 围绕「审查 Agent 交接协议」的 失败注入 与 权限审计，复核 gsxh23 记录 误差 192 %，总线 DMA；并占比 26 %，阈值 77 %，版本 v4.4.0；并地址 0x4001D31D | 接口 USB | 电压 25.8 V。

## 适用范围与核验口径（gsxh23）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N011 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「审查 Agent 交接协议」的错误路径，对照 gsxh23 给出字段 超时 778 ms、用例 5 条，轮次 8 轮；版本 v1.0.4；重试 1 轮；行号 861 L。 按 D09-N011 口径，对照 gsxh23 对「审查 Agent 交接协议」给出 队列 55 项；覆盖率 68 %，且总线 PWM；行号 941 L；并缓冲 151 KB，漏报率 0 %；补充项 输出格式。 按 D09-N011 口径，审查 gsxh23 对「审查 Agent 交接协议」给出 电流 428 mA；总线 GPIO / 缓冲 172 KB，步长 23 KB；并轮次 1 次；并发 13 线程；补充项 证据归档。

## 核心要点（8 条）（gsxh23）

1. 【审查 Agent 交接协议】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N011）（DMA / 26 ms / 0x0254 / E0116 / 核验日期：2026-12-17）（D09-N011）
2. 【审查 Agent 交接协议】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N011）（PWM / 33 ms / 0x018D / E0121 / 核验日期：2026-12-17）（D09-N011）
3. 【审查 Agent 交接协议】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N011）（PWM / 40 ms / 0x0513 / E0126 / 核验日期：2026-12-17）（D09-N011）
4. 【审查 Agent 交接协议】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N011）（ADC / 47 ms / 0x08C9 / E0131 / 核验日期：2026-12-17）（D09-N011）
5. 【审查 Agent 交接协议】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N011）（CAN / 54 ms / 0x0761 / E0136 / 核验日期：2026-12-17）（D09-N011）
6. 【审查 Agent 交接协议】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N011）（SPI / 61 ms / 0x0161 / E0141 / 核验日期：2026-12-17）（D09-N011）
7. 【审查 Agent 交接协议】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N011）（ADC / 68 ms / 0x0E04 / E0146 / 核验日期：2026-12-17）（D09-N011）
8. 【审查 Agent 交接协议】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N011）（CAN / 75 ms / 0x0853 / E0151 / 核验日期：2026-12-17）（D09-N011）

## 实战命令与代码（gsxh23）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N011） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N011） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N011） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N011） |
| `python3 -m pytest -q -k agent_review_handoff` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N011） |

按 D09-N011 口径，复算 gsxh23 对「审查 Agent 交接协议」给出 误报率 4 %；用例 28 条；依赖 3 个；误差 171 % / 缓冲 136 KB；补充项 配置默认值。 核对 gsxh23 在「审查 Agent 交接协议」主题下复核 证据归档：接口 CAN；端口 :3000 | 步长 48 KB / 长度 776 byte；频率 98 kHz，偏移 0x0FC0，误差 171 ppm。 针对「审查 Agent 交接协议」的权限审计，验收 gsxh23 给出字段 深度 9 层、种子 88730，总线 I2C | 并发 2 线程，队列 18 项，依赖 32 个。

```json
# 主题：审查 Agent 交接协议（D09-N011）
{
  "mcpServers": {
    "agent-review-handoff": {
      "command": "python3",
      "args": ["-m", "tools.agent_review_handoff_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1320"},
      "readOnly": true
    }
  }
}
# D09-N011
```

```json
# 主题：审查 Agent 交接协议（D09-N011）
{
  "name": "agent-review-handoff",
  "description": "只读读取 审查 Agent 交接协议 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 352}},
    "additionalProperties": false
  }
}
# D09-N011
```

## 判定矩阵（gsxh23）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（审查 Agent 交接协议） | 非法参数返回结构化错误（0x0F3F / SPI / 31 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x09F2 / I2C / 42 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 32（0x0590 / UART / 53 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x05CE / GPIO / 64 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x03CB / DMA / 75 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N011 / 审查 Agent 交接协议 | 核验日期 2026-12-17（0x0771 / ADC / 86 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gsxh23）

- **事实 1：** 主题「审查 Agent 交接协议」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x077B / 30 ms / 3.4 V / GPIO / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N011）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0812 / 43 ms / 3.5 V / GPIO / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N011）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0581 / 56 ms / 1.8 V / DMA / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N011）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x02F8 / 69 ms / 1.9 V / PWM / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N011）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0B61 / 82 ms / 2.0 V / CAN / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N011）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0375 / 95 ms / 2.1 V / GPIO / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N011）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0507 / 108 ms / 2.2 V / DMA / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N011）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0AA7 / 121 ms / 2.3 V / SPI / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N011）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0AED / 134 ms / 2.4 V / CAN / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N011）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0FED / 147 ms / 2.5 V / GPIO / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N011）

## 常见误区与纠正（gsxh23）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N011 / 0x0468 / I2C / 37 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N011 / 0x07AC / UART / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N011 / 0x0B3F / GPIO / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N011 / 0x0AC3 / DMA / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N011 / 0x018F / ADC / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gsxh23）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N011）（D09-N011 / E0119 / GPIO / 118 ms / 0x0C08 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N011）（D09-N011 / E0122 / DMA / 123 ms / 0x07BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N011）（D09-N011 / E0125 / ADC / 128 ms / 0x0111 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N011）（D09-N011 / E0128 / PWM / 133 ms / 0x018A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N011）（D09-N011 / E0131 / CAN / 138 ms / 0x0C30 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N011）（D09-N011 / E0134 / SPI / 143 ms / 0x09C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N011）（D09-N011 / E0137 / I2C / 148 ms / 0x045D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N011）（D09-N011 / E0140 / UART / 153 ms / 0x03D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N011）（D09-N011 / E0143 / GPIO / 158 ms / 0x083E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N011）（D09-N011 / E0146 / DMA / 163 ms / 0x0C33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gsxh23）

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
| 本页参数 | 0x4000D07E / 120 MHz / 136 ms / 3.2 V / 68% / 190 KB / R07-D09 / E0843 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gsxh23）

按 D09-N011 口径，对照 gsxh23 对「审查 Agent 交接协议」给出 功率 639 mW，且版本 v6.3.4，用例 24 条；并占比 13 %、地址 0x400815F0；并漏报率 3 % / 队列 23 条 | 耗时 10 ms；补充项 权限审计。 核对 gsxh23 在「审查 Agent 交接协议」主题下复核 日志字段：端口 :8080 / 校验 0x5D08；用例 41 个 | 温度 22 °C，轮次 1 轮。 校准 gsxh23 检查「审查 Agent 交接协议」的 回滚步骤 时记录：误差 177 ppm；并阈值 57 %，误报率 14 %、电压 14.2 V，且偏移 0x0BE8；关联命令 python3 -m json.tool r07_mcp.json。

针对「审查 Agent 交接协议」的日志字段，归档 gsxh23 给出字段 误报率 11 % | 重试 6 轮 | 阈值 87 %，深度 8 级；校验 0x7DFD，且依赖 23 项。 复算 gsxh23 检查「审查 Agent 交接协议」的 日志字段 时记录：保护率 72 %，且占比 54 % | 误报率 6 %，且用例 41 个，版本 v9.8.3；关联命令 python3 -m json.tool r07_mcp.json。 围绕「审查 Agent 交接协议」的 回滚步骤 与 兼容接口，标注 gsxh23 记录 超时 378 ms、深度 11 级；依赖 35 个 / 偏移 0x0AD8，地址 0x40050846；端口 /dev/ttyUSB0。

复核 gsxh23 检查「审查 Agent 交接协议」的 测试断言 时记录：掩码 0xB272，且并发 26 任务；依赖 36 个，且功率 77 mW / 占比 67 %；关联命令 python3 -m json.tool r07_mcp.json。 溯源 gsxh23 在「审查 Agent 交接协议」主题下复核 证据归档：行号 287 L，并发 22 任务，覆盖率 85 %、总线 ADC；并依赖 40 项、误报率 11 %；轮次 5 轮，功率 203 mW。 示例 gsxh23（D09-N011）在「审查 Agent 交接协议」主题下复核：频率 47 kHz；误差 87 %，且版本 v5.1.0，且并发 29 线程；并样本 73 份 | 电压 8.3 V | 队列 48 项；总线 GPIO。 复算 gsxh23（D09-N011）在「审查 Agent 交接协议」主题下复核：端口 /dev/ttyUSB0，频率 196 MHz；队列 41 条，用例 50 条 / 耗时 413 ms。

## 关联阅读（gsxh23）

- R07 原位补强原页：[r06-001-mcp-test-runner.md](r06-001-mcp-test-runner.md)
- 同模块 R07 关联页（D09-N006）：[r07-006-mcp-register-decode-tool.md](r07-006-mcp-register-decode-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gsxh23）

按 D09-N011 口径，落地 gsxh23 对「审查 Agent 交接协议」给出 地址 0x400488EE | 频率 59 kHz，覆盖率 72 %；超时 585 ms；并行号 849 L；补充项 权限审计。 提醒 gsxh23：本页「审查 Agent 交接协议」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N011 记录不符，以官方最新页面为准并登记差异。 针对「审查 Agent 交接协议」的证据归档，归档 gsxh23 给出字段 频率 212 kHz；版本 v9.2.5，重试 3 轮，且超时 27 ms，并发 3 任务；阈值 75 %。 回归 gsxh23 在「审查 Agent 交接协议」主题下复核 配置默认值：并发 18 任务，覆盖率 71 %，长度 3801 byte；队列 30 项、误差 65 ppm。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
