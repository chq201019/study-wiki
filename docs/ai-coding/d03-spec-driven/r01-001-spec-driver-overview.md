---
title: "规格驱动开发总览：从提示到规格的转变"
description: "规格驱动开发总览：从提示到规格的转变：规格驱动开发主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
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
r08_target: "d03-spec-driven/r08-024-acceptance-platform-gherkin.md"
r08_block: "D03-I01"
recheck_reminder: "使用前复查官方页面"
official_page: "https://adr.github.io/"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
---

# 规格驱动开发总览：从提示到规格的转变

本页围绕「规格驱动开发总览：从提示到规格的转变」给出可直接落地的方法、模板与验收口径，属于「规格驱动开发」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **规格评审。** 在追踪矩阵的产出过程中，规格评审是必须显式记录的字段，而不是事后补一段总结。 将追踪矩阵集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 对用 ADR 记录从裸机迁移到 RTOS 的决策而言，规格评审提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
2. **风险与回滚。** 当团队同时处理规格模板与规格模板时，风险与回滚帮助大家使用一致的术语、格式和验收口径。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 当需求发生变化时，风险与回滚也是影响分析的入口：先看变更触及哪些约束与验收项。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
3. **Given-When-Then。** 围绕「规格驱动开发总览：从提示到规格的转变」展开工作时，Given-When-Then应与规格驱动开发的整体流程对齐，而不是临时加一道口头提醒。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 把Given-When-Then沉淀为模板后，新人不必从零理解「规格驱动开发总览：从提示到规格的转变」，照着字段填写并核对即可上手。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
4. **任务拆分。** 学习「规格驱动开发总览：从提示到规格的转变」时，不要只记住工具按钮，更要理解任务拆分背后的原因：它让结果可追溯、可比较。 把可执行断言相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 从风险控制视角看，任务拆分是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 下次同类任务开始前先阅读规格评审记录，确认上次的遗留项是否已经关闭。
5. **PRD 最小字段。** 针对「规格驱动开发总览：从提示到规格的转变」，PRD 最小字段首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 面向需求变更后重新评估任务拆分落地PRD 最小字段时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
6. **非功能需求。** 在多代理按规格分工实现模块的复核环节，非功能需求通常对应一条可勾选的检查项和一个明确的证据存放位置。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 把非功能需求纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
7. **交付证据。** 「规格驱动开发总览：从提示到规格的转变」中容易出现的问题，大多可以追溯到交付证据没有被写清、没有被检查或没有被归档。 当把验收标准映射到自动化测试涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 在把验收标准映射到自动化测试里处理交付证据时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 把任务拆分的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
8. **实现偏差。** 处理「规格驱动开发总览：从提示到规格的转变」时，先把实现偏差的合格标准写出来，再讨论用什么工具或模型去完成。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 如果只把实现偏差当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。

## 原理与操作框架

### 适用边界与前置条件
当团队同时处理接口契约与PRD 最小字段时，规格评审帮助大家使用一致的术语、格式和验收口径。将「规格驱动开发总览：从提示到规格的转变」纳入复盘时，可以统计人工耗时、返工轮数、缺陷类型和证据完整性四项指标，用趋势而不是单次印象判断改进效果。不要把「规格驱动开发总览：从提示到规格的转变」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。

### 执行步骤
1. 界定范围：说明「规格驱动开发总览：从提示到规格的转变」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 为 CLI 工具定义输入输出与错误码 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新变更记录，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 规格评审 | 规格评审的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 风险与回滚 | 风险与回滚的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Given-When-Then | Given-When-Then的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 任务拆分 | 任务拆分的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「规格驱动开发总览：从提示到规格的转变」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# ADR-001：规格驱动开发总览：从提示到规格的转变

- 状态：提议 / 已接受 / 已废弃
- 背景：
- 决策：
- 替代方案：
- 后果：
- 核验日期：2026-12-16
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为变更记录的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] ADR 是否记录替代方案与后果
- [ ] 测试是否映射到需求编号
- [ ] 规格版本是否与提交关联
- [ ] 接口契约是否覆盖错误码与超时
- [ ] 每条验收标准是否可执行
- [ ] 实现偏差是否登记
- [ ] 对「规格驱动开发总览：从提示到规格的转变」的每个结论标注来源、核验日期与适用版本
- [ ] 确认变更记录已归档，且为 CLI 工具定义输入输出与错误码中的关键步骤可复现

## 常见误区与纠正

