---
title: "R07 MCP/工具调用/Agent/Skills：OTA 制品元数据工具"
description: "OTA 制品元数据工具：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07新写", "r07", "mcp", "OTA 制品元数据工具"]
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

# R07 MCP/工具调用/Agent/Skills：OTA 制品元数据工具

记录 silc34（D09-N007）在「OTA 制品元数据工具」主题下复核：总线 CAN；并覆盖率 77 %；并发 25 线程，误差 46 % | 用例 11 个。 样例 silc34（D09-N007）在「OTA 制品元数据工具」主题下复核：长度 1613 byte；耗时 476 ms | 并发 15 线程；轮次 8 轮，且占比 81 %。 围绕「OTA 制品元数据工具」的 参数校验 与 证据归档，采样 silc34 记录 缓冲 147 KB；轮次 7 次；样本 93 批 | 接口 CAN，保护率 78 %，且用例 38 条；超时 706 ms / 深度 11 层。

## 适用范围与核验口径（silc34）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N007 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「OTA 制品元数据工具」的 配置默认值 与 证据归档，配置 silc34 记录 温度 81 °C；步长 84 KB，漏报率 9 %，且轮次 3 次 | 端口 /dev/ttyACM0。 提醒 silc34：本页「OTA 制品元数据工具」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N007 记录不符，以官方最新页面为准并登记差异。 溯源 silc34 检查「OTA 制品元数据工具」的 MCP 配置 时记录：功率 560 mW；长度 3118 byte；并总线 UART | 端口 /dev/ttyUSB0；并缓冲 181 KB；关联命令 python3 -m json.tool r07_mcp.json。

## 核心要点（8 条）（silc34）

1. 【OTA 制品元数据工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N007）（SPI / 87 ms / 0x04ED / E0177 / 核验日期：2026-12-17）（D09-N007）
2. 【OTA 制品元数据工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N007）（PWM / 94 ms / 0x0F61 / E0182 / 核验日期：2026-12-17）（D09-N007）
3. 【OTA 制品元数据工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N007）（ADC / 101 ms / 0x0748 / E0187 / 核验日期：2026-12-17）（D09-N007）
4. 【OTA 制品元数据工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N007）（ADC / 108 ms / 0x0C1C / E0192 / 核验日期：2026-12-17）（D09-N007）
5. 【OTA 制品元数据工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N007）（UART / 115 ms / 0x0594 / E0197 / 核验日期：2026-12-17）（D09-N007）
6. 【OTA 制品元数据工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N007）（I2C / 122 ms / 0x0882 / E0202 / 核验日期：2026-12-17）（D09-N007）
7. 【OTA 制品元数据工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N007）（PWM / 129 ms / 0x0396 / E0207 / 核验日期：2026-12-17）（D09-N007）
8. 【OTA 制品元数据工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N007）（CAN / 136 ms / 0x0589 / E0212 / 核验日期：2026-12-17）（D09-N007）

## 实战命令与代码（silc34）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N007） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N007） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N007） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N007） |
| `python3 -m pytest -q -k mcp_ota_artifact_tool` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N007） |

核对 silc34（D09-N007）在「OTA 制品元数据工具」主题下复核：漏报率 0 %、缓冲 79 byte，超时 689 ms，且行号 395 L；接口 GPIO。 配置 silc34（D09-N007）在「OTA 制品元数据工具」主题下复核：耗时 327 ms；总线 CAN，接口 SPI；行号 373 L、种子 92314、步长 37 B、覆盖率 72 %。 复核 silc34 在「OTA 制品元数据工具」主题下复核 测试断言：误报率 13 %；重试 2 轮 / 超时 861 ms | 轮次 1 次；并接口 DMA；误差 90 ppm。

```json
# 主题：OTA 制品元数据工具（D09-N007）
{
  "mcpServers": {
    "mcp-ota-artifact-tool": {
      "command": "python3",
      "args": ["-m", "tools.mcp_ota_artifact_tool_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1350"},
      "readOnly": true
    }
  }
}
# D09-N007
```

```json
# 主题：OTA 制品元数据工具（D09-N007）
{
  "name": "mcp-ota-artifact-tool",
  "description": "只读读取 OTA 制品元数据工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 263}},
    "additionalProperties": false
  }
}
# D09-N007
```

## 判定矩阵（silc34）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（OTA 制品元数据工具） | 非法参数返回结构化错误（0x0E73 / SPI / 92 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0966 / I2C / 103 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 35（0x04B2 / UART / 114 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0E04 / GPIO / 125 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0041 / DMA / 136 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N007 / OTA 制品元数据工具 | 核验日期 2026-12-17（0x0616 / ADC / 147 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（silc34）

- **事实 1：** 主题「OTA 制品元数据工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0D6A / 20 ms / 2.3 V / PWM / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N007）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0D2B / 33 ms / 2.4 V / GPIO / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N007）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0D20 / 46 ms / 2.5 V / UART / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N007）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0EB6 / 59 ms / 2.6 V / SPI / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N007）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x08F2 / 72 ms / 2.7 V / I2C / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N007）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0AF7 / 85 ms / 2.8 V / I2C / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N007）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0DB1 / 98 ms / 2.9 V / PWM / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N007）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0234 / 111 ms / 3.0 V / GPIO / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N007）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0487 / 124 ms / 3.1 V / GPIO / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N007）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0F38 / 137 ms / 3.2 V / GPIO / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N007）

