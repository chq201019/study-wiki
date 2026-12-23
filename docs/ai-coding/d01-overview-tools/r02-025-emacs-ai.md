---
title: "「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验"
description: "围绕 Emacs AI（gptel / Aidermacs） 的定价、许可、数据条款、上下文限制、平台模型、命令实例、权限沙箱与官方来源做工具事实核验（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "gptel · https://github.com/karthink/gptel · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Aidermacs · https://github.com/MatthewZMD/aidermacs · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验

本页从工程落地角度处理「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」，重点不是增加术语，而是把「围绕 Emacs AI（gptel / Aidermacs） 的定价、许可、数据条款…」变成可验证的动作、参数与证据。本页锚点：价格口径：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担（记录 D01-new-025）。；限制…；验收以 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 与「Emacs AI（gptel / Aidermacs） 价格档位…」为准（核验日期 2026-12-16）（记录 D01-new-025）。

## 本页锚点与事实参数

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Emacs AI（gptel / Aidermacs）（Emacs 编辑器 AI 插件生态 · 社区开源） · 记录 D01-new-025 |
| 主题焦点 | 围绕 Emacs AI（gptel / Aidermacs） 的定价、许可、数据条款、上下文限制、平台模型、命令实例、权限沙箱与官方来源做工具事实核验 · 记录 D01-new-025 |
| 关键参数/锚点 | 价格口径：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担。；限制：上下文来自当前 buffer、region、org-mode 与显式附加文件…；页签 D01-new-025 · 记录 D01-new-025 |
| 寄存器/事实/环境 | 命令：gptel：C-c RET 发送、C-u C-c RET 带上下文前缀；M-x gptel-menu；Aidermacs：M-x aidermacs-transient-menu。；权限：编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成…；视角（基础事实核验） · 记录 D01-new-025 |
| 主验证命令 | `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` · 记录 D01-new-025 |
| 验收指标 | Emacs AI（gptel / Aidermacs） 价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、沙箱、来源、日期全部落表（D01-new-025） · 记录 D01-new-025 |
| 适用版本/核验日期 | 2026-12 社区当前版本（基础事实核验）；核验日期：2026-12-16 · 记录 D01-new-025 |

## 核心要点

1. **目标与边界。** 处理「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」时先把「围绕 Emacs AI（gptel / Aidermacs） 的定价、许可…」的完成定义写清：Emacs AI（gptel / Aidermacs） 价格档位/计费单位、许可…；范围之外的优化另开任务。在 Emacs AI（gptel / Aidermacs）（Emacs… 上执行前先固定版本与基线：价格口径：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key…，并在任务卡写明退出条件与回滚方式。若过程涉及编辑结果写入独立 buffer 或需确认后替换… 或请求从 Emacs 直连所选后端（OpenAI…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D01-new-025）。
2. **输入与上下文。** 输入先准备 gptel 的版本/章节或访问记录，以及命令：gptel：C-c RET 发送、C-u C-c RET 带上下文前缀；M-x… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空。与本页无关的内容如旧博客价格、未标版本的截图与未核实的二手评价（D01-new… 应裁剪或摘要成带路径的索引；长材料只保留与「围绕 Emacs AI（gptel / Aidermacs）…」直接相关的片段。这些输入共同服务于 Emacs AI（gptel / Aidermacs）（Em…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D01-new-025）。
3. **事实与参数。** 本页涉及的事实字段包括价格口径：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key… 与命令：gptel：C-c RET 发送、C-u C-c RET…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本 2026-12 社区当前版本（基础事实核验） 与复查日期，不把某一时点信息当永久结论。把「围绕 Emacs AI（gptel / Aidermacs）…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 建立基线，再完成「围绕 Emacs AI（gptel / Aidermacs） 的定价…」的最小改动，每一步运行 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 并保存退出码与输出摘要。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「Emacs AI（gptel / Aidermacs…」的原始目标重新拆分，而不是继续扩大修改面（记录 D01-new-025）。
5. **验证与证据。** 对「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」的验收要把按官方来源核对 Emacs AI（gptel / Aidermacs） 的定价/许可… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入官方文档访问记录、命令输出、权限配置片段与核验记录表（D…。复验时对照 Emacs AI（gptel / Aidermacs） 事实卡九项字段齐全、来源可访问…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D01-new-025）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查编辑结果写入独立 buffer 或需确认后替换；Aidermacs… 与请求从 Emacs 直连所选后端（OpenAI…：前者影响功能正确性，后者影响可追溯性与验收有效性。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「围绕 Emacs AI（gptel /…」补一条回归用例。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「围绕 Emacs AI（gptel /…」所需的文件与端点，其他网络与外发默认拒绝。数据侧注意：请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D01-new-025）。成本口径同步记录：预算记录口径：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D01-new-025）。
8. **复盘与迁移。** 复盘「围绕 Emacs AI（gptel /…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 与关键样例，对比 Emacs AI（gptel / Aidermacs）… 是否退化，再决定是否迁移并更新来源日期。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「Emacs AI（gptel / Aidermacs…」时直接复用而不是重新摸索（记录 D01-new-025）。

