---
title: "深化：opencode 团队落地与选型——成本耗时对比"
description: "成本耗时对比：记录安装、索引、首次响应、修复耗时与 token 口径；对象 opencode 的团队落地与选型，补实测记录、失败复盘与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r03-078-tool-13-rollout.md"
fact_card: true
sources:
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 仓库 · https://github.com/sst/opencode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# opencode 团队落地与选型——成本耗时对比

把「深化：opencode 团队落地与选型——成本耗时对比」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode…；限制：支持…；验收以 `opencode` 与「opencode 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为准（核验日期 2026-12-16，记录 D04-deepen-078）。

## 事实锚点（D04-deepen-078）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） · 记录 D04-deepen-078 |
| 主题焦点 | 成本耗时对比：记录安装、索引、首次响应、修复耗时与 token 口径；对象 opencode 的团队落地与选型，补实测记录、失败复盘与选型清单 · 记录 D04-deepen-078 |
| 关键参数/锚点 | 价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode…；限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置…；记录… · 记录 D04-deepen-078 |
| 寄存器/事实/环境 | 命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置…；权限：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；视角：成本耗时对比 · 记录 D04-deepen-078 |
| 主验证命令 | `opencode` · 记录 D04-deepen-078 |
| 验收指标 | opencode 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D04-deepen-078） · 记录 D04-deepen-078 |
| 适用版本/核验日期 | 2026-12 当前稳定版；视角成本耗时对比；核验日期：2026-12-16 · 记录 D04-deepen-078 |

## 场景拆解与适用边界（D04-deepen-078）

这条页面的唯一标识是 tool-13-rollout-cost-time，主题为「深化：opencode 团队落地与选型——成本耗时对比」。它强调先写清范围与禁止项，再用成本耗时对比：记录安装、索引、首次响应、修复耗时与 token 口径；对象 opencode… 驱动实现，避免把 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） 的未验证假设写成既成事实。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D04-deepen-078）。对 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） 而言，特别要检查 permission 可按 edit/bash/webfetch 设 ask/allow… 与会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于… 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D04-deepen-078）。

场景补充（tool-13-rollout-cost-time）：对象为 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)），当前核验的版本与日期是 2026-12 当前稳定版；视角成本耗时对比。执行时只开放必要目录与工具，敏感数据先脱敏，预算按预算口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担…；按任务记录调用量… 记录，超过上限先缩小任务或压缩上下文（记录 D04-deepen-078）。

## 实践要点速览（D04-deepen-078）

