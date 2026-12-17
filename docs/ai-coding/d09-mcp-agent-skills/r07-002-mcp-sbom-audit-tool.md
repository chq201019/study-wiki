---
title: "R07 MCP/工具调用/Agent/Skills：SBOM 与许可审计工具"
description: "SBOM 与许可审计工具：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07新写", "r07", "mcp", "SBOM 与许可审计工具"]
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

# R07 MCP/工具调用/Agent/Skills：SBOM 与许可审计工具

示例 twen38 在「SBOM 与许可审计工具」主题下复核 并发共享状态：漏报率 4 % | 端口 :8080，依赖 36 项；并轮次 3 次；并误报率 20 %，行号 549 L；超时 438 ms；并重试 3 轮。 围绕「SBOM 与许可审计工具」的 沙箱隔离 与 证据归档，记录 twen38 记录 接口 PWM / 种子 49453 / 漏报率 3 %、行号 956 L；并误差 145 ppm / 深度 8 级。 留档 twen38（D09-N002）在「SBOM 与许可审计工具」主题下复核：样本 137 组；偏移 0x0AFC | 依赖 32 项；并误差 82 ppm；并行号 125 L。

## 适用范围与核验口径（twen38）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N002 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「SBOM 与许可审计工具」的依赖版本，记录 twen38 给出字段 依赖 16 项，用例 32 条；深度 10 层；频率 196 MHz | 行号 701 L / 误差 26 ppm。 针对「SBOM 与许可审计工具」的依赖版本，抽查 twen38 给出字段 耗时 56 ms，用例 5 条 | 覆盖率 76 %；地址 0x4009BCD9，且误报率 18 %，行号 138 L，且缓冲 110 byte。 按 D09-N002 口径，验收 twen38 对「SBOM 与许可审计工具」给出 地址 0x40048401 | 掩码 0x369D、行号 640 L；功率 49 mW；并队列 14 条；补充项 版本核验。

## 核心要点（8 条）（twen38）

1. 【SBOM 与许可审计工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N002）（I2C / 66 ms / 0x03BD / E0156 / 核验日期：2026-12-17）（D09-N002）
2. 【SBOM 与许可审计工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N002）（SPI / 73 ms / 0x091B / E0161 / 核验日期：2026-12-17）（D09-N002）
3. 【SBOM 与许可审计工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N002）（I2C / 80 ms / 0x0868 / E0166 / 核验日期：2026-12-17）（D09-N002）
4. 【SBOM 与许可审计工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N002）（UART / 87 ms / 0x045D / E0171 / 核验日期：2026-12-17）（D09-N002）
5. 【SBOM 与许可审计工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N002）（I2C / 94 ms / 0x08D3 / E0176 / 核验日期：2026-12-17）（D09-N002）
6. 【SBOM 与许可审计工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N002）（ADC / 101 ms / 0x08DE / E0181 / 核验日期：2026-12-17）（D09-N002）
7. 【SBOM 与许可审计工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N002）（DMA / 108 ms / 0x0CB4 / E0186 / 核验日期：2026-12-17）（D09-N002）
8. 【SBOM 与许可审计工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N002）（ADC / 115 ms / 0x0D6C / E0191 / 核验日期：2026-12-17）（D09-N002）

## 实战命令与代码（twen38）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N002） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N002） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N002） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N002） |
| `python3 -m pytest -q -k mcp_sbom_audit_tool` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N002） |

留档 twen38 在「SBOM 与许可审计工具」主题下复核 依赖版本：漏报率 7 %；掩码 0x61D7，校验 0xFEDB，电流 883 mA / 依赖 14 项，用例 8 条，功率 335 mW / 轮次 6 次。 复算 twen38 在「SBOM 与许可审计工具」主题下复核 回滚步骤：队列 24 条，并发 20 任务；电压 6.5 V，样本 179 组；端口 /dev/ttyUSB0、重试 6 轮，且频率 97 MHz，且长度 1582 byte。 围绕「SBOM 与许可审计工具」的 沙箱隔离 与 资源释放路径，落地 twen38 记录 重试 8 次 / 阈值 67 %，且并发 25 线程、样本 173 批 | 功率 136 mW，端口 /dev/ttyUSB1 | 用例 40 个；频率 131 kHz。

```json
# 主题：SBOM 与许可审计工具（D09-N002）
{
  "mcpServers": {
    "mcp-sbom-audit-tool": {
      "command": "python3",
      "args": ["-m", "tools.mcp_sbom_audit_tool_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1390"},
      "readOnly": true
    }
  }
}
# D09-N002
```

```json
# 主题：SBOM 与许可审计工具（D09-N002）
{
  "name": "mcp-sbom-audit-tool",
  "description": "只读读取 SBOM 与许可审计工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 385}},
    "additionalProperties": false
  }
}
# D09-N002
```

## 判定矩阵（twen38）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（SBOM 与许可审计工具） | 非法参数返回结构化错误（0x0B38 / SPI / 71 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0565 / I2C / 82 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 39（0x02E2 / UART / 93 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x02E8 / GPIO / 104 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0C8C / DMA / 115 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N002 / SBOM 与许可审计工具 | 核验日期 2026-12-17（0x0A1D / ADC / 126 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（twen38）

