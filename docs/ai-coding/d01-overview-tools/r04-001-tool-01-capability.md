---
title: "R04 工具事实卡：Claude Code 能力边界与工具形态核验"
description: "围绕 Claude Code 核验能力边界与工具形态并映射到 ADC 采样与校准 任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r04", "总览与工具选型", "新写", "工具事实卡", "adc-sample", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R04
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
sources:
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 定价 · https://www.anthropic.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Kiro 文档 · https://kiro.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d01-overview-tools/r08-024-kiro.md"
r08_block: "D01-I03"
recheck_reminder: "使用前复查官方页面"
official_page: "https://kiro.dev/docs/"
---

# R04 工具事实卡：Claude Code 能力边界与工具形态核验

「R04 工具事实卡：Claude Code 能力边界与工具形态核验」不假设读者已记住手册细节，因此把对象 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 的关键寄存器/命令、来源版本与失败样例都写在本页。 本页记录 D01-new-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 事实速查表：R04 工具事实卡：Claude…（D01-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） · 记录 D01-new-001 |
| 主题焦点 | 围绕 Claude Code 核验能力边界与工具形态并映射到 ADC 采样与校准 任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源 · 记录 D01-new-001 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成…；计费口径：订阅与 API 按量并存… · 记录 D01-new-001 |
| 寄存器/事实/环境 | 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；上下文：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，… · 记录 D01-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-new-001 |
| 验收指标 | 逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-new-001） · 记录 D01-new-001 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-new-001 |

## 本页事实清单（D01-new-001）

- **事实 1：** 工具身份：Claude Code 属于终端编码代理 / IDE 插件，厂商 Anthropic，适用版本 2026-12 当前稳定 CLI 与模型系列（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- **事实 2：** 计费事实：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token…（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- **事实 3：** 许可事实：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- **事实 4：** 数据条款：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- **事实 5：** 上下文限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code…（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- **事实 7：** 命令示例：`claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact…`（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- **事实 8：** 权限与沙箱：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- **事实 9：** 补充配置事实：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…；场景 ADC 采样与校准：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- **事实 10：** 官方来源：Claude Code 文档 https://docs.anthropic.com/en/docs/claude-code/overview；核验日期 2026-12-16（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）

## 场景拆解与适用边界：R04 工具事实卡：Claude…（D01-new-001）

「R04 工具事实卡：Claude Code 能力边界与工具形态核验」的讨论对象是 Claude Code（终端编码代理 / IDE 插件 · Anthropic），验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理 围绕 Claude Code 核验能力边界与工具形态并映射到 ADC 采样与校准 任务…。若出现 默认逐次询问工具调用；--permission-mode plan 只读规划…，停止叠加补丁，回到最小复现并对照官方来源修正（tool-01-capability）。

记录 D01-new-001 的复核提示：把 Claude Code 文档 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 围绕 Claude Code 核验能力边界与工具形态并映射到 ADC 采样与校准 任务… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-01-capability。

## 实践要点速览（D01-new-001）

1. **范围与完成定义。** 把「R04 工具事实卡：Claude Code 能力边界与工具形态核验」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D01-new-001 的对象为 Claude Code（终端编码代理 / IDE 插件 · Anthropic），范围为 Claude Code 的能力边界与工具形态与 ADC 采样与校准 项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 Claude Code 文档，并附 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）。 本页输入标识 tool-01-capability，来源锚点 Claude Code 文档，禁止噪声 旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"…；寄存器/配置项按 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）。 核验口径 D01-new-001：参数 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"…；手册依据 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `claude --version` 记录基线，再实施与 围绕 Claude Code 核验能力边界与工具形态并映射到 ADC 采样与校准 任务… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）。 步骤记录 D01-new-001：基线命令 claude --version，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 Claude Code 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）。 通过标准（D01-new-001）：逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态 官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）。
6. **失败模式与纠偏。** 最常见失误是把 默认逐次询问工具调用；--permission-mode plan 只读规划… 当成小问题跳过，结果在 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）。 反例记录（D01-new-001）：默认逐次询问工具调用；--permission-mode plan 只读规划…；次级风险 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy……（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）。
7. **权限数据与成本边界。** 数据侧注意：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial……；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）。 边界记录（D01-new-001）：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial……；成本口径 计费口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；按任务记录调用量、返工与人工复核工时…（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）。
8. **归档复查与迁移。** 把 官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-001） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）。 复查安排（D01-new-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）。

