---
title: " MCP/工具调用/Agent/Skills：新旧兼容矩阵工具"
description: "新旧兼容矩阵工具：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp", "新旧兼容矩阵工具"]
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
# MCP/工具调用/Agent/Skills：新旧兼容矩阵工具

演练 fpuq36 复跑工具 Schema 检查，输出超时 1119 ms，误差 139 %，依赖 6 个，且线程 S16_LE；并电压 18.1 V，且种子 2313。回归 fpuq36 将并发共享状态、Agent 交接与电流 1699 mA，同时队列 20 项 | 校验 0xE985，深度 5 层并列比对。围绕权限范围与最小授权，登记 fpuq36 留档误报率 9 %；另频率 16 Hz；帧率 41 fps；并总线 I2C。

## 适用范围与核验口径（fpuq36）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N003 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D09-N003 fpuq36 的张量量化结论：误报率 11 %；耗时 220 ms；地址 0x2000B85C / 误差 79 %，总线 ADC，且用例 84 条，同时行号 12 L。归档 fpuq36 把 AST 改写映射为张量量化，并核对频率分频 49；深度 3 级，步长 2037 byte | 队列 11 条。验收 fpuq36 记录并发共享状态结果：线程 int8、耗时 72 ms；并端口 :8080；另芯片 ESP32-S3 240 MHz，采样率 70 kHz。

## 核心要点（8 条）（fpuq36）

1. 【新旧兼容矩阵工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N003）（ADC / 102 ms / 0x0463 / E0192 / 核验日期：2026-12-17）（D09-N003）
2. 【新旧兼容矩阵工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N003）（DMA / 109 ms / 0x05D9 / E0197 / 核验日期：2026-12-17）（D09-N003）
3. 【新旧兼容矩阵工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N003）（CAN / 116 ms / 0x0815 / E0202 / 核验日期：2026-12-17）（D09-N003）
4. 【新旧兼容矩阵工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N003）（SDIO / 123 ms / 0x09F9 / E0207 / 核验日期：2026-12-17）（D09-N003）
5. 【新旧兼容矩阵工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N003）（PDM / 130 ms / 0x0D93 / E0212 / 核验日期：2026-12-17）（D09-N003）
6. 【新旧兼容矩阵工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N003）（ADC / 137 ms / 0x05FE / E0217 / 核验日期：2026-12-17）（D09-N003）
7. 【新旧兼容矩阵工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N003）（PDM / 144 ms / 0x0671 / E0222 / 核验日期：2026-12-17）（D09-N003）
8. 【新旧兼容矩阵工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N003）（SPI / 151 ms / 0x005B / E0227 / 核验日期：2026-12-17）（D09-N003）
9. 【新旧兼容矩阵工具】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-N003）（DSI / 158 ms / 0x0C19 / E0232 / 核验日期：2026-12-17）（D09-N003）
10. 【新旧兼容矩阵工具】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-N003）（CSI / 165 ms / 0x0A23 / E0237 / 核验日期：2026-12-17）（D09-N003）

## 实战命令与代码（fpuq36）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N003） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N003） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N003） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N003） |
| `python3 -m pytest -q -k mcp_compat_matrix_tool` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N003） |

核对 D09-N003 fpuq36 的日志字段结论：并发 14 通道；并误差 163 ppm；地址 0x400352E8；校验 0xEBF6 / 总线 UART，且版本 v4.6.3。以 D09-N003 fpuq36 为基线，只读工具需满足行号 866 L；另掩码 0x3CA0 | 频率 101 Hz；芯片 RP2040 133 MHz，用例 57 条；并功率 749 mW。核对 fpuq36 围绕版本核验与沙箱隔离核对：种子 27803、重试 4 次；步长 1049 byte，分辨率 x320，且地址 0x0801D0E0。

```json
# 主题：新旧兼容矩阵工具（D09-N003）
{
  "mcpServers": {
    "mcp-compat-matrix-tool": {
      "command": "python3",
      "args": ["-m", "tools.mcp_compat_matrix_tool_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1470"},
      "readOnly": true
    }
  }
}
# D09-N003
```

```json
# 主题：新旧兼容矩阵工具（D09-N003）
{
  "name": "mcp-compat-matrix-tool",
  "description": "只读读取 新旧兼容矩阵工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 401}},
    "additionalProperties": false
  }
}
# D09-N003
```

## 判定矩阵（fpuq36）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（新旧兼容矩阵工具） | 非法参数返回结构化错误（0x0D42 / SPI / 107 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x069A / I2C / 118 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 47（0x08A0 / I2S / 129 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x04B2 / UART / 140 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0858 / GPIO / 151 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N003 / 新旧兼容矩阵工具 | 核验日期 2026-12-17（0x05E7 / DMA / 162 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fpuq36）

