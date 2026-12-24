---
title: "权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机"
description: "围绕 Roo Code 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务过流/过温保护状态机任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-protect"]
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

# 权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机

「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」面向需要交付结果的读者：读完应能说清对象 Roo Code（VS Code 编码代理扩展 · Roo Code）、关键参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug… 与如何证明结果正确。本页记录 D04-new-042：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 本页信息卡：权限审批与沙箱实战手册：Roo…（D04-new-042）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Roo Code（VS Code 编码代理扩展 · Roo Code） · 记录 D04-new-042 |
| 主题焦点 | 围绕 Roo Code 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务过流/过温保护状态机任务 · 记录 D04-new-042 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo…；计费口径：扩展开源免费（Apache-2.0）… · 记录 D04-new-042 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。；权限：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器…；上下文：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩… · 记录 D04-new-042 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-042 |
| 验收指标 | 逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-042） · 记录 D04-new-042 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-042 |

## 可核验事实清单（10 项）（D04-new-042）

- **事实 1：** 工具身份：Roo Code 属于VS Code 编码代理扩展，厂商 Roo Code，适用版本 2026-12 当前版本（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- **事实 3：** 许可事实：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- **事实 4：** 数据条款：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- **事实 5：** 上下文限制：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- **事实 6：** 平台与模型：VS Code 扩展市场；支持 Anthropic、OpenAI、Gemini、OpenRouter、Ollama、LM Studio、Bedrock 等 provider…（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- **事实 7：** 命令示例：`侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo/rules 存放规则`（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- **事实 8：** 权限与沙箱：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- **事实 9：** 补充配置事实：Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚；场景过流/过温保护状态机：STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP…（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- **事实 10：** 官方来源：Roo Code 文档 https://docs.roocode.com/；核验日期 2026-12-16（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）

## 场景拆解与适用边界：权限审批与沙箱实战手册：Roo…（D04-new-042）

本页处理「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」中的具体环节——「围绕 Roo Code 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离…」，所有建议都落到命令、表格、代码块或检查项上。

本页 tool-09-permission-sandbox 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及围绕 Roo Code 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离… 的寄存器、时序或电气参数必须回到 Roo Code 文档核对并标注验证方式（D04-new-042）。

页面 D04-new-042 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 4014/4095、Vref 3300 mV → 3234 mV；周期 1110 tick、占空比 200‰ → 比较值 222；3510 mA 经 20 mΩ 检流 → 702 mV；输入 1210 token、输出 210 token 按 0.30/1.20 美元每百万 token 估算 \$0.000615。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）。

## 关键结论与口径（D04-new-042）

1. **范围与完成定义。** 在「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」开始前固定范围：对象是 Roo Code（VS Code 编码代理扩展 · Roo Code），验收以「逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-new-042 的对象为 Roo Code（VS Code 编码代理扩展 · Roo Code），范围为 Roo Code 的权限审批与沙箱实战与过流/过温保护状态机项目落地。
2. **输入证据与上下文。** 上下文从 Roo Code 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与围绕 Roo Code 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离… 直接相关的行号窗口。本页输入标识 tool-09-permission-sandbox，来源锚点 Roo Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 把「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D04-new-042：参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect/Ask/Debug…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）。步骤记录 D04-new-042：基线命令侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-042），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）。通过标准（D04-new-042）：逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）。反例记录（D04-new-042）：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…；次级风险请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异……（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-042）：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）。…；成本口径计费口径：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key…；按任务记录调用量…（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）。复查安排（D04-new-042）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）。

### 权限审批与沙箱实战实操示例：Roo Code（D04-new-042）

```bash
# 记录 D04-new-042｜工具：Roo Code｜适用版本：2026-12 当前版本
# 1) 只读确认版本与当前生效配置层级
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）
# 2) 记录权限/沙箱事实：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-042-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-042.log
# 官方来源：https://docs.roocode.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-042）

| 维度 | 「权限审批与沙箱实战手册：Roo Code ×…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Roo Code（VS Code 编码代理扩展 · Roo Code） | 适用版本 2026-12 当前版本；记录 D04-new-042 |
| 权限与审批 | 默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器… | 审批/配置/日志证据 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（权限审批与沙箱实战手册：Roo Code ×…） | 迁移清单与回滚提交 |

## 检查维度对照：权限审批与沙箱实战手册：Roo…（D04-new-042）

| 检查维度 | 「权限审批与沙箱实战手册：Roo Code × 过流…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-042） |
| 事实来源 | 是否标注 Roo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-042） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-042） |
| 风险样例 | 是否覆盖默认逐步批准文件修改与命令；可配置 Auto-approve… | 反例、日志或测试用例 | 记录 D04-new-042 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-042 |

## 误区与纠正（D04-new-042）

1. **误区（D04-new-042）：** 在「权限审批与沙箱实战手册：Roo Code × 过流…」中把「围绕 Roo Code 的权限审批与沙箱实战（审批档位、白名单/拒绝规则…」当口号，没有写成可执行验收标准（D04-new-042）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Roo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-042）：** 处理「权限审批与沙箱实战手册：Roo Code × 过流…」时忽略默认逐步批准文件修改与命令；可配置 Auto-approve… 的触发条件，只按顺利路径测试（D04-new-042）；**纠正：** 为 D04-new-042 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-042）：** 撰写「权限审批与沙箱实战手册：Roo Code × 过流…」时引用未标版本的二手资料或模型自造参数，替代 Roo Code 文档（D04-new-042）；**纠正：** 回到 D04-new-042 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-042）：** 推进「权限审批与沙箱实战手册：Roo Code × 过流…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-042）；**纠正：** 对 D04-new-042 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-042）：** 交付「权限审批与沙箱实战手册：Roo Code × 过流…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-042）；**纠正：** 为 D04-new-042 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D04-new-042）

- [ ] 已写明「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」的范围、禁止项与完成定义（D04-new-042）
- [ ] 已核对 Roo Code 文档的版本/章节并记录核验日期 2026-12-16（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：侧栏选择模式（Code/Architect… 与 Roo Code（VS Code 编码代理扩展 · Roo… 实际版本一致（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- [ ] 已为默认逐步批准文件修改与命令；可配置 Auto-approve… 准备失败注入或反例检查（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）

## 深化与延伸（D04-new-042）

- 配套深化页：[r04-deepen-042-tool-09-permission-sandbox-config-conflict.md](r04-deepen-042-tool-09-permission-sandbox-config-conflict.md)
- 同模块关联：[r04-048-tool-10-noninteractive-multifile.md](r04-048-tool-10-noninteractive-multifile.md)（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）

## 来源与核验日期（D04-new-042）

以下来源用于「权限审批与沙箱实战手册：Roo Code × 过流…」口径核对（记录 D04-new-042），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- Roo Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-042）（补充：见「权限审批与沙箱实战手册：Roo Code × 过流/过温保护状态机」）

---

**上一篇**：[Roo Code 配置与规则文件实战：模拟前端项目落地](./r04-041-tool-09-config-rule.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Roo Code 配置实录：非交互批量与多文件补丁实战（DAC 波形）](./r04-043-tool-09-noninteractive-multifile.md)
