---
title: "深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截"
description: "敏感信息外发拦截：围绕 dsh (DeepSeek Harness) 在 电量计与电池均衡 任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r04", "总览与工具选型", "深化", "工具事实卡", "bms-gauge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d01-overview-tools/r04-015-tool-15-lockin.md"
fact_card: true
sources:
  - "DeepSeek 开放平台文档 · https://api-docs.deepseek.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "DeepSeek 定价 · https://api-docs.deepseek.com/quick_start/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截

这是一页可以照着执行的「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。 本页记录 D01-deepen-015：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：深化：R04 工具事实卡：dsh…（D01-deepen-015）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理 · DeepSeek） · 记录 D01-deepen-015 |
| 主题焦点 | 敏感信息外发拦截：围绕 dsh (DeepSeek Harness) 在 电量计与电池均衡 任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录 · 记录 D01-deepen-015 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh…；计费口径：Harness 本体开源免费… · 记录 D01-deepen-015 |
| 寄存器/事实/环境 | 许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…；上下文：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI… · 记录 D01-deepen-015 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-deepen-015 |
| 验收指标 | 逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-deepen-015） · 记录 D01-deepen-015 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-deepen-015 |

## 数据与来源事实（D01-deepen-015）

- **事实 1：** 工具身份：dsh (DeepSeek Harness) 属于终端 / Web / headless 编码代理，厂商 DeepSeek，适用版本 2026-12 当前版本（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- **事实 2：** 计费事实：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出 token 计费，缓存命中价更低；套餐与折扣以官网为准（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- **事实 3：** 许可事实：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- **事实 4：** 数据条款：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域，敏感代码需脱敏或走本地模型（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- **事实 5：** 上下文限制：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、Web 与 headless 三种 profile；围绕 DeepSeek 模型生态，可扩展插件与工具（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- **事实 7：** 命令示例：`npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh --version`（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- **事实 8：** 权限与沙箱：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- **事实 9：** 补充配置事实：profile 分层将基础插件、团队工具与个人偏好叠加；headless 单任务适合接入脚本与 CI，输出可作为验收证据；场景 电量计与电池均衡：SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- **事实 10：** 官方来源：DeepSeek 开放平台文档 https://api-docs.deepseek.com/；核验日期 2026-12-16（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）

## 场景拆解与适用边界：深化：R04 工具事实卡：dsh…（D01-deepen-015）

用「深化：R04 工具事实卡：dsh (DeepSeek Harness)…」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

记录 D01-deepen-015 的成本与权限边界：计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量…；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

场景补充（tool-15-lockin-secret-egress）：对象为 dsh (DeepSeek Harness)（终端 / Web /…，当前核验版本与日期是 2026-12 当前版本；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量… 记录（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）。

## 方法要点（8 条）（D01-deepen-015）

1. **范围与完成定义。** 面向「深化：R04 工具事实卡：dsh (DeepSeek Harness)…」，先签任务卡再动手：完成条件为 逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，禁止修改与 dsh (DeepSeek Harness) 的敏感信息外发拦截与 电量计与电池均衡… 无关的文件、配置与依赖。 记录 D01-deepen-015 的对象为 dsh (DeepSeek Harness)（终端 / Web / headless…，范围为 dsh (DeepSeek Harness) 的敏感信息外发拦截与 电量计与电池均衡…。
2. **输入证据与上下文。** 整理「深化：R04 工具事实卡：dsh (DeepSeek Harness)…」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批…，按需层只给与 版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图 全部排除（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）。 本页输入标识 tool-15-lockin-secret-egress，来源锚点 DeepSeek 开放平台文档，禁止噪声 旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以 版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批… 核对复位值与写后读回（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）。 核验口径 D01-deepen-015：参数 版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 记录基线，再实施与 敏感信息外发拦截：围绕 dsh (DeepSeek Harness) 在 电量计与电池均衡… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D01-deepen-015：基线命令 npm i -g @deepseek-ai/dsh（包名以官方为准），验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 dsh (DeepSeek Harness) 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期。 通过标准（D01-deepen-015）：逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；证据形态 官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）。
6. **失败模式与纠偏。** 反例排查从 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 DeepSeek 开放平台文档 核对版本（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）。 反例记录（D01-deepen-015）：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器……；次级风险 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议……（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：R04 工具事实卡：dsh (DeepSeek Harness)…」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D01-deepen-015）：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…；成本口径 计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量…（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 dsh (DeepSeek Harness) 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核… 未退化后再切换并保留回滚路径。 复查安排（D01-deepen-015）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）。

