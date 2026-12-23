---
title: "深化：Gemini CLI hooks 与自定义命令——团队准入清单"
description: "团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Gemini CLI 的hooks 与自定义命令，补实测记录、失败复盘与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r03-017-tool-03-hooks.md"
fact_card: true
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gemini API 定价 · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Gemini CLI hooks 与自定义命令——团队准入清单

「深化：Gemini CLI hooks 与自定义命令——团队准入清单」面向需要交付结果的读者：读完应能说清对象 Gemini CLI（终端编码代理 · Google）、关键参数与如何证明结果正确。本页锚点：价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网）…；限制…；验收以 `gemini --version` 与「Gemini CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-deepen-017）。

## 事实锚点（D04-deepen-017）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Gemini CLI（终端编码代理 · Google） · 记录 D04-deepen-017 |
| 主题焦点 | 团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Gemini CLI 的hooks 与自定义命令，补实测记录、失败复盘与选型清单 · 记录 D04-deepen-017 |
| 关键参数/锚点 | 价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网）…；限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token…；记录… · 记录 D04-deepen-017 |
| 寄存器/事实/环境 | 命令：gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；…；权限：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…；视角：团队准入清单 · 记录 D04-deepen-017 |
| 主验证命令 | `gemini --version` · 记录 D04-deepen-017 |
| 验收指标 | Gemini CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-deepen-017） · 记录 D04-deepen-017 |
| 适用版本/核验日期 | 2026-12 当前稳定版；视角团队准入清单；核验日期：2026-12-16 · 记录 D04-deepen-017 |

## 场景拆解与适用边界（D04-deepen-017）

本页标识 tool-03-hooks-team-gate（记录 D04-deepen-017）对应的工程场景是：深化：Gemini CLI hooks 与自定义命令——团队准入清单。它的价值不在于堆叠术语，而在于把团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Gemini CLI 的hooks… 拆成可执行的输入、动作、证据与回滚，并明确 Gemini CLI（终端编码代理 · Google） 上的适用版本与边界。

从风险控制看，approval-mode 含 default/auto_edit/yolo/plan… 是必须前置检查的项；同时要防止免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按…。建议把这两项写成失败注入或反例，并在 gemini --version 的复验记录中附上原始输出与结论（记录 D04-deepen-017）。

场景补充（tool-03-hooks-team-gate）：对象为 Gemini CLI（终端编码代理 · Google），当前核验的版本与日期是 2026-12 当前稳定版；视角团队准入清单。执行时只开放必要目录与工具，敏感数据先脱敏，预算按预算口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度…；按任务记录调用量… 记录，超过上限先缩小任务或压缩上下文（记录 D04-deepen-017）。

## 实践要点速览（D04-deepen-017）

