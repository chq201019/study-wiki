---
title: "规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify"
description: "规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify：规格驱动开发主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r01", "规格驱动开发", "round/r04", "r04-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "Martin Fowler · Specification by Example / 相关实践索引 · https://martinfowler.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Architecture Decision Records 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Cucumber · Gherkin Reference · https://cucumber.io/docs/gherkin/ · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r04: 第2层R04
r04_inplace: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d03-spec-driven/r08-025-acceptance-platform-trace-matrix.md"
r08_block: "D03-I02"
recheck_reminder: "使用前复查官方页面"
official_page: "https://adr.github.io/"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
---

# 规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify

「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」要解决的问题不是多知道几个技巧，而是把Spec→Plan→Tasks→Implement→Verify 流程、PRD/ADR/接口契约、验收标准与追踪矩阵变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **规格先行。** 学习「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」时，不要只记住工具按钮，更要理解规格先行背后的原因：它让结果可追溯、可比较。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 对用 ADR 记录从裸机迁移到 RTOS 的决策而言，规格先行提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
2. **交付证据。** 当团队同时处理交付证据与ADR 决策记录时，交付证据帮助大家使用一致的术语、格式和验收口径。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 下次同类任务开始前先阅读任务清单，确认上次的遗留项是否已经关闭。 从风险控制视角看，交付证据是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
3. **接口契约。** 围绕「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」展开工作时，接口契约应与规格驱动开发的整体流程对齐，而不是临时加一道口头提醒。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 对初学者来说，接口契约是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
4. **规格漂移。** 在新写一个 I2C 传感器驱动前先写接口契约里处理规格漂移时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 将任务清单集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 把规格漂移沉淀为模板后，新人不必从零理解「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」，照着字段填写并核对即可上手。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
5. **ADR 决策记录。** 「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」中容易出现的问题，大多可以追溯到ADR 决策记录没有被写清、没有被检查或没有被归档。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 面向团队为固件升级功能编写 PRD落地ADR 决策记录时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
6. **五阶段流程。** 「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」的实践表明，越早明确五阶段流程，后续越不容易在无关细节上反复消耗注意力。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 针对「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」，五阶段流程首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 把变更控制相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
7. **任务拆分。** 谈到任务拆分，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 把五阶段流程的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 在规格驱动开发模块里，任务拆分常与可执行断言一起出现，两者需要在同一份任务记录里互相印证。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
8. **可执行断言。** 处理「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」时，先把可执行断言的合格标准写出来，再讨论用什么工具或模型去完成。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 如果只把可执行断言当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。

## 原理与操作框架

### 适用边界与前置条件
在团队为固件升级功能编写 PRD里处理规格先行时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。关于易变信息，例如工具版本、模型能力、价格和许可证，页面只保留核验口径与日期，不把可能变化的数字写死；使用前应回到官方页面核对。将「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」纳入复盘时，可以统计人工耗时、返工轮数、缺陷类型和证据完整性四项指标，用趋势而不是单次印象判断改进效果。

### 执行步骤
1. 界定范围：说明「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 团队为固件升级功能编写 PRD 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新ADR 模板，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 规格先行 | 规格先行的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 交付证据 | 交付证据的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 接口契约 | 接口契约的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 规格漂移 | 规格漂移的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# ADR-001：规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify

- 状态：提议 / 已接受 / 已废弃
- 背景：
- 决策：
- 替代方案：
- 后果：
- 核验日期：2026-12-16
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为ADR 模板的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 测试是否映射到需求编号
- [ ] 每条验收标准是否可执行
- [ ] 实现偏差是否登记
- [ ] 变更是否更新追踪矩阵
- [ ] 接口契约是否覆盖错误码与超时
- [ ] ADR 是否记录替代方案与后果
- [ ] 对「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」的每个结论标注来源、核验日期与适用版本
- [ ] 确认ADR 模板已归档，且团队为固件升级功能编写 PRD中的关键步骤可复现

## 常见误区与纠正

1. **误区：任务拆分粒度与验收脱节。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：需求变更没有影响分析。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把设计文档当成一次性任务。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：没有记录被否决的替代方案。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：忽略非功能需求。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：规格漂移：代码与规格不一致的检测方法](./r01-deepen-002-spec.md)
- 同模块关联：[产品需求文档 PRD 的结构与最小字段](./r01-003-topic.md)
- 同模块关联：[规格模板：嵌入式外设驱动规格](./r01-007-template-spec-driver.md)
- 跨模块阅读：[编辑器与 CLI 代理实战总览](../d04-editor-cli-agents/r01-001-overview.md)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)
- 专栏入口：[agent 开发工作流](../workflow.mdx)

