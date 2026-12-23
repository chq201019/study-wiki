---
title: "JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地"
description: "围绕 JetBrains Junie 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 ADC 采样与校准任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "adc-sample"]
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

# JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地

「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」不假设读者已记住手册细节，因此把对象 JetBrains Junie（IDE 内编码代理 · JetBrains） 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D04-new-101：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 工程锚点表：JetBrains Junie…（D04-new-101）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | JetBrains Junie（IDE 内编码代理 · JetBrains） · 记录 D04-new-101 |
| 主题焦点 | 围绕 JetBrains Junie 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 ADC 采样与校准任务 · 记录 D04-new-101 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file 引用上下文；在设置中配置 Junie 的模型与审批行为。；计费口径：包含在 JetBrains AI Pro… · 记录 D04-new-101 |
| 寄存器/事实/环境 | 许可：专有商业软件（JetBrains 条款）。；权限：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用…；上下文：读取项目索引、文件、任务上下文与 IDE 诊断；长任务以计划-执行-验证循环推进，受模型窗口限制。· 记录 D04-new-101 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-101 |
| 验收指标 | 逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-101） · 记录 D04-new-101 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-101 |

## 核验事实列表（D04-new-101）

- **事实 1：** 工具身份：JetBrains Junie 属于IDE 内编码代理，厂商 JetBrains，适用版本 2026-12 当前版本（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 2：** 计费事实：包含在 JetBrains AI Pro/Ultimate 与部分 IDE 订阅中，按 AI credits 计量；独立配额与超量计费以官网购买页为准（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 3：** 许可事实：专有商业软件（JetBrains 条款）（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 4：** 数据条款：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI 企业设置控制数据留存与模型选择（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 5：** 上下文限制：读取项目索引、文件、任务上下文与 IDE 诊断；长任务以计划-执行-验证循环推进，受模型窗口限制（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 6：** 平台与模型：JetBrains 全系 IDE；支持云端模型与部分本地模型配置；提供 Junie CLI（抢先体验，以文档为准）（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 7：** 命令示例：`工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file 引用上下文；在设置中配置 Junie 的模型与审批行为`（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 8：** 权限与沙箱：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 9：** 补充配置事实：支持项目级 Guidelines（.junie/guidelines.md 等）、自定义命令与 MCP；与 IDE 重构/测试运行器深度集成；场景 ADC 采样与校准：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- **事实 10：** 官方来源：Junie 文档 https://www.jetbrains.com/help/junie/；核验日期 2026-12-16（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）

## 场景拆解与适用边界：JetBrains Junie…（D04-new-101）

本页从工程落地角度拆解「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」，把「围绕 JetBrains Junie 的配置与规则文件实战（安装、项目规则文件…」转成可执行的输入、动作、产物与证据，覆盖 JetBrains Junie（IDE 内编码代理 · JetBrains）。

若要把本页 tool-21-config-rule 迁移到新芯片、新 SDK 或新工具版本，先重跑 git diff --check && idf.py set-target esp32s3… 与关键边界样例，确认默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave… 与代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过…… 的检查仍然有效，再更新来源日期与适用版本（D04-new-101）。

对 tool-21-config-rule 的后续维护：关注 Junie 文档的版本更新与条款变化，定期检查默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-new-101）。

## 交付要点（8 条）（D04-new-101）

1. **范围与完成定义。** 处理「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」时先把完成定义落成可执行条件：逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；改动范围限定在 JetBrains Junie 的配置与规则文件实战与 ADC 采样与校准项目落地，不顺手重构无关模块。记录 D04-new-101 的对象为 JetBrains Junie（IDE 内编码代理 · JetBrains），范围为 JetBrains Junie 的配置与规则文件实战与 ADC 采样与校准项目落地。
2. **输入证据与上下文。** 上下文从 Junie 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与围绕 JetBrains Junie 的配置与规则文件实战（安装、项目规则文件… 直接相关的行号窗口。本页输入标识 tool-21-config-rule，来源锚点 Junie 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」涉及的核心事实包括版本：2026-12 当前版本；命令：工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file… 与许可：专有商业软件（JetBrains 条款）。；权限：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D04-new-101：参数版本：2026-12 当前版本；命令：工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`工具窗打开 Junie，输入任务并选择 Plan/Execute` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）。步骤记录 D04-new-101：基线命令工具窗打开 Junie，输入任务并选择 Plan/Execute，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 以 `git diff --check && idf.py set-target esp32s3…` 为主验证命令，记录 JetBrains Junie 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）。通过标准（D04-new-101）：逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）。
6. **失败模式与纠偏。** 重点检查默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave… 与代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）。反例记录（D04-new-101）：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave…；次级风险代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过……（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）。
7. **权限数据与成本边界。** 成本口径按计费口径：包含在 JetBrains AI Pro/Ultimate 与部分…；按任务记录调用量、返工与人工复核工时… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）。边界记录（D04-new-101）：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains……；成本口径计费口径：包含在 JetBrains AI Pro/Ultimate 与部分…；按任务记录调用量、返工与人工复核工时…（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）。复查安排（D04-new-101）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）。

