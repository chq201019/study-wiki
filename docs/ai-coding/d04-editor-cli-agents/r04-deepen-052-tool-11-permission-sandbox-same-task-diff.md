---
title: "深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照"
description: "跨工具同任务对照：对象 Aider 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-052-tool-11-permission-sandbox.md"
fact_card: true
sources:
  - "Aider 文档 · https://aider.chat/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Aider 仓库 · https://github.com/Aider-AI/aider · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照

这是一页可以照着执行的「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D04-deepen-052：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：深化：权限审批与沙箱实战手册…（D04-deepen-052）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Aider（终端结对编程 CLI · Aider） · 记录 D04-deepen-052 |
| 主题焦点 | 跨工具同任务对照：对象 Aider 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-052 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add file.py；…；计费口径：开源免费（Apache-2.0… · 记录 D04-deepen-052 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（Aider-AI/aider 仓库为准）。；权限：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认…；上下文：以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add 指定文件；token 预算可用… · 记录 D04-deepen-052 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-052 |
| 验收指标 | 逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-052） · 记录 D04-deepen-052 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-052 |

## 数据与来源事实（D04-deepen-052）

- **事实 1：** 工具身份：Aider 属于终端结对编程 CLI，厂商 Aider，适用版本 2026-12 当前版本（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI/Anthropic/Gemini/本地模型，按 provider…（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- **事实 3：** 许可事实：Apache-2.0 开源（Aider-AI/aider 仓库为准）（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- **事实 4：** 数据条款：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- **事实 5：** 上下文限制：以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add 指定文件；token 预算可用 --map-tokens 与自动摘要控制（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Python 环境）；任意终端；与 git 深度集成，每次修改自动形成提交（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- **事实 7：** 命令示例：`pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add file.py；/ask 只问答不改文件…`（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- **事实 8：** 权限与沙箱：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持 --no-auto-commits（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- **事实 9：** 补充配置事实：--read-only 只读文件、--watch-files 监听、/lint 与 --auto-test 在提交前跑测试；配置存于 .aider.conf.yml 与…；场景 PWM 死区与互补输出：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置…（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- **事实 10：** 官方来源：Aider 文档 https://aider.chat/docs/；核验日期 2026-12-16（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）

## 场景拆解与适用边界：深化：权限审批与沙箱实战手册…（D04-deepen-052）

本页从工程落地角度拆解「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」，把「跨工具同任务对照：对象 Aider 的权限审批与沙箱实战，补权限实测、失败回退…」转成可执行的输入、动作、产物与证据，覆盖 Aider（终端结对编程 CLI · Aider）。

从风险控制看，默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交…… 必须前置检查；同时要防止本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定……（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）。建议把两项写成失败注入或反例，并在 git diff --check && idf.py set-target esp32s3… 的复验记录中附上原始输出与结论（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）。

若本页 tool-11-permission-sandbox-same-task-diff 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 Aider 文档核对版本/章节 → 用 git diff --check && idf.py set-target esp32s3… 构造最小回归断言。修复后在记录 D04-deepen-052 中写明旧结论、新结论与复查日期。

## 方法要点（8 条）（D04-deepen-052）

1. **范围与完成定义。** 处理「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」时先把完成定义落成可执行条件：逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；改动范围限定在 Aider 的权限审批与沙箱实战与 PWM 死区与互补输出项目落地，不顺手重构无关模块。记录 D04-deepen-052 的对象为 Aider（终端结对编程 CLI · Aider），范围为 Aider 的权限审批与沙箱实战与 PWM 死区与互补输出项目落地。
2. **输入证据与上下文。** 整理「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：Apache-2.0 开源（Aider-AI/aider 仓库为准）。；权限：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff…，按需层只给与版本：2026-12 当前版本；命令：pipx install aider-chat；aider --model… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）。本页输入标识 tool-11-permission-sandbox-same-task-diff，来源锚点 Aider 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前版本；命令：pipx install aider-chat；aider --model… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：Apache-2.0 开源（Aider-AI/aider 仓库为准）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）。；权限：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff… 核对复位值与写后读回（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）。核验口径 D04-deepen-052：参数版本：2026-12 当前版本；命令：pipx install aider-chat；aider --model…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `pipx install aider-chat` 记录基线，再实施与跨工具同任务对照：对象 Aider 的权限审批与沙箱实战，补权限实测、失败回退… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-deepen-052：基线命令 pipx install aider-chat，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 Aider 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-deepen-052）、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）。通过标准（D04-deepen-052）：逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）。
6. **失败模式与纠偏。** 「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」的风险清单至少包含默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交……；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D04-deepen-052）：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交……；次级风险本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定……（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）。
7. **权限数据与成本边界。** 数据侧注意：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定…；固件镜像…；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）。边界记录（D04-deepen-052）：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定…；固件镜像…；成本口径计费口径：开源免费（Apache-2.0）；模型费用由用户自带 API key…；按任务记录调用量…（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 Aider 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-deepen-052） 未退化后再切换并保留回滚路径（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）。复查安排（D04-deepen-052）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）。

