---
title: "深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘"
description: "权限边界实测复盘：对象 opencode 的配置与规则文件实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "bms-gauge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-061-tool-13-config-rule.md"
fact_card: true
sources:
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 仓库 · https://github.com/sst/opencode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘

这是一页可以照着执行的「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D04-deepen-061：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 本页事实锚点：深化：opencode 配置与规则文…（D04-deepen-061）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） · 记录 D04-deepen-061 |
| 主题焦点 | 权限边界实测复盘：对象 opencode 的配置与规则文件实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-061 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model…；计费口径：开源免费（MIT，仓库 LICENSE… · 记录 D04-deepen-061 |
| 寄存器/事实/环境 | 许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）。；权限：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则…；上下文：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与… · 记录 D04-deepen-061 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-061 |
| 验收指标 | 逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-061） · 记录 D04-deepen-061 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-061 |

## 可核验事实清单（D04-deepen-061）

- **事实 1：** 工具身份：opencode 属于终端编码代理 / 桌面端，厂商 opencode (SST 社区项目)，适用版本 2026-12 当前稳定版（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- **事实 2：** 计费事实：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen 托管模型按 token 计费（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- **事实 3：** 许可事实：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- **事实 4：** 数据条款：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- **事实 5：** 上下文限制：支持 LSP 诊断、仓库文件读取与多会话；上下文窗口由模型决定，可配置 compaction 与 agent 级工具限制（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、桌面端与 IDE 扩展；支持多家 provider（数量随版本变化，以官方文档为准）与本地模型（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- **事实 7：** 命令示例：`opencode；opencode run "任务"；opencode auth login；在 opencode.json 配置 model、provider…`（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- **事实 8：** 权限与沙箱：permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则；默认询问写操作，可切 plan agent 只读规划（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- **事实 9：** 补充配置事实：opencode.json 支持 \$schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则；场景电量计与电池均衡：SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- **事实 10：** 官方来源：opencode 文档 https://opencode.ai/docs/；核验日期 2026-12-16（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）

## 场景拆解与适用边界：深化：opencode 配置与规则文…（D04-deepen-061）

面对「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「权限边界实测复盘：对象 opencode 的配置与规则文件实战，补权限实测、失败回退…」展开。

