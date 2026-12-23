---
title: "Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例"
description: "围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 的团队策略成本与退出实战（试用评分卡、席位/用量成本、数据条款、审批与迁移退出）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 DA（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "avante.nvim · https://github.com/yetone/avante.nvim · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CodeCompanion.nvim · https://github.com/olimorris/codecompanion.nvim · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例

本页从工程落地角度拆解「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」，把「围绕 Neovim AI 插件（avante.nvim / CodeCompanion）…」转成可执行的输入、动作、产物与证据，覆盖 Neovim AI 插件（avante.nvim / CodeCompanion）…。本页记录 D04-new-115：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位…」，核验日期 2026-12-16。

## 场景锚点与输入事实：Neovim AI 插件…（D04-new-115）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim 编辑器的 AI 插件生态 · 社区开源… · 记录 D04-new-115 |
| 主题焦点 | 围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 的团队策略成本与退出实战（试用评分卡、席位/用量成本、数据条款、审批与迁移退出）：真实版本配置、命令、权限边界、沙箱… · 记录 D04-new-115 |
| 关键参数/锚点 | 版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion…；计费口径：插件开源免费（Apache-2.0/MIT… · 记录 D04-new-115 |
| 寄存器/事实/环境 | 许可：开源插件生态，许可证随插件仓库；无统一商业订阅。；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。；上下文：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算… · 记录 D04-new-115 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-115 |
| 验收指标 | 逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… · 记录 D04-new-115 |
| 适用版本/核验日期 | 2026-12 社区当前稳定提交；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-115 |

## 具体事实（10 项）（D04-new-115）

- **事实 1：** 工具身份：Neovim AI 插件（avante.nvim / CodeCompanion） 属于Neovim 编辑器的 AI 插件生态，厂商社区开源，适用版本 2026-12 社区当前稳定提交（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- **事实 2：** 计费事实：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- **事实 3：** 许可事实：开源插件生态，许可证随插件仓库；无统一商业订阅（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- **事实 4：** 数据条款：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- **事实 5：** 上下文限制：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算，避免整文件倾倒（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- **事实 6：** 平台与模型：Neovim 0.9+（版本随插件要求）；支持 OpenAI、Anthropic、Gemini、Ollama、OpenRouter、Bedrock 等 provider（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- **事实 7：** 命令示例：`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion：:CodeCompanionChat…`（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- **事实 8：** 权限与沙箱：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- **事实 9：** 补充配置事实：适合键盘流与远程终端；avante 支持 RAG/工具调用，CodeCompanion 支持 adapter 与 inline 变换；配置纳入 dotfiles 版本管理；场景 DAC 波形与滤波输出：STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR（D04-new-115）
- **事实 10：** 官方来源：avante.nvim https://github.com/yetone/avante.nvim；核验日期 2026-12-16（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）

## 场景拆解与适用边界：Neovim AI 插件…（D04-new-115）

这是一页可以照着执行的「Neovim AI 插件（avante.nvim / CodeCompanion）…」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

团队复用时，把 tool-23-team-cost 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…、插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选…… 与成本口径计费口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）…；按任务记录调用量、返工与人工复核工时…，避免同类问题在 Neovim AI 插件（avante.nvim / CodeCompanion… 上重复出现。

对 tool-23-team-cost 的后续维护：关注 avante.nvim 的版本更新与条款变化，定期检查编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-new-115）。

## 关键要点（8 条）（D04-new-115）

1. **范围与完成定义。** 「Neovim AI 插件（avante.nvim / CodeCompanion）…」的第一项约束是写清目标与禁止项：只围绕围绕 Neovim AI 插件（avante.nvim / CodeCompanion）… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-new-115 的对象为 Neovim AI 插件（avante.nvim / CodeCompanion）…，范围为 Neovim AI 插件（avante.nvim / CodeCompanion）…。
2. **输入证据与上下文。** 为「Neovim AI 插件（avante.nvim / CodeCompanion）…」准备证据索引时，先列 avante.nvim 的版本/章节/日期与本地仓库路径，再把版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-23-team-cost，来源锚点 avante.nvim，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 社区当前稳定提交；核验日期：2026-12-16），再引用许可：开源插件生态，许可证随插件仓库；无统一商业订阅（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）。；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认… 与版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）。核验口径 D04-new-115：参数版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat…；手册依据 2026-12 社区当前稳定提交；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）。步骤记录 D04-new-115：基线命令 avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「Neovim AI 插件（avante.nvim / CodeCompanion）…」的通过标准不是“能跑”，而是逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）。通过标准（D04-new-115）：逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）。
6. **失败模式与纠偏。** 「Neovim AI 插件（avante.nvim / CodeCompanion）…」的风险清单至少包含编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D04-new-115）：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…；次级风险插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选……（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「Neovim AI 插件（avante.nvim / CodeCompanion）…」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-115）：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API……；成本口径计费口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）…；按任务记录调用量、返工与人工复核工时…（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 Neovim AI 插件（avante.nvim / CodeCompanion） 事实卡九项字段（价格/许可/数据/限制/平台… 未退化后再切换并保留回滚路径。复查安排（D04-new-115）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 社区当前稳定提交；核验日期：2026-12-16（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）。

