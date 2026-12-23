---
title: "权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机"
description: "围绕 dsh (DeepSeek Harness) 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务过流/过温保护状态机任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "DeepSeek 开放平台文档 · https://api-docs.deepseek.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "DeepSeek 定价 · https://api-docs.deepseek.com/quick_start/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机

围绕「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「围绕 dsh (DeepSeek Harness) 的权限审批与沙箱实战（审批档位、白名单/拒绝规则…」。本页记录 D04-new-067：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型…」，核验日期 2026-12-16。

## 场景事实卡：权限审批与沙箱实战手册：dsh…（D04-new-067）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理 · DeepSeek） · 记录 D04-new-067 |
| 主题焦点 | 围绕 dsh (DeepSeek Harness) 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务过流/过温保护状态机… · 记录 D04-new-067 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh…；计费口径：Harness 本体开源免费… · 记录 D04-new-067 |
| 寄存器/事实/环境 | 许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…；上下文：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI… · 记录 D04-new-067 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-067 |
| 验收指标 | 逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-067） · 记录 D04-new-067 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-067 |

## 10 条具体事实（D04-new-067）

- **事实 1：** 工具身份：dsh (DeepSeek Harness) 属于终端 / Web / headless 编码代理，厂商 DeepSeek，适用版本 2026-12 当前版本（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- **事实 2：** 计费事实：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出 token 计费，缓存命中价更低；套餐与折扣以官网为准（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- **事实 3：** 许可事实：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- **事实 4：** 数据条款：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域，敏感代码需脱敏或走本地模型（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- **事实 5：** 上下文限制：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、Web 与 headless 三种 profile；围绕 DeepSeek 模型生态，可扩展插件与工具（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- **事实 7：** 命令示例：`npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh --version`（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- **事实 8：** 权限与沙箱：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- **事实 9：** 补充配置事实：profile 分层将基础插件、团队工具与个人偏好叠加；headless 单任务适合接入脚本与 CI，输出可作为验收证据；场景过流/过温保护状态机：STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP…（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- **事实 10：** 官方来源：DeepSeek 开放平台文档 https://api-docs.deepseek.com/；核验日期 2026-12-16（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）

## 场景拆解与适用边界：权限审批与沙箱实战手册：dsh…（D04-new-067）

这是一页可以照着执行的「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流…」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

团队复用时，把 tool-14-permission-sandbox 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器……、DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…… 与成本口径计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量…，避免同类问题在 dsh (DeepSeek Harness)（终端 / Web /… 上重复出现。

对 tool-14-permission-sandbox 的后续维护：关注 DeepSeek 开放平台文档的版本更新与条款变化，定期检查按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-new-067）。

## 落地步骤要点（D04-new-067）

1. **范围与完成定义。** 把「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流…」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D04-new-067 的对象为 dsh (DeepSeek Harness)（终端 / Web / headless…，范围为 dsh (DeepSeek Harness) 的权限审批与沙箱实战与过流/过温保护状态机…。
2. **输入证据与上下文。** 整理「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流…」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批…，按需层只给与版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）。本页输入标识 tool-14-permission-sandbox，来源锚点 DeepSeek 开放平台文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前版本；核验日期：2026-12-16），再引用许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批… 与版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）。核验口径 D04-new-067：参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 记录基线，再实施与围绕 dsh (DeepSeek Harness) 的权限审批与沙箱实战（审批档位、白名单… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-new-067：基线命令 npm i -g @deepseek-ai/dsh（包名以官方为准），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 对「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流…」的验收把在过流/过温保护状态机项目运行 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 并保存版本… 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-067）。通过标准（D04-new-067）：逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）。
6. **失败模式与纠偏。** 重点检查按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…… 与 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）。反例记录（D04-new-067）：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器……；次级风险 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议……（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）。边界记录（D04-new-067）：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…；成本口径计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量…（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）。
8. **归档复查与迁移。** 交付后写清「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流…」的适用边界、围绕 dsh (DeepSeek Harness) 的权限审批与沙箱实战（审批档位、白名单… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-new-067）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）。

