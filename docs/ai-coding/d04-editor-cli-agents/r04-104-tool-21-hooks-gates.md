---
title: "在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战"
description: "围绕 JetBrains Junie 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务锂电池充电与保护任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Junie 文档 · https://www.jetbrains.com/help/junie/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "JetBrains AI 定价 · https://www.jetbrains.com/ai-ides/buy/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战

「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」面向需要交付结果的读者：读完应能说清对象 JetBrains Junie（IDE 内编码代理 · JetBrains）、关键参数版本：2026-12 当前版本；命令：工具窗打开 Junie，输入任务并选择 Plan/Execute… 与如何证明结果正确。本页记录 D04-new-104：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 场景事实卡：在锂电池充电与保护任务中核验…（D04-new-104）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | JetBrains Junie（IDE 内编码代理 · JetBrains） · 记录 D04-new-104 |
| 主题焦点 | 围绕 JetBrains Junie 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务锂电池充电与保护任务 · 记录 D04-new-104 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file 引用上下文；在设置中配置 Junie 的模型与审批行为。；计费口径：包含在 JetBrains AI Pro… · 记录 D04-new-104 |
| 寄存器/事实/环境 | 许可：专有商业软件（JetBrains 条款）。；权限：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用…；上下文：读取项目索引、文件、任务上下文与 IDE 诊断；长任务以计划-执行-验证循环推进，受模型窗口限制。· 记录 D04-new-104 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-104 |
| 验收指标 | 逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-104） · 记录 D04-new-104 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-104 |

## 10 条具体事实（D04-new-104）

- **事实 1：** 工具身份：JetBrains Junie 属于IDE 内编码代理，厂商 JetBrains，适用版本 2026-12 当前版本（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- **事实 2：** 计费事实：包含在 JetBrains AI Pro/Ultimate 与部分 IDE 订阅中，按 AI credits 计量；独立配额与超量计费以官网购买页为准（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- **事实 3：** 许可事实：专有商业软件（JetBrains 条款）（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- **事实 4：** 数据条款：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI 企业设置控制数据留存与模型选择（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- **事实 5：** 上下文限制：读取项目索引、文件、任务上下文与 IDE 诊断；长任务以计划-执行-验证循环推进，受模型窗口限制（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- **事实 6：** 平台与模型：JetBrains 全系 IDE；支持云端模型与部分本地模型配置；提供 Junie CLI（抢先体验，以文档为准）（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- **事实 7：** 命令示例：`工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file 引用上下文；在设置中配置 Junie 的模型与审批行为`（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- **事实 8：** 权限与沙箱：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- **事实 9：** 补充配置事实：支持项目级 Guidelines（.junie/guidelines.md 等）、自定义命令与 MCP；与 IDE 重构/测试运行器深度集成；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D04-new-104）
- **事实 10：** 官方来源：Junie 文档 https://www.jetbrains.com/help/junie/；核验日期 2026-12-16（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）

## 场景拆解与适用边界：在锂电池充电与保护任务中核验…（D04-new-104）

这是一页可以照着执行的「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks…」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

实施时先记录基线：运行 git diff --check && idf.py set-target esp32s3… 保存退出码、输出摘要与时间；再按单变量原则处理围绕 JetBrains Junie 的hooks 自定义命令与门禁实战（工具调用前后检查…。若出现默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave…，停止叠加补丁，回到最小复现并对照官方来源修正（tool-21-hooks-gates）。

场景补充（tool-21-hooks-gates）：对象为 JetBrains Junie（IDE 内编码代理 · JetBrains），当前核验版本与日期是 2026-12 当前版本；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：包含在 JetBrains AI Pro/Ultimate 与部分…；按任务记录调用量、返工与人工复核工时… 记录（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）。

## 落地步骤要点（D04-new-104）

1. **范围与完成定义。** 面向「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks…」，先签任务卡再动手：完成条件为逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…，禁止修改与 JetBrains Junie 的hooks 自定义命令与门禁实战与锂电池充电与保护… 无关的文件、配置与依赖。记录 D04-new-104 的对象为 JetBrains Junie（IDE 内编码代理 · JetBrains），范围为 JetBrains Junie 的hooks 自定义命令与门禁实战与锂电池充电与保护…。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 Junie 文档，并附许可：专有商业软件（JetBrains 条款）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）。；权限：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）。本页输入标识 tool-21-hooks-gates，来源锚点 Junie 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 把「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks…」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D04-new-104：参数版本：2026-12 当前版本；命令：工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）。步骤记录 D04-new-104：基线命令工具窗打开 Junie，输入任务并选择 Plan/Execute，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-104），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据。通过标准（D04-new-104）：逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）。
6. **失败模式与纠偏。** 最常见失误是把默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave… 当成小问题跳过，结果在 JetBrains Junie（IDE 内编码代理 · JetBrains） 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）。反例记录（D04-new-104）：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave…；次级风险代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过……（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks…」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-104）：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains……；成本口径计费口径：包含在 JetBrains AI Pro/Ultimate 与部分…；按任务记录调用量、返工与人工复核工时…（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前版本；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）。复查安排（D04-new-104）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）。

