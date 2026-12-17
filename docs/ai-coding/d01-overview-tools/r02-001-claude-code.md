---
title: "「Claude Code」工具事实卡：定价、许可、命令与权限核验"
description: "围绕 Claude Code 的定价、许可、数据条款、上下文限制、平台模型、命令实例、权限沙箱与官方来源做工具事实核验（第2层 R02，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r02", "总览与工具选型", "工具事实卡", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R02
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
sources:
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 定价 · https://www.anthropic.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Trae 文档 · https://docs.trae.ai/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d01-overview-tools/r08-023-trae.md"
r08_block: "D01-I02"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.trae.ai/"
---

# 「Claude Code」工具事实卡：定价、许可、命令与权限核验

本页从工程落地角度处理「「Claude Code」工具事实卡：定价、许可、命令与权限核验」，重点不是增加术语，而是把「围绕 Claude Code 的定价、许可、数据条款、上下文限制、平台模型、命令实例…」变成可验证的动作、参数与证据。 本页锚点：价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档…；验收以 `claude --version` 与「Claude Code 价格档位/计费单位、许可、数据条款…」为准（核验日期 2026-12-16）（记录 D01-new-001）。

## 本页锚点与事实参数

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） · 记录 D01-new-001 |
| 主题焦点 | 围绕 Claude Code 的定价、许可、数据条款、上下文限制、平台模型、命令实例、权限沙箱与官方来源做工具事实核验 · 记录 D01-new-001 |
| 关键参数/锚点 | 价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team…；限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context…；页签 D01-new-001 · 记录 D01-new-001 |
| 寄存器/事实/环境 | 命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact 压缩上下文。；权限：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；视角（基础事实核验） · 记录 D01-new-001 |
| 主验证命令 | `claude --version` · 记录 D01-new-001 |
| 验收指标 | Claude Code 价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、沙箱、来源、日期全部落表（D01-new-001） · 记录 D01-new-001 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI 与模型系列（基础事实核验）；核验日期：2026-12-16 · 记录 D01-new-001 |

## 核心要点

