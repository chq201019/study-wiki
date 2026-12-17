---
title: "OpenAI Codex CLI 权限与沙箱实战：R03 配置、权限与验收"
description: "围绕 OpenAI Codex CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱、失败回退与可复现验证，服务 SPI Flash 指令与读写擦除 任务（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r03", "编辑器与 CLI 代理实战", "新写", "工具事实卡"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 定价 · https://openai.com/api/pricing/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OpenAI Codex CLI 权限与沙箱实战：R03 配置、权限与验收

本页解决「OpenAI Codex CLI 权限与沙箱实战：R03 配置、权限与验收」中的具体环节——「围绕 OpenAI Codex CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置…」，所有建议都落到命令、表格、代码块或检查项上。 本页锚点：价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制…；验收以 `codex --version` 与「OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…」为准（核验日期 2026-12-16，记录 D04-new-008）。

## 事实锚点（D04-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（终端编码代理 · OpenAI） · 记录 D04-new-008 |
| 主题焦点 | 围绕 OpenAI Codex CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令、权限沙箱、失败回退与可复现验证，服务 SPI Flash 指令与读写擦除 任务 · 记录 D04-new-008 |
| 关键参数/锚点 | 价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status…；记录… · 记录 D04-new-008 |
| 寄存器/事实/环境 | 命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；…；权限：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱…；视角：R03 事实核验 · 记录 D04-new-008 |
| 主验证命令 | `codex --version` · 记录 D04-new-008 |
| 验收指标 | OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-new-008） · 记录 D04-new-008 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI；视角 R03 事实核验；核验日期：2026-12-16 · 记录 D04-new-008 |

## 场景拆解与适用边界（D04-new-008）

这条 R03 页面的唯一标识是 tool-02-permission，主题为「OpenAI Codex CLI 权限与沙箱实战：R03 配置、权限与验收」。它强调先写清范围与禁止项，再用 围绕 OpenAI Codex CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令… 驱动实现，避免把 OpenAI Codex CLI（终端编码代理 · OpenAI） 的未验证假设写成既成事实。

实施时先记录基线：运行 codex --version 保存退出码、输出摘要与时间；再按单变量原则执行 围绕 OpenAI Codex CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）：配置、命令…。若出现 approval 模式含 suggest/auto-edit/full-auto 语义……，停止叠加补丁，回到最小复现并对照官方来源修正（编号 tool-02-permission）。

对 tool-02-permission 的后续维护：关注 Codex CLI 文档 的版本更新与条款变化，定期检查 approval 模式含 suggest/auto-edit/full-auto 语义…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D04-new-008）。

## 实践要点速览（D04-new-008）

1. **目标与边界。** 处理「OpenAI Codex CLI 权限与沙箱实战：R03 配置、权限与验收」时先把「围绕 OpenAI Codex CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）…」的完成定义写清：OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…；范围之外的优化另开任务并保留基线。 对象是 OpenAI Codex CLI（终端编码代理 · OpenAI），所有结论都要落到 价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D04-new-008）。 对于 D04-new-008，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-008）。
2. **输入与上下文。** 上下文从 Codex CLI 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D04-new-008）。 长材料只保留与「围绕 OpenAI Codex CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）…」直接相关的窗口，其他内容做成可检索索引；旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-new-008） 不进入主提示词。 本页记录 D04-new-008 要求把「OpenAI Codex CLI 权限与沙箱实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 本页涉及的事实字段包括 价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT… 与 命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；…；权限：approval 模式含 suggest…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D04-new-008）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D04-new-008。 在 D04-new-008 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
4. **执行与步骤。** 执行按小步推进：先用 `codex --version` 建立基线，再完成「围绕 OpenAI Codex CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）…」的最小改动，每一步运行 `codex --version` 并保存退出码、输出摘要与耗时。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-new-008）。 围绕 D04-new-008 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
5. **验证与证据。** 验证侧以 `codex --version` 为主命令，记录 OpenAI Codex CLI 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-new-008），并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场。 复验时对照 OpenAI Codex CLI 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-new-008）；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。 对于 D04-new-008，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-008）。
6. **风险与反例。** 风险侧重点检查 approval 模式含 suggest/auto-edit/full-auto 语义…… 与 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…（数据留存…：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D04-new-008）。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 Codex CLI 文档 对照版本，再运行 `codex --version` 或人工复核（记录 D04-new-008）。 本页记录 D04-new-008 要求把「OpenAI Codex CLI 权限与沙箱实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「OpenAI Codex CLI 权限与沙箱实战：R03 配置、权限与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 数据侧注意：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束……；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-new-008）。 本页记录 D04-new-008 要求把「OpenAI Codex CLI 权限与沙箱实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「OpenAI Codex CLI 权限与沙箱实战：R03 配置、权限与验收」的适用边界、围绕 OpenAI Codex CLI 的权限与沙箱（审批档位、命令白名单、只读模式与沙箱隔离）… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 换芯片、模型或工具版本时，先重跑 `codex --version` 与关键样例，对比 OpenAI Codex CLI 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-new-008） 是否退化，再决定是否迁移并更新来源日期。 本页记录 D04-new-008 要求把「OpenAI Codex CLI 权限与沙箱实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 工具事实核验表（D04-new-008）