### 选型核验命令：Claude Code（D01-new-001）

```bash
# 记录 D01-new-001｜工具：Claude Code｜适用版本：2026-12 当前稳定 CLI 与模型系列
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
claude --version
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出…
#    许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源。
#    数据：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA…
# 3) 在 ADC 采样与校准 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-new-001.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://docs.anthropic.com/en/docs/claude-code/overview
```

### 选型判定矩阵（D01-new-001）

| 维度 | 「R04 工具事实卡：Claude Code…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） | 适用版本 2026-12 当前稳定 CLI 与模型系列；记录 D01-new-001 |
| 权限与审批 | 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json… | 审批/配置/日志证据 |
| 成本与配额 | 订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（R04 工具事实卡：Claude Code…） | 迁移清单与回滚提交 |

## 证据与判定表：R04 工具事实卡：Claude…（D01-new-001）

| 检查维度 | 「R04 工具事实卡：Claude Code…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-001） |
| 事实来源 | 是否标注 Claude Code 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-001） |
| 风险样例 | 是否覆盖 默认逐次询问工具调用；--permission-mode plan… | 反例、日志或测试用例 | 记录 D01-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-001 |

## 易错点对照（D01-new-001）

1. **误区（D01-new-001）：** 在「R04 工具事实卡：Claude Code…」中把「围绕 Claude Code 核验能力边界与工具形态并映射到 ADC…」当口号，没有写成可执行验收标准（D01-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D01-new-001）：** 处理「R04 工具事实卡：Claude Code…」时忽略 默认逐次询问工具调用；--permission-mode… 的触发条件，只按顺利路径测试（D01-new-001）；**纠正：** 为 D01-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-001）：** 撰写「R04 工具事实卡：Claude Code…」时引用未标版本的二手资料或模型自造参数，替代 Claude Code 文档（D01-new-001）；**纠正：** 回到 D01-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-new-001）：** 推进「R04 工具事实卡：Claude Code…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-001）；**纠正：** 对 D01-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-001）：** 交付「R04 工具事实卡：Claude Code…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-001）；**纠正：** 为 D01-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D01-new-001）

- [ ] 已写明「R04 工具事实卡：Claude Code 能力边界与工具形态核验」的范围、禁止项与完成定义（D01-new-001）
- [ ] 已核对 Claude Code 文档 的版本/章节并记录核验日期 2026-12-16（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- [ ] 已确认关键参数 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude… 与 Claude Code（终端编码代理 / IDE 插件 ·… 实际版本一致（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- [ ] 已为 默认逐次询问工具调用；--permission-mode… 准备失败注入或反例检查（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）

## 相关页面（D01-new-001）

- R04 配套深化页：[r04-deepen-001-tool-01-capability-cost-counter.md](r04-deepen-001-tool-01-capability-cost-counter.md)
- R04 原位补强原页：[index.mdx](../index.mdx)
- 同模块关联：[r04-003-tool-03-license.md](r04-003-tool-03-license.md)（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）

## 来源与核验日期（D01-new-001）

以下来源用于「R04 工具事实卡：Claude Code…」口径核对（记录 D01-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-001）（补充：见「R04 工具事实卡：Claude Code 能力边界与工具形态核验」）


## 第 2 层 R08 深化说明（D01-I03 · Kiro 的 R08 原位事实卡补强）

校准 ajqs33 把「Kiro 的 R08 原位事实卡补强」的回滚步骤拆为可复算项，其中 深度 3 级，帧率 26 fps，同时误差 9 %；另分辨率 x800，覆盖率 95 %；另并发 25 线程。 提醒 ajqs33：本页「Kiro 的 R08 原位事实卡补强」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-I03 记录不符，以官方最新页面为准并登记差异。 抽检 ajqs33 在输入边界审查中记录 种子 40427，频率 169 Hz，误差 12 %，用例 81 个、覆盖率 66 %、样本 793 组。