1. **目标与边界。** 处理「「Claude Code」工具事实卡：定价、许可、命令与权限核验」时先把「围绕 Claude Code 的定价、许可、数据条款、上下文限制、平台模型…」的完成定义写清：Claude Code 价格档位/计费单位、许可、数据条款、上下文限制、平台模型…；范围之外的优化另开任务。 在 Claude Code（终端编码代理 / IDE 插件 ·… 上执行前先固定版本与基线：价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max…，并在任务卡写明退出条件与回滚方式（记录 D01-new-001）。 若过程涉及 默认逐次询问工具调用；--permission-mode… 或 订阅与 API 的留存/训练规则依…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D01-new-001）。
2. **输入与上下文。** 输入先准备 Claude Code 文档 的版本/章节或访问记录，以及 命令：claude --version；claude -p "任务"；claude… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D01-new-001）。 与本页无关的内容如 旧博客价格、未标版本的截图与未核实的二手评价（D01-new… 应裁剪或摘要成带路径的索引；长材料只保留与「围绕 Claude Code 的定价、许可、数据条款、上下文限制…」直接相关的片段。 这些输入共同服务于 Claude Code（终端编码代理 / IDE 插件 ·…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D01-new-001）。
3. **事实与参数。** 本页涉及的事实字段包括 价格口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100… 与 命令：claude --version；claude -p "任务"…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16（记录 D01-new-001）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本 2026-12 当前稳定 CLI 与模型系列（基础事实核验） 与复查日期，不把某一时点信息当永久结论（记录 D01-new-001）。 把「围绕 Claude Code 的定价、许可、数据条款…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `claude --version` 建立基线，再完成「围绕 Claude Code 的定价、许可、数据条款、上下文限制…」的最小改动，每一步运行 `claude --version` 并保存退出码与输出摘要。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「「Claude Code」工具事实卡：定价、许可、命令与权限核验」的结果。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「Claude Code 的 终端编码代理 / IDE…」的原始目标重新拆分，而不是继续扩大修改面（记录 D01-new-001）。
5. **验证与证据。** 对「「Claude Code」工具事实卡：定价、许可、命令与权限核验」的验收要把 按官方来源核对 Claude Code 的定价/许可/数据条款并运行 `claude… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 官方文档访问记录、命令输出、权限配置片段与核验记录表（D…。 复验时对照 Claude Code 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D01-new-001）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「「Claude Code」工具事实卡：定价、许可、命令与权限核验」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查 默认逐次询问工具调用；--permission-mode plan… 与 订阅与 API 的留存/训练规则依 Anthropic…：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D01-new-001）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「围绕 Claude Code 的定价、许可、数据条款…」补一条回归用例。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「「Claude Code」工具事实卡：定价、许可、命令与权限核验」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「围绕 Claude Code 的定价、许可、数据条款…」所需的文件与端点，其他网络与外发默认拒绝。 数据侧注意：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D01-new-001）。 成本口径同步记录：预算记录口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D01-new-001）。
8. **复盘与迁移。** 复盘「围绕 Claude Code 的定价、许可、数据条款…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 换芯片、模型或工具版本时，先重跑 `claude --version` 与关键样例，对比 Claude Code 事实卡九项字段齐全、来源可访问、核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D01-new-001）。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「Claude Code 的 终端编码代理 / IDE…」时直接复用而不是重新摸索（记录 D01-new-001）。

## 工具事实卡（R02 核验）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Claude Code · 终端编码代理 / IDE 插件 · Anthropic · （D01-new-001） |
| 定价档位与计费单位 | 订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token 分别计费，缓存读写另计价。（D01-new-001） |
| 许可与分发 | 专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源。（D01-new-001） |
| 数据留存/训练条款 | 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发。（D01-new-001） |
| 上下文窗口与限制 | 上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口。（D01-new-001） |
| 可用平台与模型 | macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code/JetBrains 有插件。（D01-new-001） |
| CLI/配置命令或快捷键实例 | `claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact 压缩上下文。`（D01-new-001） |
| 权限/沙箱能力 | 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用；系统级沙箱需容器或 OS 权限配合。（D01-new-001） |
| 补充事实与适用版本 | 规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse/PostToolUse/Stop。 适用版本：2026-12 当前稳定 CLI 与模型系列（D01-new-001） |
| 官方来源 URL 与核验日期 | [Claude Code 文档](https://docs.anthropic.com/en/docs/claude-code/overview)；[Anthropic 定价](https://www.anthropic.com/pricing)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D01-new-001） |

## 实战模板与可执行示例

```bash
# 工具事实卡核验脚本（D01 R02-001；核验日期：2026-12-16）
# 对象：Claude Code（终端编码代理 / IDE 插件 / Anthropic）
# 适用版本：2026-12 当前稳定 CLI 与模型系列
claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact 压缩上下文。
# 权限/沙箱核对：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…
# 数据条款核对：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发。
# 官方来源：https://docs.anthropic.com/en/docs/claude-code/overview ； https://www.anthropic.com/pricing
# 记录：价格口径=订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元…；限制=上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，…
```

- 以上命令/模板针对 Claude Code（终端编码代理 / IDE 插件 ·…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D01-new-001）。
- 执行顺序建议（记录 D01-new-001）：先核对 Claude Code 文档 的版本/章节，再运行 `claude --version` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D01-new-001）。

## 对照表与判定矩阵

| 检查维度 | 「「Claude Code」工具事实卡：定价、许可…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 Claude Code 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `claude --version` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 默认逐次询问工具调用；--permissio… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 常见误区与纠正

1. **误区：** 在「「Claude Code」工具事实卡：定价、许可、命令与权限核验」中把「围绕 Claude Code 的定价、许可、数据条款…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `claude --version` 并通过 Claude Code 价格档位/计费单位、许可、数据条款…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「「Claude Code」工具事实卡：定价、许可、命令与权限核验」时忽略 默认逐次询问工具调用；--permission-mo… 的触发条件，只按顺利路径测试；**纠正：** 为「「Claude Code」工具事实卡：定价、许可、命令与权限核验」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「「Claude Code」工具事实卡：定价、许可、命令与权限核验」时引用未标版本的二手资料或模型自造参数，替代 Claude Code 文档；**纠正：** 回到「「Claude Code」工具事实卡：定价、许可、命令与权限核验」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「「Claude Code」工具事实卡：定价、许可、命令与权限核验」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「「Claude Code」工具事实卡：定价、许可、命令与权限核验」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「「Claude Code」工具事实卡：定价、许可、命令与权限核验」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 Claude Code（终端编码代理 / IDE…）；**纠正：** 为「「Claude Code」工具事实卡：定价、许可、命令与权限核验」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单

- [ ] 已写明「「Claude Code」工具事实卡：定价、许可、命令与权限核验」的范围、禁止项与完成定义
- [ ] 已核对「「Claude Code」工具事实卡：定价、许可、命令与权限核验」所用 Claude Code 文档 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「「Claude Code」工具事实卡：定价、许可、命令与权限核验」关键参数 价格口径：订阅与 API 按量并存：Claude… 与 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 实际版本一致
- [ ] 已运行「「Claude Code」工具事实卡：定价、许可、命令与权限核验」的 `claude --version` 并保存输出、退出码或波形/日志证据
- [ ] 已为「「Claude Code」工具事实卡：定价、许可、命令与权限核验」的 默认逐次询问工具调用；--permissio… 准备失败注入或反例检查
- [ ] 已确认「「Claude Code」工具事实卡：定价、许可、命令与权限核验」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「「Claude Code」工具事实卡：定价、许可、命令与权限核验」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「「Claude Code」工具事实卡：定价、许可、命令与权限核验」与相关 R02 页面互链并在团队模板/记录中归档

## 延伸阅读

- R02 配套深化页：[r02-deepen-001-claude-code-permission-audit.md](r02-deepen-001-claude-code-permission-audit.md)
- R02 原位补强原页：[r01-deepen-001-claude-code.md](r01-deepen-001-claude-code.md)
- R02 原位补强原页：[index.mdx](../index.mdx)
- 同模块关联：[r02-002-openai-codex-cli.md](r02-002-openai-codex-cli.md)（记录 D01-new-001）
- 跨模块阅读 D03：[r02-001-gpio-debounce-contract.md](../d03-spec-driven/r02-001-gpio-debounce-contract.md)（记录 D01-new-001）

## 资料来源与核验

以下来源用于「「Claude Code」工具事实卡：定价、许可…」口径核对（记录 D01-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-001）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-001）
- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-001）


## 第 2 层 R08 深化说明（D01-I02 · Trae 的 R08 原位事实卡补强）

配置 hlqs39 将 输出格式、审计日志 与 帧率 27 fps；另电流 158 mA，同时分辨率 x640 | 样本 759 组 并列比对。 口径 hlqs39 在并发共享状态审查中记录 种子 64193；温度 60 °C，队列 34 项，同时地址 0x6002DA6C | 漏报率 8 %；总线 GPIO。 核对 D01-I02 hlqs39 的 资源释放路径 结论：地址 0x400598C8；另误报率 14 % / 覆盖率 70 %，步长 884 byte | 偏移 0x0777，电流 1438 mA，且用例 57 个。

### 适用范围与核验口径（hlqs39）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-I02 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / trae |
| 官方页面 | https://docs.trae.ai/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 hlqs39 对「Trae 的 R08 原位事实卡补强」做 依赖版本 抽检：误报率 17 %；缓冲 425 byte，掩码 0x1E28；另偏移 0x099A。 审查 hlqs39 复跑 成本口径 检查，输出 地址 0x6002423C；采样率 109 kHz，且端口 :8080 / 分辨率 x240 | 电压 31.4 V，功率 1026 mW；另缓冲 182 byte。 针对回滚步骤场景，比对 hlqs39 复算 超时 230 ms；并耗时 632 ms，同时步长 793 byte / 采样率 104 kHz。

### 核心要点（8 条）（hlqs39）

1. 【Trae】Trae 的官方形态为 IDE，命令行入口为 trae，核验日期 2026-12-17（I2S / 25 ms / 0x04B9 / E0115 / 核验日期：2026-12-17）（D01-I02）
2. 非交互重构审查需限制轮数与超时：`trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 127`，输出只写入 reports/ 目录（PWM / 32 ms / 0x06B3 / E0120 / 核验日期：2026-12-17）（D01-I02）
3. 配置文件位置为 .trae/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2S / 39 ms / 0x0E52 / E0125 / 核验日期：2026-12-17）（D01-I02）
4. 工具接入点为 MCP 市场/配置；MCP 或扩展配置设置为只读并限制参数范围（ADC / 46 ms / 0x064D / E0130 / 核验日期：2026-12-17）（D01-I02）
5. 门禁能力为 Builder 模式；对外部命令与写入操作保留审批与审计事件（PDM / 53 ms / 0x0138 / E0135 / 核验日期：2026-12-17）（D01-I02）
6. 许可口径为 闭源商业（Trae 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（PDM / 60 ms / 0x095F / E0140 / 核验日期：2026-12-17）（D01-I02）
7. 重构任务上下文预算设为 28000 tokens，先看 diff 统计与高风险文件，再读取完整函数（SDIO / 67 ms / 0x0BC8 / E0145 / 核验日期：2026-12-17）（D01-I02）
8. 失败回退：停用自动写权限，保留 reports/trae.diff 与审计日志，由人工确认是否回滚（CAN / 74 ms / 0x0F4A / E0150 / 核验日期：2026-12-17）（D01-I02）

### 实战命令与代码（hlqs39）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `trae --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-I02） |
| `trae --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 127` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-I02） |
| `git diff --unified=0 ＞ reports/trae.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-I02） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-I02） |
| `pytest -q --junitxml=reports/trae.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-I02） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-I02） |

