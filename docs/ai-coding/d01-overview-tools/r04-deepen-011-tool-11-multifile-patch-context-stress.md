---
title: "深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测"
description: "上下文窗口压测：围绕 Kilo Code 在 ADC 采样与校准任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r04-011-tool-11-multifile-patch.md"
fact_card: true
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Kilo Code 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测

「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」不假设读者已记住手册细节，因此把对象 Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo… 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D01-deepen-011：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：Kilo Code 事实卡…（D01-deepen-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code） · 记录 D01-deepen-011 |
| 主题焦点 | 上下文窗口压测：围绕 Kilo Code 在 ADC 采样与校准任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录 · 记录 D01-deepen-011 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式。；计费口径：扩展开源免费（Apache-2.0）… · 记录 D01-deepen-011 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。；上下文：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用… · 记录 D01-deepen-011 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-deepen-011 |
| 验收指标 | 逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-deepen-011） · 记录 D01-deepen-011 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-deepen-011 |

## 事实与参数记录（D01-deepen-011）

- **事实 1：** 工具身份：Kilo Code 属于VS Code / JetBrains 编码代理扩展，厂商 Kilo Code，适用版本 2026-12 当前版本（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- **事实 3：** 许可事实：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- **事实 4：** 数据条款：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- **事实 5：** 上下文限制：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用，上下文受所选模型窗口和自动压缩机制限制（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- **事实 6：** 平台与模型：VS Code、JetBrains（部分能力）、CLI 形态；支持 500+ 模型接入（含 OpenRouter、Anthropic、OpenAI、本地 Ollama 等）…（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- **事实 7：** 命令示例：`VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式`（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- **事实 8：** 权限与沙箱：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- **事实 9：** 补充配置事实：兼容 Roo/Cline 规则传统（.kilocode/rules、AGENTS.md），提供代码库索引与项目级规则；场景 ADC 采样与校准：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- **事实 10：** 官方来源：Kilo Code 文档 https://kilocode.ai/docs/；核验日期 2026-12-16（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）

## 场景拆解与适用边界：深化：Kilo Code 事实卡…（D01-deepen-011）

本页从工程落地角度拆解「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」，把「上下文窗口压测：围绕 Kilo Code 在 ADC 采样与校准任务的选型补失败案例…」转成可执行的输入、动作、产物与证据，覆盖 Kilo Code（VS Code / JetBrains 编码代理扩展 ·…。

若要把本页 tool-11-multifile-patch-context-stress 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 与扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置…… 的检查仍然有效，再更新来源日期与适用版本（D01-deepen-011）。

页面 D01-deepen-011 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 2089/4095、Vref 3300 mV → 1683 mV；周期 3089 tick、占空比 587‰ → 比较值 1813；2289 mA 经 49 mΩ 检流 → 1121 mV；输入 2989 token、输出 489 token 按 0.30/1.20 美元每百万 token 估算 \$0.001484。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）。

## 操作要点（8 条）（D01-deepen-011）

1. **范围与完成定义。** 面向「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」，先签任务卡再动手：完成条件为逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…，禁止修改与 Kilo Code 的上下文窗口压测与 ADC 采样与校准项目落地无关的文件、配置与依赖。记录 D01-deepen-011 的对象为 Kilo Code（VS Code / JetBrains 编码代理扩展 ·…，范围为 Kilo Code 的上下文窗口压测与 ADC 采样与校准项目落地。
2. **输入证据与上下文。** 把 Kilo Code 文档的官方章节与本地命令输出放在同一证据目录，按 Kilo Code（VS Code / JetBrains 编码代理扩展 ·… 的版本过滤；与上下文窗口压测：围绕 Kilo Code 在 ADC 采样与校准任务的选型补失败案例… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-11-multifile-patch-context-stress，来源锚点 Kilo Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」涉及的核心事实包括版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、… 与许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）。核验口径 D01-deepen-011：参数版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `VS Code 侧栏打开 Kilo Code` 记录基线，再实施与上下文窗口压测：围绕 Kilo Code 在 ADC 采样与校准任务的选型补失败案例… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D01-deepen-011：基线命令 VS Code 侧栏打开 Kilo Code，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 Kilo Code 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D01-deepen-011）：逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）。反例记录（D01-deepen-011）：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与……；次级风险扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置……（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D01-deepen-011）：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置…；成本口径计费口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费…；按任务记录调用量…（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）。
8. **归档复查与迁移。** 交付后写清「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」的适用边界、上下文窗口压测：围绕 Kilo Code 在 ADC 采样与校准任务的选型补失败案例… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D01-deepen-011）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）。

