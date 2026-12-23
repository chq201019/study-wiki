---
title: "Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地"
description: "围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务电量计与电池均衡任（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "bms-gauge"]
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

# Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地

「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」不假设读者已记住手册细节，因此把对象 Neovim AI 插件（avante.nvim / CodeCompanion）… 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D04-new-111：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：Neovim AI 插件…（D04-new-111）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim 编辑器的 AI 插件生态 · 社区开源… · 记录 D04-new-111 |
| 主题焦点 | 围绕 Neovim AI 插件（avante.nvim / CodeCompanion） 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证… · 记录 D04-new-111 |
| 关键参数/锚点 | 版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion…；计费口径：插件开源免费（Apache-2.0/MIT… · 记录 D04-new-111 |
| 寄存器/事实/环境 | 许可：开源插件生态，许可证随插件仓库；无统一商业订阅。；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。；上下文：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算… · 记录 D04-new-111 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-111 |
| 验收指标 | 逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… · 记录 D04-new-111 |
| 适用版本/核验日期 | 2026-12 社区当前稳定提交；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-111 |

## 数据与来源事实（D04-new-111）

- **事实 1：** 工具身份：Neovim AI 插件（avante.nvim / CodeCompanion） 属于Neovim 编辑器的 AI 插件生态，厂商社区开源，适用版本 2026-12 社区当前稳定提交（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- **事实 2：** 计费事实：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- **事实 3：** 许可事实：开源插件生态，许可证随插件仓库；无统一商业订阅（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- **事实 4：** 数据条款：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- **事实 5：** 上下文限制：上下文由当前 buffer、选择区、文件树引用与 LSP 诊断组成；需手动控制 @ 引用与 token 预算，避免整文件倾倒（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- **事实 6：** 平台与模型：Neovim 0.9+（版本随插件要求）；支持 OpenAI、Anthropic、Gemini、Ollama、OpenRouter、Bedrock 等 provider（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- **事实 7：** 命令示例：`avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit；CodeCompanion：:CodeCompanionChat…`（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- **事实 8：** 权限与沙箱：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- **事实 9：** 补充配置事实：适合键盘流与远程终端；avante 支持 RAG/工具调用，CodeCompanion 支持 adapter 与 inline 变换；配置纳入 dotfiles 版本管理；场景电量计与电池均衡：SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道（D04-new-111）
- **事实 10：** 官方来源：avante.nvim https://github.com/yetone/avante.nvim；核验日期 2026-12-16（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）

## 场景拆解与适用边界：Neovim AI 插件…（D04-new-111）

把「Neovim AI 插件（avante.nvim / CodeCompanion）…」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

记录 D04-new-111 的成本与权限边界：计费口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）…；按任务记录调用量、返工与人工复核工时…；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

对 tool-23-config-rule 的后续维护：关注 avante.nvim 的版本更新与条款变化，定期检查编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-new-111）。

## 方法要点（8 条）（D04-new-111）

1. **范围与完成定义。** 处理「Neovim AI 插件（avante.nvim / CodeCompanion）…」时先把完成定义落成可执行条件：逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可…；改动范围限定在 Neovim AI 插件（avante.nvim / CodeCompanion）…，不顺手重构无关模块。记录 D04-new-111 的对象为 Neovim AI 插件（avante.nvim / CodeCompanion）…，范围为 Neovim AI 插件（avante.nvim / CodeCompanion）…。
2. **输入证据与上下文。** 上下文从 avante.nvim 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与围绕 Neovim AI 插件（avante.nvim / CodeCompanion）… 直接相关的行号窗口（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）。本页输入标识 tool-23-config-rule，来源锚点 avante.nvim，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：开源插件生态，许可证随插件仓库；无统一商业订阅（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）。；权限：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认… 核对复位值与写后读回（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）。核验口径 D04-new-111：参数版本：2026-12 社区当前稳定提交；命令：avante.nvim：:AvanteAsk、:AvanteChat…；手册依据 2026-12 社区当前稳定提交；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现。步骤记录 D04-new-111：基线命令 avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「Neovim AI 插件（avante.nvim / CodeCompanion）…」的通过标准不是“能跑”，而是逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）。通过标准（D04-new-111）：逐项核对 Neovim AI 插件（avante.nvim / CodeCompanion） 的价格档位、许可…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）。
6. **失败模式与纠偏。** 最常见失误是把编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认… 当成小问题跳过，结果在 Neovim AI 插件（avante.nvim / CodeCompanion）… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）。反例记录（D04-new-111）：编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认…；次级风险插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选……（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）。边界记录（D04-new-111）：插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API……；成本口径计费口径：插件开源免费（Apache-2.0/MIT 等以各自仓库为准）…；按任务记录调用量、返工与人工复核工时…（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）。
8. **归档复查与迁移。** 交付后写清「Neovim AI 插件（avante.nvim / CodeCompanion）…」的适用边界、围绕 Neovim AI 插件（avante.nvim / CodeCompanion）… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-new-111）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 社区当前稳定提交；核验日期：2026-12-16（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）。

