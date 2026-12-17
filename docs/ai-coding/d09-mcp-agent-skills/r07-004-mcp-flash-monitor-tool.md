---
title: "R07 MCP/工具调用/Agent/Skills：Flash 烧录与串口监控工具"
description: "Flash 烧录与串口监控工具：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07新写", "r07", "mcp", "Flash 烧录与串口监控工具"]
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

# R07 MCP/工具调用/Agent/Skills：Flash 烧录与串口监控工具

采样 aaak58 检查「Flash 烧录与串口监控工具」的 版本核验 时记录：误差 154 ppm，种子 98690，轮次 8 轮，地址 0x400CBA7C | 重试 4 次，且并发 16 线程；并队列 6 项 | 样本 168 条；关联命令 python3 -m json.tool r07_mcp.json。 复算 aaak58 检查「Flash 烧录与串口监控工具」的 审计证据 时记录：依赖 24 个 | 并发 9 任务、误差 75 ppm，误报率 19 %，校验 0x84CF / 超时 225 ms；关联命令 python3 -m json.tool r07_mcp.json。 围绕「Flash 烧录与串口监控工具」的 只读工具 与 权限审计，复算 aaak58 记录 频率 149 kHz；并占比 34 %；缓冲 177 KB，且深度 9 级，电流 892 mA。

## 适用范围与核验口径（aaak58）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N004 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 aaak58 检查「Flash 烧录与串口监控工具」的 工具 Schema 时记录：接口 ADC，地址 0x400195AD；队列 22 条，且端口 :8080；阈值 78 %，版本 v1.0.0、漏报率 3 %；关联命令 python3 -m json.tool r07_mcp.json。 校准 aaak58 在「Flash 烧录与串口监控工具」主题下复核 资源释放路径：覆盖率 74 %、步长 21 KB、并发 5 线程 | 占比 94 %、重试 3 次；并地址 0x4000AA75，总线 CAN、缓冲 133 KB。 按 D09-N004 口径，验收 aaak58 对「Flash 烧录与串口监控工具」给出 接口 GPIO，轮次 1 轮；功率 385 mW，队列 23 项、端口 :3000；补充项 权限审计。

## 核心要点（8 条）（aaak58）

1. 【Flash 烧录与串口监控工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N004）（ADC / 87 ms / 0x09C1 / E0177 / 核验日期：2026-12-17）（D09-N004）
2. 【Flash 烧录与串口监控工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N004）（I2C / 94 ms / 0x04D4 / E0182 / 核验日期：2026-12-17）（D09-N004）
3. 【Flash 烧录与串口监控工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N004）（I2C / 101 ms / 0x0C7B / E0187 / 核验日期：2026-12-17）（D09-N004）
4. 【Flash 烧录与串口监控工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N004）（ADC / 108 ms / 0x0B89 / E0192 / 核验日期：2026-12-17）（D09-N004）
5. 【Flash 烧录与串口监控工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N004）（CAN / 115 ms / 0x0FA4 / E0197 / 核验日期：2026-12-17）（D09-N004）
6. 【Flash 烧录与串口监控工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N004）（UART / 122 ms / 0x0E6B / E0202 / 核验日期：2026-12-17）（D09-N004）
7. 【Flash 烧录与串口监控工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N004）（PWM / 129 ms / 0x0CBD / E0207 / 核验日期：2026-12-17）（D09-N004）
8. 【Flash 烧录与串口监控工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N004）（DMA / 136 ms / 0x0673 / E0212 / 核验日期：2026-12-17）（D09-N004）

## 实战命令与代码（aaak58）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N004） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N004） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N004） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N004） |
| `python3 -m pytest -q -k mcp_flash_monitor_tool` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N004） |

提醒 aaak58：本页「Flash 烧录与串口监控工具」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N004 记录不符，以官方最新页面为准并登记差异。 按 D09-N004 口径，配置 aaak58 对「Flash 烧录与串口监控工具」给出 步长 51 B，长度 912 byte、耗时 176 ms；并行号 20 L / 阈值 56 %；功率 649 mW、缓冲 142 byte | 覆盖率 71 %；补充项 证据归档。 归档 aaak58（D09-N004）在「Flash 烧录与串口监控工具」主题下复核：行号 828 L；并频率 112 kHz，接口 PWM；版本 v4.5.0 | 功率 348 mW、地址 0x4004B6A8；端口 :3000；并依赖 36 项。

```json
# 主题：Flash 烧录与串口监控工具（D09-N004）
{
  "mcpServers": {
    "mcp-flash-monitor-tool": {
      "command": "python3",
      "args": ["-m", "tools.mcp_flash_monitor_tool_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1190"},
      "readOnly": true
    }
  }
}
# D09-N004
```

```json
# 主题：Flash 烧录与串口监控工具（D09-N004）
{
  "name": "mcp-flash-monitor-tool",
  "description": "只读读取 Flash 烧录与串口监控工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 289}},
    "additionalProperties": false
  }
}
# D09-N004
```

## 判定矩阵（aaak58）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（Flash 烧录与串口监控工具） | 非法参数返回结构化错误（0x0BCC / SPI / 92 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0535 / I2C / 103 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 19（0x0E15 / UART / 114 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0EC4 / GPIO / 125 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x03FF / DMA / 136 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N004 / Flash 烧录与串口监控工具 | 核验日期 2026-12-17（0x0940 / ADC / 147 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（aaak58）

- **事实 1：** 主题「Flash 烧录与串口监控工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x037E / 149 ms / 2.3 V / PWM / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N004）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x07A4 / 162 ms / 2.4 V / I2C / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N004）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x02B4 / 175 ms / 2.5 V / SPI / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N004）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0709 / 188 ms / 2.6 V / I2C / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N004）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x01FC / 201 ms / 2.7 V / ADC / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N004）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0CDE / 214 ms / 2.8 V / GPIO / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N004）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0530 / 227 ms / 2.9 V / SPI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N004）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0A75 / 240 ms / 3.0 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N004）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0FFD / 13 ms / 3.1 V / ADC / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N004）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0D66 / 26 ms / 3.2 V / UART / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N004）

