---
title: "深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测"
description: "权限边界实测：围绕 OpenAI Codex CLI 在 PWM 死区与互补输出任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r04-002-tool-02-pricing.md"
fact_card: true
sources:
  - "Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 定价 · https://openai.com/api/pricing/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测

这是一页可以照着执行的「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D01-deepen-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 场景事实卡：深化：OpenAI Codex…（D01-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（终端编码代理 · OpenAI） · 记录 D01-deepen-002 |
| 主题焦点 | 权限边界实测：围绕 OpenAI Codex CLI 在 PWM 死区与互补输出任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录 · 记录 D01-deepen-002 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型…；计费口径：随 ChatGPT… · 记录 D01-deepen-002 |
| 寄存器/事实/环境 | 许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置…；上下文：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，… · 记录 D01-deepen-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-deepen-002 |
| 验收指标 | 逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-deepen-002） · 记录 D01-deepen-002 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-deepen-002 |

## 10 条具体事实（D01-deepen-002）

- **事实 1：** 工具身份：OpenAI Codex CLI 属于终端编码代理，厂商 OpenAI，适用版本 2026-12 当前稳定 CLI（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- **事实 2：** 计费事实：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key…（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- **事实 3：** 许可事实：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- **事实 4：** 数据条款：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- **事实 5：** 上下文限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- **事实 7：** 命令示例：`codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status…`（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- **事实 8：** 权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots…（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- **事实 9：** 补充配置事实：配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持…；场景 PWM 死区与互补输出：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置…（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- **事实 10：** 官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）

## 场景拆解与适用边界：深化：OpenAI Codex…（D01-deepen-002）

面对「深化：OpenAI Codex CLI 计费口径与预算上限评估…」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「权限边界实测：围绕 OpenAI Codex CLI 在 PWM 死区与互补输出…」展开。

从风险控制看，approval 模式含 suggest/auto-edit/full-auto 语义…… 必须前置检查；同时要防止登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API……（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）。

记录 D01-deepen-002 的复核提示：把 Codex CLI 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及权限边界实测：围绕 OpenAI Codex CLI 在 PWM 死区与互补输出… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-02-pricing-perm-boundary。

## 落地步骤要点（D01-deepen-002）

1. **范围与完成定义。** 在「深化：OpenAI Codex CLI 计费口径与预算上限评估…」开始前固定范围：对象是 OpenAI Codex CLI（终端编码代理 · OpenAI），验收以「逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为唯一完成定义，超出部分记录到后续清单。记录 D01-deepen-002 的对象为 OpenAI Codex CLI（终端编码代理 · OpenAI），范围为 OpenAI Codex CLI 的权限边界实测与 PWM 死区与互补输出项目落地。
2. **输入证据与上下文。** 为「深化：OpenAI Codex CLI 计费口径与预算上限评估…」准备证据索引时，先列 Codex CLI 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-02-pricing-perm-boundary，来源锚点 Codex CLI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前稳定 CLI；核验日期：2026-12-16），再引用许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest… 与版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）。核验口径 D01-deepen-002：参数版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex…；手册依据 2026-12 当前稳定 CLI；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「深化：OpenAI Codex CLI 计费口径与预算上限评估…」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`codex --version` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D01-deepen-002：基线命令 codex --version，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-002），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）。通过标准（D01-deepen-002）：逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）。
6. **失败模式与纠偏。** 「深化：OpenAI Codex CLI 计费口径与预算上限评估…」的风险清单至少包含 approval 模式含 suggest/auto-edit/full-auto 语义……；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D01-deepen-002）：approval 模式含 suggest/auto-edit/full-auto 语义……；次级风险登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API……（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）。
7. **权限数据与成本边界。** 数据侧注意：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…；固件镜像…；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）。边界记录（D01-deepen-002）：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…；固件镜像…；成本口径计费口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro…；按任务记录调用量…（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前稳定 CLI；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）。复查安排（D01-deepen-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前稳定 CLI；核验日期：2026-12-16（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）。

