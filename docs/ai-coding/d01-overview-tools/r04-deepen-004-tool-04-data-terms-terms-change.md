---
title: "深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对"
description: "数据条款变更应对：围绕 Gemini CLI 在锂电池充电与保护任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r04-004-tool-04-data-terms.md"
fact_card: true
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gemini API 定价 · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对

「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」不假设读者已记住手册细节，因此把对象 Gemini CLI（终端编码代理 · Google） 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D01-deepen-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 本页事实锚点：深化：Gemini CLI 事实卡…（D01-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Gemini CLI（终端编码代理 · Google） · 记录 D01-deepen-004 |
| 主题焦点 | 数据条款变更应对：围绕 Gemini CLI 在锂电池充电与保护任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录 · 记录 D01-deepen-004 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；…；计费口径：开源 CLI 免费… · 记录 D01-deepen-004 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini…；权限：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…；上下文：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token… · 记录 D01-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-deepen-004 |
| 验收指标 | 逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-deepen-004） · 记录 D01-deepen-004 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-deepen-004 |

## 可核验事实清单（D01-deepen-004）

- **事实 1：** 工具身份：Gemini CLI 属于终端编码代理，厂商 Google，适用版本 2026-12 当前稳定版（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- **事实 2：** 计费事实：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或…（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- **事实 3：** 许可事实：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- **事实 4：** 数据条款：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- **事实 5：** 上下文限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Node.js 环境）；支持 Google 登录、GEMINI_API_KEY、Vertex AI；可在 VS Code 侧栏使用（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- **事实 7：** 命令示例：`gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress`（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- **事实 8：** 权限与沙箱：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md…（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- **事实 9：** 补充配置事实：支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- **事实 10：** 官方来源：Gemini CLI 文档 https://google-gemini.github.io/gemini-cli/；核验日期 2026-12-16（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）

## 场景拆解与适用边界：深化：Gemini CLI 事实卡…（D01-deepen-004）

本页从工程落地角度拆解「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」，把「数据条款变更应对：围绕 Gemini CLI 在锂电池充电与保护任务的选型补失败案例…」转成可执行的输入、动作、产物与证据，覆盖 Gemini CLI（终端编码代理 · Google）。

若要把本页 tool-04-data-terms-terms-change 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 approval-mode 含 default/auto_edit/yolo/plan… 与免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按…… 的检查仍然有效，再更新来源日期与适用版本（D01-deepen-004）。

场景补充（tool-04-data-terms-terms-change）：对象为 Gemini CLI（终端编码代理 · Google），当前核验版本与日期是 2026-12 当前稳定版；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：开源 CLI 免费（Apache-2.0）；使用 Google…；按任务记录调用量、返工与人工复核工时… 记录（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）。

## 核心操作要点（D01-deepen-004）

1. **范围与完成定义。** 在「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」开始前固定范围：对象是 Gemini CLI（终端编码代理 · Google），验收以「逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D01-deepen-004 的对象为 Gemini CLI（终端编码代理 · Google），范围为 Gemini CLI 的数据条款变更应对与锂电池充电与保护项目落地。
2. **输入证据与上下文。** 把 Gemini CLI 文档的官方章节与本地命令输出放在同一证据目录，按 Gemini CLI（终端编码代理 · Google） 的版本过滤；与数据条款变更应对：围绕 Gemini CLI 在锂电池充电与保护任务的选型补失败案例… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-04-data-terms-terms-change，来源锚点 Gemini CLI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前稳定版；命令：gemini --version；gemini -p "解释构建失败"；gemini… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini…；权限：approval-mode 含 default… 核对复位值与写后读回（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）。核验口径 D01-deepen-004：参数版本：2026-12 当前稳定版；命令：gemini --version；gemini -p "解释构建失败"；gemini…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `gemini --version` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现。步骤记录 D01-deepen-004：基线命令 gemini --version，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」的通过标准不是“能跑”，而是逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D01-deepen-004）：逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）。
6. **失败模式与纠偏。** 最常见失误是把 approval-mode 含 default/auto_edit/yolo/plan… 当成小问题跳过，结果在 Gemini CLI（终端编码代理 · Google） 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）。反例记录（D01-deepen-004）：approval-mode 含 default/auto_edit/yolo/plan…；次级风险免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按……（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）。
7. **权限数据与成本边界。** 成本口径按计费口径：开源 CLI 免费（Apache-2.0）；使用 Google…；按任务记录调用量、返工与人工复核工时… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）。边界记录（D01-deepen-004）：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google……；成本口径计费口径：开源 CLI 免费（Apache-2.0）；使用 Google…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 Gemini CLI 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核… 未退化后再切换并保留回滚路径（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）。复查安排（D01-deepen-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）。

