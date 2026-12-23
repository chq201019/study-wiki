---
title: "权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环"
description: "围绕 Gemini CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务电机编码器与速度环任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "motor-encoder"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gemini API 定价 · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环

本页从工程落地角度拆解「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」，把「围绕 Gemini CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）…」转成可执行的输入、动作、产物与证据，覆盖 Gemini CLI（终端编码代理 · Google）。本页记录 D04-new-012：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 事实速查表：权限审批与沙箱实战手册：Gemini…（D04-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Gemini CLI（终端编码代理 · Google） · 记录 D04-new-012 |
| 主题焦点 | 围绕 Gemini CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务电机编码器与速度环任务 · 记录 D04-new-012 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；…；计费口径：开源 CLI 免费… · 记录 D04-new-012 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini…；权限：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…；上下文：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token… · 记录 D04-new-012 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-012 |
| 验收指标 | 逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-012） · 记录 D04-new-012 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-012 |

## 本页事实清单（D04-new-012）

- **事实 1：** 工具身份：Gemini CLI 属于终端编码代理，厂商 Google，适用版本 2026-12 当前稳定版（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- **事实 2：** 计费事实：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或…（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- **事实 3：** 许可事实：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- **事实 4：** 数据条款：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- **事实 5：** 上下文限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Node.js 环境）；支持 Google 登录、GEMINI_API_KEY、Vertex AI；可在 VS Code 侧栏使用（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- **事实 7：** 命令示例：`gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress`（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- **事实 8：** 权限与沙箱：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md…（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- **事实 9：** 补充配置事实：支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行；场景电机编码器与速度环：STM32G4 TIM2_CCMR/CCER/CNT/ARR 编码器模式；ESP32-S3 PCNT 计数与限值；RP2040 PIO…（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- **事实 10：** 官方来源：Gemini CLI 文档 https://google-gemini.github.io/gemini-cli/；核验日期 2026-12-16（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）

## 场景拆解与适用边界：权限审批与沙箱实战手册：Gemini…（D04-new-012）

「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」不假设读者已记住手册细节，因此把对象 Gemini CLI（终端编码代理 · Google） 的关键寄存器/命令、来源版本与失败样例都写在本页。

从风险控制看，approval-mode 含 default/auto_edit/yolo/plan… 必须前置检查；同时要防止免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按……（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）。建议把两项写成失败注入或反例，并在 git diff --check && idf.py set-target esp32s3… 的复验记录中附上原始输出与结论（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）。

对 tool-03-permission-sandbox 的后续维护：关注 Gemini CLI 文档的版本更新与条款变化，定期检查 approval-mode 含 default/auto_edit/yolo/plan… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-new-012）。

## 实践要点速览（D04-new-012）

1. **范围与完成定义。** 面向「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」，先签任务卡再动手：完成条件为逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…，禁止修改与 Gemini CLI 的权限审批与沙箱实战与电机编码器与速度环项目落地无关的文件、配置与依赖。记录 D04-new-012 的对象为 Gemini CLI（终端编码代理 · Google），范围为 Gemini CLI 的权限审批与沙箱实战与电机编码器与速度环项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 Gemini CLI 文档，并附许可：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini…；权限：approval-mode 含 default… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）。本页输入标识 tool-03-permission-sandbox，来源锚点 Gemini CLI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前稳定版；命令：gemini --version；gemini -p "解释构建失败"；gemini…；寄存器/配置项按许可：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini…；权限：approval-mode 含 default… 逐位确认复位值、只读属性与写 1 清除语义。核验口径 D04-new-012：参数版本：2026-12 当前稳定版；命令：gemini --version；gemini -p "解释构建失败"；gemini…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `gemini --version` 记录基线，再实施与围绕 Gemini CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-new-012：基线命令 gemini --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 Gemini CLI 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-new-012…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期。通过标准（D04-new-012）：逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）。
6. **失败模式与纠偏。** 「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」的风险清单至少包含 approval-mode 含 default/auto_edit/yolo/plan…；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D04-new-012）：approval-mode 含 default/auto_edit/yolo/plan…；次级风险免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按……（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-012）：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google……；成本口径计费口径：开源 CLI 免费（Apache-2.0）；使用 Google…；按任务记录调用量、返工与人工复核工时…（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-012） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）。复查安排（D04-new-012）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）。

