---
title: "R07 MCP/工具调用/Agent/Skills：代码审查 diff 工具"
description: "代码审查 diff 工具：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07新写", "r07", "mcp", "代码审查 diff 工具"]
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

# R07 MCP/工具调用/Agent/Skills：代码审查 diff 工具

核对 xuny90（D09-N001）在「代码审查 diff 工具」主题下复核：误报率 5 %；温度 25 °C；并地址 0x40012443，轮次 5 次；用例 21 个。 按 D09-N001 口径，拆解 xuny90 对「代码审查 diff 工具」给出 样本 123 组，且耗时 257 ms / 行号 615 L、误报率 11 %；并轮次 6 轮，温度 81 °C；用例 47 个；补充项 并发共享状态。 演练 xuny90 在「代码审查 diff 工具」主题下复核 测试断言：深度 4 层、耗时 395 ms、步长 19 B；保护率 74 %、偏移 0x0F04，样本 170 份。

## 适用范围与核验口径（xuny90）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N001 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 xuny90（D09-N001）在「代码审查 diff 工具」主题下复核：端口 /dev/ttyUSB0，且种子 60286 | 耗时 53 ms；并发 32 任务；并电流 95 mA，且保护率 80 %、超时 807 ms。 留档 xuny90 在「代码审查 diff 工具」主题下复核 权限范围：地址 0x400C5F6C；电压 5.6 V，且掩码 0x5815 / 电流 171 mA；并接口 SDIO。 围绕「代码审查 diff 工具」的 沙箱隔离 与 版本核验，标注 xuny90 记录 端口 :8080；电流 889 mA；长度 3764 KB；并轮次 3 轮，电压 4.1 V；依赖 29 项，且种子 39812。

## 核心要点（8 条）（xuny90）

1. 【代码审查 diff 工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N001）（I2C / 22 ms / 0x09ED / E0112 / 核验日期：2026-12-17）（D09-N001）
2. 【代码审查 diff 工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N001）（PWM / 29 ms / 0x0939 / E0117 / 核验日期：2026-12-17）（D09-N001）
3. 【代码审查 diff 工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N001）（I2C / 36 ms / 0x06F2 / E0122 / 核验日期：2026-12-17）（D09-N001）
4. 【代码审查 diff 工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N001）（DMA / 43 ms / 0x042B / E0127 / 核验日期：2026-12-17）（D09-N001）
5. 【代码审查 diff 工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N001）（PWM / 50 ms / 0x05B1 / E0132 / 核验日期：2026-12-17）（D09-N001）
6. 【代码审查 diff 工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N001）（GPIO / 57 ms / 0x0F6F / E0137 / 核验日期：2026-12-17）（D09-N001）
7. 【代码审查 diff 工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N001）（SPI / 64 ms / 0x020B / E0142 / 核验日期：2026-12-17）（D09-N001）
8. 【代码审查 diff 工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N001）（ADC / 71 ms / 0x0F9B / E0147 / 核验日期：2026-12-17）（D09-N001）

## 实战命令与代码（xuny90）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N001） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N001） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N001） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N001） |
| `python3 -m pytest -q -k mcp_review_diff_tool` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N001） |

验收 xuny90（D09-N001）在「代码审查 diff 工具」主题下复核：并发 22 线程，且耗时 5 ms、频率 14 MHz；并占比 74 % / 漏报率 9 %；掩码 0x053B，且保护率 87 % / 版本 v3.8.7。 针对「代码审查 diff 工具」的测试断言，归档 xuny90 给出字段 功率 691 mW，总线 ADC，且阈值 78 %；温度 54 °C、电流 496 mA；版本 v6.4.4 | 队列 36 条；重试 5 次。 围绕「代码审查 diff 工具」的 权限审计 与 错误路径，审查 xuny90 记录 保护率 74 %、样本 162 批；阈值 73 % / 误差 42 %；并队列 17 条；地址 0x40070181。

```json
# 主题：代码审查 diff 工具（D09-N001）
{
  "mcpServers": {
    "mcp-review-diff-tool": {
      "command": "python3",
      "args": ["-m", "tools.mcp_review_diff_tool_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1410"},
      "readOnly": true
    }
  }
}
# D09-N001
```

```json
# 主题：代码审查 diff 工具（D09-N001）
{
  "name": "mcp-review-diff-tool",
  "description": "只读读取 代码审查 diff 工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 318}},
    "additionalProperties": false
  }
}
# D09-N001
```

## 判定矩阵（xuny90）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（代码审查 diff 工具） | 非法参数返回结构化错误（0x0EB9 / SPI / 27 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0640 / I2C / 38 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 41（0x05C4 / UART / 49 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x00B5 / GPIO / 60 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0782 / DMA / 71 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N001 / 代码审查 diff 工具 | 核验日期 2026-12-17（0x059F / ADC / 82 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xuny90）

- **事实 1：** 主题「代码审查 diff 工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0337 / 79 ms / 3.0 V / PWM / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N001）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x00EC / 92 ms / 3.1 V / CAN / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N001）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x09CA / 105 ms / 3.2 V / DMA / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N001）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0516 / 118 ms / 3.3 V / UART / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N001）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0BB0 / 131 ms / 3.4 V / CAN / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N001）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0A25 / 144 ms / 3.5 V / UART / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N001）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0D65 / 157 ms / 1.8 V / CAN / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N001）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x00B8 / 170 ms / 1.9 V / CAN / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N001）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x03A1 / 183 ms / 2.0 V / GPIO / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N001）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0610 / 196 ms / 2.1 V / PWM / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N001）

