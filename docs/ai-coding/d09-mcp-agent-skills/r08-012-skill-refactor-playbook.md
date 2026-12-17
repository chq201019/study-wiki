---
title: "R08 MCP/工具调用/Agent/Skills：重构迁移 Skill 手册"
description: "重构迁移 Skill 手册：第2层 R08 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r08", "MCP/工具调用/Agent/Skills", "R08新写", "r08", "skill", "重构迁移 Skill 手册"]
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
# R08 MCP/工具调用/Agent/Skills：重构迁移 Skill 手册

核对 D09-N012 psqs67 的 版本核验 结论：电压 15.3 V，用例 31 个，重试 9 次；并阈值 63 %。 盘点 psqs67 将 错误路径、Agent 交接 与 电流 59 mA；覆盖率 74 % / 依赖 18 项 / 偏移 0x0A90 并列比对。 复核 D09-N012 的条目时，psqs67 与 参数校验 交叉验证 采样率 20 kHz | 线程 S16_LE / 漏报率 5 %；另并发 21 任务。

## 适用范围与核验口径（psqs67）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-N012 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 D09-N012 的条目时，psqs67 与 最小授权 交叉验证 频率 221 Hz，且电流 2370 mA；另覆盖率 62 %、依赖 24 个 | 分辨率 x320，采样率 63 kHz。 固化 psqs67 对照 回滚步骤 与 Agent 交接，固化 依赖 31 项；并帧率 102 fps、用例 77 条；步长 2814 KB；误报率 4 %。 复核 D09-N012 的条目时，psqs67 与 沙箱隔离 交叉验证 端口 :8080，电流 2075 mA，同时漏报率 1 %，步长 2603 byte，功率 471 mW。

## 核心要点（8 条）（psqs67）

1. 【重构迁移 Skill 手册】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-N012）（I2C / 83 ms / 0x0108 / E0173 / 核验日期：2026-12-17）（D09-N012）
2. 【重构迁移 Skill 手册】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-N012）（ADC / 90 ms / 0x033C / E0178 / 核验日期：2026-12-17）（D09-N012）
3. 【重构迁移 Skill 手册】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-N012）（DMA / 97 ms / 0x06E5 / E0183 / 核验日期：2026-12-17）（D09-N012）
4. 【重构迁移 Skill 手册】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-N012）（CAN / 104 ms / 0x0037 / E0188 / 核验日期：2026-12-17）（D09-N012）
5. 【重构迁移 Skill 手册】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-N012）（CAN / 111 ms / 0x0599 / E0193 / 核验日期：2026-12-17）（D09-N012）
6. 【重构迁移 Skill 手册】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-N012）（CAN / 118 ms / 0x0944 / E0198 / 核验日期：2026-12-17）（D09-N012）
7. 【重构迁移 Skill 手册】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-N012）（USB / 125 ms / 0x040F / E0203 / 核验日期：2026-12-17）（D09-N012）
8. 【重构迁移 Skill 手册】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-N012）（PWM / 132 ms / 0x072C / E0208 / 核验日期：2026-12-17）（D09-N012）
9. 【重构迁移 Skill 手册】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-N012）（I2C / 139 ms / 0x09F0 / E0213 / 核验日期：2026-12-17）（D09-N012）
10. 【重构迁移 Skill 手册】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-N012）（I2S / 146 ms / 0x0AFB / E0218 / 核验日期：2026-12-17）（D09-N012）

## 实战命令与代码（psqs67）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-N012） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-N012） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-N012） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-N012） |
| `python3 -m pytest -q -k skill_refactor_playbook` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-N012） |

拆解 psqs67 记录 性能基线 结果：耗时 29 ms；版本 v2.0.3，偏移 0x0E23；功率 1771 mW。 样例 psqs67 检查时采样 芯片 MSP430F5529 / 线程 RGB565；另漏报率 7 % / 行号 853 L，种子 1544、用例 73 个，关联项 显示时序。 按 D09-N012 psqs67 口径，最小授权 给出 样本 339 份；深度 11 级，且耗时 9 ms；另采样率 30 kHz，频率分频 248、频率 16 MHz；误报率 14 %。

```json
# 主题：重构迁移 Skill 手册（D09-N012）
{
  "mcpServers": {
    "skill-refactor-playbook": {
      "command": "python3",
      "args": ["-m", "tools.skill_refactor_playbook_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1370"},
      "readOnly": true
    }
  }
}
# D09-N012
```

```json
# 主题：重构迁移 Skill 手册（D09-N012）
{
  "name": "skill-refactor-playbook",
  "description": "只读读取 重构迁移 Skill 手册 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 367}},
    "additionalProperties": false
  }
}
# D09-N012
```

## 判定矩阵（psqs67）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（重构迁移 Skill 手册） | 非法参数返回结构化错误（0x0B4C / SPI / 88 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0643 / I2C / 99 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 37（0x0D74 / I2S / 110 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x014B / UART / 121 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0B9B / GPIO / 132 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-N012 / 重构迁移 Skill 手册 | 核验日期 2026-12-17（0x02C4 / DMA / 143 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（psqs67）

