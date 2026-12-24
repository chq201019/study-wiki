---
title: "opencode 配置与规则文件实战：电量计均衡项目落地"
description: "围绕 opencode 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务电量计与电池均衡任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "bms-gauge"]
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

# opencode 配置与规则文件实战：电量计均衡项目落地

本页从工程落地角度拆解「opencode 配置与规则文件实战：电量计均衡项目落地」，把「围绕 opencode 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置…」转成可执行的输入、动作、产物与证据，覆盖 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)）。本页记录 D04-new-061：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 事实速查表：opencode 配置与规则文件实战…（D04-new-061）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） · 记录 D04-new-061 |
| 主题焦点 | 围绕 opencode 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务电量计与电池均衡任务 · 记录 D04-new-061 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model…；计费口径：开源免费（MIT，仓库 LICENSE… · 记录 D04-new-061 |
| 寄存器/事实/环境 | 许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。；权限：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；上下文：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与… · 记录 D04-new-061 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-061 |
| 验收指标 | 逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-061） · 记录 D04-new-061 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-061 |

## 本页事实清单（D04-new-061）

- **事实 1：** 工具身份：opencode 属于终端编码代理 / 桌面端，厂商 opencode (SST 社区项目)，适用版本 2026-12 当前稳定版（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- **事实 2：** 计费事实：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- **事实 3：** 许可事实：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- **事实 4：** 数据条款：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- **事实 5：** 上下文限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持多家 provider（数量随版本变化，以官方文档为准）与本地模型（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- **事实 7：** 命令示例：`opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model、provider…`（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- **事实 8：** 权限与沙箱：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- **事实 9：** 补充配置事实：opencode.json 支持 \$schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则；场景电量计与电池均衡：SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- **事实 10：** 官方来源：opencode 文档 https://opencode.ai/docs/；核验日期 2026-12-16（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）

## 场景拆解与适用边界：opencode 配置与规则文件实战…（D04-new-061）

「opencode 配置与规则文件实战：电量计均衡项目落地」面向需要交付结果的读者：读完应能说清对象 opencode（终端编码代理 / 桌面端 · opencode (SST…、关键参数版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth… 与如何证明结果正确。

从风险控制看，permission 可按 edit/bash/webfetch 设 ask/allow… 必须前置检查；同时要防止会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于……（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）。建议把两项写成失败注入或反例，并在 git diff --check && idf.py set-target esp32s3… 的复验记录中附上原始输出与结论（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）。

记录 D04-new-061 的复核提示：把 opencode 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及围绕 opencode 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-13-config-rule。

## 实践要点速览（D04-new-061）

1. **范围与完成定义。** 「opencode 配置与规则文件实战：电量计均衡项目落地」的第一项约束是写清目标与禁止项：只围绕围绕 opencode 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-new-061 的对象为 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目…，范围为 opencode 的配置与规则文件实战与电量计与电池均衡项目落地。
2. **输入证据与上下文。** 上下文从 opencode 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与围绕 opencode 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 直接相关的行号窗口。本页输入标识 tool-13-config-rule，来源锚点 opencode 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前稳定版；核验日期：2026-12-16），再引用许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）。；权限：permission 可按 edit/bash/webfetch… 与版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）。核验口径 D04-new-061：参数版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `opencode` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）。步骤记录 D04-new-061：基线命令 opencode，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-061），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）。通过标准（D04-new-061）：逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）。
6. **失败模式与纠偏。** 重点检查 permission 可按 edit/bash/webfetch 设 ask/allow… 与会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例。反例记录（D04-new-061）：permission 可按 edit/bash/webfetch 设 ask/allow…；次级风险会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于……（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「opencode 配置与规则文件实战：电量计均衡项目落地」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-061）：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider……；成本口径计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时…（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 opencode 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-new-061） 未退化后再切换并保留回滚路径（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）。复查安排（D04-new-061）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）。

### 配置与规则文件实战实操示例：opencode（D04-new-061）

```bash
# 记录 D04-new-061｜工具：opencode｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本与配置生效层级
opencode
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## 电量计与电池均衡 任务规则（D04-new-061）
- 先读规格与官方手册：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档…
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：opencode.json 支持 $schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-061.log
# 官方来源：https://opencode.ai/docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-061）

| 维度 | 「opencode 配置与规则文件实战…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） | 适用版本 2026-12 当前稳定版；记录 D04-new-061 |
| 权限与审批 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（opencode 配置与规则文件实战…） | 迁移清单与回滚提交 |

## 证据与判定表：opencode 配置与规则文件实战…（D04-new-061）

| 检查维度 | 「opencode 配置与规则文件实战：电量计均衡项目落地」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-061） |
| 事实来源 | 是否标注 opencode 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-061） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-061） |
| 风险样例 | 是否覆盖 permission 可按 edit/bash/webfetch 设… | 反例、日志或测试用例 | 记录 D04-new-061 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-061 |

## 反例与修正（D04-new-061）

1. **误区（D04-new-061）：** 在「opencode 配置与规则文件实战：电量计均衡项目落地」中把「围绕 opencode 的配置与规则文件实战（安装、项目规则文件…」当口号，没有写成可执行验收标准（D04-new-061）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-061）：** 处理「opencode 配置与规则文件实战：电量计均衡项目落地」时忽略 permission 可按 edit/bash/webfetch… 的触发条件，只按顺利路径测试（D04-new-061）；**纠正：** 为 D04-new-061 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-061）：** 撰写「opencode 配置与规则文件实战：电量计均衡项目落地」时引用未标版本的二手资料或模型自造参数，替代 opencode 文档（D04-new-061）；**纠正：** 回到 D04-new-061 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-061）：** 推进「opencode 配置与规则文件实战：电量计均衡项目落地」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-061）；**纠正：** 对 D04-new-061 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-061）：** 交付「opencode 配置与规则文件实战：电量计均衡项目落地」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-061）；**纠正：** 为 D04-new-061 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D04-new-061）

- [ ] 已写明「opencode 配置与规则文件实战：电量计均衡项目落地」的范围、禁止项与完成定义（D04-new-061）
- [ ] 已核对 opencode 文档的版本/章节并记录核验日期 2026-12-16（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：opencode；opencode run… 与 opencode（终端编码代理 / 桌面端 ·… 实际版本一致（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已为 permission 可按 edit/bash/webfetch… 准备失败注入或反例检查（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）

## 相关页面（D04-new-061）

- 配套深化页：[r04-deepen-061-tool-13-config-rule-perm-audit.md](r04-deepen-061-tool-13-config-rule-perm-audit.md)
- 同模块关联：[r04-105-tool-21-team-cost.md](r04-105-tool-21-team-cost.md)（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）

## 来源与核验日期（D04-new-061）

以下来源用于「opencode 配置与规则文件实战：电量计均衡项目落地」口径核对（记录 D04-new-061），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-061）（补充：见「opencode 配置与规则文件实战：电量计均衡项目落地」）

---

**上一篇**：[Continue 团队策略成本与退出实战拆分与验收：模拟前端案例](./r04-060-tool-12-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：opencode × 电机编码器与速度环](./r04-062-tool-13-permission-sandbox.md)
