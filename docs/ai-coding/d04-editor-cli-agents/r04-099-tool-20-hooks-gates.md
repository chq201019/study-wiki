---
title: "在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战"
description: "围绕 JetBrains AI Assistant 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 PWM 死区与互补输出任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "JetBrains AI 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "JetBrains AI 定价 · https://www.jetbrains.com/ai-ides/buy/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战

本页处理「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」中的具体环节——「围绕 JetBrains AI Assistant 的hooks 自定义命令与门禁实战（工具调用前后检查…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D04-new-099：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：在PWM 死区与互补输出任务中核验…（D04-new-099）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | JetBrains AI Assistant（IDE 内置 AI 助手 · JetBrains） · 记录 D04-new-099 |
| 主题焦点 | 围绕 JetBrains AI Assistant 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 PWM… · 记录 D04-new-099 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键 Alt+0；右键 Code With AI；设置中配置…；计费口径：随 IDE 订阅提供 AI Free 档与… · 记录 D04-new-099 |
| 寄存器/事实/环境 | 许可：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发。；权限：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能…；上下文：上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化。· 记录 D04-new-099 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-099 |
| 验收指标 | 逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-099） · 记录 D04-new-099 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-099 |

## 数据与来源事实（D04-new-099）

- **事实 1：** 工具身份：JetBrains AI Assistant 属于IDE 内置 AI 助手，厂商 JetBrains，适用版本 2026-12 当前版本（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- **事实 2：** 计费事实：随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额/credits 计，超出按官网说明（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- **事实 3：** 许可事实：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- **事实 4：** 数据条款：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款，企业可禁用云端功能（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- **事实 5：** 上下文限制：上下文含项目索引、打开文件、IDE 诊断与版本控制；Chat 支持 @file 引用，窗口随所选模型变化（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- **事实 6：** 平台与模型：IntelliJ IDEA、PyCharm、CLion、GoLand、WebStorm、Rider 等全系 IDE；支持本地模型与 OpenAI 兼容端点（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- **事实 7：** 命令示例：`Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键 Alt+0；右键 Code With AI；设置中配置 Providers & Models…`（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- **事实 8：** 权限与沙箱：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能、限制第三方模型与代理设置（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- **事实 9：** 补充配置事实：支持 AI Chat、Code Completion、Explain/Refactor、Commit message 生成与 Junie 代理；可挂接 MCP 服务器；场景 PWM 死区与互补输出：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置…（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- **事实 10：** 官方来源：JetBrains AI 文档 https://www.jetbrains.com/help/ai-assistant/；核验日期 2026-12-16（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）

## 场景拆解与适用边界：在PWM 死区与互补输出任务中核验…（D04-new-099）

把「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant…」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

从风险控制看，本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户… 必须前置检查；同时要防止默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与……（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）。建议把两项写成失败注入或反例，并在 git diff --check && idf.py set-target esp32s3… 的复验记录中附上原始输出与结论（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）。

若本页 tool-20-hooks-gates 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 JetBrains AI 文档核对版本/章节 → 用 git diff --check && idf.py set-target esp32s3… 构造最小回归断言。修复后在记录 D04-new-099 中写明旧结论、新结论与复查日期。

## 方法要点（8 条）（D04-new-099）

1. **范围与完成定义。** 「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant…」的第一项约束是写清目标与禁止项：只围绕围绕 JetBrains AI Assistant 的hooks 自定义命令与门禁实战… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-new-099 的对象为 JetBrains AI Assistant（IDE 内置 AI 助手 ·…，范围为 JetBrains AI Assistant 的hooks 自定义命令与门禁实战与 PWM…。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 JetBrains AI 文档，并附许可：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）。；权限：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）。本页输入标识 tool-20-hooks-gates，来源锚点 JetBrains AI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant…」涉及的核心事实包括版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键… 与许可：专有商业软件（JetBrains 订阅条款），插件随 IDE 分发。；权限：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）。核验口径 D04-new-099：参数版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions；AI Assistant 工具窗快捷键…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `Alt+Enter 触发 AI Actions` 记录基线，再实施与围绕 JetBrains AI Assistant 的hooks 自定义命令与门禁实战… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-new-099：基线命令 Alt+Enter 触发 AI Actions，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-099），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）。通过标准（D04-new-099）：逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）。
6. **失败模式与纠偏。** 重点检查本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户… 与默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）。反例记录（D04-new-099）：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户…；次级风险默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与……（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）。
7. **权限数据与成本边界。** 数据侧注意：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与…；固件镜像…；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像。边界记录（D04-new-099）：默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与…；固件镜像…；成本口径计费口径：随 IDE 订阅提供 AI Free 档与 AI Pro/AI…；按任务记录调用量、返工与人工复核工时…（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前版本；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）。复查安排（D04-new-099）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）。