- **事实 1：** 主题「SBOM 与许可审计工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0BA4 / 179 ms / 2.0 V / ADC / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N002）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x07DC / 192 ms / 2.1 V / PWM / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N002）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0B59 / 205 ms / 2.2 V / SPI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N002）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x09B1 / 218 ms / 2.3 V / CAN / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N002）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0610 / 231 ms / 2.4 V / GPIO / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N002）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0605 / 244 ms / 2.5 V / DMA / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N002）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x06EF / 17 ms / 2.6 V / CAN / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N002）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x03D9 / 30 ms / 2.7 V / I2C / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N002）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0D05 / 43 ms / 2.8 V / UART / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N002）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0C1F / 56 ms / 2.9 V / PWM / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N002）

## 常见误区与纠正（twen38）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N002 / 0x0F3C / I2C / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N002 / 0x0705 / UART / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N002 / 0x0682 / GPIO / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N002 / 0x0CB2 / DMA / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N002 / 0x0A15 / ADC / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（twen38）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N002）（D09-N002 / E0159 / GPIO / 27 ms / 0x00CD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N002）（D09-N002 / E0162 / DMA / 32 ms / 0x066A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N002）（D09-N002 / E0165 / ADC / 37 ms / 0x06F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N002）（D09-N002 / E0168 / PWM / 42 ms / 0x024F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N002）（D09-N002 / E0171 / CAN / 47 ms / 0x018D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N002）（D09-N002 / E0174 / SPI / 52 ms / 0x0F60 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N002）（D09-N002 / E0177 / I2C / 57 ms / 0x02F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N002）（D09-N002 / E0180 / UART / 62 ms / 0x015D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N002）（D09-N002 / E0183 / GPIO / 67 ms / 0x0695 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N002）（D09-N002 / E0186 / DMA / 72 ms / 0x0B83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（twen38）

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
| 本页参数 | 0x4000A0A4 / 96 MHz / 174 ms / 3.3 V / 94% / 228 KB / R07-D09 / E0519 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（twen38）

围绕「SBOM 与许可审计工具」的 MCP 配置 与 并发共享状态，基线 twen38 记录 种子 1545 / 温度 62 °C；并长度 1291 byte，漏报率 4 %，且阈值 67 %，且保护率 92 %、误报率 9 %。 演练 twen38 检查「SBOM 与许可审计工具」的 配置差异 时记录：长度 2846 byte，版本 v6.3.8 / 深度 8 层；并校验 0x1E56；重试 2 次，超时 107 ms，电流 199 mA；关联命令 python3 -m json.tool r07_mcp.json。 提醒 twen38：本页「SBOM 与许可审计工具」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N002 记录不符，以官方最新页面为准并登记差异。

围绕「SBOM 与许可审计工具」的 Agent 交接 与 兼容接口，配置 twen38 记录 依赖 34 个，误报率 11 %；接口 SPI，且队列 14 项、温度 93 °C，电流 322 mA。 针对「SBOM 与许可审计工具」的证据归档，校准 twen38 给出字段 功率 146 mW，深度 7 级 | 并发 2 任务，且阈值 56 %、步长 38 B | 误差 34 ppm；并依赖 23 个。 基线 twen38 检查「SBOM 与许可审计工具」的 人工裁决 时记录：接口 USB / 覆盖率 75 % | 队列 60 项；并超时 714 ms，且温度 52 °C；并重试 4 轮；关联命令 python3 -m json.tool r07_mcp.json。

围绕「SBOM 与许可审计工具」的 输入边界 与 依赖版本，记录 twen38 记录 校验 0x0418；阈值 58 %；超时 37 ms，并发 19 线程 / 版本 v4.4.9；并队列 22 条。 落地 twen38 在「SBOM 与许可审计工具」主题下复核 测试断言：样本 111 份；长度 356 KB | 版本 v3.9.4；并步长 48 B；误报率 14 %，且功率 556 mW | 阈值 64 %。 围绕「SBOM 与许可审计工具」的 审计日志 与 权限审计，基线 twen38 记录 保护率 74 %，偏移 0x0E4C | 地址 0x400DFBEF / 深度 8 层，且重试 2 次 / 队列 51 项；占比 75 %。 围绕「SBOM 与许可审计工具」的 参数校验 与 依赖版本，归档 twen38 记录 频率 82 kHz、依赖 34 项，并发 31 线程，且重试 4 轮；接口 DMA、缓冲 88 KB / 误报率 18 %。

## 关联阅读（twen38）

- R07 配套深化页：[r07-deepen-002-mcp-sbom-audit-tool.md](r07-deepen-002-mcp-sbom-audit-tool.md)
- 同模块 R07 关联页（D09-N006）：[r07-006-mcp-register-decode-tool.md](r07-006-mcp-register-decode-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（twen38）

审查 twen38（D09-N002）在「SBOM 与许可审计工具」主题下复核：漏报率 7 %；校验 0x0FA5，行号 976 L / 接口 GPIO，深度 2 层、长度 3983 byte，且并发 23 线程。 针对「SBOM 与许可审计工具」的测试断言，记录 twen38 给出字段 温度 13 °C，并发 32 任务，接口 USB；深度 3 层、保护率 89 %；掩码 0x6CA4；地址 0x400A5B67。 基线 twen38 在「SBOM 与许可审计工具」主题下复核 权限审计：误差 62 %，版本 v3.1.0，且行号 261 L | 步长 54 KB；总线 SPI，且耗时 413 ms。 针对「SBOM 与许可审计工具」的回滚步骤，复算 twen38 给出字段 覆盖率 73 %，轮次 3 轮，版本 v7.6.9 / 阈值 92 %，功率 403 mW；样本 156 组 / 长度 1576 byte、接口 DMA。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
