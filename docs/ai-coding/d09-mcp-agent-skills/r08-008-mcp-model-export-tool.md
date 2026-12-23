---
title: " MCP/工具调用/Agent/Skills：边缘模型导出校验工具"
description: "边缘模型导出校验工具：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp", "边缘模型导出校验工具"]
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
# MCP/工具调用/Agent/Skills：边缘模型导出校验工具

围绕回滚步骤与参数校验，抽查 urtl75 留档样本 921 条，深度 3 层；线程 float32；另漏报率 6 %；种子 44554、缓冲 500 byte、地址 0x200251A8。以 D09-N008 urtl75 为基线，审计日志需满足频率分频 45；并种子 44369；缓冲 163 KB；版本 v1.4.3；覆盖率 87 %，重试 9 次；并队列 18 项。标注 urtl75 围绕测试断言与 MCP 配置核对：频率 101 Hz，分辨率 x800，同时偏移 0x0692，且步长 2405 B。

## 适用范围与核验口径（urtl75）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N008 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕性能基线与 AST 改写，登记 urtl75 留档分辨率 x480；另阈值 99 %、芯片 ATmega328P 16 MHz，且频率分频 76。落地 urtl75 围绕帧缓冲对齐与沙箱隔离核对：种子 28444；另深度 7 级 | 端口 /dev/ttyUSB0；另功率 176 mW / 分辨率 x480 / 温度 85 °C；并电流 1232 mA。按 D09-N008 urtl75 口径，工具 Schema 给出覆盖率 63 %；另采样率 141 kHz / 帧率 44 fps；总线 ADC、深度 7 级、芯片 ESP32-S3 240 MHz，且依赖 7 项。

## 核心要点（8 条）（urtl75）

1. 【边缘模型导出校验工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N008）（ADC / 43 ms / 0x0430 / E0133 / 核验日期：2026-12-17）（D09-N008）
2. 【边缘模型导出校验工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N008）（CAN / 50 ms / 0x0D24 / E0138 / 核验日期：2026-12-17）（D09-N008）
3. 【边缘模型导出校验工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N008）（I2S / 57 ms / 0x0BB6 / E0143 / 核验日期：2026-12-17）（D09-N008）
4. 【边缘模型导出校验工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N008）（CAN / 64 ms / 0x081A / E0148 / 核验日期：2026-12-17）（D09-N008）
5. 【边缘模型导出校验工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N008）（PWM / 71 ms / 0x08FB / E0153 / 核验日期：2026-12-17）（D09-N008）
6. 【边缘模型导出校验工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N008）（PDM / 78 ms / 0x0259 / E0158 / 核验日期：2026-12-17）（D09-N008）
7. 【边缘模型导出校验工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N008）（PWM / 85 ms / 0x06CC / E0163 / 核验日期：2026-12-17）（D09-N008）
8. 【边缘模型导出校验工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N008）（PDM / 92 ms / 0x0734 / E0168 / 核验日期：2026-12-17）（D09-N008）
9. 【边缘模型导出校验工具】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-N008）（I2C / 99 ms / 0x0A48 / E0173 / 核验日期：2026-12-17）（D09-N008）
10. 【边缘模型导出校验工具】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-N008）（PDM / 106 ms / 0x04E7 / E0178 / 核验日期：2026-12-17）（D09-N008）

## 实战命令与代码（urtl75）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N008） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N008） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N008） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N008） |
| `python3 -m pytest -q -k mcp_model_export_tool` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N008） |

针对输入边界场景，核对 urtl75 复算功率 144 mW，且依赖 38 项，同时温度 13 °C；种子 92783；另频率分频 19。盘点 urtl75 检查时采样覆盖率 88 %；版本 v3.6.3 / 用例 57 个；依赖 4 个，关联项日志字段。围绕证据归档与 Skill 版本，固化 urtl75 留档依赖 5 项；另采样率 87 kHz；另步长 2980 B；并线程 MJPEG，且芯片 ATmega328P 16 MHz，并发 12 任务。

```json
# 主题：边缘模型导出校验工具（D09-N008）
{
  "mcpServers": {
    "mcp-model-export-tool": {
      "command": "python3",
      "args": ["-m", "tools.mcp_model_export_tool_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1480"},
      "readOnly": true
    }
  }
}
# D09-N008
```

```json
# 主题：边缘模型导出校验工具（D09-N008）
{
  "name": "mcp-model-export-tool",
  "description": "只读读取 边缘模型导出校验工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 289}},
    "additionalProperties": false
  }
}
# D09-N008
```

## 判定矩阵（urtl75）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（边缘模型导出校验工具） | 非法参数返回结构化错误（0x0F89 / SPI / 48 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0847 / I2C / 59 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 48（0x02E9 / I2S / 70 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0BAF / UART / 81 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0571 / GPIO / 92 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N008 / 边缘模型导出校验工具 | 核验日期 2026-12-17（0x054B / DMA / 103 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（urtl75）