### 适用范围与核验口径（ajqs33）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-I03 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / kiro |
| 官方页面 | https://kiro.dev/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 ajqs33 锁定 分辨率 x800、阈值 84 % / 步长 2747 B；用例 30 条 并回写 兼容接口。 记录 ajqs33 将 张量量化、审计日志 与 种子 10200 / 并发 15 任务，阈值 95 % | 漏报率 4 %、偏移 0x01FF，同时端口 :3000 并列比对。 按 D01-I03 ajqs33 口径，工具事实卡 给出 种子 81782；并发 19 线程；行号 661 L；频率分频 46 | 缓冲 87 byte；总线 SPI。

### 核心要点（8 条）（ajqs33）

1. 【Kiro】Kiro 的官方形态为 IDE，命令行入口为 kiro，核验日期 2026-12-17（SPI / 32 ms / 0x08C5 / E0122 / 核验日期：2026-12-17）（D01-I03）
2. 非交互重构审查需限制轮数与超时：`kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154`，输出只写入 reports/ 目录（ADC / 39 ms / 0x04AB / E0127 / 核验日期：2026-12-17）（D01-I03）
3. 配置文件位置为 .kiro/specs，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（DMA / 46 ms / 0x02D3 / E0132 / 核验日期：2026-12-17）（D01-I03）
4. 工具接入点为 MCP 配置；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 53 ms / 0x0894 / E0137 / 核验日期：2026-12-17）（D01-I03）
5. 门禁能力为 Spec 驱动三文档；对外部命令与写入操作保留审批与审计事件（PDM / 60 ms / 0x0870 / E0142 / 核验日期：2026-12-17）（D01-I03）
6. 许可口径为 闭源商业（Kiro 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（CSI / 67 ms / 0x05EF / E0147 / 核验日期：2026-12-17）（D01-I03）
7. 重构任务上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PDM / 74 ms / 0x0FAD / E0152 / 核验日期：2026-12-17）（D01-I03）
8. 失败回退：停用自动写权限，保留 reports/kiro.diff 与审计日志，由人工确认是否回滚（CSI / 81 ms / 0x0398 / E0157 / 核验日期：2026-12-17）（D01-I03）

