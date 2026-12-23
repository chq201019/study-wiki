---
title: "深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘"
description: "多文件冲突复盘：对象 dsh (DeepSeek Harness) 的非交互批量与多文件补丁实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-068-tool-14-noninteractive-multifile.md"
fact_card: true
sources:
  - "DeepSeek 开放平台文档 · https://api-docs.deepseek.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "DeepSeek 定价 · https://api-docs.deepseek.com/quick_start/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘

本页处理「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」中的具体环节——「多文件冲突复盘：对象 dsh (DeepSeek Harness) 的非交互批量与多文件补丁实战…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D04-deepen-068：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型…」，核验日期 2026-12-16。

## 场景事实卡：深化：dsh (DeepSeek…（D04-deepen-068）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理 · DeepSeek） · 记录 D04-deepen-068 |
| 主题焦点 | 多文件冲突复盘：对象 dsh (DeepSeek Harness) 的非交互批量与多文件补丁实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-068 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh…；计费口径：Harness 本体开源免费… · 记录 D04-deepen-068 |
| 寄存器/事实/环境 | 许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器…；上下文：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI… · 记录 D04-deepen-068 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-068 |
| 验收指标 | 逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-068） · 记录 D04-deepen-068 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-068 |

## 10 条具体事实（D04-deepen-068）

- **事实 1：** 工具身份：dsh (DeepSeek Harness) 属于终端 / Web / headless 编码代理，厂商 DeepSeek，适用版本 2026-12 当前版本（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- **事实 2：** 计费事实：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出 token 计费，缓存命中价更低；套餐与折扣以官网为准（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- **事实 3：** 许可事实：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- **事实 4：** 数据条款：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练、日志留存期限与所在区域，敏感代码需脱敏或走本地模型（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- **事实 5：** 上下文限制：上下文上限取决于所选 DeepSeek 模型；会话支持长任务与压缩，headless 单任务模式适合 CI 与脚本化闭环（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；TUI、Web 与 headless 三种 profile；围绕 DeepSeek 模型生态，可扩展插件与工具（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- **事实 7：** 命令示例：`npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh --version`（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- **事实 8：** 权限与沙箱：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器/临时目录运行并限制网络与凭据挂载（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- **事实 9：** 补充配置事实：profile 分层将基础插件、团队工具与个人偏好叠加；headless 单任务适合接入脚本与 CI，输出可作为验收证据；场景 DAC 波形与滤波输出：STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- **事实 10：** 官方来源：DeepSeek 开放平台文档 https://api-docs.deepseek.com/；核验日期 2026-12-16（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）

## 场景拆解与适用边界：深化：dsh (DeepSeek…（D04-deepen-068）

围绕「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战…」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「多文件冲突复盘：对象 dsh (DeepSeek Harness)…」。

团队复用时，把 tool-14-noninteractive-multifile-multifile-conflict 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器……、DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…… 与成本口径计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量…，避免同类问题在 dsh (DeepSeek Harness)（终端 / Web /… 上重复出现。

场景补充（tool-14-noninteractive-multifile-multifile-conflict）：对象为 dsh (DeepSeek Harness)（终端 / Web /…，当前核验版本与日期是 2026-12 当前版本；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量… 记录（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）。

## 落地步骤要点（D04-deepen-068）

1. **范围与完成定义。** 在「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战…」开始前固定范围：对象是 dsh (DeepSeek Harness)（终端 / Web / headless…，验收以「逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令…」为唯一完成定义，超出部分记录到后续清单。记录 D04-deepen-068 的对象为 dsh (DeepSeek Harness)（终端 / Web / headless…，范围为 dsh (DeepSeek Harness) 的非交互批量与多文件补丁实战与 DAC…。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 DeepSeek 开放平台文档，并附许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）。本页输入标识 tool-14-noninteractive-multifile-multifile-conflict，来源锚点 DeepSeek 开放平台文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：客户端开源或社区分发（许可证以官方仓库为准）；DeepSeek 模型为专有服务（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）。；权限：按 profile 叠加插件包能力；支持工作目录约束与命令审批… 核对复位值与写后读回（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）。核验口径 D04-deepen-068：参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `npm i -g @deepseek-ai/dsh（包名以官方为准）` 记录基线，再实施与多文件冲突复盘：对象 dsh (DeepSeek Harness)… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-deepen-068：基线命令 npm i -g @deepseek-ai/dsh（包名以官方为准），验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 dsh (DeepSeek Harness) 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）。通过标准（D04-deepen-068）：逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款、上下文限制、平台模型、命令…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）。
6. **失败模式与纠偏。** 「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战…」的风险清单至少包含按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器……；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D04-deepen-068）：按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器……；次级风险 DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议……（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）。边界记录（D04-deepen-068）：DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议…；成本口径计费口径：Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走…；按任务记录调用量…（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-068） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）。复查安排（D04-deepen-068）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）。

### 非交互批量与多文件补丁实战实操示例：dsh (DeepSeek Harness)（D04-deepen-068）

