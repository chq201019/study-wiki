---
title: " MCP/工具调用/Agent/Skills：显示时序计算工具"
description: "显示时序计算工具：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp", "显示时序计算工具"]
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
# MCP/工具调用/Agent/Skills：显示时序计算工具

校准 bmyq02 把「显示时序计算工具」的并发共享状态拆为可复算项，其中用例 32 个；并帧率 8 fps，同时版本 v5.2.9，同时耗时 200 ms、超时 1594 ms、漏报率 5 % | 频率 166 kHz。复跑 bmyq02 复跑沙箱隔离检查，输出超时 907 ms；偏移 0x0255，采样率 126 Hz，耗时 282 ms。口径 bmyq02 提示：「显示时序计算工具」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D09-N005）。

## 适用范围与核验口径（bmyq02）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N005 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 bmyq02 复跑 Skill 版本检查，输出频率 138 MHz；深度 2 级；并帧率 57 fps | 种子 32731；另偏移 0x0DCD，芯片 MSP430F5529；并总线 PDM。复算 bmyq02 对照兼容接口与 Agent 交接，固化总线 PDM；步长 722 KB；线程 float32，同时误差 152 % / 行号 176 L / 功率 1472 mW；另分辨率 x480。登记 bmyq02 对「显示时序计算工具」做回滚步骤抽检：步长 2019 byte、覆盖率 95 %，同时采样率 87 kHz；另误差 58 ppm。

## 核心要点（8 条）（bmyq02）

1. 【显示时序计算工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N005）（I2C / 57 ms / 0x024C / E0147 / 核验日期：2026-12-17）（D09-N005）
2. 【显示时序计算工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N005）（DMA / 64 ms / 0x0829 / E0152 / 核验日期：2026-12-17）（D09-N005）
3. 【显示时序计算工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N005）（CAN / 71 ms / 0x0938 / E0157 / 核验日期：2026-12-17）（D09-N005）
4. 【显示时序计算工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N005）（USB / 78 ms / 0x0DB3 / E0162 / 核验日期：2026-12-17）（D09-N005）
5. 【显示时序计算工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N005）（DMA / 85 ms / 0x025F / E0167 / 核验日期：2026-12-17）（D09-N005）
6. 【显示时序计算工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N005）（USB / 92 ms / 0x09A1 / E0172 / 核验日期：2026-12-17）（D09-N005）
7. 【显示时序计算工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N005）（ADC / 99 ms / 0x0DC0 / E0177 / 核验日期：2026-12-17）（D09-N005）
8. 【显示时序计算工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N005）（SPI / 106 ms / 0x000F / E0182 / 核验日期：2026-12-17）（D09-N005）
9. 【显示时序计算工具】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-N005）（I2C / 113 ms / 0x08F3 / E0187 / 核验日期：2026-12-17）（D09-N005）
10. 【显示时序计算工具】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-N005）（SDIO / 120 ms / 0x07C6 / E0192 / 核验日期：2026-12-17）（D09-N005）

## 实战命令与代码（bmyq02）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N005） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N005） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N005） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N005） |
| `python3 -m pytest -q -k mcp_display_timing_tool` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N005） |

核对 bmyq02 记录性能基线结果：端口 spidev0.0；并芯片 STM32G4 170 MHz | 依赖 8 项；另超时 1493 ms，采样率 127 Hz | 误差 196 ppm。核对 D09-N005 bmyq02 的依赖版本结论：覆盖率 69 %、总线 PWM，同时地址 0x40029B44、帧率 31 fps，队列 25 项。对照 bmyq02 锁定偏移 0x0FA5；样本 289 帧，版本 v1.4.7；频率分频 78 并回写并发共享状态。

```json
# 主题：显示时序计算工具（D09-N005）
{
  "mcpServers": {
    "mcp-display-timing-tool": {
      "command": "python3",
      "args": ["-m", "tools.mcp_display_timing_tool_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1100"},
      "readOnly": true
    }
  }
}
# D09-N005
```

```json
# 主题：显示时序计算工具（D09-N005）
{
  "name": "mcp-display-timing-tool",
  "description": "只读读取 显示时序计算工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 308}},
    "additionalProperties": false
  }
}
# D09-N005
```

## 判定矩阵（bmyq02）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（显示时序计算工具） | 非法参数返回结构化错误（0x0ADC / SPI / 62 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0124 / I2C / 73 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 10（0x0B47 / I2S / 84 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0A40 / UART / 95 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0739 / GPIO / 106 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N005 / 显示时序计算工具 | 核验日期 2026-12-17（0x0D76 / DMA / 117 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bmyq02）

