---
title: "深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归"
description: "版本升级行为回归：对象 Kilo Code 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "power-bringup"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-047-tool-10-permission-sandbox.md"
fact_card: true
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Kilo Code 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归

本页从工程落地角度拆解「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」，把「版本升级行为回归：对象 Kilo Code 的权限审批与沙箱实战，补权限实测、失败回退…」转成可执行的输入、动作、产物与证据，覆盖 Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo…。本页记录 D04-deepen-047：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 本页事实锚点：深化：权限审批与沙箱实战手册…（D04-deepen-047）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code） · 记录 D04-deepen-047 |
| 主题焦点 | 版本升级行为回归：对象 Kilo Code 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-047 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式。；计费口径：扩展开源免费（Apache-2.0）… · 记录 D04-deepen-047 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。；上下文：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用… · 记录 D04-deepen-047 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-047 |
| 验收指标 | 逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-047） · 记录 D04-deepen-047 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-047 |

## 可核验事实清单（D04-deepen-047）

- **事实 1：** 工具身份：Kilo Code 属于VS Code / JetBrains 编码代理扩展，厂商 Kilo Code，适用版本 2026-12 当前版本（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- **事实 3：** 许可事实：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- **事实 4：** 数据条款：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- **事实 5：** 上下文限制：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用，上下文受所选模型窗口和自动压缩机制限制（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- **事实 6：** 平台与模型：VS Code、JetBrains（部分能力）、CLI 形态；支持 500+ 模型接入（含 OpenRouter、Anthropic、OpenAI、本地 Ollama 等）…（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- **事实 7：** 命令示例：`VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式`（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- **事实 8：** 权限与沙箱：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- **事实 9：** 补充配置事实：兼容 Roo/Cline 规则传统（.kilocode/rules、AGENTS.md），提供代码库索引与项目级规则；场景上电时序与低功耗唤醒：PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- **事实 10：** 官方来源：Kilo Code 文档 https://kilocode.ai/docs/；核验日期 2026-12-16（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）

## 场景拆解与适用边界：深化：权限审批与沙箱实战手册…（D04-deepen-047）

本页处理「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回…」中的具体环节——「版本升级行为回归：对象 Kilo Code 的权限审批与沙箱实战，补权限实测、失败回退…」，所有建议都落到命令、表格、代码块或检查项上。

记录 D04-deepen-047 的成本与权限边界：计费口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费…；按任务记录调用量…；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

若本页 tool-10-permission-sandbox-upgrade-behavior 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 Kilo Code 文档核对版本/章节 → 用 git diff --check && idf.py set-target esp32s3… 构造最小回归断言。修复后在记录 D04-deepen-047 中写明旧结论、新结论与复查日期。

## 核心操作要点（D04-deepen-047）

1. **范围与完成定义。** 面向「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回…」，先签任务卡再动手：完成条件为逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…，禁止修改与 Kilo Code 的权限审批与沙箱实战与上电时序与低功耗唤醒项目落地无关的文件、配置与依赖。记录 D04-deepen-047 的对象为 Kilo Code（VS Code / JetBrains 编码代理扩展 ·…，范围为 Kilo Code 的权限审批与沙箱实战与上电时序与低功耗唤醒项目落地。
2. **输入证据与上下文。** 为「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回…」准备证据索引时，先列 Kilo Code 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-10-permission-sandbox-upgrade-behavior，来源锚点 Kilo Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 把「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回…」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D04-deepen-047：参数版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`VS Code 侧栏打开 Kilo Code` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）。步骤记录 D04-deepen-047：基线命令 VS Code 侧栏打开 Kilo Code，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回…」的通过标准不是“能跑”，而是逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-deepen-047）：逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）。反例记录（D04-deepen-047）：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与……；次级风险扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置……（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）。边界记录（D04-deepen-047）：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置…；成本口径计费口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费…；按任务记录调用量…（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）。
8. **归档复查与迁移。** 交付后写清「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回…」的适用边界、版本升级行为回归：对象 Kilo Code 的权限审批与沙箱实战，补权限实测、失败回退… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-deepen-047）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）。

### 权限审批与沙箱实战实操示例：Kilo Code（D04-deepen-047）

```bash
# 记录 D04-deepen-047｜工具：Kilo Code｜适用版本：2026-12 当前版本
# 1) 只读确认版本与当前生效配置层级
VS Code 侧栏打开 Kilo Code
# 2) 记录权限/沙箱事实：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-047-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-047.log
# 官方来源：https://kilocode.ai/docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-047）

| 维度 | 「深化：权限审批与沙箱实战手册：Kilo Code…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code… | 适用版本 2026-12 当前版本；记录 D04-deepen-047 |
| 权限与审批 | 按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。| 审批/配置/日志证据 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：权限审批与沙箱实战手册：Kilo…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：深化：权限审批与沙箱实战手册…（D04-deepen-047）

| 检查维度 | 「深化：权限审批与沙箱实战手册：Kilo Code ×…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-047） |
| 事实来源 | 是否标注 Kilo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-047） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-047） |
| 风险样例 | 是否覆盖按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… | 反例、日志或测试用例 | 记录 D04-deepen-047 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-047 |

## 失败样例（D04-deepen-047）

1. **误区（D04-deepen-047）：** 在「深化：权限审批与沙箱实战手册：Kilo Code ×…」中把「版本升级行为回归：对象 Kilo Code 的权限审批与沙箱实战，补权限实测…」当口号，没有写成可执行验收标准（D04-deepen-047）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-047）：** 处理「深化：权限审批与沙箱实战手册：Kilo Code ×…」时忽略按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 的触发条件，只按顺利路径测试（D04-deepen-047）；**纠正：** 为 D04-deepen-047 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-047）：** 撰写「深化：权限审批与沙箱实战手册：Kilo Code ×…」时引用未标版本的二手资料或模型自造参数，替代 Kilo Code 文档（D04-deepen-047）；**纠正：** 回到 D04-deepen-047 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-047）：** 推进「深化：权限审批与沙箱实战手册：Kilo Code ×…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-047）；**纠正：** 对 D04-deepen-047 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-047）：** 交付「深化：权限审批与沙箱实战手册：Kilo Code ×…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-047）；**纠正：** 为 D04-deepen-047 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D04-deepen-047）

- [ ] 已写明「深化：权限审批与沙箱实战手册：Kilo Code ×…」的范围、禁止项与完成定义（D04-deepen-047）
- [ ] 已核对 Kilo Code 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code… 与 Kilo Code（VS Code / JetBrains… 实际版本一致（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- [ ] 已为按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 准备失败注入或反例检查（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）

## 关联页面（D04-deepen-047）

- 基础页：[r04-047-tool-10-permission-sandbox.md](r04-047-tool-10-permission-sandbox.md)
- 同模块关联：[r04-deepen-060-tool-12-team-cost-data-terms-recheck.md](r04-deepen-060-tool-12-team-cost-data-terms-recheck.md)（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）

## 来源与核验日期（D04-deepen-047）

以下来源用于「深化：权限审批与沙箱实战手册：Kilo Code ×…」口径核对（记录 D04-deepen-047），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- Kilo Code 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-047）（补充：见「深化：权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归」）

---

**上一篇**：[Kilo Code 配置与规则文件实战：DAC 波形项目落地——迁移退出演练](./r04-deepen-046-tool-10-config-rule-migration-drill.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复](./r04-deepen-048-tool-10-noninteractive-multifile-data-terms-recheck.md)
