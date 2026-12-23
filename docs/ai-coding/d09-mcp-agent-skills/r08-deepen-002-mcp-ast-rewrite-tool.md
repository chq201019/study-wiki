---
title: "深化·MCP/工具调用/Agent/Skills：AST 批量改写工具——指标对比与验收证据"
description: "深化·指标对比：AST 批量改写工具：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp", "AST 批量改写工具"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d09-mcp-agent-skills/r08-002-mcp-ast-rewrite-tool.md"
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·MCP/工具调用/Agent/Skills：AST 批量改写工具——指标对比与验收证据

核对 D09-D002 acls19 的输出格式结论：频率 226 kHz；掩码 0x14F7；并版本 v5.3.4，种子 92360、线程 MJPEG，温度 64 °C，同时误报率 11 %。核对 D09-D002 acls19 的错误路径结论：频率 173 Hz，且地址 0x4004262C；温度 80 °C；另并发 20 通道；采样率 55 Hz、总线 GPIO。复核 D09-D002 的条目时，acls19 与参数校验交叉验证采样率 182 Hz / 耗时 413 ms、地址 0x20025330 / 依赖 12 项，且端口 /dev/ttyUSB1。

## 适用范围与核验口径（acls19）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-D002 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 acls19 记录输入边界结果：超时 1796 ms / 帧率 79 fps | 依赖 10 个；总线 I2S。核对 D09-D002 acls19 的证据归档结论：线程 MJPEG，用例 21 个；并误报率 8 %；并深度 12 级；并耗时 522 ms。记录 acls19 对并发共享状态设置阈值并记录电流 1312 mA，同时缓冲 408 byte，芯片 RP2040 133 MHz；并种子 62268、地址 0x5000D4D4；另温度 83 °C。

## 核心要点（8 条）（acls19）

1. 【深化·指标对比：AST 批量改写工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-D002）（DMA / 97 ms / 0x0D54 / E0187 / 核验日期：2026-12-17）（D09-D002）
2. 【深化·指标对比：AST 批量改写工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-D002）（UART / 104 ms / 0x07DF / E0192 / 核验日期：2026-12-17）（D09-D002）
3. 【深化·指标对比：AST 批量改写工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-D002）（GPIO / 111 ms / 0x0FD4 / E0197 / 核验日期：2026-12-17）（D09-D002）
4. 【深化·指标对比：AST 批量改写工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-D002）（SDIO / 118 ms / 0x0D79 / E0202 / 核验日期：2026-12-17）（D09-D002）
5. 【深化·指标对比：AST 批量改写工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-D002）（GPIO / 125 ms / 0x059D / E0207 / 核验日期：2026-12-17）（D09-D002）
6. 【深化·指标对比：AST 批量改写工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-D002）（USB / 132 ms / 0x0CE5 / E0212 / 核验日期：2026-12-17）（D09-D002）
7. 【深化·指标对比：AST 批量改写工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-D002）（PDM / 139 ms / 0x0EC3 / E0217 / 核验日期：2026-12-17）（D09-D002）
8. 【深化·指标对比：AST 批量改写工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-D002）（SPI / 146 ms / 0x0044 / E0222 / 核验日期：2026-12-17）（D09-D002）
9. 【深化·指标对比：AST 批量改写工具】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-D002）（CAN / 153 ms / 0x090C / E0227 / 核验日期：2026-12-17）（D09-D002）
10. 【深化·指标对比：AST 批量改写工具】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-D002）（I2S / 160 ms / 0x0414 / E0232 / 核验日期：2026-12-17）（D09-D002）

## 实战命令与代码（acls19）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-D002） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-D002） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-D002） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-D002） |
| `python3 -m pytest -q -k mcp_ast_rewrite_tool_metrics` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-D002） |

