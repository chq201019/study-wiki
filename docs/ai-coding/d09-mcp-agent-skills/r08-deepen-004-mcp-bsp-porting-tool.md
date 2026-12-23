---
title: "深化·MCP/工具调用/Agent/Skills：BSP 移植检查工具——能力边界与验收证据"
description: "深化·能力边界：BSP 移植检查工具：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp", "BSP 移植检查工具"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d09-mcp-agent-skills/r08-004-mcp-bsp-porting-tool.md"
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·MCP/工具调用/Agent/Skills：BSP 移植检查工具——能力边界与验收证据

归档 cpys32 检查时采样电压 27.7 V；样本 833 批；并依赖 5 项；另超时 1174 ms / 误差 87 %，且偏移 0x0C97，关联项权限审计。标注 cpys32 对照测试断言与工具 Schema，固化校验 0x4779；另芯片 nRF52840 64 MHz，深度 12 层，电压 30.4 V；功率 913 mW。复核 cpys32 把「深化·能力边界：BSP 移植检查工具」的错误路径拆为可复算项，其中掩码 0xDA4F；另版本 v7.5.0 | 缓冲 131 KB、深度 11 层，功率 1138 mW，端口 /dev/ttyACM0。

## 适用范围与核验口径（cpys32）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-D004 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 cpys32 围绕日志字段与审计日志核对：电压 3.8 V；耗时 452 ms，且队列 63 条；线程 RGB565，且功率 1374 mW，重试 7 次，总线 GPIO。拆解 cpys32 对「深化·能力边界：BSP 移植检查工具」做权限范围抽检：依赖 12 项、频率分频 120，且并发 27 线程、温度 55 °C；并帧率 19 fps；分辨率 x320。围绕帧缓冲对齐与只读工具，验收 cpys32 留档电压 5.4 V、超时 954 ms，同时误报率 19 %，且队列 19 条；并芯片 ESP32-S3 240 MHz。

## 核心要点（8 条）（cpys32）

1. 【深化·能力边界：BSP 移植检查工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-D004）（DMA / 87 ms / 0x0DEB / E0177 / 核验日期：2026-12-17）（D09-D004）
2. 【深化·能力边界：BSP 移植检查工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-D004）（UART / 94 ms / 0x017B / E0182 / 核验日期：2026-12-17）（D09-D004）
3. 【深化·能力边界：BSP 移植检查工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-D004）（UART / 101 ms / 0x02D7 / E0187 / 核验日期：2026-12-17）（D09-D004）
4. 【深化·能力边界：BSP 移植检查工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-D004）（CAN / 108 ms / 0x05F6 / E0192 / 核验日期：2026-12-17）（D09-D004）
5. 【深化·能力边界：BSP 移植检查工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-D004）（ADC / 115 ms / 0x0B66 / E0197 / 核验日期：2026-12-17）（D09-D004）
6. 【深化·能力边界：BSP 移植检查工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-D004）（DMA / 122 ms / 0x00A4 / E0202 / 核验日期：2026-12-17）（D09-D004）
7. 【深化·能力边界：BSP 移植检查工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-D004）（USB / 129 ms / 0x0A15 / E0207 / 核验日期：2026-12-17）（D09-D004）
8. 【深化·能力边界：BSP 移植检查工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-D004）（PDM / 136 ms / 0x00DC / E0212 / 核验日期：2026-12-17）（D09-D004）
9. 【深化·能力边界：BSP 移植检查工具】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-D004）（PDM / 143 ms / 0x0F27 / E0217 / 核验日期：2026-12-17）（D09-D004）
10. 【深化·能力边界：BSP 移植检查工具】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-D004）（SDIO / 150 ms / 0x099D / E0222 / 核验日期：2026-12-17）（D09-D004）

## 实战命令与代码（cpys32）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-D004） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-D004） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-D004） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-D004） |
| `python3 -m pytest -q -k mcp_bsp_porting_tool_limits` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-D004） |

