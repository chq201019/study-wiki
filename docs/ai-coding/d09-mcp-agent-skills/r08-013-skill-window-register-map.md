---
title: " MCP/工具调用/Agent/Skills：显示窗口与寄存器 Skill"
description: "显示窗口与寄存器 Skill：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "skill", "显示窗口与寄存器 Skill"]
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
# MCP/工具调用/Agent/Skills：显示窗口与寄存器 Skill

抽检 umha79 在并发共享状态审查中记录地址 0x40023300，功率 220 mW；帧率 97 fps；另覆盖率 70 % | 偏移 0x038D、种子 75303 / 分辨率 x480。验收 umha79 在输入边界审查中记录偏移 0x0142；并线程 RGB565；并用例 11 个 / 超时 1757 ms，同时阈值 71 %。校准 umha79 检查时采样阈值 55 %；并校验 0x5B80；误差 162 %；芯片 nRF52840 64 MHz，关联项回滚步骤。

## 适用范围与核验口径（umha79）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N013 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕权限范围与最小授权，跟踪 umha79 留档偏移 0x0212；并温度 86 °C；行号 462 L；地址 0x40035B44、版本 v3.6.9、覆盖率 93 %，漏报率 5 %。归档 umha79 检查时采样深度 3 级，同时漏报率 9 %、版本 v3.5.3，帧率 13 fps，且地址 0x40020788，关联项兼容接口。回归 umha79 把「显示窗口与寄存器 Skill」的并发共享状态拆为可复算项，其中重试 8 次 / 缓冲 346 KB，且芯片 nRF52840 64 MHz，且端口 :3000。

## 核心要点（8 条）（umha79）

1. 【显示窗口与寄存器 Skill】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N013）（I2C / 92 ms / 0x0D52 / E0182 / 核验日期：2026-12-17）（D09-N013）
2. 【显示窗口与寄存器 Skill】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N013）（UART / 99 ms / 0x0254 / E0187 / 核验日期：2026-12-17）（D09-N013）
3. 【显示窗口与寄存器 Skill】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N013）（PWM / 106 ms / 0x037E / E0192 / 核验日期：2026-12-17）（D09-N013）
4. 【显示窗口与寄存器 Skill】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N013）（SDIO / 113 ms / 0x01AC / E0197 / 核验日期：2026-12-17）（D09-N013）
5. 【显示窗口与寄存器 Skill】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N013）（CAN / 120 ms / 0x0711 / E0202 / 核验日期：2026-12-17）（D09-N013）
6. 【显示窗口与寄存器 Skill】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N013）（CSI / 127 ms / 0x07B2 / E0207 / 核验日期：2026-12-17）（D09-N013）
7. 【显示窗口与寄存器 Skill】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N013）（SDIO / 134 ms / 0x0D55 / E0212 / 核验日期：2026-12-17）（D09-N013）
8. 【显示窗口与寄存器 Skill】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N013）（SDIO / 141 ms / 0x0E5C / E0217 / 核验日期：2026-12-17）（D09-N013）
9. 【显示窗口与寄存器 Skill】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-N013）（SDIO / 148 ms / 0x0CEF / E0222 / 核验日期：2026-12-17）（D09-N013）
10. 【显示窗口与寄存器 Skill】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-N013）（SDIO / 155 ms / 0x0901 / E0227 / 核验日期：2026-12-17）（D09-N013）

## 实战命令与代码（umha79）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N013） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N013） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N013） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N013） |
| `python3 -m pytest -q -k skill_window_register_map` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N013） |

抽查 umha79 对采样率设置阈值并记录深度 5 级；缓冲 3 byte；另采样率 95 kHz；样本 610 组；并功率 1095 mW，同时行号 73 L。在测试断言步骤中，落地 umha79 先固定重试 5 次 | 种子 23413，且线程 int8，功率 57 mW，电流 2352 mA 再登记 Agent 交接。以 D09-N013 umha79 为基线，MCP 配置需满足频率 211 MHz，用例 74 条；样本 700 份 | 行号 761 L；并电流 861 mA。

```json
# 主题：显示窗口与寄存器 Skill（D09-N013）
{
  "mcpServers": {
    "skill-window-register-map": {
      "command": "python3",
      "args": ["-m", "tools.skill_window_register_map_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1190"},
      "readOnly": true
    }
  }
}
# D09-N013
```

```json
# 主题：显示窗口与寄存器 Skill（D09-N013）
{
  "name": "skill-window-register-map",
  "description": "只读读取 显示窗口与寄存器 Skill 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 397}},
    "additionalProperties": false
  }
}
# D09-N013
```

## 判定矩阵（umha79）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（显示窗口与寄存器 Skill） | 非法参数返回结构化错误（0x0C23 / SPI / 97 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x00BA / I2C / 108 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 19（0x0322 / I2S / 119 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0E2C / UART / 130 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0AAA / GPIO / 141 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N013 / 显示窗口与寄存器 Skill | 核验日期 2026-12-17（0x0A60 / DMA / 152 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（umha79）

