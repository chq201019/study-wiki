---
title: "「Emacs AI（gptel / Aidermacs）」平台兼容与 WSL/容器核验：工具事实卡"
description: "围绕 Emacs AI（gptel / Aidermacs） 核验平台兼容与 WSL/容器：定价档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源，给出选型与验收清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "gptel · https://github.com/karthink/gptel · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Aidermacs · https://github.com/MatthewZMD/aidermacs · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 「Emacs AI（gptel / Aidermacs）」平台兼容与 WSL/容器核验：工具事实卡

本页解决「「Emacs AI（gptel / Aidermacs）」平台兼容与 WSL/容器核验：工具事实卡」中的具体环节——「围绕 Emacs AI（gptel / Aidermacs） 核验平台兼容与 WSL/容器：定价档位…」，所有建议都落到命令、表格、代码块或检查项上。本页锚点：价格口径：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担（记录 D01-new-025）。；限制：上下文来自当前 buffer…；验收以 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 与「Emacs AI（gptel / Aidermacs） 的价格档位/计费单位、许可、数据条款、上下文限制…」为准（核验日期 2026-12-16，记录 D01-new-025）。

## 本页锚点与事实参数（D01-new-025）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Emacs AI（gptel / Aidermacs）（Emacs 编辑器 AI 插件生态 · 社区开源） · 记录 D01-new-025 |
| 主题焦点 | 围绕 Emacs AI（gptel / Aidermacs） 核验平台兼容与 WSL/容器：定价档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源，给出选型与验收清单 · 记录 D01-new-025 |
| 关键参数/锚点 | 价格口径：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担。；限制：上下文来自当前 buffer、region、org-mode 与显式附加文件…；记录 D01-new-025 · 记录 D01-new-025 |
| 寄存器/事实/环境 | 命令：gptel：C-c RET 发送、C-u C-c RET 带上下文前缀；M-x gptel-menu；Aidermacs：M-x…；权限：编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff…；视角：平台兼容与 WSL/容器 · 记录 D01-new-025 |
| 主验证命令 | `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` · 记录 D01-new-025 |
| 验收指标 | Emacs AI（gptel / Aidermacs） 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、来源与日期全部落表并可复核（D01-new-025） · 记录 D01-new-025 |
| 适用版本/核验日期 | 2026-12 社区当前版本；视角平台兼容与 WSL/容器；核验日期：2026-12-16 · 记录 D01-new-025 |

## 场景拆解与适用边界（D01-new-025）

这条页面的唯一标识是 tool-25-platform，主题为「「Emacs AI（gptel / Aidermacs）」平台兼容与 WSL/容器核验：工具事实卡」。它强调先写清范围与禁止项，再用围绕 Emacs AI（gptel / Aidermacs） 核验平台兼容与 WSL/容器：定价档位、许可… 驱动实现，避免把 Emacs AI（gptel / Aidermacs）（Emacs 编辑器 AI 插件生态… 的未验证假设写成既成事实。

本页 tool-25-platform 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及围绕 Emacs AI（gptel / Aidermacs） 核验平台兼容与 WSL/容器：定价档位、许可… 的寄存器、时序或电气参数必须回到 gptel 核对并标注验证方式（记录 D01-new-025）。

对 tool-25-platform 的后续维护：关注 gptel 的版本更新与条款变化，定期检查编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D01-new-025）。

## 核心要点（D01-new-025）

