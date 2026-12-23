---
title: "Continue 本地模型与离线可用性速查：从官方来源到项目验收"
description: "围绕 Continue 核验本地模型与离线可用性并映射到 Buck/LDO 电源树与纹波任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Continue 仓库 · https://github.com/continuedev/continue · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Continue 本地模型与离线可用性速查：从官方来源到项目验收

本页处理「Continue 本地模型与离线可用性速查：从官方来源到项目验收」中的具体环节——「围绕 Continue 核验本地模型与离线可用性并映射到 Buck/LDO 电源树与纹波任务：价格档位…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D01-new-013：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：Continue 本地模型与离线可用…（D01-new-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Continue（IDE 插件与 CLI 配置框架 · Continue） · 记录 D01-new-013 |
| 主题焦点 | 围绕 Continue 核验本地模型与离线可用性并映射到 Buck/LDO 电源树与纹波任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源 · 记录 D01-new-013 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目…；计费口径：开源免费（Apache-2.0）… · 记录 D01-new-013 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（continuedev/continue 仓库为准）。；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。；上下文：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat… · 记录 D01-new-013 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-new-013 |
| 验收指标 | 逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-new-013） · 记录 D01-new-013 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-new-013 |

## 数据与来源事实（D01-new-013）

- **事实 1：** 工具身份：Continue 属于IDE 插件与 CLI 配置框架，厂商 Continue，适用版本 2026-12 当前版本（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- **事实 3：** 许可事实：Apache-2.0 开源（continuedev/continue 仓库为准）（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- **事实 4：** 数据条款：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- **事实 5：** 上下文限制：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat/Edit/Agent 的上下文长度（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- **事实 6：** 平台与模型：VS Code、JetBrains；支持任意模型 provider（OpenAI/Anthropic/Gemini/Ollama/Bedrock/自定义 OpenAI…（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- **事实 7：** 命令示例：`侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目 .continue/`（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- **事实 8：** 权限与沙箱：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- **事实 9：** 补充配置事实：支持 Rules、Prompts、@docs 索引、MCP 与 CLIs（cn）；config.yaml 用 YAML 分模型角色（chat/edit/apply/embed）；场景 Buck/LDO 电源树与纹波：STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS…（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- **事实 10：** 官方来源：Continue 文档 https://docs.continue.dev/；核验日期 2026-12-16（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）

## 场景拆解与适用边界：Continue 本地模型与离线可用…（D01-new-013）

用「Continue 本地模型与离线可用性速查：从官方来源到项目验收」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理围绕 Continue 核验本地模型与离线可用性并映射到 Buck/LDO 电源树与纹波…。若出现 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit……，停止叠加补丁，回到最小复现并对照官方来源修正（tool-13-local-offline）。

记录 D01-new-013 的复核提示：把 Continue 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及围绕 Continue 核验本地模型与离线可用性并映射到 Buck/LDO 电源树与纹波… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-13-local-offline。

## 方法要点（8 条）（D01-new-013）

1. **范围与完成定义。** 处理「Continue 本地模型与离线可用性速查：从官方来源到项目验收」时先把完成定义落成可执行条件：逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；改动范围限定在 Continue 的本地模型与离线可用性与 Buck/LDO 电源树与纹波项目落地，不顺手重构无关模块。记录 D01-new-013 的对象为 Continue（IDE 插件与 CLI 配置框架 · Continue），范围为 Continue 的本地模型与离线可用性与 Buck/LDO 电源树与纹波项目落地。
2. **输入证据与上下文。** 上下文从 Continue 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与围绕 Continue 核验本地模型与离线可用性并映射到 Buck/LDO 电源树与纹波… 直接相关的行号窗口。本页输入标识 tool-13-local-offline，来源锚点 Continue 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前版本；核验日期：2026-12-16），再引用许可：Apache-2.0 开源（continuedev/continue 仓库为准）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）。；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 与版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）。核验口径 D01-new-013：参数版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `侧栏打开 Continue` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现。步骤记录 D01-new-013：基线命令侧栏打开 Continue，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 Continue 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D01-new-013）、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期。通过标准（D01-new-013）：逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit…… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）。反例记录（D01-new-013）：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit……；次级风险配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue……（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）。
7. **权限数据与成本边界。** 成本口径按计费口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider…；按任务记录调用量… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）。边界记录（D01-new-013）：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub……；成本口径计费口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider…；按任务记录调用量…（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前版本；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）。复查安排（D01-new-013）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）。

