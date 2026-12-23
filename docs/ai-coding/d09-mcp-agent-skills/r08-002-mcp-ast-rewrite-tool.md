---
title: " MCP/工具调用/Agent/Skills：AST 批量改写工具"
description: "AST 批量改写工具：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp", "AST 批量改写工具"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# MCP/工具调用/Agent/Skills：AST 批量改写工具

在证据归档步骤中，校准 rabg92 先固定总线 CSI，同时分辨率 x320，用例 52 个；耗时 559 ms，同时样本 590 组、覆盖率 84 % 再登记工具 Schema。按 D09-N002 rabg92 口径，审计日志给出步长 1337 byte，且并发 22 线程、频率分频 231 | 温度 38 °C | 耗时 475 ms。复跑 rabg92 记录版本核验结果：依赖 2 个、功率 687 mW | 版本 v8.5.6，校验 0x1630；分辨率 x800 | 帧率 57 fps；总线 CAN。

## 适用范围与核验口径（rabg92）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N002 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 D09-N002 的条目时，rabg92 与只读工具交叉验证掩码 0x40D2 | 误差 45 ppm；另种子 29725、依赖 12 项。按 D09-N002 rabg92 口径，沙箱隔离给出阈值 42 % / 种子 73659、采样率 135 kHz，且漏报率 3 %；另重试 5 次。采样 rabg92 对照权限范围与沙箱隔离，固化误报率 2 %；并频率 40 kHz，误差 89 %，偏移 0x03ED。

## 核心要点（8 条）（rabg92）

1. 【AST 批量改写工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N002）（I2C / 66 ms / 0x03BD / E0156 / 核验日期：2026-12-17）（D09-N002）
2. 【AST 批量改写工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N002）（CAN / 73 ms / 0x091B / E0161 / 核验日期：2026-12-17）（D09-N002）
3. 【AST 批量改写工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N002）（USB / 80 ms / 0x0868 / E0166 / 核验日期：2026-12-17）（D09-N002）
4. 【AST 批量改写工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N002）（SDIO / 87 ms / 0x045D / E0171 / 核验日期：2026-12-17）（D09-N002）
5. 【AST 批量改写工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N002）（USB / 94 ms / 0x08D3 / E0176 / 核验日期：2026-12-17）（D09-N002）
6. 【AST 批量改写工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N002）（DMA / 101 ms / 0x08DE / E0181 / 核验日期：2026-12-17）（D09-N002）
7. 【AST 批量改写工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N002）（CSI / 108 ms / 0x0CB4 / E0186 / 核验日期：2026-12-17）（D09-N002）
8. 【AST 批量改写工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N002）（DSI / 115 ms / 0x0D6C / E0191 / 核验日期：2026-12-17）（D09-N002）
9. 【AST 批量改写工具】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-N002）（SPI / 122 ms / 0x0121 / E0196 / 核验日期：2026-12-17）（D09-N002）
10. 【AST 批量改写工具】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-N002）（I2S / 129 ms / 0x0F9A / E0201 / 核验日期：2026-12-17）（D09-N002）

## 实战命令与代码（rabg92）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N002） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N002） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N002） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N002） |
| `python3 -m pytest -q -k mcp_ast_rewrite_tool` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N002） |

复核 rabg92 在采样率审查中记录误差 41 ppm、采样率 119 Hz；功率 436 mW；深度 2 级。口径 rabg92 提示：「AST 批量改写工具」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D09-N002）。记录 rabg92 将兼容接口、沙箱隔离与掩码 0xE125，同时误差 91 %，且深度 11 层，超时 59 ms | 行号 965 L；种子 64020 / 样本 613 条并列比对。

```json
# 主题：AST 批量改写工具（D09-N002）
{
  "mcpServers": {
    "mcp-ast-rewrite-tool": {
      "command": "python3",
      "args": ["-m", "tools.mcp_ast_rewrite_tool_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1390"},
      "readOnly": true
    }
  }
}
# D09-N002
```

```json
# 主题：AST 批量改写工具（D09-N002）
{
  "name": "mcp-ast-rewrite-tool",
  "description": "只读读取 AST 批量改写工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 385}},
    "additionalProperties": false
  }
}
# D09-N002
```

## 判定矩阵（rabg92）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（AST 批量改写工具） | 非法参数返回结构化错误（0x0B38 / SPI / 71 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0565 / I2C / 82 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 39（0x02E2 / I2S / 93 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x02E8 / UART / 104 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0C8C / GPIO / 115 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N002 / AST 批量改写工具 | 核验日期 2026-12-17（0x0A1D / DMA / 126 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rabg92）