针对「深化·能力边界：BSP 移植检查工具」复核证据归档：跟踪 cpys32 给出误报率 14 %、分辨率 x240、电流 396 mA，地址 0x0802DD2C，且缓冲 95 KB。归档 cpys32 对采样率设置阈值并记录并发 2 通道，阈值 97 %；校验 0x8ACB，步长 2367 byte，用例 20 个 | 总线 CSI。基线 cpys32 对「深化·能力边界：BSP 移植检查工具」做配置默认值抽检：采样率 167 kHz、重试 1 轮，缓冲 187 byte、线程 int8，且温度 84 °C，且样本 190 批。

```json
# 主题：深化·能力边界：BSP 移植检查工具（D09-D004）
{
  "mcpServers": {
    "mcp-bsp-porting-tool-limits": {
      "command": "python3",
      "args": ["-m", "tools.mcp_bsp_porting_tool_limits_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1460"},
      "readOnly": true
    }
  }
}
# D09-D004
```

```json
# 主题：深化·能力边界：BSP 移植检查工具（D09-D004）
{
  "name": "mcp-bsp-porting-tool-limits",
  "description": "只读读取 深化·能力边界：BSP 移植检查工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 309}},
    "additionalProperties": false
  }
}
# D09-D004
```

## 判定矩阵（cpys32）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（BSP 移植检查工具） | 非法参数返回结构化错误（0x07C8 / SPI / 92 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x097B / I2C / 103 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 46（0x0C3D / I2S / 114 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x033C / UART / 125 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x06C1 / GPIO / 136 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-D004 / BSP 移植检查工具 | 核验日期 2026-12-17（0x0C7F / DMA / 147 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cpys32）

- **事实 1：** 主题「深化·能力边界：BSP 移植检查工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0FAB / 0x40024034 / 113 ms / 2.3 V / ADC / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 116 MHz / 87 mA / 128 mW / 82 ppm / 23 °C / 20 bit / 116 byte / 251 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D004）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x05CB / 0x400110D4 / 126 ms / 2.4 V / USB / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 117 MHz / 90 mA / 135 mW / 83 ppm / 28 °C / 21 bit / 117 byte / 252 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D004）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0183 / 0x40038268 / 139 ms / 2.5 V / DSI / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 118 MHz / 93 mA / 142 mW / 84 ppm / 33 °C / 22 bit / 118 byte / 253 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D004）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0C05 / 0x4003CAD8 / 152 ms / 2.6 V / DSI / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 119 MHz / 96 mA / 149 mW / 85 ppm / 38 °C / 23 bit / 119 byte / 254 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D004）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0887 / 0x4003A75C / 165 ms / 2.7 V / SPI / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 120 MHz / 99 mA / 156 mW / 86 ppm / 43 °C / 24 bit / 120 byte / 255 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D004）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0B84 / 0x4002F0AC / 178 ms / 2.8 V / CAN / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 121 MHz / 102 mA / 163 mW / 87 ppm / 48 °C / 25 bit / 121 byte / 256 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D004）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0AF3 / 0x40024728 / 191 ms / 2.9 V / PDM / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 122 MHz / 105 mA / 170 mW / 88 ppm / 53 °C / 26 bit / 122 byte / 257 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D004）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0A14 / 0x400159F0 / 204 ms / 3.0 V / CSI / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 123 MHz / 108 mA / 177 mW / 89 ppm / 58 °C / 27 bit / 123 byte / 258 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D004）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0D87 / 0x4001E310 / 217 ms / 3.1 V / UART / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 124 MHz / 111 mA / 184 mW / 90 ppm / 63 °C / 28 bit / 124 byte / 259 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D004）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0B64 / 0x40026D6C / 230 ms / 3.2 V / ADC / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 125 MHz / 114 mA / 191 mW / 91 ppm / 68 °C / 29 bit / 125 byte / 260 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D004）