```bash
# 记录 D04-deepen-068｜工具：dsh (DeepSeek Harness)｜适用版本：2026-12 当前版本
# 1) 核对版本与非交互命令行入口
npm i -g @deepseek-ai/dsh（包名以官方为准）
# 2) 限定任务目录与超时，生成补丁后由人工审查
mkdir -p /tmp/r04_D04-deepen-068 && cp -a . /tmp/r04_D04-deepen-068/work
# 工具命令示例：npm i -g @deepseek-ai/dsh（包名以官方为准）；dsh tui；dsh web；dsh headless "跑测试并修复失败"；dsh --version。
# 3) 仅接受显式文件范围的 diff，检查空白与越界文件
git diff --stat && git diff --check
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-068.log
# 4) 失败时回滚到基线提交，保留失败日志与退出码
# git reset --hard HEAD
# 官方来源：https://api-docs.deepseek.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-068）

| 维度 | 「深化：dsh (DeepSeek Harness…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | dsh (DeepSeek Harness)（终端 / Web / headless 编码代理… | 适用版本 2026-12 当前版本；记录 D04-deepen-068 |
| 权限与审批 | 按 profile 叠加插件包能力；支持工作目录约束与命令审批；headless 模式应在容器… | 审批/配置/日志证据 |
| 成本与配额 | Harness 本体开源免费（以官方仓库 LICENSE 为准）；模型走 DeepSeek API 按每百万输入/输出… | 账单或配额面板 + 人工工时 |
| 数据与合规 | DeepSeek API 的数据处理按 DeepSeek 开放平台隐私政策与用户协议；企业应核对是否用于训练… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：dsh (DeepSeek…） | 迁移清单与回滚提交 |

## 验收判定表：深化：dsh (DeepSeek…（D04-deepen-068）

| 检查维度 | 「深化：dsh (DeepSeek Harness)…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-068） |
| 事实来源 | 是否标注 DeepSeek 开放平台文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-068） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-068） |
| 风险样例 | 是否覆盖按 profile 叠加插件包能力；支持工作目录约束与命令审批… | 反例、日志或测试用例 | 记录 D04-deepen-068 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-068 |

## 反模式提醒（D04-deepen-068）

1. **误区（D04-deepen-068）：** 在「深化：dsh (DeepSeek Harness) 配置实录…」中把「多文件冲突复盘：对象 dsh (DeepSeek Harness)…」当口号，没有写成可执行验收标准（D04-deepen-068）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 dsh (DeepSeek Harness) 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D04-deepen-068）：** 处理「深化：dsh (DeepSeek Harness) 配置实录…」时忽略按 profile 叠加插件包能力；支持工作目录约束与命令审批… 的触发条件，只按顺利路径测试（D04-deepen-068）；**纠正：** 为 D04-deepen-068 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-068）：** 撰写「深化：dsh (DeepSeek Harness) 配置实录…」时引用未标版本的二手资料或模型自造参数，替代 DeepSeek 开放平台文档（D04-deepen-068）；**纠正：** 回到 D04-deepen-068 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-068）：** 推进「深化：dsh (DeepSeek Harness) 配置实录…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-068）；**纠正：** 对 D04-deepen-068 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-068）：** 交付「深化：dsh (DeepSeek Harness) 配置实录…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-068）；**纠正：** 为 D04-deepen-068 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-deepen-068）

- [ ] 已写明「深化：dsh (DeepSeek Harness) 配置实录…」的范围、禁止项与完成定义（D04-deepen-068）
- [ ] 已核对 DeepSeek 开放平台文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：npm i -g @deepseek-ai… 与 dsh (DeepSeek Harness)（终端 /… 实际版本一致（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- [ ] 已为按 profile 叠加插件包能力；支持工作目录约束与命令审批… 准备失败注入或反例检查（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）

## 延伸页面（D04-deepen-068）

- 基础页：[r04-068-tool-14-noninteractive-multifile.md](r04-068-tool-14-noninteractive-multifile.md)
- 同模块关联：[r04-deepen-020-tool-04-team-cost-multifile-conflict.md](r04-deepen-020-tool-04-team-cost-multifile-conflict.md)（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）

## 来源与核验日期（D04-deepen-068）

以下来源用于「深化：dsh (DeepSeek Harness) 配置实录…」口径核对（记录 D04-deepen-068），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- DeepSeek 开放平台文档：[https://api-docs.deepseek.com/](https://api-docs.deepseek.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- DeepSeek 定价：[https://api-docs.deepseek.com/quick_start/pricing](https://api-docs.deepseek.com/quick_start/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-068）（补充：见「深化：dsh (DeepSeek Harness) 配置实录：非交互批量与多文件补丁实战（DAC 波形）——多文件冲突复盘」）

---

**上一篇**：[权限审批与沙箱实战手册：dsh (DeepSeek Harness) × 过流/过温保护状](./r04-deepen-067-tool-14-permission-sandbox-hooks-fault.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[在上电时序与低功耗唤醒任务中核验 dsh (DeepSeek Harness) 的hook](./r04-deepen-069-tool-14-hooks-gates-sandbox-escape.md)
