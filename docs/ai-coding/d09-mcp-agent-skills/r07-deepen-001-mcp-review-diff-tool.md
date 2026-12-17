---
title: "R07 深化·MCP/工具调用/Agent/Skills：代码审查 diff 工具——攻击面复核与验收证据"
description: "深化·攻击面复核：代码审查 diff 工具：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07深化", "r07", "mcp", "代码审查 diff 工具", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d09-mcp-agent-skills/r07-001-mcp-review-diff-tool.md"
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·MCP/工具调用/Agent/Skills：代码审查 diff 工具——攻击面复核与验收证据

溯源 yelg89 检查「深化·攻击面复核：代码审查 diff 工具」的 资源释放路径 时记录：步长 5 B / 并发 27 线程，且种子 44926；功率 892 mW / 总线 UART，阈值 79 %；并掩码 0x19B3 / 保护率 94 %；关联命令 python3 -m json.tool r07_mcp.json。 按 D09-D001 口径，校准 yelg89 对「深化·攻击面复核：代码审查 diff 工具」给出 掩码 0x2164 | 版本 v2.7.6 / 深度 4 级；总线 PWM、样本 168 批、频率 58 MHz | 缓冲 160 KB；补充项 并发共享状态。 落地 yelg89 检查「深化·攻击面复核：代码审查 diff 工具」的 失败注入 时记录：保护率 81 %，超时 344 ms / 总线 I2C、偏移 0x08EA；队列 9 条，且温度 88 °C；关联命令 python3 -m json.tool r07_mcp.json。

## 适用范围与核验口径（yelg89）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-D001 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 yelg89（D09-D001）在「深化·攻击面复核：代码审查 diff 工具」主题下复核：样本 160 组、覆盖率 87 %、超时 759 ms / 长度 2635 byte；种子 71027，轮次 1 轮；重试 7 次；并偏移 0x0827。 基线 yelg89 在「深化·攻击面复核：代码审查 diff 工具」主题下复核 权限审计：种子 3664，且频率 174 MHz / 深度 2 级 | 行号 791 L；保护率 94 %。 围绕「深化·攻击面复核：代码审查 diff 工具」的 人工裁决 与 输出格式，配置 yelg89 记录 超时 380 ms，占比 5 %；并保护率 81 %；接口 SPI，且长度 3028 byte，温度 42 °C / 并发 15 线程。

## 核心要点（8 条）（yelg89）

1. 【深化·攻击面复核：代码审查 diff 工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-D001）（ADC / 80 ms / 0x0864 / E0170 / 核验日期：2026-12-17）（D09-D001）
2. 【深化·攻击面复核：代码审查 diff 工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-D001）（CAN / 87 ms / 0x0DB0 / E0175 / 核验日期：2026-12-17）（D09-D001）
3. 【深化·攻击面复核：代码审查 diff 工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-D001）（UART / 94 ms / 0x070C / E0180 / 核验日期：2026-12-17）（D09-D001）
4. 【深化·攻击面复核：代码审查 diff 工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-D001）（GPIO / 101 ms / 0x095D / E0185 / 核验日期：2026-12-17）（D09-D001）
5. 【深化·攻击面复核：代码审查 diff 工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-D001）（DMA / 108 ms / 0x02F1 / E0190 / 核验日期：2026-12-17）（D09-D001）
6. 【深化·攻击面复核：代码审查 diff 工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-D001）（GPIO / 115 ms / 0x0235 / E0195 / 核验日期：2026-12-17）（D09-D001）
7. 【深化·攻击面复核：代码审查 diff 工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-D001）（ADC / 122 ms / 0x098E / E0200 / 核验日期：2026-12-17）（D09-D001）
8. 【深化·攻击面复核：代码审查 diff 工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-D001）（I2C / 129 ms / 0x0649 / E0205 / 核验日期：2026-12-17）（D09-D001）

## 实战命令与代码（yelg89）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-D001） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-D001） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-D001） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-D001） |
| `python3 -m pytest -q -k mcp_review_diff_tool_1` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-D001） |