### 选型核验命令：Gemini CLI（D01-deepen-004）

```bash
# 记录 D01-deepen-004｜工具：Gemini CLI｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
gemini --version
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token…
#    许可：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务。
#    数据：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。
# 3) 在 锂电池充电与保护 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-deepen-004.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://google-gemini.github.io/gemini-cli/
```

### 选型判定矩阵（D01-deepen-004）

| 维度 | 「深化：Gemini CLI 事实卡…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Gemini CLI（终端编码代理 · Google） | 适用版本 2026-12 当前稳定版；记录 D01-deepen-004 |
| 权限与审批 | approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器… | 审批/配置/日志证据 |
| 成本与配额 | 开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：Gemini CLI 事实卡…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：深化：Gemini CLI 事实卡…（D01-deepen-004）

| 检查维度 | 「深化：Gemini CLI 事实卡：数据留存与训练条款的…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-deepen-004） |
| 事实来源 | 是否标注 Gemini CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-deepen-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-deepen-004） |
| 风险样例 | 是否覆盖 approval-mode 含 default/auto_edit… | 反例、日志或测试用例 | 记录 D01-deepen-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-deepen-004 |

## 反例与修正（D01-deepen-004）

1. **误区（D01-deepen-004）：** 在「深化：Gemini CLI 事实卡：数据留存与训练条款的版本…」中把「数据条款变更应对：围绕 Gemini CLI 在锂电池充电与保护…」当口号，没有写成可执行验收标准（D01-deepen-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D01-deepen-004）：** 处理「深化：Gemini CLI 事实卡：数据留存与训练条款的版本…」时忽略 approval-mode 含 default… 的触发条件，只按顺利路径测试（D01-deepen-004）；**纠正：** 为 D01-deepen-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-deepen-004）：** 撰写「深化：Gemini CLI 事实卡：数据留存与训练条款的版本…」时引用未标版本的二手资料或模型自造参数，替代 Gemini CLI 文档（D01-deepen-004）；**纠正：** 回到 D01-deepen-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-deepen-004）：** 推进「深化：Gemini CLI 事实卡：数据留存与训练条款的版本…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-deepen-004）；**纠正：** 对 D01-deepen-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-deepen-004）：** 交付「深化：Gemini CLI 事实卡：数据留存与训练条款的版本…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-deepen-004）；**纠正：** 为 D01-deepen-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D01-deepen-004）

- [ ] 已写明「深化：Gemini CLI 事实卡：数据留存与训练条款的版本…」的范围、禁止项与完成定义（D01-deepen-004）
- [ ] 已核对 Gemini CLI 文档的版本/章节并记录核验日期 2026-12-16（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：gemini --version… 与 Gemini CLI（终端编码代理 · Google） 实际版本一致（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- [ ] 已为 approval-mode 含 default… 准备失败注入或反例检查（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）

## 关联页面（D01-deepen-004）

- 基础页：[r04-004-tool-04-data-terms.md](r04-004-tool-04-data-terms.md)
- 同模块关联：[r04-deepen-013-tool-13-local-offline-rules-conflict.md](r04-deepen-013-tool-13-local-offline-rules-conflict.md)
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）

## 来源与核验日期（D01-deepen-004）

以下来源用于「深化：Gemini CLI 事实卡：数据留存与训练条款的版本…」口径核对（记录 D01-deepen-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-004）（补充：见「深化：Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对」）

---

**上一篇**：[面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版](./r04-deepen-003-tool-03-license-model-pin.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot 在电源与电机项目中的上下文窗口与压缩机制要点——离线与内网](./r04-deepen-005-tool-05-context-window-offline-fallback.md)
