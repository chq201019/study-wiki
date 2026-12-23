---
title: "OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型"
description: "围绕 OpenAI Codex CLI 核验计费口径与预算上限并映射到 PWM 死区与互补输出任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 定价 · https://openai.com/api/pricing/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型

「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」不假设读者已记住手册细节，因此把对象 OpenAI Codex CLI（终端编码代理 · OpenAI） 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D01-new-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 本页事实锚点：OpenAI Codex CLI…（D01-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（终端编码代理 · OpenAI） · 记录 D01-new-002 |
| 主题焦点 | 围绕 OpenAI Codex CLI 核验计费口径与预算上限并映射到 PWM 死区与互补输出任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源 · 记录 D01-new-002 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型…；计费口径：随 ChatGPT… · 记录 D01-new-002 |
| 寄存器/事实/环境 | 许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置…；上下文：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，… · 记录 D01-new-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-new-002 |
| 验收指标 | 逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-new-002） · 记录 D01-new-002 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-new-002 |

## 可核验事实清单（D01-new-002）

- **事实 1：** 工具身份：OpenAI Codex CLI 属于终端编码代理，厂商 OpenAI，适用版本 2026-12 当前稳定 CLI（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- **事实 2：** 计费事实：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key…（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- **事实 3：** 许可事实：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- **事实 4：** 数据条款：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- **事实 5：** 上下文限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- **事实 7：** 命令示例：`codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status…`（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- **事实 8：** 权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots…（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- **事实 9：** 补充配置事实：配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持…；场景 PWM 死区与互补输出：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置…（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- **事实 10：** 官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）

## 场景拆解与适用边界：OpenAI Codex CLI…（D01-new-002）

「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」的讨论对象是 OpenAI Codex CLI（终端编码代理 · OpenAI），验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

记录 D01-new-002 的成本与权限边界：计费口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro…；按任务记录调用量…；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

记录 D01-new-002 的复核提示：把 Codex CLI 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及围绕 OpenAI Codex CLI 核验计费口径与预算上限并映射到 PWM… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-02-pricing。

## 核心操作要点（D01-new-002）

1. **范围与完成定义。** 处理「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」时先把完成定义落成可执行条件：逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；改动范围限定在 OpenAI Codex CLI 的计费口径与预算上限与 PWM 死区与互补输出项目落地，不顺手重构无关模块。记录 D01-new-002 的对象为 OpenAI Codex CLI（终端编码代理 · OpenAI），范围为 OpenAI Codex CLI 的计费口径与预算上限与 PWM 死区与互补输出项目落地。
2. **输入证据与上下文。** 为「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」准备证据索引时，先列 Codex CLI 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-02-pricing，来源锚点 Codex CLI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex…；寄存器/配置项按许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）。核验口径 D01-new-002：参数版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex…；手册依据 2026-12 当前稳定 CLI；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」时先把围绕 OpenAI Codex CLI 核验计费口径与预算上限并映射到 PWM… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D01-new-002：基线命令 codex --version，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 OpenAI Codex CLI 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期。通过标准（D01-new-002）：逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 approval 模式含 suggest/auto-edit/full-auto 语义…… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）。反例记录（D01-new-002）：approval 模式含 suggest/auto-edit/full-auto 语义……；次级风险登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API……（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）。
7. **权限数据与成本边界。** 数据侧注意：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…；固件镜像…；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）。边界记录（D01-new-002）：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…；固件镜像…；成本口径计费口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro…；按任务记录调用量…（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）。
8. **归档复查与迁移。** 交付后写清「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」的适用边界、围绕 OpenAI Codex CLI 核验计费口径与预算上限并映射到 PWM… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D01-new-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前稳定 CLI；核验日期：2026-12-16（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）。

### 选型核验命令：OpenAI Codex CLI（D01-new-002）

```bash
# 记录 D01-new-002｜工具：OpenAI Codex CLI｜适用版本：2026-12 当前稳定 CLI
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
codex --version
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API…
#    许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API。
#    数据：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项。
# 3) 在 PWM 死区与互补输出 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-new-002.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://developers.openai.com/codex/cli/
```

### 选型判定矩阵（D01-new-002）

| 维度 | 「OpenAI Codex CLI…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenAI Codex CLI（终端编码代理 · OpenAI） | 适用版本 2026-12 当前稳定 CLI；记录 D01-new-002 |
| 权限与审批 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置… | 审批/配置/日志证据 |
| 成本与配额 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（OpenAI Codex CLI…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：OpenAI Codex CLI…（D01-new-002）

| 检查维度 | 「OpenAI Codex CLI 计费口径与预算上限评估…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-002） |
| 事实来源 | 是否标注 Codex CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-002） |
| 风险样例 | 是否覆盖 approval 模式含 suggest/auto-edit… | 反例、日志或测试用例 | 记录 D01-new-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-002 |

## 易错点对照（D01-new-002）

1. **误区（D01-new-002）：** 在「OpenAI Codex CLI 计费口径与预算上限评估…」中把「围绕 OpenAI Codex CLI 核验计费口径与预算上限并映射到…」当口号，没有写成可执行验收标准（D01-new-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D01-new-002）：** 处理「OpenAI Codex CLI 计费口径与预算上限评估…」时忽略 approval 模式含 suggest/auto-edit… 的触发条件，只按顺利路径测试（D01-new-002）；**纠正：** 为 D01-new-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-002）：** 撰写「OpenAI Codex CLI 计费口径与预算上限评估…」时引用未标版本的二手资料或模型自造参数，替代 Codex CLI 文档（D01-new-002）；**纠正：** 回到 D01-new-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-new-002）：** 推进「OpenAI Codex CLI 计费口径与预算上限评估…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-002）；**纠正：** 对 D01-new-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-002）：** 交付「OpenAI Codex CLI 计费口径与预算上限评估…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-002）；**纠正：** 为 D01-new-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D01-new-002）

- [ ] 已写明「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」的范围、禁止项与完成定义（D01-new-002）
- [ ] 已核对 Codex CLI 文档的版本/章节并记录核验日期 2026-12-16（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- [ ] 已确认关键参数版本：2026-12 当前稳定 CLI；命令：codex --version… 与 OpenAI Codex CLI（终端编码代理 ·… 实际版本一致（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- [ ] 已为 approval 模式含 suggest/auto-edit… 准备失败注入或反例检查（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）

## 关联页面（D01-new-002）

- 配套深化页：[r04-deepen-002-tool-02-pricing-perm-boundary.md](r04-deepen-002-tool-02-pricing-perm-boundary.md)
- 同模块关联：[r04-006-tool-06-team-seat.md](r04-006-tool-06-team-seat.md)（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）

## 来源与核验日期（D01-new-002）

以下来源用于「OpenAI Codex CLI 计费口径与预算上限评估…」口径核对（记录 D01-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-002）（补充：见「OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型」）

---

**上一篇**：[r04-001-tool-01-capability](./r04-001-tool-01-capability.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对](./r04-003-tool-03-license.md)