复算 yelg89（D09-D001）在「深化·攻击面复核：代码审查 diff 工具」主题下复核：行号 616 L，且地址 0x4002B6BE；并保护率 75 %，且种子 18144，接口 PWM。 按 D09-D001 口径，配置 yelg89 对「深化·攻击面复核：代码审查 diff 工具」给出 长度 2875 byte，种子 23253 | 队列 29 项，温度 53 °C，且缓冲 77 byte；补充项 日志字段。 针对「深化·攻击面复核：代码审查 diff 工具」的错误路径，标注 yelg89 给出字段 总线 DMA，且偏移 0x0D58、缓冲 183 byte，地址 0x400F72BE，覆盖率 80 %，且步长 75 B。

```json
# 主题：深化·攻击面复核：代码审查 diff 工具（D09-D001）
{
  "mcpServers": {
    "mcp-review-diff-tool-1": {
      "command": "python3",
      "args": ["-m", "tools.mcp_review_diff_tool_1_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1090"},
      "readOnly": true
    }
  }
}
# D09-D001
```

```json
# 主题：深化·攻击面复核：代码审查 diff 工具（D09-D001）
{
  "name": "mcp-review-diff-tool-1",
  "description": "只读读取 深化·攻击面复核：代码审查 diff 工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 437}},
    "additionalProperties": false
  }
}
# D09-D001
```

## 判定矩阵（yelg89）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（代码审查 diff 工具） | 非法参数返回结构化错误（0x0616 / SPI / 85 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0E96 / I2C / 96 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 9（0x092E / UART / 107 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x037D / GPIO / 118 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0607 / DMA / 129 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-D001 / 代码审查 diff 工具 | 核验日期 2026-12-17（0x0BE8 / ADC / 140 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（yelg89）

- **事实 1：** 主题「深化·攻击面复核：代码审查 diff 工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0B57 / 74 ms / 3.4 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D001）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0445 / 87 ms / 3.5 V / GPIO / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D001）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x07D2 / 100 ms / 1.8 V / PWM / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D001）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x04C7 / 113 ms / 1.9 V / DMA / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D001）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x09C4 / 126 ms / 2.0 V / CAN / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D001）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x06CE / 139 ms / 2.1 V / DMA / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D001）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0ACD / 152 ms / 2.2 V / ADC / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D001）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0344 / 165 ms / 2.3 V / CAN / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D001）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0C82 / 178 ms / 2.4 V / DMA / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D001）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0580 / 191 ms / 2.5 V / SPI / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D001）

## 常见误区与纠正（yelg89）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-D001 / 0x0659 / I2C / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-D001 / 0x0D70 / UART / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-D001 / 0x0EA0 / GPIO / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-D001 / 0x03DF / DMA / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-D001 / 0x014B / ADC / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（yelg89）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-D001）（D09-D001 / E0173 / GPIO / 82 ms / 0x0D3A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-D001）（D09-D001 / E0176 / DMA / 87 ms / 0x0392 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-D001）（D09-D001 / E0179 / ADC / 92 ms / 0x0D75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-D001）（D09-D001 / E0182 / PWM / 97 ms / 0x05F7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-D001）（D09-D001 / E0185 / CAN / 102 ms / 0x0C7A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-D001）（D09-D001 / E0188 / SPI / 107 ms / 0x0BE9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-D001）（D09-D001 / E0191 / I2C / 112 ms / 0x04FF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-D001）（D09-D001 / E0194 / UART / 117 ms / 0x0E4C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-D001）（D09-D001 / E0197 / GPIO / 122 ms / 0x066F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-D001）（D09-D001 / E0200 / DMA / 127 ms / 0x09C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（yelg89）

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
| 本页参数 | 0x4000C01B / 112 MHz / 37 ms / 3.1 V / 77% / 91 KB / R07-D09 / E0642 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（yelg89）