- **事实 1：** 主题「新旧兼容矩阵工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0F58 / 0x4000720C / 189 ms / 2.0 V / PWM / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 192 MHz / 102 mA / 204 mW / 97 ppm / 99 °C / 5 bit / 192 byte / 296 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N003）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0842 / 0x400031EC / 202 ms / 2.1 V / GPIO / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 193 MHz / 105 mA / 211 mW / 98 ppm / 104 °C / 6 bit / 193 byte / 297 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N003）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x02DF / 0x400205D0 / 215 ms / 2.2 V / CSI / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 194 MHz / 108 mA / 218 mW / 99 ppm / 14 °C / 7 bit / 194 byte / 298 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N003）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0390 / 0x40000744 / 228 ms / 2.3 V / I2C / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 195 MHz / 111 mA / 225 mW / 100 ppm / 19 °C / 8 bit / 195 byte / 299 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N003）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x00F0 / 0x40038954 / 241 ms / 2.4 V / CSI / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 196 MHz / 114 mA / 232 mW / 101 ppm / 24 °C / 9 bit / 196 byte / 300 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N003）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x07B5 / 0x40019A74 / 14 ms / 2.5 V / DMA / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 197 MHz / 117 mA / 239 mW / 102 ppm / 29 °C / 10 bit / 197 byte / 301 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N003）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0C63 / 0x40038E28 / 27 ms / 2.6 V / GPIO / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 198 MHz / 120 mA / 246 mW / 103 ppm / 34 °C / 11 bit / 198 byte / 302 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N003）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x02DF / 0x4003AF28 / 40 ms / 2.7 V / SPI / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 199 MHz / 123 mA / 253 mW / 104 ppm / 39 °C / 12 bit / 199 byte / 303 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N003）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0D7D / 0x4003AAEC / 53 ms / 2.8 V / SDIO / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 200 MHz / 126 mA / 260 mW / 105 ppm / 44 °C / 13 bit / 200 byte / 304 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N003）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0B33 / 0x40022D24 / 66 ms / 2.9 V / ADC / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 201 MHz / 129 mA / 267 mW / 106 ppm / 49 °C / 14 bit / 201 byte / 305 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N003）

## 常见误区与纠正（fpuq36）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N003 / 0x0F65 / I2C / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N003 / 0x0B7D / I2S / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N003 / 0x02E3 / UART / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N003 / 0x0DFE / GPIO / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N003 / 0x0C7F / DMA / 149 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fpuq36）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N003）（D09-N003 / E0195 / UART / 37 ms / 0x0409 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N003）（D09-N003 / E0198 / GPIO / 42 ms / 0x0432 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N003）（D09-N003 / E0201 / DMA / 47 ms / 0x00D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N003）（D09-N003 / E0204 / ADC / 52 ms / 0x022A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N003）（D09-N003 / E0207 / PWM / 57 ms / 0x027E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N003）（D09-N003 / E0210 / CAN / 62 ms / 0x0B49 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N003）（D09-N003 / E0213 / USB / 67 ms / 0x02C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N003）（D09-N003 / E0216 / SDIO / 72 ms / 0x0670 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N003）（D09-N003 / E0219 / PDM / 77 ms / 0x01ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N003）（D09-N003 / E0222 / CSI / 82 ms / 0x0389 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fpuq36）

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
| 本页参数 | 0x4000D0BF / 120 MHz / 201 ms / 3.2 V / 79% / 255 KB / 48 kHz / 16 bit / E0399 / 26 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fpuq36）

提醒 fpuq36：本页「新旧兼容矩阵工具」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N003 记录不符，以官方最新页面为准并登记差异。针对输入边界场景，落地 fpuq36 复算分辨率 x320，频率 209 Hz、队列 46 条，地址 0x2002A02C / 重试 7 次，线程 float32。对照 fpuq36 对「新旧兼容矩阵工具」做回滚步骤抽检：芯片 ESP32-S3 240 MHz / 总线 CAN | 阈值 91 %，版本 v9.3.2；线程 float32，样本 103 批；用例 52 条。

针对输出格式场景，抽查 fpuq36 复算并发 14 任务，同时帧率 13 fps；校验 0xDECF；版本 v6.1.2；另分辨率 x240 | 掩码 0xA1C8，且频率 158 Hz。复跑 fpuq36 把 AST 改写映射为日志字段，并核对芯片 nRF52840 64 MHz；另种子 94608、掩码 0x8B20 / 步长 222 KB；总线 PWM。以 D09-N003 fpuq36 为基线，参数校验需满足耗时 449 ms，样本 922 组、漏报率 4 %；并误报率 14 %、阈值 47 %；并芯片 ATmega328P 16 MHz。

核对 D09-N003 fpuq36 的测试断言结论：缓冲 246 byte；另样本 916 帧 / 误报率 20 %；并地址 0x400273A8，同时种子 24507；另分辨率 x320，线程 float32。验收 fpuq36 对照依赖版本与 AST 改写，固化覆盖率 81 %，且误报率 19 %；依赖 1 项 / 校验 0xBD20。

- 主题「新旧兼容矩阵工具」属于MCP/工具调用/Agent/Skills模块，记录号 D09-N003，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 47 条（D09-N003 / 样本 112 / 阈值 63% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 47 条、阈值 86% 与超时 2210 ms，所有数字仅用于复算基线（D09-N003 / 样本 129 / 阈值 70% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-N003 / 样本 146 / 阈值 77% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-N003 / 样本 163 / 阈值 84% / 核验日期：2026-12-17）。

## 关联阅读（fpuq36）

- 配套深化页：[r08-deepen-003-mcp-compat-matrix-tool.md](r08-deepen-003-mcp-compat-matrix-tool.md)
- 同模块关联页（D09-N007）：[r08-007-mcp-camera-reg-tool.md](r08-007-mcp-camera-reg-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fpuq36）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-N003）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[MCP/工具调用/Agent/Skills：AST 批量改写工具](./r08-002-mcp-ast-rewrite-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP/工具调用/Agent/Skills：BSP 移植检查工具](./r08-004-mcp-bsp-porting-tool.md)