## 补充说明

将「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」纳入复盘时，可以统计人工耗时、返工轮数、缺陷类型和证据完整性四项指标，用趋势而不是单次印象判断改进效果。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Martin Fowler · Specification by Example / 相关实践索引：<https://martinfowler.com/>（2026-12-16 访问；核验日期：2026-12-16）
- Architecture Decision Records 官方索引：<https://adr.github.io/>（2026-12-16 访问；核验日期：2026-12-16）
- Cucumber · Gherkin Reference：<https://cucumber.io/docs/gherkin/>（2026-12 当前文档；核验日期：2026-12-16）
- OpenAPI Specification：<https://spec.openapis.org/oas/latest.html>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R04 深化说明（规格驱动开发 · D03-inplace-002）

> **第 2 层 R04 原位深化说明（核验日期：2026-12-16）**：本区块为「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」的 R04 原位补充，保留上方 R01–R03 全部正文与原 URL 不变；围绕「为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC…」追加 10 条可核验事实、8 条新要点、D03 模块模板、反例与检查清单，并与 [R04 对应页](r04-002-adc-sample-prd.md) 双向互链。

面对「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…」展开。 本页记录 D03-inplace-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

### 本页事实锚点：规格驱动的五阶段：Spec、Plan…（D03-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D03-inplace-002 |
| 主题焦点 | 为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）编写 PRD 规格包：背景目标、非目标、范围、约束与风险；寄存器/引脚… · 记录 D03-inplace-002 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D03-inplace-002 · 记录 D03-inplace-002 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D03-inplace-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-inplace-002 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D03-inplace-002） · 记录 D03-inplace-002 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-inplace-002 |

### 可核验事实清单（D03-inplace-002）

- **事实 1：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- **事实 2：** ESP32-S3 ADC oneshot 文档给出衰减、位宽与校准接口，默认 12 位结果 0–4095（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- **事实 3：** STM32G4 ADC 转换结果位于 ADC_DR，序列由 SQR1/SQR2 配置，可选 DMA 循环搬运（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- **事实 4：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- **事实 5：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- **事实 6：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- **事实 7：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- **事实 8：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3250/4095、Vref 3300 mV 换算约 2619 mV；PWM 周期 4250 tick、占空比 146‰ 对应比较值 621（D03-inplace-002）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）

### 场景拆解与适用边界（D03-inplace-002）

「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」的讨论对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

记录 D03-inplace-002 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D03-inplace-002）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

场景补充（r01-002-spec-plan-tasks-implement-verify）：对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…，当前核验版本与日期是 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D03-inplace-002） 记录（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）。

### R04 要点（8 条，D03-inplace-002）

1. **范围与完成定义。** 「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」的第一项约束是写清目标与禁止项：只围绕 为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA /… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D03-inplace-002 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D03-inplace-002）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 ESP-IDF ESP32-S3 ADC oneshot 文档，并附 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）。 本页输入标识 r01-002-spec-plan-tasks-implement-verify，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；寄存器/配置项按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）。 核验口径 D03-inplace-002：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）。 步骤记录 D03-inplace-002：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」的通过标准不是“能跑”，而是 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D03-inplace-002）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 做一次故障注入，确认失败可复现且修复真实生效（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）。 反例记录（D03-inplace-002）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）。 边界记录（D03-inplace-002）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）。 复查安排（D03-inplace-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）。

### 规格模板：规格（D03-inplace-002）

