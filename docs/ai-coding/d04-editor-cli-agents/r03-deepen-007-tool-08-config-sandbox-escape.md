---
title: "深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检查"
description: "沙箱逃逸检查：核对宿主机挂载、网络访问、密钥可见性与只读边界；对象 OpenAI Codex CLI 的配置文件与规则，补实测记录、失败复盘与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r03-007-tool-02-config.md"
fact_card: true
sources:
  - "Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 定价 · https://openai.com/api/pricing/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OpenAI Codex CLI 配置文件与规则——沙箱逃逸检查

把「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检查」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制…；验收以 `codex --version` 与「OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…」为准（核验日期 2026-12-16，记录 D04-deepen-007）。

## 对象、参数与验收锚点（D04-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（终端编码代理 · OpenAI） · 记录 D04-deepen-007 |
| 主题焦点 | 沙箱逃逸检查：核对宿主机挂载、网络访问、密钥可见性与只读边界；对象 OpenAI Codex CLI 的配置文件与规则，补实测记录、失败复盘与选型清单 · 记录 D04-deepen-007 |
| 关键参数/锚点 | 价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status…；记录… · 记录 D04-deepen-007 |
| 寄存器/事实/环境 | 命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；…；权限：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱…；视角：沙箱逃逸检查 · 记录 D04-deepen-007 |
| 主验证命令 | `codex --version` · 记录 D04-deepen-007 |
| 验收指标 | OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-deepen-007） · 记录 D04-deepen-007 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI；视角沙箱逃逸检查；核验日期：2026-12-16 · 记录 D04-deepen-007 |

## 场景拆解与适用边界（D04-deepen-007）

以 tool-02-config-sandbox-escape 为检索标识的这篇页面聚焦「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检查」。读者应先看对象 OpenAI Codex CLI（终端编码代理 · OpenAI） 与验收命令 codex --version，再按沙箱逃逸检查：核对宿主机挂载、网络访问、密钥可见性与只读边界；对象 OpenAI Codex CLI… 组织上下文，把每一步输出与官方文档章节一起归档。

若要把本页 tool-02-config-sandbox-escape 迁移到新芯片、新 SDK 或新工具版本，先重跑 codex --version 与关键边界样例，确认 approval 模式含 suggest/auto-edit/full-auto 语义…… 与登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受… 的检查仍然有效，再更新来源日期与适用版本（记录 D04-deepen-007）。

对 tool-02-config-sandbox-escape 的后续维护：关注 Codex CLI 文档的版本更新与条款变化，定期检查 approval 模式含 suggest/auto-edit/full-auto 语义…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D04-deepen-007）。

## 方法要点（8 条）（D04-deepen-007）

1. **目标与边界。** 围绕「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检查」，本页把「沙箱逃逸检查：核对宿主机挂载、网络访问、密钥可见性与只读边界；对象 OpenAI Codex…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 OpenAI Codex CLI 的终端编码代理选型、配置、权限与验收·沙箱逃逸检查，不顺手改写无关模块。在 OpenAI Codex CLI（终端编码代理 · OpenAI） 上执行前先固定版本与基线：价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D04-deepen-007）。在 D04-deepen-007 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
2. **输入与上下文。** 输入先准备 Codex CLI 文档的版本/章节/访问记录，以及命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；…；权限：approval 模式含 suggest… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D04-deepen-007）。长材料只保留与「沙箱逃逸检查：核对宿主机挂载、网络访问、密钥可见性与只读边界；对象 OpenAI Codex…」直接相关的窗口，其他内容做成可检索索引；旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-deepen-007） 不进入主提示词。对于 D04-deepen-007，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-007）。
3. **事实与参数。** 参数侧先记录价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business…；限制：上下文受所选 GPT…；涉及寄存器或配置字段时按命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；…；权限：approval 模式含 suggest… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D04-deepen-007）。涉及 OpenAI Codex CLI（终端编码代理 · OpenAI） 的运行环境与版本前提（2026-12 当前稳定 CLI；视角沙箱逃逸检查）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准。围绕 D04-deepen-007 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-007）。
4. **执行与步骤。** 执行按小步推进：先用 `codex --version` 建立基线，再完成「沙箱逃逸检查：核对宿主机挂载、网络访问、密钥可见性与只读边界；对象 OpenAI Codex…」的最小改动，每一步运行 `codex --version` 并保存退出码、输出摘要与耗时。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「OpenAI Codex CLI 的终端编码代理选型、配置、权限与验收·沙箱逃逸检查」的原始目标重新拆分。本页记录 D04-deepen-007 要求把「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检查」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 对「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检查」的验收要把核对其官方来源并运行 `codex --version` 或按工具说明干跑，记录输出版本与权限行为转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-deepen-007）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D04-deepen-007）。对于 D04-deepen-007，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-007）。
6. **风险与反例。** 最常见失误是把 approval 模式含 suggest/auto-edit/full-auto 语义…… 当成小问题跳过，结果在 OpenAI Codex CLI（终端编码代理 · OpenAI） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D04-deepen-007）。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 Codex CLI 文档对照版本，再运行 `codex --version` 或人工复核（记录 D04-deepen-007）。围绕 D04-deepen-007 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-007）。
7. **权限、合规与成本。** 执行「沙箱逃逸检查：核对宿主机挂载、网络访问、密钥可见性与只读边界；对象 OpenAI Codex…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。数据侧注意：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束……；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-deepen-007）。本页记录 D04-deepen-007 要求把「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检查」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-deepen-007） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读。跨工具或跨版本迁移前，把「沙箱逃逸检查：核对宿主机挂载、网络访问、密钥可见性与只读边界；对象 OpenAI Codex…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。对于 D04-deepen-007，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-007）。

