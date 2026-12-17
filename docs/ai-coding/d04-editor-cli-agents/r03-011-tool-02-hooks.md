---
title: "OpenAI Codex CLI hooks 与自定义命令实战：R03 配置、权限与验收"
description: "围绕 OpenAI Codex CLI 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）：配置、命令、权限沙箱、失败回退与可复现验证，服务 UART DMA 与环形缓冲接收 任务（第2层 R03，核验日期 2026-12-16）。"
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

# OpenAI Codex CLI hooks 与自定义命令实战：R03 配置、权限与验收

「OpenAI Codex CLI hooks 与自定义命令实战：R03 配置、权限与验收」面向需要交付结果的读者：读完应能说清对象 OpenAI Codex CLI（终端编码代理 · OpenAI）、关键参数与如何证明结果正确。 本页锚点：价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制…；验收以 `codex --version` 与「OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…」为准（核验日期 2026-12-16，记录 D04-new-011）。

## 本页锚点与事实参数（D04-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（终端编码代理 · OpenAI） · 记录 D04-new-011 |
| 主题焦点 | 围绕 OpenAI Codex CLI 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截）：配置、命令、权限沙箱、失败回退与可复现验证，服务 UART DMA 与环形缓冲接收 任务 · 记录 D04-new-011 |
| 关键参数/锚点 | 价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status…；记录… · 记录 D04-new-011 |
| 寄存器/事实/环境 | 命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；…；权限：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱…；视角：R03 事实核验 · 记录 D04-new-011 |
| 主验证命令 | `codex --version` · 记录 D04-new-011 |
| 验收指标 | OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-new-011） · 记录 D04-new-011 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI；视角 R03 事实核验；核验日期：2026-12-16 · 记录 D04-new-011 |

## 场景拆解与适用边界（D04-new-011）

以 tool-02-hooks 为检索标识的这篇 R03 页面聚焦「OpenAI Codex CLI hooks 与自定义命令实战：R03 配置、权限与验收」。读者应先看对象 OpenAI Codex CLI（终端编码代理 · OpenAI） 与验收命令 codex --version，再按 围绕 OpenAI Codex CLI 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截… 组织上下文，把每一步输出与官方文档章节一起归档。

实施时先记录基线：运行 codex --version 保存退出码、输出摘要与时间；再按单变量原则执行 围绕 OpenAI Codex CLI 的hooks 与自定义命令（工具调用前后门禁、审计日志与危险命令拦截…（记录 D04-new-011）。若出现 approval 模式含 suggest/auto-edit/full-auto 语义……，停止叠加补丁，回到最小复现并对照官方来源修正（编号 tool-02-hooks）。

对 tool-02-hooks 的后续维护：关注 Codex CLI 文档 的版本更新与条款变化，定期检查 approval 模式含 suggest/auto-edit/full-auto 语义…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D04-new-011）。

## 核心要点（D04-new-011）

1. **目标与边界。** 处理「OpenAI Codex CLI hooks 与自定义命令实战：R03 配置、权限与验收」时先把「围绕 OpenAI Codex CLI 的hooks 与自定义命令（工具调用前后门禁…」的完成定义写清：OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…；范围之外的优化另开任务并保留基线。 在 OpenAI Codex CLI（终端编码代理 · OpenAI） 上执行前先固定版本与基线：价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D04-new-011）。 围绕 D04-new-011 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-new-011）。
2. **输入与上下文。** 输入先准备 Codex CLI 文档 的版本/章节/访问记录，以及 命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；…；权限：approval 模式含 suggest… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D04-new-011）。 把 旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-new-011） 排除在主上下文之外，用文件路径和行号按需引用，保证「OpenAI Codex CLI hooks 与自定义命令实战：R03 配置、权限与验收」的每次判断都能回溯到原始证据。 对于 D04-new-011，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-011）。
3. **事实与参数。** 关键事实以 价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D04-new-011）。 在本页场景下，先确认 2026-12 当前稳定 CLI；视角 R03 事实核验 与硬件/仓库实际版本一致，再引用 价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D04-new-011）。 本页记录 D04-new-011 要求把「OpenAI Codex CLI hooks 与自定义命令实战：R03 配置、权限与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 落地「OpenAI Codex CLI hooks 与自定义命令实战：R03 配置、权限与验收」时先运行 `codex --version` 记录当前状态，再按单变量原则修改；每次修改后用 `codex --version` 验证，失败则回到上一个可复现点。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-new-011）。 围绕 D04-new-011 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-new-011）。
5. **验证与证据。** 验收证据必须覆盖 OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核…：核对其官方来源并运行 `codex --version` 或按工具说明干跑，记录输出版本与权限行为；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D04-new-011）。 复验时对照 OpenAI Codex CLI 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-new-011）；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。 围绕 D04-new-011 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-new-011）。
6. **风险与反例。** 风险侧重点检查 approval 模式含 suggest/auto-edit/full-auto 语义…… 与 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…（数据留存…：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D04-new-011）。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 Codex CLI 文档 对照版本，再运行 `codex --version` 或人工复核（记录 D04-new-011）。 围绕 D04-new-011 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-new-011）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「围绕 OpenAI Codex CLI 的hooks 与自定义命令（工具调用前后门禁…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录（记录 D04-new-011）。 成本口径同步记录：预算口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元…；按任务记录调用量、返工与人工复核工时…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D04-new-011）。 对于 D04-new-011，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-new-011）。
8. **复盘与迁移。** 交付后在记录中写清「OpenAI Codex CLI hooks 与自定义命令实战：R03 配置、权限与验收」的适用边界、围绕 OpenAI Codex CLI 的hooks 与自定义命令（工具调用前后门禁… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 跨工具或跨版本迁移前，把「围绕 OpenAI Codex CLI 的hooks 与自定义命令（工具调用前后门禁…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径（记录 D04-new-011）。 围绕 D04-new-011 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-new-011）。

