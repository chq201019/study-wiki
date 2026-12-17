---
title: "深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘"
description: "费用与额度反例复盘：围绕 Claude Code 在 ADC 采样与校准 任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r04", "总览与工具选型", "深化", "工具事实卡", "adc-sample"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d01-overview-tools/r04-001-tool-01-capability.md"
fact_card: true
sources:
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 定价 · https://www.anthropic.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘

「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」的讨论对象是 Claude Code（终端编码代理 / IDE 插件 · Anthropic），验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。 本页记录 D01-deepen-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：R04 工具事实卡…（D01-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） · 记录 D01-deepen-001 |
| 主题焦点 | 费用与额度反例复盘：围绕 Claude Code 在 ADC 采样与校准 任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录 · 记录 D01-deepen-001 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成…；计费口径：订阅与 API 按量并存… · 记录 D01-deepen-001 |
| 寄存器/事实/环境 | 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；上下文：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，… · 记录 D01-deepen-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-deepen-001 |
| 验收指标 | 逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-deepen-001） · 记录 D01-deepen-001 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-deepen-001 |

## 具体事实（10 项）（D01-deepen-001）

- **事实 1：** 工具身份：Claude Code 属于终端编码代理 / IDE 插件，厂商 Anthropic，适用版本 2026-12 当前稳定 CLI 与模型系列（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- **事实 2：** 计费事实：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token…（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- **事实 3：** 许可事实：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- **事实 4：** 数据条款：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- **事实 5：** 上下文限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code…（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- **事实 7：** 命令示例：`claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact…`（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- **事实 8：** 权限与沙箱：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- **事实 9：** 补充配置事实：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…；场景 ADC 采样与校准：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- **事实 10：** 官方来源：Claude Code 文档 https://docs.anthropic.com/en/docs/claude-code/overview；核验日期 2026-12-16（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）

## 场景拆解与适用边界：深化：R04 工具事实卡…（D01-deepen-001）

把「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复…」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理 费用与额度反例复盘：围绕 Claude Code 在 ADC 采样与校准…。若出现 默认逐次询问工具调用；--permission-mode plan 只读规划…，停止叠加补丁，回到最小复现并对照官方来源修正（tool-01-capability-cost-counter）。

记录 D01-deepen-001 的复核提示：把 Claude Code 文档 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 费用与额度反例复盘：围绕 Claude Code 在 ADC 采样与校准… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-01-capability-cost-counter。

## 关键要点（8 条）（D01-deepen-001）

1. **范围与完成定义。** 面向「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复…」，先签任务卡再动手：完成条件为 逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…，禁止修改与 Claude Code 的费用与额度反例复盘与 ADC 采样与校准 项目落地 无关的文件、配置与依赖。 记录 D01-deepen-001 的对象为 Claude Code（终端编码代理 / IDE 插件 · Anthropic），范围为 Claude Code 的费用与额度反例复盘与 ADC 采样与校准 项目落地。
2. **输入证据与上下文。** 整理「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复…」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用…，按需层只给与 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图 全部排除。 本页输入标识 tool-01-capability-cost-counter，来源锚点 Claude Code 文档，禁止噪声 旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复…」涉及的核心事实包括 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"… 与 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D01-deepen-001：参数 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"…；手册依据 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`claude --version` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点。 步骤记录 D01-deepen-001：基线命令 claude --version，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖 逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…：保留 官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-001），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）。 通过标准（D01-deepen-001）：逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态 官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）。
6. **失败模式与纠偏。** 最常见失误是把 默认逐次询问工具调用；--permission-mode plan 只读规划… 当成小问题跳过，结果在 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）。 反例记录（D01-deepen-001）：默认逐次询问工具调用；--permission-mode plan 只读规划…；次级风险 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy……（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）。
7. **权限数据与成本边界。** 成本口径按 计费口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；按任务记录调用量、返工与人工复核工时… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）。 边界记录（D01-deepen-001）：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial……；成本口径 计费口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）。 复查安排（D01-deepen-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）。

### 选型核验命令：Claude Code（D01-deepen-001）

```bash
# 记录 D01-deepen-001｜工具：Claude Code｜适用版本：2026-12 当前稳定 CLI 与模型系列
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
claude --version
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出…
#    许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源。
#    数据：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA…
# 3) 在 ADC 采样与校准 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-deepen-001.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://docs.anthropic.com/en/docs/claude-code/overview
```

### 选型判定矩阵（D01-deepen-001）

| 维度 | 「深化：R04 工具事实卡：Claude Code…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） | 适用版本 2026-12 当前稳定 CLI 与模型系列；记录 D01-deepen-001 |
| 权限与审批 | 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json… | 审批/配置/日志证据 |
| 成本与配额 | 订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：R04 工具事实卡：Claude…） | 迁移清单与回滚提交 |

## 核对矩阵：深化：R04 工具事实卡…（D01-deepen-001）

| 检查维度 | 「深化：R04 工具事实卡：Claude Code…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-deepen-001） |
| 事实来源 | 是否标注 Claude Code 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-deepen-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-deepen-001） |
| 风险样例 | 是否覆盖 默认逐次询问工具调用；--permission-mode plan… | 反例、日志或测试用例 | 记录 D01-deepen-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-deepen-001 |

## 反例与修正（D01-deepen-001）

1. **误区（D01-deepen-001）：** 在「深化：R04 工具事实卡：Claude Code…」中把「费用与额度反例复盘：围绕 Claude Code 在 ADC 采样与校准…」当口号，没有写成可执行验收标准（D01-deepen-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D01-deepen-001）：** 处理「深化：R04 工具事实卡：Claude Code…」时忽略 默认逐次询问工具调用；--permission-mode… 的触发条件，只按顺利路径测试（D01-deepen-001）；**纠正：** 为 D01-deepen-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-deepen-001）：** 撰写「深化：R04 工具事实卡：Claude Code…」时引用未标版本的二手资料或模型自造参数，替代 Claude Code 文档（D01-deepen-001）；**纠正：** 回到 D01-deepen-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-deepen-001）：** 推进「深化：R04 工具事实卡：Claude Code…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-deepen-001）；**纠正：** 对 D01-deepen-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-deepen-001）：** 交付「深化：R04 工具事实卡：Claude Code…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-deepen-001）；**纠正：** 为 D01-deepen-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D01-deepen-001）

- [ ] 已写明「深化：R04 工具事实卡：Claude Code…」的范围、禁止项与完成定义（D01-deepen-001）
- [ ] 已核对 Claude Code 文档 的版本/章节并记录核验日期 2026-12-16（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- [ ] 已确认关键参数 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude… 与 Claude Code（终端编码代理 / IDE 插件 ·… 实际版本一致（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- [ ] 已为 默认逐次询问工具调用；--permission-mode… 准备失败注入或反例检查（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）

## 延伸阅读（D01-deepen-001）

- R04 基础页：[r04-001-tool-01-capability.md](r04-001-tool-01-capability.md)
- 同模块关联：[r04-deepen-004-tool-04-data-terms-terms-change.md](r04-deepen-004-tool-04-data-terms-terms-change.md)（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）

## 来源与核验日期（D01-deepen-001）

以下来源用于「深化：R04 工具事实卡：Claude Code…」口径核对（记录 D01-deepen-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-001）（补充：见「深化：R04 工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘」）
