---
title: "深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核"
description: "团队培训考核：围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 在锂电池充电与保护任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r04-024-tool-24-plugin-ext.md"
fact_card: true
sources:
  - "avante.nvim · https://github.com/yetone/avante.nvim · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CodeCompanion.nvim · https://github.com/olimorris/codecompanion.nvim · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核

把「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D01-deepen-024：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：面向嵌入式硬件团队的…（D01-deepen-024）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim 编辑器的 AI 插件生态 · 社区开源… · 记录 D01-deepen-024 |
| 主题焦点 | 团队培训考核：围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 在锂电池充电与保护任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录 · 记录 D01-deepen-024 |
| 关键参数/锚点 | 版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion…；计费口径：插件开源免费（Apache-2.0/MIT… · 记录 D01-deepen-024 |
| 寄存器/事实/环境 | 许可：开源插件生态，许可证随插件仓库；无统一商业订阅。；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。；上下文：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算… · 记录 D01-deepen-024 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-deepen-024 |
| 验收指标 | 逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… · 记录 D01-deepen-024 |
| 适用版本/核验日期 | 2026-12 社区当前稳定提交；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-deepen-024 |

## 事实与参数记录（D01-deepen-024）

- **事实 1：** 工具身份：Neovim AI 插件（avante.nvim / CodeCompanion） 属于Neovim 编辑器的 AI 插件生态，厂商社区开源，适用版本 2026-12 社区当前稳定提交（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- **事实 2：** 计费事实：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- **事实 3：** 许可事实：开源插件生态，许可证随插件仓库；无统一商业订阅（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- **事实 4：** 数据条款：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- **事实 5：** 上下文限制：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算，避免整文件倾倒（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- **事实 6：** 平台与模型：Neovim 0.9+（版本随插件要求）；支持 OpenAI、Anthropic、Gemini、Ollama、OpenRouter、Bedrock 等 provider（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- **事实 7：** 命令示例：`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion：:CodeCompanionChat…`（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- **事实 8：** 权限与沙箱：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- **事实 9：** 补充配置事实：适合键盘流与远程终端；avante 支持 RAG/工具调用，CodeCompanion 支持 adapter 与 inline 变换；配置纳入 dotfiles 版本管理；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- **事实 10：** 官方来源：avante.nvim https://github.com/yetone/avante.nvim；核验日期 2026-12-16（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）

## 场景拆解与适用边界：深化：面向嵌入式硬件团队的…（D01-deepen-024）

本页从工程落地角度拆解「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim /…」，把「团队培训考核：围绕 Neovim AI 插件（avante.nvim /…」转成可执行的输入、动作、产物与证据，覆盖 Neovim AI 插件（avante.nvim / CodeCompanion…。

记录 D01-deepen-024 的成本与权限边界：计费口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）…；按任务记录调用量、返工与人工复核工时…；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

记录 D01-deepen-024 的复核提示：把 avante.nvim 的章节号、本地命令输出与失败样本放进同一证据目录；涉及团队培训考核：围绕 Neovim AI 插件（avante.nvim /… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-24-plugin-ext-training-exam。

## 操作要点（8 条）（D01-deepen-024）

1. **范围与完成定义。** 在「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim /…」开始前固定范围：对象是 Neovim AI 插件（avante.nvim / CodeCompanion）…，验收以「逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可…」为唯一完成定义，超出部分记录到后续清单。记录 D01-deepen-024 的对象为 Neovim AI 插件（avante.nvim / CodeCompanion）…，范围为 Neovim AI 插件（avante.nvim / CodeCompanion）…。
2. **输入证据与上下文。** 上下文从 avante.nvim 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与团队培训考核：围绕 Neovim AI 插件（avante.nvim /… 直接相关的行号窗口。本页输入标识 tool-24-plugin-ext-training-exam，来源锚点 avante.nvim，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 社区当前稳定提交；核验日期：2026-12-16），再引用许可：开源插件生态，许可证随插件仓库；无统一商业订阅（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）。；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认… 与版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）。核验口径 D01-deepen-024：参数版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat…；手册依据 2026-12 社区当前稳定提交；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim /…」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D01-deepen-024：基线命令 avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 Neovim AI 插件（avante.nvim / CodeCompanion） 事实卡九项字段（价格/许可/数据/限制/平台…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期。通过标准（D01-deepen-024）：逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）。
6. **失败模式与纠偏。** 重点检查编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认… 与插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例。反例记录（D01-deepen-024）：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…；次级风险插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选……（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim /…」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D01-deepen-024）：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API……；成本口径计费口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）。复查安排（D01-deepen-024）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 社区当前稳定提交；核验日期：2026-12-16（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）。

