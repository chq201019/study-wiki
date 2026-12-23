---
title: "深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入"
description: "hooks 故障注入：对象 dsh (DeepSeek Harness) 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-067-tool-14-permission-sandbox.md"
fact_card: true
sources:
  - "DeepSeek 开放平台文档 · https://api-docs.deepseek.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "DeepSeek 定价 · https://api-docs.deepseek.com/quick_start/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入

用「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。本页记录 D04-deepen-067：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型…」，核验日期 2026-12-16。

## 本页信息卡：深化：权限审批与沙箱实战手册：dsh…（D04-deepen-067）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理 · DeepSeek） · 记录 D04-deepen-067 |
| 主题焦点 | hooks 故障注入：对象 dsh (DeepSeek Harness) 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-067 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh…；计费口径：Harness 本体开源免费… · 记录 D04-deepen-067 |
| 寄存器/事实/环境 | 许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…；上下文：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI… · 记录 D04-deepen-067 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-067 |
| 验收指标 | 逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-067） · 记录 D04-deepen-067 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-067 |

## 可核验事实清单（10 项）（D04-deepen-067）

- **事实 1：** 工具身份：dsh (DeepSeek Harness) 属于终端 / Web / headless 编码代理，厂商 DeepSeek，适用版本 2026-12 当前版本（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- **事实 2：** 计费事实：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出 token 计费，缓存命中价更低；套餐与折扣以官网为准（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- **事实 3：** 许可事实：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- **事实 4：** 数据条款：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域，敏感代码需脱敏或走本地模型（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- **事实 5：** 上下文限制：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、Web 与 headless 三种 profile；围绕 DeepSeek 模型生态，可扩展插件与工具（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- **事实 7：** 命令示例：`npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh --version`（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- **事实 8：** 权限与沙箱：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- **事实 9：** 补充配置事实：profile 分层将基础插件、团队工具与个人偏好叠加；headless 单任务适合接入脚本与 CI，输出可作为验收证据；场景过流/过温保护状态机：STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP…（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- **事实 10：** 官方来源：DeepSeek 开放平台文档 https://api-docs.deepseek.com/；核验日期 2026-12-16（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）

## 场景拆解与适用边界：深化：权限审批与沙箱实战手册：dsh…（D04-deepen-067）

这是一页可以照着执行的「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流…」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）。对 dsh (DeepSeek Harness)（终端 / Web /… 而言，特别要检查按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…… 与 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…… 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D04-deepen-067）。

记录 D04-deepen-067 的复核提示：把 DeepSeek 开放平台文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及 hooks 故障注入：对象 dsh (DeepSeek Harness)… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-14-permission-sandbox-hooks-fault。

## 关键结论与口径（D04-deepen-067）

1. **范围与完成定义。** 处理「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流…」时先把完成定义落成可执行条件：逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；改动范围限定在 dsh (DeepSeek Harness) 的权限审批与沙箱实战与过流/过温保护状态机…，不顺手重构无关模块。记录 D04-deepen-067 的对象为 dsh (DeepSeek Harness)（终端 / Web / headless…，范围为 dsh (DeepSeek Harness) 的权限审批与沙箱实战与过流/过温保护状态机…。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 DeepSeek 开放平台文档，并附许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）。本页输入标识 tool-14-permission-sandbox-hooks-fault，来源锚点 DeepSeek 开放平台文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批… 核对复位值与写后读回（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）。核验口径 D04-deepen-067：参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流…」的步骤是预检 → 最小改动 → `git diff --check && idf.py set-target esp32s3…` 验证 → 归档证据；`npm i -g @deepseek-ai/dsh（包名以官方为准）` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D04-deepen-067：基线命令 npm i -g @deepseek-ai/dsh（包名以官方为准），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流…」的通过标准不是“能跑”，而是逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-deepen-067）：逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）。反例记录（D04-deepen-067）：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器……；次级风险 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议……（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）。
7. **权限数据与成本边界。** 成本口径按计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）。边界记录（D04-deepen-067）：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…；成本口径计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量…（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）。
8. **归档复查与迁移。** 交付后写清「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流…」的适用边界、hooks 故障注入：对象 dsh (DeepSeek Harness)… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-deepen-067）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）。

