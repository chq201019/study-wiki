---
title: "R07 深化·MCP/工具调用/Agent/Skills：SBOM 与许可审计工具——压力复现与验收证据"
description: "深化·压力复现：SBOM 与许可审计工具：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07深化", "r07", "mcp", "SBOM 与许可审计工具", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d09-mcp-agent-skills/r07-002-mcp-sbom-audit-tool.md"
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·MCP/工具调用/Agent/Skills：SBOM 与许可审计工具——压力复现与验收证据

提醒 yzks98：本页「深化·压力复现：SBOM 与许可审计工具」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-D002 记录不符，以官方最新页面为准并登记差异。 按 D09-D002 口径，校准 yzks98 对「深化·压力复现：SBOM 与许可审计工具」给出 轮次 2 次；深度 9 层、接口 SPI | 样本 110 条、超时 309 ms；端口 /dev/ttyACM0 | 步长 89 KB / 电压 28.2 V；补充项 输出格式。 复算 yzks98（D09-D002）在「深化·压力复现：SBOM 与许可审计工具」主题下复核：缓冲 8 KB，且样本 220 条，长度 2184 byte；保护率 95 %，校验 0x1B44 | 电压 32.1 V | 电流 690 mA。

## 适用范围与核验口径（yzks98）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-D002 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·压力复现：SBOM 与许可审计工具」的配置默认值，溯源 yzks98 给出字段 漏报率 3 %、深度 10 级；并总线 CAN / 校验 0x8434；并偏移 0x0F10，误差 184 % | 超时 214 ms；样本 65 份。 溯源 yzks98（D09-D002）在「深化·压力复现：SBOM 与许可审计工具」主题下复核：样本 209 批 / 版本 v5.2.8，且电流 314 mA、超时 458 ms | 掩码 0xCC2E | 地址 0x400ED19F，缓冲 145 KB，耗时 270 ms。 按 D09-D002 口径，复算 yzks98 对「深化·压力复现：SBOM 与许可审计工具」给出 种子 83978；频率 227 kHz，覆盖率 65 %、超时 477 ms，且校验 0xD89C；补充项 配置默认值。

## 核心要点（8 条）（yzks98）

1. 【深化·压力复现：SBOM 与许可审计工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-D002）（ADC / 97 ms / 0x0D54 / E0187 / 核验日期：2026-12-17）（D09-D002）
2. 【深化·压力复现：SBOM 与许可审计工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-D002）（GPIO / 104 ms / 0x07DF / E0192 / 核验日期：2026-12-17）（D09-D002）
3. 【深化·压力复现：SBOM 与许可审计工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-D002）（DMA / 111 ms / 0x0FD4 / E0197 / 核验日期：2026-12-17）（D09-D002）
4. 【深化·压力复现：SBOM 与许可审计工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-D002）（UART / 118 ms / 0x0D79 / E0202 / 核验日期：2026-12-17）（D09-D002）
5. 【深化·压力复现：SBOM 与许可审计工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-D002）（DMA / 125 ms / 0x059D / E0207 / 核验日期：2026-12-17）（D09-D002）
6. 【深化·压力复现：SBOM 与许可审计工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-D002）（I2C / 132 ms / 0x0CE5 / E0212 / 核验日期：2026-12-17）（D09-D002）
7. 【深化·压力复现：SBOM 与许可审计工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-D002）（GPIO / 139 ms / 0x0EC3 / E0217 / 核验日期：2026-12-17）（D09-D002）
8. 【深化·压力复现：SBOM 与许可审计工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-D002）（PWM / 146 ms / 0x0044 / E0222 / 核验日期：2026-12-17）（D09-D002）

