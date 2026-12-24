---
title: "在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战"
description: "围绕 Continue 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务电机编码器与速度环任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "motor-encoder"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Continue 文档 · https://docs.continue.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Continue 仓库 · https://github.com/continuedev/continue · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战

把「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D04-new-059：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 事实速查表：在电机编码器与速度环任务中核验…（D04-new-059）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Continue（IDE 插件与 CLI 配置框架 · Continue） · 记录 D04-new-059 |
| 主题焦点 | 围绕 Continue 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务电机编码器与速度环任务 · 记录 D04-new-059 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目…；计费口径：开源免费（Apache-2.0）… · 记录 D04-new-059 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（continuedev/continue 仓库为准）。；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。；上下文：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat… · 记录 D04-new-059 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-059 |
| 验收指标 | 逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-059） · 记录 D04-new-059 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-059 |

## 本页事实清单（D04-new-059）

- **事实 1：** 工具身份：Continue 属于IDE 插件与 CLI 配置框架，厂商 Continue，适用版本 2026-12 当前版本（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub 提供可选团队版付费能力（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- **事实 3：** 许可事实：Apache-2.0 开源（continuedev/continue 仓库为准）（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- **事实 4：** 数据条款：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理，企业可自托管（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- **事实 5：** 上下文限制：支持 @file/@codebase/@docs 上下文与代码库索引；模型窗口决定 Chat/Edit/Agent 的上下文长度（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- **事实 6：** 平台与模型：VS Code、JetBrains；支持任意模型 provider（OpenAI/Anthropic/Gemini/Ollama/Bedrock/自定义 OpenAI…（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- **事实 7：** 命令示例：`侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑；配置位于 ~/.continue/config.yaml 或项目 .continue/`（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- **事实 8：** 权限与沙箱：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- **事实 9：** 补充配置事实：支持 Rules、Prompts、@docs 索引、MCP 与 CLIs（cn）；config.yaml 用 YAML 分模型角色（chat/edit/apply/embed）；场景电机编码器与速度环：STM32G4 TIM2_CCMR/CCER/CNT/ARR 编码器模式；ESP32-S3 PCNT 计数与限值；RP2040 PIO…（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- **事实 10：** 官方来源：Continue 文档 https://docs.continue.dev/；核验日期 2026-12-16（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）

## 场景拆解与适用边界：在电机编码器与速度环任务中核验…（D04-new-059）

面对「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 Continue 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截…」展开。

若要把本页 tool-12-hooks-gates 迁移到新芯片、新 SDK 或新工具版本，先重跑 git diff --check && idf.py set-target esp32s3… 与关键边界样例，确认 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit…… 与配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue…… 的检查仍然有效，再更新来源日期与适用版本（D04-new-059）。

页面 D04-new-059 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1567/4095、Vref 3300 mV → 1262 mV；周期 2759 tick、占空比 247‰ → 比较值 681；359 mA 经 19 mΩ 检流 → 68 mV；输入 2859 token、输出 959 token 按 0.30/1.20 美元每百万 token 估算 \$0.002008。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）。

## 实践要点速览（D04-new-059）

1. **范围与完成定义。** 「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」的第一项约束是写清目标与禁止项：只围绕围绕 Continue 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-new-059 的对象为 Continue（IDE 插件与 CLI 配置框架 · Continue），范围为 Continue 的hooks 自定义命令与门禁实战与电机编码器与速度环项目落地。
2. **输入证据与上下文。** 为「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」准备证据索引时，先列 Continue 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-12-hooks-gates，来源锚点 Continue 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑…；寄存器/配置项按许可：Apache-2.0 开源（continuedev/continue 仓库为准）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）。；权限：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）。核验口径 D04-new-059：参数版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L 加入选中代码到上下文；Ctrl+I 内联编辑…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `侧栏打开 Continue` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）。步骤记录 D04-new-059：基线命令侧栏打开 Continue，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」的通过标准不是“能跑”，而是逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-new-059）：逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）。
6. **失败模式与纠偏。** 反例排查从配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Continue 文档核对版本（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）。反例记录（D04-new-059）：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit……；次级风险配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue……（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）。边界记录（D04-new-059）：配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub……；成本口径计费口径：开源免费（Apache-2.0）；模型费用由用户配置的 provider…；按任务记录调用量…（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）。
8. **归档复查与迁移。** 交付后写清「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」的适用边界、围绕 Continue 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-new-059）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）。

