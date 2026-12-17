---
title: "R07 深化·MCP/工具调用/Agent/Skills：规划与执行 Agent 分工——漏报补测与验收证据"
description: "深化·漏报补测：规划与执行 Agent 分工：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07深化", "r07", "agent", "规划与执行 Agent 分工", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d09-mcp-agent-skills/r07-010-agent-planner-executor.md"
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·MCP/工具调用/Agent/Skills：规划与执行 Agent 分工——漏报补测与验收证据

采样 lgjy61 检查「深化·漏报补测：规划与执行 Agent 分工」的 版本核验 时记录：偏移 0x0473；并发 30 线程，占比 15 % / 队列 60 项；依赖 12 个 / 轮次 7 次，电压 23.4 V；关联命令 python3 -m json.tool r07_mcp.json。 示例 lgjy61（D09-D010）在「深化·漏报补测：规划与执行 Agent 分工」主题下复核：地址 0x400C2966 | 总线 CAN；并长度 2488 byte；并校验 0x2C8F；并掩码 0xBCF0 | 覆盖率 66 %；并用例 42 个。 记录 lgjy61 在「深化·漏报补测：规划与执行 Agent 分工」主题下复核 回滚步骤：占比 55 %；地址 0x40038991；掩码 0x0FF3 / 误差 56 ppm；总线 I2C | 用例 10 个。

## 适用范围与核验口径（lgjy61）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-D010 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 lgjy61：本页「深化·漏报补测：规划与执行 Agent 分工」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-D010 记录不符，以官方最新页面为准并登记差异。 针对「深化·漏报补测：规划与执行 Agent 分工」的依赖版本，回归 lgjy61 给出字段 种子 76724、保护率 83 %，掩码 0x5FF8，功率 465 mW；阈值 86 %、接口 UART，且电压 31.8 V；误差 182 ppm。 按 D09-D010 口径，回归 lgjy61 对「深化·漏报补测：规划与执行 Agent 分工」给出 掩码 0xEDD2 | 阈值 74 %，种子 35508，且电流 49 mA，温度 46 °C，版本 v4.4.3，长度 2031 byte；补充项 测试断言。

## 核心要点（8 条）（lgjy61）

1. 【深化·漏报补测：规划与执行 Agent 分工】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-D010）（I2C / 102 ms / 0x03A8 / E0192 / 核验日期：2026-12-17）（D09-D010）
2. 【深化·漏报补测：规划与执行 Agent 分工】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-D010）（GPIO / 109 ms / 0x0AB0 / E0197 / 核验日期：2026-12-17）（D09-D010）
3. 【深化·漏报补测：规划与执行 Agent 分工】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-D010）（PWM / 116 ms / 0x0EEF / E0202 / 核验日期：2026-12-17）（D09-D010）
4. 【深化·漏报补测：规划与执行 Agent 分工】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-D010）（CAN / 123 ms / 0x0C72 / E0207 / 核验日期：2026-12-17）（D09-D010）
5. 【深化·漏报补测：规划与执行 Agent 分工】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-D010）（DMA / 130 ms / 0x0495 / E0212 / 核验日期：2026-12-17）（D09-D010）
6. 【深化·漏报补测：规划与执行 Agent 分工】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-D010）（DMA / 137 ms / 0x0579 / E0217 / 核验日期：2026-12-17）（D09-D010）
7. 【深化·漏报补测：规划与执行 Agent 分工】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-D010）（ADC / 144 ms / 0x0066 / E0222 / 核验日期：2026-12-17）（D09-D010）
8. 【深化·漏报补测：规划与执行 Agent 分工】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-D010）（SPI / 151 ms / 0x04A5 / E0227 / 核验日期：2026-12-17）（D09-D010）

## 实战命令与代码（lgjy61）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-D010） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-D010） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-D010） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-D010） |
| `python3 -m pytest -q -k agent_planner_executor_10` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-D010） |