## 工具事实核验表（D04-new-011）

| 核验字段 | R03 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | OpenAI Codex CLI · 终端编码代理 · OpenAI · 记录 D04-new-011 |
| 定价档位与计费单位 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key 按每百万 token 计费；具体额度以官网为准。（记录 D04-new-011） |
| 许可与分发 | 开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API。（记录 D04-new-011） |
| 数据留存/训练条款 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。（记录 D04-new-011） |
| 上下文窗口与限制 | 上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置。（记录 D04-new-011） |
| 可用平台与模型 | macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换。（记录 D04-new-011） |
| CLI/配置命令实例 | `codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status 查看上下文。`（记录 D04-new-011） |
| 权限/沙箱能力 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径。（记录 D04-new-011） |
| 补充事实与适用版本 | 配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持 AGENTS.md 约定。 适用版本：2026-12 当前稳定 CLI（记录 D04-new-011） |
| 官方来源与核验日期 | [Codex CLI 文档](https://developers.openai.com/codex/cli/)；[OpenAI 定价](https://openai.com/api/pricing/)；核验日期：2026-12-16（记录 D04-new-011） |

## 实战示例与命令（D04-new-011）

```bash
# R03 D04 事实核验与门禁示例（记录 D04-new-011）
# 工具：OpenAI Codex CLI（终端编码代理 / OpenAI）
# 适用版本：2026-12 当前稳定 CLI；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
codex --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots…
codex --version | tee /tmp/r03_D04-new-011.log
# 4) 记录价格/许可/数据条款核对：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise…
# 官方来源：https://developers.openai.com/codex/cli/
```

- 针对「OpenAI Codex CLI hooks 与自定义命令实战…」的落地顺序：先核对 Codex CLI 文档 当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-new-011）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-new-011）。

## 核验维度与判定表（D04-new-011）

| 维度 | 「OpenAI Codex CLI hooks…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 OpenAI Codex CLI 处理 OpenAI Codex CLI（终端编码代理 · OpenAI） 的 hooks 与自定义命令 | 官方文档：Codex CLI 文档 | 适用版本 2026-12 当前稳定 CLI |
| 权限与沙箱 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置… | settings/规则文件/审批记录 | 记录 D04-new-011 |
| 成本与配额 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位）… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。 | 隐私条款/DPA/脱敏清单 | 记录 D04-new-011 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 OpenAI Codex CLI hooks…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 对照表与判定矩阵（D04-new-011）

| 检查维度 | 「OpenAI Codex CLI hooks…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-011） |
| 事实来源 | 是否标注 Codex CLI 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-011） |
| 执行复现 | `codex --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-011） |
| 风险样例 | 是否覆盖 approval 模式含 suggest/auto-edit… | 反例、日志或测试用例 | 记录 D04-new-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-011 |

## 常见误区与纠正（D04-new-011）

1. **误区（D04-new-011）：** 在「OpenAI Codex CLI hooks 与自定义命令实战…」中把「围绕 OpenAI Codex CLI 的hooks 与自定义命令…」当成口号，没有写成可执行验收标准（D04-new-011）；**纠正：** 改写为运行 `codex --version` 并通过 OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-new-011）：** 处理「OpenAI Codex CLI hooks 与自定义命令实战…」时忽略 approval 模式含 suggest/auto-edit… 的触发条件，只按顺利路径测试（D04-new-011）；**纠正：** 为 D04-new-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-011）：** 撰写「OpenAI Codex CLI hooks 与自定义命令实战…」时引用未标版本的二手资料或模型自造参数，替代 Codex CLI 文档（D04-new-011）；**纠正：** 回到 D04-new-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-new-011）：** 推进「OpenAI Codex CLI hooks 与自定义命令实战…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-011）；**纠正：** 对 D04-new-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-011）：** 交付「OpenAI Codex CLI hooks 与自定义命令实战…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-011）；**纠正：** 为 D04-new-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D04-new-011）

- [ ] 已写明「OpenAI Codex CLI hooks 与自定义命令实战：R03 配置…」的范围、禁止项与完成定义（D04-new-011）
- [ ] 已核对 Codex CLI 文档 的版本/章节并记录核验日期 2026-12-16（D04-new-011）
- [ ] 已确认关键参数 价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约… 与 OpenAI Codex CLI（终端编码代理 · OpenAI） 实际版本一致（D04-new-011）
- [ ] 已运行 `codex --version` 并保存输出、退出码或波形/日志证据（D04-new-011）
- [ ] 已为 approval 模式含 suggest/auto-edit… 准备失败注入或反例检查（D04-new-011）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-011）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-011）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D04-new-011）

## 延伸阅读（D04-new-011）

- R03 配套深化页：[r03-deepen-011-tool-12-hooks-noninteractive-fail.md](r03-deepen-011-tool-12-hooks-noninteractive-fail.md)
- R03 原位补强原页：[workflow.mdx](../workflow.mdx)
- R03 原位补强原页：[r01-011-tools.md](r01-011-tools.md)
- 同模块关联：[r03-084-tool-14-rollout.md](r03-084-tool-14-rollout.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-new-011）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-new-011）

## 资料来源与核验（D04-new-011）

以下来源用于「OpenAI Codex CLI hooks 与自定义命令实战…」口径核对（记录 D04-new-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-011）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-011）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-011）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-011）