## 工具事实核验表（D04-deepen-007）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | OpenAI Codex CLI · 终端编码代理 · OpenAI · 记录 D04-deepen-007 |
| 定价档位与计费单位 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key 按每百万 token 计费；具体额度以官网为准。（记录 D04-deepen-007） |
| 许可与分发 | 开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API。（记录 D04-deepen-007） |
| 数据留存/训练条款 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。（记录 D04-deepen-007） |
| 上下文窗口与限制 | 上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置。（记录 D04-deepen-007） |
| 可用平台与模型 | macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换。（记录 D04-deepen-007） |
| CLI/配置命令实例 | `codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status 查看上下文。`（记录 D04-deepen-007） |
| 权限/沙箱能力 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径。（记录 D04-deepen-007） |
| 补充事实与适用版本 | 配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持 AGENTS.md 约定。适用版本：2026-12 当前稳定 CLI（记录 D04-deepen-007） |
| 官方来源与核验日期 | [Codex CLI 文档](https://developers.openai.com/codex/cli/)；[OpenAI 定价](https://openai.com/api/pricing/)；核验日期：2026-12-16（记录 D04-deepen-007） |

## 实战示例与命令（D04-deepen-007）

```bash
#  D04 事实核验与门禁示例（记录 D04-deepen-007）
# 工具：OpenAI Codex CLI（终端编码代理 / OpenAI）
# 适用版本：2026-12 当前稳定 CLI；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
codex --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots…
codex --version | tee /tmp/r03_D04-deepen-007.log
# 4) 记录价格/许可/数据条款核对：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise…
# 官方来源：https://developers.openai.com/codex/cli/
```

- 针对「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检…」的落地顺序：先核对 Codex CLI 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-deepen-007）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-deepen-007）。

## 核验维度与判定表（D04-deepen-007）

| 维度 | 「深化：OpenAI Codex CLI…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 OpenAI Codex CLI 处理 OpenAI Codex CLI（终端编码代理 · OpenAI） 的配置文件与规则 | 官方文档：Codex CLI 文档 | 适用版本 2026-12 当前稳定 CLI |
| 权限与沙箱 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置… | settings/规则文件/审批记录 | 记录 D04-deepen-007 |
| 成本与配额 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位）… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。| 隐私条款/DPA/脱敏清单 | 记录 D04-deepen-007 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象深化：OpenAI Codex CLI…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 风险与证据矩阵（D04-deepen-007）

| 检查维度 | 「深化：OpenAI Codex CLI…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-007） |
| 事实来源 | 是否标注 Codex CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-007） |
| 执行复现 | `codex --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-007） |
| 风险样例 | 是否覆盖 approval 模式含 suggest/auto-edit… | 反例、日志或测试用例 | 记录 D04-deepen-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-007 |

## 常见误区（D04-deepen-007）

1. **误区（D04-deepen-007）：** 在「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检…」中把「沙箱逃逸检查：核对宿主机挂载、网络访问、密钥可见性与只读边界；对象 OpenAI…」当成口号，没有写成可执行验收标准（D04-deepen-007）；**纠正：** 改写为运行 `codex --version` 并通过 OpenAI Codex CLI 的价格档位/计费单位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-deepen-007）：** 处理「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检…」时忽略 approval 模式含 suggest/auto-edit… 的触发条件，只按顺利路径测试（D04-deepen-007）；**纠正：** 为 D04-deepen-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-007）：** 撰写「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检…」时引用未标版本的二手资料或模型自造参数，替代 Codex CLI 文档（D04-deepen-007）；**纠正：** 回到 D04-deepen-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-deepen-007）：** 推进「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-007）；**纠正：** 对 D04-deepen-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-007）：** 交付「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-007）；**纠正：** 为 D04-deepen-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D04-deepen-007）

- [ ] 已写明「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃逸检查」的范围、禁止项与完成定义（D04-deepen-007）
- [ ] 已核对 Codex CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-007）
- [ ] 已确认关键参数价格口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约… 与 OpenAI Codex CLI（终端编码代理 · OpenAI） 实际版本一致（D04-deepen-007）
- [ ] 已运行 `codex --version` 并保存输出、退出码或波形/日志证据（D04-deepen-007）
- [ ] 已为 approval 模式含 suggest/auto-edit… 准备失败注入或反例检查（D04-deepen-007）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-007）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-007）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-007）

## 关联阅读（D04-deepen-007）

- 基础页：[r03-007-tool-02-config.md](r03-007-tool-02-config.md)
- 同模块关联：[r03-deepen-065-tool-06-hooks-noninteractive-fail.md](r03-deepen-065-tool-06-hooks-noninteractive-fail.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-deepen-007）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-007）

## 资料来源（D04-deepen-007）

以下来源用于「深化：OpenAI Codex CLI 配置文件与规则——沙箱逃…」口径核对（记录 D04-deepen-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-007）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-007）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-007）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-007）

---

**上一篇**：[Claude Code 团队落地与选型——成本耗时对比](./r03-deepen-006-tool-07-rollout-cost-time.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenAI Codex CLI 权限与沙箱——团队准入清单](./r03-deepen-008-tool-09-permission-team-gate.md)
