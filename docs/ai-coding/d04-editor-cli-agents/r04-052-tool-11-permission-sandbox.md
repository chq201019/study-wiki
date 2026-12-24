---
title: "权限审批与沙箱实战手册：Aider × PWM 死区与互补输出"
description: "围绕 Aider 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 PWM 死区与互补输出任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Aider 文档 · https://aider.chat/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Aider 仓库 · https://github.com/Aider-AI/aider · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：Aider × PWM 死区与互补输出

本页从工程落地角度拆解「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」，把「围绕 Aider 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置…」转成可执行的输入、动作、产物与证据，覆盖 Aider（终端结对编程 CLI · Aider）。本页记录 D04-new-052：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 本页信息卡：权限审批与沙箱实战手册：Aider…（D04-new-052）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Aider（终端结对编程 CLI · Aider） · 记录 D04-new-052 |
| 主题焦点 | 围绕 Aider 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 PWM 死区与互补输出任务 · 记录 D04-new-052 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add file.py；…；计费口径：开源免费（Apache-2.0… · 记录 D04-new-052 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（Aider-AI/aider 仓库为准）。；权限：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认…；上下文：以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add 指定文件；token 预算可用… · 记录 D04-new-052 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-052 |
| 验收指标 | 逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-052） · 记录 D04-new-052 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-052 |

## 可核验事实清单（10 项）（D04-new-052）

- **事实 1：** 工具身份：Aider 属于终端结对编程 CLI，厂商 Aider，适用版本 2026-12 当前版本（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI/Anthropic/Gemini/本地模型，按 provider…（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- **事实 3：** 许可事实：Apache-2.0 开源（Aider-AI/aider 仓库为准）（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- **事实 4：** 数据条款：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- **事实 5：** 上下文限制：以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add 指定文件；token 预算可用 --map-tokens 与自动摘要控制（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Python 环境）；任意终端；与 git 深度集成，每次修改自动形成提交（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- **事实 7：** 命令示例：`pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add file.py；/ask 只问答不改文件…`（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- **事实 8：** 权限与沙箱：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持 --no-auto-commits（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- **事实 9：** 补充配置事实：--read-only 只读文件、--watch-files 监听、/lint 与 --auto-test 在提交前跑测试；配置存于 .aider.conf.yml 与…；场景 PWM 死区与互补输出：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置…（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- **事实 10：** 官方来源：Aider 文档 https://aider.chat/docs/；核验日期 2026-12-16（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）

## 场景拆解与适用边界：权限审批与沙箱实战手册：Aider…（D04-new-052）

用「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

实施时先记录基线：运行 git diff --check && idf.py set-target esp32s3… 保存退出码、输出摘要与时间；再按单变量原则处理围绕 Aider 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）…。若出现默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交……，停止叠加补丁，回到最小复现并对照官方来源修正（tool-11-permission-sandbox）。

页面 D04-new-052 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 888/4095、Vref 3300 mV → 715 mV；周期 2080 tick、占空比 369‰ → 比较值 768；4480 mA 经 40 mΩ 检流 → 1792 mV；输入 2180 token、输出 280 token 按 0.30/1.20 美元每百万 token 估算 \$0.00099。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）。

## 关键结论与口径（D04-new-052）

1. **范围与完成定义。** 「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」的第一项约束是写清目标与禁止项：只围绕围绕 Aider 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-new-052 的对象为 Aider（终端结对编程 CLI · Aider），范围为 Aider 的权限审批与沙箱实战与 PWM 死区与互补输出项目落地。
2. **输入证据与上下文。** 整理「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：Apache-2.0 开源（Aider-AI/aider 仓库为准）。；权限：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff…，按需层只给与版本：2026-12 当前版本；命令：pipx install aider-chat；aider --model… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）。本页输入标识 tool-11-permission-sandbox，来源锚点 Aider 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 把「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D04-new-052：参数版本：2026-12 当前版本；命令：pipx install aider-chat；aider --model…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」时先把围绕 Aider 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D04-new-052：基线命令 pipx install aider-chat，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 Aider 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-new-052）、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）。通过标准（D04-new-052）：逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）。
6. **失败模式与纠偏。** 最常见失误是把默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交…… 当成小问题跳过，结果在 Aider（终端结对编程 CLI · Aider） 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）。反例记录（D04-new-052）：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交……；次级风险本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定……（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-052）：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定…；固件镜像…；成本口径计费口径：开源免费（Apache-2.0）；模型费用由用户自带 API key…；按任务记录调用量…（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 Aider 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-new-052） 未退化后再切换并保留回滚路径（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）。复查安排（D04-new-052）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）。