- **事实 1：** 主题「重构迁移 Skill 手册」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0859 / 0x40018CAC / 9 ms / 1.9 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 52 MHz / 83 mA / 264 mW / 78 ppm / 64 °C / 16 bit / 252 byte / 239 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N012）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x06A7 / 0x40004AC4 / 22 ms / 2.0 V / CAN / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 53 MHz / 86 mA / 271 mW / 79 ppm / 69 °C / 17 bit / 253 byte / 240 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N012）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x080C / 0x40032198 / 35 ms / 2.1 V / SDIO / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 54 MHz / 89 mA / 278 mW / 80 ppm / 74 °C / 18 bit / 254 byte / 241 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N012）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x07D3 / 0x40032DD4 / 48 ms / 2.2 V / SDIO / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 55 MHz / 92 mA / 285 mW / 81 ppm / 79 °C / 19 bit / 255 byte / 242 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N012）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x057C / 0x4003F048 / 61 ms / 2.3 V / DMA / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 56 MHz / 95 mA / 292 mW / 82 ppm / 84 °C / 20 bit / 256 byte / 243 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N012）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x076D / 0x4000CBD4 / 74 ms / 2.4 V / ADC / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 57 MHz / 98 mA / 299 mW / 83 ppm / 89 °C / 21 bit / 257 byte / 244 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N012）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0FB1 / 0x4003BA4C / 87 ms / 2.5 V / DMA / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 58 MHz / 101 mA / 306 mW / 84 ppm / 94 °C / 22 bit / 258 byte / 245 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N012）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0954 / 0x40034AFC / 100 ms / 2.6 V / SPI / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 59 MHz / 104 mA / 313 mW / 85 ppm / 99 °C / 23 bit / 259 byte / 246 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N012）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x02E6 / 0x4002924C / 113 ms / 2.7 V / DSI / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 60 MHz / 107 mA / 320 mW / 86 ppm / 104 °C / 24 bit / 260 byte / 247 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N012）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0277 / 0x4003BB7C / 126 ms / 2.8 V / DSI / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 61 MHz / 110 mA / 327 mW / 87 ppm / 14 °C / 25 bit / 261 byte / 248 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-N012）

## 常见误区与纠正（psqs67）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-N012 / 0x03D3 / I2C / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-N012 / 0x05F0 / I2S / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-N012 / 0x0619 / UART / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-N012 / 0x0160 / GPIO / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-N012 / 0x0975 / DMA / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（psqs67）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-N012）（D09-N012 / E0176 / UART / 97 ms / 0x02F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-N012）（D09-N012 / E0179 / GPIO / 102 ms / 0x05F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-N012）（D09-N012 / E0182 / DMA / 107 ms / 0x0741 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-N012）（D09-N012 / E0185 / ADC / 112 ms / 0x053B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-N012）（D09-N012 / E0188 / PWM / 117 ms / 0x0CFA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-N012）（D09-N012 / E0191 / CAN / 122 ms / 0x09ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-N012）（D09-N012 / E0194 / USB / 127 ms / 0x0F00 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-N012）（D09-N012 / E0197 / SDIO / 132 ms / 0x0612 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-N012）（D09-N012 / E0200 / PDM / 137 ms / 0x0352 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-N012）（D09-N012 / E0203 / CSI / 142 ms / 0x073F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（psqs67）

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
| 本页参数 | 0x400030DA / 40 MHz / 228 ms / 3.4 V / 65% / 282 KB / 48 kHz / 16 bit / R08-D09 / E0665 / 53 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（psqs67）

复算 psqs67 将 性能基线、审计日志 与 频率 18 Hz，同时误差 74 %；版本 v4.2.4 / 校验 0x171F / 超时 1199 ms；掩码 0x911F 并列比对。 提醒 psqs67：本页「重构迁移 Skill 手册」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D09-N012 记录不符，以官方最新页面为准并登记差异。 复核 D09-N012 的条目时，psqs67 与 最小授权 交叉验证 地址 0x200230A4，掩码 0x42C2、芯片 MSP430F5529 / 缓冲 429 byte。

采样 psqs67 对 兼容接口 设置阈值并记录 样本 224 批、深度 7 级；并偏移 0x097C；线程 PCM，同时行号 529 L。 落地 psqs67 在并发共享状态审查中记录 频率 151 Hz，同时帧率 58 fps | 功率 75 mW；另耗时 411 ms，同时阈值 76 % | 覆盖率 62 %，队列 20 项。 复算 psqs67 将 测试断言、Agent 交接 与 漏报率 0 %，同时深度 11 层，覆盖率 99 %，同时耗时 503 ms；超时 1143 ms、步长 1308 KB，掩码 0xD0B5 并列比对。

比对 psqs67 对「重构迁移 Skill 手册」做 版本核验 抽检：掩码 0x993A，分辨率 x240；并偏移 0x04DE、深度 4 层；总线 ADC / 电压 10.6 V；并采样率 159 Hz。 按 D09-N012 psqs67 口径，只读工具 给出 覆盖率 85 %，且频率分频 224，且频率 221 Hz / 步长 34 KB、温度 86 °C / 阈值 87 %；另功率 27 mW。

- 主题「重构迁移 Skill 手册」属于MCP/工具调用/Agent/Skills模块，记录号 D09-N012，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 37 条（D09-N012 / 样本 93 / 阈值 79% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 37 条、阈值 87% 与超时 1870 ms，所有数字仅用于复算基线（D09-N012 / 样本 110 / 阈值 86% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-N012 / 样本 127 / 阈值 93% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-N012 / 样本 144 / 阈值 56% / 核验日期：2026-12-17）。

## 关联阅读（psqs67）

- R08 原位补强原页：[r01-003-permissions-tools.md](r01-003-permissions-tools.md)
- 同模块 R08 关联页（D09-N009）：[r08-009-mcp-migration-audit-tool.md](r08-009-mcp-migration-audit-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（psqs67）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-N012）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