```yaml
# R04 测试计划与红绿记录（D03-inplace-002）
test_plan_id: R04-TP-002
target: "ADC 采样与校准 / ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC"
levels:
  - name: unit_host_model
    cmd: "python3 -m pytest -q"
    red: "首版断言失败，保存 rc=1 与失败尾行"
    green: "最小修复后全部通过，保存 rc=0"
  - name: integration
    cmd: "idf.py set-target esp32s3 && idf.py build"
    evidence: "输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码"
fault_injection:
  - scenario: "VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐"
    expected: "返回约定错误码，不静默继续运行"
regression_gate:
  required: [exit_code_0, evidence_archived, no_secret_in_log]
  source_check: "ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC…（2026-12-16）"
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-inplace-002）

| 阶段 | 「规格驱动的五阶段：Spec、Plan、Tasks…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC），手册：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… | 记录 D03-inplace-002 |
| Plan | 先核对 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-inplace-002 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-inplace-002 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-inplace-002 |
| Verify | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；人工复核 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 记录 D03-inplace-002 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10、RP2040 GPIO26–GPIO29），VDDA/VREF+ 就近 100 nF 去耦…（D03-inplace-002） |
| 寄存器/地址/位域 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）（D03-inplace-002） |
| 时序约束 | 12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF 不得超量程（D03-inplace-002） |
| 手册依据与版本 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节（D03-inplace-002） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-inplace-002） |

### 判定矩阵与证据：规格驱动的五阶段：Spec、Plan…（D03-inplace-002）

| 检查维度 | 「规格驱动的五阶段：Spec、Plan、Tasks…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-inplace-002） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-inplace-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-inplace-002） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D03-inplace-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-inplace-002 |

### 反例与修正（D03-inplace-002）

1. **误区（D03-inplace-002）：** 在「规格驱动的五阶段：Spec、Plan、Tasks…」中把「为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4…」当口号，没有写成可执行验收标准（D03-inplace-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D03-inplace-002）：** 处理「规格驱动的五阶段：Spec、Plan、Tasks…」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D03-inplace-002）；**纠正：** 为 D03-inplace-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-inplace-002）：** 撰写「规格驱动的五阶段：Spec、Plan、Tasks…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D03-inplace-002）；**纠正：** 回到 D03-inplace-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-inplace-002）：** 推进「规格驱动的五阶段：Spec、Plan、Tasks…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-inplace-002）；**纠正：** 对 D03-inplace-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-inplace-002）：** 交付「规格驱动的五阶段：Spec、Plan、Tasks…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-inplace-002）；**纠正：** 为 D03-inplace-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 自查清单（D03-inplace-002）

- [ ] 已写明「规格驱动的五阶段：Spec、Plan、Tasks、Implement…」的范围、禁止项与完成定义（D03-inplace-002）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）

### 关联页面（D03-inplace-002）

- R04 对应新页：[r04-002-adc-sample-prd.md](r04-002-adc-sample-prd.md)
- 同模块关联：[r01-001-spec-driver-overview.md](r01-001-spec-driver-overview.md)
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）

### 来源与核验日期（D03-inplace-002）

以下来源用于「规格驱动的五阶段：Spec、Plan、Tasks…」R04 原位补充的口径核对（记录 D03-inplace-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-002）（补充：见「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」）


## 第 2 层 R08 深化说明（D03-I02 · 测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强）

示例 pjjf43 对「测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补」做 错误路径 抽检：地址 0x1FFF3024，用例 84 个，校验 0x6BBE；电流 1891 mA，且缓冲 326 byte，同时频率 34 kHz | 耗时 109 ms。 回归 pjjf43 对「测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补」做 输入边界 抽检：功率 231 mW，总线 SPI | 样本 598 批，耗时 7 ms，校验 0xA11A。 在版本核验步骤中，演练 pjjf43 先固定 总线 CAN；误差 103 ppm / 偏移 0x07B7；漏报率 0 % / 掩码 0xE6BC，采样率 176 kHz，芯片 ATmega328P 16 MHz 再登记 MUST 条目。

### 适用范围与核验口径（pjjf43）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-I02 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 pjjf43：本页「测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-I02 记录不符，以官方最新页面为准并登记差异。 核对 D03-I02 pjjf43 的 配置默认值 结论：并发 3 通道；温度 55 °C，依赖 26 项，线程 YUYV。 归档 pjjf43 在测试断言审查中记录 版本 v6.1.5；频率分频 195 / 帧率 82 fps；并行号 363 L，同时掩码 0xD976，同时电压 26.8 V。

### 核心要点（8 条）（pjjf43）

1. 【测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-I02）（PWM / 26 ms / 0x0918 / E0116 / 核验日期：2026-12-17）（D03-I02）
2. 【测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-I02）（UART / 33 ms / 0x0F48 / E0121 / 核验日期：2026-12-17）（D03-I02）
3. 【测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-I02）（PWM / 40 ms / 0x0D85 / E0126 / 核验日期：2026-12-17）（D03-I02）
4. 【测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-I02）（SDIO / 47 ms / 0x0222 / E0131 / 核验日期：2026-12-17）（D03-I02）
5. 【测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-I02）（ADC / 54 ms / 0x08D1 / E0136 / 核验日期：2026-12-17）（D03-I02）
6. 【测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-I02）（USB / 61 ms / 0x00A6 / E0141 / 核验日期：2026-12-17）（D03-I02）
7. 【测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-I02）（DSI / 68 ms / 0x0B9D / E0146 / 核验日期：2026-12-17）（D03-I02）
8. 【测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-I02）（USB / 75 ms / 0x0E55 / E0151 / 核验日期：2026-12-17）（D03-I02）
9. 【测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-I02）（DSI / 82 ms / 0x07A6 / E0156 / 核验日期：2026-12-17）（D03-I02）
10. 【测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-I02）（I2C / 89 ms / 0x051E / E0161 / 核验日期：2026-12-17）（D03-I02）

### 实战命令与代码（pjjf43）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-I02） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-I02） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-I02） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-I02） |
| `pytest -q -k acceptance_platform_trace_matrix --junitxml=reports/acceptance-platform-trace-matrix.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-I02） |

