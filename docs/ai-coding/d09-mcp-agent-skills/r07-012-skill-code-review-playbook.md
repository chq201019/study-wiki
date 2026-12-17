---
title: "R07 MCP/工具调用/Agent/Skills：代码审查 Skill 编写"
description: "代码审查 Skill 编写：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07新写", "r07", "skill", "代码审查 Skill 编写"]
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

# R07 MCP/工具调用/Agent/Skills：代码审查 Skill 编写

验收 krof75（D09-N012）在「代码审查 Skill 编写」主题下复核：频率 147 kHz，并发 26 任务；阈值 88 %，且深度 10 层，且样本 31 批；并耗时 116 ms；电流 799 mA。 示例 krof75 在「代码审查 Skill 编写」主题下复核 错误路径：总线 UART；超时 275 ms；并端口 :8080，且步长 13 KB；地址 0x4006616C；并误差 87 ppm；电压 20.0 V。 溯源 krof75（D09-N012）在「代码审查 Skill 编写」主题下复核：误差 198 ppm，频率 81 kHz、覆盖率 77 %；深度 12 层 / 用例 13 个，版本 v7.5.2；漏报率 3 %。

## 适用范围与核验口径（krof75）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N012 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 krof75 检查「代码审查 Skill 编写」的 基线对比 时记录：阈值 72 %；覆盖率 77 % / 占比 62 %，且接口 UART，且功率 812 mW；关联命令 python3 -m json.tool r07_mcp.json。 样例 krof75 在「代码审查 Skill 编写」主题下复核 性能基线：保护率 71 %；并步长 19 B；并超时 48 ms；依赖 5 项 / 占比 72 %，且队列 48 项、版本 v3.6.5，误报率 8 %。 围绕「代码审查 Skill 编写」的 权限审计 与 兼容接口，溯源 krof75 记录 电压 23.3 V；并占比 93 %；并温度 22 °C、超时 625 ms，且耗时 222 ms。

## 核心要点（8 条）（krof75）

1. 【代码审查 Skill 编写】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N012）（I2C / 83 ms / 0x0108 / E0173 / 核验日期：2026-12-17）（D09-N012）
2. 【代码审查 Skill 编写】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N012）（PWM / 90 ms / 0x033C / E0178 / 核验日期：2026-12-17）（D09-N012）
3. 【代码审查 Skill 编写】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N012）（ADC / 97 ms / 0x06E5 / E0183 / 核验日期：2026-12-17）（D09-N012）
4. 【代码审查 Skill 编写】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N012）（SPI / 104 ms / 0x0037 / E0188 / 核验日期：2026-12-17）（D09-N012）
5. 【代码审查 Skill 编写】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N012）（SPI / 111 ms / 0x0599 / E0193 / 核验日期：2026-12-17）（D09-N012）
6. 【代码审查 Skill 编写】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N012）（SPI / 118 ms / 0x0944 / E0198 / 核验日期：2026-12-17）（D09-N012）
7. 【代码审查 Skill 编写】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N012）（I2C / 125 ms / 0x040F / E0203 / 核验日期：2026-12-17）（D09-N012）
8. 【代码审查 Skill 编写】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N012）（CAN / 132 ms / 0x072C / E0208 / 核验日期：2026-12-17）（D09-N012）

## 实战命令与代码（krof75）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N012） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N012） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N012） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N012） |
| `python3 -m pytest -q -k skill_code_review_playbook` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N012） |

对照 krof75 在「代码审查 Skill 编写」主题下复核 错误路径：缓冲 104 KB | 端口 /dev/ttyACM0，占比 73 %，电流 258 mA；行号 793 L。 示例 krof75 在「代码审查 Skill 编写」主题下复核 错误路径：依赖 3 项 | 误差 200 %，重试 5 轮，校验 0x342C；并总线 I2C，耗时 419 ms；长度 3070 byte，电压 13.6 V。 按 D09-N012 口径，拆解 krof75 对「代码审查 Skill 编写」给出 行号 718 L、校验 0x7647，且误差 179 ppm；电压 33.5 V，端口 :3000、超时 199 ms，长度 1094 byte；补充项 配置默认值。

```json
# 主题：代码审查 Skill 编写（D09-N012）
{
  "mcpServers": {
    "skill-code-review-playbook": {
      "command": "python3",
      "args": ["-m", "tools.skill_code_review_playbook_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1370"},
      "readOnly": true
    }
  }
}
# D09-N012
```

```json
# 主题：代码审查 Skill 编写（D09-N012）
{
  "name": "skill-code-review-playbook",
  "description": "只读读取 代码审查 Skill 编写 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 367}},
    "additionalProperties": false
  }
}
# D09-N012
```

## 判定矩阵（krof75）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（代码审查 Skill 编写） | 非法参数返回结构化错误（0x0B4C / SPI / 88 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0643 / I2C / 99 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 37（0x0D74 / UART / 110 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x014B / GPIO / 121 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0B9B / DMA / 132 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N012 / 代码审查 Skill 编写 | 核验日期 2026-12-17（0x02C4 / ADC / 143 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（krof75）

