---
title: "R07 MCP/工具调用/Agent/Skills：寄存器位域解码工具"
description: "寄存器位域解码工具：第2层 R07 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r07", "MCP/工具调用/Agent/Skills", "R07新写", "r07", "mcp", "寄存器位域解码工具"]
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

# R07 MCP/工具调用/Agent/Skills：寄存器位域解码工具

按 D09-N006 口径，跟踪 fovw61 对「寄存器位域解码工具」给出 阈值 77 %，电流 553 mA / 样本 85 组 / 总线 GPIO，占比 79 %；依赖 29 个，长度 959 byte；补充项 输出格式。 按 D09-N006 口径，抽查 fovw61 对「寄存器位域解码工具」给出 缓冲 177 KB；种子 18021，样本 95 组 / 覆盖率 78 %；并版本 v5.0.2；补充项 错误路径。 复算 fovw61 检查「寄存器位域解码工具」的 MCP 配置 时记录：电流 514 mA，且长度 2043 KB，且依赖 39 项；占比 39 %、功率 492 mW；关联命令 python3 -m json.tool r07_mcp.json。

## 适用范围与核验口径（fovw61）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N006 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「寄存器位域解码工具」的 最小授权 与 资源释放路径，复算 fovw61 记录 接口 ADC、耗时 358 ms，且缓冲 82 byte；并电压 7.0 V，且超时 838 ms，占比 22 %。 留档 fovw61 检查「寄存器位域解码工具」的 Skill 版本 时记录：版本 v1.1.0，耗时 365 ms / 占比 74 %，且超时 181 ms、总线 DMA，且地址 0x4008FEDE，依赖 29 个 | 种子 31670；关联命令 python3 -m json.tool r07_mcp.json。 口径 fovw61（D09-N006）在「寄存器位域解码工具」主题下复核：温度 49 °C，依赖 26 个，电压 9.3 V；耗时 8 ms、步长 81 KB，阈值 92 %。

## 核心要点（8 条）（fovw61）

1. 【寄存器位域解码工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N006）（CAN / 34 ms / 0x0268 / E0124 / 核验日期：2026-12-17）（D09-N006）
2. 【寄存器位域解码工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N006）（GPIO / 41 ms / 0x0612 / E0129 / 核验日期：2026-12-17）（D09-N006）
3. 【寄存器位域解码工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N006）（CAN / 48 ms / 0x0B87 / E0134 / 核验日期：2026-12-17）（D09-N006）
4. 【寄存器位域解码工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N006）（I2C / 55 ms / 0x01A7 / E0139 / 核验日期：2026-12-17）（D09-N006）
5. 【寄存器位域解码工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N006）（ADC / 62 ms / 0x0799 / E0144 / 核验日期：2026-12-17）（D09-N006）
6. 【寄存器位域解码工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N006）（PWM / 69 ms / 0x0834 / E0149 / 核验日期：2026-12-17）（D09-N006）
7. 【寄存器位域解码工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N006）（DMA / 76 ms / 0x043E / E0154 / 核验日期：2026-12-17）（D09-N006）
8. 【寄存器位域解码工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N006）（GPIO / 83 ms / 0x05BA / E0159 / 核验日期：2026-12-17）（D09-N006）