1. **目标与边界。** 「「Emacs AI（gptel / Aidermacs）」平台兼容与 WSL/容器核验：工具事实卡」的目标不是堆叠术语，而是把「围绕 Emacs AI（gptel / Aidermacs） 核验平台兼容与 WSL/容器…」变成可复跑的动作、参数与证据，默认只改允许目录。对象是 Emacs AI（gptel / Aidermacs）（Emacs 编辑器 AI 插件生态 ·…，所有结论都要落到价格口径：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担。；限制：上下文来自当前 buffer、region… 与一条可执行的验收命令上，而不是停留在概念解释。对于 D01-new-025，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D01-new-025）。
2. **输入与上下文。** 输入先准备 gptel 的版本/章节/访问记录，以及命令：gptel：C-c RET 发送、C-u C-c RET 带上下文前缀；M-x gptel-menu；Aidermacs：M-x…；权限：编辑结果写入独立 buffer 或需确认后替换… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空。把旧博客价格、未标版本截图、未核实的二手评价与过期条款（D01-new-025） 排除在主上下文之外，用文件路径和行号按需引用，保证「「Emacs AI（gptel / Aidermacs）」平台兼容与 WSL/容器核验：工具事实卡」的每次判断都能回溯到原始证据。围绕 D01-new-025 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
3. **事实与参数。** 本页涉及的事实字段包括价格口径：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担。；限制：上下文来自当前 buffer、region… 与命令：gptel：C-c RET 发送、C-u C-c RET 带上下文前缀；M-x gptel-menu；Aidermacs：M-x…；权限：编辑结果写入独立 buffer 或需确认后替换…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16。在本页场景下，先确认 2026-12 社区当前版本；视角平台兼容与 WSL/容器与硬件/仓库实际版本一致，再引用价格口径：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担。；限制：上下文来自当前 buffer、region… 的数字、章节或条款；无法核验的项标注待上板/待手册核对。对于 D01-new-025，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D01-new-025）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「围绕 Emacs AI（gptel / Aidermacs） 核验平台兼容与 WSL/容器…」→ 运行 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` → 归档证据；`gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 用于确认工作区与基线状态。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「Emacs AI（gptel / Aidermacs） 的Emacs 编辑器 AI 插件生态选型、配置…」的原始目标重新拆分（记录 D01-new-025）。对于 D01-new-025，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D01-new-025）。
5. **验证与证据。** 验收证据必须覆盖 Emacs AI（gptel / Aidermacs） 的价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…：核对其官方来源并运行 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 或按工具说明干跑，记录输出版本与权限行为；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D01-new-025）。复验时对照 Emacs AI（gptel / Aidermacs） 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16 与适用版本已记录…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。在 D01-new-025 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-025）。
6. **风险与反例。** 在「「Emacs AI（gptel / Aidermacs）」平台兼容与 WSL/容器核验：工具事实卡」中最容易踩的坑是编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成……；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）…（数据留存… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人。在 D01-new-025 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-025）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「围绕 Emacs AI（gptel / Aidermacs） 核验平台兼容与 WSL/容器…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。成本口径同步记录：预算口径：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担…；按任务记录调用量、返工与人工复核工时…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。在 D01-new-025 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D01-new-025）。
8. **复盘与迁移。** 复盘「围绕 Emacs AI（gptel / Aidermacs） 核验平台兼容与 WSL/容器…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。本页结论只适用于已核验的 2026-12 社区当前版本；视角平台兼容与 WSL/容器；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D01-new-025）。本页记录 D01-new-025 要求把「「Emacs AI（gptel / Aidermacs）」平台兼容与 WSL/容器核验…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 工具事实核验表（D01-new-025）

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | Emacs AI（gptel / Aidermacs） · Emacs 编辑器 AI 插件生态 · 社区开源 · 记录 D01-new-025 |
| 定价档位与计费单位 | 插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担。（记录 D01-new-025） |
| 许可与分发 | GPL 生态开源插件；模型服务另有条款。（记录 D01-new-025） |
| 数据留存/训练条款 | 请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线，云端后端按 provider 隐私条款。（记录 D01-new-025） |
| 上下文窗口与限制 | 上下文来自当前 buffer、region、org-mode 与显式附加文件；用户需手动控制缓冲大小与 token 预算。（记录 D01-new-025） |
| 可用平台与模型 | GNU Emacs 27+（随插件要求）；支持 OpenAI、Anthropic、Gemini、Ollama、Kagi、OpenRouter 等后端。（记录 D01-new-025） |
| CLI/配置命令实例 | `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀；M-x gptel-menu；Aidermacs：M-x aidermacs-transient-menu。`（记录 D01-new-025） |
| 权限/沙箱能力 | 编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff 并请求确认；敏感文件不自动上传。（记录 D01-new-025） |
| 补充事实与适用版本 | gptel 支持 org 工具调用与 tool-use；Aidermacs 模仿 Aider 的 /add、/architect、git commit 流程，适合 Emacs 原生工作流。适用版本：2026-12 社区当前版本（记录 D01-new-025） |
| 官方来源与核验日期 | [gptel](https://github.com/karthink/gptel)；[Aidermacs](https://github.com/MatthewZMD/aidermacs)；核验日期：2026-12-16（记录 D01-new-025） |

## 实战示例与命令（D01-new-025）

```bash
#  D01 事实核验与门禁示例（记录 D01-new-025）
# 工具：Emacs AI（gptel / Aidermacs）（Emacs 编辑器 AI 插件生态 / 社区开源）
# 适用版本：2026-12 社区当前版本；核验日期：2026-12-16
# 1) 先只读确认版本与配置生效层级
gptel：C-c RET 发送、C-u C-c RET 带上下文前缀
# 2) 按最小授权检查可写目录、网络与危险命令拦截
pwd && git status --short && git diff --stat
# 3) 执行主验证并保存输出；权限/沙箱要求：编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff 并请求确认；敏感文件不自动上传。
gptel：C-c RET 发送、C-u C-c RET 带上下文前缀 | tee /tmp/r03_D01-new-025.log
# 4) 记录价格/许可/数据条款核对：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担。
# 官方来源：https://github.com/karthink/gptel
```

- 针对「「Emacs AI（gptel / Aidermacs）」平台兼容与…」的落地顺序：先核对 gptel 当前页面，再运行上面的只读命令并保存输出版本，最后比较预算与权限边界（记录 D01-new-025）。
- 若工具行为、价格、许可或模型列表与事实表不一致，以官网 2026-12-16 之后的最新页面为准，并在本页记录差异与复查日期（记录 D01-new-025）。

## 核验维度与判定表（D01-new-025）

| 维度 | 「「Emacs AI（gptel /…」核对内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 任务适配 | 用 Emacs AI（gptel / Aidermacs） 处理 Emacs AI（gptel / Aidermacs）（Emacs 编辑器 AI 插件生态 · 社区开源） 的平台兼容与 WSL/容器 | 官方文档：gptel | 适用版本 2026-12 社区当前版本 |
| 权限与沙箱 | 编辑结果写入独立 buffer 或需确认后替换；Aidermacs 的代码修改在 git 仓库中生成 diff 并请求确认；敏感文件不自动上传。| settings/规则文件/审批记录 | 记录 D01-new-025 |
| 成本与配额 | 插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key 或本地服务承担。| 账单/配额面板/人工工时 | 核验日期 2026-12-16 |
| 数据与合规 | 请求从 Emacs 直连所选后端（OpenAI/Anthropic/Ollama 等）；本地后端可完全离线，云端后端按 provider… | 隐私条款/DPA/脱敏清单 | 记录 D01-new-025 |
| 退出与迁移 | 把规则、命令与验收映射到替代工具并保留回滚（对象 「Emacs AI（gptel /…） | 迁移清单与回滚提交 | 通过 / 需复核 |

## 对照表与判定矩阵（D01-new-025）

| 检查维度 | 「「Emacs AI（gptel / Aidermacs…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-025） |
| 事实来源 | 是否标注 gptel 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-025） |
| 执行复现 | `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-025） |
| 风险样例 | 是否覆盖编辑结果写入独立 buffer 或需确认后替换；Aidermacs… | 反例、日志或测试用例 | 记录 D01-new-025 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-025 |

## 常见误区与纠正（D01-new-025）

1. **误区（D01-new-025）：** 在「「Emacs AI（gptel / Aidermacs）」平台兼容与…」中把「围绕 Emacs AI（gptel / Aidermacs） 核验平台兼容与…」当成口号，没有写成可执行验收标准（D01-new-025）；**纠正：** 改写为运行 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 并通过 Emacs AI（gptel / Aidermacs） 的价格档位/计费单位、许可…，留档输出与未覆盖边界。
2. **误区（D01-new-025）：** 处理「「Emacs AI（gptel / Aidermacs）」平台兼容与…」时忽略编辑结果写入独立 buffer 或需确认后替换；Aidermacs… 的触发条件，只按顺利路径测试（D01-new-025）；**纠正：** 为 D01-new-025 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-025）：** 撰写「「Emacs AI（gptel / Aidermacs）」平台兼容与…」时引用未标版本的二手资料或模型自造参数，替代 gptel（D01-new-025）；**纠正：** 回到 D01-new-025 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D01-new-025）：** 推进「「Emacs AI（gptel / Aidermacs）」平台兼容与…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-025）；**纠正：** 对 D01-new-025 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-025）：** 交付「「Emacs AI（gptel / Aidermacs）」平台兼容与…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-025）；**纠正：** 为 D01-new-025 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D01-new-025）

- [ ] 已写明「「Emacs AI（gptel / Aidermacs）」平台兼容与 WSL…」的范围、禁止项与完成定义（D01-new-025）
- [ ] 已核对 gptel 的版本/章节并记录核验日期 2026-12-16（D01-new-025）
- [ ] 已确认关键参数价格口径：插件开源免费（GPL-3.0 等以仓库为准）；模型费用由用户 API key… 与 Emacs AI（gptel / Aidermacs）（Emacs… 实际版本一致（D01-new-025）
- [ ] 已运行 `gptel：C-c RET 发送、C-u C-c RET 带上下文前缀` 并保存输出、退出码或波形/日志证据（D01-new-025）
- [ ] 已为编辑结果写入独立 buffer 或需确认后替换；Aidermacs… 准备失败注入或反例检查（D01-new-025）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-025）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-025）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-new-025）

## 延伸阅读（D01-new-025）

- 配套深化页：[r03-deepen-025-tool-25-migration.md](r03-deepen-025-tool-25-migration.md)
- 同模块关联：[r03-006-tool-06-team.md](r03-006-tool-06-team.md)（记录 D01-new-025）
- 跨模块阅读 D04：[r03-001-tool-01-config.md](../d04-editor-cli-agents/r03-001-tool-01-config.md)（记录 D01-new-025）
- 专栏入口：[index.mdx](../index.mdx)（记录 D01-new-025）

## 资料来源与核验（D01-new-025）

以下来源用于「「Emacs AI（gptel / Aidermacs…」口径核对（记录 D01-new-025），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- gptel：[https://github.com/karthink/gptel](https://github.com/karthink/gptel)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-025）
- Aidermacs：[https://github.com/MatthewZMD/aidermacs](https://github.com/MatthewZMD/aidermacs)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-025）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-025）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-025）

---

**上一篇**：[「Neovim AI 插件（avante.nvim / CodeCompanion）」插件生态与](./r03-024-tool-24-plugin.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[「Tabnine」中文任务与术语一致性核验：工具事实卡](./r03-026-tool-26-chinese.md)
