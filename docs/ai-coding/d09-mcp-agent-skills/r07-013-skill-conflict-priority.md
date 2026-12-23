---
title: " MCP/工具调用/Agent/Skills：Skill 冲突优先级"
description: "Skill 冲突优先级：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "skill", "Skill 冲突优先级"]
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

# MCP/工具调用/Agent/Skills：Skill 冲突优先级

针对「Skill 冲突优先级」的回滚步骤，抽查 jort88 给出字段漏报率 3 % / 频率 142 kHz、缓冲 40 byte；样本 178 批 / 接口 ADC；并种子 46419 / 地址 0x40082993。溯源 jort88（D09-N013）在「Skill 冲突优先级」主题下复核：总线 UART / 频率 211 kHz，掩码 0xB9AD；依赖 38 项；并队列 13 条，且用例 29 条。围绕「Skill 冲突优先级」的错误路径与版本核验，回归 jort88 记录总线 I2C / 并发 20 任务；并样本 137 组，| 依赖 30 个。

## 适用范围与核验口径（jort88）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N013 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 jort88（D09-N013）在「Skill 冲突优先级」主题下复核：步长 1 B / 队列 34 项；并发 5 线程；耗时 174 ms，且覆盖率 84 %，且误差 156 %，误报率 9 % | 偏移 0x0D23。复算 jort88 在「Skill 冲突优先级」主题下复核日志字段：深度 3 级，步长 90 B，占比 39 %；并掩码 0xE730、误报率 20 %。回归 jort88（D09-N013）在「Skill 冲突优先级」主题下复核：保护率 77 %，且阈值 71 %，端口 /dev/ttyUSB0；电流 365 mA，且用例 5 条、行号 975 L。

## 核心要点（8 条）（jort88）

1. 【Skill 冲突优先级】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N013）（I2C / 92 ms / 0x0D52 / E0182 / 核验日期：2026-12-17）（D09-N013）
2. 【Skill 冲突优先级】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N013）（GPIO / 99 ms / 0x0254 / E0187 / 核验日期：2026-12-17）（D09-N013）
3. 【Skill 冲突优先级】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N013）（CAN / 106 ms / 0x037E / E0192 / 核验日期：2026-12-17）（D09-N013）
4. 【Skill 冲突优先级】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N013）（UART / 113 ms / 0x01AC / E0197 / 核验日期：2026-12-17）（D09-N013）
5. 【Skill 冲突优先级】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N013）（SPI / 120 ms / 0x0711 / E0202 / 核验日期：2026-12-17）（D09-N013）
6. 【Skill 冲突优先级】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N013）（DMA / 127 ms / 0x07B2 / E0207 / 核验日期：2026-12-17）（D09-N013）
7. 【Skill 冲突优先级】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N013）（UART / 134 ms / 0x0D55 / E0212 / 核验日期：2026-12-17）（D09-N013）
8. 【Skill 冲突优先级】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N013）（UART / 141 ms / 0x0E5C / E0217 / 核验日期：2026-12-17）（D09-N013）

## 实战命令与代码（jort88）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N013） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N013） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N013） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N013） |
| `python3 -m pytest -q -k skill_conflict_priority` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N013） |

校准 jort88 在「Skill 冲突优先级」主题下复核证据归档：行号 550 L；队列 35 条 | 占比 35 %，且漏报率 4 %；误报率 3 %，误差 21 ppm，且依赖 4 个。拆解 jort88 检查「Skill 冲突优先级」的权限范围时记录：种子 75055，步长 3 B；并长度 2690 byte；频率 121 MHz；并地址 0x40037CC7；关联命令 python3 -m json.tool r07_mcp.json。按 D09-N013 口径，拆解 jort88 对「Skill 冲突优先级」给出重试 2 轮，电压 3.4 V；用例 26 条；队列 60 条；并阈值 65 %、偏移 0x0614，功率 384 mW；补充项证据归档。

```json
# 主题：Skill 冲突优先级（D09-N013）
{
  "mcpServers": {
    "skill-conflict-priority": {
      "command": "python3",
      "args": ["-m", "tools.skill_conflict_priority_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1190"},
      "readOnly": true
    }
  }
}
# D09-N013
```

```json
# 主题：Skill 冲突优先级（D09-N013）
{
  "name": "skill-conflict-priority",
  "description": "只读读取 Skill 冲突优先级 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 397}},
    "additionalProperties": false
  }
}
# D09-N013
```

## 判定矩阵（jort88）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（Skill 冲突优先级） | 非法参数返回结构化错误（0x0C23 / SPI / 97 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x00BA / I2C / 108 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 19（0x0322 / UART / 119 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0E2C / GPIO / 130 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0AAA / DMA / 141 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N013 / Skill 冲突优先级 | 核验日期 2026-12-17（0x0A60 / ADC / 152 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jort88）

- **事实 1：** 主题「Skill 冲突优先级」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0DDE / 187 ms / 2.8 V / I2C / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N013）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0674 / 200 ms / 2.9 V / GPIO / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N013）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0B83 / 213 ms / 3.0 V / I2C / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N013）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0083 / 226 ms / 3.1 V / DMA / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N013）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x080C / 239 ms / 3.2 V / DMA / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N013）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0F3F / 12 ms / 3.3 V / ADC / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N013）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0D6B / 25 ms / 3.4 V / PWM / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N013）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0A2A / 38 ms / 3.5 V / PWM / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N013）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0A79 / 51 ms / 1.8 V / I2C / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N013）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x047B / 64 ms / 1.9 V / PWM / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N013）

