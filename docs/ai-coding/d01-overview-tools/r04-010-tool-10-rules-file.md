---
title: "面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对"
description: "围绕 Roo Code 核验规则文件与项目约束并映射到上电时序与低功耗唤醒任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "power-bringup"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Roo Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对

这是一页可以照着执行的「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D01-new-010：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 场景事实卡：面向嵌入式硬件团队的 Roo…（D01-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Roo Code（VS Code 编码代理扩展 · Roo Code） · 记录 D01-new-010 |
| 主题焦点 | 围绕 Roo Code 核验规则文件与项目约束并映射到上电时序与低功耗唤醒任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源 · 记录 D01-new-010 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo…；计费口径：扩展开源免费（Apache-2.0）… · 记录 D01-new-010 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器…；上下文：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩… · 记录 D01-new-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-new-010 |
| 验收指标 | 逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-new-010） · 记录 D01-new-010 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-new-010 |

## 10 条具体事实（D01-new-010）

- **事实 1：** 工具身份：Roo Code 属于VS Code 编码代理扩展，厂商 Roo Code，适用版本 2026-12 当前版本（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- **事实 3：** 许可事实：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- **事实 4：** 数据条款：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- **事实 5：** 上下文限制：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- **事实 6：** 平台与模型：VS Code 扩展市场；支持 Anthropic、OpenAI、Gemini、OpenRouter、Ollama、LM Studio、Bedrock 等 provider…（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- **事实 7：** 命令示例：`侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo/rules 存放规则`（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- **事实 8：** 权限与沙箱：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- **事实 9：** 补充配置事实：Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚；场景上电时序与低功耗唤醒：PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- **事实 10：** 官方来源：Roo Code 文档 https://docs.roocode.com/；核验日期 2026-12-16（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）

## 场景拆解与适用边界：面向嵌入式硬件团队的 Roo…（D01-new-010）

用「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

若要把本页 tool-10-rules-file 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode… 与请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异…… 的检查仍然有效，再更新来源日期与适用版本（D01-new-010）。

记录 D01-new-010 的复核提示：把 Roo Code 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及围绕 Roo Code 核验规则文件与项目约束并映射到上电时序与低功耗唤醒任务：价格档位… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-10-rules-file。

## 落地步骤要点（D01-new-010）

1. **范围与完成定义。** 把「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D01-new-010 的对象为 Roo Code（VS Code 编码代理扩展 · Roo Code），范围为 Roo Code 的规则文件与项目约束与上电时序与低功耗唤醒项目落地。
2. **输入证据与上下文。** 整理「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve…，按需层只给与版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）。本页输入标识 tool-10-rules-file，来源锚点 Roo Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve… 核对复位值与写后读回（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）。核验口径 D01-new-010：参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D01-new-010：基线命令侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator），验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」的验收把在上电时序与低功耗唤醒项目运行 `侧栏选择模式（Code/Architect/Ask/Debug… 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-010）。通过标准（D01-new-010）：逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）。反例记录（D01-new-010）：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…；次级风险请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异……（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）。边界记录（D01-new-010）：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）。…；成本口径计费口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key…；按任务记录调用量…（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前版本；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）。复查安排（D01-new-010）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）。

### 选型核验命令：Roo Code（D01-new-010）

```bash
# 记录 D01-new-010｜工具：Roo Code｜适用版本：2026-12 当前版本
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务。
#    许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。
#    数据：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。
# 3) 在 上电时序与低功耗唤醒 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-new-010.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://docs.roocode.com/
```

### 选型判定矩阵（D01-new-010）

| 维度 | 「面向嵌入式硬件团队的 Roo Code…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Roo Code（VS Code 编码代理扩展 · Roo Code） | 适用版本 2026-12 当前版本；记录 D01-new-010 |
| 权限与审批 | 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器… | 审批/配置/日志证据 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（面向嵌入式硬件团队的 Roo Code…） | 迁移清单与回滚提交 |

## 验收判定表：面向嵌入式硬件团队的 Roo…（D01-new-010）

| 检查维度 | 「面向嵌入式硬件团队的 Roo Code…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-010） |
| 事实来源 | 是否标注 Roo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-010） |
| 风险样例 | 是否覆盖默认逐步批准文件修改与命令；可配置 Auto-approve… | 反例、日志或测试用例 | 记录 D01-new-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-010 |

## 反例与修正（D01-new-010）

1. **误区（D01-new-010）：** 在「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」中把「围绕 Roo Code 核验规则文件与项目约束并映射到上电时序与低功耗唤醒…」当口号，没有写成可执行验收标准（D01-new-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D01-new-010）：** 处理「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」时忽略默认逐步批准文件修改与命令；可配置 Auto-approve… 的触发条件，只按顺利路径测试（D01-new-010）；**纠正：** 为 D01-new-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-010）：** 撰写「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」时引用未标版本的二手资料或模型自造参数，替代 Roo Code 文档（D01-new-010）；**纠正：** 回到 D01-new-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-new-010）：** 推进「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-010）；**纠正：** 对 D01-new-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-010）：** 交付「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-010）；**纠正：** 为 D01-new-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D01-new-010）

- [ ] 已写明「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」的范围、禁止项与完成定义（D01-new-010）
- [ ] 已核对 Roo Code 文档的版本/章节并记录核验日期 2026-12-16（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect… 与 Roo Code（VS Code 编码代理扩展 · Roo… 实际版本一致（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- [ ] 已为默认逐步批准文件修改与命令；可配置 Auto-approve… 准备失败注入或反例检查（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）

## 延伸页面（D01-new-010）

- 配套深化页：[r04-deepen-010-tool-10-rules-file-exit-drill.md](r04-deepen-010-tool-10-rules-file-exit-drill.md)
- 同模块关联：[r04-030-tool-45-training-cost.md](r04-030-tool-45-training-cost.md)（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）

## 来源与核验日期（D01-new-010）

以下来源用于「面向嵌入式硬件团队的 Roo Code…」口径核对（记录 D01-new-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- Roo Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-010）（补充：见「面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对」）

---

**上一篇**：[Cline CLI 非交互模式评估：模拟与电源项目选型](./r04-009-tool-09-noninteractive-cli.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界](./r04-011-tool-11-multifile-patch.md)