## 工具事实卡（核验）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Emacs AI（gptel / Aidermacs） · Emacs 编辑器 AI 插件生态 · 社区开源 · （D01-new-025） |
| 定价档位与计费单位 | 插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担。（D01-new-025） |
| 许可与分发 | GPL 生态开源插件；模型服务另有条款。（D01-new-025） |
| 数据留存/训练条款 | 请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线，云端后端按 provider 隐私条款。（D01-new-025） |
| 上下文窗口与限制 | 上下文来自当前 buffer、region、org-mode 与显式附加文件；用户需手动控制缓冲大小与 token 预算。（D01-new-025） |
| 可用平台与模型 | GNU Emacs 27+（随插件要求）；支持 OpenAI、Anthropic、Gemini、Ollama、Kagi、OpenRouter 等后端。（D01-new-025） |
| CLI/配置命令或快捷键实例 | `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀；M-x gptel-menu；Aidermacs：M-x aidermacs-transient-menu。`（D01-new-025） |
| 权限/沙箱能力 | 编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff 并请求确认；敏感文件不自动上传。（D01-new-025） |
| 补充事实与适用版本 | gptel 支持 org 工具调用与 tool-use；Aidermacs 模仿 Aider 的 /add、/architect、git commit 流程，适合 Emacs 原生工作流。适用版本：2026-12 社区当前版本（D01-new-025） |
| 官方来源 URL 与核验日期 | [gptel](https://github.com/karthink/gptel)；[Aidermacs](https://github.com/MatthewZMD/aidermacs)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D01-new-025） |

## 实战模板与可执行示例

```bash
# 工具事实卡核验脚本（D01 ；核验日期：2026-12-16）
# 对象：Emacs AI（gptel / Aidermacs）（Emacs 编辑器 AI 插件生态 / 社区开源）
# 适用版本：2026-12 社区当前版本
gptel：C-c RET 发送、C-u C-c RET 带上下文前缀；M-x gptel-menu；Aidermacs：M-x aidermacs-transient-menu。
# 权限/沙箱核对：编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff 并请求确认；敏感文件不自动上传。
# 数据条款核对：请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线，云端后端按 provider 隐私条款。
# 官方来源：https://github.com/karthink/gptel ； https://github.com/MatthewZMD/aidermacs
# 记录：价格口径=插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担。；限制=上下文来自当前 buffer、region、org-mode 与显式附加文件…
```

- 以上命令/模板针对 Emacs AI（gptel / Aidermacs）（Emacs…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D01-new-025）。
- 执行顺序建议（记录 D01-new-025）：先核对 gptel 的版本/章节，再运行 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D01-new-025）。

## 对照表与判定矩阵

| 检查维度 | 「「Emacs AI（gptel / Aidermacs）」工…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 gptel 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖编辑结果写入独立 buffer… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 常见误区与纠正

1. **误区：** 在「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」中把「围绕 Emacs AI（gptel /…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 并通过 Emacs AI（gptel / Aidermacs） 价格档位…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」时忽略编辑结果写入独立 buffer 或需确认后替换… 的触发条件，只按顺利路径测试；**纠正：** 为「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」时引用未标版本的二手资料或模型自造参数，替代 gptel；**纠正：** 回到「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 Emacs AI（gptel / Aidermacs…）；**纠正：** 为「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单

- [ ] 已写明「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」的范围、禁止项与完成定义
- [ ] 已核对「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」所用 gptel 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」关键参数价格口径：插件开源免费（GPL-3.0… 与 Emacs AI（gptel / Aidermacs）（Emacs 编辑器 AI 插件生态 · 社区开源） 实际版本一致
- [ ] 已运行「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」的 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 并保存输出、退出码或波形/日志证据
- [ ] 已为「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」的编辑结果写入独立 buffer… 准备失败注入或反例检查
- [ ] 已确认「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「「Emacs AI（gptel / Aidermacs）」工具事实卡：定价、许可、命令与权限核验」与相关页面互链并在团队模板/记录中归档

## 延伸阅读

- 配套深化页：[r02-deepen-025-emacs-ai-team-adoption.md](r02-deepen-025-emacs-ai-team-adoption.md)
- 同模块关联：[r02-014-opencode.md](r02-014-opencode.md)（记录 D01-new-025）
- 跨模块阅读 D03：[r02-001-gpio-debounce-contract.md](../d03-spec-driven/r02-001-gpio-debounce-contract.md)（记录 D01-new-025）
- 专栏入口：[index.mdx](../index.mdx)（记录 D01-new-025）

## 资料来源与核验

以下来源用于「「Emacs AI（gptel / Aidermacs）」工…」口径核对（记录 D01-new-025），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- gptel：[https://github.com/karthink/gptel](https://github.com/karthink/gptel)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-025）
- Aidermacs：[https://github.com/MatthewZMD/aidermacs](https://github.com/MatthewZMD/aidermacs)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-025）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-025）
- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-025）

---

**上一篇**：[「Neovim AI 插件（avante.nvim / CodeCompanion）」深度事实卡](./r02-024-neovim-ai.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[「Tabnine」实查：计费档位、数据条款与沙箱边界](./r02-026-tabnine.md)
