---
title: "深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核"
description: "数据条款复核：对象 Kilo Code 的非交互批量与多文件补丁实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "adc-sample"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-048-tool-10-noninteractive-multifile.md"
fact_card: true
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Kilo Code 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核

「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」不假设读者已记住手册细节，因此把对象 Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo… 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D04-deepen-048：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 事实速查表：深化：Kilo Code 配置实录…（D04-deepen-048）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code） · 记录 D04-deepen-048 |
| 主题焦点 | 数据条款复核：对象 Kilo Code 的非交互批量与多文件补丁实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-048 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式。；计费口径：扩展开源免费（Apache-2.0）… · 记录 D04-deepen-048 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。；上下文：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用… · 记录 D04-deepen-048 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-048 |
| 验收指标 | 逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-048） · 记录 D04-deepen-048 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-048 |

## 本页事实清单（D04-deepen-048）

- **事实 1：** 工具身份：Kilo Code 属于VS Code / JetBrains 编码代理扩展，厂商 Kilo Code，适用版本 2026-12 当前版本（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- **事实 3：** 许可事实：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- **事实 4：** 数据条款：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key 与零留存端点（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- **事实 5：** 上下文限制：支持 Orchestrator/Architect/Code/Debug 等模式与文件引用，上下文受所选模型窗口和自动压缩机制限制（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- **事实 6：** 平台与模型：VS Code、JetBrains（部分能力）、CLI 形态；支持 500+ 模型接入（含 OpenRouter、Anthropic、OpenAI、本地 Ollama 等）…（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- **事实 7：** 命令示例：`VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式`（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- **事实 8：** 权限与沙箱：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- **事实 9：** 补充配置事实：兼容 Roo/Cline 规则传统（.kilocode/rules、AGENTS.md），提供代码库索引与项目级规则；场景 ADC 采样与校准：STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot…（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- **事实 10：** 官方来源：Kilo Code 文档 https://kilocode.ai/docs/；核验日期 2026-12-16（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）

## 场景拆解与适用边界：深化：Kilo Code 配置实录…（D04-deepen-048）

本页从工程落地角度拆解「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准…」，把「数据条款复核：对象 Kilo Code 的非交互批量与多文件补丁实战，补权限实测、失败回退…」转成可执行的输入、动作、产物与证据，覆盖 Kilo Code（VS Code / JetBrains 编码代理扩展 ·…。

实施时先记录基线：运行 git diff --check && idf.py set-target esp32s3… 保存退出码、输出摘要与时间；再按单变量原则处理数据条款复核：对象 Kilo Code 的非交互批量与多文件补丁实战，补权限实测、失败回退…。若出现按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与……，停止叠加补丁，回到最小复现并对照官方来源修正（tool-10-noninteractive-multifile-data-terms-recheck）。

对 tool-10-noninteractive-multifile-data-terms-recheck 的后续维护：关注 Kilo Code 文档的版本更新与条款变化，定期检查按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-deepen-048）。

## 实践要点速览（D04-deepen-048）

1. **范围与完成定义。** 在「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准…」开始前固定范围：对象是 Kilo Code（VS Code / JetBrains 编码代理扩展 ·…，验收以「逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-deepen-048 的对象为 Kilo Code（VS Code / JetBrains 编码代理扩展 ·…，范围为 Kilo Code 的非交互批量与多文件补丁实战与 ADC 采样与校准项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 Kilo Code 文档，并附许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）。本页输入标识 tool-10-noninteractive-multifile-data-terms-recheck，来源锚点 Kilo Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：Apache-2.0 开源（Kilo-Org/kilocode 仓库为准）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）。；权限：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 核对复位值与写后读回（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）。核验口径 D04-deepen-048：参数版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `VS Code 侧栏打开 Kilo Code` 记录基线，再实施与数据条款复核：对象 Kilo Code 的非交互批量与多文件补丁实战，补权限实测、失败回退… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-deepen-048：基线命令 VS Code 侧栏打开 Kilo Code，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 对「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准…」的验收把在 ADC 采样与校准项目运行 `VS Code 侧栏打开 Kilo Code` 并保存版本、配置、权限输出… 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-048）。通过标准（D04-deepen-048）：逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）。
6. **失败模式与纠偏。** 重点检查按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与…… 与扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）。反例记录（D04-deepen-048）：按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与……；次级风险扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置……（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）。边界记录（D04-deepen-048）：扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置…；成本口径计费口径：扩展开源免费（Apache-2.0）；模型按 provider 用量计费…；按任务记录调用量…（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-048） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）。复查安排（D04-deepen-048）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）。

