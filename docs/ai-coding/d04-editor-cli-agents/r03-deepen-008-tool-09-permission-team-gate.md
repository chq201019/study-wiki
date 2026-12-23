---
title: "深化：OpenAI Codex CLI 权限与沙箱——团队准入清单"
description: "团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 OpenAI Codex CLI 的权限与沙箱，补实测记录、失败复盘与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r03-008-tool-02-permission.md"
fact_card: true
sources:
  - "Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 定价 · https://openai.com/api/pricing/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OpenAI Codex CLI 权限与沙箱——团队准入清单

本页从工程落地角度处理「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」，重点是把「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 OpenAI Codex CLI…」变成可验证的动作、参数与证据，覆盖 OpenAI Codex CLI（终端编码代理 · OpenAI）。本页锚点：价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制…；验收以 `codex --version` 与「OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…」为准（核验日期 2026-12-16，记录 D04-deepen-008）。

## 本页锚点与事实参数（D04-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（终端编码代理 · OpenAI） · 记录 D04-deepen-008 |
| 主题焦点 | 团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 OpenAI Codex CLI 的权限与沙箱，补实测记录、失败复盘与选型清单 · 记录 D04-deepen-008 |
| 关键参数/锚点 | 价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status…；记录… · 记录 D04-deepen-008 |
| 寄存器/事实/环境 | 命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；…；权限：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱…；视角：团队准入清单 · 记录 D04-deepen-008 |
| 主验证命令 | `codex --version` · 记录 D04-deepen-008 |
| 验收指标 | OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-deepen-008） · 记录 D04-deepen-008 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI；视角团队准入清单；核验日期：2026-12-16 · 记录 D04-deepen-008 |

## 场景拆解与适用边界（D04-deepen-008）

以 tool-02-permission-team-gate 为检索标识的这篇页面聚焦「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」。读者应先看对象 OpenAI Codex CLI（终端编码代理 · OpenAI） 与验收命令 codex --version，再按团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 OpenAI Codex CLI 的权限与沙箱… 组织上下文，把每一步输出与官方文档章节一起归档。

若要把本页 tool-02-permission-team-gate 迁移到新芯片、新 SDK 或新工具版本，先重跑 codex --version 与关键边界样例，确认 approval 模式含 suggest/auto-edit/full-auto 语义…… 与登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受… 的检查仍然有效，再更新来源日期与适用版本（记录 D04-deepen-008）。

对 tool-02-permission-team-gate 的后续维护：关注 Codex CLI 文档的版本更新与条款变化，定期检查 approval 模式含 suggest/auto-edit/full-auto 语义…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D04-deepen-008）。

## 核心要点（D04-deepen-008）

