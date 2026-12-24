---
title: "深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照"
description: "跨工具同任务对照：对象 opencode 的hooks 自定义命令与门禁实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-064-tool-13-hooks-gates.md"
fact_card: true
sources:
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 仓库 · https://github.com/sst/opencode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照

「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」不假设读者已记住手册细节，因此把对象 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D04-deepen-064：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 场景事实卡：深化：在过流/过温保护状态机任务中核…（D04-deepen-064）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） · 记录 D04-deepen-064 |
| 主题焦点 | 跨工具同任务对照：对象 opencode 的hooks 自定义命令与门禁实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-064 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model…；计费口径：开源免费（MIT，仓库 LICENSE… · 记录 D04-deepen-064 |
| 寄存器/事实/环境 | 许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。；权限：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；上下文：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与… · 记录 D04-deepen-064 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-064 |
| 验收指标 | 逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-064） · 记录 D04-deepen-064 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-064 |

## 10 条具体事实（D04-deepen-064）

- **事实 1：** 工具身份：opencode 属于终端编码代理 / 桌面端，厂商 opencode (SST 社区项目)，适用版本 2026-12 当前稳定版（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- **事实 2：** 计费事实：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- **事实 3：** 许可事实：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- **事实 4：** 数据条款：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- **事实 5：** 上下文限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持多家 provider（数量随版本变化，以官方文档为准）与本地模型（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- **事实 7：** 命令示例：`opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model、provider…`（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- **事实 8：** 权限与沙箱：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- **事实 9：** 补充配置事实：opencode.json 支持 \$schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则；场景过流/过温保护状态机：STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP…（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- **事实 10：** 官方来源：opencode 文档 https://opencode.ai/docs/；核验日期 2026-12-16（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）

## 场景拆解与适用边界：深化：在过流/过温保护状态机任务中核…（D04-deepen-064）

