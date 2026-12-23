---
title: "Roo Code 配置与规则文件实战：模拟前端项目落地"
description: "围绕 Roo Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务运放/电桥模拟前端任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "analog-frontend"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Roo Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Roo Code 配置与规则文件实战：模拟前端项目落地

本页从工程落地角度拆解「Roo Code 配置与规则文件实战：模拟前端项目落地」，把「围绕 Roo Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置…」转成可执行的输入、动作、产物与证据，覆盖 Roo Code（VS Code 编码代理扩展 · Roo Code）。本页记录 D04-new-041：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 场景锚点与输入事实：Roo Code 配置与规则文件实战…（D04-new-041）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Roo Code（VS Code 编码代理扩展 · Roo Code） · 记录 D04-new-041 |
| 主题焦点 | 围绕 Roo Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务运放/电桥模拟前端任务 · 记录 D04-new-041 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo…；计费口径：扩展开源免费（Apache-2.0）… · 记录 D04-new-041 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器…；上下文：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩… · 记录 D04-new-041 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-041 |
| 验收指标 | 逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-041） · 记录 D04-new-041 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-041 |

## 具体事实（10 项）（D04-new-041）

- **事实 1：** 工具身份：Roo Code 属于VS Code 编码代理扩展，厂商 Roo Code，适用版本 2026-12 当前版本（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- **事实 3：** 许可事实：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- **事实 4：** 数据条款：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- **事实 5：** 上下文限制：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- **事实 6：** 平台与模型：VS Code 扩展市场；支持 Anthropic、OpenAI、Gemini、OpenRouter、Ollama、LM Studio、Bedrock 等 provider…（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- **事实 7：** 命令示例：`侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo/rules 存放规则`（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- **事实 8：** 权限与沙箱：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- **事实 9：** 补充配置事实：Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚；场景运放/电桥模拟前端：STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- **事实 10：** 官方来源：Roo Code 文档 https://docs.roocode.com/；核验日期 2026-12-16（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）

## 场景拆解与适用边界：Roo Code 配置与规则文件实战…（D04-new-041）

围绕「Roo Code 配置与规则文件实战：模拟前端项目落地」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「围绕 Roo Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）…」。

实施时先记录基线：运行 git diff --check && idf.py set-target esp32s3… 保存退出码、输出摘要与时间；再按单变量原则处理围绕 Roo Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）…。若出现默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…，停止叠加补丁，回到最小复现并对照官方来源修正（tool-09-config-rule）。

对 tool-09-config-rule 的后续维护：关注 Roo Code 文档的版本更新与条款变化，定期检查默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-new-041）。

## 关键要点（8 条）（D04-new-041）

1. **范围与完成定义。** 在「Roo Code 配置与规则文件实战：模拟前端项目落地」开始前固定范围：对象是 Roo Code（VS Code 编码代理扩展 · Roo Code），验收以「逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-new-041 的对象为 Roo Code（VS Code 编码代理扩展 · Roo Code），范围为 Roo Code 的配置与规则文件实战与运放/电桥模拟前端项目落地。
2. **输入证据与上下文。** 整理「Roo Code 配置与规则文件实战：模拟前端项目落地」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve…，按需层只给与版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）。本页输入标识 tool-09-config-rule，来源锚点 Roo Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前版本；核验日期：2026-12-16），再引用许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve… 与版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准。核验口径 D04-new-041：参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 记录基线，再实施与围绕 Roo Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-new-041：基线命令侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 Roo Code 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-new-041）、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）。通过标准（D04-new-041）：逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）。反例记录（D04-new-041）：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…；次级风险请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异……（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）。边界记录（D04-new-041）：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）。…；成本口径计费口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key…；按任务记录调用量…（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-041） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）。复查安排（D04-new-041）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）。

### 配置与规则文件实战实操示例：Roo Code（D04-new-041）

```bash
# 记录 D04-new-041｜工具：Roo Code｜适用版本：2026-12 当前版本
# 1) 只读确认版本与配置生效层级
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## 运放/电桥模拟前端 任务规则（D04-new-041）
- 先读规格与官方手册：STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-041.log
# 官方来源：https://docs.roocode.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-041）

| 维度 | 「Roo Code 配置与规则文件实战…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Roo Code（VS Code 编码代理扩展 · Roo Code） | 适用版本 2026-12 当前版本；记录 D04-new-041 |
| 权限与审批 | 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器… | 审批/配置/日志证据 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（Roo Code 配置与规则文件实战…） | 迁移清单与回滚提交 |

## 核对矩阵：Roo Code 配置与规则文件实战…（D04-new-041）

| 检查维度 | 「Roo Code 配置与规则文件实战：模拟前端项目落地」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-041） |
| 事实来源 | 是否标注 Roo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-041） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-041） |
| 风险样例 | 是否覆盖默认逐步批准文件修改与命令；可配置 Auto-approve… | 反例、日志或测试用例 | 记录 D04-new-041 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-041 |

## 易错点对照（D04-new-041）

1. **误区（D04-new-041）：** 在「Roo Code 配置与规则文件实战：模拟前端项目落地」中把「围绕 Roo Code 的配置与规则文件实战（安装、项目规则文件…」当口号，没有写成可执行验收标准（D04-new-041）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-041）：** 处理「Roo Code 配置与规则文件实战：模拟前端项目落地」时忽略默认逐步批准文件修改与命令；可配置 Auto-approve… 的触发条件，只按顺利路径测试（D04-new-041）；**纠正：** 为 D04-new-041 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-041）：** 撰写「Roo Code 配置与规则文件实战：模拟前端项目落地」时引用未标版本的二手资料或模型自造参数，替代 Roo Code 文档（D04-new-041）；**纠正：** 回到 D04-new-041 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-041）：** 推进「Roo Code 配置与规则文件实战：模拟前端项目落地」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-041）；**纠正：** 对 D04-new-041 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-041）：** 交付「Roo Code 配置与规则文件实战：模拟前端项目落地」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-041）；**纠正：** 为 D04-new-041 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-new-041）

- [ ] 已写明「Roo Code 配置与规则文件实战：模拟前端项目落地」的范围、禁止项与完成定义（D04-new-041）
- [ ] 已核对 Roo Code 文档的版本/章节并记录核验日期 2026-12-16（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect… 与 Roo Code（VS Code 编码代理扩展 · Roo… 实际版本一致（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- [ ] 已为默认逐步批准文件修改与命令；可配置 Auto-approve… 准备失败注入或反例检查（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）

## 延伸阅读（D04-new-041）

- 配套深化页：[r04-deepen-041-tool-09-config-rule-team-admission.md](r04-deepen-041-tool-09-config-rule-team-admission.md)
- 同模块关联：[r04-045-tool-09-team-cost.md](r04-045-tool-09-team-cost.md)（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）

## 来源与核验日期（D04-new-041）

以下来源用于「Roo Code 配置与规则文件实战：模拟前端项目落地」口径核对（记录 D04-new-041），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- Roo Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-041）（补充：见「Roo Code 配置与规则文件实战：模拟前端项目落地」）

---

**上一篇**：[Cline 团队策略成本与退出实战拆分与验收：DAC 波形案例](./r04-040-tool-08-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机](./r04-042-tool-09-permission-sandbox.md)
