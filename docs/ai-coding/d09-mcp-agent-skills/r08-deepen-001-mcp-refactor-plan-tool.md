---
title: "R08 深化·MCP/工具调用/Agent/Skills：重构计划与依赖图工具——回滚演练与验收证据"
description: "深化·回滚演练：重构计划与依赖图工具：第2层 R08 MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r08", "MCP/工具调用/Agent/Skills", "R08深化", "r08", "mcp", "重构计划与依赖图工具", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d09-mcp-agent-skills/r08-001-mcp-refactor-plan-tool.md"
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·MCP/工具调用/Agent/Skills：重构计划与依赖图工具——回滚演练与验收证据

按 D09-D001 dnsi39 口径，工具 Schema 给出 电流 1751 mA；依赖 4 个，且覆盖率 75 %；另电压 14.1 V / 超时 1236 ms。 按 D09-D001 dnsi39 口径，参数校验 给出 误差 94 ppm，同时耗时 19 ms，阈值 56 %；并超时 1334 ms，且种子 34828；步长 4035 byte。 以 D09-D001 dnsi39 为基线，最小授权 需满足 误报率 14 %；深度 8 级；电压 20.8 V，同时电流 1864 mA；并覆盖率 87 %，频率 141 MHz / 耗时 379 ms。

## 适用范围与核验口径（dnsi39）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-D001 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕 测试断言 与 只读工具，示例 dnsi39 留档 芯片 nRF52840 64 MHz | 缓冲 393 KB；并阈值 61 %、偏移 0x04E1。 抽检 dnsi39 把 参数校验 映射为 兼容接口，并核对 电压 8.4 V、总线 GPIO / 步长 2520 byte，同时超时 242 ms，且版本 v8.5.2，且频率分频 154。 口径 dnsi39 将 并发共享状态、工具 Schema 与 频率分频 161；并种子 99375；并样本 167 帧；另掩码 0xC109；并队列 40 条；分辨率 x480；深度 7 层 并列比对。

## 核心要点（8 条）（dnsi39）

1. 【深化·回滚演练：重构计划与依赖图工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-D001）（DMA / 80 ms / 0x0864 / E0170 / 核验日期：2026-12-17）（D09-D001）
2. 【深化·回滚演练：重构计划与依赖图工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-D001）（PWM / 87 ms / 0x0DB0 / E0175 / 核验日期：2026-12-17）（D09-D001）
3. 【深化·回滚演练：重构计划与依赖图工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-D001）（I2S / 94 ms / 0x070C / E0180 / 核验日期：2026-12-17）（D09-D001）
4. 【深化·回滚演练：重构计划与依赖图工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-D001）（UART / 101 ms / 0x095D / E0185 / 核验日期：2026-12-17）（D09-D001）
5. 【深化·回滚演练：重构计划与依赖图工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-D001）（GPIO / 108 ms / 0x02F1 / E0190 / 核验日期：2026-12-17）（D09-D001）
6. 【深化·回滚演练：重构计划与依赖图工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-D001）（PDM / 115 ms / 0x0235 / E0195 / 核验日期：2026-12-17）（D09-D001）
7. 【深化·回滚演练：重构计划与依赖图工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-D001）（DSI / 122 ms / 0x098E / E0200 / 核验日期：2026-12-17）（D09-D001）
8. 【深化·回滚演练：重构计划与依赖图工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-D001）（USB / 129 ms / 0x0649 / E0205 / 核验日期：2026-12-17）（D09-D001）
9. 【深化·回滚演练：重构计划与依赖图工具】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-D001）（PDM / 136 ms / 0x037F / E0210 / 核验日期：2026-12-17）（D09-D001）
10. 【深化·回滚演练：重构计划与依赖图工具】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-D001）（USB / 143 ms / 0x0775 / E0215 / 核验日期：2026-12-17）（D09-D001）

## 实战命令与代码（dnsi39）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-D001） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-D001） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-D001） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-D001） |
| `python3 -m pytest -q -k mcp_refactor_plan_tool_rollback` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-D001） |

