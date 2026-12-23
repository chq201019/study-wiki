---
title: "选型核验：Gemini CLI 的价格、许可、上下文与平台能力"
description: "围绕 Gemini CLI 的定价、许可、数据条款、上下文限制、平台模型、命令实例、权限沙箱与官方来源做工具事实核验（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gemini API 定价 · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 选型核验：Gemini CLI 的价格、许可、上下文与平台能力

把「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟…；限制…；验收以 `gemini --version` 与「Gemini CLI 价格档位/计费单位、许可、数据条款、上下文限制…」为准（核验日期 2026-12-16）（记录 D01-new-004）。

## 对象、参数与验收锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Gemini CLI（终端编码代理 · Google） · 记录 D01-new-004 |
| 主题焦点 | 围绕 Gemini CLI 的定价、许可、数据条款、上下文限制、平台模型、命令实例、权限沙箱与官方来源做工具事实核验 · 记录 D01-new-004 |
| 关键参数/锚点 | 价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟…；限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按…；页签 D01-new-004 · 记录 D01-new-004 |
| 寄存器/事实/环境 | 命令：gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress。；权限：approval-mode 含 default/auto_edit/yolo/plan，默认询问…；视角（基础事实核验） · 记录 D01-new-004 |
| 主验证命令 | `gemini --version` · 记录 D01-new-004 |
| 验收指标 | Gemini CLI 价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、沙箱、来源、日期全部落表（D01-new-004） · 记录 D01-new-004 |
| 适用版本/核验日期 | 2026-12 当前稳定版（基础事实核验）；核验日期：2026-12-16 · 记录 D01-new-004 |

## 方法要点（8 条）

1. **目标与边界。** 处理「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」时先把「围绕 Gemini CLI 的定价、许可、数据条款、上下文限制、平台模型…」的完成定义写清：Gemini CLI 价格档位/计费单位、许可、数据条款、上下文限制、平台模型…；范围之外的优化另开任务。在 Gemini CLI（终端编码代理 · Google） 上执行前先固定版本与基线：价格口径：开源 CLI 免费（Apache-2.0）；使用 Google…，并在任务卡写明退出条件与回滚方式（记录 D01-new-004）。若过程涉及 approval-mode 含 default… 或免费层与付费 API 的数据处理条款不同…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D01-new-004）。
2. **输入与上下文。** 输入先准备 Gemini CLI 文档的版本/章节或访问记录，以及命令：gemini --version；gemini -p "解释构建失败"… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D01-new-004）。与本页无关的内容如旧博客价格、未标版本的截图与未核实的二手评价（D01-new… 应裁剪或摘要成带路径的索引；长材料只保留与「围绕 Gemini CLI 的定价、许可、数据条款、上下文限制…」直接相关的片段。这些输入共同服务于 Gemini CLI（终端编码代理 · Google），任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D01-new-004）。
3. **事实与参数。** 本页涉及的事实字段包括价格口径：开源 CLI 免费（Apache-2.0）；使用 Google… 与命令：gemini --version；gemini -p…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16（记录 D01-new-004）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本 2026-12 当前稳定版（基础事实核验） 与复查日期，不把某一时点信息当永久结论（记录 D01-new-004）。把「围绕 Gemini CLI 的定价、许可、数据条款…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `gemini --version` 建立基线，再完成「围绕 Gemini CLI 的定价、许可、数据条款、上下文限制…」的最小改动，每一步运行 `gemini --version` 并保存退出码与输出摘要。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「Gemini CLI 的终端编码代理选型、配置…」的原始目标重新拆分，而不是继续扩大修改面（记录 D01-new-004）。
5. **验证与证据。** 对「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」的验收要把按官方来源核对 Gemini CLI 的定价/许可/数据条款并运行 `gemini… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入官方文档访问记录、命令输出、权限配置片段与核验记录表（D…。复验时对照 Gemini CLI 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D01-new-004）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查 approval-mode 含 default/auto_edit… 与免费层与付费 API 的数据处理条款不同…：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D01-new-004）。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「围绕 Gemini CLI 的定价、许可、数据条款…」补一条回归用例。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「围绕 Gemini CLI 的定价、许可、数据条款…」所需的文件与端点，其他网络与外发默认拒绝。数据侧注意：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D01-new-004）。成本口径同步记录：预算记录口径：开源 CLI 免费（Apache-2.0）；使用…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D01-new-004）。
8. **复盘与迁移。** 复盘「围绕 Gemini CLI 的定价、许可、数据条款…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `gemini --version` 与关键样例，对比 Gemini CLI 事实卡九项字段齐全、来源可访问、核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D01-new-004）。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「Gemini CLI 的终端编码代理选型、配置…」时直接复用而不是重新摸索（记录 D01-new-004）。

## 工具事实与官方来源

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Gemini CLI · 终端编码代理 · Google · （D01-new-004） |
| 定价档位与计费单位 | 开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或 Vertex AI 计费。（D01-new-004） |
| 许可与分发 | Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务。（D01-new-004） |
| 数据留存/训练条款 | 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。（D01-new-004） |
| 上下文窗口与限制 | 上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。（D01-new-004） |
| 可用平台与模型 | macOS、Linux、Windows（Node.js 环境）；支持 Google 登录、GEMINI_API_KEY、Vertex AI；可在 VS Code 侧栏使用。（D01-new-004） |
| CLI/配置命令或快捷键实例 | `gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress。`（D01-new-004） |
| 权限/沙箱能力 | approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md 规则。（D01-new-004） |
| 补充事实与适用版本 | 支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行。适用版本：2026-12 当前稳定版（D01-new-004） |
| 官方来源 URL 与核验日期 | [Gemini CLI 文档](https://google-gemini.github.io/gemini-cli/)；[Gemini API 定价](https://ai.google.dev/gemini-api/docs/pricing)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D01-new-004） |

## 落地模板

```bash
# 工具事实卡核验脚本（D01 ；核验日期：2026-12-16）
# 对象：Gemini CLI（终端编码代理 / Google）
# 适用版本：2026-12 当前稳定版
gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress。
# 权限/沙箱核对：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与…
# 数据条款核对：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。
# 官方来源：https://google-gemini.github.io/gemini-cli/ ； https://ai.google.dev/gemini-api/docs/pricing
# 记录：价格口径=开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟…；限制=上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费…
```

- 以上命令/模板针对 Gemini CLI（终端编码代理 · Google）；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D01-new-004）。
- 执行顺序建议（记录 D01-new-004）：先核对 Gemini CLI 文档的版本/章节，再运行 `gemini --version` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D01-new-004）。

## 风险与证据矩阵

| 检查维度 | 「选型核验：Gemini CLI 的价格、许可…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 Gemini CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `gemini --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 approval-mode 含… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 常见误区