1. **目标与边界。** 「深化：Gemini CLI hooks 与自定义命令——团队准入清单」的目标不是堆叠术语，而是把「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Gemini CLI 的hooks…」变成可复跑的动作、参数与证据，默认只改允许目录。对象是 Gemini CLI（终端编码代理 · Google），所有结论都要落到价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网）…；限制：上下文窗口取决于所选… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D04-deepen-017）。在 D04-deepen-017 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-017）。
2. **输入与上下文。** 为「深化：Gemini CLI hooks 与自定义命令——团队准入清单」收集证据时优先给路径、章节号与版本：Gemini CLI 文档为主来源，命令：gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；…；权限：approval-mode 含 default… 作为核对字段与反例来源。把旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-deepen-017） 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：Gemini CLI hooks 与自定义命令——团队准入清单」的每次判断都能回溯到原始证据。本页记录 D04-deepen-017 要求把「深化：Gemini CLI hooks 与自定义命令——团队准入清单」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 本页涉及的事实字段包括价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网）…；限制：上下文窗口取决于所选… 与命令：gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；…；权限：approval-mode 含 default…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D04-deepen-017）。在本页场景下，先确认 2026-12 当前稳定版；视角团队准入清单与硬件/仓库实际版本一致，再引用价格口径：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网）…；限制：上下文窗口取决于所选… 的数字、章节或条款；无法核验的项标注待上板/待手册核对。对于 D04-deepen-017，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-017）。
4. **执行与步骤。** 落地「深化：Gemini CLI hooks 与自定义命令——团队准入清单」时先运行 `gemini --version` 记录当前状态，再按单变量原则修改；每次修改后用 `gemini --version` 验证，失败则回到上一个可复现点。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「Gemini CLI 的终端编码代理选型、配置、权限与验收·团队准入清单」的原始目标重新拆分。对于 D04-deepen-017，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-017）。
5. **验证与证据。** 对「深化：Gemini CLI hooks 与自定义命令——团队准入清单」的验收要把核对其官方来源并运行 `gemini --version` 或按工具说明干跑，记录输出版本与权限行为转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-deepen-017）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：Gemini CLI hooks 与自定义命令——团队准入清单」的遗留清单中跟踪到关闭；证据存放位置统一。在 D04-deepen-017 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-017）。
6. **风险与反例。** 在「深化：Gemini CLI hooks 与自定义命令——团队准入清单」中最容易踩的坑是 approval-mode 含 default/auto_edit/yolo/plan，默认询问……；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Gemini CLI 的hooks…」补一条回归用例。对于 D04-deepen-017，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D04-deepen-017）。
7. **权限、合规与成本。** 执行「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Gemini CLI 的hooks…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D04-deepen-017）。围绕 D04-deepen-017 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
8. **复盘与迁移。** 交付后在记录中写清「深化：Gemini CLI hooks 与自定义命令——团队准入清单」的适用边界、团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Gemini CLI 的hooks… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。本页结论只适用于已核验的 2026-12 当前稳定版；视角团队准入清单；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D04-deepen-017）。本页记录 D04-deepen-017 要求把「深化：Gemini CLI hooks 与自定义命令——团队准入清单」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 工具事实核验表（D04-deepen-017）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Gemini CLI · 终端编码代理 · Google · 记录 D04-deepen-017 |
| 定价档位与计费单位 | 开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或 Vertex AI 计费。（记录 D04-deepen-017） |
| 许可与分发 | Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务。（记录 D04-deepen-017） |
| 数据留存/训练条款 | 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。（记录 D04-deepen-017） |
| 上下文窗口与限制 | 上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。（记录 D04-deepen-017） |
| 可用平台与模型 | macOS、Linux、Windows（Node.js 环境）；支持 Google 登录、GEMINI_API_KEY、Vertex AI；可在 VS Code 侧栏使用。（记录 D04-deepen-017） |
| CLI/配置命令实例 | `gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress。`（记录 D04-deepen-017） |
| 权限/沙箱能力 | approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md 规则。（记录 D04-deepen-017） |
| 补充事实与适用版本 | 支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行。适用版本：2026-12 当前稳定版（记录 D04-deepen-017） |
| 官方来源与核验日期 | [Gemini CLI 文档](https://google-gemini.github.io/gemini-cli/)；[Gemini API 定价](https://ai.google.dev/gemini-api/docs/pricing)；核验日期：2026-12-16（记录 D04-deepen-017） |

## 实战示例与命令（D04-deepen-017）

```bash
#  D04 事实核验与门禁示例（记录 D04-deepen-017）
# 工具：Gemini CLI（终端编码代理 / Google）
# 适用版本：2026-12 当前稳定版；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
gemini --version
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与…
gemini --version | tee /tmp/r03_D04-deepen-017.log
# 4) 记录价格/许可/数据条款核对：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini…
# 官方来源：https://google-gemini.github.io/gemini-cli/
```

- 针对「深化：Gemini CLI hooks 与自定义命令——团队准入清单」的落地顺序：先核对 Gemini CLI 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-deepen-017）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-deepen-017）。

## 核验维度与判定表（D04-deepen-017）

| 维度 | 「深化：Gemini CLI hooks…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Gemini CLI 处理 Gemini CLI（终端编码代理 · Google） 的 hooks 与自定义命令 | 官方文档：Gemini CLI 文档 | 适用版本 2026-12 当前稳定版 |
| 权限与沙箱 | approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS… | settings/规则文件/审批记录 | 记录 D04-deepen-017 |
| 成本与配额 | 开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认… | 隐私条款/DPA/脱敏清单 | 记录 D04-deepen-017 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象深化：Gemini CLI hooks…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 核验对照表（D04-deepen-017）

| 检查维度 | 「深化：Gemini CLI hooks…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-017） |
| 事实来源 | 是否标注 Gemini CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-017） |
| 执行复现 | `gemini --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-017） |
| 风险样例 | 是否覆盖 approval-mode 含 default/auto_edit… | 反例、日志或测试用例 | 记录 D04-deepen-017 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-017 |

## 典型失败与纠正（D04-deepen-017）

1. **误区（D04-deepen-017）：** 在「深化：Gemini CLI hooks 与自定义命令——团队准入清单」中把「团队准入清单：给出试用周期、评分卡、采购审批与推广步骤；对象 Gemini…」当成口号，没有写成可执行验收标准（D04-deepen-017）；**纠正：** 改写为运行 `gemini --version` 并通过 Gemini CLI 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-017）：** 处理「深化：Gemini CLI hooks 与自定义命令——团队准入清单」时忽略 approval-mode 含 default/auto_edit… 的触发条件，只按顺利路径测试（D04-deepen-017）；**纠正：** 为 D04-deepen-017 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-017）：** 撰写「深化：Gemini CLI hooks 与自定义命令——团队准入清单」时引用未标版本的二手资料或模型自造参数，替代 Gemini CLI 文档（D04-deepen-017）；**纠正：** 回到 D04-deepen-017 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-deepen-017）：** 推进「深化：Gemini CLI hooks 与自定义命令——团队准入清单」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-017）；**纠正：** 对 D04-deepen-017 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-017）：** 交付「深化：Gemini CLI hooks 与自定义命令——团队准入清单」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-017）；**纠正：** 为 D04-deepen-017 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D04-deepen-017）

- [ ] 已写明「深化：Gemini CLI hooks 与自定义命令——团队准入清单」的范围、禁止项与完成定义（D04-deepen-017）
- [ ] 已核对 Gemini CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-017）
- [ ] 已确认关键参数价格口径：开源 CLI 免费（Apache-2.0）；使用 Google… 与 Gemini CLI（终端编码代理 · Google） 实际版本一致（D04-deepen-017）
- [ ] 已运行 `gemini --version` 并保存输出、退出码或波形/日志证据（D04-deepen-017）
- [ ] 已为 approval-mode 含 default/auto_edit… 准备失败注入或反例检查（D04-deepen-017）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-017）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-017）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-017）

## 延伸与互链（D04-deepen-017）

- 基础页：[r03-017-tool-03-hooks.md](r03-017-tool-03-hooks.md)
- 同模块关联：[r03-deepen-018-tool-04-rollout-migrate.md](r03-deepen-018-tool-04-rollout-migrate.md)（记录 D04-deepen-017）
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-deepen-017）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-017）

## 参考来源（D04-deepen-017）

以下来源用于「深化：Gemini CLI hooks 与自定义命令——团队准入…」口径核对（记录 D04-deepen-017），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-017）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-017）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-017）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-017）

---

**上一篇**：[Gemini CLI 多文件编辑与冲突——沙箱逃逸检查](./r03-deepen-016-tool-01-multifile-sandbox-escape.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Gemini CLI 团队落地与选型——替代工具迁移](./r03-deepen-018-tool-04-rollout-migrate.md)