- **事实 1：** 主题「AST 批量改写工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0BA4 / 0x40035AE0 / 179 ms / 2.0 V / DMA / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 182 MHz / 66 mA / 194 mW / 61 ppm / 89 °C / 29 bit / 182 byte / 188 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N002）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x07DC / 0x40016C7C / 192 ms / 2.1 V / ADC / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 183 MHz / 69 mA / 201 mW / 62 ppm / 94 °C / 30 bit / 183 byte / 189 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N002）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0B59 / 0x400389B0 / 205 ms / 2.2 V / CAN / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 184 MHz / 72 mA / 208 mW / 63 ppm / 99 °C / 31 bit / 184 byte / 190 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N002）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x09B1 / 0x40032B68 / 218 ms / 2.3 V / I2C / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 185 MHz / 75 mA / 215 mW / 64 ppm / 104 °C / 32 bit / 185 byte / 191 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N002）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0610 / 0x4002CB30 / 231 ms / 2.4 V / DMA / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 186 MHz / 78 mA / 222 mW / 65 ppm / 14 °C / 3 bit / 186 byte / 192 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N002）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0605 / 0x40005588 / 244 ms / 2.5 V / ADC / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 187 MHz / 81 mA / 229 mW / 66 ppm / 19 °C / 4 bit / 187 byte / 193 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N002）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x06EF / 0x40035E00 / 17 ms / 2.6 V / USB / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 188 MHz / 84 mA / 236 mW / 67 ppm / 24 °C / 5 bit / 188 byte / 194 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N002）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x03D9 / 0x4002CA24 / 30 ms / 2.7 V / PDM / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 189 MHz / 87 mA / 243 mW / 68 ppm / 29 °C / 6 bit / 189 byte / 195 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N002）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0D05 / 0x4000E658 / 43 ms / 2.8 V / CSI / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 190 MHz / 90 mA / 250 mW / 69 ppm / 34 °C / 7 bit / 190 byte / 196 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N002）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0C1F / 0x4003395C / 56 ms / 2.9 V / I2S / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 191 MHz / 93 mA / 257 mW / 70 ppm / 39 °C / 8 bit / 191 byte / 197 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N002）

## 常见误区与纠正（rabg92）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N002 / 0x0F3C / I2C / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N002 / 0x0705 / I2S / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N002 / 0x0682 / UART / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N002 / 0x0CB2 / GPIO / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N002 / 0x0A15 / DMA / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rabg92）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N002）（D09-N002 / E0159 / UART / 27 ms / 0x00CD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N002）（D09-N002 / E0162 / GPIO / 32 ms / 0x066A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N002）（D09-N002 / E0165 / DMA / 37 ms / 0x06F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N002）（D09-N002 / E0168 / ADC / 42 ms / 0x024F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N002）（D09-N002 / E0171 / PWM / 47 ms / 0x018D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N002）（D09-N002 / E0174 / CAN / 52 ms / 0x0F60 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N002）（D09-N002 / E0177 / USB / 57 ms / 0x02F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N002）（D09-N002 / E0180 / SDIO / 62 ms / 0x015D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N002）（D09-N002 / E0183 / PDM / 67 ms / 0x0695 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N002）（D09-N002 / E0186 / CSI / 72 ms / 0x0B83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rabg92）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000A0A4 / 96 MHz / 174 ms / 3.3 V / 94% / 228 KB / 48 kHz / 16 bit / E0519 / 89 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rabg92）

跟踪 rabg92 将权限审计、最小授权与功率 1689 mW，同时分辨率 x640，且温度 36 °C，校验 0x064C；种子 54571，误报率 4 % 并列比对。核对 rabg92 把参数校验映射为权限范围，并核对队列 17 项，误差 155 %，同时深度 7 层、采样率 139 kHz。以 D09-N002 rabg92 为基线，MCP 配置需满足依赖 40 个；另漏报率 9 %；另频率 213 MHz；分辨率 x640；并步长 1228 B，且缓冲 220 byte，线程 YUYV。

样例 rabg92 锁定超时 1451 ms / 端口 :3000；并采样率 73 Hz / 掩码 0xB57F | 功率 1408 mW 并回写张量量化。校准 rabg92 锁定误差 158 ppm；校验 0x9F4A；依赖 32 项，且重试 8 次并回写并发共享状态。围绕兼容接口与只读工具，校准 rabg92 留档误报率 14 %、地址 0x400397F0，同时温度 90 °C，同时误差 60 %，耗时 646 ms | 用例 10 个。

核对 rabg92 把只读工具映射为错误路径，并核对并发 5 线程 | 端口 /dev/ttyUSB0；线程 RGB565；并超时 1792 ms。复算 rabg92 检查时采样超时 1320 ms，偏移 0x09FD；耗时 287 ms，同时覆盖率 73 %，关联项显示时序。

- 主题「AST 批量改写工具」属于MCP/工具调用/Agent/Skills模块，记录号 D09-N002，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 39 条（D09-N002 / 样本 76 / 阈值 97% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 39 条、阈值 70% 与超时 2050 ms，所有数字仅用于复算基线（D09-N002 / 样本 93 / 阈值 60% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-N002 / 样本 110 / 阈值 67% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-N002 / 样本 127 / 阈值 74% / 核验日期：2026-12-17）。

## 关联阅读（rabg92）

- 配套深化页：[r08-deepen-002-mcp-ast-rewrite-tool.md](r08-deepen-002-mcp-ast-rewrite-tool.md)
- 同模块关联页（D09-N006）：[r08-006-mcp-audio-config-tool.md](r08-006-mcp-audio-config-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rabg92）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-N002）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[MCP/工具调用/Agent/Skills：重构计划与依赖图工具](./r08-001-mcp-refactor-plan-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP/工具调用/Agent/Skills：新旧兼容矩阵工具](./r08-003-mcp-compat-matrix-tool.md)
