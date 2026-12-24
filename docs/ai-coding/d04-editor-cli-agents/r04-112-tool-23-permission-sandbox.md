---
title: "权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环"
description: "围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务电机编码器与速（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "motor-encoder"]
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

# 权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环

本页从工程落地角度拆解「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」，把「围绕 Neovim AI 插件（avante.nvim / CodeCompanion）…」转成可执行的输入、动作、产物与证据，覆盖 Neovim AI 插件（avante.nvim / CodeCompanion）…。本页记录 D04-new-112：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位…」，核验日期 2026-12-16。

## 事实速查表：权限审批与沙箱实战手册：Neovim…（D04-new-112）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim 编辑器的 AI 插件生态 · 社区开源… · 记录 D04-new-112 |
| 主题焦点 | 围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱… · 记录 D04-new-112 |
| 关键参数/锚点 | 版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion…；计费口径：插件开源免费（Apache-2.0/MIT… · 记录 D04-new-112 |
| 寄存器/事实/环境 | 许可：开源插件生态，许可证随插件仓库；无统一商业订阅。；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。；上下文：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算… · 记录 D04-new-112 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-112 |
| 验收指标 | 逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… · 记录 D04-new-112 |
| 适用版本/核验日期 | 2026-12 社区当前稳定提交；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-112 |

## 本页事实清单（D04-new-112）

- **事实 1：** 工具身份：Neovim AI 插件（avante.nvim / CodeCompanion） 属于Neovim 编辑器的 AI 插件生态，厂商社区开源，适用版本 2026-12 社区当前稳定提交（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- **事实 2：** 计费事实：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- **事实 3：** 许可事实：开源插件生态，许可证随插件仓库；无统一商业订阅（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- **事实 4：** 数据条款：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- **事实 5：** 上下文限制：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算，避免整文件倾倒（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- **事实 6：** 平台与模型：Neovim 0.9+（版本随插件要求）；支持 OpenAI、Anthropic、Gemini、Ollama、OpenRouter、Bedrock 等 provider（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- **事实 7：** 命令示例：`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion：:CodeCompanionChat…`（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- **事实 8：** 权限与沙箱：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- **事实 9：** 补充配置事实：适合键盘流与远程终端；avante 支持 RAG/工具调用，CodeCompanion 支持 adapter 与 inline 变换；配置纳入 dotfiles 版本管理；场景电机编码器与速度环：STM32G4 TIM2_CCMR/CCER/CNT/ARR 编码器模式；ESP32-S3 PCNT 计数与限值；RP2040 PIO…（D04-new-112）
- **事实 10：** 官方来源：avante.nvim https://github.com/yetone/avante.nvim；核验日期 2026-12-16（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）

## 场景拆解与适用边界：权限审批与沙箱实战手册：Neovim…（D04-new-112）

面对「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim /…」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 Neovim AI 插件（avante.nvim / CodeCompanion）…」展开。

若要把本页 tool-23-permission-sandbox 迁移到新芯片、新 SDK 或新工具版本，先重跑 git diff --check && idf.py set-target esp32s3… 与关键边界样例，确认编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认… 与插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选…… 的检查仍然有效，再更新来源日期与适用版本（D04-new-112）。

页面 D04-new-112 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 831/4095、Vref 3300 mV → 669 mV；周期 1927 tick、占空比 221‰ → 比较值 426；327 mA 经 37 mΩ 检流 → 120 mV；输入 3227 token、输出 627 token 按 0.30/1.20 美元每百万 token 估算 \$0.00172。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）。

## 实践要点速览（D04-new-112）

1. **范围与完成定义。** 「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim /…」的第一项约束是写清目标与禁止项：只围绕围绕 Neovim AI 插件（avante.nvim / CodeCompanion）… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-new-112 的对象为 Neovim AI 插件（avante.nvim / CodeCompanion）…，范围为 Neovim AI 插件（avante.nvim / CodeCompanion）…。
2. **输入证据与上下文。** 上下文从 avante.nvim 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与围绕 Neovim AI 插件（avante.nvim / CodeCompanion）… 直接相关的行号窗口（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）。本页输入标识 tool-23-permission-sandbox，来源锚点 avante.nvim，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat…；寄存器/配置项按许可：开源插件生态，许可证随插件仓库；无统一商业订阅（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）。；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）。核验口径 D04-new-112：参数版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat…；手册依据 2026-12 社区当前稳定提交；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 记录基线，再实施与围绕 Neovim AI 插件（avante.nvim / CodeCompanion）… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-new-112：基线命令 avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-112），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据。通过标准（D04-new-112）：逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）。
6. **失败模式与纠偏。** 最常见失误是把编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认… 当成小问题跳过，结果在 Neovim AI 插件（avante.nvim / CodeCompanion）… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）。反例记录（D04-new-112）：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…；次级风险插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选……（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim /…」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-112）：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API……；成本口径计费口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）…；按任务记录调用量、返工与人工复核工时…（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）。
8. **归档复查与迁移。** 交付后写清「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim /…」的适用边界、围绕 Neovim AI 插件（avante.nvim / CodeCompanion）… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-new-112）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 社区当前稳定提交；核验日期：2026-12-16（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）。