| 核验字段 | R03 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | OpenAI Codex CLI · 终端编码代理 · OpenAI · 记录 D04-new-008 |
| 定价档位与计费单位 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key 按每百万 token 计费；具体额度以官网为准。（记录 D04-new-008） |
| 许可与分发 | 开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API。（记录 D04-new-008） |
| 数据留存/训练条款 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。（记录 D04-new-008） |
| 上下文窗口与限制 | 上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置。（记录 D04-new-008） |
| 可用平台与模型 | macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换。（记录 D04-new-008） |
| CLI/配置命令实例 | `codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status 查看上下文。`（记录 D04-new-008） |
| 权限/沙箱能力 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径。（记录 D04-new-008） |
| 补充事实与适用版本 | 配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持 AGENTS.md 约定。 适用版本：2026-12 当前稳定 CLI（记录 D04-new-008） |
| 官方来源与核验日期 | [Codex CLI 文档](https://developers.openai.com/codex/cli/)；[OpenAI 定价](https://openai.com/api/pricing/)；核验日期：2026-12-16（记录 D04-new-008） |

## 实战示例与命令（D04-new-008）

```bash
# R03 D04 事实核验与门禁示例（记录 D04-new-008）
# 工具：OpenAI Codex CLI（终端编码代理 / OpenAI）
# 适用版本：2026-12 当前稳定 CLI；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
codex --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots…
codex --version | tee /tmp/r03_D04-new-008.log
# 4) 记录价格/许可/数据条款核对：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise…
# 官方来源：https://developers.openai.com/codex/cli/
```

- 针对「OpenAI Codex CLI 权限与沙箱实战：R03 配置…」的落地顺序：先核对 Codex CLI 文档 当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-new-008）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-new-008）。

## 核验维度与判定表（D04-new-008）

| 维度 | 「OpenAI Codex CLI 权限与沙箱实战…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 OpenAI Codex CLI 处理 OpenAI Codex CLI（终端编码代理 · OpenAI） 的 权限与沙箱 | 官方文档：Codex CLI 文档 | 适用版本 2026-12 当前稳定 CLI |
| 权限与沙箱 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置… | settings/规则文件/审批记录 | 记录 D04-new-008 |
| 成本与配额 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位）… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。 | 隐私条款/DPA/脱敏清单 | 记录 D04-new-008 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 OpenAI Codex CLI 权限与沙箱实战…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 核验对照表（D04-new-008）

| 检查维度 | 「OpenAI Codex CLI 权限与沙箱实战：R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-008） |
| 事实来源 | 是否标注 Codex CLI 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-008） |
| 执行复现 | `codex --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-008） |
| 风险样例 | 是否覆盖 approval 模式含 suggest/auto-edit… | 反例、日志或测试用例 | 记录 D04-new-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-008 |

## 典型失败与纠正（D04-new-008）

1. **误区（D04-new-008）：** 在「OpenAI Codex CLI 权限与沙箱实战：R03 配置…」中把「围绕 OpenAI Codex CLI 的权限与沙箱（审批档位、命令白名单…」当成口号，没有写成可执行验收标准（D04-new-008）；**纠正：** 改写为运行 `codex --version` 并通过 OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-new-008）：** 处理「OpenAI Codex CLI 权限与沙箱实战：R03 配置…」时忽略 approval 模式含 suggest/auto-edit… 的触发条件，只按顺利路径测试（D04-new-008）；**纠正：** 为 D04-new-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-008）：** 撰写「OpenAI Codex CLI 权限与沙箱实战：R03 配置…」时引用未标版本的二手资料或模型自造参数，替代 Codex CLI 文档（D04-new-008）；**纠正：** 回到 D04-new-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-new-008）：** 推进「OpenAI Codex CLI 权限与沙箱实战：R03 配置…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-008）；**纠正：** 对 D04-new-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-008）：** 交付「OpenAI Codex CLI 权限与沙箱实战：R03 配置…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-008）；**纠正：** 为 D04-new-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D04-new-008）

- [ ] 已写明「OpenAI Codex CLI 权限与沙箱实战：R03 配置、权限与验收」的范围、禁止项与完成定义（D04-new-008）
- [ ] 已核对 Codex CLI 文档 的版本/章节并记录核验日期 2026-12-16（D04-new-008）
- [ ] 已确认关键参数 价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约… 与 OpenAI Codex CLI（终端编码代理 · OpenAI） 实际版本一致（D04-new-008）
- [ ] 已运行 `codex --version` 并保存输出、退出码或波形/日志证据（D04-new-008）
- [ ] 已为 approval 模式含 suggest/auto-edit… 准备失败注入或反例检查（D04-new-008）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-008）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-008）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D04-new-008）

## 延伸与互链（D04-new-008）

- R03 配套深化页：[r03-deepen-008-tool-09-permission-team-gate.md](r03-deepen-008-tool-09-permission-team-gate.md)
- 同模块关联：[r03-075-tool-13-noninteractive.md](r03-075-tool-13-noninteractive.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-new-008）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-new-008）

## 参考来源（D04-new-008）

以下来源用于「OpenAI Codex CLI 权限与沙箱实战：R03 配置…」口径核对（记录 D04-new-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-008）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-008）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-008）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-008）
