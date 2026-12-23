---
title: "权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出"
description: "围绕 Claude Code 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 PWM 死区与互补输出任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 定价 · https://www.anthropic.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出

面对「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 Claude Code 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）…」展开。本页记录 D04-new-002：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：权限审批与沙箱实战手册：Claude…（D04-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） · 记录 D04-new-002 |
| 主题焦点 | 围绕 Claude Code 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 PWM 死区与互补输出任务 · 记录 D04-new-002 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成…；计费口径：订阅与 API 按量并存… · 记录 D04-new-002 |
| 寄存器/事实/环境 | 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；上下文：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，… · 记录 D04-new-002 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-002 |
| 验收指标 | 逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-002） · 记录 D04-new-002 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-002 |

## 数据与来源事实（D04-new-002）

- **事实 1：** 工具身份：Claude Code 属于终端编码代理 / IDE 插件，厂商 Anthropic，适用版本 2026-12 当前稳定 CLI 与模型系列（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- **事实 2：** 计费事实：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token…（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- **事实 3：** 许可事实：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- **事实 4：** 数据条款：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- **事实 5：** 上下文限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code…（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- **事实 7：** 命令示例：`claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact…`（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- **事实 8：** 权限与沙箱：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- **事实 9：** 补充配置事实：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…；场景 PWM 死区与互补输出：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置…（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- **事实 10：** 官方来源：Claude Code 文档 https://docs.anthropic.com/en/docs/claude-code/overview；核验日期 2026-12-16（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）

## 场景拆解与适用边界：权限审批与沙箱实战手册：Claude…（D04-new-002）

「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」的讨论对象是 Claude Code（终端编码代理 / IDE 插件 · Anthropic），验收锚点为 `git diff --check && idf.py set-target esp32s3…`；本文把操作顺序、事实来源与反例放在同一页便于复核。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）。对 Claude Code（终端编码代理 / IDE 插件 · Anthropic） 而言，特别要检查默认逐次询问工具调用；--permission-mode plan 只读规划… 与订阅与 API 的留存/训练规则依 Anthropic Privacy Policy…… 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）。

对 tool-01-permission-sandbox 的后续维护：关注 Claude Code 文档的版本更新与条款变化，定期检查默认逐次询问工具调用；--permission-mode plan 只读规划… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-new-002）。

## 方法要点（8 条）（D04-new-002）

1. **范围与完成定义。** 「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」的第一项约束是写清目标与禁止项：只围绕围绕 Claude Code 的权限审批与沙箱实战（审批档位、白名单/拒绝规则… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-new-002 的对象为 Claude Code（终端编码代理 / IDE 插件 · Anthropic），范围为 Claude Code 的权限审批与沙箱实战与 PWM 死区与互补输出项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 Claude Code 文档，并附许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）。本页输入标识 tool-01-permission-sandbox，来源锚点 Claude Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 把「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D04-new-002：参数版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"…；手册依据 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`claude --version` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）。步骤记录 D04-new-002：基线命令 claude --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 以 `git diff --check && idf.py set-target esp32s3…` 为主验证命令，记录 Claude Code 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）。通过标准（D04-new-002）：逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）。
6. **失败模式与纠偏。** 反例排查从订阅与 API 的留存/训练规则依 Anthropic Privacy Policy…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Claude Code 文档核对版本（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）。反例记录（D04-new-002）：默认逐次询问工具调用；--permission-mode plan 只读规划…；次级风险订阅与 API 的留存/训练规则依 Anthropic Privacy Policy……（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-002）：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial……；成本口径计费口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；按任务记录调用量、返工与人工复核工时…（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）。复查安排（D04-new-002）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）。

### 权限审批与沙箱实战实操示例：Claude Code（D04-new-002）

```bash
# 记录 D04-new-002｜工具：Claude Code｜适用版本：2026-12 当前稳定 CLI 与模型系列
# 1) 只读确认版本与当前生效配置层级
claude --version
# 2) 记录权限/沙箱事实：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用；系统级沙箱需容器或 OS 权限配合。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-002-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-002.log
# 官方来源：https://docs.anthropic.com/en/docs/claude-code/overview（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-002）

| 维度 | 「权限审批与沙箱实战手册：Claude Code…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） | 适用版本 2026-12 当前稳定 CLI 与模型系列；记录 D04-new-002 |
| 权限与审批 | 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json… | 审批/配置/日志证据 |
| 成本与配额 | 订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（权限审批与沙箱实战手册：Claude…） | 迁移清单与回滚提交 |

## 风险与证据矩阵：权限审批与沙箱实战手册：Claude…（D04-new-002）

| 检查维度 | 「权限审批与沙箱实战手册：Claude Code ×…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-002） |
| 事实来源 | 是否标注 Claude Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-002） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-002） |
| 风险样例 | 是否覆盖默认逐次询问工具调用；--permission-mode plan… | 反例、日志或测试用例 | 记录 D04-new-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-002 |

## 反例与修正（D04-new-002）

1. **误区（D04-new-002）：** 在「权限审批与沙箱实战手册：Claude Code × PWM…」中把「围绕 Claude Code 的权限审批与沙箱实战（审批档位、白名单…」当口号，没有写成可执行验收标准（D04-new-002）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D04-new-002）：** 处理「权限审批与沙箱实战手册：Claude Code × PWM…」时忽略默认逐次询问工具调用；--permission-mode… 的触发条件，只按顺利路径测试（D04-new-002）；**纠正：** 为 D04-new-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-002）：** 撰写「权限审批与沙箱实战手册：Claude Code × PWM…」时引用未标版本的二手资料或模型自造参数，替代 Claude Code 文档（D04-new-002）；**纠正：** 回到 D04-new-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-002）：** 推进「权限审批与沙箱实战手册：Claude Code × PWM…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-002）；**纠正：** 对 D04-new-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-002）：** 交付「权限审批与沙箱实战手册：Claude Code × PWM…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-002）；**纠正：** 为 D04-new-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-new-002）

- [ ] 已写明「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」的范围、禁止项与完成定义（D04-new-002）
- [ ] 已核对 Claude Code 文档的版本/章节并记录核验日期 2026-12-16（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- [ ] 已确认关键参数版本：2026-12 当前稳定 CLI 与模型系列；命令：claude… 与 Claude Code（终端编码代理 / IDE 插件 ·… 实际版本一致（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- [ ] 已为默认逐次询问工具调用；--permission-mode… 准备失败注入或反例检查（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）

## 关联阅读（D04-new-002）

- 配套深化页：[r04-deepen-002-tool-01-permission-sandbox-fail-rollback.md](r04-deepen-002-tool-01-permission-sandbox-fail-rollback.md)
- 同模块关联：[r04-042-tool-09-permission-sandbox.md](r04-042-tool-09-permission-sandbox.md)（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）

## 来源与核验日期（D04-new-002）

以下来源用于「权限审批与沙箱实战手册：Claude Code × PWM…」口径核对（记录 D04-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-002）（补充：见「权限审批与沙箱实战手册：Claude Code × PWM 死区与互补输出」）

---

**上一篇**：[Claude Code 配置与规则文件实战：ADC 采样校准项目落地](./r04-001-tool-01-config-rule.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Claude Code 配置实录：非交互批量与多文件补丁实战（Buck 电源树）](./r04-003-tool-01-noninteractive-multifile.md)