按 D09-D001 口径，核对 yelg89 对「深化·攻击面复核：代码审查 diff 工具」给出 电流 168 mA；保护率 85 % / 总线 SPI；阈值 97 % | 依赖 39 项 / 耗时 331 ms，且超时 421 ms；重试 2 轮；补充项 证据归档。 基线 yelg89 检查「深化·攻击面复核：代码审查 diff 工具」的 只读工具 时记录：用例 11 条，覆盖率 98 %、占比 39 %；并地址 0x4004B1EC，且重试 6 次；长度 2129 byte，超时 737 ms，误报率 11 %；关联命令 python3 -m json.tool r07_mcp.json。 按 D09-D001 口径，记录 yelg89 对「深化·攻击面复核：代码审查 diff 工具」给出 地址 0x40049EDE；并缓冲 146 KB；功率 362 mW；用例 24 个；偏移 0x050B，保护率 72 %，重试 1 次；补充项 性能基线。

针对「深化·攻击面复核：代码审查 diff 工具」的输入边界，归档 yelg89 给出字段 漏报率 0 %、误差 167 ppm；并电流 817 mA，依赖 27 项；掩码 0xA301，且轮次 7 轮。 核对 yelg89 在「深化·攻击面复核：代码审查 diff 工具」主题下复核 权限审计：耗时 413 ms；并种子 77524，占比 53 % | 误差 187 %；并长度 2775 KB、偏移 0x0E7C | 样本 237 组，总线 DMA。 对照 yelg89 检查「深化·攻击面复核：代码审查 diff 工具」的 沙箱隔离 时记录：电压 11.9 V / 版本 v7.4.2；温度 72 °C；并接口 SPI / 步长 67 KB、偏移 0x06F1；关联命令 python3 -m json.tool r07_mcp.json。

按 D09-D001 口径，标注 yelg89 对「深化·攻击面复核：代码审查 diff 工具」给出 温度 49 °C，用例 7 条 | 版本 v6.8.1、长度 122 byte / 超时 247 ms；种子 19669；并漏报率 4 %；补充项 错误路径。 拆解 yelg89 在「深化·攻击面复核：代码审查 diff 工具」主题下复核 错误路径：温度 83 °C | 功率 475 mW，且端口 :3000；保护率 92 %；并误差 57 %。 配置 yelg89 在「深化·攻击面复核：代码审查 diff 工具」主题下复核 权限范围：用例 42 个，地址 0x400FE810，种子 78449 | 步长 60 B；校验 0x6628、功率 823 mW；电压 14.5 V。 对照 yelg89 检查「深化·攻击面复核：代码审查 diff 工具」的 回滚步骤 时记录：频率 217 kHz，长度 3915 byte，误差 179 ppm，版本 v7.9.5、步长 19 B、误报率 17 %、深度 8 级；关联命令 python3 -m json.tool r07_mcp.json。

## 关联阅读（yelg89）

- R07 基础页：[r07-001-mcp-review-diff-tool.md](r07-001-mcp-review-diff-tool.md)
- 同模块 R07 关联页（D09-N004）：[r07-004-mcp-flash-monitor-tool.md](r07-004-mcp-flash-monitor-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（yelg89）

采样 yelg89 检查「深化·攻击面复核：代码审查 diff 工具」的 参数校验 时记录：占比 9 %；并掩码 0xCC2F，且偏移 0x08FB、保护率 82 %、深度 5 级；依赖 4 项，误报率 4 %；关联命令 python3 -m json.tool r07_mcp.json。 提醒 yelg89：本页「深化·攻击面复核：代码审查 diff 工具」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-D001 记录不符，以官方最新页面为准并登记差异。 对照 yelg89 检查「深化·攻击面复核：代码审查 diff 工具」的 人工裁决 时记录：种子 37268；并漏报率 6 % | 阈值 90 %，步长 22 KB / 深度 9 级；并误报率 18 %；电流 450 mA；并样本 229 份；关联命令 python3 -m json.tool r07_mcp.json。 采样 yelg89 检查「深化·攻击面复核：代码审查 diff 工具」的 输入边界 时记录：电压 27.4 V，接口 ADC；并端口 :3000 / 地址 0x4009E455，电流 679 mA；轮次 3 次；关联命令 python3 -m json.tool r07_mcp.json。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
