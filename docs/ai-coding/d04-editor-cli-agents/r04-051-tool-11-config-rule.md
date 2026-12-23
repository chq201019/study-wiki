---
title: "Aider 配置与规则文件实战：ADC 采样校准项目落地"
description: "围绕 Aider 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 ADC 采样与校准任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "adc-sample"]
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

# Aider 配置与规则文件实战：ADC 采样校准项目落地

本页处理「Aider 配置与规则文件实战：ADC 采样校准项目落地」中的具体环节——「围绕 Aider 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D04-new-051：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 本页事实锚点：Aider 配置与规则文件实战…（D04-new-051）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Aider（终端结对编程 CLI · Aider） · 记录 D04-new-051 |
| 主题焦点 | 围绕 Aider 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 ADC 采样与校准任务 · 记录 D04-new-051 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add file.py；…；计费口径：开源免费（Apache-2.0… · 记录 D04-new-051 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（Aider-AI/aider 仓库为准）。；权限：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认…；上下文：以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add 指定文件；token 预算可用… · 记录 D04-new-051 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-051 |
| 验收指标 | 逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-051） · 记录 D04-new-051 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-051 |

## 可核验事实清单（D04-new-051）

- **事实 1：** 工具身份：Aider 属于终端结对编程 CLI，厂商 Aider，适用版本 2026-12 当前版本（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI/Anthropic/Gemini/本地模型，按 provider…（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 3：** 许可事实：Apache-2.0 开源（Aider-AI/aider 仓库为准）（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 4：** 数据条款：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 5：** 上下文限制：以 git 仓库为上下文，使用仓库地图（tree-sitter）与 /add 指定文件；token 预算可用 --map-tokens 与自动摘要控制（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Python 环境）；任意终端；与 git 深度集成，每次修改自动形成提交（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 7：** 命令示例：`pipx install aider-chat；aider --model anthropic/claude-sonnet-4；/add file.py；/ask 只问答不改文件…`（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 8：** 权限与沙箱：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认（需谨慎），支持 --no-auto-commits（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 9：** 补充配置事实：--read-only 只读文件、--watch-files 监听、/lint 与 --auto-test 在提交前跑测试；配置存于 .aider.conf.yml 与…；场景 ADC 采样与校准：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 10：** 官方来源：Aider 文档 https://aider.chat/docs/；核验日期 2026-12-16（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）

## 场景拆解与适用边界：Aider 配置与规则文件实战…（D04-new-051）

本页从工程落地角度拆解「Aider 配置与规则文件实战：ADC 采样校准项目落地」，把「围绕 Aider 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）…」转成可执行的输入、动作、产物与证据，覆盖 Aider（终端结对编程 CLI · Aider）。

实施时先记录基线：运行 git diff --check && idf.py set-target esp32s3… 保存退出码、输出摘要与时间；再按单变量原则处理围绕 Aider 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）…。若出现默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交……，停止叠加补丁，回到最小复现并对照官方来源修正（tool-11-config-rule）。

场景补充（tool-11-config-rule）：对象为 Aider（终端结对编程 CLI · Aider），当前核验版本与日期是 2026-12 当前版本；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：开源免费（Apache-2.0）；模型费用由用户自带 API key…；按任务记录调用量… 记录（D04-new-051）。

## 核心操作要点（D04-new-051）

1. **范围与完成定义。** 面向「Aider 配置与规则文件实战：ADC 采样校准项目落地」，先签任务卡再动手：完成条件为逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…，禁止修改与 Aider 的配置与规则文件实战与 ADC 采样与校准项目落地无关的文件、配置与依赖。记录 D04-new-051 的对象为 Aider（终端结对编程 CLI · Aider），范围为 Aider 的配置与规则文件实战与 ADC 采样与校准项目落地。
2. **输入证据与上下文。** 整理「Aider 配置与规则文件实战：ADC 采样校准项目落地」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：Apache-2.0 开源（Aider-AI/aider 仓库为准）。；权限：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff…，按需层只给与版本：2026-12 当前版本；命令：pipx install aider-chat；aider --model… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）。本页输入标识 tool-11-config-rule，来源锚点 Aider 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 「Aider 配置与规则文件实战：ADC 采样校准项目落地」涉及的核心事实包括版本：2026-12 当前版本；命令：pipx install aider-chat；aider --model… 与许可：Apache-2.0 开源（Aider-AI/aider 仓库为准）。；权限：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）。核验口径 D04-new-051：参数版本：2026-12 当前版本；命令：pipx install aider-chat；aider --model…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `pipx install aider-chat` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）。步骤记录 D04-new-051：基线命令 pipx install aider-chat，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-051），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）。通过标准（D04-new-051）：逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）。
6. **失败模式与纠偏。** 最常见失误是把默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交…… 当成小问题跳过，结果在 Aider（终端结对编程 CLI · Aider） 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）。反例记录（D04-new-051）：默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交……；次级风险本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定……（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）。
7. **权限数据与成本边界。** 数据侧注意：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定…；固件镜像…；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）。边界记录（D04-new-051）：本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定…；固件镜像…；成本口径计费口径：开源免费（Apache-2.0）；模型费用由用户自带 API key…；按任务记录调用量…（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）。复查安排（D04-new-051）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）。

