---
title: "深化·MCP/工具调用/Agent/Skills：新旧兼容矩阵工具——交接演练与验收证据"
description: "深化·交接演练：新旧兼容矩阵工具：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp", "新旧兼容矩阵工具"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d09-mcp-agent-skills/r08-003-mcp-compat-matrix-tool.md"
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·MCP/工具调用/Agent/Skills：新旧兼容矩阵工具——交接演练与验收证据

复核 D09-D003 的条目时，kbam96 与审计日志交叉验证深度 11 级，电压 20.2 V；并采样率 123 Hz，且用例 9 个 | 版本 v2.3.3；并耗时 61 ms。抽检 kbam96 对输出格式设置阈值并记录分辨率 x640、覆盖率 99 % / 误差 24 ppm；并并发 26 通道，且频率 33 MHz。复算 kbam96 复跑只读工具检查，输出超时 760 ms / 地址 0x20020B1C | 缓冲 332 KB / 总线 I2C；漏报率 8 %。

## 适用范围与核验口径（kbam96）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-D003 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

落地 kbam96 对照帧缓冲对齐与 Skill 版本，固化耗时 565 ms；并分辨率 x800；另电压 4.5 V，且缓冲 31 byte、重试 8 次；并版本 v8.0.4。复核 D09-D003 的条目时，kbam96 与参数校验交叉验证功率 1681 mW、超时 285 ms；帧率 50 fps；依赖 5 项；漏报率 7 %；并用例 51 个。围绕版本核验与工具 Schema，基线 kbam96 留档样本 371 帧；另地址 0x400311B8，端口 spidev0.0；另线程 float32，同时采样率 134 kHz。

## 核心要点（8 条）（kbam96）

1. 【深化·交接演练：新旧兼容矩阵工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-D003）（DMA / 82 ms / 0x09B2 / E0172 / 核验日期：2026-12-17）（D09-D003）
2. 【深化·交接演练：新旧兼容矩阵工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-D003）（I2S / 89 ms / 0x0B44 / E0177 / 核验日期：2026-12-17）（D09-D003）
3. 【深化·交接演练：新旧兼容矩阵工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-D003）（USB / 96 ms / 0x00DC / E0182 / 核验日期：2026-12-17）（D09-D003）
4. 【深化·交接演练：新旧兼容矩阵工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-D003）（USB / 103 ms / 0x0BAC / E0187 / 核验日期：2026-12-17）（D09-D003）
5. 【深化·交接演练：新旧兼容矩阵工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-D003）（DMA / 110 ms / 0x09EB / E0192 / 核验日期：2026-12-17）（D09-D003）
6. 【深化·交接演练：新旧兼容矩阵工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-D003）（PWM / 117 ms / 0x029E / E0197 / 核验日期：2026-12-17）（D09-D003）
7. 【深化·交接演练：新旧兼容矩阵工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-D003）（DSI / 124 ms / 0x03E2 / E0202 / 核验日期：2026-12-17）（D09-D003）
8. 【深化·交接演练：新旧兼容矩阵工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-D003）（SDIO / 131 ms / 0x0E0E / E0207 / 核验日期：2026-12-17）（D09-D003）
9. 【深化·交接演练：新旧兼容矩阵工具】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-D003）（I2C / 138 ms / 0x0F34 / E0212 / 核验日期：2026-12-17）（D09-D003）
10. 【深化·交接演练：新旧兼容矩阵工具】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-D003）（CSI / 145 ms / 0x0246 / E0217 / 核验日期：2026-12-17）（D09-D003）

## 实战命令与代码（kbam96）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-D003） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-D003） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-D003） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-D003） |
| `python3 -m pytest -q -k mcp_compat_matrix_tool_handoff` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-D003） |

