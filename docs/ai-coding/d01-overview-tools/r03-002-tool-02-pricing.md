---
title: "「OpenAI Codex CLI」计费档位与预算口径核验：工具事实卡"
description: "围绕 OpenAI Codex CLI 核验计费档位与预算口径：定价档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源，给出选型与验收清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 定价 · https://openai.com/api/pricing/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 「OpenAI Codex CLI」计费档位与预算口径核验：工具事实卡

面对「「OpenAI Codex CLI」计费档位与预算口径核验：工具事实卡」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 OpenAI Codex CLI 核验计费档位与预算口径：定价档位、许可、数据条款、上下文限制…」展开。本页锚点：价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制…；验收以 `codex --version` 与「OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…」为准（核验日期 2026-12-16，记录 D01-new-002）。

## 场景锚点与输入事实（D01-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（终端编码代理 · OpenAI） · 记录 D01-new-002 |
| 主题焦点 | 围绕 OpenAI Codex CLI 核验计费档位与预算口径：定价档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源，给出选型与验收清单 · 记录 D01-new-002 |
| 关键参数/锚点 | 价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status…；记录… · 记录 D01-new-002 |
| 寄存器/事实/环境 | 命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；…；权限：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱…；视角：计费档位与预算口径 · 记录 D01-new-002 |
| 主验证命令 | `codex --version` · 记录 D01-new-002 |
| 验收指标 | OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D01-new-002） · 记录 D01-new-002 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI；视角计费档位与预算口径；核验日期：2026-12-16 · 记录 D01-new-002 |

## 场景拆解与适用边界（D01-new-002）

页面 tool-02-pricing（D01-new-002）讨论的主题是「「OpenAI Codex CLI」计费档位与预算口径核验：工具事实卡」。实际落地时，把围绕 OpenAI Codex CLI 核验计费档位与预算口径：定价档位、许可、数据条款、上下文限制、命令… 写成任务卡与检查项，并让所有结论都能回到 Codex CLI 文档的当前版本与日期。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D01-new-002）。对 OpenAI Codex CLI（终端编码代理 · OpenAI） 而言，特别要检查 approval 模式含 suggest/auto-edit/full-auto 语义…… 与登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受… 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D01-new-002）。

对 tool-02-pricing 的后续维护：关注 Codex CLI 文档的版本更新与条款变化，定期检查 approval 模式含 suggest/auto-edit/full-auto 语义…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D01-new-002）。

## 关键结论（8 条）（D01-new-002）

1. **目标与边界。** 围绕「「OpenAI Codex CLI」计费档位与预算口径核验：工具事实卡」，本页把「围绕 OpenAI Codex CLI 核验计费档位与预算口径：定价档位、许可、数据条款…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 OpenAI Codex CLI 的终端编码代理选型、配置、权限与验收·计费档位与预算口径，不顺手改写无关模块。对象是 OpenAI Codex CLI（终端编码代理 · OpenAI），所有结论都要落到价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D01-new-002）。围绕 D01-new-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D01-new-002）。
2. **输入与上下文。** 为「「OpenAI Codex CLI」计费档位与预算口径核验：工具事实卡」收集证据时优先给路径、章节号与版本：Codex CLI 文档为主来源，命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；…；权限：approval 模式含 suggest… 作为核对字段与反例来源。与本页无关的内容如旧博客价格、未标版本截图、未核实的二手评价与过期条款（D01-new-002） 应裁剪或摘要成带路径的索引；长材料只保留与「围绕 OpenAI Codex CLI 核验计费档位与预算口径：定价档位、许可、数据条款…」直接相关的片段。对于 D01-new-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D01-new-002）。
3. **事实与参数。** 关键事实以价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D01-new-002）。涉及 OpenAI Codex CLI（终端编码代理 · OpenAI） 的运行环境与版本前提（2026-12 当前稳定 CLI；视角计费档位与预算口径）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准。在 D01-new-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-002）。
4. **执行与步骤。** 落地「「OpenAI Codex CLI」计费档位与预算口径核验：工具事实卡」时先运行 `codex --version` 记录当前状态，再按单变量原则修改；每次修改后用 `codex --version` 验证，失败则回到上一个可复现点。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「OpenAI Codex CLI 的终端编码代理选型、配置、权限与验收·计费档位与预算口径」的原始目标重新拆分。对于 D01-new-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D01-new-002）。
5. **验证与证据。** 验证侧以 `codex --version` 为主命令，记录 OpenAI Codex CLI 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D01-new-002），并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D01-new-002）。在 D01-new-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-002）。
6. **风险与反例。** 在「「OpenAI Codex CLI」计费档位与预算口径核验：工具事实卡」中最容易踩的坑是 approval 模式含 suggest/auto-edit/full-auto 语义……；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…（数据留存… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D01-new-002）。围绕 D01-new-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D01-new-002）。
7. **权限、合规与成本。** 执行「围绕 OpenAI Codex CLI 核验计费档位与预算口径：定价档位、许可、数据条款…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。数据侧注意：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束……；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D01-new-002）。围绕 D01-new-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D01-new-002）。
8. **复盘与迁移。** 复盘「围绕 OpenAI Codex CLI 核验计费档位与预算口径：定价档位、许可、数据条款…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。跨工具或跨版本迁移前，把「围绕 OpenAI Codex CLI 核验计费档位与预算口径：定价档位、许可、数据条款…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。对于 D01-new-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D01-new-002）。