### 选型核验命令：Kilo Code（D01-deepen-011）

```bash
# 记录 D01-deepen-011｜工具：Kilo Code｜适用版本：2026-12 当前版本
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
VS Code 侧栏打开 Kilo Code
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。
#    许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。
#    数据：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点。
# 3) 在 ADC 采样与校准 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-deepen-011.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://kilocode.ai/docs/
```

### 选型判定矩阵（D01-deepen-011）

| 维度 | 「深化：Kilo Code 事实卡…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code… | 适用版本 2026-12 当前版本；记录 D01-deepen-011 |
| 权限与审批 | 按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。| 审批/配置/日志证据 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：Kilo Code 事实卡…） | 迁移清单与回滚提交 |

## 记录与判定表：深化：Kilo Code 事实卡…（D01-deepen-011）

| 检查维度 | 「深化：Kilo Code 事实卡：多文件补丁与冲突处理的…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-deepen-011） |
| 事实来源 | 是否标注 Kilo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-deepen-011） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-deepen-011） |
| 风险样例 | 是否覆盖按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… | 反例、日志或测试用例 | 记录 D01-deepen-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-deepen-011 |

## 误区与纠正（D01-deepen-011）

1. **误区（D01-deepen-011）：** 在「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本…」中把「上下文窗口压测：围绕 Kilo Code 在 ADC 采样与校准…」当口号，没有写成可执行验收标准（D01-deepen-011）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D01-deepen-011）：** 处理「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本…」时忽略按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 的触发条件，只按顺利路径测试（D01-deepen-011）；**纠正：** 为 D01-deepen-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-deepen-011）：** 撰写「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本…」时引用未标版本的二手资料或模型自造参数，替代 Kilo Code 文档（D01-deepen-011）；**纠正：** 回到 D01-deepen-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-deepen-011）：** 推进「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-deepen-011）；**纠正：** 对 D01-deepen-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-deepen-011）：** 交付「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-deepen-011）；**纠正：** 为 D01-deepen-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D01-deepen-011）

- [ ] 已写明「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本…」的范围、禁止项与完成定义（D01-deepen-011）
- [ ] 已核对 Kilo Code 文档的版本/章节并记录核验日期 2026-12-16（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code… 与 Kilo Code（VS Code / JetBrains… 实际版本一致（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- [ ] 已为按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 准备失败注入或反例检查（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）

## 相关条目（D01-deepen-011）

- 基础页：[r04-011-tool-11-multifile-patch.md](r04-011-tool-11-multifile-patch.md)
- 同模块关联：[r04-deepen-007-tool-07-migration-exit-hw-task-eval.md](r04-deepen-007-tool-07-migration-exit-hw-task-eval.md)（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）

## 来源与核验日期（D01-deepen-011）

以下来源用于「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本…」口径核对（记录 D01-deepen-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- Kilo Code 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-011）（补充：见「深化：Kilo Code 事实卡：多文件补丁与冲突处理的版本、价格与边界——上下文窗口压测」）

---

**上一篇**：[面向嵌入式硬件团队的 Roo Code 规则文件与项目约束核对——退出迁移演练](./r04-deepen-010-tool-10-rules-file-exit-drill.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Aider 在电源与电机项目中的 hooks 门禁与失败阻断要点——非交互 CI 集成](./r04-deepen-012-tool-12-hooks-gate-ci-noninteractive.md)