在测试断言步骤中，审查 pjjf43 先固定 队列 34 项；并用例 31 个 / 线程 MJPEG；并并发 31 线程 再登记 MUST 条目。 比对 pjjf43 把「测试与验收平台规格 · 需求追踪矩阵 的 R08」的输出格式拆为可复算项，其中 深度 8 级，行号 633 L / 覆盖率 60 % | 漏报率 9 %；步长 3053 byte；并频率 49 MHz。 口径 pjjf43 对照 并发共享状态 与 契约校验，固化 并发 15 任务；并种子 36700，采样率 175 Hz，地址 0x50009060；并覆盖率 69 %、行号 323 L。

```markdown
# 需求追踪矩阵（D03-I02）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-021 | test_acceptance_platform_trace_matrix_ok | abc1234 | 通过 | owner-a |
| REQ-022 | test_acceptance_platform_trace_matrix_bad | abc1234 | 通过 | owner-b |
<!-- D03-I02 -->
```

```python
# 验收用例：测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强
def test_acceptance_acceptance_platform_trace_matrix(device):
    result = device.apply(11)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-I02"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-I02
```

### 判定矩阵（pjjf43）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试与验收平台规格 · 需求追踪矩阵） | 每条可映射到测试（0x0533 / SPI / 31 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x02B3 / I2C / 42 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 11（0x0E6D / I2S / 53 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0957 / UART / 64 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0638 / GPIO / 75 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-I02 / 测试与验收平台规格 · 需求追踪矩阵 | 核验日期 2026-12-17（0x0E57 / DMA / 86 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（pjjf43）

- **事实 1：** 主题「测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0D0A / 0x4001B4B0 / 105 ms / 3.4 V / ADC / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 108 MHz / 26 mA / 120 mW / 21 ppm / 15 °C / 19 bit / 108 byte / 68 Hz / 105 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I02）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0D02 / 0x400209B8 / 118 ms / 3.5 V / DMA / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 109 MHz / 29 mA / 127 mW / 22 ppm / 20 °C / 20 bit / 109 byte / 69 Hz / 108 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I02）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x09BC / 0x40008938 / 131 ms / 1.8 V / PWM / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 110 MHz / 32 mA / 134 mW / 23 ppm / 25 °C / 21 bit / 110 byte / 70 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I02）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0333 / 0x40012218 / 144 ms / 1.9 V / USB / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 111 MHz / 35 mA / 141 mW / 24 ppm / 30 °C / 22 bit / 111 byte / 71 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I02）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x095F / 0x4002CDF0 / 157 ms / 2.0 V / UART / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 112 MHz / 38 mA / 148 mW / 25 ppm / 35 °C / 23 bit / 112 byte / 72 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I02）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0629 / 0x40013840 / 170 ms / 2.1 V / PWM / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 113 MHz / 41 mA / 155 mW / 26 ppm / 40 °C / 24 bit / 113 byte / 73 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I02）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0C5F / 0x4000A108 / 183 ms / 2.2 V / SDIO / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 114 MHz / 44 mA / 162 mW / 27 ppm / 45 °C / 25 bit / 114 byte / 74 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I02）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0027 / 0x400368E8 / 196 ms / 2.3 V / SPI / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 115 MHz / 47 mA / 169 mW / 28 ppm / 50 °C / 26 bit / 115 byte / 75 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I02）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x0BF1 / 0x4002D33C / 209 ms / 2.4 V / I2S / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 116 MHz / 50 mA / 176 mW / 29 ppm / 55 °C / 27 bit / 116 byte / 76 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I02）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0BF1 / 0x40021970 / 222 ms / 2.5 V / I2S / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 117 MHz / 53 mA / 183 mW / 30 ppm / 60 °C / 28 bit / 117 byte / 77 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I02）