### hooks 自定义命令与门禁实战实操示例：JetBrains Junie（D04-new-104）

```bash
# 记录 D04-new-104｜工具：JetBrains Junie｜适用版本：2026-12 当前版本
# 1) 核对版本与 hooks/自定义命令入口
工具窗打开 Junie，输入任务并选择 Plan/Execute
# 2) 在 hooks 脚本中阻止密钥与越界写入，并运行验收命令
cat > .githooks/pre-commit <<'EOF'
#!/bin/sh
set -eu
git diff --cached --check
git diff --cached -U0 | grep -E '^\+.*(sk-|ghp_|AKIA)' && exit 1 || true
git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
chmod +x .githooks/pre-commit
git config core.hooksPath .githooks
# 3) 记录角色/权限事实：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用。
# 官方来源：https://www.jetbrains.com/help/junie/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-104）

| 维度 | 「在锂电池充电与保护任务中核验 JetBrains…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | JetBrains Junie（IDE 内编码代理 · JetBrains） | 适用版本 2026-12 当前版本；记录 D04-new-104 |
| 权限与审批 | 默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用… | 审批/配置/日志证据 |
| 成本与配额 | 包含在 JetBrains AI Pro/Ultimate 与部分 IDE 订阅中，按 AI credits 计量… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（在锂电池充电与保护任务中核验…） | 迁移清单与回滚提交 |

## 验收判定表：在锂电池充电与保护任务中核验…（D04-new-104）

| 检查维度 | 「在锂电池充电与保护任务中核验 JetBrains…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-104） |
| 事实来源 | 是否标注 Junie 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-104） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-104） |
| 风险样例 | 是否覆盖默认对文件修改与命令执行请求确认；可配置允许的 shell… | 反例、日志或测试用例 | 记录 D04-new-104 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-104 |

## 反例与修正（D04-new-104）

1. **误区（D04-new-104）：** 在「在锂电池充电与保护任务中核验 JetBrains Junie…」中把「围绕 JetBrains Junie 的hooks 自定义命令与门禁实战…」当口号，没有写成可执行验收标准（D04-new-104）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-new-104）：** 处理「在锂电池充电与保护任务中核验 JetBrains Junie…」时忽略默认对文件修改与命令执行请求确认；可配置允许的 shell… 的触发条件，只按顺利路径测试（D04-new-104）；**纠正：** 为 D04-new-104 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-104）：** 撰写「在锂电池充电与保护任务中核验 JetBrains Junie…」时引用未标版本的二手资料或模型自造参数，替代 Junie 文档（D04-new-104）；**纠正：** 回到 D04-new-104 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-104）：** 推进「在锂电池充电与保护任务中核验 JetBrains Junie…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-104）；**纠正：** 对 D04-new-104 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-104）：** 交付「在锂电池充电与保护任务中核验 JetBrains Junie…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-104）；**纠正：** 为 D04-new-104 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-new-104）

- [ ] 已写明「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks…」的范围、禁止项与完成定义（D04-new-104）
- [ ] 已核对 Junie 文档的版本/章节并记录核验日期 2026-12-16（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：工具窗打开 Junie，输入任务并选择… 与 JetBrains Junie（IDE 内编码代理 ·… 实际版本一致（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- [ ] 已为默认对文件修改与命令执行请求确认；可配置允许的 shell… 准备失败注入或反例检查（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）

## 延伸页面（D04-new-104）

- 同模块关联：[r04-005-tool-01-team-cost.md](r04-005-tool-01-team-cost.md)（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）

## 来源与核验日期（D04-new-104）

以下来源用于「在锂电池充电与保护任务中核验 JetBrains Junie…」口径核对（记录 D04-new-104），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Junie 文档：[https://www.jetbrains.com/help/junie/](https://www.jetbrains.com/help/junie/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- JetBrains AI 定价：[https://www.jetbrains.com/ai-ides/buy/](https://www.jetbrains.com/ai-ides/buy/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-104）（补充：见「在锂电池充电与保护任务中核验 JetBrains Junie 的hooks 自定义命令与门禁实战」）

---

**上一篇**：[JetBrains Junie 配置实录：非交互批量与多文件补丁实战（Buck 电源树）](./r04-103-tool-21-noninteractive-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[JetBrains Junie 团队策略成本与退出实战拆分与验收：电量计均衡案例](./r04-105-tool-21-team-cost.md)