### 配置与规则文件实战实操示例：Aider（D04-new-051）

```bash
# 记录 D04-new-051｜工具：Aider｜适用版本：2026-12 当前版本
# 1) 只读确认版本与配置生效层级
pipx install aider-chat
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## ADC 采样与校准 任务规则（D04-new-051）
- 先读规格与官方手册：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040…
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：--read-only 只读文件、--watch-files 监听、/lint 与 --auto-test 在提交前跑测试；配置存于 .aider.conf.yml 与…
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-051.log
# 官方来源：https://aider.chat/docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-051）

| 维度 | 「Aider 配置与规则文件实战：ADC…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Aider（终端结对编程 CLI · Aider） | 适用版本 2026-12 当前版本；记录 D04-new-051 |
| 权限与审批 | 默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成 diff 并自动提交；--yes-always 可免确认… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（Apache-2.0）；模型费用由用户自带 API key 承担；可接 DeepSeek/OpenAI… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 本地 CLI 只将相关文件与消息发往所选模型端点；数据留存/训练由 provider 决定，支持本地模型完全离线。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（Aider 配置与规则文件实战：ADC…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：Aider 配置与规则文件实战…（D04-new-051）

| 检查维度 | 「Aider 配置与规则文件实战：ADC 采样校准项目落地」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-051） |
| 事实来源 | 是否标注 Aider 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-051） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-051） |
| 风险样例 | 是否覆盖默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… | 反例、日志或测试用例 | 记录 D04-new-051 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-051 |

## 反模式提醒（D04-new-051）

1. **误区（D04-new-051）：** 在「Aider 配置与规则文件实战：ADC 采样校准项目落地」中把「围绕 Aider 的配置与规则文件实战（安装、项目规则文件…」当口号，没有写成可执行验收标准（D04-new-051）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Aider 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-051）：** 处理「Aider 配置与规则文件实战：ADC 采样校准项目落地」时忽略默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… 的触发条件，只按顺利路径测试（D04-new-051）；**纠正：** 为 D04-new-051 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-051）：** 撰写「Aider 配置与规则文件实战：ADC 采样校准项目落地」时引用未标版本的二手资料或模型自造参数，替代 Aider 文档（D04-new-051）；**纠正：** 回到 D04-new-051 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-051）：** 推进「Aider 配置与规则文件实战：ADC 采样校准项目落地」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-051）；**纠正：** 对 D04-new-051 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-051）：** 交付「Aider 配置与规则文件实战：ADC 采样校准项目落地」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-051）；**纠正：** 为 D04-new-051 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D04-new-051）

- [ ] 已写明「Aider 配置与规则文件实战：ADC 采样校准项目落地」的范围、禁止项与完成定义（D04-new-051）
- [ ] 已核对 Aider 文档的版本/章节并记录核验日期 2026-12-16（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：pipx install aider-chat… 与 Aider（终端结对编程 CLI · Aider） 实际版本一致（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已为默认只修改已完成 git 跟踪且被 /add 的文件；写入前生成… 准备失败注入或反例检查（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）

## 关联页面（D04-new-051）

- 配套深化页：[r04-deepen-051-tool-11-config-rule-cost-time.md](r04-deepen-051-tool-11-config-rule-cost-time.md)
- 同模块关联：[r04-075-tool-15-team-cost.md](r04-075-tool-15-team-cost.md)（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）

## 来源与核验日期（D04-new-051）

以下来源用于「Aider 配置与规则文件实战：ADC 采样校准项目落地」口径核对（记录 D04-new-051），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Aider 文档：[https://aider.chat/docs/](https://aider.chat/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- Aider 仓库：[https://github.com/Aider-AI/aider](https://github.com/Aider-AI/aider)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-051）（补充：见「Aider 配置与规则文件实战：ADC 采样校准项目落地」）

---

**上一篇**：[Kilo Code 团队策略成本与退出实战拆分与验收：Buck 电源树案例](./r04-050-tool-10-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：Aider × PWM 死区与互补输出](./r04-052-tool-11-permission-sandbox.md)