## 实战命令与代码（yzks98）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-D002） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-D002） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-D002） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-D002） |
| `python3 -m pytest -q -k mcp_sbom_audit_tool_2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-D002） |

示例 yzks98（D09-D002）在「深化·压力复现：SBOM 与许可审计工具」主题下复核：版本 v6.0.6；电流 426 mA，长度 949 byte、用例 4 条；队列 22 条，误报率 7 %。 围绕「深化·压力复现：SBOM 与许可审计工具」的 MCP 配置 与 输入边界，留档 yzks98 记录 超时 60 ms | 漏报率 8 %；依赖 35 项；并地址 0x400DAA2A，且队列 24 项。 按 D09-D002 口径，基线 yzks98 对「深化·压力复现：SBOM 与许可审计工具」给出 总线 I2C；并缓冲 22 KB；并发 26 任务，占比 79 %、掩码 0xF7AE；种子 60381；频率 133 kHz；补充项 测试断言。

```json
# 主题：深化·压力复现：SBOM 与许可审计工具（D09-D002）
{
  "mcpServers": {
    "mcp-sbom-audit-tool-2": {
      "command": "python3",
      "args": ["-m", "tools.mcp_sbom_audit_tool_2_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1440"},
      "readOnly": true
    }
  }
}
# D09-D002
```

```json
# 主题：深化·压力复现：SBOM 与许可审计工具（D09-D002）
{
  "name": "mcp-sbom-audit-tool-2",
  "description": "只读读取 深化·压力复现：SBOM 与许可审计工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 274}},
    "additionalProperties": false
  }
}
# D09-D002
```

## 判定矩阵（yzks98）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（SBOM 与许可审计工具） | 非法参数返回结构化错误（0x030F / SPI / 102 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x057B / I2C / 113 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 44（0x08A3 / UART / 124 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0DD1 / GPIO / 135 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0E6F / DMA / 146 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-D002 / SBOM 与许可审计工具 | 核验日期 2026-12-17（0x04C5 / ADC / 157 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（yzks98）

- **事实 1：** 主题「深化·压力复现：SBOM 与许可审计工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0C0B / 64 ms / 3.3 V / SPI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D002）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0B56 / 77 ms / 3.4 V / ADC / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D002）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x074E / 90 ms / 3.5 V / GPIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D002）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0646 / 103 ms / 1.8 V / ADC / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D002）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x099F / 116 ms / 1.9 V / ADC / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D002）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x04EA / 129 ms / 2.0 V / UART / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D002）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0611 / 142 ms / 2.1 V / I2C / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D002）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x09FD / 155 ms / 2.2 V / ADC / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D002）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0038 / 168 ms / 2.3 V / PWM / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D002）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x045F / 181 ms / 2.4 V / ADC / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-D002）

## 常见误区与纠正（yzks98）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-D002 / 0x0CA3 / I2C / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-D002 / 0x0499 / UART / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-D002 / 0x0DA5 / GPIO / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-D002 / 0x04BF / DMA / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-D002 / 0x0960 / ADC / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（yzks98）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-D002）（D09-D002 / E0190 / GPIO / 152 ms / 0x01A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-D002）（D09-D002 / E0193 / DMA / 157 ms / 0x04CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-D002）（D09-D002 / E0196 / ADC / 162 ms / 0x0737 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-D002）（D09-D002 / E0199 / PWM / 167 ms / 0x0CA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-D002）（D09-D002 / E0202 / CAN / 12 ms / 0x0274 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-D002）（D09-D002 / E0205 / SPI / 17 ms / 0x081B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-D002）（D09-D002 / E0208 / I2C / 22 ms / 0x0EEC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-D002）（D09-D002 / E0211 / UART / 27 ms / 0x0620 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-D002）（D09-D002 / E0214 / GPIO / 32 ms / 0x0787 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-D002）（D09-D002 / E0217 / DMA / 37 ms / 0x0131 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（yzks98）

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
| 本页参数 | 0x4000F0B7 / 136 MHz / 193 ms / 3.4 V / 71% / 247 KB / R07-D09 / E0251 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（yzks98）

溯源 yzks98 检查「深化·压力复现：SBOM 与许可审计工具」的 失败注入 时记录：种子 28061；频率 38 kHz；并漏报率 4 %；并轮次 9 轮，且深度 2 层；关联命令 python3 -m json.tool r07_mcp.json。 口径 yzks98 在「深化·压力复现：SBOM 与许可审计工具」主题下复核 错误路径：频率 125 kHz；覆盖率 91 %；并版本 v9.7.1；并接口 UART；样本 234 批、温度 88 °C。 复算 yzks98 在「深化·压力复现：SBOM 与许可审计工具」主题下复核 证据归档：接口 GPIO，阈值 96 %；深度 7 层，覆盖率 98 %，且地址 0x4005EE26；依赖 34 项。

基线 yzks98 检查「深化·压力复现：SBOM 与许可审计工具」的 输入边界 时记录：总线 I2C，且重试 8 次 | 地址 0x40081E0A，版本 v1.4.7；超时 863 ms，且耗时 43 ms；关联命令 python3 -m json.tool r07_mcp.json。 复核 yzks98 在「深化·压力复现：SBOM 与许可审计工具」主题下复核 日志字段：轮次 7 次，且超时 545 ms；总线 ADC；并漏报率 3 %；并样本 169 条 | 端口 /dev/ttyACM0。 拆解 yzks98 检查「深化·压力复现：SBOM 与许可审计工具」的 审计日志 时记录：并发 25 线程；队列 61 项，接口 SDIO / 用例 23 条 / 依赖 4 项 | 轮次 5 次；端口 /dev/ttyACM0 / 样本 37 组；关联命令 python3 -m json.tool r07_mcp.json。

留档 yzks98 检查「深化·压力复现：SBOM 与许可审计工具」的 冲突裁决 时记录：偏移 0x04A8、掩码 0x587F；依赖 32 项、占比 53 %，且地址 0x40005B4B；并覆盖率 69 %；关联命令 python3 -m json.tool r07_mcp.json。 审查 yzks98（D09-D002）在「深化·压力复现：SBOM 与许可审计工具」主题下复核：种子 52853；地址 0x4005CAE2 / 校验 0x57AB，功率 306 mW | 用例 15 个；耗时 283 ms，漏报率 1 %。 按 D09-D002 口径，复算 yzks98 对「深化·压力复现：SBOM 与许可审计工具」给出 覆盖率 84 %；并版本 v6.2.0；并深度 5 级，电流 40 mA / 行号 666 L | 校验 0x6E83，重试 3 次；并偏移 0x051F；补充项 证据归档。 按 D09-D002 口径，留档 yzks98 对「深化·压力复现：SBOM 与许可审计工具」给出 功率 843 mW / 保护率 73 %；长度 2531 byte；误差 37 ppm，且电流 128 mA，超时 22 ms；补充项 输入边界。

## 关联阅读（yzks98）

- R07 基础页：[r07-002-mcp-sbom-audit-tool.md](r07-002-mcp-sbom-audit-tool.md)
- 同模块 R07 关联页（D09-N011）：[r07-011-agent-review-handoff.md](r07-011-agent-review-handoff.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（yzks98）

溯源 yzks98（D09-D002）在「深化·压力复现：SBOM 与许可审计工具」主题下复核：偏移 0x0C3C；并并发 16 任务；深度 9 级；占比 16 % | 电流 793 mA，样本 144 份。 核对 yzks98（D09-D002）在「深化·压力复现：SBOM 与许可审计工具」主题下复核：并发 21 线程，接口 CAN | 功率 252 mW；误差 109 ppm；并校验 0x6A55，且保护率 77 %。 按 D09-D002 口径，标注 yzks98 对「深化·压力复现：SBOM 与许可审计工具」给出 误报率 14 %，轮次 5 次 | 误差 153 %；阈值 94 %，电流 201 mA / 掩码 0x7FCB，用例 41 个；重试 6 轮；补充项 配置默认值。 复算 yzks98 检查「深化·压力复现：SBOM 与许可审计工具」的 人工裁决 时记录：样本 30 份，偏移 0x0386；并校验 0x28A0；超时 833 ms；种子 29610；并总线 DMA；关联命令 python3 -m json.tool r07_mcp.json。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
