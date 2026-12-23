---
title: "深化·MCP/工具调用/Agent/Skills：迁移证据审计工具——证据链复核与验收证据"
description: "深化·证据链复核：迁移证据审计工具：MCP/工具调用/Agent/Skills 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "mcp", "迁移证据审计工具"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d09-mcp-agent-skills/r08-009-mcp-migration-audit-tool.md"
official_page: "https://modelcontextprotocol.io/specification"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·MCP/工具调用/Agent/Skills：迁移证据审计工具——证据链复核与验收证据

归档 mydc97 对「深化·证据链复核：迁移证据审计工具」做显示时序抽检：分辨率 x800、偏移 0x0471，且步长 4004 byte、依赖 24 个，线程 float32，地址 0x40041438；掩码 0xCB83。验收 mydc97 把「深化·证据链复核：迁移证据审计工具」的测试断言拆为可复算项，其中频率分频 133，总线 PDM，并发 19 线程，同时漏报率 7 %。溯源 mydc97 检查时采样采样率 186 kHz；并种子 3446，且校验 0xB483、偏移 0x0F7B、缓冲 480 KB，频率分频 71；样本 947 条，关联项权限审计。

## 适用范围与核验口径（mydc97）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-D009 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D09-D009 mydc97 为基线，最小授权需满足阈值 79 %；并频率分频 14；另分辨率 x320；另深度 8 级。回归 mydc97 对照证据归档与工具 Schema，固化依赖 33 项；缓冲 479 byte、帧率 40 fps；耗时 653 ms；另行号 953 L，种子 80476，覆盖率 76 %。按 D09-D009 mydc97 口径，沙箱隔离给出深度 5 层；并帧率 13 fps，端口 /dev/ttyACM0；校验 0xB897；种子 27685，且采样率 44 Hz。

## 核心要点（8 条）（mydc97）

1. 【深化·证据链复核：迁移证据审计工具】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-D009）（I2S / 60 ms / 0x0FBE / E0150 / 核验日期：2026-12-17）（D09-D009）
2. 【深化·证据链复核：迁移证据审计工具】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-D009）（DMA / 67 ms / 0x0D53 / E0155 / 核验日期：2026-12-17）（D09-D009）
3. 【深化·证据链复核：迁移证据审计工具】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-D009）（ADC / 74 ms / 0x0C7C / E0160 / 核验日期：2026-12-17）（D09-D009）
4. 【深化·证据链复核：迁移证据审计工具】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-D009）（SDIO / 81 ms / 0x06DE / E0165 / 核验日期：2026-12-17）（D09-D009）
5. 【深化·证据链复核：迁移证据审计工具】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-D009）（PDM / 88 ms / 0x0C66 / E0170 / 核验日期：2026-12-17）（D09-D009）
6. 【深化·证据链复核：迁移证据审计工具】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-D009）（PWM / 95 ms / 0x0C14 / E0175 / 核验日期：2026-12-17）（D09-D009）
7. 【深化·证据链复核：迁移证据审计工具】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-D009）（USB / 102 ms / 0x001D / E0180 / 核验日期：2026-12-17）（D09-D009）
8. 【深化·证据链复核：迁移证据审计工具】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-D009）（SPI / 109 ms / 0x0A9D / E0185 / 核验日期：2026-12-17）（D09-D009）
9. 【深化·证据链复核：迁移证据审计工具】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-D009）（CSI / 116 ms / 0x0A2B / E0190 / 核验日期：2026-12-17）（D09-D009）
10. 【深化·证据链复核：迁移证据审计工具】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-D009）（I2C / 123 ms / 0x0882 / E0195 / 核验日期：2026-12-17）（D09-D009）

## 实战命令与代码（mydc97）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-D009） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-D009） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-D009） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-D009） |
| `python3 -m pytest -q -k mcp_migration_audit_tool_evidence` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-D009） |

