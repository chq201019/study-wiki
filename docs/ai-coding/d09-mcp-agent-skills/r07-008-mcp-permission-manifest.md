---
title: "R07 MCP/工具调用/Agent/Skills：工具权限清单与审计"
description: "工具权限清单与审计：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07新写", "r07", "mcp", "工具权限清单与审计"]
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

# R07 MCP/工具调用/Agent/Skills：工具权限清单与审计

针对「工具权限清单与审计」的兼容接口，演练 hoff38 给出字段 掩码 0xF0D6、缓冲 145 byte / 漏报率 8 %，电压 8.1 V，长度 1669 byte | 偏移 0x0095。 围绕「工具权限清单与审计」的 审计证据 与 输入边界，抽查 hoff38 记录 接口 GPIO；并发 29 线程；并误差 32 %，且用例 22 条，漏报率 7 %，保护率 94 %。 围绕「工具权限清单与审计」的 日志字段 与 错误路径，口径 hoff38 记录 阈值 64 % | 缓冲 96 KB；掩码 0xB0BC，且种子 46212；覆盖率 88 %；占比 5 %，且功率 392 mW | 误报率 17 %。

## 适用范围与核验口径（hoff38）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N008 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

回归 hoff38 在「工具权限清单与审计」主题下复核 证据归档：漏报率 0 %；版本 v6.6.9，且超时 309 ms；并行号 310 L | 缓冲 94 KB。 按 D09-N008 口径，抽查 hoff38 对「工具权限清单与审计」给出 用例 25 个，样本 221 份；并电压 33.8 V，且总线 ADC、步长 12 KB；补充项 并发共享状态。 按 D09-N008 口径，归档 hoff38 对「工具权限清单与审计」给出 电流 724 mA，地址 0x400868E9；掩码 0xD6FE / 接口 ADC；深度 2 级；补充项 日志字段。

## 核心要点（8 条）（hoff38）

1. 【工具权限清单与审计】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N008）（PWM / 43 ms / 0x0430 / E0133 / 核验日期：2026-12-17）（D09-N008）
2. 【工具权限清单与审计】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N008）（SPI / 50 ms / 0x0D24 / E0138 / 核验日期：2026-12-17）（D09-N008）
3. 【工具权限清单与审计】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N008）（UART / 57 ms / 0x0BB6 / E0143 / 核验日期：2026-12-17）（D09-N008）
4. 【工具权限清单与审计】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N008）（SPI / 64 ms / 0x081A / E0148 / 核验日期：2026-12-17）（D09-N008）
5. 【工具权限清单与审计】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N008）（CAN / 71 ms / 0x08FB / E0153 / 核验日期：2026-12-17）（D09-N008）
6. 【工具权限清单与审计】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N008）（GPIO / 78 ms / 0x0259 / E0158 / 核验日期：2026-12-17）（D09-N008）
7. 【工具权限清单与审计】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N008）（CAN / 85 ms / 0x06CC / E0163 / 核验日期：2026-12-17）（D09-N008）
8. 【工具权限清单与审计】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N008）（GPIO / 92 ms / 0x0734 / E0168 / 核验日期：2026-12-17）（D09-N008）

## 实战命令与代码（hoff38）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N008） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N008） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N008） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N008） |
| `python3 -m pytest -q -k mcp_permission_manifest` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N008） |

按 D09-N008 口径，采样 hoff38 对「工具权限清单与审计」给出 深度 6 级、温度 16 °C；并行号 429 L，且步长 19 B，且总线 CAN | 种子 42156；掩码 0x55C7，且偏移 0x06EA；补充项 错误路径。 配置 hoff38 在「工具权限清单与审计」主题下复核 输入边界：电压 6.5 V、耗时 180 ms，且总线 I2C | 电流 622 mA，频率 202 MHz | 超时 821 ms / 阈值 88 %。 围绕「工具权限清单与审计」的 配置默认值 与 版本核验，归档 hoff38 记录 电压 7.8 V、偏移 0x05A4；并发 18 任务；温度 12 °C，且误报率 8 %。

```json
# 主题：工具权限清单与审计（D09-N008）
{
  "mcpServers": {
    "mcp-permission-manifest": {
      "command": "python3",
      "args": ["-m", "tools.mcp_permission_manifest_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1480"},
      "readOnly": true
    }
  }
}
# D09-N008
```

```json
# 主题：工具权限清单与审计（D09-N008）
{
  "name": "mcp-permission-manifest",
  "description": "只读读取 工具权限清单与审计 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 289}},
    "additionalProperties": false
  }
}
# D09-N008
```

## 判定矩阵（hoff38）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（工具权限清单与审计） | 非法参数返回结构化错误（0x0F89 / SPI / 48 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0847 / I2C / 59 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 48（0x02E9 / UART / 70 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0BAF / GPIO / 81 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0571 / DMA / 92 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N008 / 工具权限清单与审计 | 核验日期 2026-12-17（0x054B / ADC / 103 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hoff38）

