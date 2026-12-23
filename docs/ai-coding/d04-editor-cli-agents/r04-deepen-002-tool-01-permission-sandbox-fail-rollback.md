---
title: "深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截"
description: "失败回退与越权拦截：对象 Claude Code 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-002-tool-01-permission-sandbox.md"
fact_card: true
sources:
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 定价 · https://www.anthropic.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截

「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」面向需要交付结果的读者：读完应能说清对象 Claude Code（终端编码代理 / IDE 插件 · Anthropic）、关键参数版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude… 与如何证明结果正确。本页记录 D04-deepen-002：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 场景事实卡：深化：权限审批与沙箱实战手册…（D04-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） · 记录 D04-deepen-002 |
| 主题焦点 | 失败回退与越权拦截：对象 Claude Code 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-002 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成…；计费口径：订阅与 API 按量并存… · 记录 D04-deepen-002 |
| 寄存器/事实/环境 | 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；上下文：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，… · 记录 D04-deepen-002 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-002 |
| 验收指标 | 逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-002） · 记录 D04-deepen-002 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-002 |

## 10 条具体事实（D04-deepen-002）

- **事实 1：** 工具身份：Claude Code 属于终端编码代理 / IDE 插件，厂商 Anthropic，适用版本 2026-12 当前稳定 CLI 与模型系列（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- **事实 2：** 计费事实：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token…（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- **事实 3：** 许可事实：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- **事实 4：** 数据条款：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- **事实 5：** 上下文限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code…（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- **事实 7：** 命令示例：`claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact…`（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- **事实 8：** 权限与沙箱：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- **事实 9：** 补充配置事实：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…；场景 PWM 死区与互补输出：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置…（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- **事实 10：** 官方来源：Claude Code 文档 https://docs.anthropic.com/en/docs/claude-code/overview；核验日期 2026-12-16（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）

## 场景拆解与适用边界：深化：权限审批与沙箱实战手册…（D04-deepen-002）

这是一页可以照着执行的「深化：权限审批与沙箱实战手册：Claude Code × PWM…」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

团队复用时，把 tool-01-permission-sandbox-fail-rollback 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对默认逐次询问工具调用；--permission-mode plan 只读规划…、订阅与 API 的留存/训练规则依 Anthropic Privacy Policy…… 与成本口径计费口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；按任务记录调用量、返工与人工复核工时…，避免同类问题在 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 上重复出现。

对 tool-01-permission-sandbox-fail-rollback 的后续维护：关注 Claude Code 文档的版本更新与条款变化，定期检查默认逐次询问工具调用；--permission-mode plan 只读规划… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-deepen-002）。

## 落地步骤要点（D04-deepen-002）

1. **范围与完成定义。** 面向「深化：权限审批与沙箱实战手册：Claude Code × PWM…」，先签任务卡再动手：完成条件为逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…，禁止修改与 Claude Code 的权限审批与沙箱实战与 PWM 死区与互补输出项目落地无关的文件、配置与依赖。记录 D04-deepen-002 的对象为 Claude Code（终端编码代理 / IDE 插件 · Anthropic），范围为 Claude Code 的权限审批与沙箱实战与 PWM 死区与互补输出项目落地。
2. **输入证据与上下文。** 为「深化：权限审批与沙箱实战手册：Claude Code × PWM…」准备证据索引时，先列 Claude Code 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-01-permission-sandbox-fail-rollback，来源锚点 Claude Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"…；寄存器/配置项按许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）。核验口径 D04-deepen-002：参数版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"…；手册依据 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`claude --version` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）。步骤记录 D04-deepen-002：基线命令 claude --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-002），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）。通过标准（D04-deepen-002）：逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）。
6. **失败模式与纠偏。** 重点检查默认逐次询问工具调用；--permission-mode plan 只读规划… 与订阅与 API 的留存/训练规则依 Anthropic Privacy Policy……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）。反例记录（D04-deepen-002）：默认逐次询问工具调用；--permission-mode plan 只读规划…；次级风险订阅与 API 的留存/训练规则依 Anthropic Privacy Policy……（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）。
7. **权限数据与成本边界。** 成本口径按计费口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；按任务记录调用量、返工与人工复核工时… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）。边界记录（D04-deepen-002）：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial……；成本口径计费口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-002） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）。复查安排（D04-deepen-002）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）。

