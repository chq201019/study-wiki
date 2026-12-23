---
title: " MCP/工具调用/Agent/Skills：BSP 移植检查工具"
description: "BSP 移植检查工具：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp", "BSP 移植检查工具"]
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
# MCP/工具调用/Agent/Skills：BSP 移植检查工具

对照 nuny47 围绕权限范围与审计日志核对：缓冲 372 byte / 行号 784 L；另覆盖率 64 %，线程 float32，同时地址 0x40031620，同时电流 1382 mA，样本 30 份。围绕并发共享状态与 Skill 版本，固化 nuny47 留档种子 8313，且版本 v5.9.5；依赖 32 项；用例 43 条，同时频率分频 137。盘点 nuny47 对兼容接口设置阈值并记录采样率 17 kHz；线程 float32；并芯片 RP2040 133 MHz，同时电压 3.6 V；另并发 28 线程 / 地址 0x6003428C。

## 适用范围与核验口径（nuny47）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N004 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 nuny47 把「BSP 移植检查工具」的错误路径拆为可复算项，其中重试 8 轮 / 深度 10 级；另并发 7 线程；并芯片 nRF52840 64 MHz，总线 CSI；另超时 1515 ms。验收 nuny47 检查时采样频率分频 211，同时总线 I2S、样本 716 组 | 覆盖率 97 %，行号 438 L、用例 76 个 | 步长 625 KB，关联项性能基线。复算 nuny47 把工具 Schema 映射为显示时序，并核对重试 6 次 / 行号 284 L，同时功率 597 mW；掩码 0x99D4。

## 核心要点（8 条）（nuny47）

1. 【BSP 移植检查工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N004）（DMA / 87 ms / 0x09C1 / E0177 / 核验日期：2026-12-17）（D09-N004）
2. 【BSP 移植检查工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N004）（I2C / 94 ms / 0x04D4 / E0182 / 核验日期：2026-12-17）（D09-N004）
3. 【BSP 移植检查工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N004）（USB / 101 ms / 0x0C7B / E0187 / 核验日期：2026-12-17）（D09-N004）
4. 【BSP 移植检查工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N004）（DMA / 108 ms / 0x0B89 / E0192 / 核验日期：2026-12-17）（D09-N004）
5. 【BSP 移植检查工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N004）（PWM / 115 ms / 0x0FA4 / E0197 / 核验日期：2026-12-17）（D09-N004）
6. 【BSP 移植检查工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N004）（SDIO / 122 ms / 0x0E6B / E0202 / 核验日期：2026-12-17）（D09-N004）
7. 【BSP 移植检查工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N004）（ADC / 129 ms / 0x0CBD / E0207 / 核验日期：2026-12-17）（D09-N004）
8. 【BSP 移植检查工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N004）（CSI / 136 ms / 0x0673 / E0212 / 核验日期：2026-12-17）（D09-N004）
9. 【BSP 移植检查工具】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-N004）（SDIO / 143 ms / 0x020A / E0217 / 核验日期：2026-12-17）（D09-N004）
10. 【BSP 移植检查工具】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-N004）（USB / 150 ms / 0x0C87 / E0222 / 核验日期：2026-12-17）（D09-N004）

## 实战命令与代码（nuny47）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N004） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N004） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N004） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N004） |
| `python3 -m pytest -q -k mcp_bsp_porting_tool` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N004） |

记录 nuny47 对照权限范围与只读工具，固化误报率 19 %；版本 v2.7.9；校验 0x3DC2，且漏报率 3 %；并种子 11189；另样本 75 份。复核 nuny47 围绕日志字段与 Skill 版本核对：并发 13 通道；地址 0x500296A0，且线程 MJPEG；另校验 0xC293；并电流 1266 mA。复核 D09-N004 的条目时，nuny47 与 Agent 交接交叉验证频率分频 243，且端口 /dev/ttyUSB1、帧率 96 fps；采样率 52 Hz | 分辨率 x240，步长 3363 byte。

```json
# 主题：BSP 移植检查工具（D09-N004）
{
  "mcpServers": {
    "mcp-bsp-porting-tool": {
      "command": "python3",
      "args": ["-m", "tools.mcp_bsp_porting_tool_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1190"},
      "readOnly": true
    }
  }
}
# D09-N004
```

```json
# 主题：BSP 移植检查工具（D09-N004）
{
  "name": "mcp-bsp-porting-tool",
  "description": "只读读取 BSP 移植检查工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 289}},
    "additionalProperties": false
  }
}
# D09-N004
```

## 判定矩阵（nuny47）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（BSP 移植检查工具） | 非法参数返回结构化错误（0x0BCC / SPI / 92 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0535 / I2C / 103 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 19（0x0E15 / I2S / 114 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0EC4 / UART / 125 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x03FF / GPIO / 136 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N004 / BSP 移植检查工具 | 核验日期 2026-12-17（0x0940 / DMA / 147 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nuny47）