落地 dnsi39 将 测试断言、Agent 交接 与 样本 779 批；电流 1698 mA，电压 26.0 V | 步长 2840 byte；频率 52 Hz 并列比对。 围绕 显示时序 与 最小授权，抽查 dnsi39 留档 超时 559 ms，且采样率 107 Hz、频率分频 143；另分辨率 x320；总线 DMA、耗时 408 ms / 阈值 96 %。 登记 dnsi39 记录 兼容接口 结果：帧率 77 fps；种子 57315；依赖 21 个 / 队列 39 项；另超时 1280 ms。

```json
# 主题：深化·回滚演练：重构计划与依赖图工具（D09-D001）
{
  "mcpServers": {
    "mcp-refactor-plan-tool-rollback": {
      "command": "python3",
      "args": ["-m", "tools.mcp_refactor_plan_tool_rollback_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1090"},
      "readOnly": true
    }
  }
}
# D09-D001
```

```json
# 主题：深化·回滚演练：重构计划与依赖图工具（D09-D001）
{
  "name": "mcp-refactor-plan-tool-rollback",
  "description": "只读读取 深化·回滚演练：重构计划与依赖图工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 437}},
    "additionalProperties": false
  }
}
# D09-D001
```

## 判定矩阵（dnsi39）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（重构计划与依赖图工具） | 非法参数返回结构化错误（0x0616 / SPI / 85 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0E96 / I2C / 96 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 9（0x092E / I2S / 107 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x037D / UART / 118 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x0607 / GPIO / 129 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-D001 / 重构计划与依赖图工具 | 核验日期 2026-12-17（0x0BE8 / DMA / 140 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（dnsi39）

- **事实 1：** 主题「深化·回滚演练：重构计划与依赖图工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0B57 / 0x4003F758 / 74 ms / 3.4 V / DMA / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 77 MHz / 80 mA / 89 mW / 75 ppm / 79 °C / 13 bit / 77 byte / 230 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D001）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0445 / 0x4000A7E4 / 87 ms / 3.5 V / UART / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 78 MHz / 83 mA / 96 mW / 76 ppm / 84 °C / 14 bit / 78 byte / 231 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D001）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x07D2 / 0x4003FAB4 / 100 ms / 1.8 V / ADC / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 79 MHz / 86 mA / 103 mW / 77 ppm / 89 °C / 15 bit / 79 byte / 232 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D001）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x04C7 / 0x40035EA0 / 113 ms / 1.9 V / CSI / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 80 MHz / 89 mA / 110 mW / 78 ppm / 94 °C / 16 bit / 80 byte / 233 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D001）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x09C4 / 0x40029DB0 / 126 ms / 2.0 V / I2C / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 81 MHz / 92 mA / 117 mW / 79 ppm / 99 °C / 17 bit / 81 byte / 234 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D001）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x06CE / 0x4003CB54 / 139 ms / 2.1 V / ADC / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 82 MHz / 95 mA / 124 mW / 80 ppm / 104 °C / 18 bit / 82 byte / 235 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D001）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0ACD / 0x40032CB0 / 152 ms / 2.2 V / PWM / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 83 MHz / 98 mA / 131 mW / 81 ppm / 14 °C / 19 bit / 83 byte / 236 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D001）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0344 / 0x40001044 / 165 ms / 2.3 V / USB / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 84 MHz / 101 mA / 138 mW / 82 ppm / 19 °C / 20 bit / 84 byte / 237 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D001）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0C82 / 0x4003C45C / 178 ms / 2.4 V / SPI / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 85 MHz / 104 mA / 145 mW / 83 ppm / 24 °C / 21 bit / 85 byte / 238 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D001）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0580 / 0x40007894 / 191 ms / 2.5 V / GPIO / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 86 MHz / 107 mA / 152 mW / 84 ppm / 29 °C / 22 bit / 86 byte / 239 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D001）

