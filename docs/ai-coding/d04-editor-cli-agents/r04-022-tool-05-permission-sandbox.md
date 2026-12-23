---
title: "权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒"
description: "围绕 GitHub Copilot CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务上电时序与低功耗唤醒任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-bringup"]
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

# 权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒

用「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。本页记录 D04-new-022：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令…」，核验日期 2026-12-16。

## 本页信息卡：权限审批与沙箱实战手册：GitHub…（D04-new-022）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot CLI（终端编码代理 · GitHub） · 记录 D04-new-022 |
| 主题焦点 | 围绕 GitHub Copilot CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务上电时序与低功耗唤醒任务 · 记录 D04-new-022 |
| 关键参数/锚点 | 版本：2026-12 当前公开版；命令：copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；/login 登录。；计费口径：随 Copilot Pro… · 记录 D04-new-022 |
| 寄存器/事实/环境 | 许可：专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发。；权限：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用…；上下文：上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用… · 记录 D04-new-022 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-022 |
| 验收指标 | 逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-022） · 记录 D04-new-022 |
| 适用版本/核验日期 | 2026-12 当前公开版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-022 |

## 可核验事实清单（10 项）（D04-new-022）

- **事实 1：** 工具身份：GitHub Copilot CLI 属于终端编码代理，厂商 GitHub，适用版本 2026-12 当前公开版（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- **事实 2：** 计费事实：随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量；超额与额外模型使用按官网说明计费（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- **事实 3：** 许可事实：专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- **事实 4：** 数据条款：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- **事实 5：** 上下文限制：上下文包含当前仓库、会话历史与工具输出；长会话可 /compact，/context 查看占用，具体窗口随所选模型变化（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；需要 GitHub 账户或令牌认证，可接入 MCP 工具（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- **事实 7：** 命令示例：`copilot --version；copilot -p "修复 lint"；/model 切换模型；/allow-tool 授权工具；/login 登录`（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- **事实 8：** 权限与沙箱：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool 控制…（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- **事实 9：** 补充配置事实：支持 AGENTS.md/自定义指令、MCP 服务器与 --allow-tool 'shell(git:*)' 细粒度授权；CLI 与 IDE Copilot 共享账户策略；场景上电时序与低功耗唤醒：PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- **事实 10：** 官方来源：Copilot CLI 文档 https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli；核验日期 2026-12-16（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）

## 场景拆解与适用边界：权限审批与沙箱实战手册：GitHub…（D04-new-022）

面对「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 GitHub Copilot CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则…」展开。

本页 tool-05-permission-sandbox 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及围绕 GitHub Copilot CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则… 的寄存器、时序或电气参数必须回到 Copilot CLI 文档核对并标注验证方式（D04-new-022）。

若本页 tool-05-permission-sandbox 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 Copilot CLI 文档核对版本/章节 → 用 git diff --check && idf.py set-target esp32s3… 构造最小回归断言。修复后在记录 D04-new-022 中写明旧结论、新结论与复查日期。

## 关键结论与口径（D04-new-022）

1. **范围与完成定义。** 处理「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」时先把完成定义落成可执行条件：逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；改动范围限定在 GitHub Copilot CLI 的权限审批与沙箱实战与上电时序与低功耗唤醒项目落地，不顺手重构无关模块。记录 D04-new-022 的对象为 GitHub Copilot CLI（终端编码代理 · GitHub），范围为 GitHub Copilot CLI 的权限审批与沙箱实战与上电时序与低功耗唤醒项目落地。
2. **输入证据与上下文。** 为「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」准备证据索引时，先列 Copilot CLI 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前公开版；命令：copilot --version；copilot -p "修复 lint"；… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-05-permission-sandbox，来源锚点 Copilot CLI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前公开版；核验日期：2026-12-16），再引用许可：专有商业软件（GitHub 条款），通过 npm 包 @github/copilot 分发（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）。；权限：默认对写文件与执行命令请求确认… 与版本：2026-12 当前公开版；命令：copilot --version；copilot -p "修复 lint"；…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）。核验口径 D04-new-022：参数版本：2026-12 当前公开版；命令：copilot --version；copilot -p "修复 lint"；…；手册依据 2026-12 当前公开版；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `copilot --version` 记录基线，再实施与围绕 GitHub Copilot CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-new-022：基线命令 copilot --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 对「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」的验收把在上电时序与低功耗唤醒项目运行 `copilot --version` 并保存版本、配置、权限输出，对照官方来源日期… 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-022）。通过标准（D04-new-022）：逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）。
6. **失败模式与纠偏。** 重点检查默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险）… 与遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）。反例记录（D04-new-022）：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险）…；次级风险遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型……（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）。
7. **权限数据与成本边界。** 成本口径按计费口径：随 Copilot Pro/Pro+/Business…；按任务记录调用量、返工与人工复核工时… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）。边界记录（D04-new-022）：遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型…；固件镜像…；成本口径计费口径：随 Copilot Pro/Pro+/Business…；按任务记录调用量、返工与人工复核工时…（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）。
8. **归档复查与迁移。** 交付后写清「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」的适用边界、围绕 GitHub Copilot CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-new-022）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前公开版；核验日期：2026-12-16（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）。