### 权限审批与沙箱实战实操示例：Neovim AI 插件（avante.nvim…（D04-new-112）

```bash
# 记录 D04-new-112｜工具：Neovim AI 插件（avante.nvim / CodeCompanion）｜适用版本：2026-12 社区当前稳定提交
# 1) 只读确认版本与当前生效配置层级
avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit
# 2) 记录权限/沙箱事实：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-112-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-112.log
# 官方来源：https://github.com/yetone/avante.nvim（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-112）

| 维度 | 「权限审批与沙箱实战手册：Neovim AI 插件…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim… | 适用版本 2026-12 社区当前稳定提交；记录 D04-new-112 |
| 权限与审批 | 编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。| 审批/配置/日志证据 |
| 成本与配额 | 插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（权限审批与沙箱实战手册：Neovim AI…） | 迁移清单与回滚提交 |

## 证据与判定表：权限审批与沙箱实战手册：Neovim…（D04-new-112）

| 检查维度 | 「权限审批与沙箱实战手册：Neovim AI 插件…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-112） |
| 事实来源 | 是否标注 avante.nvim 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-112） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-112） |
| 风险样例 | 是否覆盖编辑提案以 diff 缓冲展示，需用户接受后才写入… | 反例、日志或测试用例 | 记录 D04-new-112 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-112 |

## 反例与修正（D04-new-112）

1. **误区（D04-new-112）：** 在「权限审批与沙箱实战手册：Neovim AI 插件…」中把「围绕 Neovim AI 插件（avante.nvim /…」当口号，没有写成可执行验收标准（D04-new-112）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Neovim AI 插件（avante.nvim /…，留档输出与未覆盖边界。
2. **误区（D04-new-112）：** 处理「权限审批与沙箱实战手册：Neovim AI 插件…」时忽略编辑提案以 diff 缓冲展示，需用户接受后才写入… 的触发条件，只按顺利路径测试（D04-new-112）；**纠正：** 为 D04-new-112 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-112）：** 撰写「权限审批与沙箱实战手册：Neovim AI 插件…」时引用未标版本的二手资料或模型自造参数，替代 avante.nvim（D04-new-112）；**纠正：** 回到 D04-new-112 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-112）：** 推进「权限审批与沙箱实战手册：Neovim AI 插件…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-112）；**纠正：** 对 D04-new-112 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-112）：** 交付「权限审批与沙箱实战手册：Neovim AI 插件…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-112）；**纠正：** 为 D04-new-112 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-new-112）

- [ ] 已写明「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim /…」的范围、禁止项与完成定义（D04-new-112）
- [ ] 已核对 avante.nvim 的版本/章节并记录核验日期 2026-12-16（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- [ ] 已确认关键参数版本：2026-12 社区当前稳定提交；命令：avante.nvim… 与 Neovim AI 插件（avante.nvim /… 实际版本一致（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- [ ] 已为编辑提案以 diff 缓冲展示，需用户接受后才写入… 准备失败注入或反例检查（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）

## 相关页面（D04-new-112）

- 同模块关联：[r04-029-tool-06-hooks-gates.md](r04-029-tool-06-hooks-gates.md)（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）

## 来源与核验日期（D04-new-112）

以下来源用于「权限审批与沙箱实战手册：Neovim AI 插件…」口径核对（记录 D04-new-112），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- avante.nvim：[https://github.com/yetone/avante.nvim](https://github.com/yetone/avante.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-112）
- CodeCompanion.nvim：[https://github.com/olimorris/codecompanion.nvim](https://github.com/olimorris/codecompanion.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-112）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-112）（补充：见「权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompanion） × 电机编码器与速度环」）

---

**上一篇**：[Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文](./r04-111-tool-23-config-rule.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Neovim AI 插件（avante.nvim / CodeCompanion） 配置实录：非](./r04-113-tool-23-noninteractive-multifile.md)