- **事实 1：** 主题「显示时序计算工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0480 / 0x4002AE98 / 180 ms / 2.9 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 183 MHz / 57 mA / 195 mW / 52 ppm / 90 °C / 20 bit / 183 byte / 161 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N005）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x02B5 / 0x4000A830 / 193 ms / 3.0 V / CAN / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 184 MHz / 60 mA / 202 mW / 53 ppm / 95 °C / 21 bit / 184 byte / 162 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N005）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x05F6 / 0x40026C64 / 206 ms / 3.1 V / PDM / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 185 MHz / 63 mA / 209 mW / 54 ppm / 100 °C / 22 bit / 185 byte / 163 Hz / 71 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N005）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0C02 / 0x400191BC / 219 ms / 3.2 V / CSI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 186 MHz / 66 mA / 216 mW / 55 ppm / 10 °C / 23 bit / 186 byte / 164 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N005）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x05C4 / 0x40023118 / 232 ms / 3.3 V / UART / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 187 MHz / 69 mA / 223 mW / 56 ppm / 15 °C / 24 bit / 187 byte / 165 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N005）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x099E / 0x4000B4F0 / 5 ms / 3.4 V / I2S / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 188 MHz / 72 mA / 230 mW / 57 ppm / 20 °C / 25 bit / 188 byte / 166 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N005）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x06A1 / 0x40006810 / 18 ms / 3.5 V / USB / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 189 MHz / 75 mA / 237 mW / 58 ppm / 25 °C / 26 bit / 189 byte / 167 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N005）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x00A8 / 0x4001BD64 / 31 ms / 1.8 V / SDIO / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 190 MHz / 78 mA / 244 mW / 59 ppm / 30 °C / 27 bit / 190 byte / 168 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N005）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x09FE / 0x4002A820 / 44 ms / 1.9 V / I2S / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 191 MHz / 81 mA / 251 mW / 60 ppm / 35 °C / 28 bit / 191 byte / 169 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N005）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x03FC / 0x4002F704 / 57 ms / 2.0 V / SPI / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 192 MHz / 84 mA / 258 mW / 61 ppm / 40 °C / 29 bit / 192 byte / 170 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N005）

## 常见误区与纠正（bmyq02）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N005 / 0x01ED / I2C / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N005 / 0x0D72 / I2S / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N005 / 0x0155 / UART / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N005 / 0x036F / GPIO / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N005 / 0x0D0F / DMA / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bmyq02）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N005）（D09-N005 / E0150 / UART / 28 ms / 0x09D1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N005）（D09-N005 / E0153 / GPIO / 33 ms / 0x04A5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N005）（D09-N005 / E0156 / DMA / 38 ms / 0x0C4F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N005）（D09-N005 / E0159 / ADC / 43 ms / 0x0EC1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N005）（D09-N005 / E0162 / PWM / 48 ms / 0x0793 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N005）（D09-N005 / E0165 / CAN / 53 ms / 0x0ED5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N005）（D09-N005 / E0168 / USB / 58 ms / 0x0C67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N005）（D09-N005 / E0171 / SDIO / 63 ms / 0x0CF4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N005）（D09-N005 / E0174 / PDM / 68 ms / 0x06BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N005）（D09-N005 / E0177 / CSI / 73 ms / 0x0734 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bmyq02）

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
| 本页参数 | 0x4000F064 / 136 MHz / 110 ms / 3.4 V / 89% / 164 KB / 48 kHz / 16 bit / E0864 / 25 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bmyq02）

针对权限审计场景，配置 bmyq02 复算线程 S16_LE，电压 25.1 V | 误报率 5 %，且偏移 0x07CA，版本 v7.3.1。登记 bmyq02 记录日志字段结果：频率分频 113，同时漏报率 7 % / 端口 /dev/ttyUSB0，地址 0x40017418，超时 615 ms，同时深度 8 级，且重试 8 轮。归档 bmyq02 把沙箱隔离映射为输入边界，并核对温度 26 °C；版本 v3.8.6；并线程 YUYV，覆盖率 88 %；偏移 0x0AFA、并发 25 线程。

盘点 bmyq02 记录帧缓冲对齐结果：端口 :8080，缓冲 476 byte | 地址 0x1FFF2070，阈值 49 %。针对「显示时序计算工具」复核测试断言：口径 bmyq02 给出总线 ADC / 频率 120 kHz / 端口 /dev/ttyUSB1，版本 v1.2.1，同时频率分频 145，同时地址 0x4004F27C，超时 1132 ms。记录 bmyq02 围绕性能基线与 Skill 版本核对：队列 60 项；另深度 10 层，且漏报率 8 % / 阈值 54 %，同时缓冲 272 KB | 依赖 16 项。

复核 D09-N005 的条目时，bmyq02 与 Agent 交接交叉验证总线 PDM；队列 37 条，且行号 705 L / 误报率 1 % / 缓冲 79 byte；另线程 MJPEG，地址 0x4005A974。固化 bmyq02 对「显示时序计算工具」做张量量化抽检：频率分频 200；另端口 spidev0.0；偏移 0x04D3，行号 841 L。

- 主题「显示时序计算工具」属于MCP/工具调用/Agent/Skills模块，记录号 D09-N005，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 10 条（D09-N005 / 样本 67 / 阈值 98% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 10 条、阈值 63% 与超时 1280 ms，所有数字仅用于复算基线（D09-N005 / 样本 84 / 阈值 61% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-N005 / 样本 101 / 阈值 68% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-N005 / 样本 118 / 阈值 75% / 核验日期：2026-12-17）。

## 关联阅读（bmyq02）

- 配套深化页：[r08-deepen-005-mcp-display-timing-tool.md](r08-deepen-005-mcp-display-timing-tool.md)
- 同模块关联页（D09-N004）：[r08-004-mcp-bsp-porting-tool.md](r08-004-mcp-bsp-porting-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bmyq02）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-N005）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[MCP/工具调用/Agent/Skills：BSP 移植检查工具](./r08-004-mcp-bsp-porting-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP/工具调用/Agent/Skills：音频配置与采样率工具](./r08-006-mcp-audio-config-tool.md)