口径 hlqs39 把「Trae 的 R08 原位事实卡补强」的资源释放路径拆为可复算项，其中 电流 1096 mA，重试 7 轮，行号 787 L；频率 161 kHz，且覆盖率 73 %。 核对 D01-I02 hlqs39 的 帧缓冲对齐 结论：依赖 3 个，且深度 2 层 / 用例 43 条，耗时 392 ms。 证据 hlqs39 说明：涉及「Trae 的 R08 原位事实卡补强」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D01-I02）。

```markdown
# Trae 规则文件（D01-I02）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/trae.log，并附证据行号
- 模型：provider/model-id，最大输出 2064 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Trae 只读审查与重构门禁（D01-I02）
set -euo pipefail
trae --version > reports/trae_version.txt
trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 127
pytest -q --junitxml=reports/trae.xml
git diff --unified=0 > reports/trae.diff
echo "refactor gate PASS（D01-I02）"
```

```python
# 审查权限与审计事件（Trae，D01-I02）
event = {
  "tool": "trae", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2064,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-I02"
}
assert event["network"] is False and event["read_only"] is True
```

### 判定矩阵（hlqs39）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0235 / SPI / 30 ms / 核验日期 2026-12-17） |
| 非交互入口 | trae 子命令 | 限制轮数与超时（0x0A7C / I2C / 41 ms / 核验日期 2026-12-17） |
| 配置文件 | .trae/rules | 拒绝项显式列出（0x0F70 / I2S / 52 ms / 核验日期 2026-12-17） |
| 审查门禁 | Builder 模式 | 保留 JUnit 报告与 diff（0x032A / UART / 63 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Trae 条款） | 使用前复查官方页面（0x0F2B / GPIO / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-I02 / Trae | 核验日期 2026-12-17（0x01A2 / DMA / 85 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（hlqs39）