### 配置与规则文件实战实操示例：JetBrains Junie（D04-new-101）

```bash
# 记录 D04-new-101｜工具：JetBrains Junie｜适用版本：2026-12 当前版本
# 1) 只读确认版本与配置生效层级
工具窗打开 Junie，输入任务并选择 Plan/Execute
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## ADC 采样与校准 任务规则（D04-new-101）
- 先读规格与官方手册：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040…
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：支持项目级 Guidelines（.junie/guidelines.md 等）、自定义命令与 MCP；与 IDE 重构/测试运行器深度集成。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-101.log
# 官方来源：https://www.jetbrains.com/help/junie/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-101）

| 维度 | 「JetBrains Junie…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | JetBrains Junie（IDE 内编码代理 · JetBrains） | 适用版本 2026-12 当前版本；记录 D04-new-101 |
| 权限与审批 | 默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用… | 审批/配置/日志证据 |
| 成本与配额 | 包含在 JetBrains AI Pro/Ultimate 与部分 IDE 订阅中，按 AI credits 计量… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（JetBrains Junie…） | 迁移清单与回滚提交 |

## 风险矩阵：JetBrains Junie…（D04-new-101）

| 检查维度 | 「JetBrains Junie 配置与规则文件实战…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-101） |
| 事实来源 | 是否标注 Junie 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-101） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-101） |
| 风险样例 | 是否覆盖默认对文件修改与命令执行请求确认；可配置允许的 shell… | 反例、日志或测试用例 | 记录 D04-new-101 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-101 |

## 反模式提醒（D04-new-101）

1. **误区（D04-new-101）：** 在「JetBrains Junie 配置与规则文件实战：ADC…」中把「围绕 JetBrains Junie 的配置与规则文件实战（安装…」当口号，没有写成可执行验收标准（D04-new-101）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 JetBrains Junie 的价格档位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-new-101）：** 处理「JetBrains Junie 配置与规则文件实战：ADC…」时忽略默认对文件修改与命令执行请求确认；可配置允许的 shell… 的触发条件，只按顺利路径测试（D04-new-101）；**纠正：** 为 D04-new-101 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-101）：** 撰写「JetBrains Junie 配置与规则文件实战：ADC…」时引用未标版本的二手资料或模型自造参数，替代 Junie 文档（D04-new-101）；**纠正：** 回到 D04-new-101 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-101）：** 推进「JetBrains Junie 配置与规则文件实战：ADC…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-101）；**纠正：** 对 D04-new-101 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-101）：** 交付「JetBrains Junie 配置与规则文件实战：ADC…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-101）；**纠正：** 为 D04-new-101 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D04-new-101）

- [ ] 已写明「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」的范围、禁止项与完成定义（D04-new-101）
- [ ] 已核对 Junie 文档的版本/章节并记录核验日期 2026-12-16（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：工具窗打开 Junie，输入任务并选择… 与 JetBrains Junie（IDE 内编码代理 ·… 实际版本一致（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已为默认对文件修改与命令执行请求确认；可配置允许的 shell… 准备失败注入或反例检查（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）

## 参考与互链（D04-new-101）

- 配套深化页：[r04-deepen-101-tool-21-config-rule-team-admission.md](r04-deepen-101-tool-21-config-rule-team-admission.md)
- 同模块关联：[r04-111-tool-23-config-rule.md](r04-111-tool-23-config-rule.md)（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）

## 来源与核验日期（D04-new-101）

以下来源用于「JetBrains Junie 配置与规则文件实战：ADC…」口径核对（记录 D04-new-101），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Junie 文档：[https://www.jetbrains.com/help/junie/](https://www.jetbrains.com/help/junie/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- JetBrains AI 定价：[https://www.jetbrains.com/ai-ides/buy/](https://www.jetbrains.com/ai-ides/buy/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-101）（补充：见「JetBrains Junie 配置与规则文件实战：ADC 采样校准项目落地」）

---

**上一篇**：[JetBrains AI Assistant 团队策略成本与退出实战拆分与验收：Buck 电源树](./r04-100-tool-20-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：JetBrains Junie × PWM 死区与互补输出](./r04-102-tool-21-permission-sandbox.md)
