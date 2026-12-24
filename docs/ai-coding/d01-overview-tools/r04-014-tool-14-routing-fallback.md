---
title: "写给固件团队的 opencode 模型路由与降级策略对照表"
description: "围绕 opencode 核验模型路由与降级策略并映射到锂电池充电与保护任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 仓库 · https://github.com/sst/opencode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 写给固件团队的 opencode 模型路由与降级策略对照表

这是一页可以照着执行的「写给固件团队的 opencode 模型路由与降级策略对照表」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D01-new-014：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 本页信息卡：写给固件团队的 opencode…（D01-new-014）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） · 记录 D01-new-014 |
| 主题焦点 | 围绕 opencode 核验模型路由与降级策略并映射到锂电池充电与保护任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源 · 记录 D01-new-014 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model…；计费口径：开源免费（MIT，仓库 LICENSE… · 记录 D01-new-014 |
| 寄存器/事实/环境 | 许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。；权限：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；上下文：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与… · 记录 D01-new-014 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-new-014 |
| 验收指标 | 逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-new-014） · 记录 D01-new-014 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-new-014 |

## 可核验事实清单（10 项）（D01-new-014）

- **事实 1：** 工具身份：opencode 属于终端编码代理 / 桌面端，厂商 opencode (SST 社区项目)，适用版本 2026-12 当前稳定版（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- **事实 2：** 计费事实：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- **事实 3：** 许可事实：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- **事实 4：** 数据条款：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- **事实 5：** 上下文限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持多家 provider（数量随版本变化，以官方文档为准）与本地模型（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- **事实 7：** 命令示例：`opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model、provider…`（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- **事实 8：** 权限与沙箱：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- **事实 9：** 补充配置事实：opencode.json 支持 \$schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- **事实 10：** 官方来源：opencode 文档 https://opencode.ai/docs/；核验日期 2026-12-16（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）

## 场景拆解与适用边界：写给固件团队的 opencode…（D01-new-014）

围绕「写给固件团队的 opencode 模型路由与降级策略对照表」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「围绕 opencode 核验模型路由与降级策略并映射到锂电池充电与保护任务：价格档位…」。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）。对 opencode（终端编码代理 / 桌面端 · opencode (SST… 而言，特别要检查 permission 可按 edit/bash/webfetch 设 ask/allow… 与会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于…… 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D01-new-014）。

场景补充（tool-14-routing-fallback）：对象为 opencode（终端编码代理 / 桌面端 · opencode (SST…，当前核验版本与日期是 2026-12 当前稳定版；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时… 记录（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）。

## 关键结论与口径（D01-new-014）

1. **范围与完成定义。** 「写给固件团队的 opencode 模型路由与降级策略对照表」的第一项约束是写清目标与禁止项：只围绕围绕 opencode 核验模型路由与降级策略并映射到锂电池充电与保护任务：价格档位… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D01-new-014 的对象为 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目…，范围为 opencode 的模型路由与降级策略与锂电池充电与保护项目落地。
2. **输入证据与上下文。** 上下文从 opencode 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与围绕 opencode 核验模型路由与降级策略并映射到锂电池充电与保护任务：价格档位… 直接相关的行号窗口。本页输入标识 tool-14-routing-fallback，来源锚点 opencode 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 把「写给固件团队的 opencode 模型路由与降级策略对照表」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D01-new-014：参数版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`opencode` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）。步骤记录 D01-new-014：基线命令 opencode，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「写给固件团队的 opencode 模型路由与降级策略对照表」的验收把在锂电池充电与保护项目运行 `opencode` 并保存版本、配置、权限输出，对照官方来源日期 2026-12-16 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-014）。通过标准（D01-new-014）：逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）。
6. **失败模式与纠偏。** 最常见失误是把 permission 可按 edit/bash/webfetch 设 ask/allow… 当成小问题跳过，结果在 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）。反例记录（D01-new-014）：permission 可按 edit/bash/webfetch 设 ask/allow…；次级风险会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于……（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）。边界记录（D01-new-014）：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider……；成本口径计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时…（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-014） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）。复查安排（D01-new-014）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）。

### 选型核验命令：opencode（D01-new-014）

```bash
# 记录 D01-new-014｜工具：opencode｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
opencode
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费。
#    许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。
#    数据：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。
# 3) 在 锂电池充电与保护 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-new-014.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://opencode.ai/docs/
```

### 选型判定矩阵（D01-new-014）

| 维度 | 「写给固件团队的 opencode…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） | 适用版本 2026-12 当前稳定版；记录 D01-new-014 |
| 权限与审批 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（写给固件团队的 opencode…） | 迁移清单与回滚提交 |

## 检查维度对照：写给固件团队的 opencode…（D01-new-014）

| 检查维度 | 「写给固件团队的 opencode 模型路由与降级策略对照…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-014） |
| 事实来源 | 是否标注 opencode 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-014） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-014） |
| 风险样例 | 是否覆盖 permission 可按 edit/bash/webfetch 设… | 反例、日志或测试用例 | 记录 D01-new-014 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-014 |

## 常见误区（D01-new-014）

1. **误区（D01-new-014）：** 在「写给固件团队的 opencode 模型路由与降级策略对照表」中把「围绕 opencode 核验模型路由与降级策略并映射到锂电池充电与保护…」当口号，没有写成可执行验收标准（D01-new-014）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D01-new-014）：** 处理「写给固件团队的 opencode 模型路由与降级策略对照表」时忽略 permission 可按 edit/bash/webfetch… 的触发条件，只按顺利路径测试（D01-new-014）；**纠正：** 为 D01-new-014 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-014）：** 撰写「写给固件团队的 opencode 模型路由与降级策略对照表」时引用未标版本的二手资料或模型自造参数，替代 opencode 文档（D01-new-014）；**纠正：** 回到 D01-new-014 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-new-014）：** 推进「写给固件团队的 opencode 模型路由与降级策略对照表」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-014）；**纠正：** 对 D01-new-014 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-014）：** 交付「写给固件团队的 opencode 模型路由与降级策略对照表」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-014）；**纠正：** 为 D01-new-014 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D01-new-014）

- [ ] 已写明「写给固件团队的 opencode 模型路由与降级策略对照表」的范围、禁止项与完成定义（D01-new-014）
- [ ] 已核对 opencode 文档的版本/章节并记录核验日期 2026-12-16（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：opencode；opencode run… 与 opencode（终端编码代理 / 桌面端 ·… 实际版本一致（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- [ ] 已为 permission 可按 edit/bash/webfetch… 准备失败注入或反例检查（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）

## 深化与延伸（D01-new-014）

- 配套深化页：[r04-deepen-014-tool-14-routing-fallback-audit-archive.md](r04-deepen-014-tool-14-routing-fallback-audit-archive.md)
- 同模块关联：[r04-007-tool-07-migration-exit.md](r04-007-tool-07-migration-exit.md)
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）

## 来源与核验日期（D01-new-014）

以下来源用于「写给固件团队的 opencode 模型路由与降级策略对照表」口径核对（记录 D01-new-014），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-014）（补充：见「写给固件团队的 opencode 模型路由与降级策略对照表」）

---

**上一篇**：[Continue 本地模型与离线可用性速查：从官方来源到项目验收](./r04-013-tool-13-local-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[工具事实卡：dsh (DeepSeek Harness) 供应商锁定与可移植性核验](./r04-015-tool-15-lockin.md)