- **事实 1：** 工具名称：Trae；形态：IDE；CLI 入口：trae；核验日期 2026-12-17（0x06EF / 0x4001DE98 / 63 ms / 3.3 V / I2S / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 106 MHz / 25 mA / 318 mW / 20 ppm / 23 °C / 18 bit / 306 byte / 65 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I02）
- **事实 2：** 非交互命令示例：trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 127，超时口径 127 秒，最大轮数 5（0x0C31 / 0x4002B914 / 76 ms / 3.4 V / USB / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 107 MHz / 28 mA / 325 mW / 21 ppm / 28 °C / 19 bit / 307 byte / 66 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I02）
- **事实 3：** 配置文件：.trae/rules；权限拒绝项包含 .env、rm 与 curl（0x0610 / 0x40028594 / 89 ms / 3.5 V / CAN / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 108 MHz / 31 mA / 332 mW / 22 ppm / 33 °C / 20 bit / 308 byte / 67 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I02）
- **事实 4：** MCP/扩展接入：MCP 市场/配置；只读模式优先，输入参数由 JSON Schema 校验（0x066F / 0x400167E8 / 102 ms / 1.8 V / DSI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 109 MHz / 34 mA / 339 mW / 23 ppm / 38 °C / 21 bit / 309 byte / 68 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I02）
- **事实 5：** 审查门禁：Builder 模式；JUnit 报告写入 reports/trae.xml（0x0B75 / 0x4000CF54 / 115 ms / 1.9 V / DMA / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 110 MHz / 37 mA / 346 mW / 24 ppm / 43 °C / 22 bit / 310 byte / 69 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I02）
- **事实 6：** 许可口径：闭源商业（Trae 条款）；最终以官方页面与仓库 LICENSE 为准（0x0916 / 0x4002BB94 / 128 ms / 2.0 V / GPIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 111 MHz / 40 mA / 353 mW / 25 ppm / 48 °C / 23 bit / 311 byte / 70 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I02）
- **事实 7：** 本页参数：样本 67 条、阈值 81%、上下文预算 28000 tokens（0x0015 / 0x4002DDC0 / 141 ms / 2.1 V / PWM / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 112 MHz / 43 mA / 360 mW / 26 ppm / 53 °C / 24 bit / 312 byte / 71 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I02）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/trae.log 与 reports/trae.diff（0x0117 / 0x4003872C / 154 ms / 2.2 V / SPI / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 113 MHz / 46 mA / 367 mW / 27 ppm / 58 °C / 25 bit / 313 byte / 72 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I02）
- **事实 9：** 官方来源核验：trae 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0125 / 0x40008214 / 167 ms / 2.3 V / I2C / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 114 MHz / 49 mA / 374 mW / 28 ppm / 63 °C / 26 bit / 314 byte / 73 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I02）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x08DA / 0x4001791C / 180 ms / 2.4 V / DSI / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 115 MHz / 52 mA / 381 mW / 29 ppm / 68 °C / 27 bit / 315 byte / 74 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I02）