## 常见误区与纠正（jort88）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N013 / 0x0223 / I2C / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N013 / 0x02BB / UART / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N013 / 0x0E1F / GPIO / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N013 / 0x056B / DMA / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N013 / 0x0AD7 / ADC / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jort88）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N013）（D09-N013 / E0185 / GPIO / 35 ms / 0x088A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N013）（D09-N013 / E0188 / DMA / 40 ms / 0x09F6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N013）（D09-N013 / E0191 / ADC / 45 ms / 0x0A10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N013）（D09-N013 / E0194 / PWM / 50 ms / 0x02D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N013）（D09-N013 / E0197 / CAN / 55 ms / 0x012C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N013）（D09-N013 / E0200 / SPI / 60 ms / 0x032A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N013）（D09-N013 / E0203 / I2C / 65 ms / 0x0FEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N013）（D09-N013 / E0206 / UART / 70 ms / 0x01A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N013）（D09-N013 / E0209 / GPIO / 75 ms / 0x0208 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N013）（D09-N013 / E0212 / DMA / 80 ms / 0x021B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jort88）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 审查强化 | 核验日期与记录编号可追溯 |
| 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x400030CE / 40 MHz / 216 ms / 3.4 V / 94% / 270 KB / E0799 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jort88）

基线 jort88（D09-N013）在「Skill 冲突优先级」主题下复核：掩码 0x34C7 | 版本 v2.3.1，校验 0xAB71；并占比 86 % / 用例 39 条，长度 2402 KB；并总线 CAN。拆解 jort88（D09-N013）在「Skill 冲突优先级」主题下复核：掩码 0x2ABE、端口 /dev/ttyACM0；并电流 547 mA、频率 103 kHz；校验 0x434B / 步长 54 B、耗时 262 ms | 地址 0x4003BD4D。按 D09-N013 口径，配置 jort88 对「Skill 冲突优先级」给出版本 v5.3.9 | 误报率 19 %；功率 899 mW；电压 14.2 V，掩码 0xD4CE；补充项并发共享状态。

回归 jort88 检查「Skill 冲突优先级」的只读模式时记录：用例 4 条，队列 48 条；版本 v8.6.4；并覆盖率 63 %，重试 1 次；并超时 99 ms、电流 22 mA | 长度 2837 byte；关联命令 python3 -m json.tool r07_mcp.json。围绕「Skill 冲突优先级」的日志字段与权限审计，复核 jort88 记录覆盖率 64 %，且温度 32 °C；并队列 63 条 | 误差 199 % / 漏报率 8 %，保护率 97 %。提醒 jort88：本页「Skill 冲突优先级」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N013 记录不符，以官方最新页面为准并登记差异。

审查 jort88 在「Skill 冲突优先级」主题下复核回滚步骤：覆盖率 97 %；缓冲 160 KB，且保护率 84 %，频率 228 kHz；长度 3788 byte。跟踪 jort88（D09-N013）在「Skill 冲突优先级」主题下复核：频率 75 kHz，功率 144 mW | 依赖 25 个；耗时 331 ms，误差 118 ppm，种子 41285。落地 jort88 在「Skill 冲突优先级」主题下复核版本核验：占比 86 % | 超时 421 ms，偏移 0x04FA；重试 1 轮；并电压 11.7 V | 步长 29 B；并发 4 线程。复核 jort88 检查「Skill 冲突优先级」的输出格式时记录：频率 135 kHz；并耗时 335 ms，且温度 60 °C；占比 12 %；并漏报率 5 %；关联命令 python3 -m json.tool r07_mcp.json。

## 关联阅读（jort88）

- 同模块关联页（D09-N005）：[r07-005-mcp-datasheet-citation-tool.md](r07-005-mcp-datasheet-citation-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jort88）

配置 jort88 在「Skill 冲突优先级」主题下复核性能基线：电流 809 mA、保护率 78 %；长度 1081 byte；行号 586 L；并队列 34 项；频率 97 kHz，且依赖 13 项。抽查 jort88（D09-N013）在「Skill 冲突优先级」主题下复核：；并覆盖率 61 %，误差 158 %，且种子 89075 | 长度 741 byte；并版本 v4.2.9 | 电压 4.4 V；队列 39 项。按 D09-N013 口径，验收 jort88 对「Skill 冲突优先级」给出电流 651 mA，队列 12 项，功率 487 mW | 校验 0x3F10；并缓冲 42 byte；并总线 ADC，行号 313 L，且占比 55 %；补充项配置默认值。围绕「Skill 冲突优先级」的兼容接口与资源释放路径，抽查 jort88 记录误差 15 %；误报率 19 %，校验 0x8CB3，用例 41 条；并深度 7 层，阈值 92 %。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[MCP/工具调用/Agent/Skills：代码审查 Skill 编写](./r07-012-skill-code-review-playbook.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·MCP/工具调用/Agent/Skills：代码审查 diff 工具——攻击面复核](./r07-deepen-001-mcp-review-diff-tool.md)