### 权限审批与沙箱实战实操示例：Gemini CLI（D04-new-012）

```bash
# 记录 D04-new-012｜工具：Gemini CLI｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本与当前生效配置层级
gemini --version
# 2) 记录权限/沙箱事实：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md 规则。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-012-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-012.log
# 官方来源：https://google-gemini.github.io/gemini-cli/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-012）

| 维度 | 「权限审批与沙箱实战手册：Gemini CLI ×…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Gemini CLI（终端编码代理 · Google） | 适用版本 2026-12 当前稳定版；记录 D04-new-012 |
| 权限与审批 | approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器… | 审批/配置/日志证据 |
| 成本与配额 | 开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（权限审批与沙箱实战手册：Gemini CLI…） | 迁移清单与回滚提交 |

## 证据与判定表：权限审批与沙箱实战手册：Gemini…（D04-new-012）

| 检查维度 | 「权限审批与沙箱实战手册：Gemini CLI ×…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-012） |
| 事实来源 | 是否标注 Gemini CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-012） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-012） |
| 风险样例 | 是否覆盖 approval-mode 含 default/auto_edit… | 反例、日志或测试用例 | 记录 D04-new-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-012 |

## 常见误区（D04-new-012）

1. **误区（D04-new-012）：** 在「权限审批与沙箱实战手册：Gemini CLI ×…」中把「围绕 Gemini CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则…」当口号，没有写成可执行验收标准（D04-new-012）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D04-new-012）：** 处理「权限审批与沙箱实战手册：Gemini CLI ×…」时忽略 approval-mode 含 default… 的触发条件，只按顺利路径测试（D04-new-012）；**纠正：** 为 D04-new-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-012）：** 撰写「权限审批与沙箱实战手册：Gemini CLI ×…」时引用未标版本的二手资料或模型自造参数，替代 Gemini CLI 文档（D04-new-012）；**纠正：** 回到 D04-new-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-012）：** 推进「权限审批与沙箱实战手册：Gemini CLI ×…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-012）；**纠正：** 对 D04-new-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-012）：** 交付「权限审批与沙箱实战手册：Gemini CLI ×…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-012）；**纠正：** 为 D04-new-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D04-new-012）

- [ ] 已写明「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」的范围、禁止项与完成定义（D04-new-012）
- [ ] 已核对 Gemini CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：gemini --version… 与 Gemini CLI（终端编码代理 · Google） 实际版本一致（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- [ ] 已为 approval-mode 含 default… 准备失败注入或反例检查（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）

## 相关页面（D04-new-012）

- 配套深化页：[r04-deepen-012-tool-03-permission-sandbox-data-terms-recheck.md](r04-deepen-012-tool-03-permission-sandbox-data-terms-recheck.md)
- 同模块关联：[r04-072-tool-15-permission-sandbox.md](r04-072-tool-15-permission-sandbox.md)（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）

## 来源与核验日期（D04-new-012）

以下来源用于「权限审批与沙箱实战手册：Gemini CLI ×…」口径核对（记录 D04-new-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-012）（补充：见「权限审批与沙箱实战手册：Gemini CLI × 电机编码器与速度环」）

---

**上一篇**：[Gemini CLI 配置与规则文件实战：电量计均衡项目落地](./r04-011-tool-03-config-rule.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Gemini CLI 配置实录：非交互批量与多文件补丁实战（模拟前端）](./r04-013-tool-03-noninteractive-multifile.md)