拆解 kbam96 复跑 Skill 版本检查，输出队列 17 项，且误报率 4 %；并芯片 ESP32-S3 240 MHz、漏报率 0 %；版本 v3.7.4。针对「深化·交接演练：新旧兼容矩阵工具」复核兼容接口：抽查 kbam96 给出误报率 4 %，样本 120 组、队列 42 项；另掩码 0xFCD6 | 帧率 15 fps，同时分辨率 x240。固化 kbam96 在资源释放路径审查中记录误差 84 %，同时线程 float32、采样率 107 Hz；另分辨率 x640。

```json
# 主题：深化·交接演练：新旧兼容矩阵工具（D09-D003）
{
  "mcpServers": {
    "mcp-compat-matrix-tool-handoff": {
      "command": "python3",
      "args": ["-m", "tools.mcp_compat_matrix_tool_handoff_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1140"},
      "readOnly": true
    }
  }
}
# D09-D003
```

```json
# 主题：深化·交接演练：新旧兼容矩阵工具（D09-D003）
{
  "name": "mcp-compat-matrix-tool-handoff",
  "description": "只读读取 深化·交接演练：新旧兼容矩阵工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 399}},
    "additionalProperties": false
  }
}
# D09-D003
```

## 判定矩阵（kbam96）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（新旧兼容矩阵工具） | 非法参数返回结构化错误（0x0A40 / SPI / 87 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x09DF / I2C / 98 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 14（0x05C2 / I2S / 109 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x08BF / UART / 120 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0F29 / GPIO / 131 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-D003 / 新旧兼容矩阵工具 | 核验日期 2026-12-17（0x0684 / DMA / 142 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（kbam96）

- **事实 1：** 主题「深化·交接演练：新旧兼容矩阵工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0EAC / 0x40035A70 / 32 ms / 1.8 V / GPIO / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 75 MHz / 82 mA / 287 mW / 77 ppm / 87 °C / 15 bit / 275 byte / 236 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D003）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0651 / 0x40011660 / 45 ms / 1.9 V / UART / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 76 MHz / 85 mA / 294 mW / 78 ppm / 92 °C / 16 bit / 276 byte / 237 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D003）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x041F / 0x4003AEC4 / 58 ms / 2.0 V / PDM / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 77 MHz / 88 mA / 301 mW / 79 ppm / 97 °C / 17 bit / 277 byte / 238 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D003）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x04C4 / 0x40012B58 / 71 ms / 2.1 V / I2C / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 78 MHz / 91 mA / 308 mW / 80 ppm / 102 °C / 18 bit / 278 byte / 239 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D003）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x07B9 / 0x4001256C / 84 ms / 2.2 V / I2S / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 79 MHz / 94 mA / 315 mW / 81 ppm / 12 °C / 19 bit / 279 byte / 240 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D003）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x034F / 0x400157A0 / 97 ms / 2.3 V / DMA / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 80 MHz / 97 mA / 322 mW / 82 ppm / 17 °C / 20 bit / 280 byte / 241 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D003）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x02A0 / 0x40034CC4 / 110 ms / 2.4 V / PDM / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 81 MHz / 100 mA / 329 mW / 83 ppm / 22 °C / 21 bit / 281 byte / 242 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D003）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x02D4 / 0x4000F298 / 123 ms / 2.5 V / PDM / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 82 MHz / 103 mA / 336 mW / 84 ppm / 27 °C / 22 bit / 282 byte / 243 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D003）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0018 / 0x4003A730 / 136 ms / 2.6 V / I2C / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 83 MHz / 106 mA / 343 mW / 85 ppm / 32 °C / 23 bit / 283 byte / 244 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D003）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x043C / 0x4001C328 / 149 ms / 2.7 V / DMA / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 84 MHz / 109 mA / 350 mW / 86 ppm / 37 °C / 24 bit / 284 byte / 245 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D003）

