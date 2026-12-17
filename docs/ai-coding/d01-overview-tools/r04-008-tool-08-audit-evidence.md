---
title: "R04 工具事实卡：Windsurf 审计日志与合规证据核验"
description: "围绕 Windsurf 核验审计日志与合规证据并映射到 过流/过温保护状态机 任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r04", "总览与工具选型", "新写", "工具事实卡", "power-protect"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Windsurf 文档 · https://docs.windsurf.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Windsurf 定价 · https://windsurf.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 工具事实卡：Windsurf 审计日志与合规证据核验

本页从工程落地角度拆解「R04 工具事实卡：Windsurf 审计日志与合规证据核验」，把「围绕 Windsurf 核验审计日志与合规证据并映射到 过流/过温保护状态机 任务：价格档位、许可…」转成可执行的输入、动作、产物与证据，覆盖 Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原…。 本页记录 D01-new-008：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 本页信息卡：R04 工具事实卡：Windsurf…（D01-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原 Codeium)） · 记录 D01-new-008 |
| 主题焦点 | 围绕 Windsurf 核验审计日志与合规证据并映射到 过流/过温保护状态机 任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源 · 记录 D01-new-008 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）；Ctrl+I 内联编辑；终端命令 windsurf .…；计费口径：Free 档含基础补全与额度… · 记录 D01-new-008 |
| 寄存器/事实/环境 | 许可：专有商业软件（Windsurf 服务条款）；客户端闭源。；权限：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与…；上下文：上下文来自代码库索引、Cascade 会话与 Memories；模型窗口决定单轮上限，长任务可新建会话并携带摘要… · 记录 D01-new-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-new-008 |
| 验收指标 | 逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-new-008） · 记录 D01-new-008 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-new-008 |

## 可核验事实清单（10 项）（D01-new-008）

- **事实 1：** 工具身份：Windsurf 属于AI 编辑器 / 代理 IDE，厂商 Windsurf (原 Codeium)，适用版本 2026-12 当前版本（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- **事实 2：** 计费事实：Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约 30 美元/用户/月、Enterprise 按席位报价，按 credit/请求计量，以官网为准（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- **事实 3：** 许可事实：专有商业软件（Windsurf 服务条款）；客户端闭源（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- **事实 4：** 数据条款：个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计，需企业协议确认（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- **事实 5：** 上下文限制：上下文来自代码库索引、Cascade 会话与 Memories；模型窗口决定单轮上限，长任务可新建会话并携带摘要（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；模型含 OpenAI、Anthropic、Google 等与自动路由；提供 JetBrains/VS Code 插件与…（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- **事实 7：** 命令示例：`Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）；Ctrl+I 内联编辑；终端命令 windsurf . 打开项目`（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- **事实 8：** 权限与沙箱：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与 .windsurfrules（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- **事实 9：** 补充配置事实：支持 Memories、Rules、Workflows 与 MCP；多文件编辑在 Cascade 中以 diff 预览确认；场景 过流/过温保护状态机：STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP…（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- **事实 10：** 官方来源：Windsurf 文档 https://docs.windsurf.com/；核验日期 2026-12-16（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）

## 场景拆解与适用边界：R04 工具事实卡：Windsurf…（D01-new-008）

这是一页可以照着执行的「R04 工具事实卡：Windsurf 审计日志与合规证据核验」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

若要把本页 tool-08-audit-evidence 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式…… 与 个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离…… 的检查仍然有效，再更新来源日期与适用版本（D01-new-008）。

记录 D01-new-008 的复核提示：把 Windsurf 文档 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 围绕 Windsurf 核验审计日志与合规证据并映射到 过流/过温保护状态机 任务：价格档位… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-08-audit-evidence。

## 关键结论与口径（D01-new-008）

1. **范围与完成定义。** 在「R04 工具事实卡：Windsurf 审计日志与合规证据核验」开始前固定范围：对象是 Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原…，验收以「逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。 记录 D01-new-008 的对象为 Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原…，范围为 Windsurf 的审计日志与合规证据与 过流/过温保护状态机 项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 Windsurf 文档，并附 许可：专有商业软件（Windsurf 服务条款）；客户端闭源（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）。；权限：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）。 本页输入标识 tool-08-audit-evidence，来源锚点 Windsurf 文档，禁止噪声 旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 「R04 工具事实卡：Windsurf 审计日志与合规证据核验」涉及的核心事实包括 版本：2026-12 当前版本；命令：Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L… 与 许可：专有商业软件（Windsurf 服务条款）；客户端闭源。；权限：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）。 核验口径 D01-new-008：参数 版本：2026-12 当前版本；命令：Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行「R04 工具事实卡：Windsurf 审计日志与合规证据核验」时先把 围绕 Windsurf 核验审计日志与合规证据并映射到 过流/过温保护状态机 任务：价格档位… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。 步骤记录 D01-new-008：基线命令 Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS），验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 Windsurf 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D01-new-008），并把未覆盖边界、人工复核项与原始日志一并归档。 通过标准（D01-new-008）：逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态 官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）。
6. **失败模式与纠偏。** 反例排查从 个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Windsurf 文档 核对版本（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）。 反例记录（D01-new-008）：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式……；次级风险 个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离……（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）。 边界记录（D01-new-008）：个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计……；成本口径 计费口径：Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约…；按任务记录调用量…（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）。 复查安排（D01-new-008）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）。

