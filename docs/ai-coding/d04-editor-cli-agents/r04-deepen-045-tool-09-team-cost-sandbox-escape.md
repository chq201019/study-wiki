---
title: "深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查"
description: "沙箱逃逸检查：对象 Roo Code 的团队策略成本与退出实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-045-tool-09-team-cost.md"
fact_card: true
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Roo Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查

面对「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「沙箱逃逸检查：对象 Roo Code 的团队策略成本与退出实战，补权限实测、失败回退、成本耗时与选型清单」展开。本页记录 D04-deepen-045：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：Roo Code 团队策略成本…（D04-deepen-045）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Roo Code（VS Code 编码代理扩展 · Roo Code） · 记录 D04-deepen-045 |
| 主题焦点 | 沙箱逃逸检查：对象 Roo Code 的团队策略成本与退出实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-045 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo…；计费口径：扩展开源免费（Apache-2.0）… · 记录 D04-deepen-045 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器…；上下文：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩… · 记录 D04-deepen-045 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-045 |
| 验收指标 | 逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-045） · 记录 D04-deepen-045 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-045 |

## 具体事实（10 项）（D04-deepen-045）

- **事实 1：** 工具身份：Roo Code 属于VS Code 编码代理扩展，厂商 Roo Code，适用版本 2026-12 当前版本（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- **事实 3：** 许可事实：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- **事实 4：** 数据条款：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- **事实 5：** 上下文限制：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- **事实 6：** 平台与模型：VS Code 扩展市场；支持 Anthropic、OpenAI、Gemini、OpenRouter、Ollama、LM Studio、Bedrock 等 provider…（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- **事实 7：** 命令示例：`侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo/rules 存放规则`（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- **事实 8：** 权限与沙箱：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- **事实 9：** 补充配置事实：Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚；场景 ADC 采样与校准：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- **事实 10：** 官方来源：Roo Code 文档 https://docs.roocode.com/；核验日期 2026-12-16（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）

## 场景拆解与适用边界：深化：Roo Code 团队策略成本…（D04-deepen-045）

围绕「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC…」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「沙箱逃逸检查：对象 Roo Code 的团队策略成本与退出实战，补权限实测、失败回退…」。

团队复用时，把 tool-09-team-cost-sandbox-escape 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…、请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异…… 与成本口径计费口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key…；按任务记录调用量…，避免同类问题在 Roo Code（VS Code 编码代理扩展 · Roo Code） 上重复出现。

页面 D04-deepen-045 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 222/4095、Vref 3300 mV → 178 mV；周期 1414 tick、占空比 504‰ → 比较值 713；3814 mA 经 24 mΩ 检流 → 915 mV；输入 1514 token、输出 514 token 按 0.30/1.20 美元每百万 token 估算 \$0.001071。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）。

## 关键要点（8 条）（D04-deepen-045）

1. **范围与完成定义。** 在「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC…」开始前固定范围：对象是 Roo Code（VS Code 编码代理扩展 · Roo Code），验收以「逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-deepen-045 的对象为 Roo Code（VS Code 编码代理扩展 · Roo Code），范围为 Roo Code 的团队策略成本与退出实战与 ADC 采样与校准项目落地。
2. **输入证据与上下文。** 为「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC…」准备证据索引时，先列 Roo Code 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-09-team-cost-sandbox-escape，来源锚点 Roo Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug…；寄存器/配置项按许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）。核验口径 D04-deepen-045：参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC…」时先把沙箱逃逸检查：对象 Roo Code 的团队策略成本与退出实战，补权限实测、失败回退… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D04-deepen-045：基线命令侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 以 `git diff --check && idf.py set-target esp32s3…` 为主验证命令，记录 Roo Code 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D04-deepen-045）：逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）。反例记录（D04-deepen-045）：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…；次级风险请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异……（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）。边界记录（D04-deepen-045）：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）。…；成本口径计费口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key…；按任务记录调用量…（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）。
8. **归档复查与迁移。** 交付后写清「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC…」的适用边界、沙箱逃逸检查：对象 Roo Code 的团队策略成本与退出实战，补权限实测、失败回退… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-deepen-045）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）。

### 团队策略成本与退出实战实操示例：Roo Code（D04-deepen-045）

```bash
# 记录 D04-deepen-045｜工具：Roo Code｜适用版本：2026-12 当前版本
# 1) 版本与官方来源核对
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）
# 2) 试用评分卡（每项 1–5 分）：团队策略成本与退出实战
#    数据条款：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。
#    价格口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code…
#    权限边界：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。
# 3) 在 ADC 采样与校准 样例仓库跑一次固定任务，记录耗时与 token 预算
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-045.log
# 4) 退出迁移：导出规则文件、命令别名与审批策略，并在替代工具复跑同一测试
# 官方来源：https://docs.roocode.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-045）

| 维度 | 「深化：Roo Code 团队策略成本与退出实战拆…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Roo Code（VS Code 编码代理扩展 · Roo Code） | 适用版本 2026-12 当前版本；记录 D04-deepen-045 |
| 权限与审批 | 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器… | 审批/配置/日志证据 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：Roo Code 团队策略成本与退出实…） | 迁移清单与回滚提交 |

## 核对矩阵：深化：Roo Code 团队策略成本…（D04-deepen-045）

| 检查维度 | 「深化：Roo Code 团队策略成本与退出实战拆分与验收…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-045） |
| 事实来源 | 是否标注 Roo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-045） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-045） |
| 风险样例 | 是否覆盖默认逐步批准文件修改与命令；可配置 Auto-approve… | 反例、日志或测试用例 | 记录 D04-deepen-045 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-045 |

## 易错点对照（D04-deepen-045）

1. **误区（D04-deepen-045）：** 在「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC…」中把「沙箱逃逸检查：对象 Roo Code 的团队策略成本与退出实战，补权限实测…」当口号，没有写成可执行验收标准（D04-deepen-045）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-045）：** 处理「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC…」时忽略默认逐步批准文件修改与命令；可配置 Auto-approve… 的触发条件，只按顺利路径测试（D04-deepen-045）；**纠正：** 为 D04-deepen-045 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-045）：** 撰写「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC…」时引用未标版本的二手资料或模型自造参数，替代 Roo Code 文档（D04-deepen-045）；**纠正：** 回到 D04-deepen-045 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-045）：** 推进「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-045）；**纠正：** 对 D04-deepen-045 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-045）：** 交付「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-045）；**纠正：** 为 D04-deepen-045 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D04-deepen-045）

- [ ] 已写明「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC…」的范围、禁止项与完成定义（D04-deepen-045）
- [ ] 已核对 Roo Code 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect… 与 Roo Code（VS Code 编码代理扩展 · Roo… 实际版本一致（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- [ ] 已为默认逐步批准文件修改与命令；可配置 Auto-approve… 准备失败注入或反例检查（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）

## 延伸阅读（D04-deepen-045）

- 基础页：[r04-045-tool-09-team-cost.md](r04-045-tool-09-team-cost.md)
- 同模块关联：[r04-deepen-054-tool-11-hooks-gates-config-conflict.md](r04-deepen-054-tool-11-hooks-gates-config-conflict.md)（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）

## 来源与核验日期（D04-deepen-045）

以下来源用于「深化：Roo Code 团队策略成本与退出实战拆分与验收…」口径核对（记录 D04-deepen-045），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- Roo Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-045）（补充：见「深化：Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例——沙箱逃逸检查」）

---

**上一篇**：[在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战—](./r04-deepen-044-tool-09-hooks-gates-multifile-conflict.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练](./r04-deepen-046-tool-10-config-rule-migration-drill.md)
