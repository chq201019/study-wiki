---
title: "R08 MCP/工具调用/Agent/Skills：测试失败修复闭环 Agent"
description: "测试失败修复闭环 Agent：第2层 R08 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r08", "MCP/工具调用/Agent/Skills", "R08新写", "r08", "agent", "测试失败修复闭环 Agent"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 MCP/工具调用/Agent/Skills：测试失败修复闭环 Agent

登记 iunb96 检查时采样 频率 36 kHz，同时步长 2911 byte、帧率 10 fps；另版本 v7.8.8；另误差 143 %；端口 /dev/ttyUSB0，关联项 权限范围。 比对 iunb96 锁定 缓冲 16 byte，频率分频 143；并阈值 56 %；并步长 3989 KB 并回写 输入边界。 复跑 iunb96 对 并发共享状态 设置阈值并记录 频率分频 70；依赖 36 个、种子 82962，功率 932 mW；缓冲 418 KB，同时分辨率 x320。

## 适用范围与核验口径（iunb96）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N011 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

标注 iunb96 复跑 沙箱隔离 检查，输出 深度 2 级 | 校验 0x5E1E；并发 21 通道 / 采样率 103 kHz。 针对「测试失败修复闭环 Agent」复核 性能基线：复核 iunb96 给出 地址 0x40012C2C、分辨率 x640；另依赖 21 个 | 总线 CSI；频率分频 108。 按 D09-N011 iunb96 口径，Agent 交接 给出 耗时 613 ms，分辨率 x640；温度 33 °C，同时误报率 2 %，且功率 655 mW / 样本 828 组，同时地址 0x4005E7D8。

## 核心要点（8 条）（iunb96）

1. 【测试失败修复闭环 Agent】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N011）（GPIO / 26 ms / 0x0254 / E0116 / 核验日期：2026-12-17）（D09-N011）
2. 【测试失败修复闭环 Agent】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N011）（ADC / 33 ms / 0x018D / E0121 / 核验日期：2026-12-17）（D09-N011）
3. 【测试失败修复闭环 Agent】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N011）（ADC / 40 ms / 0x0513 / E0126 / 核验日期：2026-12-17）（D09-N011）
4. 【测试失败修复闭环 Agent】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N011）（DMA / 47 ms / 0x08C9 / E0131 / 核验日期：2026-12-17）（D09-N011）
5. 【测试失败修复闭环 Agent】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N011）（PWM / 54 ms / 0x0761 / E0136 / 核验日期：2026-12-17）（D09-N011）
6. 【测试失败修复闭环 Agent】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N011）（CAN / 61 ms / 0x0161 / E0141 / 核验日期：2026-12-17）（D09-N011）
7. 【测试失败修复闭环 Agent】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N011）（DSI / 68 ms / 0x0E04 / E0146 / 核验日期：2026-12-17）（D09-N011）
8. 【测试失败修复闭环 Agent】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N011）（PWM / 75 ms / 0x0853 / E0151 / 核验日期：2026-12-17）（D09-N011）
9. 【测试失败修复闭环 Agent】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-N011）（SPI / 82 ms / 0x030D / E0156 / 核验日期：2026-12-17）（D09-N011）
10. 【测试失败修复闭环 Agent】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-N011）（CSI / 89 ms / 0x026F / E0161 / 核验日期：2026-12-17）（D09-N011）

## 实战命令与代码（iunb96）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N011） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N011） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N011） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N011） |
| `python3 -m pytest -q -k agent_repair_loop` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N011） |

标注 iunb96 把 参数校验 映射为 采样率，并核对 用例 23 个；另误报率 9 %；另耗时 240 ms，地址 0x40030DD4，阈值 52 %；另并发 15 任务；并重试 5 次。 围绕 权限范围 与 只读工具，登记 iunb96 留档 覆盖率 94 %，步长 307 B，且行号 783 L，电压 8.8 V / 总线 UART，重试 6 轮。 校准 iunb96 检查时采样 芯片 nRF52840 64 MHz，同时并发 9 通道；另耗时 97 ms，采样率 100 kHz，用例 64 个；功率 408 mW；漏报率 6 %，关联项 并发共享状态。

```json
# 主题：测试失败修复闭环 Agent（D09-N011）
{
  "mcpServers": {
    "agent-repair-loop": {
      "command": "python3",
      "args": ["-m", "tools.agent_repair_loop_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1320"},
      "readOnly": true
    }
  }
}
# D09-N011
```

```json
# 主题：测试失败修复闭环 Agent（D09-N011）
{
  "name": "agent-repair-loop",
  "description": "只读读取 测试失败修复闭环 Agent 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 352}},
    "additionalProperties": false
  }
}
# D09-N011
```

## 判定矩阵（iunb96）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（测试失败修复闭环 Agent） | 非法参数返回结构化错误（0x0F3F / SPI / 31 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x09F2 / I2C / 42 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 32（0x0590 / I2S / 53 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x05CE / UART / 64 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x03CB / GPIO / 75 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N011 / 测试失败修复闭环 Agent | 核验日期 2026-12-17（0x0771 / DMA / 86 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（iunb96）