1. **目标与边界。** 围绕「深化：opencode 团队落地与选型——成本耗时对比」，本页把「成本耗时对比：记录安装、索引、首次响应、修复耗时与 token 口径；对象 opencode…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 opencode 的终端编码代理 / 桌面端选型、配置、权限与验收·成本耗时对比，不顺手改写无关模块。本页的适用对象为 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)），先对照 2026-12 当前稳定版；视角成本耗时对比确认前提，再决定采用哪条命令、模板或规格。在 D04-deepen-078 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-078）。
2. **输入与上下文。** 上下文从 opencode 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D04-deepen-078）。把旧博客价格、未标版本截图、未核实的二手评价与过期条款（D04-deepen-078） 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：opencode 团队落地与选型——成本耗时对比」的每次判断都能回溯到原始证据。在 D04-deepen-078 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-078）。
3. **事实与参数。** 本页涉及的事实字段包括价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode…；限制：支持 LSP 诊断… 与命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置…；权限：permission 可按 edit/bash…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D04-deepen-078）。涉及 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） 的运行环境与版本前提（2026-12 当前稳定版；视角成本耗时对比）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准。对于 D04-deepen-078，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
4. **执行与步骤。** 落地「深化：opencode 团队落地与选型——成本耗时对比」时先运行 `opencode` 记录当前状态，再按单变量原则修改；每次修改后用 `opencode` 验证，失败则回到上一个可复现点。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-deepen-078）。围绕 D04-deepen-078 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-078）。
5. **验证与证据。** 对「深化：opencode 团队落地与选型——成本耗时对比」的验收要把核对其官方来源并运行 `opencode` 或按工具说明干跑，记录输出版本与权限行为转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-deepen-078）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：opencode 团队落地与选型——成本耗时对比」的遗留清单中跟踪到关闭；证据存放位置统一。本页记录 D04-deepen-078 要求把「深化：opencode 团队落地与选型——成本耗时对比」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 最常见失误是把 permission 可按 edit/bash/webfetch 设 ask/allow/deny…… 当成小问题跳过，结果在 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D04-deepen-078）。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「成本耗时对比：记录安装、索引、首次响应、修复耗时与 token 口径；对象 opencode…」补一条回归用例。在 D04-deepen-078 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D04-deepen-078）。
7. **权限、合规与成本。** 执行「成本耗时对比：记录安装、索引、首次响应、修复耗时与 token 口径；对象 opencode…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。数据侧注意：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置（记录 D04-deepen-078）。…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-deepen-078）。本页记录 D04-deepen-078 要求把「深化：opencode 团队落地与选型——成本耗时对比」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的官方文档访问记录、命令/版本输出、权限配置片段与事实核验表（D04-deepen-078） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读。换芯片、模型或工具版本时，先重跑 `opencode` 与关键样例，对比 opencode 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录（D04-deepen-078） 是否退化，再决定是否迁移并更新来源日期。围绕 D04-deepen-078 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D04-deepen-078）。