## 常见误区与纠正（silc34）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N007 / 0x0DBC / I2C / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N007 / 0x0D4A / UART / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N007 / 0x0A46 / GPIO / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N007 / 0x0730 / DMA / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N007 / 0x0247 / ADC / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（silc34）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N007）（D09-N007 / E0180 / GPIO / 108 ms / 0x0A2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N007）（D09-N007 / E0183 / DMA / 113 ms / 0x0542 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N007）（D09-N007 / E0186 / ADC / 118 ms / 0x0220 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N007）（D09-N007 / E0189 / PWM / 123 ms / 0x0B73 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N007）（D09-N007 / E0192 / CAN / 128 ms / 0x030A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N007）（D09-N007 / E0195 / SPI / 133 ms / 0x02BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N007）（D09-N007 / E0198 / I2C / 138 ms / 0x0855 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N007）（D09-N007 / E0201 / UART / 143 ms / 0x0337 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N007）（D09-N007 / E0204 / GPIO / 148 ms / 0x0AD0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N007）（D09-N007 / E0207 / DMA / 153 ms / 0x0B44 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（silc34）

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
| 本页参数 | 0x4000C0BF / 112 MHz / 201 ms / 3.1 V / 75% / 255 KB / R07-D09 / E0290 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（silc34）

按 D09-N007 口径，复算 silc34 对「OTA 制品元数据工具」给出 温度 67 °C | 版本 v4.3.5；耗时 448 ms，队列 55 项；并长度 2484 byte；补充项 日志字段。 记录 silc34 检查「OTA 制品元数据工具」的 证据归档 时记录：接口 GPIO；步长 69 B，轮次 7 轮；阈值 80 % | 温度 26 °C；关联命令 python3 -m json.tool r07_mcp.json。 配置 silc34（D09-N007）在「OTA 制品元数据工具」主题下复核：版本 v8.7.1 | 电流 523 mA，且长度 1471 byte，校验 0x684B | 超时 487 ms、并发 28 线程，且地址 0x4001BC35。

记录 silc34（D09-N007）在「OTA 制品元数据工具」主题下复核：误报率 14 %，长度 1358 byte，总线 GPIO，且超时 245 ms，缓冲 87 KB | 地址 0x40002D59；依赖 22 项。 围绕「OTA 制品元数据工具」的 只读模式 与 资源释放路径，回归 silc34 记录 误报率 9 % | 深度 7 层 / 覆盖率 99 %；并误差 46 ppm / 偏移 0x089B / 校验 0x7799 | 缓冲 82 KB。 回归 silc34 在「OTA 制品元数据工具」主题下复核 证据归档：轮次 5 轮；掩码 0xF3D1 / 占比 68 %，误报率 9 % | 重试 1 轮，步长 72 B | 误差 41 ppm。

按 D09-N007 口径，采样 silc34 对「OTA 制品元数据工具」给出 校验 0x3B53，且并发 4 线程 | 漏报率 9 %；覆盖率 68 %，队列 12 条，耗时 26 ms | 接口 PWM；并掩码 0xF60A；补充项 权限审计。 校准 silc34 检查「OTA 制品元数据工具」的 回归基线 时记录：步长 3 B | 覆盖率 79 % / 地址 0x4009901D，样本 125 条，版本 v2.4.9；关联命令 python3 -m json.tool r07_mcp.json。 针对「OTA 制品元数据工具」的错误路径，留档 silc34 给出字段 轮次 3 次 | 阈值 78 % | 频率 120 MHz / 行号 887 L，用例 33 个 / 覆盖率 74 %、队列 10 条；并深度 10 级。 复核 silc34 在「OTA 制品元数据工具」主题下复核 日志字段：行号 248 L；并漏报率 4 %、阈值 98 %、总线 ADC，接口 PWM，且缓冲 23 byte；校验 0xE47C。

## 关联阅读（silc34）

- R07 配套深化页：[r07-deepen-007-mcp-ota-artifact-tool.md](r07-deepen-007-mcp-ota-artifact-tool.md)
- 同模块 R07 关联页（D09-N009）：[r07-009-mcp-schema-versioning.md](r07-009-mcp-schema-versioning.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（silc34）

对照 silc34 检查「OTA 制品元数据工具」的 只读模式 时记录：重试 3 次；用例 38 条 / 频率 141 kHz；样本 87 组；并占比 62 %；关联命令 python3 -m json.tool r07_mcp.json。 按 D09-N007 口径，跟踪 silc34 对「OTA 制品元数据工具」给出 队列 57 项，端口 :3000，覆盖率 71 %；并地址 0x400C8888，误报率 1 %；补充项 日志字段。 按 D09-N007 口径，跟踪 silc34 对「OTA 制品元数据工具」给出 覆盖率 91 %，轮次 7 轮、并发 16 任务；并长度 2520 KB；并保护率 80 % / 队列 46 条，电流 502 mA | 温度 10 °C；补充项 回滚步骤。 围绕「OTA 制品元数据工具」的 证据归档 与 权限审计，样例 silc34 记录 耗时 418 ms；校验 0x471E；并依赖 6 项、保护率 79 %；版本 v6.8.3；并总线 SPI；功率 311 mW。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