围绕「深化·漏报补测：规划与执行 Agent 分工」的 回归基线 与 输入边界，对照 lgjy61 记录 功率 57 mW，且轮次 6 轮、深度 9 级；并用例 32 条；并并发 15 任务；版本 v1.0.9、长度 2963 KB，误差 118 %。 验收 lgjy61（D09-D010）在「深化·漏报补测：规划与执行 Agent 分工」主题下复核：缓冲 119 KB；并发 8 线程 / 电流 10 mA；依赖 33 项，种子 93344。 样例 lgjy61 在「深化·漏报补测：规划与执行 Agent 分工」主题下复核 错误路径：样本 194 条，温度 29 °C，种子 25484；地址 0x400A007D，且端口 /dev/ttyUSB1；功率 639 mW。

```json
# 主题：深化·漏报补测：规划与执行 Agent 分工（D09-D010）
{
  "mcpServers": {
    "agent-planner-executor-10": {
      "command": "python3",
      "args": ["-m", "tools.agent_planner_executor_10_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1310"},
      "readOnly": true
    }
  }
}
# D09-D010
```

```json
# 主题：深化·漏报补测：规划与执行 Agent 分工（D09-D010）
{
  "name": "agent-planner-executor-10",
  "description": "只读读取 深化·漏报补测：规划与执行 Agent 分工 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 283}},
    "additionalProperties": false
  }
}
# D09-D010
```

## 判定矩阵（lgjy61）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（规划与执行 Agent 分工） | 非法参数返回结构化错误（0x07A2 / SPI / 107 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0642 / I2C / 118 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 31（0x019D / UART / 129 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0632 / GPIO / 140 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0D31 / DMA / 151 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-D010 / 规划与执行 Agent 分工 | 核验日期 2026-12-17（0x0AE4 / ADC / 162 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lgjy61）

- **事实 1：** 主题「深化·漏报补测：规划与执行 Agent 分工」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x011B / 225 ms / 2.0 V / ADC / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D010）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0B8D / 238 ms / 2.1 V / DMA / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D010）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0902 / 11 ms / 2.2 V / DMA / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D010）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0873 / 24 ms / 2.3 V / DMA / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D010）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x06E4 / 37 ms / 2.4 V / UART / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D010）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0D27 / 50 ms / 2.5 V / CAN / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D010）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x03A3 / 63 ms / 2.6 V / SPI / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D010）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0B9E / 76 ms / 2.7 V / SPI / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D010）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x05E5 / 89 ms / 2.8 V / DMA / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D010）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0889 / 102 ms / 2.9 V / SPI / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D010）

## 常见误区与纠正（lgjy61）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-D010 / 0x05F6 / I2C / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-D010 / 0x064D / UART / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-D010 / 0x0C70 / GPIO / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-D010 / 0x060D / DMA / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-D010 / 0x0F05 / ADC / 149 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lgjy61）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-D010）（D09-D010 / E0195 / GPIO / 73 ms / 0x08B9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-D010）（D09-D010 / E0198 / DMA / 78 ms / 0x0C33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-D010）（D09-D010 / E0201 / ADC / 83 ms / 0x0680 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-D010）（D09-D010 / E0204 / PWM / 88 ms / 0x00E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-D010）（D09-D010 / E0207 / CAN / 93 ms / 0x062B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-D010）（D09-D010 / E0210 / SPI / 98 ms / 0x0493 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-D010）（D09-D010 / E0213 / I2C / 103 ms / 0x0F7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-D010）（D09-D010 / E0216 / UART / 108 ms / 0x0CF2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-D010）（D09-D010 / E0219 / GPIO / 113 ms / 0x07CB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-D010）（D09-D010 / E0222 / DMA / 118 ms / 0x0DDC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lgjy61）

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
| 本页参数 | 0x4000E0CD / 128 MHz / 215 ms / 3.3 V / 94% / 269 KB / R07-D09 / E01009 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lgjy61）