### 权限审批与沙箱实战实操示例：Claude Code（D04-deepen-002）

```bash
# 记录 D04-deepen-002｜工具：Claude Code｜适用版本：2026-12 当前稳定 CLI 与模型系列
# 1) 只读确认版本与当前生效配置层级
claude --version
# 2) 记录权限/沙箱事实：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用；系统级沙箱需容器或 OS 权限配合。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-002-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-002.log
# 官方来源：https://docs.anthropic.com/en/docs/claude-code/overview（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-002）

| 维度 | 「深化：权限审批与沙箱实战手册：Claude…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） | 适用版本 2026-12 当前稳定 CLI 与模型系列；记录 D04-deepen-002 |
| 权限与审批 | 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json… | 审批/配置/日志证据 |
| 成本与配额 | 订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：权限审批与沙箱实战手册：Claude…） | 迁移清单与回滚提交 |

## 验收判定表：深化：权限审批与沙箱实战手册…（D04-deepen-002）

| 检查维度 | 「深化：权限审批与沙箱实战手册：Claude Code ×…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-002） |
| 事实来源 | 是否标注 Claude Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-002） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-002） |
| 风险样例 | 是否覆盖默认逐次询问工具调用；--permission-mode plan… | 反例、日志或测试用例 | 记录 D04-deepen-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-002 |

## 反模式提醒（D04-deepen-002）

1. **误区（D04-deepen-002）：** 在「深化：权限审批与沙箱实战手册：Claude Code × PWM…」中把「失败回退与越权拦截：对象 Claude Code 的权限审批与沙箱实战…」当口号，没有写成可执行验收标准（D04-deepen-002）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D04-deepen-002）：** 处理「深化：权限审批与沙箱实战手册：Claude Code × PWM…」时忽略默认逐次询问工具调用；--permission-mode… 的触发条件，只按顺利路径测试（D04-deepen-002）；**纠正：** 为 D04-deepen-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-002）：** 撰写「深化：权限审批与沙箱实战手册：Claude Code × PWM…」时引用未标版本的二手资料或模型自造参数，替代 Claude Code 文档（D04-deepen-002）；**纠正：** 回到 D04-deepen-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-002）：** 推进「深化：权限审批与沙箱实战手册：Claude Code × PWM…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-002）；**纠正：** 对 D04-deepen-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-002）：** 交付「深化：权限审批与沙箱实战手册：Claude Code × PWM…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-002）；**纠正：** 为 D04-deepen-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D04-deepen-002）

- [ ] 已写明「深化：权限审批与沙箱实战手册：Claude Code × PWM…」的范围、禁止项与完成定义（D04-deepen-002）
- [ ] 已核对 Claude Code 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- [ ] 已确认关键参数版本：2026-12 当前稳定 CLI 与模型系列；命令：claude… 与 Claude Code（终端编码代理 / IDE 插件 ·… 实际版本一致（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- [ ] 已为默认逐次询问工具调用；--permission-mode… 准备失败注入或反例检查（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）

## 延伸页面（D04-deepen-002）

- 基础页：[r04-002-tool-01-permission-sandbox.md](r04-002-tool-01-permission-sandbox.md)
- 同模块关联：[r04-deepen-027-tool-06-permission-sandbox-cost-time.md](r04-deepen-027-tool-06-permission-sandbox-cost-time.md)
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）

## 来源与核验日期（D04-deepen-002）

以下来源用于「深化：权限审批与沙箱实战手册：Claude Code ×…」口径核对（记录 D04-deepen-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-002）（补充：见「深化：权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出——失败回退与越权拦截」）

---

**上一篇**：[Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘](./r04-deepen-001-tool-01-config-rule-perm-audit.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Claude Code 配置实录：非交互批量与多文件补丁实战（Buck 电源树）——成本耗](./r04-deepen-003-tool-01-noninteractive-multifile-cost-time.md)