### 团队策略成本与退出实战实操示例：Neovim AI 插件（avante.nvim…（D04-new-115）

```bash
# 记录 D04-new-115｜工具：Neovim AI 插件（avante.nvim / CodeCompanion）｜适用版本：2026-12 社区当前稳定提交
# 1) 版本与官方来源核对
avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit
# 2) 试用评分卡（每项 1–5 分）：团队策略成本与退出实战
#    数据条款：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。
#    价格口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担。
#    权限边界：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。
# 3) 在 DAC 波形与滤波输出 样例仓库跑一次固定任务，记录耗时与 token 预算
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-115.log
# 4) 退出迁移：导出规则文件、命令别名与审批策略，并在替代工具复跑同一测试
# 官方来源：https://github.com/yetone/avante.nvim（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-115）

| 维度 | 「Neovim AI 插件（avante.nvim…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim… | 适用版本 2026-12 社区当前稳定提交；记录 D04-new-115 |
| 权限与审批 | 编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。| 审批/配置/日志证据 |
| 成本与配额 | 插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（Neovim AI 插件（avante.nv…） | 迁移清单与回滚提交 |

## 核对矩阵：Neovim AI 插件…（D04-new-115）

| 检查维度 | 「Neovim AI 插件（avante.nvim /…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-115） |
| 事实来源 | 是否标注 avante.nvim 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-115） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-115） |
| 风险样例 | 是否覆盖编辑提案以 diff 缓冲展示，需用户接受后才写入… | 反例、日志或测试用例 | 记录 D04-new-115 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-115 |

## 反模式提醒（D04-new-115）

1. **误区（D04-new-115）：** 在「Neovim AI 插件（avante.nvim /…」中把「围绕 Neovim AI 插件（avante.nvim /…」当口号，没有写成可执行验收标准（D04-new-115）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Neovim AI 插件（avante.nvim /…，留档输出与未覆盖边界（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）。
2. **误区（D04-new-115）：** 处理「Neovim AI 插件（avante.nvim /…」时忽略编辑提案以 diff 缓冲展示，需用户接受后才写入… 的触发条件，只按顺利路径测试（D04-new-115）；**纠正：** 为 D04-new-115 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-115）：** 撰写「Neovim AI 插件（avante.nvim /…」时引用未标版本的二手资料或模型自造参数，替代 avante.nvim（D04-new-115）；**纠正：** 回到 D04-new-115 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-115）：** 推进「Neovim AI 插件（avante.nvim /…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-115）；**纠正：** 对 D04-new-115 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-115）：** 交付「Neovim AI 插件（avante.nvim /…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-115）；**纠正：** 为 D04-new-115 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D04-new-115）

- [ ] 已写明「Neovim AI 插件（avante.nvim /…」的范围、禁止项与完成定义（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- [ ] 已核对 avante.nvim 的版本/章节并记录核验日期 2026-12-16（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- [ ] 已确认关键参数版本：2026-12 社区当前稳定提交；命令：avante.nvim… 与 Neovim AI 插件（avante.nvim /… 实际版本一致（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- [ ] 已为编辑提案以 diff 缓冲展示，需用户接受后才写入… 准备失败注入或反例检查（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）

## 延伸阅读（D04-new-115）

- 同模块关联：[r04-038-tool-08-noninteractive-multifile.md](r04-038-tool-08-noninteractive-multifile.md)（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）

## 来源与核验日期（D04-new-115）

以下来源用于「Neovim AI 插件（avante.nvim /…」口径核对（记录 D04-new-115），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）。

- avante.nvim：[https://github.com/yetone/avante.nvim](https://github.com/yetone/avante.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-115）
- CodeCompanion.nvim：[https://github.com/olimorris/codecompanion.nvim](https://github.com/olimorris/codecompanion.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-115）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-115）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 团队策略成本与退出实战拆分与验收：DAC 波形案例」）

---

**上一篇**：[在过流/过温保护状态机任务中核验 Neovim AI 插件（avante.nvim / Code](./r04-114-tool-23-hooks-gates.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Claude Code 配置与规则文件实战：ADC 采样校准项目落地——权限边界实测复盘](./r04-deepen-001-tool-01-config-rule-perm-audit.md)