### 选型核验命令：Windsurf（D01-new-008）

```bash
# 记录 D01-new-008｜工具：Windsurf｜适用版本：2026-12 当前版本
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约 30 美元/用户/月、Enterprise 按席位报价，按 credit/请求计量，以官网为准。
#    许可：专有商业软件（Windsurf 服务条款）；客户端闭源。
#    数据：个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计，需企业协议确认。
# 3) 在 过流/过温保护状态机 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-new-008.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://docs.windsurf.com/
```

### 选型判定矩阵（D01-new-008）

| 维度 | 「R04 工具事实卡：Windsurf…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Windsurf（AI 编辑器 / 代理 IDE · Windsurf (原 Codeium)） | 适用版本 2026-12 当前版本；记录 D01-new-008 |
| 权限与审批 | Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与… | 审批/配置/日志证据 |
| 成本与配额 | Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约 30 美元/用户/月、Enterprise… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计，需企业协议确认。 | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（R04 工具事实卡：Windsurf…） | 迁移清单与回滚提交 |

## 检查维度对照：R04 工具事实卡：Windsurf…（D01-new-008）

| 检查维度 | 「R04 工具事实卡：Windsurf…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-008） |
| 事实来源 | 是否标注 Windsurf 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-008） |
| 风险样例 | 是否覆盖 Cascade 默认询问终端命令与文件写入，可设置 allow… | 反例、日志或测试用例 | 记录 D01-new-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-008 |

## 易错点对照（D01-new-008）

1. **误区（D01-new-008）：** 在「R04 工具事实卡：Windsurf 审计日志与合规证据核验」中把「围绕 Windsurf 核验审计日志与合规证据并映射到 过流/过温保护状态机…」当口号，没有写成可执行验收标准（D01-new-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逐项核对 Windsurf 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D01-new-008）：** 处理「R04 工具事实卡：Windsurf 审计日志与合规证据核验」时忽略 Cascade 默认询问终端命令与文件写入，可设置 allow… 的触发条件，只按顺利路径测试（D01-new-008）；**纠正：** 为 D01-new-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-008）：** 撰写「R04 工具事实卡：Windsurf 审计日志与合规证据核验」时引用未标版本的二手资料或模型自造参数，替代 Windsurf 文档（D01-new-008）；**纠正：** 回到 D01-new-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-new-008）：** 推进「R04 工具事实卡：Windsurf 审计日志与合规证据核验」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-008）；**纠正：** 对 D01-new-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-008）：** 交付「R04 工具事实卡：Windsurf 审计日志与合规证据核验」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-008）；**纠正：** 为 D01-new-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D01-new-008）

- [ ] 已写明「R04 工具事实卡：Windsurf 审计日志与合规证据核验」的范围、禁止项与完成定义（D01-new-008）
- [ ] 已核对 Windsurf 文档 的版本/章节并记录核验日期 2026-12-16（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- [ ] 已确认关键参数 版本：2026-12 当前版本；命令：Cascade 面板快捷键 Ctrl+L… 与 Windsurf（AI 编辑器 / 代理 IDE ·… 实际版本一致（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- [ ] 已为 Cascade 默认询问终端命令与文件写入，可设置 allow… 准备失败注入或反例检查（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）

## 深化与延伸（D01-new-008）

- R04 配套深化页：[r04-deepen-008-tool-08-audit-evidence-trial-score.md](r04-deepen-008-tool-08-audit-evidence-trial-score.md)
- R04 原位补强原页：[r01-014-lsp-ai.md](r01-014-lsp-ai.md)
- 同模块关联：[r04-024-tool-24-plugin-ext.md](r04-024-tool-24-plugin-ext.md)（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）

## 来源与核验日期（D01-new-008）

以下来源用于「R04 工具事实卡：Windsurf 审计日志与合规证据核验」口径核对（记录 D01-new-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Windsurf 文档：[https://docs.windsurf.com/](https://docs.windsurf.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- Windsurf 定价：[https://windsurf.com/pricing](https://windsurf.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-008）（补充：见「R04 工具事实卡：Windsurf 审计日志与合规证据核验」）