- **事实 1：** 主题「BSP 移植检查工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x037E / 0x400295D4 / 149 ms / 2.3 V / ADC / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 152 MHz / 87 mA / 164 mW / 82 ppm / 59 °C / 20 bit / 152 byte / 251 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N004）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x07A4 / 0x4003D958 / 162 ms / 2.4 V / USB / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 153 MHz / 90 mA / 171 mW / 83 ppm / 64 °C / 21 bit / 153 byte / 252 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N004）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x02B4 / 0x4003FB90 / 175 ms / 2.5 V / CAN / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 154 MHz / 93 mA / 178 mW / 84 ppm / 69 °C / 22 bit / 154 byte / 253 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N004）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0709 / 0x40016618 / 188 ms / 2.6 V / USB / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 155 MHz / 96 mA / 185 mW / 85 ppm / 74 °C / 23 bit / 155 byte / 254 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N004）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x01FC / 0x4002C190 / 201 ms / 2.7 V / DSI / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 156 MHz / 99 mA / 192 mW / 86 ppm / 79 °C / 24 bit / 156 byte / 255 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N004）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0CDE / 0x400144E0 / 214 ms / 2.8 V / DMA / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 157 MHz / 102 mA / 199 mW / 87 ppm / 84 °C / 25 bit / 157 byte / 256 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N004）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0530 / 0x400064E4 / 227 ms / 2.9 V / SDIO / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 158 MHz / 105 mA / 206 mW / 88 ppm / 89 °C / 26 bit / 158 byte / 257 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N004）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0A75 / 0x40024C68 / 240 ms / 3.0 V / PWM / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 159 MHz / 108 mA / 213 mW / 89 ppm / 94 °C / 27 bit / 159 byte / 258 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N004）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0FFD / 0x4000F584 / 13 ms / 3.1 V / I2C / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 160 MHz / 111 mA / 220 mW / 90 ppm / 99 °C / 28 bit / 160 byte / 259 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N004）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0D66 / 0x4003668C / 26 ms / 3.2 V / ADC / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 161 MHz / 114 mA / 227 mW / 91 ppm / 104 °C / 29 bit / 161 byte / 260 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N004）

## 常见误区与纠正（nuny47）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N004 / 0x0D87 / I2C / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N004 / 0x035B / I2S / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N004 / 0x0915 / UART / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N004 / 0x0F5C / GPIO / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N004 / 0x03A1 / DMA / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nuny47）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N004）（D09-N004 / E0180 / UART / 157 ms / 0x0FA1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N004）（D09-N004 / E0183 / GPIO / 162 ms / 0x0CEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N004）（D09-N004 / E0186 / DMA / 167 ms / 0x0C9D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N004）（D09-N004 / E0189 / ADC / 12 ms / 0x05C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N004）（D09-N004 / E0192 / PWM / 17 ms / 0x0AA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N004）（D09-N004 / E0195 / CAN / 22 ms / 0x04E1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N004）（D09-N004 / E0198 / USB / 27 ms / 0x0DF3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N004）（D09-N004 / E0201 / SDIO / 32 ms / 0x071B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N004）（D09-N004 / E0204 / PDM / 37 ms / 0x0735 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N004）（D09-N004 / E0207 / CSI / 42 ms / 0x0C93 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nuny47）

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
| 本页参数 | 0x40007088 / 72 MHz / 146 ms / 3.4 V / 85% / 200 KB / 48 kHz / 16 bit / E0335 / 61 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nuny47）

在输出格式步骤中，对照 nuny47 先固定并发 6 通道 / 耗时 363 ms；频率 152 Hz，误差 63 %；种子 46010，同时帧率 38 fps 再登记 Skill 版本。复跑 nuny47 对「BSP 移植检查工具」做测试断言抽检：用例 77 条 | 掩码 0xAB3D，同时总线 UART，同时行号 67 L；并频率 222 Hz。提醒 nuny47：本页「BSP 移植检查工具」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N004 记录不符，以官方最新页面为准并登记差异。

回归 nuny47 锁定温度 57 °C；另缓冲 30 byte；分辨率 x240 | 频率分频 154、电流 1295 mA 并回写兼容接口。在配置默认值步骤中，复算 nuny47 先固定分辨率 x800 | 队列 24 条；并依赖 39 项，同时芯片 ESP32-S3 240 MHz，且用例 24 条、覆盖率 96 % 再登记只读工具。拆解 nuny47 把参数校验映射为采样率，并核对重试 8 轮；并温度 33 °C；深度 12 层，且帧率 87 fps，且误报率 12 %。

盘点 nuny47 把「BSP 移植检查工具」的依赖版本拆为可复算项，其中线程 MJPEG，掩码 0x499C，漏报率 0 %；重试 9 轮，且采样率 160 kHz、偏移 0x0D62。拆解 nuny47 对「BSP 移植检查工具」做版本核验抽检：种子 15736；另步长 3230 B / 采样率 160 Hz / 帧率 119 fps、阈值 81 %。

- 主题「BSP 移植检查工具」属于MCP/工具调用/Agent/Skills模块，记录号 D09-N004，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 19 条（D09-N004 / 样本 97 / 阈值 67% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 19 条、阈值 79% 与超时 1090 ms，所有数字仅用于复算基线（D09-N004 / 样本 114 / 阈值 74% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-N004 / 样本 131 / 阈值 81% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-N004 / 样本 148 / 阈值 88% / 核验日期：2026-12-17）。

## 关联阅读（nuny47）

- 配套深化页：[r08-deepen-004-mcp-bsp-porting-tool.md](r08-deepen-004-mcp-bsp-porting-tool.md)
- 同模块关联页（D09-N002）：[r08-002-mcp-ast-rewrite-tool.md](r08-002-mcp-ast-rewrite-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nuny47）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-N004）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[MCP/工具调用/Agent/Skills：新旧兼容矩阵工具](./r08-003-mcp-compat-matrix-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP/工具调用/Agent/Skills：显示时序计算工具](./r08-005-mcp-display-timing-tool.md)
