---
title: "深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档"
description: "审计证据归档：围绕 opencode 在锂电池充电与保护任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r04-014-tool-14-routing-fallback.md"
fact_card: true
sources:
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 仓库 · https://github.com/sst/opencode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档

「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」面向需要交付结果的读者：读完应能说清对象 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)）、关键参数版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"… 与如何证明结果正确。本页记录 D01-deepen-014：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 本页事实锚点：深化：写给固件团队的 opencod…（D01-deepen-014）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） · 记录 D01-deepen-014 |
| 主题焦点 | 审计证据归档：围绕 opencode 在锂电池充电与保护任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录 · 记录 D01-deepen-014 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model…；计费口径：开源免费（MIT，仓库 LICENSE… · 记录 D01-deepen-014 |
| 寄存器/事实/环境 | 许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。；权限：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；上下文：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与… · 记录 D01-deepen-014 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-deepen-014 |
| 验收指标 | 逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-deepen-014） · 记录 D01-deepen-014 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-deepen-014 |

## 可核验事实清单（D01-deepen-014）

- **事实 1：** 工具身份：opencode 属于终端编码代理 / 桌面端，厂商 opencode (SST 社区项目)，适用版本 2026-12 当前稳定版（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- **事实 2：** 计费事实：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- **事实 3：** 许可事实：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- **事实 4：** 数据条款：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- **事实 5：** 上下文限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持多家 provider（数量随版本变化，以官方文档为准）与本地模型（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- **事实 7：** 命令示例：`opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model、provider…`（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- **事实 8：** 权限与沙箱：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- **事实 9：** 补充配置事实：opencode.json 支持 \$schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- **事实 10：** 官方来源：opencode 文档 https://opencode.ai/docs/；核验日期 2026-12-16（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）

## 场景拆解与适用边界：深化：写给固件团队的 opencod…（D01-deepen-014）

「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」不假设读者已记住手册细节，因此把对象 opencode（终端编码代理 / 桌面端 · opencode (SST… 的关键寄存器/命令、来源版本与失败样例都写在本页。

从风险控制看，permission 可按 edit/bash/webfetch 设 ask/allow… 必须前置检查；同时要防止会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于……（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）。

对 tool-14-routing-fallback-audit-archive 的后续维护：关注 opencode 文档的版本更新与条款变化，定期检查 permission 可按 edit/bash/webfetch 设 ask/allow… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D01-deepen-014）。

## 核心操作要点（D01-deepen-014）

1. **范围与完成定义。** 在「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」开始前固定范围：对象是 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目…，验收以「逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D01-deepen-014 的对象为 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目…，范围为 opencode 的审计证据归档与锂电池充电与保护项目落地。
2. **输入证据与上下文。** 为「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」准备证据索引时，先列 opencode 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-14-routing-fallback-audit-archive，来源锚点 opencode 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。；权限：permission 可按 edit/bash/webfetch… 核对复位值与写后读回。核验口径 D01-deepen-014：参数版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`opencode` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）。步骤记录 D01-deepen-014：基线命令 opencode，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-014），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）。通过标准（D01-deepen-014）：逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）。
6. **失败模式与纠偏。** 反例排查从会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 opencode 文档核对版本（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）。反例记录（D01-deepen-014）：permission 可按 edit/bash/webfetch 设 ask/allow…；次级风险会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于……（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）。边界记录（D01-deepen-014）：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider……；成本口径计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-014） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）。复查安排（D01-deepen-014）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）。

### 选型核验命令：opencode（D01-deepen-014）

```bash
# 记录 D01-deepen-014｜工具：opencode｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
opencode
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费。
#    许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。
#    数据：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。
# 3) 在 锂电池充电与保护 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-deepen-014.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://opencode.ai/docs/
```

### 选型判定矩阵（D01-deepen-014）

| 维度 | 「深化：写给固件团队的 opencode…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） | 适用版本 2026-12 当前稳定版；记录 D01-deepen-014 |
| 权限与审批 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：写给固件团队的 opencode…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：深化：写给固件团队的 opencod…（D01-deepen-014）

| 检查维度 | 「深化：写给固件团队的 opencode…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-deepen-014） |
| 事实来源 | 是否标注 opencode 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-deepen-014） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-deepen-014） |
| 风险样例 | 是否覆盖 permission 可按 edit/bash/webfetch 设… | 反例、日志或测试用例 | 记录 D01-deepen-014 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-deepen-014 |

## 失败样例（D01-deepen-014）

1. **误区（D01-deepen-014）：** 在「深化：写给固件团队的 opencode 模型路由与降级策略对照表…」中把「审计证据归档：围绕 opencode 在锂电池充电与保护…」当口号，没有写成可执行验收标准（D01-deepen-014）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D01-deepen-014）：** 处理「深化：写给固件团队的 opencode 模型路由与降级策略对照表…」时忽略 permission 可按 edit/bash/webfetch… 的触发条件，只按顺利路径测试（D01-deepen-014）；**纠正：** 为 D01-deepen-014 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-deepen-014）：** 撰写「深化：写给固件团队的 opencode 模型路由与降级策略对照表…」时引用未标版本的二手资料或模型自造参数，替代 opencode 文档（D01-deepen-014）；**纠正：** 回到 D01-deepen-014 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-deepen-014）：** 推进「深化：写给固件团队的 opencode 模型路由与降级策略对照表…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-deepen-014）；**纠正：** 对 D01-deepen-014 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-deepen-014）：** 交付「深化：写给固件团队的 opencode 模型路由与降级策略对照表…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-deepen-014）；**纠正：** 为 D01-deepen-014 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D01-deepen-014）

- [ ] 已写明「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据…」的范围、禁止项与完成定义（D01-deepen-014）
- [ ] 已核对 opencode 文档的版本/章节并记录核验日期 2026-12-16（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：opencode；opencode run… 与 opencode（终端编码代理 / 桌面端 ·… 实际版本一致（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- [ ] 已为 permission 可按 edit/bash/webfetch… 准备失败注入或反例检查（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）

## 关联页面（D01-deepen-014）

- 基础页：[r04-014-tool-14-routing-fallback.md](r04-014-tool-14-routing-fallback.md)
- 同模块关联：[r04-deepen-017-tool-17-cache-billing-upgrade-regression.md](r04-deepen-017-tool-17-cache-billing-upgrade-regression.md)（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）

## 来源与核验日期（D01-deepen-014）

以下来源用于「深化：写给固件团队的 opencode…」口径核对（记录 D01-deepen-014），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-014）（补充：见「深化：写给固件团队的 opencode 模型路由与降级策略对照表——审计证据归档」）

---

**上一篇**：[Continue 本地模型与离线可用性速查：从官方来源到项目验收——规则冲突裁决](./r04-deepen-013-tool-13-local-offline-rules-conflict.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验](./r04-deepen-015-tool-15-lockin-secret-egress.md)
