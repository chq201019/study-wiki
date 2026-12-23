---
title: "MCP 协议消息流与 JSON-RPC"
description: "initialize、tools/list、tools/call 与通知流程；stdin/stdout 与 SSE 传输（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wi-Fi Alliance 规范入口 · https://www.wi-fi.org/discover-wi-fi/specifications · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全指南 · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MCP 协议消息流与 JSON-RPC

「MCP 协议消息流与 JSON-RPC」面向的是要真正交付结果的读者：读完应能说清对象 ESP32-S3 Wi-Fi / RP2040+ESP32 协处理…、关键参数与如何证明结果正确。本页锚点：2.4 GHz 天线与匹配网络、使能脚与复位脚、供电去耦；配网超时 15 s，断线重连退避 1/2/4/8 s…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「AP 断电/恢复、弱信号、错误密码、IP 获取失败四类场景…」为准（核验日期 2026-12-16）（记录 D09-new-001）。

## 事实锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 Wi-Fi / RP2040+ESP32 协处理 / Linux 板卡（Wi-Fi 连接状态机与省电） · 记录 D09-new-001 |
| 主题焦点 | initialize、tools/list、tools/call 与通知流程；stdin/stdout 与 SSE 传输 · 记录 D09-new-001 |
| 关键参数/锚点 | 2.4 GHz 天线与匹配网络、使能脚与复位脚、供电去耦；配网超时 15 s，断线重连退避 1/2/4/8 s，心跳 30 s；DTIM… · 记录 D09-new-001 |
| 寄存器/事实/环境 | Wi-Fi 驱动事件组、STA 配置、PS 模式（WIFI_PS_MIN_MODEM 等） · 记录 D09-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-new-001 |
| 验收指标 | AP 断电/恢复、弱信号、错误密码、IP 获取失败四类场景，记录状态迁移… 可重复执行且输出/证据归档 · 记录 D09-new-001 |
| 适用版本/核验日期 | 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工具价格或许可时以官网为准）；核验日期：2026-12-16 · 记录 D09-new-001 |

## 实践要点速览

1. **目标与边界。** 本页围绕「MCP 协议消息流与 JSON-RPC」把「initialize、tools/list、tools/call 与通知流程…」落成输入、执行、验证与归档四段闭环，默认不顺手改动范围外的模块。对象是 ESP32-S3 Wi-Fi / RP2040+ESP32 协处理 /…，所有结论都要能落到 2.4 GHz 天线与匹配网络、使能脚与复位脚、供电去耦；配网超时 15 s… 与一条可重复执行的命令上，而不是停在概念解释（记录 D09-new-001）。若过程涉及事件回调阻塞导致看门狗复位、配网凭证明文存储… 或 initialize、tools/list…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 上下文从 ESP-IDF 文档与本地仓库/日志窗口构建，先给出事实索引与文件路径，避免把整份手册或整段会话倾倒进去（记录 D09-new-001）。与本页无关的内容如无关的整仓粘贴、未裁剪长日志与历史会话寒暄应裁剪或摘要成带路径的索引；长材料只保留与「initialize、tools/list、tools/call…」直接相关的片段。这些输入共同服务于 ESP32-S3 Wi-Fi / RP2040+ESP32…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D09-new-001）。
3. **事实与参数。** 参数侧先记录 2.4 GHz 天线与匹配网络、使能脚与复位脚、供电去耦；配网超时 15 s，断线重连退避 1/2/4…；涉及寄存器或配置字段时按 Wi-Fi 驱动事件组、STA 配置、PS 模式（WIFI_PS_MIN_M… 逐项核对复位值、写值与副作用（记录 D09-new-001）。涉及 ESP32-S3 Wi-Fi / RP2040+ESP3… 的运行环境与版本前提（官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D09-new-001）。把「initialize、tools/list、tools…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「initialize、tools/list、tools…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「MCP 协议消息流与 JSON-RPC」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「MCP 协议消息流与 JSON-RPC 的落地流程…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 AP 断电/恢复、弱信号、错误密码、IP 获取失败四类场景，记录状态迁移、重连次数与电流均值…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D09-new-001）。复验时对照 AP 断电/恢复、弱信号、错误密码、IP 获取失败四类场景，记录状态迁移、重连次数与电流均值…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D09-new-001）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「MCP 协议消息流与 JSON-RPC」的遗留清单中跟踪到关闭。
6. **风险与反例。** 最常见失误是把事件回调阻塞导致看门狗复位、配网凭证明文存储… 当成小问题跳过，结果在 ESP32-S3 Wi-Fi / RP2040+ES… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D09-new-001）。反例：未经核验就采信模型生成的命令或参数；纠正方式是回到 ESP-IDF 文档对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D09-new-001）。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「MCP 协议消息流与 JSON-RPC」的检查清单。
7. **权限、合规与成本。** 执行「initialize、tools/list、tools…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。数据侧注意：密钥、客户数据与未授权仓库不进入上下文；工具按最小授权运行，写入与命令执行留审批记录；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D09-new-001）。成本口径同步记录：上下文 token、模型调用次数与人工验收工时（按任务记录口径）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D09-new-001）。
8. **复盘与迁移。** 交付后在记录中写清「MCP 协议消息流与 JSON-RPC」的适用边界、initialize、tools/list、tools… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。本页结论只适用于已核验的官方文档/SDK 当前稳定版；核验日期…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D09-new-001）。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「MCP 协议消息流与 JSON-RPC 的落地流程…」时直接复用而不是重新摸索。