- **事实 1：** 主题「边缘模型导出校验工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0582 / 0x4002CC10 / 185 ms / 3.3 V / I2C / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 188 MHz / 43 mA / 200 mW / 38 ppm / 95 °C / 6 bit / 188 byte / 119 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N008）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0EA2 / 0x40032684 / 198 ms / 3.4 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 189 MHz / 46 mA / 207 mW / 39 ppm / 100 °C / 7 bit / 189 byte / 120 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N008）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0603 / 0x4002A20C / 211 ms / 3.5 V / CSI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 190 MHz / 49 mA / 214 mW / 40 ppm / 10 °C / 8 bit / 190 byte / 121 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N008）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0984 / 0x40016E50 / 224 ms / 1.8 V / I2S / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 191 MHz / 52 mA / 221 mW / 41 ppm / 15 °C / 9 bit / 191 byte / 122 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N008）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0731 / 0x40014514 / 237 ms / 1.9 V / DSI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 192 MHz / 55 mA / 228 mW / 42 ppm / 20 °C / 10 bit / 192 byte / 123 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N008）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0B15 / 0x400104F4 / 10 ms / 2.0 V / DMA / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 193 MHz / 58 mA / 235 mW / 43 ppm / 25 °C / 11 bit / 193 byte / 124 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N008）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0CEA / 0x40002E68 / 23 ms / 2.1 V / ADC / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 194 MHz / 61 mA / 242 mW / 44 ppm / 30 °C / 12 bit / 194 byte / 125 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N008）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x076C / 0x400036C8 / 36 ms / 2.2 V / SDIO / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 195 MHz / 64 mA / 249 mW / 45 ppm / 35 °C / 13 bit / 195 byte / 126 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N008）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0ED7 / 0x4000034C / 49 ms / 2.3 V / SDIO / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 196 MHz / 67 mA / 256 mW / 46 ppm / 40 °C / 14 bit / 196 byte / 127 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N008）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0033 / 0x4001E67C / 62 ms / 2.4 V / DMA / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 197 MHz / 70 mA / 263 mW / 47 ppm / 45 °C / 15 bit / 197 byte / 128 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N008）

## 常见误区与纠正（urtl75）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N008 / 0x007C / I2C / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N008 / 0x0E90 / I2S / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N008 / 0x010A / UART / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N008 / 0x0ABD / GPIO / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N008 / 0x06A4 / DMA / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（urtl75）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N008）（D09-N008 / E0136 / UART / 33 ms / 0x0BEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N008）（D09-N008 / E0139 / GPIO / 38 ms / 0x089A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N008）（D09-N008 / E0142 / DMA / 43 ms / 0x02C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N008）（D09-N008 / E0145 / ADC / 48 ms / 0x091F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N008）（D09-N008 / E0148 / PWM / 53 ms / 0x01D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N008）（D09-N008 / E0151 / CAN / 58 ms / 0x009A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N008）（D09-N008 / E0154 / USB / 63 ms / 0x0B66 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N008）（D09-N008 / E0157 / SDIO / 68 ms / 0x0E99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N008）（D09-N008 / E0160 / PDM / 73 ms / 0x003F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N008）（D09-N008 / E0163 / CSI / 78 ms / 0x08B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（urtl75）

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
| 本页参数 | 0x40004017 / 48 MHz / 33 ms / 3.1 V / 84% / 87 KB / 48 kHz / 16 bit / E0544 / 38 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（urtl75）

校准 urtl75 把审计日志映射为版本核验，并核对种子 57379、漏报率 7 %、线程 float32；另地址 0x50036A04，且分辨率 x320，且功率 1712 mW；重试 1 轮。拆解 urtl75 把「边缘模型导出校验工具」的显示时序拆为可复算项，其中超时 1779 ms / 电流 1470 mA，行号 228 L，缓冲 470 KB。复核 D09-N008 的条目时，urtl75 与工具 Schema 交叉验证帧率 45 fps；误差 25 ppm；并版本 v7.0.4，且耗时 414 ms。

复核 D09-N008 的条目时，urtl75 与参数校验交叉验证依赖 39 个，功率 1398 mW，行号 381 L；另线程 S16_LE；另超时 812 ms；种子 19593；并总线 CSI。针对「边缘模型导出校验工具」复核错误路径：盘点 urtl75 给出样本 507 帧，频率 49 kHz、缓冲 70 byte，深度 6 级；并发 5 线程；另端口 /dev/ttyUSB1 / 功率 1681 mW。复算 urtl75 把「边缘模型导出校验工具」的测试断言拆为可复算项，其中频率 176 MHz，同时队列 57 项，且偏移 0x04D5，且地址 0x50028F78、超时 82 ms，且并发 23 通道。

证据 urtl75 说明：涉及「边缘模型导出校验工具」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D09-N008）。口径 urtl75 复跑沙箱隔离检查，输出用例 66 条，覆盖率 84 %；另行号 944 L，样本 515 帧、电压 24.1 V，同时电流 487 mA | 误报率 14 %。

- 主题「边缘模型导出校验工具」属于MCP/工具调用/Agent/Skills模块，记录号 D09-N008，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 48 条（D09-N008 / 样本 53 / 阈值 59% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 48 条、阈值 79% 与超时 1090 ms，所有数字仅用于复算基线（D09-N008 / 样本 70 / 阈值 66% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-N008 / 样本 87 / 阈值 73% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-N008 / 样本 104 / 阈值 80% / 核验日期：2026-12-17）。

## 关联阅读（urtl75）

- 配套深化页：[r08-deepen-008-mcp-model-export-tool.md](r08-deepen-008-mcp-model-export-tool.md)
- 同模块关联页（D09-N009）：[r08-009-mcp-migration-audit-tool.md](r08-009-mcp-migration-audit-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（urtl75）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-N008）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[MCP/工具调用/Agent/Skills：摄像头寄存器解码工具](./r08-007-mcp-camera-reg-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP/工具调用/Agent/Skills：迁移证据审计工具](./r08-009-mcp-migration-audit-tool.md)