### 选型核验命令：Continue（D01-new-013）

```bash
# 记录 D01-new-013｜工具：Continue｜适用版本：2026-12 当前版本
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
侧栏打开 Continue
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力。
#    许可：Apache-2.0 开源（continuedev/continue 仓库为准）。
#    数据：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管。
# 3) 在 Buck/LDO 电源树与纹波 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-new-013.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://docs.continue.dev/
```

### 选型判定矩阵（D01-new-013）

| 维度 | 「Continue 本地模型与离线可用性速查…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Continue（IDE 插件与 CLI 配置框架 · Continue） | 适用版本 2026-12 当前版本；记录 D01-new-013 |
| 权限与审批 | Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。| 审批/配置/日志证据 |
| 成本与配额 | 开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（Continue 本地模型与离线可用性速查…） | 迁移清单与回滚提交 |

## 风险与证据矩阵：Continue 本地模型与离线可用…（D01-new-013）

| 检查维度 | 「Continue 本地模型与离线可用性速查…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-013） |
| 事实来源 | 是否标注 Continue 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-013） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-013） |
| 风险样例 | 是否覆盖 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… | 反例、日志或测试用例 | 记录 D01-new-013 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-013 |

## 反例与修正（D01-new-013）

1. **误区（D01-new-013）：** 在「Continue 本地模型与离线可用性速查：从官方来源到项目验收」中把「围绕 Continue 核验本地模型与离线可用性并映射到 Buck/LDO…」当口号，没有写成可执行验收标准（D01-new-013）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D01-new-013）：** 处理「Continue 本地模型与离线可用性速查：从官方来源到项目验收」时忽略 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 的触发条件，只按顺利路径测试（D01-new-013）；**纠正：** 为 D01-new-013 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-013）：** 撰写「Continue 本地模型与离线可用性速查：从官方来源到项目验收」时引用未标版本的二手资料或模型自造参数，替代 Continue 文档（D01-new-013）；**纠正：** 回到 D01-new-013 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-new-013）：** 推进「Continue 本地模型与离线可用性速查：从官方来源到项目验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-013）；**纠正：** 对 D01-new-013 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-013）：** 交付「Continue 本地模型与离线可用性速查：从官方来源到项目验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-013）；**纠正：** 为 D01-new-013 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D01-new-013）

- [ ] 已写明「Continue 本地模型与离线可用性速查：从官方来源到项目验收」的范围、禁止项与完成定义（D01-new-013）
- [ ] 已核对 Continue 文档的版本/章节并记录核验日期 2026-12-16（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L… 与 Continue（IDE 插件与 CLI 配置框架 ·… 实际版本一致（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- [ ] 已为 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 准备失败注入或反例检查（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）

## 关联阅读（D01-new-013）

- 配套深化页：[r04-deepen-013-tool-13-local-offline-rules-conflict.md](r04-deepen-013-tool-13-local-offline-rules-conflict.md)
- 同模块关联：[r04-004-tool-04-data-terms.md](r04-004-tool-04-data-terms.md)
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）

## 来源与核验日期（D01-new-013）

以下来源用于「Continue 本地模型与离线可用性速查…」口径核对（记录 D01-new-013），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- Continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-013）（补充：见「Continue 本地模型与离线可用性速查：从官方来源到项目验收」）

---

**上一篇**：[Aider 在电源与电机项目中的 hooks 门禁与失败阻断要点](./r04-012-tool-12-hooks-gate.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[写给固件团队的 opencode 模型路由与降级策略对照表](./r04-014-tool-14-routing-fallback.md)