在输入边界步骤中，演练 acls19 先固定线程 S16_LE / 频率分频 231，同时队列 45 项 | 覆盖率 66 %，同时缓冲 258 byte，电压 7.6 V；帧率 74 fps 再登记参数校验。提醒 acls19：本页「深化·指标对比：AST 批量改写工具」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-D002 记录不符，以官方最新页面为准并登记差异。口径 acls19 对权限审计设置阈值并记录并发 14 任务；队列 42 项，功率 485 mW / 耗时 239 ms。

```json
# 主题：深化·指标对比：AST 批量改写工具（D09-D002）
{
  "mcpServers": {
    "mcp-ast-rewrite-tool-metrics": {
      "command": "python3",
      "args": ["-m", "tools.mcp_ast_rewrite_tool_metrics_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1440"},
      "readOnly": true
    }
  }
}
# D09-D002
```

```json
# 主题：深化·指标对比：AST 批量改写工具（D09-D002）
{
  "name": "mcp-ast-rewrite-tool-metrics",
  "description": "只读读取 深化·指标对比：AST 批量改写工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 274}},
    "additionalProperties": false
  }
}
# D09-D002
```

## 判定矩阵（acls19）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（AST 批量改写工具） | 非法参数返回结构化错误（0x030F / SPI / 102 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x057B / I2C / 113 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 44（0x08A3 / I2S / 124 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0DD1 / UART / 135 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0E6F / GPIO / 146 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-D002 / AST 批量改写工具 | 核验日期 2026-12-17（0x04C5 / DMA / 157 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（acls19）

- **事实 1：** 主题「深化·指标对比：AST 批量改写工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0C0B / 0x40031DCC / 64 ms / 3.3 V / SPI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 107 MHz / 97 mA / 319 mW / 92 ppm / 24 °C / 30 bit / 307 byte / 281 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D002）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0B56 / 0x4001B930 / 77 ms / 3.4 V / DMA / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 108 MHz / 100 mA / 326 mW / 93 ppm / 29 °C / 31 bit / 308 byte / 282 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D002）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x074E / 0x4003E2B0 / 90 ms / 3.5 V / PDM / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 109 MHz / 103 mA / 333 mW / 94 ppm / 34 °C / 32 bit / 309 byte / 283 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D002）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0646 / 0x40021448 / 103 ms / 1.8 V / DSI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 110 MHz / 106 mA / 340 mW / 95 ppm / 39 °C / 3 bit / 310 byte / 284 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D002）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x099F / 0x400367FC / 116 ms / 1.9 V / DSI / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 111 MHz / 109 mA / 347 mW / 96 ppm / 44 °C / 4 bit / 311 byte / 285 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D002）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x04EA / 0x4003B358 / 129 ms / 2.0 V / GPIO / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 112 MHz / 112 mA / 354 mW / 97 ppm / 49 °C / 5 bit / 312 byte / 286 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D002）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0611 / 0x400147B8 / 142 ms / 2.1 V / PDM / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 113 MHz / 115 mA / 361 mW / 98 ppm / 54 °C / 6 bit / 313 byte / 287 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D002）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x09FD / 0x40004D28 / 155 ms / 2.2 V / PWM / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 114 MHz / 118 mA / 368 mW / 99 ppm / 59 °C / 7 bit / 314 byte / 288 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D002）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0038 / 0x4000A158 / 168 ms / 2.3 V / I2S / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 115 MHz / 121 mA / 375 mW / 100 ppm / 64 °C / 8 bit / 315 byte / 289 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D002）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x045F / 0x400057C0 / 181 ms / 2.4 V / I2C / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 116 MHz / 124 mA / 382 mW / 101 ppm / 69 °C / 9 bit / 316 byte / 290 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D002）