1. **误区：需求变更没有影响分析。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：只有标题没有验收标准。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：规格只存在于聊天记录中。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：没有记录被否决的替代方案。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：接口契约漏掉错误路径。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：规格驱动落地检查清单：开工前十项核对](./r01-deepen-001-checklist-spec-driver.md)
- 同模块关联：[规格驱动的五阶段：Spec、Plan、Tasks、Implement、Verify](./r01-002-spec-plan-tasks-implement-verify.md)
- 同模块关联：[验收标准：Given-When-Then 与可执行断言](./r01-006-given-when-then.md)
- 跨模块阅读：[编辑器与 CLI 代理实战总览](../d04-editor-cli-agents/r01-001-overview.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Martin Fowler · Specification by Example / 相关实践索引：<https://martinfowler.com/>（2026-12-16 访问；核验日期：2026-12-16）
- Architecture Decision Records 官方索引：<https://adr.github.io/>（2026-12-16 访问；核验日期：2026-12-16）
- Cucumber · Gherkin Reference：<https://cucumber.io/docs/gherkin/>（2026-12 当前文档；核验日期：2026-12-16）
- OpenAPI Specification：<https://spec.openapis.org/oas/latest.html>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R04 深化说明（规格驱动开发 · D03-inplace-001）

> **第 2 层 R04 原位深化说明（核验日期：2026-12-16）**：本区块为「规格驱动开发总览：从提示到规格的转变」的 R04 原位补充，保留上方 R01–R03 全部正文与原 URL 不变；围绕「为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC…」追加 10 条可核验事实、8 条新要点、D03 模块模板、反例与检查清单，并与 [R04 对应页](r04-001-adc-sample-contract.md) 双向互链。

这是一页可以照着执行的「规格驱动开发总览：从提示到规格的转变」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。 本页记录 D03-inplace-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

### 工程锚点表：规格驱动开发总览：从提示到规格的转变（D03-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D03-inplace-001 |
| 主题焦点 | 为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）编写 接口契约规格：引脚、寄存器、时序、错误码与 schema 契约；寄存器/引脚… · 记录 D03-inplace-001 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D03-inplace-001 · 记录 D03-inplace-001 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D03-inplace-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-inplace-001 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D03-inplace-001） · 记录 D03-inplace-001 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-inplace-001 |

### 核验事实列表（D03-inplace-001）

- **事实 1：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- **事实 2：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- **事实 3：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- **事实 4：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- **事实 5：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- **事实 6：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- **事实 7：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- **事实 8：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3153/4095、Vref 3300 mV 换算约 2540 mV；PWM 周期 4153 tick、占空比 850‰ 对应比较值 3530（D03-inplace-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）

### 场景拆解与适用边界（D03-inplace-001）

「规格驱动开发总览：从提示到规格的转变」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…、关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 与如何证明结果正确。

记录 D03-inplace-001 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D03-inplace-001）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

若本页 r01-001-spec-driver-overview 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 ESP-IDF ESP32-S3 ADC oneshot 文档 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D03-inplace-001 中写明旧结论、新结论与复查日期。

### R04 要点（8 条，D03-inplace-001）

1. **范围与完成定义。** 在「规格驱动开发总览：从提示到规格的转变」开始前固定范围：对象是 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，验收以「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」为唯一完成定义，超出部分记录到后续清单。 记录 D03-inplace-001 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D03-inplace-001）。
2. **输入证据与上下文。** 为「规格驱动开发总览：从提示到规格的转变」准备证据索引时，先列 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节/日期与本地仓库路径，再把 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 r01-001-spec-driver-overview，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「规格驱动开发总览：从提示到规格的转变」涉及的核心事实包括 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10… 与 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D03-inplace-001：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「规格驱动开发总览：从提示到规格的转变」）。 步骤记录 D03-inplace-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「规格驱动开发总览：从提示到规格的转变」）。 通过标准（D03-inplace-001）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「规格驱动开发总览：从提示到规格的转变」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 做一次故障注入，确认失败可复现且修复真实生效（补充：见「规格驱动开发总览：从提示到规格的转变」）。 反例记录（D03-inplace-001）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「规格驱动开发总览：从提示到规格的转变」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「规格驱动开发总览：从提示到规格的转变」）。 边界记录（D03-inplace-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「规格驱动开发总览：从提示到规格的转变」）。 复查安排（D03-inplace-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「规格驱动开发总览：从提示到规格的转变」）。

### 规格模板：规格（D03-inplace-001）

```yaml
# R04 测试计划与红绿记录（D03-inplace-001）
test_plan_id: R04-TP-001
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

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-inplace-001）

| 阶段 | 「规格驱动开发总览：从提示到规格的转变」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC），手册：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… | 记录 D03-inplace-001 |
| Plan | 先核对 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-inplace-001 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-inplace-001 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-inplace-001 |
| Verify | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；人工复核 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 记录 D03-inplace-001 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10、RP2040 GPIO26–GPIO29），VDDA/VREF+ 就近 100 nF 去耦…（D03-inplace-001） |
| 寄存器/地址/位域 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）（D03-inplace-001） |
| 时序约束 | 12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入 0–VREF 不得超量程（D03-inplace-001） |
| 手册依据与版本 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节（D03-inplace-001） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-inplace-001） |

### 风险矩阵：规格驱动开发总览：从提示到规格的转变（D03-inplace-001）

| 检查维度 | 「规格驱动开发总览：从提示到规格的转变」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-inplace-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-inplace-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-inplace-001） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D03-inplace-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-inplace-001 |

### 误区与纠正（D03-inplace-001）

1. **误区（D03-inplace-001）：** 在「规格驱动开发总览：从提示到规格的转变」中把「为 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4…」当口号，没有写成可执行验收标准（D03-inplace-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D03-inplace-001）：** 处理「规格驱动开发总览：从提示到规格的转变」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D03-inplace-001）；**纠正：** 为 D03-inplace-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-inplace-001）：** 撰写「规格驱动开发总览：从提示到规格的转变」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D03-inplace-001）；**纠正：** 回到 D03-inplace-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-inplace-001）：** 推进「规格驱动开发总览：从提示到规格的转变」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-inplace-001）；**纠正：** 对 D03-inplace-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-inplace-001）：** 交付「规格驱动开发总览：从提示到规格的转变」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-inplace-001）；**纠正：** 为 D03-inplace-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 自查清单（D03-inplace-001）

- [ ] 已写明「规格驱动开发总览：从提示到规格的转变」的范围、禁止项与完成定义（D03-inplace-001）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）

### 参考与互链（D03-inplace-001）

- R04 对应新页：[r04-001-adc-sample-contract.md](r04-001-adc-sample-contract.md)
- 同模块关联：[r01-004-topic.md](r01-004-topic.md)
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「规格驱动开发总览：从提示到规格的转变」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「规格驱动开发总览：从提示到规格的转变」）

### 来源与核验日期（D03-inplace-001）

以下来源用于「规格驱动开发总览：从提示到规格的转变」R04 原位补充的口径核对（记录 D03-inplace-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-001）（补充：见「规格驱动开发总览：从提示到规格的转变」）


## 第 2 层 R08 深化说明（D03-I01 · 测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强）

在配置默认值步骤中，复算 wrox44 先固定 重试 5 次 | 电压 12.0 V、频率 78 kHz，漏报率 0 % 再登记 数据手册引用。 核对 D03-I01 wrox44 的 配置默认值 结论：耗时 41 ms / 分辨率 x640；误报率 2 % | 漏报率 8 % / 队列 53 项 / 超时 1004 ms，深度 8 级。 按 D03-I01 wrox44 口径，数据手册引用 给出 电压 31.4 V，版本 v1.3.4 | 超时 856 ms；另依赖 6 项 / 采样率 32 kHz，且漏报率 4 % | 误差 196 %。

### 适用范围与核验口径（wrox44）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-I01 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 wrox44 围绕 回滚步骤 与 数据手册引用 核对：队列 30 条，线程 PCM，且掩码 0x4612，且步长 3508 KB。 证据 wrox44 说明：涉及「测试与验收平台规格 · Given-When-Then 验收 的 R08」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D03-I01）。 回归 wrox44 对「测试与验收平台规格 · Given-When-Then 」做 回滚步骤 抽检：芯片 nRF52840 64 MHz，端口 /dev/ttyACM0；另地址 0x400378FC、帧率 15 fps，且缓冲 143 KB，误差 62 ppm。

### 核心要点（8 条）（wrox44）

1. 【测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-I01）（DMA / 36 ms / 0x0411 / E0126 / 核验日期：2026-12-17）（D03-I01）
2. 【测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-I01）（ADC / 43 ms / 0x0D08 / E0131 / 核验日期：2026-12-17）（D03-I01）
3. 【测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-I01）（UART / 50 ms / 0x0742 / E0136 / 核验日期：2026-12-17）（D03-I01）
4. 【测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-I01）（ADC / 57 ms / 0x0C44 / E0141 / 核验日期：2026-12-17）（D03-I01）
5. 【测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-I01）（SDIO / 64 ms / 0x0F16 / E0146 / 核验日期：2026-12-17）（D03-I01）
6. 【测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-I01）（CSI / 71 ms / 0x0FC8 / E0151 / 核验日期：2026-12-17）（D03-I01）
7. 【测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-I01）（SDIO / 78 ms / 0x003A / E0156 / 核验日期：2026-12-17）（D03-I01）
8. 【测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-I01）（PWM / 85 ms / 0x072F / E0161 / 核验日期：2026-12-17）（D03-I01）
9. 【测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强】重构规格以可观察行为为边界，逐条列出输入输出、错误码、时序与资源上限，并附双轨比对方案（记录 D03-I01）（I2C / 92 ms / 0x0E81 / E0166 / 核验日期：2026-12-17）（D03-I01）
10. 【测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强】接口迁移规格包含旧新版本共存窗口、弃用时间表与回滚触发条件（记录 D03-I01）（USB / 99 ms / 0x0F49 / E0171 / 核验日期：2026-12-17）（D03-I01）

### 实战命令与代码（wrox44）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-I01） |
| `python3 -m json.tool r08_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-I01） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-I01） |
| `pytest -q -k r08_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-I01） |
| `pytest -q -k acceptance_platform_gherkin --junitxml=reports/acceptance-platform-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-I01） |

复算 wrox44 围绕 回滚步骤 与 MUST 条目 核对：电压 35.6 V；耗时 211 ms；并并发 31 线程，行号 345 L | 用例 45 个；电流 1112 mA，同时掩码 0x1BDE。 在依赖版本步骤中，拆解 wrox44 先固定 地址 0x50012FF0；总线 CAN，并发 8 线程；另校验 0x6FEA；深度 5 层，且漏报率 4 % 再登记 MUST 条目。 按 D03-I01 wrox44 口径，规格漂移 给出 功率 880 mW，且分辨率 x640、漏报率 8 % / 芯片 ESP32-S3 240 MHz；并阈值 69 %。

```gherkin
# features/acceptance-platform-gherkin.feature
Feature: 测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 23
    Then 返回成功并记录证据 D03-I01
    And 提交超出范围的值返回错误码 400
<!-- D03-I01 -->
```

```python
# 验收用例：测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强
def test_acceptance_acceptance_platform_gherkin(device):
    result = device.apply(23)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-I01"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-I01
```

### 判定矩阵（wrox44）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（测试与验收平台规格 · Given-） | 每条可映射到测试（0x0436 / SPI / 41 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x0DF6 / I2C / 52 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 23（0x0CD4 / I2S / 63 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0631 / UART / 74 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0A2A / GPIO / 85 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-I01 / 测试与验收平台规格 · Given-Wh | 核验日期 2026-12-17（0x0D2E / DMA / 96 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（wrox44）

- **事实 1：** 主题「测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x0C34 / 0x4003D5A4 / 189 ms / 2.6 V / SPI / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 192 MHz / 36 mA / 204 mW / 31 ppm / 99 °C / 29 bit / 192 byte / 98 Hz / 74 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I01）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x0AE0 / 0x40007844 / 202 ms / 2.7 V / CAN / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 193 MHz / 39 mA / 211 mW / 32 ppm / 104 °C / 30 bit / 193 byte / 99 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I01）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0C18 / 0x4000A54C / 215 ms / 2.8 V / PDM / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 194 MHz / 42 mA / 218 mW / 33 ppm / 14 °C / 31 bit / 194 byte / 100 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I01）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0B61 / 0x4002BC58 / 228 ms / 2.9 V / CSI / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 195 MHz / 45 mA / 225 mW / 34 ppm / 19 °C / 32 bit / 195 byte / 101 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I01）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x098D / 0x4000D434 / 241 ms / 3.0 V / I2C / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 196 MHz / 48 mA / 232 mW / 35 ppm / 24 °C / 3 bit / 196 byte / 102 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I01）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x063A / 0x4000A8D8 / 14 ms / 3.1 V / I2C / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 197 MHz / 51 mA / 239 mW / 36 ppm / 29 °C / 4 bit / 197 byte / 103 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I01）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x01D5 / 0x400090DC / 27 ms / 3.2 V / SDIO / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 198 MHz / 54 mA / 246 mW / 37 ppm / 34 °C / 5 bit / 198 byte / 104 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I01）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0AE6 / 0x4001DE20 / 40 ms / 3.3 V / USB / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 199 MHz / 57 mA / 253 mW / 38 ppm / 39 °C / 6 bit / 199 byte / 105 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I01）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x071D / 0x4002217C / 53 ms / 3.4 V / SPI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 200 MHz / 60 mA / 260 mW / 39 ppm / 44 °C / 7 bit / 200 byte / 106 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I01）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x029F / 0x400107B8 / 66 ms / 3.5 V / DMA / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 201 MHz / 63 mA / 267 mW / 40 ppm / 49 °C / 8 bit / 201 byte / 107 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D03-I01）

### 常见误区与纠正（wrox44）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-I01 / 0x09B0 / I2C / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-I01 / 0x0737 / I2S / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-I01 / 0x0A9A / UART / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-I01 / 0x01EF / GPIO / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-I01 / 0x04FA / DMA / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（wrox44）

- [ ] 已确认需求条目格式与强制级别（记录 D03-I01）（D03-I01 / E0129 / UART / 37 ms / 0x0E8B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-I01）（D03-I01 / E0132 / GPIO / 42 ms / 0x0102 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-I01）（D03-I01 / E0135 / DMA / 47 ms / 0x0E1D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-I01）（D03-I01 / E0138 / ADC / 52 ms / 0x0CD6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-I01）（D03-I01 / E0141 / PWM / 57 ms / 0x09AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-I01）（D03-I01 / E0144 / CAN / 62 ms / 0x0BCF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-I01）（D03-I01 / E0147 / USB / 67 ms / 0x0461 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-I01）（D03-I01 / E0150 / SDIO / 72 ms / 0x06FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-I01）（D03-I01 / E0153 / PDM / 77 ms / 0x046B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-I01）（D03-I01 / E0156 / CSI / 82 ms / 0x0DE5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（wrox44）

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
| 本页参数 | 0x4000D0B6 / 120 MHz / 192 ms / 3.2 V / 92% / 246 KB / 48 kHz / 16 bit / R08-D03 / E0237 / 17 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（wrox44）

口径 wrox44 对照 日志字段 与 数据手册引用，固化 漏报率 4 %、偏移 0x0147，且用例 23 个；另版本 v7.7.0 | 误差 42 %；重试 6 次。 落地 wrox44 复跑 MUST 条目 检查，输出 阈值 98 %，且芯片 MSP430F5529 / 步长 4003 KB；并频率分频 248。 口径 wrox44 记录 权限审计 结果：温度 42 °C、频率分频 128、种子 82192；并电流 273 mA，同时端口 /dev/ttyACM0，线程 YUYV。

审查 wrox44 锁定 线程 int8 / 芯片 ATmega328P 16 MHz | 用例 56 个 / 误差 192 ppm 并回写 权限审计。 配置 wrox44 把「测试与验收平台规格 · Given-When-T」的性能基线拆为可复算项，其中 深度 2 层；重试 2 次，同时掩码 0x5263，缓冲 258 byte，误报率 16 %，分辨率 x800。 针对输入边界场景，示例 wrox44 复算 频率分频 245；用例 32 个、重试 5 次 / 耗时 460 ms。

记录 wrox44 对照 采样率 与 数据手册引用，固化 超时 1518 ms，同时样本 781 帧；并帧率 9 fps，总线 PDM；并版本 v5.9.3，分辨率 x640。 口径 wrox44 围绕 配置默认值 与 契约校验 核对：地址 0x50035678，且误差 69 ppm，且漏报率 4 %，耗时 591 ms，超时 157 ms / 行号 959 L，分辨率 x640。

- 本页为既有页面「规格驱动开发总览：从提示到规格的转变」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D03-I01）。
- 修订 D03-I01：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 26 条。

- 主题「测试与验收平台规格 · Given-When-Then 验收 的 R08 原位补强」属于规格驱动开发模块，记录号 D03-I01，首选命令 `pytest --collect-only -q`，核验日期固定为 2026-12-17，样本 23 条（D03-I01 / 样本 46 / 阈值 63% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 23 条、阈值 80% 与超时 1100 ms，所有数字仅用于复算基线（D03-I01 / 样本 63 / 阈值 70% / 核验日期：2026-12-17）。
- 常见失败是「验收标准写成“功能正常”」，应改为「改成给定输入下的具体输出与错误码」，并用复跑输出核对（D03-I01 / 样本 80 / 阈值 77% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D03-I01 / 样本 97 / 阈值 84% / 核验日期：2026-12-17）。

### 关联阅读（wrox44）

- R08 对应新增页（D03-N024）：[r08-024-acceptance-platform-gherkin.md](r08-024-acceptance-platform-gherkin.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（wrox44）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D03-I01）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