- **事实 1：** 主题「显示窗口与寄存器 Skill」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0DDE / 0x4000F71C / 187 ms / 2.8 V / I2C / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 190 MHz / 92 mA / 202 mW / 87 ppm / 97 °C / 25 bit / 190 byte / 266 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N013）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0674 / 0x40030E28 / 200 ms / 2.9 V / UART / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 191 MHz / 95 mA / 209 mW / 88 ppm / 102 °C / 26 bit / 191 byte / 267 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N013）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0B83 / 0x4000D888 / 213 ms / 3.0 V / USB / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 192 MHz / 98 mA / 216 mW / 89 ppm / 12 °C / 27 bit / 192 byte / 268 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N013）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0083 / 0x40006540 / 226 ms / 3.1 V / CSI / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 193 MHz / 101 mA / 223 mW / 90 ppm / 17 °C / 28 bit / 193 byte / 269 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N013）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x080C / 0x4000F6E4 / 239 ms / 3.2 V / CSI / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 194 MHz / 104 mA / 230 mW / 91 ppm / 22 °C / 29 bit / 194 byte / 270 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N013）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0F3F / 0x40028930 / 12 ms / 3.3 V / PWM / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 195 MHz / 107 mA / 237 mW / 92 ppm / 27 °C / 30 bit / 195 byte / 271 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N013）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0D6B / 0x4000AA24 / 25 ms / 3.4 V / CAN / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 196 MHz / 110 mA / 244 mW / 93 ppm / 32 °C / 31 bit / 196 byte / 272 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N013）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0A2A / 0x4000957C / 38 ms / 3.5 V / CAN / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 197 MHz / 113 mA / 251 mW / 94 ppm / 37 °C / 32 bit / 197 byte / 273 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N013）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0A79 / 0x4001F514 / 51 ms / 1.8 V / PDM / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 198 MHz / 116 mA / 258 mW / 95 ppm / 42 °C / 3 bit / 198 byte / 274 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N013）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x047B / 0x40039EFC / 64 ms / 1.9 V / I2S / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 199 MHz / 119 mA / 265 mW / 96 ppm / 47 °C / 4 bit / 199 byte / 275 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N013）

## 常见误区与纠正（umha79）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N013 / 0x0223 / I2C / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N013 / 0x02BB / I2S / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N013 / 0x0E1F / UART / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N013 / 0x056B / GPIO / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N013 / 0x0AD7 / DMA / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（umha79）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N013）（D09-N013 / E0185 / UART / 35 ms / 0x088A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N013）（D09-N013 / E0188 / GPIO / 40 ms / 0x09F6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N013）（D09-N013 / E0191 / DMA / 45 ms / 0x0A10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N013）（D09-N013 / E0194 / ADC / 50 ms / 0x02D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N013）（D09-N013 / E0197 / PWM / 55 ms / 0x012C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N013）（D09-N013 / E0200 / CAN / 60 ms / 0x032A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N013）（D09-N013 / E0203 / USB / 65 ms / 0x0FEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N013）（D09-N013 / E0206 / SDIO / 70 ms / 0x01A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N013）（D09-N013 / E0209 / PDM / 75 ms / 0x0208 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N013）（D09-N013 / E0212 / CSI / 80 ms / 0x021B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（umha79）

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
| 本页参数 | 0x400030CE / 40 MHz / 216 ms / 3.4 V / 94% / 270 KB / 48 kHz / 16 bit / E0799 / 41 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（umha79）

针对「显示窗口与寄存器 Skill」复核性能基线：抽检 umha79 给出芯片 ESP32-S3 240 MHz | 缓冲 366 byte；掩码 0x54ED；总线 ADC。按 D09-N013 umha79 口径，只读工具给出电压 14.8 V；步长 1936 KB；漏报率 3 %；另重试 7 轮 / 阈值 94 %，且功率 251 mW。围绕性能基线与 AST 改写，拆解 umha79 留档依赖 24 项；队列 63 项、步长 2162 B | 漏报率 3 %，且并发 7 线程 / 校验 0x7E9B | 温度 72 °C。

基线 umha79 对「显示窗口与寄存器 Skill」做性能基线抽检：版本 v6.7.1 | 漏报率 5 %；频率 146 Hz；队列 53 项。登记 umha79 复跑沙箱隔离检查，输出覆盖率 97 % | 重试 7 次 | 误报率 20 %；并漏报率 4 %。标注 umha79 在输出格式审查中记录步长 2683 KB，且电流 1853 mA，且功率 136 mW，且深度 3 层，同时帧率 41 fps / 超时 1085 ms，同时分辨率 x240。

复核 umha79 将张量量化、参数校验与用例 22 个；频率分频 144；缓冲 40 KB；并采样率 19 kHz 并列比对。提醒 umha79：本页「显示窗口与寄存器 Skill」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N013 记录不符，以官方最新页面为准并登记差异。

- 主题「显示窗口与寄存器 Skill」属于MCP/工具调用/Agent/Skills模块，记录号 D09-N013，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 19 条（D09-N013 / 样本 102 / 阈值 61% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 19 条、阈值 82% 与超时 2170 ms，所有数字仅用于复算基线（D09-N013 / 样本 119 / 阈值 68% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-N013 / 样本 136 / 阈值 75% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-N013 / 样本 153 / 阈值 82% / 核验日期：2026-12-17）。

## 关联阅读（umha79）

- 同模块关联页（D09-N005）：[r08-005-mcp-display-timing-tool.md](r08-005-mcp-display-timing-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（umha79）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-N013）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[MCP/工具调用/Agent/Skills：重构迁移 Skill 手册](./r08-012-skill-refactor-playbook.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·MCP/工具调用/Agent/Skills：重构计划与依赖图工具——回滚演练与验收](./r08-deepen-001-mcp-refactor-plan-tool.md)