### 权限审批与沙箱实战实操示例：dsh (DeepSeek Harness)（D04-deepen-067）

```bash
# 记录 D04-deepen-067｜工具：dsh (DeepSeek Harness)｜适用版本：2026-12 当前版本
# 1) 只读确认版本与当前生效配置层级
npm i -g @deepseek-ai/dsh（包名以官方为准）
# 2) 记录权限/沙箱事实：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-067-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-067.log
# 官方来源：https://api-docs.deepseek.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-067）

| 维度 | 「深化：权限审批与沙箱实战手册：dsh…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理… | 适用版本 2026-12 当前版本；记录 D04-deepen-067 |
| 权限与审批 | 按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器… | 审批/配置/日志证据 |
| 成本与配额 | Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出… | 账单或配额面板 + 人工工时 |
| 数据与合规 | DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：权限审批与沙箱实战手册：dsh…） | 迁移清单与回滚提交 |

## 检查维度对照：深化：权限审批与沙箱实战手册：dsh…（D04-deepen-067）

| 检查维度 | 「深化：权限审批与沙箱实战手册：dsh (DeepSeek…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-067） |
| 事实来源 | 是否标注 DeepSeek 开放平台文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-067） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-067） |
| 风险样例 | 是否覆盖按 profile 叠加插件包能力；支持工作目录约束与命令审批… | 反例、日志或测试用例 | 记录 D04-deepen-067 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-067 |

## 误区与纠正（D04-deepen-067）

1. **误区（D04-deepen-067）：** 在「深化：权限审批与沙箱实战手册：dsh (DeepSeek…」中把「hooks 故障注入：对象 dsh (DeepSeek Harness)…」当口号，没有写成可执行验收标准（D04-deepen-067）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D04-deepen-067）：** 处理「深化：权限审批与沙箱实战手册：dsh (DeepSeek…」时忽略按 profile 叠加插件包能力；支持工作目录约束与命令审批… 的触发条件，只按顺利路径测试（D04-deepen-067）；**纠正：** 为 D04-deepen-067 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-067）：** 撰写「深化：权限审批与沙箱实战手册：dsh (DeepSeek…」时引用未标版本的二手资料或模型自造参数，替代 DeepSeek 开放平台文档（D04-deepen-067）；**纠正：** 回到 D04-deepen-067 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-067）：** 推进「深化：权限审批与沙箱实战手册：dsh (DeepSeek…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-067）；**纠正：** 对 D04-deepen-067 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-067）：** 交付「深化：权限审批与沙箱实战手册：dsh (DeepSeek…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-067）；**纠正：** 为 D04-deepen-067 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-deepen-067）

- [ ] 已写明「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness)…」的范围、禁止项与完成定义（D04-deepen-067）
- [ ] 已核对 DeepSeek 开放平台文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai… 与 dsh (DeepSeek Harness)（终端 /… 实际版本一致（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- [ ] 已为按 profile 叠加插件包能力；支持工作目录约束与命令审批… 准备失败注入或反例检查（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）

## 深化与延伸（D04-deepen-067）

- 基础页：[r04-067-tool-14-permission-sandbox.md](r04-067-tool-14-permission-sandbox.md)
- 同模块关联：[r04-deepen-017-tool-04-permission-sandbox-team-admission.md](r04-deepen-017-tool-04-permission-sandbox-team-admission.md)（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）

## 来源与核验日期（D04-deepen-067）

以下来源用于「深化：权限审批与沙箱实战手册：dsh (DeepSeek…」口径核对（记录 D04-deepen-067），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- DeepSeek 开放平台文档：[https://api-docs.deepseek.com/](https://api-docs.deepseek.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- DeepSeek 定价：[https://api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-067）（补充：见「深化：权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状态机——hooks 故障注入」）

---

**上一篇**：[dsh (DeepSeek Harness) 配置与规则文件实战：模拟前端项目落地——配置](./r04-deepen-066-tool-14-config-rule-config-conflict.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC](./r04-deepen-068-tool-14-noninteractive-multifile-multifile-conflict.md)