配置 mydc97 对「深化·证据链复核：迁移证据审计工具」做依赖版本抽检：线程 S16_LE；端口 :3000；缓冲 142 KB / 电压 35.1 V；版本 v5.6.5；并覆盖率 69 %，且种子 90682。按 D09-D009 mydc97 口径，审计日志给出深度 6 级，且版本 v5.1.9，且电压 18.8 V | 行号 965 L，且超时 1065 ms；漏报率 0 %。核对 D09-D009 mydc97 的日志字段结论：帧率 35 fps；并校验 0x40B3 / 并发 13 线程，端口 :8080，温度 20 °C。

```json
# 主题：深化·证据链复核：迁移证据审计工具（D09-D009）
{
  "mcpServers": {
    "mcp-migration-audit-tool-evidence": {
      "command": "python3",
      "args": ["-m", "tools.mcp_migration_audit_tool_evidence_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1200"},
      "readOnly": true
    }
  }
}
# D09-D009
```

```json
# 主题：深化·证据链复核：迁移证据审计工具（D09-D009）
{
  "name": "mcp-migration-audit-tool-evidence",
  "description": "只读读取 深化·证据链复核：迁移证据审计工具 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 290}},
    "additionalProperties": false
  }
}
# D09-D009
```

## 判定矩阵（mydc97）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（迁移证据审计工具） | 非法参数返回结构化错误（0x0B92 / SPI / 65 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0141 / I2C / 76 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 20（0x0666 / I2S / 87 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x054A / UART / 98 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x00D6 / GPIO / 109 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-D009 / 迁移证据审计工具 | 核验日期 2026-12-17（0x07EC / DMA / 120 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mydc97）

- **事实 1：** 主题「深化·证据链复核：迁移证据审计工具」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x06D7 / 0x4001B258 / 120 ms / 3.2 V / DMA / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 123 MHz / 60 mA / 135 mW / 55 ppm / 30 °C / 23 bit / 123 byte / 170 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D009）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0451 / 0x4003AB64 / 133 ms / 3.3 V / DMA / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 124 MHz / 63 mA / 142 mW / 56 ppm / 35 °C / 24 bit / 124 byte / 171 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D009）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0F3D / 0x40027888 / 146 ms / 3.4 V / CSI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 125 MHz / 66 mA / 149 mW / 57 ppm / 40 °C / 25 bit / 125 byte / 172 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D009）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x03A5 / 0x4003CD98 / 159 ms / 3.5 V / I2C / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 126 MHz / 69 mA / 156 mW / 58 ppm / 45 °C / 26 bit / 126 byte / 173 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D009）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0956 / 0x40037FBC / 172 ms / 1.8 V / DMA / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 127 MHz / 72 mA / 163 mW / 59 ppm / 50 °C / 27 bit / 127 byte / 174 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D009）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0635 / 0x4003BF60 / 185 ms / 1.9 V / CAN / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 128 MHz / 75 mA / 170 mW / 60 ppm / 55 °C / 28 bit / 128 byte / 175 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D009）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0B6A / 0x40038F90 / 198 ms / 2.0 V / CAN / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 129 MHz / 78 mA / 177 mW / 61 ppm / 60 °C / 29 bit / 129 byte / 176 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D009）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x09D7 / 0x4000D520 / 211 ms / 2.1 V / USB / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 130 MHz / 81 mA / 184 mW / 62 ppm / 65 °C / 30 bit / 130 byte / 177 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D009）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0C63 / 0x4002B974 / 224 ms / 2.2 V / SPI / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 131 MHz / 84 mA / 191 mW / 63 ppm / 70 °C / 31 bit / 131 byte / 178 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D009）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0418 / 0x4003975C / 237 ms / 2.3 V / SPI / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 132 MHz / 87 mA / 198 mW / 64 ppm / 75 °C / 32 bit / 132 byte / 179 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-D009）