### hooks 自定义命令与门禁实战实操示例：JetBrains AI Assistant（D04-new-099）

```bash
# 记录 D04-new-099｜工具：JetBrains AI Assistant｜适用版本：2026-12 当前版本
# 1) 核对版本与 hooks/自定义命令入口
Alt+Enter 触发 AI Actions
# 2) 在 hooks 脚本中阻止密钥与越界写入，并运行验收命令
cat > .githooks/pre-commit <<'EOF'
#!/bin/sh
set -eu
git diff --cached --check
git diff --cached -U0 | grep -E '^\+.*(sk-|ghp_|AKIA)' && exit 1 || true
git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
chmod +x .githooks/pre-commit
git config core.hooksPath .githooks
# 3) 记录角色/权限事实：本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能、限制第三方模型与代理设置。
# 官方来源：https://www.jetbrains.com/help/ai-assistant/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-099）

| 维度 | 「在PWM 死区与互补输出任务中核验…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | JetBrains AI Assistant（IDE 内置 AI 助手 · JetBrains） | 适用版本 2026-12 当前版本；记录 D04-new-099 |
| 权限与审批 | 本地补全与重构在 IDE 内进行；云端 Chat 请求需登录 JetBrains 账户；可禁用特定功能… | 审批/配置/日志证据 |
| 成本与配额 | 随 IDE 订阅提供 AI Free 档与 AI Pro/AI Ultimate 付费档（个人/组织按月或年）；用量以配额… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 默认使用 JetBrains AI 服务或可配置本地/第三方模型；是否用于训练依账户设置与 JetBrains AI 条款… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（在PWM 死区与互补输出任务中核验…） | 迁移清单与回滚提交 |

## 风险与证据矩阵：在PWM 死区与互补输出任务中核验…（D04-new-099）

| 检查维度 | 「在PWM 死区与互补输出任务中核验 JetBrains…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-099） |
| 事实来源 | 是否标注 JetBrains AI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-099） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-099） |
| 风险样例 | 是否覆盖本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… | 反例、日志或测试用例 | 记录 D04-new-099 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-099 |

## 反例与修正（D04-new-099）

1. **误区（D04-new-099）：** 在「在PWM 死区与互补输出任务中核验 JetBrains AI…」中把「围绕 JetBrains AI Assistant 的hooks…」当口号，没有写成可执行验收标准（D04-new-099）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 JetBrains AI Assistant 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D04-new-099）：** 处理「在PWM 死区与互补输出任务中核验 JetBrains AI…」时忽略本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… 的触发条件，只按顺利路径测试（D04-new-099）；**纠正：** 为 D04-new-099 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-099）：** 撰写「在PWM 死区与互补输出任务中核验 JetBrains AI…」时引用未标版本的二手资料或模型自造参数，替代 JetBrains AI 文档（D04-new-099）；**纠正：** 回到 D04-new-099 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-099）：** 推进「在PWM 死区与互补输出任务中核验 JetBrains AI…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-099）；**纠正：** 对 D04-new-099 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-099）：** 交付「在PWM 死区与互补输出任务中核验 JetBrains AI…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-099）；**纠正：** 为 D04-new-099 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D04-new-099）

- [ ] 已写明「在PWM 死区与互补输出任务中核验 JetBrains AI…」的范围、禁止项与完成定义（D04-new-099）
- [ ] 已核对 JetBrains AI 文档的版本/章节并记录核验日期 2026-12-16（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：Alt+Enter 触发 AI Actions… 与 JetBrains AI Assistant（IDE 内置… 实际版本一致（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- [ ] 已为本地补全与重构在 IDE 内进行；云端 Chat 请求需登录… 准备失败注入或反例检查（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）

## 关联阅读（D04-new-099）

- 配套深化页：[r04-deepen-099-tool-20-hooks-gates-cost-time.md](r04-deepen-099-tool-20-hooks-gates-cost-time.md)
- 同模块关联：[r04-105-tool-21-team-cost.md](r04-105-tool-21-team-cost.md)（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）

## 来源与核验日期（D04-new-099）

以下来源用于「在PWM 死区与互补输出任务中核验 JetBrains AI…」口径核对（记录 D04-new-099），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- JetBrains AI 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- JetBrains AI 定价：[https://www.jetbrains.com/ai-ides/buy/](https://www.jetbrains.com/ai-ides/buy/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-099）（补充：见「在PWM 死区与互补输出任务中核验 JetBrains AI Assistant 的hooks 自定义命令与门禁实战」）

---

**上一篇**：[JetBrains AI Assistant 配置实录：非交互批量与多文件补丁实战（ADC 采样](./r04-098-tool-20-noninteractive-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[JetBrains AI Assistant 团队策略成本与退出实战拆分与验收：Buck 电源树](./r04-100-tool-20-team-cost.md)