### 权限审批与沙箱实战实操示例：Aider（D04-deepen-052）

```bash
# 记录 D04-deepen-052｜工具：Aider｜适用版本：2026-12 当前版本
# 1) 只读确认版本与当前生效配置层级
pipx install aider-chat
# 2) 记录权限/沙箱事实：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持 --no-auto-commits。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-052-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-052.log
# 官方来源：https://aider.chat/docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-052）

| 维度 | 「深化：权限审批与沙箱实战手册：Aider ×…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Aider（终端结对编程 CLI · Aider） | 适用版本 2026-12 当前版本；记录 D04-deepen-052 |
| 权限与审批 | 默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：权限审批与沙箱实战手册：Aider ×…） | 迁移清单与回滚提交 |

## 风险与证据矩阵：深化：权限审批与沙箱实战手册…（D04-deepen-052）

| 检查维度 | 「深化：权限审批与沙箱实战手册：Aider × PWM…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-052） |
| 事实来源 | 是否标注 Aider 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-052） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-052） |
| 风险样例 | 是否覆盖默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… | 反例、日志或测试用例 | 记录 D04-deepen-052 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-052 |

## 失败样例（D04-deepen-052）

1. **误区（D04-deepen-052）：** 在「深化：权限审批与沙箱实战手册：Aider × PWM…」中把「跨工具同任务对照：对象 Aider 的权限审批与沙箱实战，补权限实测…」当口号，没有写成可执行验收标准（D04-deepen-052）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-052）：** 处理「深化：权限审批与沙箱实战手册：Aider × PWM…」时忽略默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… 的触发条件，只按顺利路径测试（D04-deepen-052）；**纠正：** 为 D04-deepen-052 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-052）：** 撰写「深化：权限审批与沙箱实战手册：Aider × PWM…」时引用未标版本的二手资料或模型自造参数，替代 Aider 文档（D04-deepen-052）；**纠正：** 回到 D04-deepen-052 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-052）：** 推进「深化：权限审批与沙箱实战手册：Aider × PWM…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-052）；**纠正：** 对 D04-deepen-052 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-052）：** 交付「深化：权限审批与沙箱实战手册：Aider × PWM…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-052）；**纠正：** 为 D04-deepen-052 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-deepen-052）

- [ ] 已写明「深化：权限审批与沙箱实战手册：Aider × PWM…」的范围、禁止项与完成定义（D04-deepen-052）
- [ ] 已核对 Aider 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：pipx install aider-chat… 与 Aider（终端结对编程 CLI · Aider） 实际版本一致（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- [ ] 已为默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… 准备失败注入或反例检查（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）

## 关联阅读（D04-deepen-052）

- 基础页：[r04-052-tool-11-permission-sandbox.md](r04-052-tool-11-permission-sandbox.md)
- 同模块关联：[r04-deepen-075-tool-15-team-cost-cost-time.md](r04-deepen-075-tool-15-team-cost-cost-time.md)（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）

## 来源与核验日期（D04-deepen-052）

以下来源用于「深化：权限审批与沙箱实战手册：Aider × PWM…」口径核对（记录 D04-deepen-052），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Aider 文档：[https://aider.chat/docs/](https://aider.chat/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- Aider 仓库：[https://github.com/Aider-AI/aider](https://github.com/Aider-AI/aider)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-052）（补充：见「深化：权限审批与沙箱实战手册：Aider × PWM 死区与互补输出——跨工具同任务对照」）

---

**上一篇**：[Aider 配置与规则文件实战：ADC 采样校准项目落地——成本耗时实测对比](./r04-deepen-051-tool-11-config-rule-cost-time.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Aider 配置实录：非交互批量与多文件补丁实战（Buck 电源树）——团队准入评分卡](./r04-deepen-053-tool-11-noninteractive-multifile-team-admission.md)