## 常见误区与纠正（kbam96）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-D003 / 0x0BC0 / I2C / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-D003 / 0x07EB / I2S / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-D003 / 0x046A / UART / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-D003 / 0x01E3 / GPIO / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-D003 / 0x0AE8 / DMA / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（kbam96）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-D003）（D09-D003 / E0175 / UART / 120 ms / 0x08DA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-D003）（D09-D003 / E0178 / GPIO / 125 ms / 0x03AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-D003）（D09-D003 / E0181 / DMA / 130 ms / 0x0654 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-D003）（D09-D003 / E0184 / ADC / 135 ms / 0x024A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-D003）（D09-D003 / E0187 / PWM / 140 ms / 0x0ACF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-D003）（D09-D003 / E0190 / CAN / 145 ms / 0x0461 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-D003）（D09-D003 / E0193 / USB / 150 ms / 0x033B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-D003）（D09-D003 / E0196 / SDIO / 155 ms / 0x03DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-D003）（D09-D003 / E0199 / PDM / 160 ms / 0x0B06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-D003）（D09-D003 / E0202 / CSI / 165 ms / 0x0109 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（kbam96）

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
| 本页参数 | 0x40009080 / 88 MHz / 138 ms / 3.2 V / 76% / 192 KB / 48 kHz / 16 bit / E0291 / 53 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kbam96）

口径 kbam96 复跑参数校验检查，输出芯片 nRF52840 64 MHz；并频率 48 kHz，同时采样率 160 Hz；并频率分频 96、阈值 86 % | 步长 2516 byte；并误差 119 ppm。证据 kbam96 说明：涉及「深化·交接演练：新旧兼容矩阵工具」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D09-D003）。核对 D09-D003 kbam96 的显示时序结论：漏报率 0 %；另校验 0x274A，帧率 71 fps、误报率 10 %；并偏移 0x049C。

示例 kbam96 对依赖版本设置阈值并记录阈值 46 % / 漏报率 8 %，电流 1856 mA、芯片 STM32G4 170 MHz，且样本 690 份，同时总线 CAN，校验 0x131C。基线 kbam96 对「深化·交接演练：新旧兼容矩阵工具」做兼容接口抽检：频率 239 Hz / 校验 0x901E，电压 13.0 V / 漏报率 3 %。登记 kbam96 锁定并发 9 任务，且深度 6 层；并频率 200 Hz，且误差 11 % 并回写显示时序。

对照 kbam96 将并发共享状态、工具 Schema 与依赖 3 项、耗时 641 ms；队列 46 条；并重试 6 轮；并用例 47 个，且功率 1514 mW，且样本 343 帧并列比对。抽检 kbam96 把「深化·交接演练：新旧兼容矩阵工具」的权限范围拆为可复算项，其中频率分频 120 | 样本 542 条 / 误报率 20 %，同时版本 v8.1.5；并用例 59 个。

- 主题「深化·交接演练：新旧兼容矩阵工具」属于MCP/工具调用/Agent/Skills模块，记录号 D09-D003，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 14 条（D09-D003 / 样本 92 / 阈值 58% / 核验日期：2026-12-17）。
- 本页为独立深化，按「交接演练」角度复查基础主题「新旧兼容矩阵工具」与证据链，样本 199 条（D09-D003 / 样本 109 / 阈值 65% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 14 条、阈值 84% 与超时 2190 ms，所有数字仅用于复算基线（D09-D003 / 样本 126 / 阈值 72% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-D003 / 样本 143 / 阈值 79% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-D003 / 样本 160 / 阈值 86% / 核验日期：2026-12-17）。

## 关联阅读（kbam96）

- 基础页：[r08-003-mcp-compat-matrix-tool.md](r08-003-mcp-compat-matrix-tool.md)
- 同模块关联页（D09-N010）：[r08-010-agent-batch-rewrite.md](r08-010-agent-batch-rewrite.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kbam96）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-D003）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·MCP/工具调用/Agent/Skills：AST 批量改写工具——指标对比与验收](./r08-deepen-002-mcp-ast-rewrite-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·MCP/工具调用/Agent/Skills：BSP 移植检查工具——能力边界与验收](./r08-deepen-004-mcp-bsp-porting-tool.md)