### 选型核验命令：Neovim AI 插件（avante.nvim…（D01-deepen-024）

```bash
# 记录 D01-deepen-024｜工具：Neovim AI 插件（avante.nvim / CodeCompanion）｜适用版本：2026-12 社区当前稳定提交
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担。
#    许可：开源插件生态，许可证随插件仓库；无统一商业订阅。
#    数据：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。
# 3) 在 锂电池充电与保护 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-deepen-024.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://github.com/yetone/avante.nvim
```

### 选型判定矩阵（D01-deepen-024）

| 维度 | 「深化：面向嵌入式硬件团队的 Neovim AI…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim… | 适用版本 2026-12 社区当前稳定提交；记录 D01-deepen-024 |
| 权限与审批 | 编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。| 审批/配置/日志证据 |
| 成本与配额 | 插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：面向嵌入式硬件团队的 Neovim…） | 迁移清单与回滚提交 |

## 记录与判定表：深化：面向嵌入式硬件团队的…（D01-deepen-024）

| 检查维度 | 「深化：面向嵌入式硬件团队的 Neovim AI 插件…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-deepen-024） |
| 事实来源 | 是否标注 avante.nvim 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-deepen-024） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-deepen-024） |
| 风险样例 | 是否覆盖编辑提案以 diff 缓冲展示，需用户接受后才写入… | 反例、日志或测试用例 | 记录 D01-deepen-024 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-deepen-024 |

## 失败样例（D01-deepen-024）

1. **误区（D01-deepen-024）：** 在「深化：面向嵌入式硬件团队的 Neovim AI 插件…」中把「团队培训考核：围绕 Neovim AI 插件（avante.nvim /…」当口号，没有写成可执行验收标准（D01-deepen-024）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 Neovim AI 插件（avante.nvim /…，留档输出与未覆盖边界。
2. **误区（D01-deepen-024）：** 处理「深化：面向嵌入式硬件团队的 Neovim AI 插件…」时忽略编辑提案以 diff 缓冲展示，需用户接受后才写入… 的触发条件，只按顺利路径测试（D01-deepen-024）；**纠正：** 为 D01-deepen-024 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-deepen-024）：** 撰写「深化：面向嵌入式硬件团队的 Neovim AI 插件…」时引用未标版本的二手资料或模型自造参数，替代 avante.nvim（D01-deepen-024）；**纠正：** 回到 D01-deepen-024 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-deepen-024）：** 推进「深化：面向嵌入式硬件团队的 Neovim AI 插件…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-deepen-024）；**纠正：** 对 D01-deepen-024 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-deepen-024）：** 交付「深化：面向嵌入式硬件团队的 Neovim AI 插件…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-deepen-024）；**纠正：** 为 D01-deepen-024 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D01-deepen-024）

- [ ] 已写明「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim…」的范围、禁止项与完成定义（D01-deepen-024）
- [ ] 已核对 avante.nvim 的版本/章节并记录核验日期 2026-12-16（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- [ ] 已确认关键参数版本：2026-12 社区当前稳定提交；命令：avante.nvim… 与 Neovim AI 插件（avante.nvim /… 实际版本一致（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- [ ] 已为编辑提案以 diff 缓冲展示，需用户接受后才写入… 准备失败注入或反例检查（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）

## 相关条目（D01-deepen-024）

- 基础页：[r04-024-tool-24-plugin-ext.md](r04-024-tool-24-plugin-ext.md)
- 同模块关联：[r04-deepen-020-tool-20-license-compat-cn-terminology.md](r04-deepen-020-tool-20-license-compat-cn-terminology.md)（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）

## 来源与核验日期（D01-deepen-024）

以下来源用于「深化：面向嵌入式硬件团队的 Neovim AI 插件…」口径核对（记录 D01-deepen-024），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- avante.nvim：[https://github.com/yetone/avante.nvim](https://github.com/yetone/avante.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-024）
- CodeCompanion.nvim：[https://github.com/olimorris/codecompanion.nvim](https://github.com/olimorris/codecompanion.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-024）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-024）（补充：见「深化：面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCompanion） 插件生态与扩展点核对——团队培训考核」）

---

**上一篇**：[Zed 版本升级与行为变化评估：模拟与电源项目选型——成本异常处置](./r04-deepen-023-tool-23-version-change-cost-anomaly.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核](./r04-deepen-025-tool-35-platform-compat-source-recheck.md)