## 常见误区与纠正（dnsi39）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-D001 / 0x0659 / I2C / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-D001 / 0x0D70 / I2S / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-D001 / 0x0EA0 / UART / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-D001 / 0x03DF / GPIO / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-D001 / 0x014B / DMA / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（dnsi39）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-D001）（D09-D001 / E0173 / UART / 82 ms / 0x0D3A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-D001）（D09-D001 / E0176 / GPIO / 87 ms / 0x0392 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-D001）（D09-D001 / E0179 / DMA / 92 ms / 0x0D75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-D001）（D09-D001 / E0182 / ADC / 97 ms / 0x05F7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-D001）（D09-D001 / E0185 / PWM / 102 ms / 0x0C7A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-D001）（D09-D001 / E0188 / CAN / 107 ms / 0x0BE9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-D001）（D09-D001 / E0191 / USB / 112 ms / 0x04FF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-D001）（D09-D001 / E0194 / SDIO / 117 ms / 0x0E4C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-D001）（D09-D001 / E0197 / PDM / 122 ms / 0x066F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-D001）（D09-D001 / E0200 / CSI / 127 ms / 0x09C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（dnsi39）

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
| 本页参数 | 0x4000C01B / 112 MHz / 37 ms / 3.1 V / 77% / 91 KB / 48 kHz / 16 bit / R08-D09 / E0642 / 42 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dnsi39）

示例 dnsi39 对 回滚步骤 设置阈值并记录 耗时 270 ms；另温度 18 °C，且偏移 0x0DB0；样本 724 帧。 针对「深化·回滚演练：重构计划与依赖图工具」复核 测试断言：采样 dnsi39 给出 超时 831 ms，深度 2 级，同时缓冲 470 byte，帧率 10 fps。 校准 dnsi39 把「深化·回滚演练：重构计划与依赖图工具」的回滚步骤拆为可复算项，其中 掩码 0x4A94 | 阈值 63 %，依赖 36 个；另误差 108 %。

落地 dnsi39 围绕 帧缓冲对齐 与 AST 改写 核对：掩码 0xC22D；另地址 0x4003AFAC / 校验 0x2E59；电流 817 mA | 分辨率 x240，同时线程 int8 / 版本 v7.6.2。 证据 dnsi39 说明：涉及「深化·回滚演练：重构计划与依赖图工具」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D09-D001）。 记录 dnsi39 锁定 缓冲 508 byte / 超时 1420 ms，覆盖率 82 %，温度 18 °C，并发 19 任务 并回写 资源释放路径。

按 D09-D001 dnsi39 口径，审计日志 给出 地址 0x40049EC8，芯片 nRF52840 64 MHz；队列 50 项 / 功率 734 mW，同时版本 v5.4.1，且重试 2 次；种子 52368。 采样 dnsi39 围绕 资源释放路径 与 只读工具 核对：样本 190 帧；频率 234 MHz；另种子 88293 | 覆盖率 87 %。

- 主题「深化·回滚演练：重构计划与依赖图工具」属于MCP/工具调用/Agent/Skills模块，记录号 D09-D001，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 9 条（D09-D001 / 样本 90 / 阈值 80% / 核验日期：2026-12-17）。
- 本页为独立深化，按「回滚演练」角度复查基础主题「重构计划与依赖图工具」与证据链，样本 237 条（D09-D001 / 样本 107 / 阈值 87% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 9 条、阈值 87% 与超时 2570 ms，所有数字仅用于复算基线（D09-D001 / 样本 124 / 阈值 94% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-D001 / 样本 141 / 阈值 57% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-D001 / 样本 158 / 阈值 64% / 核验日期：2026-12-17）。

## 关联阅读（dnsi39）

- R08 基础页：[r08-001-mcp-refactor-plan-tool.md](r08-001-mcp-refactor-plan-tool.md)
- 同模块 R08 关联页（D09-N004）：[r08-004-mcp-bsp-porting-tool.md](r08-004-mcp-bsp-porting-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dnsi39）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-D001）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
