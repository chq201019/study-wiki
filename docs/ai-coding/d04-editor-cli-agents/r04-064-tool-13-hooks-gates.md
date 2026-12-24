---
title: "在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战"
description: "围绕 opencode 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务过流/过温保护状态机任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 仓库 · https://github.com/sst/opencode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战

这是一页可以照着执行的「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D04-new-064：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 本页事实锚点：在过流/过温保护状态机任务中核验…（D04-new-064）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） · 记录 D04-new-064 |
| 主题焦点 | 围绕 opencode 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务过流/过温保护状态机任务 · 记录 D04-new-064 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model…；计费口径：开源免费（MIT，仓库 LICENSE… · 记录 D04-new-064 |
| 寄存器/事实/环境 | 许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。；权限：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；上下文：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与… · 记录 D04-new-064 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-064 |
| 验收指标 | 逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-064） · 记录 D04-new-064 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-064 |

## 可核验事实清单（D04-new-064）

- **事实 1：** 工具身份：opencode 属于终端编码代理 / 桌面端，厂商 opencode (SST 社区项目)，适用版本 2026-12 当前稳定版（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- **事实 2：** 计费事实：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- **事实 3：** 许可事实：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- **事实 4：** 数据条款：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- **事实 5：** 上下文限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持多家 provider（数量随版本变化，以官方文档为准）与本地模型（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- **事实 7：** 命令示例：`opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model、provider…`（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- **事实 8：** 权限与沙箱：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- **事实 9：** 补充配置事实：opencode.json 支持 \$schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则；场景过流/过温保护状态机：STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP…（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- **事实 10：** 官方来源：opencode 文档 https://opencode.ai/docs/；核验日期 2026-12-16（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）

## 场景拆解与适用边界：在过流/过温保护状态机任务中核验…（D04-new-064）

面对「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 opencode 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截…」展开。

团队复用时，把 tool-13-hooks-gates 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 permission 可按 edit/bash/webfetch 设 ask/allow…、会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于…… 与成本口径计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时…，避免同类问题在 opencode（终端编码代理 / 桌面端 · opencode (SST… 上重复出现。

记录 D04-new-064 的复核提示：把 opencode 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及围绕 opencode 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-13-hooks-gates。

## 核心操作要点（D04-new-064）

1. **范围与完成定义。** 在「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」开始前固定范围：对象是 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目…，验收以「逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-new-064 的对象为 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目…，范围为 opencode 的hooks 自定义命令与门禁实战与过流/过温保护状态机项目落地。
2. **输入证据与上下文。** 上下文从 opencode 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与围绕 opencode 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截… 直接相关的行号窗口。本页输入标识 tool-13-hooks-gates，来源锚点 opencode 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前稳定版；核验日期：2026-12-16），再引用许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）。；权限：permission 可按 edit/bash/webfetch… 与版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）。核验口径 D04-new-064：参数版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `opencode` 记录基线，再实施与围绕 opencode 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-new-064：基线命令 opencode，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 对「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」的验收把在过流/过温保护状态机项目运行 `opencode` 并保存版本、配置、权限输出，对照官方来源日期 2026-12-16 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-064）。通过标准（D04-new-064）：逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）。
6. **失败模式与纠偏。** 反例排查从会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 opencode 文档核对版本（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）。反例记录（D04-new-064）：permission 可按 edit/bash/webfetch 设 ask/allow…；次级风险会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于……（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）。边界记录（D04-new-064）：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider……；成本口径计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时…（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 opencode 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-new-064） 未退化后再切换并保留回滚路径（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）。复查安排（D04-new-064）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）。

### hooks 自定义命令与门禁实战实操示例：opencode（D04-new-064）

```bash
# 记录 D04-new-064｜工具：opencode｜适用版本：2026-12 当前稳定版
# 1) 核对版本与 hooks/自定义命令入口
opencode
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
# 3) 记录角色/权限事实：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划。
# 官方来源：https://opencode.ai/docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-064）

| 维度 | 「在过流/过温保护状态机任务中核验…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） | 适用版本 2026-12 当前稳定版；记录 D04-new-064 |
| 权限与审批 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（在过流/过温保护状态机任务中核验…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：在过流/过温保护状态机任务中核验…（D04-new-064）

| 检查维度 | 「在过流/过温保护状态机任务中核验 opencode…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-064） |
| 事实来源 | 是否标注 opencode 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-064） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-064） |
| 风险样例 | 是否覆盖 permission 可按 edit/bash/webfetch 设… | 反例、日志或测试用例 | 记录 D04-new-064 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-064 |

## 易错点对照（D04-new-064）

1. **误区（D04-new-064）：** 在「在过流/过温保护状态机任务中核验 opencode 的hooks…」中把「围绕 opencode 的hooks 自定义命令与门禁实战（工具调用前后检查…」当口号，没有写成可执行验收标准（D04-new-064）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-064）：** 处理「在过流/过温保护状态机任务中核验 opencode 的hooks…」时忽略 permission 可按 edit/bash/webfetch… 的触发条件，只按顺利路径测试（D04-new-064）；**纠正：** 为 D04-new-064 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-064）：** 撰写「在过流/过温保护状态机任务中核验 opencode 的hooks…」时引用未标版本的二手资料或模型自造参数，替代 opencode 文档（D04-new-064）；**纠正：** 回到 D04-new-064 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-064）：** 推进「在过流/过温保护状态机任务中核验 opencode 的hooks…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-064）；**纠正：** 对 D04-new-064 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-064）：** 交付「在过流/过温保护状态机任务中核验 opencode 的hooks…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-064）；**纠正：** 为 D04-new-064 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D04-new-064）

- [ ] 已写明「在过流/过温保护状态机任务中核验 opencode 的hooks…」的范围、禁止项与完成定义（D04-new-064）
- [ ] 已核对 opencode 文档的版本/章节并记录核验日期 2026-12-16（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：opencode；opencode run… 与 opencode（终端编码代理 / 桌面端 ·… 实际版本一致（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- [ ] 已为 permission 可按 edit/bash/webfetch… 准备失败注入或反例检查（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）

## 关联页面（D04-new-064）

- 配套深化页：[r04-deepen-064-tool-13-hooks-gates-same-task-diff.md](r04-deepen-064-tool-13-hooks-gates-same-task-diff.md)
- 同模块关联：[r04-114-tool-23-hooks-gates.md](r04-114-tool-23-hooks-gates.md)（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）

## 来源与核验日期（D04-new-064）

以下来源用于「在过流/过温保护状态机任务中核验 opencode…」口径核对（记录 D04-new-064），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-064）（补充：见「在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战」）

---

**上一篇**：[opencode 配置实录：非交互批量与多文件补丁实战（模拟前端）](./r04-063-tool-13-noninteractive-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例](./r04-065-tool-13-team-cost.md)