团队复用时，把 tool-13-config-rule-perm-audit 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 permission 可按 edit/bash/webfetch 设 ask/allow…、会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于…… 与成本口径计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时…，避免同类问题在 opencode（终端编码代理 / 桌面端 · opencode (SST… 上重复出现。

记录 D04-deepen-061 的复核提示：把 opencode 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及权限边界实测复盘：对象 opencode 的配置与规则文件实战，补权限实测、失败回退… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-13-config-rule-perm-audit。

## 核心操作要点（D04-deepen-061）

1. **范围与完成定义。** 在「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」开始前固定范围：对象是 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目…，验收以「逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-deepen-061 的对象为 opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目…，范围为 opencode 的配置与规则文件实战与电量计与电池均衡项目落地。
2. **输入证据与上下文。** 上下文从 opencode 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与权限边界实测复盘：对象 opencode 的配置与规则文件实战，补权限实测、失败回退… 直接相关的行号窗口。本页输入标识 tool-13-config-rule-perm-audit，来源锚点 opencode 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth…；寄存器/配置项按许可：开源项目（许可证以官方仓库 LICENSE 为准；核验日期 2026-12-16）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）。；权限：permission 可按 edit/bash/webfetch… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）。核验口径 D04-deepen-061：参数版本：2026-12 当前稳定版；命令：opencode；opencode run "任务"；opencode auth…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」时先把权限边界实测复盘：对象 opencode 的配置与规则文件实战，补权限实测、失败回退… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D04-deepen-061：基线命令 opencode，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 以 `git diff --check && idf.py set-target esp32s3…` 为主验证命令，记录 opencode 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D04-deepen-061）：逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）。
6. **失败模式与纠偏。** 反例排查从会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 opencode 文档核对版本（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）。反例记录（D04-deepen-061）：permission 可按 edit/bash/webfetch 设 ask/allow…；次级风险会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于……（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）。
7. **权限数据与成本边界。** 成本口径按计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）。边界记录（D04-deepen-061）：会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider……；成本口径计费口径：开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）。
8. **归档复查与迁移。** 交付后写清「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」的适用边界、权限边界实测复盘：对象 opencode 的配置与规则文件实战，补权限实测、失败回退… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-deepen-061）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）。

### 配置与规则文件实战实操示例：opencode（D04-deepen-061）

```bash
# 记录 D04-deepen-061｜工具：opencode｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本与配置生效层级
opencode
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## 电量计与电池均衡 任务规则（D04-deepen-061）
- 先读规格与官方手册：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档…
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：opencode.json 支持 $schema、provider 自定义 baseURL、agent 定义与 MCP servers；AGENTS.md 自动作为项目规则。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-061.log
# 官方来源：https://opencode.ai/docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-061）

| 维度 | 「深化：opencode 配置与规则文件实战…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | opencode（终端编码代理 / 桌面端 · opencode (SST 社区项目)） | 适用版本 2026-12 当前稳定版；记录 D04-deepen-061 |
| 权限与审批 | permission 可按 edit/bash/webfetch 设 ask/allow/deny，支持路径级规则… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，仓库 LICENSE 为准）；模型费用由用户所选 provider 承担；可选 opencode Zen… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 会话与配置保存在本地项目目录，模型请求发往所选 provider；数据留存/训练取决于 provider 与账户设置。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：opencode 配置与规则文件实战…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：深化：opencode 配置与规则文…（D04-deepen-061）

| 检查维度 | 「深化：opencode 配置与规则文件实战…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-061） |
| 事实来源 | 是否标注 opencode 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-061） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-061） |
| 风险样例 | 是否覆盖 permission 可按 edit/bash/webfetch 设… | 反例、日志或测试用例 | 记录 D04-deepen-061 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-061 |

## 误区与纠正（D04-deepen-061）

1. **误区（D04-deepen-061）：** 在「深化：opencode 配置与规则文件实战…」中把「权限边界实测复盘：对象 opencode 的配置与规则文件实战，补权限实测…」当口号，没有写成可执行验收标准（D04-deepen-061）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 opencode 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-061）：** 处理「深化：opencode 配置与规则文件实战…」时忽略 permission 可按 edit/bash/webfetch… 的触发条件，只按顺利路径测试（D04-deepen-061）；**纠正：** 为 D04-deepen-061 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-061）：** 撰写「深化：opencode 配置与规则文件实战…」时引用未标版本的二手资料或模型自造参数，替代 opencode 文档（D04-deepen-061）；**纠正：** 回到 D04-deepen-061 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-061）：** 推进「深化：opencode 配置与规则文件实战…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-061）；**纠正：** 对 D04-deepen-061 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-061）：** 交付「深化：opencode 配置与规则文件实战…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-061）；**纠正：** 为 D04-deepen-061 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D04-deepen-061）

- [ ] 已写明「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实…」的范围、禁止项与完成定义（D04-deepen-061）
- [ ] 已核对 opencode 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：opencode；opencode run… 与 opencode（终端编码代理 / 桌面端 ·… 实际版本一致（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- [ ] 已为 permission 可按 edit/bash/webfetch… 准备失败注入或反例检查（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）

## 关联页面（D04-deepen-061）

- 基础页：[r04-061-tool-13-config-rule.md](r04-061-tool-13-config-rule.md)
- 同模块关联：[r04-deepen-102-tool-21-permission-sandbox-config-conflict.md](r04-deepen-102-tool-21-permission-sandbox-config-conflict.md)（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）

## 来源与核验日期（D04-deepen-061）

以下来源用于「深化：opencode 配置与规则文件实战…」口径核对（记录 D04-deepen-061），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-061）（补充：见「深化：opencode 配置与规则文件实战：电量计均衡项目落地——权限边界实测复盘」）

---

**上一篇**：[Continue 团队策略成本与退出实战拆分与验收：模拟前端案例——数据条款复核](./r04-deepen-060-tool-12-team-cost-data-terms-recheck.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：opencode × 电机编码器与速度环——失败回退与越权拦截](./r04-deepen-062-tool-13-permission-sandbox-fail-rollback.md)
