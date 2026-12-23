---
title: "GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地"
description: "围绕 GitHub Copilot CLI 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 DAC 波形与滤波输出任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Copilot CLI 文档 · https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 定价 · https://github.com/features/copilot/plans · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地

「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」不假设读者已记住手册细节，因此把对象 GitHub Copilot CLI（终端编码代理 · GitHub） 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D04-new-021：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令…」，核验日期 2026-12-16。

## 输入与约束锚点：GitHub Copilot CLI…（D04-new-021）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot CLI（终端编码代理 · GitHub） · 记录 D04-new-021 |
| 主题焦点 | 围绕 GitHub Copilot CLI 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 DAC 波形与滤波输出任务 · 记录 D04-new-021 |
| 关键参数/锚点 | 版本：2026-12 当前公开版；命令：copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；/login 登录。；计费口径：随 Copilot Pro… · 记录 D04-new-021 |
| 寄存器/事实/环境 | 许可：专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发。；权限：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用…；上下文：上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用… · 记录 D04-new-021 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-021 |
| 验收指标 | 逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-021） · 记录 D04-new-021 |
| 适用版本/核验日期 | 2026-12 当前公开版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-021 |

## 事实与参数记录（D04-new-021）

- **事实 1：** 工具身份：GitHub Copilot CLI 属于终端编码代理，厂商 GitHub，适用版本 2026-12 当前公开版（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- **事实 2：** 计费事实：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- **事实 3：** 许可事实：专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- **事实 4：** 数据条款：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- **事实 5：** 上下文限制：上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用，具体窗口随所选模型变化（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；需要 GitHub 账户或令牌认证，可接入 MCP 工具（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- **事实 7：** 命令示例：`copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；/login 登录`（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- **事实 8：** 权限与沙箱：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool 控制…（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- **事实 9：** 补充配置事实：支持 AGENTS.md/自定义指令、MCP 服务器与 --allow-tool 'shell(git:*)' 细粒度授权；CLI 与 IDE Copilot 共享账户策略；场景 DAC 波形与滤波输出：STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- **事实 10：** 官方来源：Copilot CLI 文档 https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli；核验日期 2026-12-16（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）

## 场景拆解与适用边界：GitHub Copilot CLI…（D04-new-021）

把「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）。对 GitHub Copilot CLI（终端编码代理 · GitHub） 而言，特别要检查默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险）… 与遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型…… 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D04-new-021）。

记录 D04-new-021 的复核提示：把 Copilot CLI 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及围绕 GitHub Copilot CLI 的配置与规则文件实战（安装、项目规则文件… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-05-config-rule。

## 操作要点（8 条）（D04-new-021）

1. **范围与完成定义。** 面向「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」，先签任务卡再动手：完成条件为逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…，禁止修改与 GitHub Copilot CLI 的配置与规则文件实战与 DAC 波形与滤波输出… 无关的文件、配置与依赖。记录 D04-new-021 的对象为 GitHub Copilot CLI（终端编码代理 · GitHub），范围为 GitHub Copilot CLI 的配置与规则文件实战与 DAC 波形与滤波输出…。
2. **输入证据与上下文。** 为「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」准备证据索引时，先列 Copilot CLI 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前公开版；命令：copilot --version；copilot -p "修复 lint"；… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-05-config-rule，来源锚点 Copilot CLI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前公开版；命令：copilot --version；copilot -p "修复 lint"；… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）。；权限：默认对写文件与执行命令请求确认… 核对复位值与写后读回（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）。核验口径 D04-new-021：参数版本：2026-12 当前公开版；命令：copilot --version；copilot -p "修复 lint"；…；手册依据 2026-12 当前公开版；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `copilot --version` 记录基线，再实施与围绕 GitHub Copilot CLI 的配置与规则文件实战（安装、项目规则文件… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-new-021：基线命令 copilot --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」的通过标准不是“能跑”，而是逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-new-021）：逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）。
6. **失败模式与纠偏。** 最常见失误是把默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险）… 当成小问题跳过，结果在 GitHub Copilot CLI（终端编码代理 · GitHub） 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）。反例记录（D04-new-021）：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险）…；次级风险遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型……（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）。
7. **权限数据与成本边界。** 成本口径按计费口径：随 Copilot Pro/Pro+/Business…；按任务记录调用量、返工与人工复核工时… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）。边界记录（D04-new-021）：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型…；固件镜像…；成本口径计费口径：随 Copilot Pro/Pro+/Business…；按任务记录调用量、返工与人工复核工时…（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）。复查安排（D04-new-021）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前公开版；核验日期：2026-12-16（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）。