「深化：在过流/过温保护状态机任务中核验 opencode 的hooks…」的讨论对象是 opencode（终端编码代理 / 桌面端 · opencode (SST…，验收锚点为 `git diff --check && idf.py set-target esp32s3…`；本文把操作顺序、事实来源与反例放在同一页便于复核。

本页 tool-13-hooks-gates-same-task-diff 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及跨工具同任务对照：对象 opencode 的hooks 自定义命令与门禁实战，补权限实测… 的寄存器、时序或电气参数必须回到 opencode 文档核对并标注验证方式（D04-deepen-064）。

对 tool-13-hooks-gates-same-task-diff 的后续维护：关注 opencode 文档的版本更新与条款变化，定期检查 permission 可按 edit/bash/webfetch 设 ask/allow… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-deepen-064）。

## 落地步骤要点（D04-deepen-064）

1. **范围与完成定义。** 面向「深化：在过流/过温保护状态机任务中核验 opencode 的hooks…」，先签任务卡再动手：完成条件为逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…，禁止修改与 opencode 的hooks 自定义命令与门禁实战与过流/过温保护状态机项目落地无关的文件、配置与依赖。记录 D04-deepen-064 的对象为 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目…，范围为 opencode 的hooks 自定义命令与门禁实战与过流/过温保护状态机项目落地。
2. **输入证据与上下文。** 为「深化：在过流/过温保护状态机任务中核验 opencode 的hooks…」准备证据索引时，先列 opencode 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-13-hooks-gates-same-task-diff，来源锚点 opencode 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 把「深化：在过流/过温保护状态机任务中核验 opencode 的hooks…」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D04-deepen-064：参数版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `opencode` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）。步骤记录 D04-deepen-064：基线命令 opencode，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 opencode 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期。通过标准（D04-deepen-064）：逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）。
6. **失败模式与纠偏。** 反例排查从会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 opencode 文档核对版本（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）。反例记录（D04-deepen-064）：permission 可按 edit/bash/webfetch 设 ask/allow…；次级风险会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于……（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：在过流/过温保护状态机任务中核验 opencode 的hooks…」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-deepen-064）：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider……；成本口径计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）。
8. **归档复查与迁移。** 交付后写清「深化：在过流/过温保护状态机任务中核验 opencode 的hooks…」的适用边界、跨工具同任务对照：对象 opencode 的hooks 自定义命令与门禁实战，补权限实测… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-deepen-064）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）。

### hooks 自定义命令与门禁实战实操示例：opencode（D04-deepen-064）

```bash
# 记录 D04-deepen-064｜工具：opencode｜适用版本：2026-12 当前稳定版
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

### 选型判定矩阵（D04-deepen-064）

| 维度 | 「深化：在过流/过温保护状态机任务中核验…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） | 适用版本 2026-12 当前稳定版；记录 D04-deepen-064 |
| 权限与审批 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：在过流/过温保护状态机任务中核验…） | 迁移清单与回滚提交 |

## 验收判定表：深化：在过流/过温保护状态机任务中核…（D04-deepen-064）

| 检查维度 | 「深化：在过流/过温保护状态机任务中核验 opencode…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-064） |
| 事实来源 | 是否标注 opencode 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-064） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-064） |
| 风险样例 | 是否覆盖 permission 可按 edit/bash/webfetch 设… | 反例、日志或测试用例 | 记录 D04-deepen-064 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-064 |

## 反例与修正（D04-deepen-064）

1. **误区（D04-deepen-064）：** 在「深化：在过流/过温保护状态机任务中核验 opencode…」中把「跨工具同任务对照：对象 opencode 的hooks 自定义命令与门禁实战…」当口号，没有写成可执行验收标准（D04-deepen-064）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-064）：** 处理「深化：在过流/过温保护状态机任务中核验 opencode…」时忽略 permission 可按 edit/bash/webfetch… 的触发条件，只按顺利路径测试（D04-deepen-064）；**纠正：** 为 D04-deepen-064 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-064）：** 撰写「深化：在过流/过温保护状态机任务中核验 opencode…」时引用未标版本的二手资料或模型自造参数，替代 opencode 文档（D04-deepen-064）；**纠正：** 回到 D04-deepen-064 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-064）：** 推进「深化：在过流/过温保护状态机任务中核验 opencode…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-064）；**纠正：** 对 D04-deepen-064 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-064）：** 交付「深化：在过流/过温保护状态机任务中核验 opencode…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-064）；**纠正：** 为 D04-deepen-064 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-deepen-064）

- [ ] 已写明「深化：在过流/过温保护状态机任务中核验 opencode 的hooks…」的范围、禁止项与完成定义（D04-deepen-064）
- [ ] 已核对 opencode 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：opencode；opencode run… 与 opencode（终端编码代理 / 桌面端 ·… 实际版本一致（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- [ ] 已为 permission 可按 edit/bash/webfetch… 准备失败注入或反例检查（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）

## 延伸页面（D04-deepen-064）

- 基础页：[r04-064-tool-13-hooks-gates.md](r04-064-tool-13-hooks-gates.md)
- 同模块关联：[r04-deepen-008-tool-02-noninteractive-multifile-multifile-conflict.md](r04-deepen-008-tool-02-noninteractive-multifile-multifile-conflict.md)（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）

## 来源与核验日期（D04-deepen-064）

以下来源用于「深化：在过流/过温保护状态机任务中核验 opencode…」口径核对（记录 D04-deepen-064），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-064）（补充：见「深化：在过流/过温保护状态机任务中核验 opencode 的hooks 自定义命令与门禁实战——跨工具同任务对照」）

---

**上一篇**：[opencode 配置实录：非交互批量与多文件补丁实战（模拟前端）——成本耗时实测对比](./r04-deepen-063-tool-13-noninteractive-multifile-cost-time.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[opencode 团队策略成本与退出实战拆分与验收：DAC 波形案例——团队准入评分卡](./r04-deepen-065-tool-13-team-cost-team-admission.md)