## 工具事实核验表（D01-new-002）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | OpenAI Codex CLI · 终端编码代理 · OpenAI · 记录 D01-new-002 |
| 定价档位与计费单位 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key 按每百万 token 计费；具体额度以官网为准。（记录 D01-new-002） |
| 许可与分发 | 开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API。（记录 D01-new-002） |
| 数据留存/训练条款 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。（记录 D01-new-002） |
| 上下文窗口与限制 | 上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置。（记录 D01-new-002） |
| 可用平台与模型 | macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换。（记录 D01-new-002） |
| CLI/配置命令实例 | `codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status 查看上下文。`（记录 D01-new-002） |
| 权限/沙箱能力 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径。（记录 D01-new-002） |
| 补充事实与适用版本 | 配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持 AGENTS.md 约定。适用版本：2026-12 当前稳定 CLI（记录 D01-new-002） |
| 官方来源与核验日期 | [Codex CLI 文档](https://developers.openai.com/codex/cli/)；[OpenAI 定价](https://openai.com/api/pricing/)；核验日期：2026-12-16（记录 D01-new-002） |

## 实战示例与命令（D01-new-002）

```bash
#  D01 事实核验与门禁示例（记录 D01-new-002）
# 工具：OpenAI Codex CLI（终端编码代理 / OpenAI）
# 适用版本：2026-12 当前稳定 CLI；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
codex --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots…
codex --version | tee /tmp/r03_D01-new-002.log
# 4) 记录价格/许可/数据条款核对：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise…
# 官方来源：https://developers.openai.com/codex/cli/
```

- 针对「「OpenAI Codex CLI」计费档位与预算口径核验：…」的落地顺序：先核对 Codex CLI 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D01-new-002）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D01-new-002）。

## 核验维度与判定表（D01-new-002）

| 维度 | 「「OpenAI Codex CLI」计费档位与预算口…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 OpenAI Codex CLI 处理 OpenAI Codex CLI（终端编码代理 · OpenAI） 的计费档位与预算口径 | 官方文档：Codex CLI 文档 | 适用版本 2026-12 当前稳定 CLI |
| 权限与沙箱 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置… | settings/规则文件/审批记录 | 记录 D01-new-002 |
| 成本与配额 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位）… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。| 隐私条款/DPA/脱敏清单 | 记录 D01-new-002 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 「OpenAI Codex CLI」计费档位与预算口…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 判定矩阵（D01-new-002）

| 检查维度 | 「「OpenAI Codex CLI」计费档位与预算口径核验…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-002） |
| 事实来源 | 是否标注 Codex CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-002） |
| 执行复现 | `codex --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-002） |
| 风险样例 | 是否覆盖 approval 模式含 suggest/auto-edit… | 反例、日志或测试用例 | 记录 D01-new-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-002 |

## 反例与纠偏（D01-new-002）

1. **误区（D01-new-002）：** 在「「OpenAI Codex CLI」计费档位与预算口径核验：…」中把「围绕 OpenAI Codex CLI 核验计费档位与预算口径：定价档位、许可…」当成口号，没有写成可执行验收标准（D01-new-002）；**纠正：** 改写为运行 `codex --version` 并通过 OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D01-new-002）：** 处理「「OpenAI Codex CLI」计费档位与预算口径核验：…」时忽略 approval 模式含 suggest/auto-edit… 的触发条件，只按顺利路径测试（D01-new-002）；**纠正：** 为 D01-new-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-002）：** 撰写「「OpenAI Codex CLI」计费档位与预算口径核验：…」时引用未标版本的二手资料或模型自造参数，替代 Codex CLI 文档（D01-new-002）；**纠正：** 回到 D01-new-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D01-new-002）：** 推进「「OpenAI Codex CLI」计费档位与预算口径核验：…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-002）；**纠正：** 对 D01-new-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-002）：** 交付「「OpenAI Codex CLI」计费档位与预算口径核验：…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-002）；**纠正：** 为 D01-new-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D01-new-002）

- [ ] 已写明「「OpenAI Codex CLI」计费档位与预算口径核验：工具事实卡」的范围、禁止项与完成定义（D01-new-002）
- [ ] 已核对 Codex CLI 文档的版本/章节并记录核验日期 2026-12-16（D01-new-002）
- [ ] 已确认关键参数价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约… 与 OpenAI Codex CLI（终端编码代理 · OpenAI） 实际版本一致（D01-new-002）
- [ ] 已运行 `codex --version` 并保存输出、退出码或波形/日志证据（D01-new-002）
- [ ] 已为 approval 模式含 suggest/auto-edit… 准备失败注入或反例检查（D01-new-002）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-002）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-002）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-new-002）

## 相关页面（D01-new-002）

- 配套深化页：[r03-deepen-002-tool-02-feedback.md](r03-deepen-002-tool-02-feedback.md)
- 同模块关联：[r03-006-tool-06-team.md](r03-006-tool-06-team.md)（记录 D01-new-002）
- 跨模块阅读 D04：[r03-001-tool-01-config.md](../d04-editor-cli-agents/r03-001-tool-01-config.md)（记录 D01-new-002）
- 专栏入口：[index.mdx](../index.mdx)（记录 D01-new-002）

## 来源与核验日期（D01-new-002）

以下来源用于「「OpenAI Codex CLI」计费档位与预算口径核验…」口径核对（记录 D01-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-002）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-002）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-002）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-002）

---

**上一篇**：[「Claude Code」选型边界与适配任务核验：工具事实卡](./r03-001-tool-01-selection.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[「OpenAI Codex Cloud」权限审批与沙箱边界核验：工具事实卡](./r03-003-tool-03-permission.md)