### 选型核验命令：dsh (DeepSeek Harness)（D01-deepen-015）

```bash
# 记录 D01-deepen-015｜工具：dsh (DeepSeek Harness)｜适用版本：2026-12 当前版本
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
npm i -g @deepseek-ai/dsh（包名以官方为准）
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出 token 计费，缓存命中价更低；套餐与折扣以官网为准。
#    许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。
#    数据：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域，敏感代码需脱敏或走本地模型。
# 3) 在 电量计与电池均衡 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-deepen-015.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://api-docs.deepseek.com/
```

### 选型判定矩阵（D01-deepen-015）

| 维度 | 「深化：R04 工具事实卡：dsh…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理… | 适用版本 2026-12 当前版本；记录 D01-deepen-015 |
| 权限与审批 | 按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器… | 审批/配置/日志证据 |
| 成本与配额 | Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出… | 账单或配额面板 + 人工工时 |
| 数据与合规 | DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：R04 工具事实卡：dsh…） | 迁移清单与回滚提交 |

## 风险与证据矩阵：深化：R04 工具事实卡：dsh…（D01-deepen-015）

| 检查维度 | 「深化：R04 工具事实卡：dsh (DeepSeek…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-deepen-015） |
| 事实来源 | 是否标注 DeepSeek 开放平台文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-deepen-015） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-deepen-015） |
| 风险样例 | 是否覆盖 按 profile 叠加插件包能力；支持工作目录约束与命令审批… | 反例、日志或测试用例 | 记录 D01-deepen-015 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-deepen-015 |

## 反例与修正（D01-deepen-015）

1. **误区（D01-deepen-015）：** 在「深化：R04 工具事实卡：dsh (DeepSeek…」中把「敏感信息外发拦截：围绕 dsh (DeepSeek Harness) 在…」当口号，没有写成可执行验收标准（D01-deepen-015）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D01-deepen-015）：** 处理「深化：R04 工具事实卡：dsh (DeepSeek…」时忽略 按 profile 叠加插件包能力；支持工作目录约束与命令审批… 的触发条件，只按顺利路径测试（D01-deepen-015）；**纠正：** 为 D01-deepen-015 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-deepen-015）：** 撰写「深化：R04 工具事实卡：dsh (DeepSeek…」时引用未标版本的二手资料或模型自造参数，替代 DeepSeek 开放平台文档（D01-deepen-015）；**纠正：** 回到 D01-deepen-015 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-deepen-015）：** 推进「深化：R04 工具事实卡：dsh (DeepSeek…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-deepen-015）；**纠正：** 对 D01-deepen-015 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-deepen-015）：** 交付「深化：R04 工具事实卡：dsh (DeepSeek…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-deepen-015）；**纠正：** 为 D01-deepen-015 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D01-deepen-015）

- [ ] 已写明「深化：R04 工具事实卡：dsh (DeepSeek Harness)…」的范围、禁止项与完成定义（D01-deepen-015）
- [ ] 已核对 DeepSeek 开放平台文档 的版本/章节并记录核验日期 2026-12-16（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- [ ] 已确认关键参数 版本：2026-12 当前版本；命令：npm i -g @deepseek-ai… 与 dsh (DeepSeek Harness)（终端 /… 实际版本一致（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- [ ] 已为 按 profile 叠加插件包能力；支持工作目录约束与命令审批… 准备失败注入或反例检查（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）

## 关联阅读（D01-deepen-015）

- R04 基础页：[r04-015-tool-15-lockin.md](r04-015-tool-15-lockin.md)
- 同模块关联：[r04-deepen-020-tool-20-license-compat-cn-terminology.md](r04-deepen-020-tool-20-license-compat-cn-terminology.md)（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）

## 来源与核验日期（D01-deepen-015）

以下来源用于「深化：R04 工具事实卡：dsh (DeepSeek…」口径核对（记录 D01-deepen-015），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- DeepSeek 开放平台文档：[https://api-docs.deepseek.com/](https://api-docs.deepseek.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- DeepSeek 定价：[https://api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-015）（补充：见「深化：R04 工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验——敏感信息外发拦截」）