1. **误区：** 在「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」中把「围绕 Gemini CLI 的定价、许可、数据条款…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `gemini --version` 并通过 Gemini CLI 价格档位/计费单位、许可、数据条款、上下文限制…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」时忽略 approval-mode 含 default… 的触发条件，只按顺利路径测试；**纠正：** 为「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」时引用未标版本的二手资料或模型自造参数，替代 Gemini CLI 文档；**纠正：** 回到「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 Gemini CLI（终端编码代理 ·…）；**纠正：** 为「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单

- [ ] 已写明「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」的范围、禁止项与完成定义
- [ ] 已核对「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」所用 Gemini CLI 文档的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」关键参数价格口径：开源 CLI 免费（Apache-2.0）… 与 Gemini CLI（终端编码代理 · Google） 实际版本一致
- [ ] 已运行「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」的 `gemini --version` 并保存输出、退出码或波形/日志证据
- [ ] 已为「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」的 approval-mode 含… 准备失败注入或反例检查
- [ ] 已确认「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「选型核验：Gemini CLI 的价格、许可、上下文与平台能力」与相关页面互链并在团队模板/记录中归档

## 关联阅读

- 配套深化页：[r02-deepen-004-gemini-cli-migration-fit.md](r02-deepen-004-gemini-cli-migration-fit.md)
- 同模块关联：[r02-011-kilo-code.md](r02-011-kilo-code.md)（记录 D01-new-004）
- 跨模块阅读 D03：[r02-001-gpio-debounce-contract.md](../d03-spec-driven/r02-001-gpio-debounce-contract.md)（记录 D01-new-004）
- 专栏入口：[index.mdx](../index.mdx)（记录 D01-new-004）

## 资料来源

以下来源用于「选型核验：Gemini CLI 的价格、许可…」口径核对（记录 D01-new-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-004）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-004）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-004）
- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-004）

---

**上一篇**：[OpenAI Codex Cloud 2026 工具核验：订阅/API、限制与 CLI 实操](./r02-003-openai-codex-cloud.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[「GitHub Copilot」事实核验卡：从官方文档到可用命令](./r02-005-github-copilot.md)
