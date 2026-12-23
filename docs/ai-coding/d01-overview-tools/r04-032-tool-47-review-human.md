---
title: "Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界"
description: "围绕 Anthropic API 核验代码审查与人类裁决并映射到 PWM 死区与互补输出任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Anthropic API 文档 · https://docs.anthropic.com/en/docs/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 定价 · https://www.anthropic.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界

本页处理「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」中的具体环节——「围绕 Anthropic API 核验代码审查与人类裁决并映射到 PWM 死区与互补输出任务：价格档位…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D01-new-032：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Anthropic API 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 场景锚点与输入事实：Anthropic API 事实卡…（D01-new-032）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Anthropic API（云端 Claude 模型 API · Anthropic） · 记录 D01-new-032 |
| 主题焦点 | 围绕 Anthropic API 核验代码审查与人类裁决并映射到 PWM 死区与互补输出任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源 · 记录 D01-new-032 |
| 关键参数/锚点 | 版本：2026-12 当前平台版本；命令：export ANTHROPIC_API_KEY=...；SDK client.messages.create(model=...,…；计费口径：按每百万输入/输出 token 计费… · 记录 D01-new-032 |
| 寄存器/事实/环境 | 许可：专有商业 API（Anthropic Commercial Terms）；Claude 模型为闭源。；权限：API key 按 workspace 管理并设角色；Messages API 无代码执行权；Claude Code…；上下文：上下文窗口按 Claude 模型系列不同（如 Sonnet/Opus/Haiku 版本）… · 记录 D01-new-032 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-new-032 |
| 验收指标 | 逐项核对 Anthropic API 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-new-032） · 记录 D01-new-032 |
| 适用版本/核验日期 | 2026-12 当前平台版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-new-032 |

## 具体事实（10 项）（D01-new-032）

- **事实 1：** 工具身份：Anthropic API 属于云端 Claude 模型 API，厂商 Anthropic，适用版本 2026-12 当前平台版本（D01-new-032）
- **事实 2：** 计费事实：按每百万输入/输出 token 计费，区分缓存写入（5 分钟/1 小时）与缓存读取价，Batch 有折扣；具体价以 anthropic.com/pricing 为准（D01-new-032）
- **事实 3：** 许可事实：专有商业 API（Anthropic Commercial Terms）；Claude 模型为闭源（D01-new-032）
- **事实 4：** 数据条款：Commercial Terms 默认不将客户输入用于训练；API 数据留存有限期（以政策为准），企业可签 DPA 与零留存协议，敏感代码需按约定处理（D01-new-032）
- **事实 5：** 上下文限制：上下文窗口按 Claude 模型系列不同（如 Sonnet/Opus/Haiku 版本），支持 prompt caching 与 extended thinking…（D01-new-032）
- **事实 6：** 平台与模型：Messages API、Batch API、Claude Code/Agents SDK；AWS Bedrock 与 Google Vertex AI 也有托管入口；官方…（D01-new-032）
- **事实 7：** 命令示例：`export ANTHROPIC_API_KEY=...；SDK client.messages.create(model=..., max_tokens=...,…`（D01-new-032）
- **事实 8：** 权限与沙箱：API key 按 workspace 管理并设角色；Messages API 无代码执行权；Claude Code 等工具在执行命令时需独立权限控制与沙箱（D01-new-032）
- **事实 9：** 补充配置事实：prompt caching 对重复系统提示/规则文件有成本优势；extended thinking 增加 token 消耗，代码任务应显式设 max_tokens 与停止条件；场景 PWM 死区与互补输出：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置…（D01-new-032）
- **事实 10：** 官方来源：Anthropic API 文档 https://docs.anthropic.com/en/docs/overview；核验日期 2026-12-16（D01-new-032）

## 场景拆解与适用边界：Anthropic API 事实卡…（D01-new-032）

把「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理围绕 Anthropic API 核验代码审查与人类裁决并映射到 PWM 死区与互补输出…。若出现 API key 按 workspace 管理并设角色；Messages API 无代码执行权…，停止叠加补丁，回到最小复现并对照官方来源修正（tool-47-review-human）。

场景补充（tool-47-review-human）：对象为 Anthropic API（云端 Claude 模型 API ·…，当前核验版本与日期是 2026-12 当前平台版本；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：按每百万输入/输出 token 计费，区分缓存写入（5 分钟/1 小时…；按任务记录调用量… 记录（D01-new-032）。

## 关键要点（8 条）（D01-new-032）

1. **范围与完成定义。** 处理「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」时先把完成定义落成可执行条件：逐项核对 Anthropic API 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；改动范围限定在 Anthropic API 的代码审查与人类裁决与 PWM 死区与互补输出项目落地，不顺手重构无关模块。记录 D01-new-032 的对象为 Anthropic API（云端 Claude 模型 API · Anthropic…，范围为 Anthropic API 的代码审查与人类裁决与 PWM 死区与互补输出项目落地。
2. **输入证据与上下文。** 整理「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：专有商业 API（Anthropic Commercial Terms）；Claude 模型为闭源。；权限：API key 按 workspace…，按需层只给与版本：2026-12 当前平台版本；命令：export ANTHROPIC_API_KEY=...；SDK… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除。本页输入标识 tool-47-review-human，来源锚点 Anthropic API 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前平台版本；命令：export ANTHROPIC_API_KEY=...；SDK… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：专有商业 API（Anthropic Commercial Terms）；Claude 模型为闭源。；权限：API key 按 workspace… 核对复位值与写后读回。核验口径 D01-new-032：参数版本：2026-12 当前平台版本；命令：export ANTHROPIC_API_KEY=...；SDK…；手册依据 2026-12 当前平台版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`export ANTHROPIC_API_KEY=...` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点。步骤记录 D01-new-032：基线命令 export ANTHROPIC_API_KEY=...，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 Anthropic API 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-032），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据。通过标准（D01-new-032）：逐项核对 Anthropic API 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-032）。
6. **失败模式与纠偏。** 反例排查从 Commercial Terms 默认不将客户输入用于训练；API 数据留存有限期（以政策为准… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Anthropic API 文档核对版本。反例记录（D01-new-032）：API key 按 workspace 管理并设角色；Messages API 无代码执行权…；次级风险 Commercial Terms 默认不将客户输入用于训练；API 数据留存有限期（以政策为准…。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」）。边界记录（D01-new-032）：Commercial Terms 默认不将客户输入用于训练；API 数据留存有限期（以政策为准），企业可签……；成本口径计费口径：按每百万输入/输出 token 计费，区分缓存写入（5 分钟/1 小时…；按任务记录调用量…。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前平台版本；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D01-new-032）（补充：见「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」）。复查安排（D01-new-032）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前平台版本；核验日期：2026-12-16（补充：见「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」）。

### 选型核验命令：Anthropic API（D01-new-032）

```bash
# 记录 D01-new-032｜工具：Anthropic API｜适用版本：2026-12 当前平台版本
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
export ANTHROPIC_API_KEY=...
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：按每百万输入/输出 token 计费，区分缓存写入（5 分钟/1 小时）与缓存读取价，Batch 有折扣；具体价以 anthropic.com/pricing 为准。
#    许可：专有商业 API（Anthropic Commercial Terms）；Claude 模型为闭源。
#    数据：Commercial Terms 默认不将客户输入用于训练；API 数据留存有限期（以政策为准），企业可签 DPA 与零留存协议，敏感代码需按约定处理。
# 3) 在 PWM 死区与互补输出 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-new-032.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://docs.anthropic.com/en/docs/overview
```

### 选型判定矩阵（D01-new-032）

| 维度 | 「Anthropic API 事实卡…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Anthropic API（云端 Claude 模型 API · Anthropic） | 适用版本 2026-12 当前平台版本；记录 D01-new-032 |
| 权限与审批 | API key 按 workspace 管理并设角色；Messages API 无代码执行权；Claude Code… | 审批/配置/日志证据 |
| 成本与配额 | 按每百万输入/输出 token 计费，区分缓存写入（5 分钟/1 小时）与缓存读取价，Batch 有折扣；具体价以… | 账单或配额面板 + 人工工时 |
| 数据与合规 | Commercial Terms 默认不将客户输入用于训练；API 数据留存有限期（以政策为准），企业可签 DPA… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（Anthropic API 事实卡…） | 迁移清单与回滚提交 |

## 核对矩阵：Anthropic API 事实卡…（D01-new-032）

| 检查维度 | 「Anthropic API 事实卡：代码审查与人类裁决的…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-032） |
| 事实来源 | 是否标注 Anthropic API 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-032） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-032） |
| 风险样例 | 是否覆盖 API key 按 workspace 管理并设角色… | 反例、日志或测试用例 | 记录 D01-new-032 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-032 |

## 反模式提醒（D01-new-032）

1. **误区（D01-new-032）：** 在「Anthropic API 事实卡：代码审查与人类裁决的版本…」中把「围绕 Anthropic API 核验代码审查与人类裁决并映射到 PWM…」当口号，没有写成可执行验收标准（D01-new-032）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 Anthropic API 的价格档位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D01-new-032）：** 处理「Anthropic API 事实卡：代码审查与人类裁决的版本…」时忽略 API key 按 workspace 管理并设角色… 的触发条件，只按顺利路径测试（D01-new-032）；**纠正：** 为 D01-new-032 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-032）：** 撰写「Anthropic API 事实卡：代码审查与人类裁决的版本…」时引用未标版本的二手资料或模型自造参数，替代 Anthropic API 文档（D01-new-032）；**纠正：** 回到 D01-new-032 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-new-032）：** 推进「Anthropic API 事实卡：代码审查与人类裁决的版本…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-032）；**纠正：** 对 D01-new-032 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-032）：** 交付「Anthropic API 事实卡：代码审查与人类裁决的版本…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-032）；**纠正：** 为 D01-new-032 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D01-new-032）

- [ ] 已写明「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」的范围、禁止项与完成定义（D01-new-032）
- [ ] 已核对 Anthropic API 文档的版本/章节并记录核验日期 2026-12-16（D01-new-032）
- [ ] 已确认关键参数版本：2026-12 当前平台版本；命令：export… 与 Anthropic API（云端 Claude 模型 API… 实际版本一致（D01-new-032）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-new-032）（补充：见「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」）
- [ ] 已为 API key 按 workspace 管理并设角色… 准备失败注入或反例检查（D01-new-032）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-032）（补充：见「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-032）（补充：见「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-new-032）（补充：见「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」）

## 延伸阅读（D01-new-032）

- 同模块关联：[r04-027-tool-37-hw-analog-fit.md](r04-027-tool-37-hw-analog-fit.md)（补充：见「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」）

## 来源与核验日期（D01-new-032）

以下来源用于「Anthropic API 事实卡：代码审查与人类裁决的版本…」口径核对（记录 D01-new-032），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Anthropic API 文档：[https://docs.anthropic.com/en/docs/overview](https://docs.anthropic.com/en/docs/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-032）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-032）（补充：见「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-032）（补充：见「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-032）（补充：见「Anthropic API 事实卡：代码审查与人类裁决的版本、价格与边界」）

---

**上一篇**：[面向嵌入式硬件团队的 OpenAI API 批量任务与并行执行核对](./r04-031-tool-46-batch-parallel.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Google AI Studio / Gemini API 在电源与电机项目中的测试生成与验证](./r04-033-tool-48-test-gen.md)