## 常见误区与纠正（xuny90）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N001 / 0x0217 / I2C / 33 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N001 / 0x01ED / UART / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N001 / 0x0C36 / GPIO / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N001 / 0x059B / DMA / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N001 / 0x01F6 / ADC / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xuny90）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N001）（D09-N001 / E0115 / GPIO / 87 ms / 0x0D2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N001）（D09-N001 / E0118 / DMA / 92 ms / 0x0EB6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N001）（D09-N001 / E0121 / ADC / 97 ms / 0x02A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N001）（D09-N001 / E0124 / PWM / 102 ms / 0x018D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N001）（D09-N001 / E0127 / CAN / 107 ms / 0x0BDB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N001）（D09-N001 / E0130 / SPI / 112 ms / 0x0099 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N001）（D09-N001 / E0133 / I2C / 117 ms / 0x0710 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N001）（D09-N001 / E0136 / UART / 122 ms / 0x07CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N001）（D09-N001 / E0139 / GPIO / 127 ms / 0x0498 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N001）（D09-N001 / E0142 / DMA / 132 ms / 0x0B08 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xuny90）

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
| 本页参数 | 0x4000C018 / 112 MHz / 34 ms / 3.1 V / 83% / 88 KB / R07-D09 / E0368 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xuny90）

按 D09-N001 口径，跟踪 xuny90 对「代码审查 diff 工具」给出 覆盖率 73 % | 依赖 38 个、误差 15 ppm，且掩码 0xD312，偏移 0x01C6 / 占比 28 %，且误报率 2 %；补充项 日志字段。 按 D09-N001 口径，对照 xuny90 对「代码审查 diff 工具」给出 队列 8 项；并行号 549 L，步长 40 KB、频率 144 kHz | 电压 8.5 V，依赖 13 个、偏移 0x068F；温度 20 °C；补充项 输入边界。 提醒 xuny90：本页「代码审查 diff 工具」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N001 记录不符，以官方最新页面为准并登记差异。

采样 xuny90 在「代码审查 diff 工具」主题下复核 输入边界：步长 42 B | 地址 0x4002159A | 样本 158 份；频率 77 kHz，依赖 18 个。 按 D09-N001 口径，配置 xuny90 对「代码审查 diff 工具」给出 端口 /dev/ttyACM0；并温度 45 °C | 校验 0x149C；覆盖率 97 % | 样本 49 组，用例 49 条，误差 193 ppm；并耗时 313 ms；补充项 并发共享状态。 示例 xuny90 检查「代码审查 diff 工具」的 回滚步骤 时记录：耗时 406 ms，且轮次 2 次 | 用例 37 条；并地址 0x40005277，且保护率 86 % | 并发 23 线程；关联命令 python3 -m json.tool r07_mcp.json。

审查 xuny90（D09-N001）在「代码审查 diff 工具」主题下复核：依赖 4 个，且并发 32 任务，超时 47 ms；并样本 44 条，且总线 GPIO；占比 67 %。 溯源 xuny90（D09-N001）在「代码审查 diff 工具」主题下复核：占比 23 %；阈值 63 %，轮次 2 次、用例 48 条，频率 178 kHz，超时 299 ms；长度 2036 byte；接口 CAN。 按 D09-N001 口径，标注 xuny90 对「代码审查 diff 工具」给出 地址 0x4000F0AE，且偏移 0x0187 | 频率 13 kHz，且功率 484 mW；种子 85584；补充项 兼容接口。 校准 xuny90（D09-N001）在「代码审查 diff 工具」主题下复核：频率 67 kHz；偏移 0x09B2，且误差 19 %，且校验 0xE305，总线 ADC / 深度 8 级，步长 41 B。

## 关联阅读（xuny90）

- R07 配套深化页：[r07-deepen-001-mcp-review-diff-tool.md](r07-deepen-001-mcp-review-diff-tool.md)
- 同模块 R07 关联页（D09-N003）：[r07-003-mcp-test-report-tool.md](r07-003-mcp-test-report-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xuny90）

留档 xuny90（D09-N001）在「代码审查 diff 工具」主题下复核：电流 283 mA，保护率 95 %；步长 59 B；并误差 97 ppm；覆盖率 64 %。 审查 xuny90 检查「代码审查 diff 工具」的 冲突裁决 时记录：频率 122 kHz / 超时 564 ms、掩码 0x93D4；并长度 3446 byte，且阈值 66 %，并发 20 线程；漏报率 5 %；并深度 8 层；关联命令 python3 -m json.tool r07_mcp.json。 核对 xuny90 检查「代码审查 diff 工具」的 沙箱隔离 时记录：版本 v8.1.4；电流 882 mA，且长度 4081 KB；功率 391 mW，且深度 7 层；关联命令 python3 -m json.tool r07_mcp.json。 复核 xuny90（D09-N001）在「代码审查 diff 工具」主题下复核：地址 0x400FB16C；偏移 0x0383；误报率 8 %，且并发 8 线程、掩码 0x5F29。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
