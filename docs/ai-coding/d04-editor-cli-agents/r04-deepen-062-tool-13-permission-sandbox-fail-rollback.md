---
title: "深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截"
description: "失败回退与越权拦截：对象 opencode 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "motor-encoder"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-062-tool-13-permission-sandbox.md"
fact_card: true
sources:
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 仓库 · https://github.com/sst/opencode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截

用「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。本页记录 D04-deepen-062：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：权限审批与沙箱实战手册…（D04-deepen-062）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） · 记录 D04-deepen-062 |
| 主题焦点 | 失败回退与越权拦截：对象 opencode 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-062 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model…；计费口径：开源免费（MIT，仓库 LICENSE… · 记录 D04-deepen-062 |
| 寄存器/事实/环境 | 许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。；权限：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；上下文：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与… · 记录 D04-deepen-062 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-062 |
| 验收指标 | 逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-062） · 记录 D04-deepen-062 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-062 |

## 具体事实（10 项）（D04-deepen-062）

- **事实 1：** 工具身份：opencode 属于终端编码代理 / 桌面端，厂商 opencode (SST 社区项目)，适用版本 2026-12 当前稳定版（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- **事实 2：** 计费事实：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- **事实 3：** 许可事实：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- **事实 4：** 数据条款：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- **事实 5：** 上下文限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持多家 provider（数量随版本变化，以官方文档为准）与本地模型（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- **事实 7：** 命令示例：`opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model、provider…`（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- **事实 8：** 权限与沙箱：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- **事实 9：** 补充配置事实：opencode.json 支持 \$schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则；场景电机编码器与速度环：STM32G4 TIM2_CCMR/CCER/CNT/ARR 编码器模式；ESP32-S3 PCNT 计数与限值；RP2040 PIO…（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- **事实 10：** 官方来源：opencode 文档 https://opencode.ai/docs/；核验日期 2026-12-16（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）

## 场景拆解与适用边界：深化：权限审批与沙箱实战手册…（D04-deepen-062）

把「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

若要把本页 tool-13-permission-sandbox-fail-rollback 迁移到新芯片、新 SDK 或新工具版本，先重跑 git diff --check && idf.py set-target esp32s3… 与关键边界样例，确认 permission 可按 edit/bash/webfetch 设 ask/allow… 与会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于…… 的检查仍然有效，再更新来源日期与适用版本（D04-deepen-062）。

场景补充（tool-13-permission-sandbox-fail-rollback）：对象为 opencode（终端编码代理 / 桌面端 · opencode (SST…，当前核验版本与日期是 2026-12 当前稳定版；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时… 记录（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）。

## 关键要点（8 条）（D04-deepen-062）

1. **范围与完成定义。** 面向「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」，先签任务卡再动手：完成条件为逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…，禁止修改与 opencode 的权限审批与沙箱实战与电机编码器与速度环项目落地无关的文件、配置与依赖。记录 D04-deepen-062 的对象为 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目…，范围为 opencode 的权限审批与沙箱实战与电机编码器与速度环项目落地。
2. **输入证据与上下文。** 把 opencode 文档的官方章节与本地命令输出放在同一证据目录，按 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目… 的版本过滤；与失败回退与越权拦截：对象 opencode 的权限审批与沙箱实战，补权限实测、失败回退… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-13-permission-sandbox-fail-rollback，来源锚点 opencode 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth…；寄存器/配置项按许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）。；权限：permission 可按 edit/bash/webfetch… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）。核验口径 D04-deepen-062：参数版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `opencode` 记录基线，再实施与失败回退与越权拦截：对象 opencode 的权限审批与沙箱实战，补权限实测、失败回退… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-deepen-062：基线命令 opencode，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 对「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」的验收把在电机编码器与速度环项目运行 `opencode` 并保存版本、配置、权限输出，对照官方来源日期 2026-12-16 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-062）。通过标准（D04-deepen-062）：逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 permission 可按 edit/bash/webfetch 设 ask/allow… 做一次故障注入，确认失败可复现且修复真实生效。反例记录（D04-deepen-062）：permission 可按 edit/bash/webfetch 设 ask/allow…；次级风险会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于……（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-deepen-062）：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider……；成本口径计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-062） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）。复查安排（D04-deepen-062）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）。

### 权限审批与沙箱实战实操示例：opencode（D04-deepen-062）

```bash
# 记录 D04-deepen-062｜工具：opencode｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本与当前生效配置层级
opencode
# 2) 记录权限/沙箱事实：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-062-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-062.log
# 官方来源：https://opencode.ai/docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-062）

| 维度 | 「深化：权限审批与沙箱实战手册：opencode…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） | 适用版本 2026-12 当前稳定版；记录 D04-deepen-062 |
| 权限与审批 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：权限审批与沙箱实战手册…） | 迁移清单与回滚提交 |

## 核对矩阵：深化：权限审批与沙箱实战手册…（D04-deepen-062）

| 检查维度 | 「深化：权限审批与沙箱实战手册：opencode ×…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-062） |
| 事实来源 | 是否标注 opencode 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-062） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-062） |
| 风险样例 | 是否覆盖 permission 可按 edit/bash/webfetch 设… | 反例、日志或测试用例 | 记录 D04-deepen-062 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-062 |

## 反例与修正（D04-deepen-062）

1. **误区（D04-deepen-062）：** 在「深化：权限审批与沙箱实战手册：opencode ×…」中把「失败回退与越权拦截：对象 opencode 的权限审批与沙箱实战，补权限实测…」当口号，没有写成可执行验收标准（D04-deepen-062）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-062）：** 处理「深化：权限审批与沙箱实战手册：opencode ×…」时忽略 permission 可按 edit/bash/webfetch… 的触发条件，只按顺利路径测试（D04-deepen-062）；**纠正：** 为 D04-deepen-062 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-062）：** 撰写「深化：权限审批与沙箱实战手册：opencode ×…」时引用未标版本的二手资料或模型自造参数，替代 opencode 文档（D04-deepen-062）；**纠正：** 回到 D04-deepen-062 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-062）：** 推进「深化：权限审批与沙箱实战手册：opencode ×…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-062）；**纠正：** 对 D04-deepen-062 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-062）：** 交付「深化：权限审批与沙箱实战手册：opencode ×…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-062）；**纠正：** 为 D04-deepen-062 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D04-deepen-062）

- [ ] 已写明「深化：权限审批与沙箱实战手册：opencode ×…」的范围、禁止项与完成定义（D04-deepen-062）
- [ ] 已核对 opencode 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：opencode；opencode run… 与 opencode（终端编码代理 / 桌面端 ·… 实际版本一致（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- [ ] 已为 permission 可按 edit/bash/webfetch… 准备失败注入或反例检查（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）

## 延伸阅读（D04-deepen-062）

- 基础页：[r04-062-tool-13-permission-sandbox.md](r04-062-tool-13-permission-sandbox.md)
- 同模块关联：[r04-deepen-002-tool-01-permission-sandbox-fail-rollback.md](r04-deepen-002-tool-01-permission-sandbox-fail-rollback.md)（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）

## 来源与核验日期（D04-deepen-062）

以下来源用于「深化：权限审批与沙箱实战手册：opencode ×…」口径核对（记录 D04-deepen-062），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-062）（补充：见「深化：权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截」）

---

**上一篇**：[opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘](./r04-deepen-061-tool-13-config-rule-perm-audit.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[opencode 配置实录：非交互批量与多文件补丁实战（模拟前端）——成本耗时实测对比](./r04-deepen-063-tool-13-noninteractive-multifile-cost-time.md)