## 模板与命令示例

```json
{
  "mcpServers": {
    "r02-gpio-inspect-001": {
      "command": "python3",
      "args": ["mcp_gpio_server.py", "--read-only"],
      "env": {"GPIO_READONLY": "1"},
      "description": "只读查询 GPIO/定时器寄存器与引脚复用，ESP32-S3 Wi-Fi /…"
    }
  },
  "toolPolicy": {"allow": ["gpio.read", "timer.status"], "deny": ["gpio.write", "flash.erase"]},
  "verify": "idf.py set-target esp32s3 && idf.py build"
}
```

- 以上命令/模板针对 ESP32-S3 Wi-Fi / RP2040+ESP32 协处理…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D09-new-001）。
- 执行顺序建议（记录 D09-new-001）：先核对 ESP-IDF 文档的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D09-new-001）。

## 核验对照表

| 检查维度 | 「MCP 协议消息流与 JSON-RPC」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 ESP-IDF 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖事件回调阻塞导致看门狗复位、配网凭证明文存储… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 典型失败与纠正

1. **误区：** 在「MCP 协议消息流与 JSON-RPC」中把「initialize、tools/list…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过 AP 断电/恢复、弱信号、错误密码、IP 获取失败四类场景…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「MCP 协议消息流与 JSON-RPC」时忽略事件回调阻塞导致看门狗复位、配网凭证明文存储… 的触发条件，只按顺利路径测试；**纠正：** 为「MCP 协议消息流与 JSON-RPC」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「MCP 协议消息流与 JSON-RPC」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF 文档；**纠正：** 回到「MCP 协议消息流与 JSON-RPC」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「MCP 协议消息流与 JSON-RPC」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「MCP 协议消息流与 JSON-RPC」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「MCP 协议消息流与 JSON-RPC」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 ESP32-S3 Wi-Fi / RP2040+ES…）；**纠正：** 为「MCP 协议消息流与 JSON-RPC」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单

- [ ] 已写明「MCP 协议消息流与 JSON-RPC」的范围、禁止项与完成定义
- [ ] 已核对「MCP 协议消息流与 JSON-RPC」所用 ESP-IDF 文档的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「MCP 协议消息流与 JSON-RPC」关键参数 2.4 GHz 天线与匹配网络、使能脚与复位脚… 与 ESP32-S3 Wi-Fi / RP2040+ESP32 协处理 / Linux 板卡（Wi-Fi 连接状态机与省电） 实际版本一致
- [ ] 已运行「MCP 协议消息流与 JSON-RPC」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「MCP 协议消息流与 JSON-RPC」的事件回调阻塞导致看门狗复位、配网凭证明文存储… 准备失败注入或反例检查
- [ ] 已确认「MCP 协议消息流与 JSON-RPC」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「MCP 协议消息流与 JSON-RPC」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「MCP 协议消息流与 JSON-RPC」与相关页面互链并在团队模板/记录中归档

## 延伸与互链

- 配套深化页：[r02-deepen-001-mcp-protocol-cross-tool.md](r02-deepen-001-mcp-protocol-cross-tool.md)
- 同模块关联：[r02-008-failure-idempotent.md](r02-008-failure-idempotent.md)（记录 D09-new-001）
- 跨模块阅读 D11：[r02-001-param-scale.md](../d11-model-selection/r02-001-param-scale.md)（记录 D09-new-001）
- 专栏入口：[index.mdx](../index.mdx)（记录 D09-new-001）

## 参考来源

以下来源用于「MCP 协议消息流与 JSON-RPC」口径核对（记录 D09-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）
- Wi-Fi Alliance 规范入口：[https://www.wi-fi.org/discover-wi-fi/specifications](https://www.wi-fi.org/discover-wi-fi/specifications)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）
- MCP 安全指南：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）

---

**上一篇**：[Agent 工作流故障排查](./r01-deepen-010-agent.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[工具描述与参数 Schema 设计](./r02-002-tool-schema.md)