### 权限审批与沙箱实战实操示例：dsh (DeepSeek Harness)（D04-new-067）

```bash
# 记录 D04-new-067｜工具：dsh (DeepSeek Harness)｜适用版本：2026-12 当前版本
# 1) 只读确认版本与当前生效配置层级
npm i -g @deepseek-ai/dsh（包名以官方为准）
# 2) 记录权限/沙箱事实：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-067-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-067.log
# 官方来源：https://api-docs.deepseek.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-067）

| 维度 | 「权限审批与沙箱实战手册：dsh…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理… | 适用版本 2026-12 当前版本；记录 D04-new-067 |
| 权限与审批 | 按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器… | 审批/配置/日志证据 |
| 成本与配额 | Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出… | 账单或配额面板 + 人工工时 |
| 数据与合规 | DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（权限审批与沙箱实战手册：dsh…） | 迁移清单与回滚提交 |

## 验收判定表：权限审批与沙箱实战手册：dsh…（D04-new-067）

| 检查维度 | 「权限审批与沙箱实战手册：dsh (DeepSeek…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-067） |
| 事实来源 | 是否标注 DeepSeek 开放平台文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-067） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-067） |
| 风险样例 | 是否覆盖按 profile 叠加插件包能力；支持工作目录约束与命令审批… | 反例、日志或测试用例 | 记录 D04-new-067 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-067 |

## 反模式提醒（D04-new-067）

1. **误区（D04-new-067）：** 在「权限审批与沙箱实战手册：dsh (DeepSeek…」中把「围绕 dsh (DeepSeek Harness) 的权限审批与沙箱实战…」当口号，没有写成可执行验收标准（D04-new-067）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D04-new-067）：** 处理「权限审批与沙箱实战手册：dsh (DeepSeek…」时忽略按 profile 叠加插件包能力；支持工作目录约束与命令审批… 的触发条件，只按顺利路径测试（D04-new-067）；**纠正：** 为 D04-new-067 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-067）：** 撰写「权限审批与沙箱实战手册：dsh (DeepSeek…」时引用未标版本的二手资料或模型自造参数，替代 DeepSeek 开放平台文档（D04-new-067）；**纠正：** 回到 D04-new-067 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-067）：** 推进「权限审批与沙箱实战手册：dsh (DeepSeek…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-067）；**纠正：** 对 D04-new-067 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-067）：** 交付「权限审批与沙箱实战手册：dsh (DeepSeek…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-067）；**纠正：** 为 D04-new-067 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-new-067）

- [ ] 已写明「权限审批与沙箱实战手册：dsh (DeepSeek Harness) ×…」的范围、禁止项与完成定义（D04-new-067）
- [ ] 已核对 DeepSeek 开放平台文档的版本/章节并记录核验日期 2026-12-16（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai… 与 dsh (DeepSeek Harness)（终端 /… 实际版本一致（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- [ ] 已为按 profile 叠加插件包能力；支持工作目录约束与命令审批… 准备失败注入或反例检查（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）

## 延伸页面（D04-new-067）

- 配套深化页：[r04-deepen-067-tool-14-permission-sandbox-hooks-fault.md](r04-deepen-067-tool-14-permission-sandbox-hooks-fault.md)
- 同模块关联：[r04-008-tool-02-noninteractive-multifile.md](r04-008-tool-02-noninteractive-multifile.md)（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）

## 来源与核验日期（D04-new-067）

以下来源用于「权限审批与沙箱实战手册：dsh (DeepSeek…」口径核对（记录 D04-new-067），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- DeepSeek 开放平台文档：[https://api-docs.deepseek.com/](https://api-docs.deepseek.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- DeepSeek 定价：[https://api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-067）（补充：见「权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机」）

---

**上一篇**：[dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地](./r04-066-tool-14-config-rule.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形](./r04-068-tool-14-noninteractive-multifile.md)