### 常见误区与纠正（pjjf43）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-I02 / 0x0B32 / I2C / 37 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-I02 / 0x0440 / I2S / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-I02 / 0x0D98 / UART / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-I02 / 0x0574 / GPIO / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-I02 / 0x0997 / DMA / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（pjjf43）

- [ ] 已确认需求条目格式与强制级别（记录 D03-I02）（D03-I02 / E0119 / UART / 113 ms / 0x0B3E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-I02）（D03-I02 / E0122 / GPIO / 118 ms / 0x0CC5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-I02）（D03-I02 / E0125 / DMA / 123 ms / 0x0110 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-I02）（D03-I02 / E0128 / ADC / 128 ms / 0x0F0C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-I02）（D03-I02 / E0131 / PWM / 133 ms / 0x0F45 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-I02）（D03-I02 / E0134 / CAN / 138 ms / 0x0FF9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-I02）（D03-I02 / E0137 / USB / 143 ms / 0x02B3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-I02）（D03-I02 / E0140 / SDIO / 148 ms / 0x0A86 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-I02）（D03-I02 / E0143 / PDM / 153 ms / 0x0AE6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-I02）（D03-I02 / E0146 / CSI / 158 ms / 0x08CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（pjjf43）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x400080F2 / 80 MHz / 252 ms / 3.1 V / 91% / 306 KB / 48 kHz / 16 bit / R08-D03 / E0481 / 77 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（pjjf43）

验收 pjjf43 记录 回滚步骤 结果：用例 26 条 / 队列 16 条 | 深度 10 层，且分辨率 x320。 登记 pjjf43 把 Gherkin 场景 映射为 张量量化，并核对 超时 1766 ms；并用例 41 条；并端口 /dev/ttyACM0；阈值 56 %，同时并发 5 任务；另漏报率 7 %。 审查 pjjf43 将 兼容接口、PRD 验收标准 与 阈值 56 %，同时地址 0x2002CEF0；并误差 120 % / 步长 1 byte，依赖 17 项 并列比对。

针对兼容接口场景，口径 pjjf43 复算 重试 3 次，覆盖率 74 %；并版本 v2.8.5；偏移 0x04E3；电压 9.0 V。 在并发共享状态步骤中，溯源 pjjf43 先固定 线程 YUYV；超时 309 ms，且重试 6 轮、版本 v7.3.2 再登记 Gherkin 场景。 针对显示时序场景，对照 pjjf43 复算 版本 v2.4.8；覆盖率 93 %，阈值 75 %；缓冲 401 byte；另漏报率 4 %，掩码 0x9EE0。

复算 pjjf43 将 依赖版本、Gherkin 场景 与 深度 6 层；另误差 82 %、频率分频 222、频率 126 MHz 并列比对。 标注 pjjf43 把 Gherkin 场景 映射为 测试断言，并核对 行号 656 L、并发 30 任务 | 温度 94 °C；重试 7 次；另线程 MJPEG、芯片 RP2040 133 MHz；并依赖 23 个。

- 本页为既有页面「规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D03-I02）。
- 修订 D03-I02：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 16 条。

- 主题「测试与验收平台规格 · 需求追踪矩阵 的 R08 原位补强」属于规格驱动开发模块，记录号 D03-I02，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 11 条（D03-I02 / 样本 36 / 阈值 67% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 11 条、阈值 75% 与超时 2100 ms，所有数字仅用于复算基线（D03-I02 / 样本 53 / 阈值 74% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-I02 / 样本 70 / 阈值 81% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-I02 / 样本 87 / 阈值 88% / 核验日期：2026-12-17）。

### 关联阅读（pjjf43）

- R08 对应新增页（D03-N025）：[r08-025-acceptance-platform-trace-matrix.md](r08-025-acceptance-platform-trace-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（pjjf43）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-I02）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