### 配置与规则文件实战实操示例：GitHub Copilot CLI（D04-new-021）

```bash
# 记录 D04-new-021｜工具：GitHub Copilot CLI｜适用版本：2026-12 当前公开版
# 1) 只读确认版本与配置生效层级
copilot --version
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## DAC 波形与滤波输出 任务规则（D04-new-021）
- 先读规格与官方手册：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：支持 AGENTS.md/自定义指令、MCP 服务器与 --allow-tool 'shell(git:*)' 细粒度授权；CLI 与 IDE Copilot 共享账户策略。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-021.log
# 官方来源：https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-021）

| 维度 | 「GitHub Copilot CLI…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | GitHub Copilot CLI（终端编码代理 · GitHub） | 适用版本 2026-12 当前公开版；记录 D04-new-021 |
| 权限与审批 | 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用… | 审批/配置/日志证据 |
| 成本与配额 | 随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（GitHub Copilot CLI…） | 迁移清单与回滚提交 |

## 记录与判定表：GitHub Copilot CLI…（D04-new-021）

| 检查维度 | 「GitHub Copilot CLI 配置与规则文件实战…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-021） |
| 事实来源 | 是否标注 Copilot CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-021） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-021） |
| 风险样例 | 是否覆盖默认对写文件与执行命令请求确认；--allow-all-tools… | 反例、日志或测试用例 | 记录 D04-new-021 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-021 |

## 失败样例（D04-new-021）

1. **误区（D04-new-021）：** 在「GitHub Copilot CLI 配置与规则文件实战：DAC…」中把「围绕 GitHub Copilot CLI 的配置与规则文件实战（安装…」当口号，没有写成可执行验收标准（D04-new-021）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D04-new-021）：** 处理「GitHub Copilot CLI 配置与规则文件实战：DAC…」时忽略默认对写文件与执行命令请求确认；--allow-all-tool… 的触发条件，只按顺利路径测试（D04-new-021）；**纠正：** 为 D04-new-021 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-021）：** 撰写「GitHub Copilot CLI 配置与规则文件实战：DAC…」时引用未标版本的二手资料或模型自造参数，替代 Copilot CLI 文档（D04-new-021）；**纠正：** 回到 D04-new-021 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-021）：** 推进「GitHub Copilot CLI 配置与规则文件实战：DAC…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-021）；**纠正：** 对 D04-new-021 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-021）：** 交付「GitHub Copilot CLI 配置与规则文件实战：DAC…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-021）；**纠正：** 为 D04-new-021 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-new-021）

- [ ] 已写明「GitHub Copilot CLI 配置与规则文件实战：DAC…」的范围、禁止项与完成定义（D04-new-021）
- [ ] 已核对 Copilot CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已确认关键参数版本：2026-12 当前公开版；命令：copilot --version… 与 GitHub Copilot CLI（终端编码代理 ·… 实际版本一致（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已为默认对写文件与执行命令请求确认；--allow-all-tool… 准备失败注入或反例检查（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）

## 相关条目（D04-new-021）

- 配套深化页：[r04-deepen-021-tool-05-config-rule-sandbox-escape.md](r04-deepen-021-tool-05-config-rule-sandbox-escape.md)
- 同模块关联：[r04-099-tool-20-hooks-gates.md](r04-099-tool-20-hooks-gates.md)（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）

## 来源与核验日期（D04-new-021）

以下来源用于「GitHub Copilot CLI 配置与规则文件实战…」口径核对（记录 D04-new-021），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-021）（补充：见「GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地」）

---

**上一篇**：[GitHub Copilot 团队策略成本与退出实战拆分与验收：ADC 采样校准案例](./r04-020-tool-04-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒](./r04-022-tool-05-permission-sandbox.md)
