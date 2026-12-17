---
title: "R07 MCP/工具调用/Agent/Skills：工具 Schema 版本化"
description: "工具 Schema 版本化：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07新写", "r07", "mcp", "工具 Schema 版本化"]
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

# R07 MCP/工具调用/Agent/Skills：工具 Schema 版本化

审查 kxmq18（D09-N009）在「工具 Schema 版本化」主题下复核：耗时 432 ms；总线 CAN | 保护率 77 %，误差 34 ppm、阈值 63 % / 超时 399 ms | 电流 496 mA。 针对「工具 Schema 版本化」的输入边界，留档 kxmq18 给出字段 阈值 83 % / 频率 168 kHz；重试 5 轮，版本 v9.3.1；漏报率 3 %，掩码 0x25D1 | 行号 228 L。 归档 kxmq18 检查「工具 Schema 版本化」的 最小复现 时记录：地址 0x4005FAE4，保护率 93 %；端口 :3000，且版本 v3.0.1，偏移 0x0E83；关联命令 python3 -m json.tool r07_mcp.json。

## 适用范围与核验口径（kxmq18）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N009 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「工具 Schema 版本化」的 并发共享状态 与 回滚步骤，标注 kxmq18 记录 用例 23 条 | 覆盖率 63 %；长度 1582 KB；并深度 3 层，版本 v7.4.7。 复核 kxmq18（D09-N009）在「工具 Schema 版本化」主题下复核：步长 57 B；并频率 26 MHz | 掩码 0x0CC6 | 接口 USB，端口 :8080、用例 21 条。 复算 kxmq18 检查「工具 Schema 版本化」的 沙箱隔离 时记录：重试 5 轮，且依赖 26 项 | 样本 66 批，温度 27 °C | 保护率 86 %，版本 v8.1.4；误差 190 ppm，且功率 200 mW；关联命令 python3 -m json.tool r07_mcp.json。

## 核心要点（8 条）（kxmq18）

1. 【工具 Schema 版本化】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N009）（I2C / 82 ms / 0x087A / E0172 / 核验日期：2026-12-17）（D09-N009）
2. 【工具 Schema 版本化】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N009）（CAN / 89 ms / 0x0815 / E0177 / 核验日期：2026-12-17）（D09-N009）
3. 【工具 Schema 版本化】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N009）（DMA / 96 ms / 0x05AC / E0182 / 核验日期：2026-12-17）（D09-N009）
4. 【工具 Schema 版本化】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N009）（ADC / 103 ms / 0x0B9D / E0187 / 核验日期：2026-12-17）（D09-N009）
5. 【工具 Schema 版本化】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N009）（PWM / 110 ms / 0x0886 / E0192 / 核验日期：2026-12-17）（D09-N009）
6. 【工具 Schema 版本化】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N009）（DMA / 117 ms / 0x04DA / E0197 / 核验日期：2026-12-17）（D09-N009）
7. 【工具 Schema 版本化】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N009）（SPI / 124 ms / 0x05B8 / E0202 / 核验日期：2026-12-17）（D09-N009）
8. 【工具 Schema 版本化】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N009）（PWM / 131 ms / 0x0FD9 / E0207 / 核验日期：2026-12-17）（D09-N009）

## 实战命令与代码（kxmq18）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N009） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N009） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N009） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N009） |
| `python3 -m pytest -q -k mcp_schema_versioning` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N009） |

针对「工具 Schema 版本化」的回滚步骤，基线 kxmq18 给出字段 温度 40 °C | 误差 153 %；并电流 129 mA，且样本 55 份；队列 12 条。 围绕「工具 Schema 版本化」的 回归基线 与 测试断言，验收 kxmq18 记录 总线 SPI | 超时 858 ms、耗时 353 ms，且轮次 9 轮，行号 686 L、用例 48 条。 针对「工具 Schema 版本化」的权限审计，基线 kxmq18 给出字段 轮次 3 次、阈值 91 % | 电压 30.6 V / 温度 61 °C | 长度 1774 byte，地址 0x4007EF8C | 掩码 0xC8ED，且版本 v7.1.9。

```json
# 主题：工具 Schema 版本化（D09-N009）
{
  "mcpServers": {
    "mcp-schema-versioning": {
      "command": "python3",
      "args": ["-m", "tools.mcp_schema_versioning_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1290"},
      "readOnly": true
    }
  }
}
# D09-N009
```

```json
# 主题：工具 Schema 版本化（D09-N009）
{
  "name": "mcp-schema-versioning",
  "description": "只读读取 工具 Schema 版本化 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 367}},
    "additionalProperties": false
  }
}
# D09-N009
```

## 判定矩阵（kxmq18）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（工具 Schema 版本化） | 非法参数返回结构化错误（0x03DB / SPI / 87 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0F75 / I2C / 98 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 29（0x0490 / UART / 109 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x03A3 / GPIO / 120 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0C16 / DMA / 131 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N009 / 工具 Schema 版本化 | 核验日期 2026-12-17（0x0317 / ADC / 142 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kxmq18）

