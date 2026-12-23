---
title: "在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战"
description: "围绕 Roo Code 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务上电时序与低功耗唤醒任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-bringup"]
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

# 在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战

「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」不假设读者已记住手册细节，因此把对象 Roo Code（VS Code 编码代理扩展 · Roo Code） 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D04-new-044：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 输入与约束锚点：在上电时序与低功耗唤醒任务中核验…（D04-new-044）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Roo Code（VS Code 编码代理扩展 · Roo Code） · 记录 D04-new-044 |
| 主题焦点 | 围绕 Roo Code 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务上电时序与低功耗唤醒任务 · 记录 D04-new-044 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo…；计费口径：扩展开源免费（Apache-2.0）… · 记录 D04-new-044 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器…；上下文：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩… · 记录 D04-new-044 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-044 |
| 验收指标 | 逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-044） · 记录 D04-new-044 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-044 |

## 事实与参数记录（D04-new-044）

- **事实 1：** 工具身份：Roo Code 属于VS Code 编码代理扩展，厂商 Roo Code，适用版本 2026-12 当前版本（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- **事实 3：** 许可事实：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- **事实 4：** 数据条款：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- **事实 5：** 上下文限制：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- **事实 6：** 平台与模型：VS Code 扩展市场；支持 Anthropic、OpenAI、Gemini、OpenRouter、Ollama、LM Studio、Bedrock 等 provider…（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- **事实 7：** 命令示例：`侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo/rules 存放规则`（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- **事实 8：** 权限与沙箱：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- **事实 9：** 补充配置事实：Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚；场景上电时序与低功耗唤醒：PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- **事实 10：** 官方来源：Roo Code 文档 https://docs.roocode.com/；核验日期 2026-12-16（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）

## 场景拆解与适用边界：在上电时序与低功耗唤醒任务中核验…（D04-new-044）

把「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

团队复用时，把 tool-09-hooks-gates 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…、请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异…… 与成本口径计费口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key…；按任务记录调用量…，避免同类问题在 Roo Code（VS Code 编码代理扩展 · Roo Code） 上重复出现。

记录 D04-new-044 的复核提示：把 Roo Code 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及围绕 Roo Code 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-09-hooks-gates。

## 操作要点（8 条）（D04-new-044）

1. **范围与完成定义。** 把「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D04-new-044 的对象为 Roo Code（VS Code 编码代理扩展 · Roo Code），范围为 Roo Code 的hooks 自定义命令与门禁实战与上电时序与低功耗唤醒项目落地。
2. **输入证据与上下文。** 把 Roo Code 文档的官方章节与本地命令输出放在同一证据目录，按 Roo Code（VS Code 编码代理扩展 · Roo Code） 的版本过滤；与围绕 Roo Code 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-09-hooks-gates，来源锚点 Roo Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug…；寄存器/配置项按许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）。核验口径 D04-new-044：参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）。步骤记录 D04-new-044：基线命令侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」的通过标准不是“能跑”，而是逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-new-044）：逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）。
6. **失败模式与纠偏。** 反例排查从请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Roo Code 文档核对版本（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）。反例记录（D04-new-044）：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…；次级风险请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异……（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-044）：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）。…；成本口径计费口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key…；按任务记录调用量…（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-044） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）。复查安排（D04-new-044）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）。

### hooks 自定义命令与门禁实战实操示例：Roo Code（D04-new-044）

```bash
# 记录 D04-new-044｜工具：Roo Code｜适用版本：2026-12 当前版本
# 1) 核对版本与 hooks/自定义命令入口
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）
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
# 3) 记录角色/权限事实：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。
# 官方来源：https://docs.roocode.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-044）

| 维度 | 「在上电时序与低功耗唤醒任务中核验 Roo…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Roo Code（VS Code 编码代理扩展 · Roo Code） | 适用版本 2026-12 当前版本；记录 D04-new-044 |
| 权限与审批 | 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器… | 审批/配置/日志证据 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（在上电时序与低功耗唤醒任务中核验 Roo…） | 迁移清单与回滚提交 |

## 记录与判定表：在上电时序与低功耗唤醒任务中核验…（D04-new-044）

| 检查维度 | 「在上电时序与低功耗唤醒任务中核验 Roo Code…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-044） |
| 事实来源 | 是否标注 Roo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-044） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-044） |
| 风险样例 | 是否覆盖默认逐步批准文件修改与命令；可配置 Auto-approve… | 反例、日志或测试用例 | 记录 D04-new-044 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-044 |

## 反例与修正（D04-new-044）

1. **误区（D04-new-044）：** 在「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks…」中把「围绕 Roo Code 的hooks 自定义命令与门禁实战（工具调用前后检查…」当口号，没有写成可执行验收标准（D04-new-044）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-044）：** 处理「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks…」时忽略默认逐步批准文件修改与命令；可配置 Auto-approve… 的触发条件，只按顺利路径测试（D04-new-044）；**纠正：** 为 D04-new-044 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-044）：** 撰写「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks…」时引用未标版本的二手资料或模型自造参数，替代 Roo Code 文档（D04-new-044）；**纠正：** 回到 D04-new-044 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-044）：** 推进「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-044）；**纠正：** 对 D04-new-044 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-044）：** 交付「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-044）；**纠正：** 为 D04-new-044 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-new-044）

- [ ] 已写明「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks…」的范围、禁止项与完成定义（D04-new-044）
- [ ] 已核对 Roo Code 文档的版本/章节并记录核验日期 2026-12-16（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect… 与 Roo Code（VS Code 编码代理扩展 · Roo… 实际版本一致（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- [ ] 已为默认逐步批准文件修改与命令；可配置 Auto-approve… 准备失败注入或反例检查（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）

## 相关条目（D04-new-044）

- 配套深化页：[r04-deepen-044-tool-09-hooks-gates-multifile-conflict.md](r04-deepen-044-tool-09-hooks-gates-multifile-conflict.md)
- 同模块关联：[r04-054-tool-11-hooks-gates.md](r04-054-tool-11-hooks-gates.md)（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）

## 来源与核验日期（D04-new-044）

以下来源用于「在上电时序与低功耗唤醒任务中核验 Roo Code…」口径核对（记录 D04-new-044），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- Roo Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-044）（补充：见「在上电时序与低功耗唤醒任务中核验 Roo Code 的hooks 自定义命令与门禁实战」）

---

**上一篇**：[Roo Code 配置实录：非交互批量与多文件补丁实战（DAC 波形）](./r04-043-tool-09-noninteractive-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Roo Code 团队策略成本与退出实战拆分与验收：ADC 采样校准案例](./r04-045-tool-09-team-cost.md)