1. **目标与边界。** 围绕「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」，本页把「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 OpenAI Codex CLI…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 OpenAI Codex CLI 的终端编码代理选型、配置、权限与验收·团队准入清单，不顺手改写无关模块。本页的适用对象为 OpenAI Codex CLI（终端编码代理 · OpenAI），先对照 2026-12 当前稳定 CLI；视角团队准入清单确认前提，再决定采用哪条命令、模板或规格。围绕 D04-deepen-008 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-008）。
2. **输入与上下文。** 为「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」收集证据时优先给路径、章节号与版本：Codex CLI 文档为主来源，命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；…；权限：approval 模式含 suggest… 作为核对字段与反例来源。把旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-deepen-008） 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」的每次判断都能回溯到原始证据。围绕 D04-deepen-008 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-008）。
3. **事实与参数。** 本页涉及的事实字段包括价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT… 与命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；…；权限：approval 模式含 suggest…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D04-deepen-008）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D04-deepen-008。对于 D04-deepen-008，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
4. **执行与步骤。** 落地「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」时先运行 `codex --version` 记录当前状态，再按单变量原则修改；每次修改后用 `codex --version` 验证，失败则回到上一个可复现点。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-deepen-008）。本页记录 D04-deepen-008 要求把「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验证侧以 `codex --version` 为主命令，记录 OpenAI Codex CLI 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-deepen-008），并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」的遗留清单中跟踪到关闭；证据存放位置统一。在 D04-deepen-008 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-008）。
6. **风险与反例。** 在「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」中最容易踩的坑是 approval 模式含 suggest/auto-edit/full-auto 语义……；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…（数据留存… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D04-deepen-008）。在 D04-deepen-008 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-008）。
7. **权限、合规与成本。** 执行「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 OpenAI Codex CLI…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D04-deepen-008）。围绕 D04-deepen-008 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-008）。
8. **复盘与迁移。** 将本页的官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-deepen-008） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读。本页结论只适用于已核验的 2026-12 当前稳定 CLI；视角团队准入清单；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D04-deepen-008）。本页记录 D04-deepen-008 要求把「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 工具事实核验表（D04-deepen-008）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | OpenAI Codex CLI · 终端编码代理 · OpenAI · 记录 D04-deepen-008 |
| 定价档位与计费单位 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key 按每百万 token 计费；具体额度以官网为准。（记录 D04-deepen-008） |
| 许可与分发 | 开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API。（记录 D04-deepen-008） |
| 数据留存/训练条款 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。（记录 D04-deepen-008） |
| 上下文窗口与限制 | 上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置。（记录 D04-deepen-008） |
| 可用平台与模型 | macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换。（记录 D04-deepen-008） |
| CLI/配置命令实例 | `codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status 查看上下文。`（记录 D04-deepen-008） |
| 权限/沙箱能力 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径。（记录 D04-deepen-008） |
| 补充事实与适用版本 | 配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持 AGENTS.md 约定。适用版本：2026-12 当前稳定 CLI（记录 D04-deepen-008） |
| 官方来源与核验日期 | [Codex CLI 文档](https://developers.openai.com/codex/cli/)；[OpenAI 定价](https://openai.com/api/pricing/)；核验日期：2026-12-16（记录 D04-deepen-008） |

## 实战示例与命令（D04-deepen-008）

```bash
#  D04 事实核验与门禁示例（记录 D04-deepen-008）
# 工具：OpenAI Codex CLI（终端编码代理 / OpenAI）
# 适用版本：2026-12 当前稳定 CLI；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
codex --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots…
codex --version | tee /tmp/r03_D04-deepen-008.log
# 4) 记录价格/许可/数据条款核对：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise…
# 官方来源：https://developers.openai.com/codex/cli/
```

- 针对「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」的落地顺序：先核对 Codex CLI 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-deepen-008）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-deepen-008）。

## 核验维度与判定表（D04-deepen-008）

| 维度 | 「深化：OpenAI Codex CLI…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 OpenAI Codex CLI 处理 OpenAI Codex CLI（终端编码代理 · OpenAI） 的权限与沙箱 | 官方文档：Codex CLI 文档 | 适用版本 2026-12 当前稳定 CLI |
| 权限与沙箱 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置… | settings/规则文件/审批记录 | 记录 D04-deepen-008 |
| 成本与配额 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位）… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。| 隐私条款/DPA/脱敏清单 | 记录 D04-deepen-008 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象深化：OpenAI Codex CLI…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 对照表与判定矩阵（D04-deepen-008）

| 检查维度 | 「深化：OpenAI Codex CLI…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-008） |
| 事实来源 | 是否标注 Codex CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-008） |
| 执行复现 | `codex --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-008） |
| 风险样例 | 是否覆盖 approval 模式含 suggest/auto-edit… | 反例、日志或测试用例 | 记录 D04-deepen-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-008 |

## 常见误区与纠正（D04-deepen-008）

1. **误区（D04-deepen-008）：** 在「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」中把「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 OpenAI…」当成口号，没有写成可执行验收标准（D04-deepen-008）；**纠正：** 改写为运行 `codex --version` 并通过 OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-deepen-008）：** 处理「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」时忽略 approval 模式含 suggest/auto-edit… 的触发条件，只按顺利路径测试（D04-deepen-008）；**纠正：** 为 D04-deepen-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-008）：** 撰写「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」时引用未标版本的二手资料或模型自造参数，替代 Codex CLI 文档（D04-deepen-008）；**纠正：** 回到 D04-deepen-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-deepen-008）：** 推进「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-008）；**纠正：** 对 D04-deepen-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-008）：** 交付「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-008）；**纠正：** 为 D04-deepen-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D04-deepen-008）

- [ ] 已写明「深化：OpenAI Codex CLI 权限与沙箱——团队准入清单」的范围、禁止项与完成定义（D04-deepen-008）
- [ ] 已核对 Codex CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-008）
- [ ] 已确认关键参数价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约… 与 OpenAI Codex CLI（终端编码代理 · OpenAI） 实际版本一致（D04-deepen-008）
- [ ] 已运行 `codex --version` 并保存输出、退出码或波形/日志证据（D04-deepen-008）
- [ ] 已为 approval 模式含 suggest/auto-edit… 准备失败注入或反例检查（D04-deepen-008）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-008）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-008）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-008）

## 延伸阅读（D04-deepen-008）

- 基础页：[r03-008-tool-02-permission.md](r03-008-tool-02-permission.md)
- 同模块关联：[r03-deepen-068-tool-09-permission-conflict.md](r03-deepen-068-tool-09-permission-conflict.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-deepen-008）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-008）

## 资料来源与核验（D04-deepen-008）

以下来源用于「深化：OpenAI Codex CLI 权限与沙箱——团队准入清…」口径核对（记录 D04-deepen-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-008）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-008）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-008）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-008）

---

**上一篇**：[OpenAI Codex CLI 配置文件与规则——沙箱逃逸检查](./r03-deepen-007-tool-08-config-sandbox-escape.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenAI Codex CLI 非交互批量模式——替代工具迁移](./r03-deepen-009-tool-10-noninteractive-migrate.md)