## 工具事实核验表（D04-deepen-078）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | opencode · 终端编码代理 / 桌面端 · opencode (SST 社区项目) · 记录 D04-deepen-078 |
| 定价档位与计费单位 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费。（记录 D04-deepen-078） |
| 许可与分发 | 开源项目（许可证以官方仓库 LICENSE 为准（2026-12-16 复核，不再把旧仓库 MIT 声明当现状））。（记录 D04-deepen-078） |
| 数据留存/训练条款 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。（记录 D04-deepen-078） |
| 上下文窗口与限制 | 支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制。（记录 D04-deepen-078） |
| 可用平台与模型 | macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持多家 provider（数量随版本变化，以官方文档为准）与本地模型。（记录 D04-deepen-078） |
| CLI/配置命令实例 | `opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model、provider、permission 与 agent。`（记录 D04-deepen-078） |
| 权限/沙箱能力 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划。（记录 D04-deepen-078） |
| 补充事实与适用版本 | opencode.json 支持 \$schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则。适用版本：2026-12 当前稳定版（记录 D04-deepen-078） |
| 官方来源与核验日期 | [opencode 文档](https://opencode.ai/docs/)；[opencode 仓库](https://github.com/sst/opencode)；核验日期：2026-12-16（记录 D04-deepen-078） |

## 实战示例与命令（D04-deepen-078）

```bash
#  D04 事实核验与门禁示例（记录 D04-deepen-078）
# 工具：opencode（终端编码代理 / 桌面端 / opencode (SST 社区项目)）
# 适用版本：2026-12 当前稳定版；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
opencode
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划。
opencode | tee /tmp/r03_D04-deepen-078.log
# 4) 记录价格/许可/数据条款核对：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按…
# 官方来源：https://opencode.ai/docs/
```

- 针对「深化：opencode 团队落地与选型——成本耗时对比」的落地顺序：先核对 opencode 文档当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D04-deepen-078）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D04-deepen-078）。

## 核验维度与判定表（D04-deepen-078）

| 维度 | 「深化：opencode 团队落地与选型——成本耗时对…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 opencode 处理 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） 的团队落地与选型 | 官方文档：opencode 文档 | 适用版本 2026-12 当前稳定版 |
| 权限与沙箱 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切… | settings/规则文件/审批记录 | 记录 D04-deepen-078 |
| 成本与配额 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按… | 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。| 隐私条款/DPA/脱敏清单 | 记录 D04-deepen-078 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象深化：opencode 团队落地与选型——成本耗时对…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 核验对照表（D04-deepen-078）

| 检查维度 | 「深化：opencode 团队落地与选型——成本耗时对比」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-078） |
| 事实来源 | 是否标注 opencode 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-078） |
| 执行复现 | `opencode` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-078） |
| 风险样例 | 是否覆盖 permission 可按 edit/bash/webfetch 设… | 反例、日志或测试用例 | 记录 D04-deepen-078 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-078 |

## 典型失败与纠正（D04-deepen-078）

1. **误区（D04-deepen-078）：** 在「深化：opencode 团队落地与选型——成本耗时对比」中把「成本耗时对比：记录安装、索引、首次响应、修复耗时与 token 口径；对象…」当成口号，没有写成可执行验收标准（D04-deepen-078）；**纠正：** 改写为运行 `opencode` 并通过 opencode 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-078）：** 处理「深化：opencode 团队落地与选型——成本耗时对比」时忽略 permission 可按 edit/bash/webfetch 设… 的触发条件，只按顺利路径测试（D04-deepen-078）；**纠正：** 为 D04-deepen-078 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-078）：** 撰写「深化：opencode 团队落地与选型——成本耗时对比」时引用未标版本的二手资料或模型自造参数，替代 opencode 文档（D04-deepen-078）；**纠正：** 回到 D04-deepen-078 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D04-deepen-078）：** 推进「深化：opencode 团队落地与选型——成本耗时对比」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-078）；**纠正：** 对 D04-deepen-078 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-078）：** 交付「深化：opencode 团队落地与选型——成本耗时对比」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-078）；**纠正：** 为 D04-deepen-078 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D04-deepen-078）

- [ ] 已写明「深化：opencode 团队落地与选型——成本耗时对比」的范围、禁止项与完成定义（D04-deepen-078）
- [ ] 已核对 opencode 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-078）
- [ ] 已确认关键参数价格口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选… 与 opencode（终端编码代理 / 桌面端 · opencode… 实际版本一致（D04-deepen-078）
- [ ] 已运行 `opencode` 并保存输出、退出码或波形/日志证据（D04-deepen-078）
- [ ] 已为 permission 可按 edit/bash/webfetch 设… 准备失败注入或反例检查（D04-deepen-078）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-078）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-078）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-078）

## 延伸与互链（D04-deepen-078）

- 基础页：[r03-078-tool-13-rollout.md](r03-078-tool-13-rollout.md)
- 同模块关联：[r03-deepen-046-tool-01-multifile-perm-audit.md](r03-deepen-046-tool-01-multifile-perm-audit.md)
- 跨模块阅读 D07：[r03-001-diff-review.md](../d07-ai-code-review/r03-001-diff-review.md)（记录 D04-deepen-078）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-078）

## 参考来源（D04-deepen-078）

以下来源用于「深化：opencode 团队落地与选型——成本耗时对比」口径核对（记录 D04-deepen-078），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-078）
- opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-078）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-078）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-078）

> **易变信息复查修订（2026-12-16）**：复核页面 `d04-editor-cli-agents/r03-deepen-078-tool-04-rollout-cost-time.md` 时发现原表述（旧仓库 MIT 许可声明与旧 provider 数量口径）与当前官方来源/版本口径不一致，已改为「许可证以官方仓库 LICENSE 为准（2026-12-16 复核，不再把旧仓库 MIT 声明当现状）; 开源项目（许可证以官方仓库为准」。修订依据：官方仓库 LICENSE、opencode 文档与工具事实卡（核验日期 2026-12-16）；本页 URL、标题与其余正文保持不变。

---

**上一篇**：[opencode hooks 与自定义命令——多文件冲突复盘](./r03-deepen-077-tool-02-hooks-conflict.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Claude Code 配置与规则文件实战：ADC 采样校准项目落地](./r04-001-tool-01-config-rule.md)