### hooks 自定义命令与门禁实战实操示例：Continue（D04-new-059）

```bash
# 记录 D04-new-059｜工具：Continue｜适用版本：2026-12 当前版本
# 1) 核对版本与 hooks/自定义命令入口
侧栏打开 Continue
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
# 3) 记录角色/权限事实：Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。
# 官方来源：https://docs.continue.dev/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-059）

| 维度 | 「在电机编码器与速度环任务中核验 Continue…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Continue（IDE 插件与 CLI 配置框架 · Continue） | 适用版本 2026-12 当前版本；记录 D04-new-059 |
| 权限与审批 | Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置 MCP 服务器策略；Edit 模式只应用提议的 diff。| 审批/配置/日志证据 |
| 成本与配额 | 开源免费（Apache-2.0）；模型费用由用户配置的 provider 承担；Continue Hub… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 配置为本地 config.yaml，请求发往用户选择的模型与 MCP 端点；Continue Hub 同步时按账户条款处理… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（在电机编码器与速度环任务中核验…） | 迁移清单与回滚提交 |

## 证据与判定表：在电机编码器与速度环任务中核验…（D04-new-059）

| 检查维度 | 「在电机编码器与速度环任务中核验 Continue…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-059） |
| 事实来源 | 是否标注 Continue 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-059） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-059） |
| 风险样例 | 是否覆盖 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… | 反例、日志或测试用例 | 记录 D04-new-059 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-059 |

## 易错点对照（D04-new-059）

1. **误区（D04-new-059）：** 在「在电机编码器与速度环任务中核验 Continue 的hooks…」中把「围绕 Continue 的hooks 自定义命令与门禁实战（工具调用前后检查…」当口号，没有写成可执行验收标准（D04-new-059）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Continue 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-059）：** 处理「在电机编码器与速度环任务中核验 Continue 的hooks…」时忽略 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 的触发条件，只按顺利路径测试（D04-new-059）；**纠正：** 为 D04-new-059 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-059）：** 撰写「在电机编码器与速度环任务中核验 Continue 的hooks…」时引用未标版本的二手资料或模型自造参数，替代 Continue 文档（D04-new-059）；**纠正：** 回到 D04-new-059 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-059）：** 推进「在电机编码器与速度环任务中核验 Continue 的hooks…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-059）；**纠正：** 对 D04-new-059 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-059）：** 交付「在电机编码器与速度环任务中核验 Continue 的hooks…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-059）；**纠正：** 为 D04-new-059 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D04-new-059）

- [ ] 已写明「在电机编码器与速度环任务中核验 Continue 的hooks…」的范围、禁止项与完成定义（D04-new-059）
- [ ] 已核对 Continue 文档的版本/章节并记录核验日期 2026-12-16（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：侧栏打开 Continue；Ctrl+L… 与 Continue（IDE 插件与 CLI 配置框架 ·… 实际版本一致（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- [ ] 已为 Agent 模式对工具调用请求确认；可限制允许的写入与命令、配置… 准备失败注入或反例检查（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）

## 相关页面（D04-new-059）

- 配套深化页：[r04-deepen-059-tool-12-hooks-gates-upgrade-behavior.md](r04-deepen-059-tool-12-hooks-gates-upgrade-behavior.md)
- 同模块关联：[r04-099-tool-20-hooks-gates.md](r04-099-tool-20-hooks-gates.md)（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）

## 来源与核验日期（D04-new-059）

以下来源用于「在电机编码器与速度环任务中核验 Continue…」口径核对（记录 D04-new-059），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Continue 文档：[https://docs.continue.dev/](https://docs.continue.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- Continue 仓库：[https://github.com/continuedev/continue](https://github.com/continuedev/continue)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-059）（补充：见「在电机编码器与速度环任务中核验 Continue 的hooks 自定义命令与门禁实战」）

---

**上一篇**：[Continue 配置实录：非交互批量与多文件补丁实战（电量计均衡）](./r04-058-tool-12-noninteractive-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Continue 团队策略成本与退出实战拆分与验收：模拟前端案例](./r04-060-tool-12-team-cost.md)