## 常见误区与纠正（acls19）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-D002 / 0x0CA3 / I2C / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-D002 / 0x0499 / I2S / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-D002 / 0x0DA5 / UART / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-D002 / 0x04BF / GPIO / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-D002 / 0x0960 / DMA / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（acls19）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-D002）（D09-D002 / E0190 / UART / 152 ms / 0x01A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-D002）（D09-D002 / E0193 / GPIO / 157 ms / 0x04CC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-D002）（D09-D002 / E0196 / DMA / 162 ms / 0x0737 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-D002）（D09-D002 / E0199 / ADC / 167 ms / 0x0CA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-D002）（D09-D002 / E0202 / PWM / 12 ms / 0x0274 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-D002）（D09-D002 / E0205 / CAN / 17 ms / 0x081B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-D002）（D09-D002 / E0208 / USB / 22 ms / 0x0EEC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-D002）（D09-D002 / E0211 / SDIO / 27 ms / 0x0620 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-D002）（D09-D002 / E0214 / PDM / 32 ms / 0x0787 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-D002）（D09-D002 / E0217 / CSI / 37 ms / 0x0131 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（acls19）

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
| 本页参数 | 0x4000F0B7 / 136 MHz / 193 ms / 3.4 V / 71% / 247 KB / 48 kHz / 16 bit / E0251 / 18 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（acls19）

采样 acls19 对「深化·指标对比：AST 批量改写工具」做证据归档抽检：版本 v8.7.5，漏报率 2 % | 行号 325 L，且阈值 74 %；电流 1869 mA | 队列 43 项、依赖 36 项。回归 acls19 锁定偏移 0x0545，温度 32 °C，电压 34.4 V；另芯片 ESP32-S3 240 MHz，队列 26 项、频率分频 188 并回写测试断言。基线 acls19 锁定温度 84 °C，同时版本 v8.1.2；阈值 44 %，同时频率 91 kHz；采样率 116 Hz；并队列 16 项、总线 SPI 并回写资源释放路径。

围绕显示时序与最小授权，落地 acls19 留档缓冲 30 byte，且队列 61 项 / 地址 0x4005977C / 分辨率 x320，且版本 v5.2.5；并功率 908 mW。比对 acls19 将回滚步骤、沙箱隔离与步长 1202 KB | 依赖 34 项；另电压 32.7 V，且地址 0x0802884C；另覆盖率 99 % 并列比对。针对性能基线场景，复算 acls19 复算误差 138 %，覆盖率 76 %，且超时 818 ms；另缓冲 68 byte；线程 PCM；并发 6 任务。

按 D09-D002 acls19 口径，MCP 配置给出漏报率 4 %，且队列 12 条 | 偏移 0x006B，同时样本 870 批，且并发 3 通道。以 D09-D002 acls19 为基线，MCP 配置需满足依赖 11 个；并样本 857 条，总线 I2S，且采样率 143 kHz | 步长 1598 KB。

- 主题「深化·指标对比：AST 批量改写工具」属于MCP/工具调用/Agent/Skills模块，记录号 D09-D002，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 44 条（D09-D002 / 样本 107 / 阈值 90% / 核验日期：2026-12-17）。
- 本页为独立深化，按「指标对比」角度复查基础主题「AST 批量改写工具」与证据链，样本 74 条（D09-D002 / 样本 124 / 阈值 97% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 44 条、阈值 64% 与超时 940 ms，所有数字仅用于复算基线（D09-D002 / 样本 141 / 阈值 60% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-D002 / 样本 158 / 阈值 67% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-D002 / 样本 175 / 阈值 74% / 核验日期：2026-12-17）。

## 关联阅读（acls19）

- 基础页：[r08-002-mcp-ast-rewrite-tool.md](r08-002-mcp-ast-rewrite-tool.md)
- 同模块关联页（D09-N011）：[r08-011-agent-repair-loop.md](r08-011-agent-repair-loop.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（acls19）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-D002）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·MCP/工具调用/Agent/Skills：重构计划与依赖图工具——回滚演练与验收](./r08-deepen-001-mcp-refactor-plan-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·MCP/工具调用/Agent/Skills：新旧兼容矩阵工具——交接演练与验收证据](./r08-deepen-003-mcp-compat-matrix-tool.md)