### 权限审批与沙箱实战实操示例：Aider（D04-new-052）

```bash
# 记录 D04-new-052｜工具：Aider｜适用版本：2026-12 当前版本
# 1) 只读确认版本与当前生效配置层级
pipx install aider-chat
# 2) 记录权限/沙箱事实：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持 --no-auto-commits。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-052-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-052.log
# 官方来源：https://aider.chat/docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-052）

| 维度 | 「权限审批与沙箱实战手册：Aider × PWM…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Aider（终端结对编程 CLI · Aider） | 适用版本 2026-12 当前版本；记录 D04-new-052 |
| 权限与审批 | 默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（权限审批与沙箱实战手册：Aider ×…） | 迁移清单与回滚提交 |

## 检查维度对照：权限审批与沙箱实战手册：Aider…（D04-new-052）

| 检查维度 | 「权限审批与沙箱实战手册：Aider × PWM…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-052） |
| 事实来源 | 是否标注 Aider 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-052） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-052） |
| 风险样例 | 是否覆盖默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… | 反例、日志或测试用例 | 记录 D04-new-052 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-052 |

## 失败样例（D04-new-052）

1. **误区（D04-new-052）：** 在「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」中把「围绕 Aider 的权限审批与沙箱实战（审批档位、白名单/拒绝规则…」当口号，没有写成可执行验收标准（D04-new-052）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-052）：** 处理「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」时忽略默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… 的触发条件，只按顺利路径测试（D04-new-052）；**纠正：** 为 D04-new-052 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-052）：** 撰写「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」时引用未标版本的二手资料或模型自造参数，替代 Aider 文档（D04-new-052）；**纠正：** 回到 D04-new-052 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-052）：** 推进「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-052）；**纠正：** 对 D04-new-052 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-052）：** 交付「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-052）；**纠正：** 为 D04-new-052 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D04-new-052）

- [ ] 已写明「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」的范围、禁止项与完成定义（D04-new-052）
- [ ] 已核对 Aider 文档的版本/章节并记录核验日期 2026-12-16（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：pipx install aider-chat… 与 Aider（终端结对编程 CLI · Aider） 实际版本一致（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- [ ] 已为默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… 准备失败注入或反例检查（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）

## 深化与延伸（D04-new-052）

- 配套深化页：[r04-deepen-052-tool-11-permission-sandbox-same-task-diff.md](r04-deepen-052-tool-11-permission-sandbox-same-task-diff.md)
- 同模块关联：[r04-078-tool-16-noninteractive-multifile.md](r04-078-tool-16-noninteractive-multifile.md)（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）

## 来源与核验日期（D04-new-052）

以下来源用于「权限审批与沙箱实战手册：Aider × PWM…」口径核对（记录 D04-new-052），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Aider 文档：[https://aider.chat/docs/](https://aider.chat/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- Aider 仓库：[https://github.com/Aider-AI/aider](https://github.com/Aider-AI/aider)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-052）（补充：见「权限审批与沙箱实战手册：Aider × PWM 死区与互补输出」）

---

**上一篇**：[Aider 配置与规则文件实战：ADC 采样校准项目落地](./r04-051-tool-11-config-rule.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Aider 配置实录：非交互批量与多文件补丁实战（Buck 电源树）](./r04-053-tool-11-noninteractive-multifile.md)