### 非交互批量与多文件补丁实战实操示例：Kilo Code（D04-deepen-048）

```bash
# 记录 D04-deepen-048｜工具：Kilo Code｜适用版本：2026-12 当前版本
# 1) 核对版本与非交互命令行入口
VS Code 侧栏打开 Kilo Code
# 2) 限定任务目录与超时，生成补丁后由人工审查
mkdir -p /tmp/r04_D04-deepen-048 && cp -a . /tmp/r04_D04-deepen-048/work
# 工具命令示例：VS Code 侧栏打开 Kilo Code；斜杠命令 /init、/new、/modes；设置中配置 provider key 与自定义模式。
# 3) 仅接受显式文件范围的 diff，检查空白与越界文件
git diff --stat && git diff --check
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-048.log
# 4) 失败时回滚到基线提交，保留失败日志与退出码
# git reset --hard HEAD
# 官方来源：https://kilocode.ai/docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-048）

| 维度 | 「深化：Kilo Code 配置实录…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Kilo Code（VS Code / JetBrains 编码代理扩展 · Kilo Code… | 适用版本 2026-12 当前版本；记录 D04-deepen-048 |
| 权限与审批 | 按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准，可开启自动批准白名单与 .kiloignore。| 审批/配置/日志证据 |
| 成本与配额 | 扩展开源免费（Apache-2.0）；模型按 provider 用量计费，应用内可选托管额度；以官网价格为准。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 扩展将请求发往所选 provider 或 Kilo 网关；数据留存与训练取决于端点与账户设置，企业应使用自管 key… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：Kilo Code 配置实录…） | 迁移清单与回滚提交 |

## 证据与判定表：深化：Kilo Code 配置实录…（D04-deepen-048）

| 检查维度 | 「深化：Kilo Code 配置实录：非交互批量与多文件补…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-048） |
| 事实来源 | 是否标注 Kilo Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-048） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-048） |
| 风险样例 | 是否覆盖按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… | 反例、日志或测试用例 | 记录 D04-deepen-048 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-048 |

## 易错点对照（D04-deepen-048）

1. **误区（D04-deepen-048）：** 在「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战…」中把「数据条款复核：对象 Kilo Code 的非交互批量与多文件补丁实战…」当口号，没有写成可执行验收标准（D04-deepen-048）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Kilo Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-048）：** 处理「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战…」时忽略按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 的触发条件，只按顺利路径测试（D04-deepen-048）；**纠正：** 为 D04-deepen-048 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-048）：** 撰写「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战…」时引用未标版本的二手资料或模型自造参数，替代 Kilo Code 文档（D04-deepen-048）；**纠正：** 回到 D04-deepen-048 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-048）：** 推进「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-048）；**纠正：** 对 D04-deepen-048 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-048）：** 交付「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-048）；**纠正：** 为 D04-deepen-048 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D04-deepen-048）

- [ ] 已写明「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC…」的范围、禁止项与完成定义（D04-deepen-048）
- [ ] 已核对 Kilo Code 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：VS Code 侧栏打开 Kilo Code… 与 Kilo Code（VS Code / JetBrains… 实际版本一致（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- [ ] 已为按模式控制读写/执行/浏览器工具组；默认对命令与写操作请求批准… 准备失败注入或反例检查（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）

## 相关页面（D04-deepen-048）

- 基础页：[r04-048-tool-10-noninteractive-multifile.md](r04-048-tool-10-noninteractive-multifile.md)
- 同模块关联：[r04-deepen-063-tool-13-noninteractive-multifile-cost-time.md](r04-deepen-063-tool-13-noninteractive-multifile-cost-time.md)（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）

## 来源与核验日期（D04-deepen-048）

以下来源用于「深化：Kilo Code 配置实录：非交互批量与多文件补丁实…」口径核对（记录 D04-deepen-048），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- Kilo Code 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-048）（补充：见「深化：Kilo Code 配置实录：非交互批量与多文件补丁实战（ADC 采样校准）——数据条款复核」）

---

**上一篇**：[权限审批与沙箱实战手册：Kilo Code × 上电时序与低功耗唤醒——版本升级行为回归](./r04-deepen-047-tool-10-permission-sandbox-upgrade-behavior.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[在PWM 死区与互补输出任务中核验 Kilo Code 的hooks 自定义命令与门禁实战](./r04-deepen-049-tool-10-hooks-gates-perm-audit.md)