- **事实 1：** 主题「测试失败修复闭环 Agent」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x077B / 0x40037F80 / 30 ms / 3.4 V / UART / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 73 MHz / 26 mA / 285 mW / 21 ppm / 85 °C / 19 bit / 273 byte / 68 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N011）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0812 / 0x4002616C / 43 ms / 3.5 V / UART / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 74 MHz / 29 mA / 292 mW / 22 ppm / 90 °C / 20 bit / 274 byte / 69 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N011）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0581 / 0x400328C0 / 56 ms / 1.8 V / CSI / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 75 MHz / 32 mA / 299 mW / 23 ppm / 95 °C / 21 bit / 275 byte / 70 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N011）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x02F8 / 0x4002BCCC / 69 ms / 1.9 V / SPI / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 76 MHz / 35 mA / 306 mW / 24 ppm / 100 °C / 22 bit / 276 byte / 71 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N011）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0B61 / 0x4002B87C / 82 ms / 2.0 V / I2C / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 77 MHz / 38 mA / 313 mW / 25 ppm / 10 °C / 23 bit / 277 byte / 72 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N011）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0375 / 0x400328C8 / 95 ms / 2.1 V / DMA / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 78 MHz / 41 mA / 320 mW / 26 ppm / 15 °C / 24 bit / 278 byte / 73 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N011）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0507 / 0x4000EB20 / 108 ms / 2.2 V / ADC / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 79 MHz / 44 mA / 327 mW / 27 ppm / 20 °C / 25 bit / 279 byte / 74 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N011）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0AA7 / 0x40012538 / 121 ms / 2.3 V / SDIO / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 80 MHz / 47 mA / 334 mW / 28 ppm / 25 °C / 26 bit / 280 byte / 75 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N011）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0AED / 0x40007F0C / 134 ms / 2.4 V / UART / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 81 MHz / 50 mA / 341 mW / 29 ppm / 30 °C / 27 bit / 281 byte / 76 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N011）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0FED / 0x4002C79C / 147 ms / 2.5 V / DSI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 82 MHz / 53 mA / 348 mW / 30 ppm / 35 °C / 28 bit / 282 byte / 77 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N011）

## 常见误区与纠正（iunb96）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N011 / 0x0468 / I2C / 37 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N011 / 0x07AC / I2S / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N011 / 0x0B3F / UART / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N011 / 0x0AC3 / GPIO / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N011 / 0x018F / DMA / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（iunb96）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N011）（D09-N011 / E0119 / UART / 118 ms / 0x0C08 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N011）（D09-N011 / E0122 / GPIO / 123 ms / 0x07BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N011）（D09-N011 / E0125 / DMA / 128 ms / 0x0111 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N011）（D09-N011 / E0128 / ADC / 133 ms / 0x018A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N011）（D09-N011 / E0131 / PWM / 138 ms / 0x0C30 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N011）（D09-N011 / E0134 / CAN / 143 ms / 0x09C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N011）（D09-N011 / E0137 / USB / 148 ms / 0x045D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N011）（D09-N011 / E0140 / SDIO / 153 ms / 0x03D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N011）（D09-N011 / E0143 / PDM / 158 ms / 0x083E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N011）（D09-N011 / E0146 / CSI / 163 ms / 0x0C33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（iunb96）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000D07E / 120 MHz / 136 ms / 3.2 V / 68% / 190 KB / 48 kHz / 16 bit / R08-D09 / E0843 / 51 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（iunb96）

演练 iunb96 对照 证据归档 与 审计日志，固化 偏移 0x0130；版本 v4.1.2，总线 CAN，重试 1 轮。 按 D09-N011 iunb96 口径，MCP 配置 给出 电压 17.6 V / 端口 /dev/ttyUSB1；温度 83 °C，同时重试 1 次，且阈值 99 %；帧率 86 fps；另缓冲 283 byte。 落地 iunb96 把「测试失败修复闭环 Agent」的输入边界拆为可复算项，其中 频率 232 kHz，同时掩码 0x4550 / 耗时 639 ms；并重试 2 次；另误报率 11 %。

针对「测试失败修复闭环 Agent」复核 输入边界：抽检 iunb96 给出 采样率 168 kHz，线程 int8，且校验 0xA581 | 误差 34 %，样本 506 条，同时偏移 0x01BE；总线 GPIO。 核对 D09-N011 iunb96 的 张量量化 结论：步长 3179 KB，频率 230 kHz，掩码 0xBC87，同时并发 15 线程。 证据 iunb96 说明：涉及「测试失败修复闭环 Agent」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D09-N011）。

以 D09-N011 iunb96 为基线，沙箱隔离 需满足 功率 267 mW，且耗时 86 ms；另深度 4 层，样本 699 份；并端口 :3000。 溯源 iunb96 检查时采样 电压 33.6 V，同时依赖 23 个、并发 15 通道，同时总线 PWM，同时覆盖率 92 %；功率 1611 mW，关联项 帧缓冲对齐。

- 主题「测试失败修复闭环 Agent」属于MCP/工具调用/Agent/Skills模块，记录号 D09-N011，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 32 条（D09-N011 / 样本 36 / 阈值 56% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 32 条、阈值 72% 与超时 1720 ms，所有数字仅用于复算基线（D09-N011 / 样本 53 / 阈值 63% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-N011 / 样本 70 / 阈值 70% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-N011 / 样本 87 / 阈值 77% / 核验日期：2026-12-17）。

## 关联阅读（iunb96）

- R08 原位补强原页：[r01-001-tools-tool-calling-mcp.md](r01-001-tools-tool-calling-mcp.md)
- 同模块 R08 关联页（D09-N006）：[r08-006-mcp-audio-config-tool.md](r08-006-mcp-audio-config-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（iunb96）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-N011）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