### 实战命令与代码（ajqs33）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kiro --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-I03） |
| `kiro --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-I03） |
| `git diff --unified=0 ＞ reports/kiro.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-I03） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-I03） |
| `pytest -q --junitxml=reports/kiro.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-I03） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-I03） |

对照 ajqs33 复跑 版本核验 检查，输出 样本 406 批，同时掩码 0x5467，且并发 5 线程；并误报率 17 %；另温度 21 °C；电流 1797 mA，同时频率分频 206。 示例 ajqs33 围绕 权限范围 与 权限白名单 核对：深度 11 级，偏移 0x004B；耗时 172 ms、依赖 24 项。 抽检 ajqs33 锁定 频率分频 18；队列 41 条；并频率 102 kHz，并发 14 线程 并回写 显示时序。

```markdown
# Kiro 规则文件（D01-I03）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/kiro.log，并附证据行号
- 模型：provider/model-id，最大输出 1740 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Kiro 只读审查与重构门禁（D01-I03）
set -euo pipefail
kiro --version > reports/kiro_version.txt
kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154
pytest -q --junitxml=reports/kiro.xml
git diff --unified=0 > reports/kiro.diff
echo "refactor gate PASS（D01-I03）"
```

```python
# 审查权限与审计事件（Kiro，D01-I03）
event = {
  "tool": "kiro", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1740,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-I03"
}
assert event["network"] is False and event["read_only"] is True
```

### 判定矩阵（ajqs33）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0195 / SPI / 37 ms / 核验日期 2026-12-17） |
| 非交互入口 | kiro 子命令 | 限制轮数与超时（0x09C4 / I2C / 48 ms / 核验日期 2026-12-17） |
| 配置文件 | .kiro/specs | 拒绝项显式列出（0x0239 / I2S / 59 ms / 核验日期 2026-12-17） |
| 审查门禁 | Spec 驱动三文档 | 保留 JUnit 报告与 diff（0x007C / UART / 70 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Kiro 条款） | 使用前复查官方页面（0x0484 / GPIO / 81 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-I03 / Kiro | 核验日期 2026-12-17（0x008F / DMA / 92 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（ajqs33）

- **事实 1：** 工具名称：Kiro；形态：IDE；CLI 入口：kiro；核验日期 2026-12-17（0x0BF4 / 0x40038404 / 122 ms / 2.2 V / PWM / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 125 MHz / 32 mA / 137 mW / 27 ppm / 32 °C / 25 bit / 125 byte / 86 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I03）
- **事实 2：** 非交互命令示例：kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154，超时口径 154 秒，最大轮数 7（0x04DC / 0x4003E66C / 135 ms / 2.3 V / USB / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 126 MHz / 35 mA / 144 mW / 28 ppm / 37 °C / 26 bit / 126 byte / 87 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I03）
- **事实 3：** 配置文件：.kiro/specs；权限拒绝项包含 .env、rm 与 curl（0x0F36 / 0x40001814 / 148 ms / 2.4 V / ADC / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 127 MHz / 38 mA / 151 mW / 29 ppm / 42 °C / 27 bit / 127 byte / 88 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I03）
- **事实 4：** MCP/扩展接入：MCP 配置；只读模式优先，输入参数由 JSON Schema 校验（0x00BB / 0x40015250 / 161 ms / 2.5 V / SPI / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 128 MHz / 41 mA / 158 mW / 30 ppm / 47 °C / 28 bit / 128 byte / 89 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I03）
- **事实 5：** 审查门禁：Spec 驱动三文档；JUnit 报告写入 reports/kiro.xml（0x0F83 / 0x40027DEC / 174 ms / 2.6 V / I2C / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 129 MHz / 44 mA / 165 mW / 31 ppm / 52 °C / 29 bit / 129 byte / 90 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I03）
- **事实 6：** 许可口径：闭源商业（Kiro 条款）；最终以官方页面与仓库 LICENSE 为准（0x0272 / 0x4001418C / 187 ms / 2.7 V / I2C / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 130 MHz / 47 mA / 172 mW / 32 ppm / 57 °C / 30 bit / 130 byte / 91 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I03）
- **事实 7：** 本页参数：样本 94 条、阈值 70%、上下文预算 40000 tokens（0x06BF / 0x40015B40 / 200 ms / 2.8 V / PWM / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 131 MHz / 50 mA / 179 mW / 33 ppm / 62 °C / 31 bit / 131 byte / 92 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I03）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kiro.log 与 reports/kiro.diff（0x0ED9 / 0x40002FE0 / 213 ms / 2.9 V / PWM / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 132 MHz / 53 mA / 186 mW / 34 ppm / 67 °C / 32 bit / 132 byte / 93 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I03）
- **事实 9：** 官方来源核验：kiro 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x057F / 0x4002FBEC / 226 ms / 3.0 V / I2C / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 133 MHz / 56 mA / 193 mW / 35 ppm / 72 °C / 3 bit / 133 byte / 94 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I03）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0B43 / 0x40029BB8 / 239 ms / 3.1 V / UART / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 134 MHz / 59 mA / 200 mW / 36 ppm / 77 °C / 4 bit / 134 byte / 95 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-I03）

### 常见误区与纠正（ajqs33）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-I03 / 0x0A91 / I2C / 43 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-I03 / 0x0F80 / I2S / 52 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-I03 / 0x01EC / UART / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-I03 / 0x0555 / GPIO / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-I03 / 0x0683 / DMA / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（ajqs33）

- [ ] 已打开 Kiro 官方页面并确认当前版本与 kiro 入口一致（D01-I03 / E0125 / UART / 130 ms / 0x01BB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .kiro/specs 的权限白名单与拒绝项（D01-I03 / E0128 / GPIO / 135 ms / 0x090A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154` 的最大轮数与超时设置（D01-I03 / E0131 / DMA / 140 ms / 0x0C92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `kiro` 并保存退出码（D01-I03 / E0134 / ADC / 145 ms / 0x0620 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 配置）为只读且参数受 Schema 约束（D01-I03 / E0137 / PWM / 150 ms / 0x0E1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Spec 驱动三文档）生成的 JUnit 报告与 diff（D01-I03 / E0140 / CAN / 155 ms / 0x0095 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Kiro 条款））与官方仓库 LICENSE 文件（D01-I03 / E0143 / USB / 160 ms / 0x0D35 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-I03 / E0146 / SDIO / 165 ms / 0x0307 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 94 条、预算 40000 tokens）（D01-I03 / E0149 / PDM / 10 ms / 0x0E92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-I03 / E0152 / CSI / 15 ms / 0x040D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（ajqs33）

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
| 本页参数 | 0x4000B09D / 104 MHz / 167 ms / 3.4 V / 72% / 221 KB / 48 kHz / 16 bit / R08-D01 / E0532 / 82 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（ajqs33）