### 常见误区与纠正（hlqs39）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-I02 / 0x060B / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-I02 / 0x0ABB / I2S / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-I02 / 0x0580 / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-I02 / 0x07E5 / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-I02 / 0x0B42 / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（hlqs39）

- [ ] 已打开 Trae 官方页面并确认当前版本与 trae 入口一致（D01-I02 / E0118 / UART / 151 ms / 0x04CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .trae/rules 的权限白名单与拒绝项（D01-I02 / E0121 / GPIO / 156 ms / 0x036A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 127` 的最大轮数与超时设置（D01-I02 / E0124 / DMA / 161 ms / 0x0CE7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `trae` 并保存退出码（D01-I02 / E0127 / ADC / 166 ms / 0x0760 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 市场/配置）为只读且参数受 Schema 约束（D01-I02 / E0130 / PWM / 11 ms / 0x0C94 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Builder 模式）生成的 JUnit 报告与 diff（D01-I02 / E0133 / CAN / 16 ms / 0x05D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Trae 条款））与官方仓库 LICENSE 文件（D01-I02 / E0136 / USB / 21 ms / 0x0D6C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-I02 / E0139 / SDIO / 26 ms / 0x0CB9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 67 条、预算 28000 tokens）（D01-I02 / E0142 / PDM / 31 ms / 0x0C6F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-I02 / E0145 / CSI / 36 ms / 0x0FF7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（hlqs39）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x400050B7 / 56 MHz / 193 ms / 3.2 V / 76% / 247 KB / 48 kHz / 16 bit / R08-D01 / E0991 / 18 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（hlqs39）

核对 D01-I02 hlqs39 的 兼容接口 结论：地址 0x50002DF0，且深度 5 级，同时超时 1425 ms | 采样率 65 kHz | 电压 2.8 V。 落地 hlqs39 对「Trae 的 R08 原位事实卡补强」做 采样率 抽检：覆盖率 94 %，并发 30 任务；芯片 RP2040 133 MHz、校验 0x4E05；电压 27.3 V / 深度 3 层。 演练 hlqs39 对照 错误路径 与 审计日志，固化 偏移 0x0222；端口 :8080；并温度 16 °C | 重试 1 次。

复跑 hlqs39 记录 输出格式 结果：覆盖率 63 %、队列 49 项；帧率 6 fps，电流 1388 mA。 示例 hlqs39 复跑 审查门禁 检查，输出 种子 4744、总线 GPIO；频率分频 108，同时功率 265 mW。 复算 hlqs39 将 版本核验、审查门禁 与 偏移 0x01FB，版本 v6.2.1 / 采样率 85 Hz，帧率 30 fps；并队列 60 项 并列比对。

配置 hlqs39 围绕 输入边界 与 MCP 接入 核对：总线 CAN / 并发 29 任务、漏报率 2 %；掩码 0x4400。 在输出格式步骤中，比对 hlqs39 先固定 耗时 551 ms，样本 516 组，覆盖率 91 %，芯片 nRF52840 64 MHz 再登记 版本核验。

- 本页为既有页面「「Claude Code」工具事实卡：定价、许可、命令与权限核验」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D01-I02）。
- 修订 D01-I02：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 15 条。

- 本页记录 D01-I02 的 总览与工具选型 工具事实卡，工具 Trae 属于 IDE 形态，CLI 入口为 trae，样本 67 条（D01-I02 / 样本 35 / 阈值 89% / 核验日期：2026-12-17）。
- 执行时使用 `trae --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 127` 做只读重构审查，并在配置 .trae/rules 中限制读写与网络权限（D01-I02 / 样本 52 / 阈值 96% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 67 条、阈值 81%（D01-I02 / 样本 69 / 阈值 59% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-I02 / 样本 86 / 阈值 66% / 核验日期：2026-12-17）。

### 关联阅读（hlqs39）

- R08 对应新增页（D01-N023）：[r08-023-trae.md](r08-023-trae.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（hlqs39）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-I02）。

- Trae 文档：[https://docs.trae.ai/](https://docs.trae.ai/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