### 配置与规则文件实战实操示例：Neovim AI 插件（avante.nvim…（D04-new-111）

```bash
# 记录 D04-new-111｜工具：Neovim AI 插件（avante.nvim / CodeCompanion）｜适用版本：2026-12 社区当前稳定提交
# 1) 只读确认版本与配置生效层级
avante.nvim：:AvanteAsk、:AvanteChat、:AvanteEdit
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## 电量计与电池均衡 任务规则（D04-new-111）
- 先读规格与官方手册：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档…
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：适合键盘流与远程终端；avante 支持 RAG/工具调用，CodeCompanion 支持 adapter 与 inline 变换；配置纳入 dotfiles 版本管理。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-111.log
# 官方来源：https://github.com/yetone/avante.nvim（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-111）

| 维度 | 「Neovim AI 插件（avante.nvim…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Neovim AI 插件（avante.nvim / CodeCompanion）（Neovim… | 适用版本 2026-12 社区当前稳定提交；记录 D04-new-111 |
| 权限与审批 | 编辑提案以 diff 缓冲展示，需用户接受后才写入；终端工具调用默认禁用或需确认；可限制允许的工具与工作目录。| 审批/配置/日志证据 |
| 成本与配额 | 插件开源免费（Apache-2.0/MIT 等以各自仓库为准）；模型费用由用户配置的 API key 或本地模型承担。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 插件将请求发往用户配置的 provider；Neovim 本身不做云端存储，数据条款取决于所选 API 或本地模型。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（Neovim AI 插件（avante.nv…） | 迁移清单与回滚提交 |

## 风险与证据矩阵：Neovim AI 插件…（D04-new-111）

| 检查维度 | 「Neovim AI 插件（avante.nvim /…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-111） |
| 事实来源 | 是否标注 avante.nvim 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-111） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-111） |
| 风险样例 | 是否覆盖编辑提案以 diff 缓冲展示，需用户接受后才写入… | 反例、日志或测试用例 | 记录 D04-new-111 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-111 |

## 失败样例（D04-new-111）

1. **误区（D04-new-111）：** 在「Neovim AI 插件（avante.nvim /…」中把「围绕 Neovim AI 插件（avante.nvim /…」当口号，没有写成可执行验收标准（D04-new-111）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Neovim AI 插件（avante.nvim /…，留档输出与未覆盖边界（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）。
2. **误区（D04-new-111）：** 处理「Neovim AI 插件（avante.nvim /…」时忽略编辑提案以 diff 缓冲展示，需用户接受后才写入… 的触发条件，只按顺利路径测试（D04-new-111）；**纠正：** 为 D04-new-111 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-111）：** 撰写「Neovim AI 插件（avante.nvim /…」时引用未标版本的二手资料或模型自造参数，替代 avante.nvim（D04-new-111）；**纠正：** 回到 D04-new-111 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-111）：** 推进「Neovim AI 插件（avante.nvim /…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-111）；**纠正：** 对 D04-new-111 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-111）：** 交付「Neovim AI 插件（avante.nvim /…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-111）；**纠正：** 为 D04-new-111 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D04-new-111）

- [ ] 已写明「Neovim AI 插件（avante.nvim /…」的范围、禁止项与完成定义（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已核对 avante.nvim 的版本/章节并记录核验日期 2026-12-16（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已确认关键参数版本：2026-12 社区当前稳定提交；命令：avante.nvim… 与 Neovim AI 插件（avante.nvim /… 实际版本一致（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已为编辑提案以 diff 缓冲展示，需用户接受后才写入… 准备失败注入或反例检查（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）

## 关联阅读（D04-new-111）

- 同模块关联：[r04-026-tool-06-config-rule.md](r04-026-tool-06-config-rule.md)（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）

## 来源与核验日期（D04-new-111）

以下来源用于「Neovim AI 插件（avante.nvim /…」口径核对（记录 D04-new-111），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）。

- avante.nvim：[https://github.com/yetone/avante.nvim](https://github.com/yetone/avante.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-111）
- CodeCompanion.nvim：[https://github.com/olimorris/codecompanion.nvim](https://github.com/olimorris/codecompanion.nvim)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-111）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-111）（补充：见「Neovim AI 插件（avante.nvim / CodeCompanion） 配置与规则文件实战：电量计均衡项目落地」）

---

**上一篇**：[Zed 团队策略成本与退出实战拆分与验收：模拟前端案例](./r04-110-tool-22-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：Neovim AI 插件（avante.nvim / CodeCompa](./r04-112-tool-23-permission-sandbox.md)