### 权限审批与沙箱实战实操示例：GitHub Copilot CLI（D04-new-022）

```bash
# 记录 D04-new-022｜工具：GitHub Copilot CLI｜适用版本：2026-12 当前公开版
# 1) 只读确认版本与当前生效配置层级
copilot --version
# 2) 记录权限/沙箱事实：默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用；目录与工具级权限通过 /allow-tool、--deny-tool 控制。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-022-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-022.log
# 官方来源：https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-022）

| 维度 | 「权限审批与沙箱实战手册：GitHub…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | GitHub Copilot CLI（终端编码代理 · GitHub） | 适用版本 2026-12 当前公开版；记录 D04-new-022 |
| 权限与审批 | 默认对写文件与执行命令请求确认；--allow-all-tools 可放开全部工具（高风险），企业策略可禁用… | 审批/配置/日志证据 |
| 成本与配额 | 随 Copilot Pro/Pro+/Business/Enterprise 订阅提供用量，按请求/额度计量… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 遵循 GitHub Copilot 数据处理条款；企业策略可限制 CLI 使用与模型，敏感仓库需核对组织启用开关。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（权限审批与沙箱实战手册：GitHub…） | 迁移清单与回滚提交 |

## 检查维度对照：权限审批与沙箱实战手册：GitHub…（D04-new-022）

| 检查维度 | 「权限审批与沙箱实战手册：GitHub Copilot…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-022） |
| 事实来源 | 是否标注 Copilot CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-022） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-022） |
| 风险样例 | 是否覆盖默认对写文件与执行命令请求确认；--allow-all-tools… | 反例、日志或测试用例 | 记录 D04-new-022 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-022 |

## 失败样例（D04-new-022）

1. **误区（D04-new-022）：** 在「权限审批与沙箱实战手册：GitHub Copilot CLI ×…」中把「围绕 GitHub Copilot CLI 的权限审批与沙箱实战（审批档位…」当口号，没有写成可执行验收标准（D04-new-022）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 GitHub Copilot CLI 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D04-new-022）：** 处理「权限审批与沙箱实战手册：GitHub Copilot CLI ×…」时忽略默认对写文件与执行命令请求确认；--allow-all-tool… 的触发条件，只按顺利路径测试（D04-new-022）；**纠正：** 为 D04-new-022 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-022）：** 撰写「权限审批与沙箱实战手册：GitHub Copilot CLI ×…」时引用未标版本的二手资料或模型自造参数，替代 Copilot CLI 文档（D04-new-022）；**纠正：** 回到 D04-new-022 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-022）：** 推进「权限审批与沙箱实战手册：GitHub Copilot CLI ×…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-022）；**纠正：** 对 D04-new-022 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-022）：** 交付「权限审批与沙箱实战手册：GitHub Copilot CLI ×…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-022）；**纠正：** 为 D04-new-022 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D04-new-022）

- [ ] 已写明「权限审批与沙箱实战手册：GitHub Copilot CLI ×…」的范围、禁止项与完成定义（D04-new-022）
- [ ] 已核对 Copilot CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- [ ] 已确认关键参数版本：2026-12 当前公开版；命令：copilot --version… 与 GitHub Copilot CLI（终端编码代理 ·… 实际版本一致（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- [ ] 已为默认对写文件与执行命令请求确认；--allow-all-tool… 准备失败注入或反例检查（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）

## 深化与延伸（D04-new-022）

- 配套深化页：[r04-deepen-022-tool-05-permission-sandbox-migration-drill.md](r04-deepen-022-tool-05-permission-sandbox-migration-drill.md)
- 同模块关联：[r04-102-tool-21-permission-sandbox.md](r04-102-tool-21-permission-sandbox.md)（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）

## 来源与核验日期（D04-new-022）

以下来源用于「权限审批与沙箱实战手册：GitHub Copilot CLI…」口径核对（记录 D04-new-022），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-022）（补充：见「权限审批与沙箱实战手册：GitHub Copilot CLI × 上电时序与低功耗唤醒」）

---

**上一篇**：[GitHub Copilot CLI 配置与规则文件实战：DAC 波形项目落地](./r04-021-tool-05-config-rule.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot CLI 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）](./r04-023-tool-05-noninteractive-multifile.md)