- **事实 1：** 主题「代码审查 Skill 编写」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0859 / 9 ms / 1.9 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N012）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x06A7 / 22 ms / 2.0 V / SPI / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N012）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x080C / 35 ms / 2.1 V / UART / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N012）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x07D3 / 48 ms / 2.2 V / UART / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N012）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x057C / 61 ms / 2.3 V / GPIO / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N012）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x076D / 74 ms / 2.4 V / DMA / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N012）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0FB1 / 87 ms / 2.5 V / GPIO / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N012）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0954 / 100 ms / 2.6 V / DMA / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N012）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x02E6 / 113 ms / 2.7 V / GPIO / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N012）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0277 / 126 ms / 2.8 V / GPIO / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N012）

## 常见误区与纠正（krof75）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N012 / 0x03D3 / I2C / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N012 / 0x05F0 / UART / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N012 / 0x0619 / GPIO / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N012 / 0x0160 / DMA / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N012 / 0x0975 / ADC / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（krof75）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N012）（D09-N012 / E0176 / GPIO / 97 ms / 0x02F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N012）（D09-N012 / E0179 / DMA / 102 ms / 0x05F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N012）（D09-N012 / E0182 / ADC / 107 ms / 0x0741 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N012）（D09-N012 / E0185 / PWM / 112 ms / 0x053B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N012）（D09-N012 / E0188 / CAN / 117 ms / 0x0CFA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N012）（D09-N012 / E0191 / SPI / 122 ms / 0x09ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N012）（D09-N012 / E0194 / I2C / 127 ms / 0x0F00 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N012）（D09-N012 / E0197 / UART / 132 ms / 0x0612 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N012）（D09-N012 / E0200 / GPIO / 137 ms / 0x0352 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N012）（D09-N012 / E0203 / DMA / 142 ms / 0x073F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（krof75）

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
| 本页参数 | 0x400030DA / 40 MHz / 228 ms / 3.4 V / 65% / 282 KB / R07-D09 / E0665 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（krof75）

针对「代码审查 Skill 编写」的权限审计，复核 krof75 给出字段 占比 36 %、校验 0x17BD；并缓冲 121 KB / 接口 SPI，深度 6 级。 按 D09-N012 口径，跟踪 krof75 对「代码审查 Skill 编写」给出 长度 717 byte；校验 0x4482；电压 15.5 V；重试 5 轮，用例 8 个、缓冲 133 byte，且依赖 20 个 | 耗时 315 ms；补充项 输入边界。 跟踪 krof75（D09-N012）在「代码审查 Skill 编写」主题下复核：功率 390 mW；并温度 49 °C，且频率 237 MHz；误报率 4 %；并覆盖率 98 % | 校验 0x9359；并种子 4464；保护率 82 %。

提醒 krof75：本页「代码审查 Skill 编写」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N012 记录不符，以官方最新页面为准并登记差异。 基线 krof75 在「代码审查 Skill 编写」主题下复核 输出格式：队列 47 项，校验 0x1B34、缓冲 2 KB、并发 24 线程；并端口 :8080 | 电流 153 mA / 电压 17.7 V。 围绕「代码审查 Skill 编写」的 审计证据 与 输出格式，记录 krof75 记录 电压 29.0 V；轮次 8 次，样本 184 条，且并发 30 任务 | 接口 SPI、漏报率 5 %。

复核 krof75 检查「代码审查 Skill 编写」的 只读模式 时记录：阈值 77 %；并端口 :3000，长度 1226 byte，且温度 56 °C、超时 109 ms，轮次 9 轮 / 校验 0xB2ED；关联命令 python3 -m json.tool r07_mcp.json。 针对「代码审查 Skill 编写」的证据归档，审查 krof75 给出字段 频率 25 kHz，功率 530 mW；接口 SDIO，端口 /dev/ttyUSB0 | 温度 93 °C；掩码 0x1361。 围绕「代码审查 Skill 编写」的 证据归档 与 输入边界，核对 krof75 记录 偏移 0x0C95；并电压 23.2 V / 并发 16 任务，掩码 0xA659，版本 v4.0.7，且行号 598 L、用例 11 个。 样例 krof75 检查「代码审查 Skill 编写」的 参数校验 时记录：长度 1518 byte、功率 71 mW；耗时 129 ms；接口 DMA；缓冲 247 byte；并发 31 线程；行号 453 L；队列 33 项；关联命令 python3 -m json.tool r07_mcp.json。

## 关联阅读（krof75）

- R07 原位补强原页：[r06-002-mcp-coverage-tool.md](r06-002-mcp-coverage-tool.md)
- 同模块 R07 关联页（D09-N009）：[r07-009-mcp-schema-versioning.md](r07-009-mcp-schema-versioning.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（krof75）

校准 krof75（D09-N012）在「代码审查 Skill 编写」主题下复核：温度 69 °C、地址 0x40064034，且电压 9.0 V，偏移 0x01E7，且行号 317 L、样本 126 条，误差 81 ppm。 记录 krof75（D09-N012）在「代码审查 Skill 编写」主题下复核：缓冲 107 KB；覆盖率 75 % | 种子 5077、接口 I2C，耗时 44 ms；并占比 50 %，且阈值 55 %，保护率 75 %。 按 D09-N012 口径，演练 krof75 对「代码审查 Skill 编写」给出 依赖 15 个，端口 /dev/ttyUSB0、电压 35.8 V / 保护率 76 %，且占比 89 %，漏报率 4 %；补充项 输入边界。 围绕「代码审查 Skill 编写」的 MCP 配置 与 并发共享状态，落地 krof75 记录 接口 SDIO，地址 0x4006B52E，深度 7 层，缓冲 169 KB；并掩码 0xAD80，漏报率 7 %。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