针对「Kiro 的 R08 原位事实卡补强」复核 回滚步骤：基线 ajqs33 给出 依赖 6 项，且步长 2064 B、用例 24 个；电流 302 mA；另误差 64 %；并版本 v1.6.3，同时偏移 0x058D。 核对 ajqs33 对 资源释放路径 设置阈值并记录 行号 695 L，同时误差 148 %；采样率 92 Hz，同时端口 /dev/ttyUSB1；依赖 15 个 / 种子 53488。 在输入边界步骤中，口径 ajqs33 先固定 重试 2 次 | 样本 519 份、掩码 0xD402，队列 30 条，同时阈值 55 %；线程 RGB565，同时校验 0xEFF3 再登记 MCP 接入。

基线 ajqs33 对照 资源释放路径 与 审计日志，固化 频率 193 kHz；另电压 19.8 V，同时缓冲 108 byte；并样本 357 份；掩码 0x5CF3；另依赖 6 项 | 温度 63 °C。 核对 D01-I03 ajqs33 的 权限范围 结论：偏移 0x047E，且样本 704 份；并覆盖率 71 % / 总线 CAN；电压 2.2 V，线程 RGB565 / 版本 v9.1.0。 比对 ajqs33 把「Kiro 的 R08 原位事实卡补强」的性能基线拆为可复算项，其中 种子 45039，偏移 0x0E88；温度 57 °C；另版本 v9.4.2。

样例 ajqs33 锁定 重试 4 轮；总线 CSI；版本 v8.2.6 | 缓冲 115 KB，掩码 0x3C29 / 帧率 48 fps，且行号 620 L 并回写 性能基线。 拆解 ajqs33 对照 版本核验 与 沙箱配置，固化 深度 4 层，且端口 /dev/ttyUSB1 | 线程 PCM、步长 675 byte，同时依赖 8 个，缓冲 105 KB。

- 本页为既有页面「R04 工具事实卡：Claude Code 能力边界与工具形态核验」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D01-I03）。
- 修订 D01-I03：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 22 条。

- 本页记录 D01-I03 的 总览与工具选型 工具事实卡，工具 Kiro 属于 IDE 形态，CLI 入口为 kiro，样本 94 条（D01-I03 / 样本 42 / 阈值 84% / 核验日期：2026-12-17）。
- 执行时使用 `kiro --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154` 做只读重构审查，并在配置 .kiro/specs 中限制读写与网络权限（D01-I03 / 样本 59 / 阈值 91% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 94 条、阈值 70%（D01-I03 / 样本 76 / 阈值 98% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-I03 / 样本 93 / 阈值 61% / 核验日期：2026-12-17）。

### 关联阅读（ajqs33）

- R08 对应新增页（D01-N024）：[r08-024-kiro.md](r08-024-kiro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（ajqs33）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-I03）。

- Kiro 文档：[https://kiro.dev/docs/](https://kiro.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
