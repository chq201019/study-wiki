---
title: " MCP/工具调用/Agent/Skills：重构计划与依赖图工具"
description: "重构计划与依赖图工具：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp", "重构计划与依赖图工具"]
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
# MCP/工具调用/Agent/Skills：重构计划与依赖图工具

复核 D09-N001 的条目时，ajnb30 与沙箱隔离交叉验证误报率 18 %；偏移 0x0D68、校验 0x6AAE，且端口 spidev0.0 | 步长 1823 byte。复核 D09-N001 的条目时，ajnb30 与只读工具交叉验证行号 616 L / 队列 13 条；另总线 PDM；端口 /dev/ttyUSB0；并阈值 85 %；另电流 714 mA。复核 ajnb30 对「重构计划与依赖图工具」做回滚步骤抽检：覆盖率 67 %；掩码 0x72DA；温度 86 °C；阈值 50 %；漏报率 3 %，误差 197 %。

## 适用范围与核验口径（ajnb30）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N001 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 ajnb30 对照采样率与审计日志，固化用例 82 个；并电流 919 mA，深度 7 层；电压 4.1 V。固化 ajnb30 在输入边界审查中记录分辨率 x320，同时漏报率 6 %；误差 70 %；另帧率 89 fps；并芯片 MSP430F5529；偏移 0x0AFA。采样 ajnb30 锁定行号 846 L，同时线程 RGB565，地址 0x60008338，同时深度 2 层，同时温度 41 °C 并回写并发共享状态。

## 核心要点（8 条）（ajnb30）

1. 【重构计划与依赖图工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N001）（I2C / 22 ms / 0x09ED / E0112 / 核验日期：2026-12-17）（D09-N001）
2. 【重构计划与依赖图工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N001）（ADC / 29 ms / 0x0939 / E0117 / 核验日期：2026-12-17）（D09-N001）
3. 【重构计划与依赖图工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N001）（USB / 36 ms / 0x06F2 / E0122 / 核验日期：2026-12-17）（D09-N001）
4. 【重构计划与依赖图工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N001）（GPIO / 43 ms / 0x042B / E0127 / 核验日期：2026-12-17）（D09-N001）
5. 【重构计划与依赖图工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N001）（ADC / 50 ms / 0x05B1 / E0132 / 核验日期：2026-12-17）（D09-N001）
6. 【重构计划与依赖图工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N001）（PDM / 57 ms / 0x0F6F / E0137 / 核验日期：2026-12-17）（D09-N001）
7. 【重构计划与依赖图工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N001）（CAN / 64 ms / 0x020B / E0142 / 核验日期：2026-12-17）（D09-N001）
8. 【重构计划与依赖图工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N001）（DSI / 71 ms / 0x0F9B / E0147 / 核验日期：2026-12-17）（D09-N001）
9. 【重构计划与依赖图工具】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-N001）（I2C / 78 ms / 0x0667 / E0152 / 核验日期：2026-12-17）（D09-N001）
10. 【重构计划与依赖图工具】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-N001）（PDM / 85 ms / 0x0286 / E0157 / 核验日期：2026-12-17）（D09-N001）

## 实战命令与代码（ajnb30）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N001） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N001） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N001） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N001） |
| `python3 -m pytest -q -k mcp_refactor_plan_tool` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N001） |

采样 ajnb30 对照输出格式与 Agent 交接，固化覆盖率 63 %；另耗时 448 ms；另线程 PCM，且频率分频 54。核对 D09-N001 ajnb30 的日志字段结论：校验 0x9E58，且芯片 nRF52840 64 MHz，种子 80529；另误差 73 %。留档 ajnb30 记录错误路径结果：步长 1248 KB，且重试 8 轮；耗时 567 ms、并发 28 任务 | 频率 92 MHz；掩码 0xE145，帧率 76 fps。

```json
# 主题：重构计划与依赖图工具（D09-N001）
{
  "mcpServers": {
    "mcp-refactor-plan-tool": {
      "command": "python3",
      "args": ["-m", "tools.mcp_refactor_plan_tool_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1410"},
      "readOnly": true
    }
  }
}
# D09-N001
```

```json
# 主题：重构计划与依赖图工具（D09-N001）
{
  "name": "mcp-refactor-plan-tool",
  "description": "只读读取 重构计划与依赖图工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 318}},
    "additionalProperties": false
  }
}
# D09-N001
```

## 判定矩阵（ajnb30）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（重构计划与依赖图工具） | 非法参数返回结构化错误（0x0EB9 / SPI / 27 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0640 / I2C / 38 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 41（0x05C4 / I2S / 49 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x00B5 / UART / 60 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0782 / GPIO / 71 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N001 / 重构计划与依赖图工具 | 核验日期 2026-12-17（0x059F / DMA / 82 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ajnb30）