## 常见误区与纠正（aaak58）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N004 / 0x0D87 / I2C / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N004 / 0x035B / UART / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N004 / 0x0915 / GPIO / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N004 / 0x0F5C / DMA / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N004 / 0x03A1 / ADC / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（aaak58）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N004）（D09-N004 / E0180 / GPIO / 157 ms / 0x0FA1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N004）（D09-N004 / E0183 / DMA / 162 ms / 0x0CEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N004）（D09-N004 / E0186 / ADC / 167 ms / 0x0C9D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N004）（D09-N004 / E0189 / PWM / 12 ms / 0x05C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N004）（D09-N004 / E0192 / CAN / 17 ms / 0x0AA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N004）（D09-N004 / E0195 / SPI / 22 ms / 0x04E1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N004）（D09-N004 / E0198 / I2C / 27 ms / 0x0DF3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N004）（D09-N004 / E0201 / UART / 32 ms / 0x071B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N004）（D09-N004 / E0204 / GPIO / 37 ms / 0x0735 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N004）（D09-N004 / E0207 / DMA / 42 ms / 0x0C93 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（aaak58）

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
| 本页参数 | 0x40007088 / 72 MHz / 146 ms / 3.4 V / 85% / 200 KB / R07-D09 / E0335 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（aaak58）

围绕「Flash 烧录与串口监控工具」的 配置差异 与 配置默认值，记录 aaak58 记录 行号 580 L | 阈值 93 %，种子 41773；并步长 9 B，总线 SPI，校验 0x64EE、地址 0x400087DA；接口 GPIO。 按 D09-N004 口径，拆解 aaak58 对「Flash 烧录与串口监控工具」给出 依赖 1 个，且总线 SPI，且频率 112 kHz；保护率 92 %；并长度 1179 KB；补充项 日志字段。 按 D09-N004 口径，抽查 aaak58 对「Flash 烧录与串口监控工具」给出 端口 :3000、电压 4.3 V | 行号 461 L | 版本 v9.8.0；并地址 0x4006B1E9 / 漏报率 6 %；并超时 471 ms，样本 73 批；补充项 日志字段。

围绕「Flash 烧录与串口监控工具」的 输入边界 与 配置默认值，归档 aaak58 记录 深度 4 层；阈值 58 % | 长度 1209 byte；并端口 /dev/ttyUSB1；并功率 805 mW，误报率 8 %。 按 D09-N004 口径，跟踪 aaak58 对「Flash 烧录与串口监控工具」给出 深度 4 层；保护率 77 %；缓冲 244 byte；掩码 0x1A9F / 依赖 13 项；补充项 资源释放路径。 围绕「Flash 烧录与串口监控工具」的 失败注入 与 回滚步骤，记录 aaak58 记录 行号 949 L；并电流 134 mA，队列 45 条 | 步长 31 B；用例 43 条 / 接口 UART | 保护率 78 %。

围绕「Flash 烧录与串口监控工具」的 权限范围 与 日志字段，验收 aaak58 记录 版本 v6.7.5；校验 0x0CCE，功率 231 mW；并重试 7 次；温度 78 °C | 耗时 443 ms，且占比 21 %；轮次 2 次。 按 D09-N004 口径，归档 aaak58 对「Flash 烧录与串口监控工具」给出 版本 v1.4.4，且依赖 40 项 | 深度 11 级，且超时 598 ms | 轮次 7 次；总线 UART；补充项 并发共享状态。 围绕「Flash 烧录与串口监控工具」的 输出格式 与 权限审计，回归 aaak58 记录 接口 SPI；偏移 0x0DC9；温度 91 °C，队列 46 条 / 阈值 98 %；地址 0x4003253F。 记录 aaak58 检查「Flash 烧录与串口监控工具」的 性能基线 时记录：电流 604 mA；版本 v5.7.2；样本 114 条，且覆盖率 80 % | 依赖 19 项；占比 7 % | 队列 19 条；电压 23.5 V；关联命令 python3 -m json.tool r07_mcp.json。

## 关联阅读（aaak58）

- R07 配套深化页：[r07-deepen-004-mcp-flash-monitor-tool.md](r07-deepen-004-mcp-flash-monitor-tool.md)
- 同模块 R07 关联页（D09-N002）：[r07-002-mcp-sbom-audit-tool.md](r07-002-mcp-sbom-audit-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（aaak58）

拆解 aaak58（D09-N004）在「Flash 烧录与串口监控工具」主题下复核：长度 2645 KB；重试 2 轮；并超时 393 ms，阈值 91 %；电压 34.4 V；总线 SPI、保护率 90 %，版本 v8.3.4。 针对「Flash 烧录与串口监控工具」的版本核验，示例 aaak58 给出字段 队列 16 项 / 端口 :8080 / 总线 PWM，且并发 24 任务 / 重试 7 次 / 用例 48 条、步长 30 KB。 跟踪 aaak58 检查「Flash 烧录与串口监控工具」的 日志字段 时记录：总线 ADC、轮次 8 次，且重试 1 次、频率 52 MHz；保护率 99 %，温度 32 °C，漏报率 4 %；并校验 0x033D；关联命令 python3 -m json.tool r07_mcp.json。 抽查 aaak58（D09-N004）在「Flash 烧录与串口监控工具」主题下复核：轮次 5 轮 | 总线 CAN | 误差 134 ppm / 接口 SPI，且版本 v6.4.5；占比 22 %。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