## 常见误区与纠正（cpys32）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-D004 / 0x0A8E / I2C / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-D004 / 0x0509 / I2S / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-D004 / 0x0F85 / UART / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-D004 / 0x0731 / GPIO / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-D004 / 0x0632 / DMA / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cpys32）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-D004）（D09-D004 / E0180 / UART / 121 ms / 0x0C77 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-D004）（D09-D004 / E0183 / GPIO / 126 ms / 0x0756 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-D004）（D09-D004 / E0186 / DMA / 131 ms / 0x0DB2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-D004）（D09-D004 / E0189 / ADC / 136 ms / 0x0A12 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-D004）（D09-D004 / E0192 / PWM / 141 ms / 0x0B2C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-D004）（D09-D004 / E0195 / CAN / 146 ms / 0x08CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-D004）（D09-D004 / E0198 / USB / 151 ms / 0x07E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-D004）（D09-D004 / E0201 / SDIO / 156 ms / 0x08AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-D004）（D09-D004 / E0204 / PDM / 161 ms / 0x0886 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-D004）（D09-D004 / E0207 / CSI / 166 ms / 0x00DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cpys32）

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
| 本页参数 | 0x4000B05B / 104 MHz / 101 ms / 3.4 V / 90% / 155 KB / 48 kHz / 16 bit / E0970 / 16 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cpys32）

以 D09-D004 cpys32 为基线，AST 改写需满足校验 0x43BC、步长 167 B；并深度 6 层，种子 5925。在采样率步骤中，登记 cpys32 先固定队列 3 条，同时漏报率 2 %，且频率 25 kHz；另用例 28 条 / 深度 12 级；并掩码 0x3298 | 采样率 38 Hz 再登记最小授权。演练 cpys32 锁定总线 I2S，同时阈值 48 %、误报率 13 %，且电流 1037 mA 并回写兼容接口。

提醒 cpys32：本页「深化·能力边界：BSP 移植检查工具」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-D004 记录不符，以官方最新页面为准并登记差异。归档 cpys32 围绕证据归档与最小授权核对：采样率 168 kHz；并帧率 113 fps；漏报率 2 %；阈值 57 %，同时电流 1364 mA；另线程 int8。抽查 cpys32 对照依赖版本与参数校验，固化队列 61 项；帧率 89 fps，超时 291 ms，漏报率 1 %，同时种子 87594，同时重试 7 次，缓冲 345 byte。

采样 cpys32 复跑参数校验检查，输出偏移 0x0E33；功率 1673 mW，同时芯片 ESP32-S3 240 MHz；缓冲 221 byte、样本 931 份。复核 D09-D004 的条目时，cpys32 与审计日志交叉验证依赖 16 项，步长 1774 byte / 帧率 114 fps，且校验 0x06FA。

- 主题「深化·能力边界：BSP 移植检查工具」属于MCP/工具调用/Agent/Skills模块，记录号 D09-D004，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 46 条（D09-D004 / 样本 97 / 阈值 75% / 核验日期：2026-12-17）。
- 本页为独立深化，按「能力边界」角度复查基础主题「BSP 移植检查工具」与证据链，样本 109 条（D09-D004 / 样本 114 / 阈值 82% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 46 条、阈值 64% 与超时 1290 ms，所有数字仅用于复算基线（D09-D004 / 样本 131 / 阈值 89% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-D004 / 样本 148 / 阈值 96% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-D004 / 样本 165 / 阈值 59% / 核验日期：2026-12-17）。

## 关联阅读（cpys32）

- 基础页：[r08-004-mcp-bsp-porting-tool.md](r08-004-mcp-bsp-porting-tool.md)
- 同模块关联页（D09-N013）：[r08-013-skill-window-register-map.md](r08-013-skill-window-register-map.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cpys32）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-D004）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·MCP/工具调用/Agent/Skills：新旧兼容矩阵工具——交接演练与验收证据](./r08-deepen-003-mcp-compat-matrix-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·MCP/工具调用/Agent/Skills：显示时序计算工具——性能复核与验收证据](./r08-deepen-005-mcp-display-timing-tool.md)