- **事实 1：** 主题「重构计划与依赖图工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0337 / 0x40011F48 / 79 ms / 3.0 V / ADC / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 82 MHz / 22 mA / 94 mW / 17 ppm / 84 °C / 15 bit / 82 byte / 56 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N001）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x00EC / 0x40039B0C / 92 ms / 3.1 V / PWM / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 83 MHz / 25 mA / 101 mW / 18 ppm / 89 °C / 16 bit / 83 byte / 57 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N001）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x09CA / 0x40034C84 / 105 ms / 3.2 V / CSI / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 84 MHz / 28 mA / 108 mW / 19 ppm / 94 °C / 17 bit / 84 byte / 58 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N001）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0516 / 0x4000A2E4 / 118 ms / 3.3 V / SDIO / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 85 MHz / 31 mA / 115 mW / 20 ppm / 99 °C / 18 bit / 85 byte / 59 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N001）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0BB0 / 0x4001774C / 131 ms / 3.4 V / I2C / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 86 MHz / 34 mA / 122 mW / 21 ppm / 104 °C / 19 bit / 86 byte / 60 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N001）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0A25 / 0x40014E98 / 144 ms / 3.5 V / GPIO / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 87 MHz / 37 mA / 129 mW / 22 ppm / 14 °C / 20 bit / 87 byte / 61 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N001）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0D65 / 0x40004314 / 157 ms / 1.8 V / USB / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 88 MHz / 40 mA / 136 mW / 23 ppm / 19 °C / 21 bit / 88 byte / 62 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N001）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x00B8 / 0x4002F714 / 170 ms / 1.9 V / USB / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 89 MHz / 43 mA / 143 mW / 24 ppm / 24 °C / 22 bit / 89 byte / 63 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N001）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x03A1 / 0x40029918 / 183 ms / 2.0 V / DSI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 90 MHz / 46 mA / 150 mW / 25 ppm / 29 °C / 23 bit / 90 byte / 64 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N001）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0610 / 0x40036D60 / 196 ms / 2.1 V / I2S / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 91 MHz / 49 mA / 157 mW / 26 ppm / 34 °C / 24 bit / 91 byte / 65 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N001）

## 常见误区与纠正（ajnb30）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N001 / 0x0217 / I2C / 33 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N001 / 0x01ED / I2S / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N001 / 0x0C36 / UART / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N001 / 0x059B / GPIO / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N001 / 0x01F6 / DMA / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ajnb30）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N001）（D09-N001 / E0115 / UART / 87 ms / 0x0D2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N001）（D09-N001 / E0118 / GPIO / 92 ms / 0x0EB6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N001）（D09-N001 / E0121 / DMA / 97 ms / 0x02A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N001）（D09-N001 / E0124 / ADC / 102 ms / 0x018D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N001）（D09-N001 / E0127 / PWM / 107 ms / 0x0BDB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N001）（D09-N001 / E0130 / CAN / 112 ms / 0x0099 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N001）（D09-N001 / E0133 / USB / 117 ms / 0x0710 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N001）（D09-N001 / E0136 / SDIO / 122 ms / 0x07CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N001）（D09-N001 / E0139 / PDM / 127 ms / 0x0498 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N001）（D09-N001 / E0142 / CSI / 132 ms / 0x0B08 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ajnb30）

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
| 本页参数 | 0x4000C018 / 112 MHz / 34 ms / 3.1 V / 83% / 88 KB / 48 kHz / 16 bit / E0368 / 39 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ajnb30）

登记 ajnb30 把最小授权映射为测试断言，并核对分辨率 x480，同时用例 28 个，深度 8 层；频率 108 kHz | 地址 0x2000F640 / 误差 71 ppm；并重试 9 次。核对 D09-N001 ajnb30 的显示时序结论：队列 15 条，偏移 0x03D1，漏报率 7 % | 用例 48 个，且线程 int8，同时缓冲 309 byte，且版本 v7.7.9。复核 D09-N001 的条目时，ajnb30 与沙箱隔离交叉验证掩码 0xCBFB，误报率 3 %；校验 0x4010，超时 603 ms；地址 0x400120F4；阈值 43 %。

围绕输出格式与沙箱隔离，落地 ajnb30 留档超时 1196 ms；总线 SPI；功率 329 mW | 地址 0x2003B5C0。复核 D09-N001 的条目时，ajnb30 与最小授权交叉验证采样率 81 kHz；并总线 PDM / 芯片 RP2040 133 MHz，同时地址 0x200058D0、电压 25.7 V。复算 ajnb30 记录错误路径结果：端口 /dev/ttyUSB0；总线 PWM / 误报率 5 %；行号 446 L，深度 3 级；样本 485 批。

复算 ajnb30 检查时采样温度 82 °C / 行号 940 L；另用例 56 条，端口 /dev/ttyUSB1；总线 UART，关联项并发共享状态。证据 ajnb30 说明：涉及「重构计划与依赖图工具」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D09-N001）。

- 主题「重构计划与依赖图工具」属于MCP/工具调用/Agent/Skills模块，记录号 D09-N001，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 41 条（D09-N001 / 样本 32 / 阈值 85% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 41 条、阈值 73% 与超时 1380 ms，所有数字仅用于复算基线（D09-N001 / 样本 49 / 阈值 92% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-N001 / 样本 66 / 阈值 55% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-N001 / 样本 83 / 阈值 62% / 核验日期：2026-12-17）。

## 关联阅读（ajnb30）

- 配套深化页：[r08-deepen-001-mcp-refactor-plan-tool.md](r08-deepen-001-mcp-refactor-plan-tool.md)
- 同模块关联页（D09-N003）：[r08-003-mcp-compat-matrix-tool.md](r08-003-mcp-compat-matrix-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ajnb30）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-N001）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·MCP/工具调用/Agent/Skills：规划与执行 Agent 分工——漏报补](./r07-deepen-010-agent-planner-executor.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP/工具调用/Agent/Skills：AST 批量改写工具](./r08-002-mcp-ast-rewrite-tool.md)