### 选型核验命令：OpenAI Codex CLI（D01-deepen-002）

```bash
# 记录 D01-deepen-002｜工具：OpenAI Codex CLI｜适用版本：2026-12 当前稳定 CLI
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
codex --version
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API…
#    许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API。
#    数据：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。
# 3) 在 PWM 死区与互补输出 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-deepen-002.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://developers.openai.com/codex/cli/
```

### 选型判定矩阵（D01-deepen-002）

| 维度 | 「深化：OpenAI Codex CLI…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenAI Codex CLI（终端编码代理 · OpenAI） | 适用版本 2026-12 当前稳定 CLI；记录 D01-deepen-002 |
| 权限与审批 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置… | 审批/配置/日志证据 |
| 成本与配额 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：OpenAI Codex CLI…） | 迁移清单与回滚提交 |

## 验收判定表：深化：OpenAI Codex…（D01-deepen-002）

| 检查维度 | 「深化：OpenAI Codex CLI…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-deepen-002） |
| 事实来源 | 是否标注 Codex CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-deepen-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-deepen-002） |
| 风险样例 | 是否覆盖 approval 模式含 suggest/auto-edit… | 反例、日志或测试用例 | 记录 D01-deepen-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-deepen-002 |

## 反例与修正（D01-deepen-002）

1. **误区（D01-deepen-002）：** 在「深化：OpenAI Codex CLI 计费口径与预算上限评估…」中把「权限边界实测：围绕 OpenAI Codex CLI 在 PWM…」当口号，没有写成可执行验收标准（D01-deepen-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D01-deepen-002）：** 处理「深化：OpenAI Codex CLI 计费口径与预算上限评估…」时忽略 approval 模式含 suggest/auto-edit… 的触发条件，只按顺利路径测试（D01-deepen-002）；**纠正：** 为 D01-deepen-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-deepen-002）：** 撰写「深化：OpenAI Codex CLI 计费口径与预算上限评估…」时引用未标版本的二手资料或模型自造参数，替代 Codex CLI 文档（D01-deepen-002）；**纠正：** 回到 D01-deepen-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-deepen-002）：** 推进「深化：OpenAI Codex CLI 计费口径与预算上限评估…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-deepen-002）；**纠正：** 对 D01-deepen-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-deepen-002）：** 交付「深化：OpenAI Codex CLI 计费口径与预算上限评估…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-deepen-002）；**纠正：** 为 D01-deepen-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D01-deepen-002）

- [ ] 已写明「深化：OpenAI Codex CLI 计费口径与预算上限评估…」的范围、禁止项与完成定义（D01-deepen-002）
- [ ] 已核对 Codex CLI 文档的版本/章节并记录核验日期 2026-12-16（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- [ ] 已确认关键参数版本：2026-12 当前稳定 CLI；命令：codex --version… 与 OpenAI Codex CLI（终端编码代理 ·… 实际版本一致（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- [ ] 已为 approval 模式含 suggest/auto-edit… 准备失败注入或反例检查（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）

## 延伸页面（D01-deepen-002）

- 基础页：[r04-002-tool-02-pricing.md](r04-002-tool-02-pricing.md)
- 同模块关联：[r04-deepen-007-tool-07-migration-exit-hw-task-eval.md](r04-deepen-007-tool-07-migration-exit-hw-task-eval.md)（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）

## 来源与核验日期（D01-deepen-002）

以下来源用于「深化：OpenAI Codex CLI…」口径核对（记录 D01-deepen-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-002）（补充：见「深化：OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实测」）

---

**上一篇**：[工具事实卡：Claude Code 能力边界与工具形态核验——费用与额度反例复盘](./r04-deepen-001-tool-01-capability-cost-counter.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版](./r04-deepen-003-tool-03-license-model-pin.md)