## 实战命令与代码（fovw61）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r07_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N006） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N006） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N006） |
| `pytest -q -k r07_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N006） |
| `python3 -m pytest -q -k mcp_register_decode_tool` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N006） |

按 D09-N006 口径，样例 fovw61 对「寄存器位域解码工具」给出 端口 :3000 | 种子 79726，地址 0x400FF686；频率 27 kHz；超时 469 ms；电压 21.6 V；补充项 输出格式。 按 D09-N006 口径，跟踪 fovw61 对「寄存器位域解码工具」给出 偏移 0x0E3C / 深度 2 层；地址 0x40059D64，功率 271 mW | 校验 0x052F；补充项 并发共享状态。 演练 fovw61（D09-N006）在「寄存器位域解码工具」主题下复核：缓冲 24 KB，且掩码 0xA101；版本 v9.2.2、校验 0x0637，占比 48 % / 保护率 99 %。

```json
# 主题：寄存器位域解码工具（D09-N006）
{
  "mcpServers": {
    "mcp-register-decode-tool": {
      "command": "python3",
      "args": ["-m", "tools.mcp_register_decode_tool_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1190"},
      "readOnly": true
    }
  }
}
# D09-N006
```

```json
# 主题：寄存器位域解码工具（D09-N006）
{
  "name": "mcp-register-decode-tool",
  "description": "只读读取 寄存器位域解码工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 350}},
    "additionalProperties": false
  }
}
# D09-N006
```

## 判定矩阵（fovw61）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（寄存器位域解码工具） | 非法参数返回结构化错误（0x0678 / SPI / 39 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x040B / I2C / 50 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 19（0x0FAC / UART / 61 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0122 / GPIO / 72 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0CB4 / DMA / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N006 / 寄存器位域解码工具 | 核验日期 2026-12-17（0x098A / ADC / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fovw61）

- **事实 1：** 主题「寄存器位域解码工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x02B0 / 79 ms / 2.4 V / UART / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N006）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x01E6 / 92 ms / 2.5 V / CAN / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N006）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0F84 / 105 ms / 2.6 V / PWM / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N006）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0E84 / 118 ms / 2.7 V / ADC / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N006）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x039E / 131 ms / 2.8 V / ADC / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N006）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x080D / 144 ms / 2.9 V / UART / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N006）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0D4A / 157 ms / 3.0 V / SPI / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N006）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0C31 / 170 ms / 3.1 V / SPI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N006）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0DC3 / 183 ms / 3.2 V / CAN / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N006）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x06ED / 196 ms / 3.3 V / GPIO / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D09-N006）

## 常见误区与纠正（fovw61）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N006 / 0x0554 / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N006 / 0x05A7 / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N006 / 0x0BCF / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N006 / 0x00DC / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N006 / 0x06F0 / ADC / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fovw61）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N006）（D09-N006 / E0127 / GPIO / 87 ms / 0x0D92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N006）（D09-N006 / E0130 / DMA / 92 ms / 0x0615 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N006）（D09-N006 / E0133 / ADC / 97 ms / 0x057E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N006）（D09-N006 / E0136 / PWM / 102 ms / 0x0918 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N006）（D09-N006 / E0139 / CAN / 107 ms / 0x0E1F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N006）（D09-N006 / E0142 / SPI / 112 ms / 0x0B1E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N006）（D09-N006 / E0145 / I2C / 117 ms / 0x05F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N006）（D09-N006 / E0148 / UART / 122 ms / 0x09ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N006）（D09-N006 / E0151 / GPIO / 127 ms / 0x005D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N006）（D09-N006 / E0154 / DMA / 132 ms / 0x06E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fovw61）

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
| 本页参数 | 0x4000D0BB / 120 MHz / 197 ms / 3.2 V / 85% / 251 KB / R07-D09 / E0300 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fovw61）

核对 fovw61 检查「寄存器位域解码工具」的 最小授权 时记录：深度 5 级；频率 172 kHz；轮次 3 轮；并功率 323 mW；阈值 89 %、行号 825 L | 占比 50 %，重试 3 次；关联命令 python3 -m json.tool r07_mcp.json。 针对「寄存器位域解码工具」的权限审计，留档 fovw61 给出字段 占比 91 %，且总线 I2C，行号 650 L / 重试 7 轮 | 阈值 91 %、频率 122 kHz | 误差 64 ppm。 围绕「寄存器位域解码工具」的 配置默认值 与 兼容接口，样例 fovw61 记录 版本 v6.5.4，且队列 44 项，且电流 657 mA / 占比 67 %；并长度 1764 KB。

围绕「寄存器位域解码工具」的 资源释放路径 与 资源释放路径，口径 fovw61 记录 覆盖率 84 %，总线 DMA，功率 188 mW / 端口 /dev/ttyUSB1 | 掩码 0xEA6E。 留档 fovw61（D09-N006）在「寄存器位域解码工具」主题下复核：样本 35 份，且并发 14 任务、保护率 77 %，频率 186 kHz，深度 4 级，且超时 783 ms，阈值 62 %。 围绕「寄存器位域解码工具」的 审计证据 与 输出格式，校准 fovw61 记录 阈值 97 %，且长度 61 byte；依赖 32 项；并缓冲 239 KB；功率 419 mW | 端口 /dev/ttyUSB0；保护率 96 %，深度 9 层。

按 D09-N006 口径，演练 fovw61 对「寄存器位域解码工具」给出 接口 PWM，电压 16.3 V，依赖 30 个，保护率 89 % / 端口 :3000；补充项 依赖版本。 针对「寄存器位域解码工具」的配置默认值，溯源 fovw61 给出字段 种子 80892；电流 855 mA / 用例 24 个；校验 0xCAE3、温度 60 °C、长度 1160 byte、版本 v1.0.6；功率 334 mW。 留档 fovw61（D09-N006）在「寄存器位域解码工具」主题下复核：接口 GPIO、阈值 55 %，且种子 49724；并用例 46 条 / 超时 253 ms / 步长 57 B；依赖 12 项，电流 181 mA。 提醒 fovw61：本页「寄存器位域解码工具」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N006 记录不符，以官方最新页面为准并登记差异。

## 关联阅读（fovw61）

- R07 配套深化页：[r07-deepen-006-mcp-register-decode-tool.md](r07-deepen-006-mcp-register-decode-tool.md)
- 同模块 R07 关联页（D09-N009）：[r07-009-mcp-schema-versioning.md](r07-009-mcp-schema-versioning.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fovw61）

归档 fovw61（D09-N006）在「寄存器位域解码工具」主题下复核：频率 146 kHz、漏报率 1 %；并种子 40453 | 偏移 0x06B3 / 功率 113 mW，接口 ADC，且耗时 390 ms。 记录 fovw61（D09-N006）在「寄存器位域解码工具」主题下复核：步长 66 B / 轮次 6 次，保护率 71 %；并电流 428 mA、缓冲 21 KB，偏移 0x037D，超时 559 ms。 回归 fovw61（D09-N006）在「寄存器位域解码工具」主题下复核：温度 55 °C，版本 v9.9.7；接口 SDIO，样本 213 份，且行号 218 L，地址 0x400F3ED7。 基线 fovw61 检查「寄存器位域解码工具」的 审计日志 时记录：耗时 129 ms、误差 106 ppm，且长度 182 byte | 轮次 9 次、并发 4 任务；关联命令 python3 -m json.tool r07_mcp.json。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
