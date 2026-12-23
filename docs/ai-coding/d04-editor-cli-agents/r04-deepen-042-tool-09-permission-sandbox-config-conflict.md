---
title: "深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查"
description: "配置优先级冲突排查：对象 Roo Code 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-042-tool-09-permission-sandbox.md"
fact_card: true
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Roo Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查

「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」面向需要交付结果的读者：读完应能说清对象 Roo Code（VS Code 编码代理扩展 · Roo Code）、关键参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug… 与如何证明结果正确。本页记录 D04-deepen-042：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 本页事实锚点：深化：权限审批与沙箱实战手册：Roo…（D04-deepen-042）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Roo Code（VS Code 编码代理扩展 · Roo Code） · 记录 D04-deepen-042 |
| 主题焦点 | 配置优先级冲突排查：对象 Roo Code 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-042 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo…；计费口径：扩展开源免费（Apache-2.0）… · 记录 D04-deepen-042 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器…；上下文：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩… · 记录 D04-deepen-042 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-042 |
| 验收指标 | 逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-042） · 记录 D04-deepen-042 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-042 |

## 可核验事实清单（D04-deepen-042）

- **事实 1：** 工具身份：Roo Code 属于VS Code 编码代理扩展，厂商 Roo Code，适用版本 2026-12 当前版本（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- **事实 3：** 许可事实：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- **事实 4：** 数据条款：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- **事实 5：** 上下文限制：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- **事实 6：** 平台与模型：VS Code 扩展市场；支持 Anthropic、OpenAI、Gemini、OpenRouter、Ollama、LM Studio、Bedrock 等 provider…（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- **事实 7：** 命令示例：`侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo/rules 存放规则`（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- **事实 8：** 权限与沙箱：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- **事实 9：** 补充配置事实：Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚；场景过流/过温保护状态机：STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP…（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- **事实 10：** 官方来源：Roo Code 文档 https://docs.roocode.com/；核验日期 2026-12-16（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）

## 场景拆解与适用边界：深化：权限审批与沙箱实战手册：Roo…（D04-deepen-042）

围绕「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排…」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「配置优先级冲突排查：对象 Roo Code 的权限审批与沙箱实战，补权限实测、失败回退…」。

记录 D04-deepen-042 的成本与权限边界：计费口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key…；按任务记录调用量…；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

对 tool-09-permission-sandbox-config-conflict 的后续维护：关注 Roo Code 文档的版本更新与条款变化，定期检查默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-deepen-042）。

## 核心操作要点（D04-deepen-042）

1. **范围与完成定义。** 在「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排…」开始前固定范围：对象是 Roo Code（VS Code 编码代理扩展 · Roo Code），验收以「逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-deepen-042 的对象为 Roo Code（VS Code 编码代理扩展 · Roo Code），范围为 Roo Code 的权限审批与沙箱实战与过流/过温保护状态机项目落地。
2. **输入证据与上下文。** 整理「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排…」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve…，按需层只给与版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）。本页输入标识 tool-09-permission-sandbox-config-conflict，来源锚点 Roo Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve… 核对复位值与写后读回（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）。核验口径 D04-deepen-042：参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）。步骤记录 D04-deepen-042：基线命令侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排…」的通过标准不是“能跑”，而是逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-deepen-042）：逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）。
6. **失败模式与纠偏。** 重点检查默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode… 与请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）。反例记录（D04-deepen-042）：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…；次级风险请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异……（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）。
7. **权限数据与成本边界。** 成本口径按计费口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key…；按任务记录调用量… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试。边界记录（D04-deepen-042）：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）。…；成本口径计费口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key…；按任务记录调用量…（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 Roo Code 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核… 未退化后再切换并保留回滚路径（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）。复查安排（D04-deepen-042）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）。

### 权限审批与沙箱实战实操示例：Roo Code（D04-deepen-042）

```bash
# 记录 D04-deepen-042｜工具：Roo Code｜适用版本：2026-12 当前版本
# 1) 只读确认版本与当前生效配置层级
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）
# 2) 记录权限/沙箱事实：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-042-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-042.log
# 官方来源：https://docs.roocode.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-042）

| 维度 | 「深化：权限审批与沙箱实战手册：Roo Code…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Roo Code（VS Code 编码代理扩展 · Roo Code） | 适用版本 2026-12 当前版本；记录 D04-deepen-042 |
| 权限与审批 | 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器… | 审批/配置/日志证据 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：权限审批与沙箱实战手册：Roo…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：深化：权限审批与沙箱实战手册：Roo…（D04-deepen-042）

| 检查维度 | 「深化：权限审批与沙箱实战手册：Roo Code × 过流…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-042） |
| 事实来源 | 是否标注 Roo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-042） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-042） |
| 风险样例 | 是否覆盖默认逐步批准文件修改与命令；可配置 Auto-approve… | 反例、日志或测试用例 | 记录 D04-deepen-042 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-042 |

## 常见误区（D04-deepen-042）

1. **误区（D04-deepen-042）：** 在「深化：权限审批与沙箱实战手册：Roo Code × 过流…」中把「配置优先级冲突排查：对象 Roo Code 的权限审批与沙箱实战，补权限实测…」当口号，没有写成可执行验收标准（D04-deepen-042）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-042）：** 处理「深化：权限审批与沙箱实战手册：Roo Code × 过流…」时忽略默认逐步批准文件修改与命令；可配置 Auto-approve… 的触发条件，只按顺利路径测试（D04-deepen-042）；**纠正：** 为 D04-deepen-042 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-042）：** 撰写「深化：权限审批与沙箱实战手册：Roo Code × 过流…」时引用未标版本的二手资料或模型自造参数，替代 Roo Code 文档（D04-deepen-042）；**纠正：** 回到 D04-deepen-042 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-042）：** 推进「深化：权限审批与沙箱实战手册：Roo Code × 过流…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-042）；**纠正：** 对 D04-deepen-042 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-042）：** 交付「深化：权限审批与沙箱实战手册：Roo Code × 过流…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-042）；**纠正：** 为 D04-deepen-042 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D04-deepen-042）

- [ ] 已写明「深化：权限审批与沙箱实战手册：Roo Code × 过流…」的范围、禁止项与完成定义（D04-deepen-042）
- [ ] 已核对 Roo Code 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect… 与 Roo Code（VS Code 编码代理扩展 · Roo… 实际版本一致（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- [ ] 已为默认逐步批准文件修改与命令；可配置 Auto-approve… 准备失败注入或反例检查（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）

## 关联页面（D04-deepen-042）

- 基础页：[r04-042-tool-09-permission-sandbox.md](r04-042-tool-09-permission-sandbox.md)
- 同模块关联：[r04-deepen-045-tool-09-team-cost-sandbox-escape.md](r04-deepen-045-tool-09-team-cost-sandbox-escape.md)（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）

## 来源与核验日期（D04-deepen-042）

以下来源用于「深化：权限审批与沙箱实战手册：Roo Code × 过流…」口径核对（记录 D04-deepen-042），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- Roo Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-042）（补充：见「深化：权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机——配置优先级冲突排查」）

---

**上一篇**：[Roo Code 配置与规则文件实战：模拟前端项目落地——团队准入评分卡](./r04-deepen-041-tool-09-config-rule-team-admission.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Roo Code 配置实录：非交互批量与多文件补丁实战（DAC 波形）——hooks 故障](./r04-deepen-043-tool-09-noninteractive-multifile-hooks-fault.md)