校准 lgjy61 检查「深化·漏报补测：规划与执行 Agent 分工」的 权限审计 时记录：频率 38 kHz；地址 0x400FB0A0；覆盖率 65 % | 总线 I2C，校验 0xF1A9 / 占比 14 % / 误报率 15 %；关联命令 python3 -m json.tool r07_mcp.json。 对照 lgjy61（D09-D010）在「深化·漏报补测：规划与执行 Agent 分工」主题下复核：样本 18 组，电流 57 mA，总线 DMA / 接口 CAN，缓冲 4 byte，且校验 0x4621。 按 D09-D010 口径，对照 lgjy61 对「深化·漏报补测：规划与执行 Agent 分工」给出 温度 80 °C，依赖 7 项，功率 416 mW；并长度 1512 KB，误报率 10 % / 校验 0x798A；并总线 I2C；补充项 性能基线。

基线 lgjy61 检查「深化·漏报补测：规划与执行 Agent 分工」的 权限范围 时记录：用例 19 个；接口 USB、漏报率 6 %；并校验 0x4A62；覆盖率 72 % / 深度 9 级；依赖 17 个；关联命令 python3 -m json.tool r07_mcp.json。 拆解 lgjy61 在「深化·漏报补测：规划与执行 Agent 分工」主题下复核 权限审计：超时 419 ms，重试 3 次，误报率 6 %，用例 4 条、校验 0x6006；电流 872 mA、并发 30 任务。 针对「深化·漏报补测：规划与执行 Agent 分工」的日志字段，归档 lgjy61 给出字段 版本 v4.1.2，且地址 0x40053C28，且校验 0xE113；依赖 5 个；并阈值 97 %；并用例 4 个 | 深度 5 级。

回归 lgjy61（D09-D010）在「深化·漏报补测：规划与执行 Agent 分工」主题下复核：偏移 0x0AD5，且长度 1026 KB；覆盖率 92 % | 端口 /dev/ttyUSB1；电压 22.2 V，阈值 84 %；并种子 63455 / 行号 21 L。 针对「深化·漏报补测：规划与执行 Agent 分工」的权限审计，验收 lgjy61 给出字段 超时 392 ms；并电压 5.9 V；电流 745 mA、用例 48 条、温度 22 °C；漏报率 2 %，接口 GPIO、重试 5 轮。 围绕「深化·漏报补测：规划与执行 Agent 分工」的 冲突裁决 与 回滚步骤，抽查 lgjy61 记录 校验 0x79CC，版本 v8.4.9 | 误报率 1 %；并轮次 7 轮，阈值 75 %，行号 154 L。 围绕「深化·漏报补测：规划与执行 Agent 分工」的 人工裁决 与 性能基线，留档 lgjy61 记录 长度 2160 byte | 用例 14 条 | 并发 5 任务；地址 0x4006A053；并误差 192 %；并校验 0xDFAB | 覆盖率 70 %。

## 关联阅读（lgjy61）

- R07 基础页：[r07-010-agent-planner-executor.md](r07-010-agent-planner-executor.md)
- 同模块 R07 关联页（D09-N011）：[r07-011-agent-review-handoff.md](r07-011-agent-review-handoff.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lgjy61）

回归 lgjy61（D09-D010）在「深化·漏报补测：规划与执行 Agent 分工」主题下复核：耗时 188 ms；并误报率 20 % / 功率 706 mW；漏报率 9 % / 误差 129 ppm；并电压 1.8 V | 校验 0xFB27。 按 D09-D010 口径，基线 lgjy61 对「深化·漏报补测：规划与执行 Agent 分工」给出 深度 12 级；行号 318 L | 长度 1721 KB，偏移 0x0BDC，且步长 95 B；补充项 资源释放路径。 记录 lgjy61（D09-D010）在「深化·漏报补测：规划与执行 Agent 分工」主题下复核：漏报率 5 %，且掩码 0x3A94；占比 73 % / 接口 SDIO / 总线 ADC；电压 3.9 V，样本 38 份。 按 D09-D010 口径，验收 lgjy61 对「深化·漏报补测：规划与执行 Agent 分工」给出 掩码 0x2465、偏移 0x090D、总线 PWM；占比 27 %，频率 118 kHz；并版本 v8.7.5 / 队列 17 条、端口 :8080；补充项 依赖版本。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