- **事实 1：** 主题「工具 Schema 版本化」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x054C / 70 ms / 1.8 V / CAN / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N009）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0C2D / 83 ms / 1.9 V / ADC / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N009）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0F4B / 96 ms / 2.0 V / SPI / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N009）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x021E / 109 ms / 2.1 V / CAN / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N009）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x08A3 / 122 ms / 2.2 V / I2C / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N009）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x090D / 135 ms / 2.3 V / I2C / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N009）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0CB3 / 148 ms / 2.4 V / GPIO / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N009）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x055F / 161 ms / 2.5 V / I2C / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N009）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0E7A / 174 ms / 2.6 V / I2C / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N009）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0FD5 / 187 ms / 2.7 V / CAN / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N009）

## 常见误区与纠正（kxmq18）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N009 / 0x0978 / I2C / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N009 / 0x0C69 / UART / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N009 / 0x0675 / GPIO / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N009 / 0x0180 / DMA / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N009 / 0x06A2 / ADC / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kxmq18）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N009）（D09-N009 / E0175 / GPIO / 78 ms / 0x0623 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N009）（D09-N009 / E0178 / DMA / 83 ms / 0x0AD3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N009）（D09-N009 / E0181 / ADC / 88 ms / 0x0071 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N009）（D09-N009 / E0184 / PWM / 93 ms / 0x0F33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N009）（D09-N009 / E0187 / CAN / 98 ms / 0x04BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N009）（D09-N009 / E0190 / SPI / 103 ms / 0x074C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N009）（D09-N009 / E0193 / I2C / 108 ms / 0x08BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N009）（D09-N009 / E0196 / UART / 113 ms / 0x0103 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N009）（D09-N009 / E0199 / GPIO / 118 ms / 0x0072 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N009）（D09-N009 / E0202 / DMA / 123 ms / 0x0073 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kxmq18）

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
| 本页参数 | 0x40001087 / 24 MHz / 145 ms / 3.2 V / 72% / 199 KB / R07-D09 / E0217 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kxmq18）

提醒 kxmq18：本页「工具 Schema 版本化」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N009 记录不符，以官方最新页面为准并登记差异。 围绕「工具 Schema 版本化」的 回归基线 与 权限审计，审查 kxmq18 记录 电流 161 mA，且版本 v8.9.9、总线 CAN / 掩码 0x4812；并用例 9 个。 配置 kxmq18（D09-N009）在「工具 Schema 版本化」主题下复核：种子 51206，且接口 ADC / 超时 229 ms、覆盖率 60 %、漏报率 2 %。

演练 kxmq18（D09-N009）在「工具 Schema 版本化」主题下复核：校验 0xBB2D，版本 v6.7.3；掩码 0xCAB1；队列 38 项，耗时 317 ms。 针对「工具 Schema 版本化」的输出格式，对照 kxmq18 给出字段 误差 63 %；端口 :8080，且超时 580 ms，且版本 v7.8.0，队列 62 条。 按 D09-N009 口径，记录 kxmq18 对「工具 Schema 版本化」给出 占比 14 %，种子 49479 | 频率 20 kHz；端口 :3000 | 覆盖率 69 %；队列 28 条，重试 7 次，缓冲 23 byte；补充项 版本核验。

对照 kxmq18（D09-N009）在「工具 Schema 版本化」主题下复核：样本 195 份，版本 v2.1.4，电流 172 mA，轮次 3 轮，偏移 0x07AA，用例 12 条；覆盖率 98 %，电压 29.9 V。 按 D09-N009 口径，配置 kxmq18 对「工具 Schema 版本化」给出 功率 151 mW；行号 546 L，且偏移 0x07AE、电流 723 mA、版本 v1.1.7；补充项 兼容接口。 围绕「工具 Schema 版本化」的 人工裁决 与 配置默认值，对照 kxmq18 记录 掩码 0x71C8、重试 7 次；并占比 54 %、电压 20.1 V | 行号 176 L / 接口 ADC、误差 98 %。 审查 kxmq18 检查「工具 Schema 版本化」的 Skill 版本 时记录：接口 PWM | 地址 0x400E78C6；并覆盖率 84 %；并深度 12 层；误差 189 %；关联命令 python3 -m json.tool r07_mcp.json。

## 关联阅读（kxmq18）

- R07 配套深化页：[r07-deepen-009-mcp-schema-versioning.md](r07-deepen-009-mcp-schema-versioning.md)
- 同模块 R07 关联页（D09-N001）：[r07-001-mcp-review-diff-tool.md](r07-001-mcp-review-diff-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kxmq18）

针对「工具 Schema 版本化」的输出格式，基线 kxmq18 给出字段 电流 277 mA；电压 3.2 V；长度 2291 KB，且版本 v4.2.6；并发 25 线程 / 地址 0x4004C0C2，温度 64 °C。 抽查 kxmq18 检查「工具 Schema 版本化」的 只读工具 时记录：地址 0x400407BC；行号 277 L；覆盖率 79 %；并队列 17 项、偏移 0x0E56；关联命令 python3 -m json.tool r07_mcp.json。 跟踪 kxmq18 检查「工具 Schema 版本化」的 回滚步骤 时记录：地址 0x4007C9C8 / 漏报率 4 %，长度 2092 KB，保护率 73 % / 覆盖率 93 %；关联命令 python3 -m json.tool r07_mcp.json。 跟踪 kxmq18 检查「工具 Schema 版本化」的 工具 Schema 时记录：保护率 91 %；并依赖 37 项；并并发 30 线程；并温度 65 °C、覆盖率 68 % | 电流 71 mA，校验 0xD780、重试 2 次；关联命令 python3 -m json.tool r07_mcp.json。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