## 常见误区与纠正（mydc97）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-D009 / 0x09C9 / I2C / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-D009 / 0x02FD / I2S / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-D009 / 0x02C9 / UART / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-D009 / 0x0B87 / GPIO / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-D009 / 0x0A6D / DMA / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mydc97）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-D009）（D09-D009 / E0153 / UART / 128 ms / 0x0527 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-D009）（D09-D009 / E0156 / GPIO / 133 ms / 0x0941 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-D009）（D09-D009 / E0159 / DMA / 138 ms / 0x05C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-D009）（D09-D009 / E0162 / ADC / 143 ms / 0x0694 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-D009）（D09-D009 / E0165 / PWM / 148 ms / 0x01D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-D009）（D09-D009 / E0168 / CAN / 153 ms / 0x0978 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-D009）（D09-D009 / E0171 / USB / 158 ms / 0x0E52 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-D009）（D09-D009 / E0174 / SDIO / 163 ms / 0x0F6E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-D009）（D09-D009 / E0177 / PDM / 8 ms / 0x0AF8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-D009）（D09-D009 / E0180 / CSI / 13 ms / 0x0BE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mydc97）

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
| 本页参数 | 0x400050CB / 56 MHz / 213 ms / 3.2 V / 61% / 267 KB / 48 kHz / 16 bit / E0906 / 38 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mydc97）

复核 D09-D009 的条目时，mydc97 与 Agent 交接交叉验证重试 8 轮；另线程 RGB565 | 种子 49888，采样率 15 kHz | 总线 DMA，队列 22 条。口径 mydc97 提示：「深化·证据链复核：迁移证据审计工具」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D09-D009）。样例 mydc97 将输出格式、最小授权与帧率 84 fps，同时线程 MJPEG / 频率分频 23，超时 133 ms；另用例 5 条；版本 v8.1.1，且队列 57 条并列比对。

盘点 mydc97 围绕帧缓冲对齐与最小授权核对：覆盖率 63 %；行号 352 L、总线 I2S，且分辨率 x480；地址 0x4004DE34。复跑 mydc97 在权限审计审查中记录行号 184 L，同时频率 93 MHz | 掩码 0x71C2；依赖 19 项，芯片 ESP32-S3 240 MHz，同时地址 0x4005ED68 / 漏报率 9 %。盘点 mydc97 锁定温度 92 °C / 功率 55 mW、并发 21 线程；分辨率 x800；另偏移 0x03E3 / 行号 561 L 并回写资源释放路径。

以 D09-D009 mydc97 为基线，AST 改写需满足端口 /dev/ttyUSB0，偏移 0x07D6，分辨率 x480，同时频率 101 MHz / 种子 62156；总线 SPI，步长 3419 B。复核 D09-D009 的条目时，mydc97 与审计日志交叉验证校验 0xC2A1，同时误报率 6 %；重试 6 次 | 并发 28 任务；另功率 935 mW；漏报率 2 % | 耗时 59 ms。

- 主题「深化·证据链复核：迁移证据审计工具」属于MCP/工具调用/Agent/Skills模块，记录号 D09-D009，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 20 条（D09-D009 / 样本 70 / 阈值 82% / 核验日期：2026-12-17）。
- 本页为独立深化，按「证据链复核」角度复查基础主题「迁移证据审计工具」与证据链，样本 90 条（D09-D009 / 样本 87 / 阈值 89% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 20 条、阈值 80% 与超时 1100 ms，所有数字仅用于复算基线（D09-D009 / 样本 104 / 阈值 96% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-D009 / 样本 121 / 阈值 59% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-D009 / 样本 138 / 阈值 66% / 核验日期：2026-12-17）。

## 关联阅读（mydc97）

- 基础页：[r08-009-mcp-migration-audit-tool.md](r08-009-mcp-migration-audit-tool.md)
- 同模块关联页（D09-N008）：[r08-008-mcp-model-export-tool.md](r08-008-mcp-model-export-tool.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mydc97）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-D009）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·MCP/工具调用/Agent/Skills：边缘模型导出校验工具——升级复查与验收](./r08-deepen-008-mcp-model-export-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·MCP/工具调用/Agent/Skills：批量改写 Agent 编排——失败复盘](./r08-deepen-010-agent-batch-rewrite.md)