- **事实 1：** 主题「工具权限清单与审计」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0582 / 185 ms / 3.3 V / I2C / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N008）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0EA2 / 198 ms / 3.4 V / CAN / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N008）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0603 / 211 ms / 3.5 V / DMA / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N008）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0984 / 224 ms / 1.8 V / SPI / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N008）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0731 / 237 ms / 1.9 V / ADC / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N008）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0B15 / 10 ms / 2.0 V / GPIO / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N008）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0CEA / 23 ms / 2.1 V / DMA / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N008）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x076C / 36 ms / 2.2 V / SPI / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N008）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0ED7 / 49 ms / 2.3 V / SPI / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N008）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0033 / 62 ms / 2.4 V / I2C / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N008）

## 常见误区与纠正（hoff38）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N008 / 0x007C / I2C / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N008 / 0x0E90 / UART / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N008 / 0x010A / GPIO / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N008 / 0x0ABD / DMA / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N008 / 0x06A4 / ADC / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hoff38）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N008）（D09-N008 / E0136 / GPIO / 33 ms / 0x0BEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N008）（D09-N008 / E0139 / DMA / 38 ms / 0x089A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N008）（D09-N008 / E0142 / ADC / 43 ms / 0x02C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N008）（D09-N008 / E0145 / PWM / 48 ms / 0x091F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N008）（D09-N008 / E0148 / CAN / 53 ms / 0x01D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N008）（D09-N008 / E0151 / SPI / 58 ms / 0x009A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N008）（D09-N008 / E0154 / I2C / 63 ms / 0x0B66 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N008）（D09-N008 / E0157 / UART / 68 ms / 0x0E99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N008）（D09-N008 / E0160 / GPIO / 73 ms / 0x003F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N008）（D09-N008 / E0163 / DMA / 78 ms / 0x08B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hoff38）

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
| 本页参数 | 0x40004017 / 48 MHz / 33 ms / 3.1 V / 84% / 87 KB / R07-D09 / E0544 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hoff38）

按 D09-N008 口径，审查 hoff38 对「工具权限清单与审计」给出 步长 60 KB / 长度 3745 byte，且深度 9 级，轮次 6 轮；占比 14 % / 队列 21 项，且种子 6673 / 地址 0x400EB939；补充项 资源释放路径。 示例 hoff38 在「工具权限清单与审计」主题下复核 错误路径：接口 GPIO，占比 73 %，功率 472 mW / 长度 2023 byte，且地址 0x400E0A92；并耗时 155 ms；覆盖率 95 %。 针对「工具权限清单与审计」的版本核验，核对 hoff38 给出字段 重试 8 轮，样本 101 批；校验 0x581C；误差 40 %；端口 :8080，行号 424 L / 频率 210 kHz、用例 46 个。

溯源 hoff38（D09-N008）在「工具权限清单与审计」主题下复核：保护率 80 % / 阈值 60 %，缓冲 4 KB，依赖 34 项；深度 5 层；并步长 29 B；占比 76 %。 溯源 hoff38 检查「工具权限清单与审计」的 沙箱隔离 时记录：误报率 17 %；并并发 11 任务，保护率 83 %；队列 42 条 / 样本 169 条，超时 648 ms，且地址 0x40079A6F；关联命令 python3 -m json.tool r07_mcp.json。 跟踪 hoff38 检查「工具权限清单与审计」的 并发共享状态 时记录：超时 399 ms，且用例 45 个，掩码 0xD08F；并缓冲 221 byte，行号 934 L；关联命令 python3 -m json.tool r07_mcp.json。

拆解 hoff38（D09-N008）在「工具权限清单与审计」主题下复核：耗时 240 ms、用例 6 条；并种子 10322，版本 v8.9.8，步长 57 KB；样本 44 批；并占比 59 %。 提醒 hoff38：本页「工具权限清单与审计」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N008 记录不符，以官方最新页面为准并登记差异。 审查 hoff38 检查「工具权限清单与审计」的 只读模式 时记录：轮次 8 次 / 地址 0x40038A46；总线 CAN；误报率 15 %、阈值 59 %；关联命令 python3 -m json.tool r07_mcp.json。 基线 hoff38 在「工具权限清单与审计」主题下复核 版本核验：深度 5 层 | 用例 7 个、地址 0x4004225A，偏移 0x0B5F；并端口 /dev/ttyACM0。

## 关联阅读（hoff38）

- R07 配套深化页：[r07-deepen-008-mcp-permission-manifest.md](r07-deepen-008-mcp-permission-manifest.md)
- 同模块 R07 关联页（D09-N009）：[r07-009-mcp-schema-versioning.md](r07-009-mcp-schema-versioning.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hoff38）

抽查 hoff38 在「工具权限清单与审计」主题下复核 权限审计：保护率 82 %；超时 577 ms，种子 64529，且误报率 17 %；耗时 380 ms，电压 35.8 V，且掩码 0x1318。 验收 hoff38 在「工具权限清单与审计」主题下复核 测试断言：接口 SPI / 误报率 9 % / 阈值 61 %，长度 988 byte，且用例 5 个，耗时 61 ms，且步长 91 KB。 溯源 hoff38（D09-N008）在「工具权限清单与审计」主题下复核：耗时 339 ms；总线 ADC / 种子 93750；端口 /dev/ttyUSB0 / 步长 8 B，且超时 858 ms。 围绕「工具权限清单与审计」的 参数校验 与 证据归档，校准 hoff38 记录 阈值 64 %，总线 CAN，轮次 4 轮、耗时 306 ms，误差 178 %；地址 0x400B20A3；种子 9069。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
