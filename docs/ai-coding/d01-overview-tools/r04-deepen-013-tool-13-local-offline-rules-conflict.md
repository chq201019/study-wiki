---
title: "深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决"
description: "规则冲突裁决：围绕 Continue 在 Buck/LDO 电源树与纹波任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r04-013-tool-13-local-offline.md"
fact_card: true
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Continue 仓库 · https://github.com/continuedev/continue · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决

把「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D01-deepen-013：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 事实速查表：深化：Continue 本地模型与离…（D01-deepen-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Continue（IDE 插件与 CLI 配置框架 · Continue） · 记录 D01-deepen-013 |
| 主题焦点 | 规则冲突裁决：围绕 Continue 在 Buck/LDO 电源树与纹波任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录 · 记录 D01-deepen-013 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目…；计费口径：开源免费（Apache-2.0）… · 记录 D01-deepen-013 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（continuedev/continue 仓库为准）。；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。；上下文：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat… · 记录 D01-deepen-013 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-deepen-013 |
| 验收指标 | 逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-deepen-013） · 记录 D01-deepen-013 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-deepen-013 |

## 本页事实清单（D01-deepen-013）

- **事实 1：** 工具身份：Continue 属于IDE 插件与 CLI 配置框架，厂商 Continue，适用版本 2026-12 当前版本（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- **事实 3：** 许可事实：Apache-2.0 开源（continuedev/continue 仓库为准）（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- **事实 4：** 数据条款：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- **事实 5：** 上下文限制：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat/Edit/Agent 的上下文长度（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- **事实 6：** 平台与模型：VS Code、JetBrains；支持任意模型 provider（OpenAI/Anthropic/Gemini/Ollama/Bedrock/自定义 OpenAI…（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- **事实 7：** 命令示例：`侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目 .continue/`（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- **事实 8：** 权限与沙箱：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- **事实 9：** 补充配置事实：支持 Rules、Prompts、@docs 索引、MCP 与 CLIs（cn）；config.yaml 用 YAML 分模型角色（chat/edit/apply/embed）；场景 Buck/LDO 电源树与纹波：STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS…（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- **事实 10：** 官方来源：Continue 文档 https://docs.continue.dev/；核验日期 2026-12-16（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）

## 场景拆解与适用边界：深化：Continue 本地模型与离…（D01-deepen-013）

围绕「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「规则冲突裁决：围绕 Continue 在 Buck/LDO 电源树与纹波…」。

从风险控制看，Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit…… 必须前置检查；同时要防止配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue……。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）。

场景补充（tool-13-local-offline-rules-conflict）：对象为 Continue（IDE 插件与 CLI 配置框架 · Continue），当前核验版本与日期是 2026-12 当前版本；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider…；按任务记录调用量… 记录（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）。

## 实践要点速览（D01-deepen-013）

1. **范围与完成定义。** 处理「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」时先把完成定义落成可执行条件：逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；改动范围限定在 Continue 的规则冲突裁决与 Buck/LDO 电源树与纹波项目落地，不顺手重构无关模块。记录 D01-deepen-013 的对象为 Continue（IDE 插件与 CLI 配置框架 · Continue），范围为 Continue 的规则冲突裁决与 Buck/LDO 电源树与纹波项目落地。
2. **输入证据与上下文。** 为「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」准备证据索引时，先列 Continue 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-13-local-offline-rules-conflict，来源锚点 Continue 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑…；寄存器/配置项按许可：Apache-2.0 开源（continuedev/continue 仓库为准）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）。；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）。核验口径 D01-deepen-013：参数版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」时先把规则冲突裁决：围绕 Continue 在 Buck/LDO 电源树与纹波… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D01-deepen-013：基线命令侧栏打开 Continue，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 Continue 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D01-deepen-013）：逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）。
6. **失败模式与纠偏。** 重点检查 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit…… 与配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）。反例记录（D01-deepen-013）：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit……；次级风险配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue……（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）。边界记录（D01-deepen-013）：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub……；成本口径计费口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider…；按任务记录调用量…（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-013） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）。复查安排（D01-deepen-013）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）。

### 选型核验命令：Continue（D01-deepen-013）

```bash
# 记录 D01-deepen-013｜工具：Continue｜适用版本：2026-12 当前版本
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
侧栏打开 Continue
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力。
#    许可：Apache-2.0 开源（continuedev/continue 仓库为准）。
#    数据：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管。
# 3) 在 Buck/LDO 电源树与纹波 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-deepen-013.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://docs.continue.dev/
```

### 选型判定矩阵（D01-deepen-013）

| 维度 | 「深化：Continue 本地模型与离线可用性速查…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Continue（IDE 插件与 CLI 配置框架 · Continue） | 适用版本 2026-12 当前版本；记录 D01-deepen-013 |
| 权限与审批 | Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。| 审批/配置/日志证据 |
| 成本与配额 | 开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：Continue 本地模型与离线可用性…） | 迁移清单与回滚提交 |

## 证据与判定表：深化：Continue 本地模型与离…（D01-deepen-013）

| 检查维度 | 「深化：Continue 本地模型与离线可用性速查…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-deepen-013） |
| 事实来源 | 是否标注 Continue 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-deepen-013） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-deepen-013） |
| 风险样例 | 是否覆盖 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… | 反例、日志或测试用例 | 记录 D01-deepen-013 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-deepen-013 |

## 误区与纠正（D01-deepen-013）

1. **误区（D01-deepen-013）：** 在「深化：Continue 本地模型与离线可用性速查…」中把「规则冲突裁决：围绕 Continue 在 Buck/LDO 电源树与纹波…」当口号，没有写成可执行验收标准（D01-deepen-013）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D01-deepen-013）：** 处理「深化：Continue 本地模型与离线可用性速查…」时忽略 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 的触发条件，只按顺利路径测试（D01-deepen-013）；**纠正：** 为 D01-deepen-013 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-deepen-013）：** 撰写「深化：Continue 本地模型与离线可用性速查…」时引用未标版本的二手资料或模型自造参数，替代 Continue 文档（D01-deepen-013）；**纠正：** 回到 D01-deepen-013 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-deepen-013）：** 推进「深化：Continue 本地模型与离线可用性速查…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-deepen-013）；**纠正：** 对 D01-deepen-013 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-deepen-013）：** 交付「深化：Continue 本地模型与离线可用性速查…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-deepen-013）；**纠正：** 为 D01-deepen-013 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D01-deepen-013）

- [ ] 已写明「深化：Continue 本地模型与离线可用性速查…」的范围、禁止项与完成定义（D01-deepen-013）
- [ ] 已核对 Continue 文档的版本/章节并记录核验日期 2026-12-16（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L… 与 Continue（IDE 插件与 CLI 配置框架 ·… 实际版本一致（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- [ ] 已为 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 准备失败注入或反例检查（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）

## 相关页面（D01-deepen-013）

- 基础页：[r04-013-tool-13-local-offline.md](r04-013-tool-13-local-offline.md)
- 同模块关联：[r04-deepen-014-tool-14-routing-fallback-audit-archive.md](r04-deepen-014-tool-14-routing-fallback-audit-archive.md)（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）

## 来源与核验日期（D01-deepen-013）

以下来源用于「深化：Continue 本地模型与离线可用性速查…」口径核对（记录 D01-deepen-013），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- Continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-013）（补充：见「深化：Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决」）

---

**上一篇**：[Aider 在电源与电机项目中的 hooks 门禁与失败阻断要点——非交互 CI 集成](./r04-deepen-012-tool-12-hooks-gate-ci-noninteractive.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档](./r04-deepen-014-tool-14-routing-fallback-audit-archive.md)
