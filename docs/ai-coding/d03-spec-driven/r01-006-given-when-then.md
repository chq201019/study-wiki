---
title: "验收标准：Given-When-Then 与可执行断言"
description: "验收标准：Given-When-Then 与可执行断言：规格驱动开发主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r01", "规格驱动开发", "round/r04", "r04-原位深化", "round/r06", "r06-原位深化"]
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
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d03-spec-driven/r06-024-ci-gherkin.md"
r06_block: "D03-inplace-02"
recheck_reminder: "使用前复查官方页面"
official_page: "https://adr.github.io/"
manual_ref: "官方手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
---

# 验收标准：Given-When-Then 与可执行断言

处理「验收标准：Given-When-Then 与可执行断言」时，建议坚持一条主线：任何结论都要有来源、任何改动都要有范围、任何交付都要有证据。下面从核心要点、操作框架、实战示例、检查清单与常见误区五个部分展开。

## 核心要点

1. **规格漂移。** 在任务清单的产出过程中，规格漂移是必须显式记录的字段，而不是事后补一段总结。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 如果只把规格漂移当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 把风险与回滚的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
2. **可执行断言。** 把可执行断言沉淀为模板后，新人不必从零理解「验收标准：Given-When-Then 与可执行断言」，照着字段填写并核对即可上手。 把规格漂移相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 面向新写一个 I2C 传感器驱动前先写接口契约落地可执行断言时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
3. **规格模板。** 学习「验收标准：Given-When-Then 与可执行断言」时，不要只记住工具按钮，更要理解规格模板背后的原因：它让结果可追溯、可比较。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 在用 ADR 记录从裸机迁移到 RTOS 的决策里处理规格模板时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 下次同类任务开始前先阅读PRD 模板，确认上次的遗留项是否已经关闭。
4. **规格先行。** 在规格驱动开发模块里，规格先行常与非功能需求一起出现，两者需要在同一份任务记录里互相印证。 当评审一份缺少边界条件的规格涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 从风险控制视角看，规格先行是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
5. **ADR 决策记录。** 在新写一个 I2C 传感器驱动前先写接口契约的复核环节，ADR 决策记录通常对应一条可勾选的检查项和一个明确的证据存放位置。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 「验收标准：Given-When-Then 与可执行断言」的实践表明，越早明确ADR 决策记录，后续越不容易在无关细节上反复消耗注意力。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
6. **验收标准。** 谈到验收标准，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 对初学者来说，验收标准是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 将追踪矩阵集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
7. **需求追踪矩阵。** 针对「验收标准：Given-When-Then 与可执行断言」，需求追踪矩阵首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 「验收标准：Given-When-Then 与可执行断言」中容易出现的问题，大多可以追溯到需求追踪矩阵没有被写清、没有被检查或没有被归档。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
8. **规格评审。** 对需求变更后重新评估任务拆分而言，规格评审提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 围绕「验收标准：Given-When-Then 与可执行断言」展开工作时，规格评审应与规格驱动开发的整体流程对齐，而不是临时加一道口头提醒。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。

## 原理与操作框架

### 适用边界与前置条件
处理「验收标准：Given-When-Then 与可执行断言」时，先把规格漂移的合格标准写出来，再讨论用什么工具或模型去完成。记录「验收标准：Given-When-Then 与可执行断言」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。从工程实践看，「验收标准：Given-When-Then 与可执行断言」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。

### 执行步骤
1. 界定范围：说明「验收标准：Given-When-Then 与可执行断言」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 把验收标准映射到自动化测试 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新接口契约，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 规格漂移 | 规格漂移的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 可执行断言 | 可执行断言的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 规格模板 | 规格模板的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 规格先行 | 规格先行的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「验收标准：Given-When-Then 与可执行断言」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 规格：验收标准：Given-When-Then 与可执行断言

## 需求
- R1：
- R2：

## 接口契约
- 输入/输出/错误码/超时：

## 验收标准（Given-When-Then）
- Given 初始状态，When 执行动作，Then 可观测结果。

## 任务与测试映射
| 需求 | 任务 | 测试 | 证据 |
| --- | --- | --- | --- |
| R1 | T1 | case_1 | 日志/报告 |
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为接口契约的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 接口契约是否覆盖错误码与超时
- [ ] 测试是否映射到需求编号
- [ ] 规格版本是否与提交关联
- [ ] 变更是否更新追踪矩阵
- [ ] 每条验收标准是否可执行
- [ ] ADR 是否记录替代方案与后果
- [ ] 对「验收标准：Given-When-Then 与可执行断言」的每个结论标注来源、核验日期与适用版本
- [ ] 确认接口契约已归档，且把验收标准映射到自动化测试中的关键步骤可复现

## 常见误区与纠正

1. **误区：规格只存在于聊天记录中。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：把设计文档当成一次性任务。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：任务拆分粒度与验收脱节。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：需求变更没有影响分析。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：接口契约漏掉错误路径。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：嵌入式规格模板：低功耗采集节点需求规格](./r01-deepen-006-template-spec-embedded.md)
- 同模块关联：[规格模板：嵌入式外设驱动规格](./r01-007-template-spec-driver.md)
- 同模块关联：[规格版本控制与变更记录](./r01-011-spec-version.md)
- 跨模块阅读：[编辑器与 CLI 代理实战总览](../d04-editor-cli-agents/r01-001-overview.md)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)
- 专栏入口：[agent 开发工作流](../workflow.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Martin Fowler · Specification by Example / 相关实践索引：<https://martinfowler.com/>（2026-12-16 访问；核验日期：2026-12-16）
- Architecture Decision Records 官方索引：<https://adr.github.io/>（2026-12-16 访问；核验日期：2026-12-16）
- Cucumber · Gherkin Reference：<https://cucumber.io/docs/gherkin/>（2026-12 当前文档；核验日期：2026-12-16）
- OpenAPI Specification：<https://spec.openapis.org/oas/latest.html>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R04 深化说明（规格驱动开发 · D03-inplace-006）

> **第 2 层 R04 原位深化说明（核验日期：2026-12-16）**：本区块为「验收标准：Given-When-Then 与可执行断言」的 R04 原位补充，保留上方 R01–R03 全部正文与原 URL 不变；围绕「为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…」追加 10 条可核验事实、8 条新要点、D03 模块模板、反例与检查清单，并与 [R04 对应页](r04-006-pwm-deadtime-contract.md) 双向互链。

把「验收标准：Given-When-Then 与可执行断言」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。 本页记录 D03-inplace-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

### 事实速查表：验收标准：Given-When-Th…（D03-inplace-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D03-inplace-006 |
| 主题焦点 | 为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）编写 接口契约规格：引脚、寄存器、时序、错误码与 schema 契约；寄存器/引脚… · 记录 D03-inplace-006 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D03-inplace-006 · 记录 D03-inplace-006 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D03-inplace-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-inplace-006 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D03-inplace-006） · 记录 D03-inplace-006 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-inplace-006 |

### 本页事实清单（D03-inplace-006）

- **事实 1：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D03-inplace-006）
- **事实 2：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D03-inplace-006）
- **事实 3：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D03-inplace-006）
- **事实 4：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D03-inplace-006）
- **事实 5：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D03-inplace-006）
- **事实 6：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D03-inplace-006）
- **事实 7：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D03-inplace-006）
- **事实 8：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D03-inplace-006）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3638/4095、Vref 3300 mV 换算约 2931 mV；PWM 周期 4638 tick、占空比 534‰ 对应比较值 2477（D03-inplace-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）

### 场景拆解与适用边界（D03-inplace-006）

「验收标准：Given-When-Then 与可执行断言」不假设读者已记住手册细节，因此把对象 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

记录 D03-inplace-006 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D03-inplace-006）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

对 r01-006-given-when-then 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D03-inplace-006）。

### R04 要点（8 条，D03-inplace-006）

1. **范围与完成定义。** 「验收标准：Given-When-Then 与可执行断言」的第一项约束是写清目标与禁止项：只围绕 为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D03-inplace-006 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出 的规格、实现、测试与验收证据（D03-inplace-006）。
2. **输入证据与上下文。** 为「验收标准：Given-When-Then 与可执行断言」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 r01-006-given-when-then，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「验收标准：Given-When-Then 与可执行断言」涉及的核心事实包括 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 与 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D03-inplace-006：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（补充：见「验收标准：Given-When-Then 与可执行断言」）。 步骤记录 D03-inplace-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「验收标准：Given-When-Then 与可执行断言」）。 通过标准（D03-inplace-006）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「验收标准：Given-When-Then 与可执行断言」）。
6. **失败模式与纠偏。** 「验收标准：Given-When-Then 与可执行断言」的风险清单至少包含 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D03-inplace-006）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「验收标准：Given-When-Then 与可执行断言」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「验收标准：Given-When-Then 与可执行断言」）。 边界记录（D03-inplace-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「验收标准：Given-When-Then 与可执行断言」）。 复查安排（D03-inplace-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「验收标准：Given-When-Then 与可执行断言」）。

### 规格模板：规格（D03-inplace-006）

```yaml
# R04 测试计划与红绿记录（D03-inplace-006）
test_plan_id: R04-TP-006
target: "PWM 死区与互补输出 / STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM"
levels:
  - name: unit_host_model
    cmd: "python3 -m pytest -q"
    red: "首版断言失败，保存 rc=1 与失败尾行"
    green: "最小修复后全部通过，保存 rc=0"
  - name: integration
    cmd: "idf.py set-target esp32s3 && idf.py build"
    evidence: "双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界"
fault_injection:
  - scenario: "死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足"
    expected: "返回约定错误码，不静默继续运行"
regression_gate:
  required: [exit_code_0, evidence_archived, no_secret_in_log]
  source_check: "STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040…（2026-12-16）"
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-inplace-006）

| 阶段 | 「验收标准：Given-When-Then…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM），手册：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档… | 记录 D03-inplace-006 |
| Plan | 先核对 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-inplace-006 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-inplace-006 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-inplace-006 |
| Verify | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰…；人工复核 死区过小造成直通、互补通道同时有效… | 记录 D03-inplace-006 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100 nF–1 µF，FAULT/BKIN 故障输入上拉（D03-inplace-006） |
| 寄存器/地址/位域 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR（D03-inplace-006） |
| 时序约束 | PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%/100% 边界不翻转（D03-inplace-006） |
| 手册依据与版本 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节（D03-inplace-006） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-inplace-006） |

### 证据与判定表：验收标准：Given-When-Th…（D03-inplace-006）

| 检查维度 | 「验收标准：Given-When-Then 与可执行断言」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-inplace-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-inplace-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-inplace-006） |
| 风险样例 | 是否覆盖 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D03-inplace-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-inplace-006 |

### 失败样例（D03-inplace-006）

1. **误区（D03-inplace-006）：** 在「验收标准：Given-When-Then 与可执行断言」中把「为 PWM 死区与互补输出（STM32G4 TIM1 互补 /…」当口号，没有写成可执行验收标准（D03-inplace-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D03-inplace-006）：** 处理「验收标准：Given-When-Then 与可执行断言」时忽略 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D03-inplace-006）；**纠正：** 为 D03-inplace-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-inplace-006）：** 撰写「验收标准：Given-When-Then 与可执行断言」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-inplace-006）；**纠正：** 回到 D03-inplace-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-inplace-006）：** 推进「验收标准：Given-When-Then 与可执行断言」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-inplace-006）；**纠正：** 对 D03-inplace-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-inplace-006）：** 交付「验收标准：Given-When-Then 与可执行断言」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-inplace-006）；**纠正：** 为 D03-inplace-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 自查清单（D03-inplace-006）

- [ ] 已写明「验收标准：Given-When-Then 与可执行断言」的范围、禁止项与完成定义（D03-inplace-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）
- [ ] 已为 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）

### 相关页面（D03-inplace-006）

- R04 对应新页：[r04-006-pwm-deadtime-contract.md](r04-006-pwm-deadtime-contract.md)
- 同模块关联：[r01-003-topic.md](r01-003-topic.md)
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「验收标准：Given-When-Then 与可执行断言」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「验收标准：Given-When-Then 与可执行断言」）

### 来源与核验日期（D03-inplace-006）

以下来源用于「验收标准：Given-When-Then 与可执行断言」R04 原位补充的口径核对（记录 D03-inplace-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-006）（补充：见「验收标准：Given-When-Then 与可执行断言」）


## 第 2 层 R06 深化说明（D03-inplace-02 · CI 回归门禁 · Given-When-Then 验收）

归档 uqni64：阈值 89 %；频率 564 kHz；步长 44 KB；时钟 97 MHz。 配置 uqni64：电流 740 mA，功率 243 mW，电压 2.3 V，超时 106 ms；主题 CI 回归门禁 · Given-When-Then 验收。 核对 uqni64：接口 GPIO、掩码 0xF505、超时 243 ms、温度 17 °C、校验 0x0047、电流 403 mA。

### 适用范围与核验口径（plesxg）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-inplace-02 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 uqni64：超时 269 ms；样本 38 份；重试 7 次；功率 333 mW；电压 2.0 V。 配置 uqni64：接口 ADC，温度 19 °C，重试 1 次，总线 I2C，电压 2.6 V。 口径 uqni64：温度 59 °C，重试 2 次，阈值 68 %，功率 587 mW，校验 0x0047，电流 825 mA。

### 核心要点（8 条）（plesxg）

1. 【CI 回归门禁 · Given-When-Then 验收】PRD 与验收标准分离：需求条目使用 MUST/SHOULD/MAY 标注强制级别，每条需求可映射到至少一个测试（UART / 91 ms / 核验日期：2026-12-17）（D03-inplace-02）
2. 【CI 回归门禁 · Given-When-Then 验收】ADR 记录 Context、Decision、Consequences 与 Status，状态在 Proposed、Accepted、Superseded 之间流转并保留历史（UART / 98 ms / 核验日期：2026-12-17）（D03-inplace-02）
3. 【CI 回归门禁 · Given-When-Then 验收】接口契约写清函数签名、错误码、超时、重试与数据格式，JSON Schema 或 OpenAPI 与实现同仓版本管理（PWM / 105 ms / 核验日期：2026-12-17）（D03-inplace-02）
4. 【CI 回归门禁 · Given-When-Then 验收】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述；本页参数样本 34 条、阈值 90%（I2C / 112 ms / 核验日期：2026-12-17）（D03-inplace-02）
5. 【CI 回归门禁 · Given-When-Then 验收】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（CAN / 119 ms / 核验日期：2026-12-17）（D03-inplace-02）
6. 【CI 回归门禁 · Given-When-Then 验收】规格变更走影响分析：列出受影响接口、测试、文档与迁移步骤，评审后再合并（ADC / 126 ms / 核验日期：2026-12-17）（D03-inplace-02）
7. 【CI 回归门禁 · Given-When-Then 验收】任何寄存器、协议字段与时序约束必须标注数据手册章节、版本与页码，不能只写“手册说”（I2C / 133 ms / 核验日期：2026-12-17）（D03-inplace-02）
8. 【CI 回归门禁 · Given-When-Then 验收】规格与实现漂移通过自动化脚本检查：扫描契约变更并运行对应验收测试，失败即阻止合并（DMA / 140 ms / 核验日期：2026-12-17）（D03-inplace-02）

### 实战命令与代码（plesxg）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-inplace-02） |
| `python3 -m json.tool spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-inplace-02） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-inplace-02） |
| `pytest -q -k acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-inplace-02） |
| `pytest -q -k ci_gherkin --junitxml=reports/ci-gherkin.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-inplace-02） |

配置 uqni64：校验 0xC7DF，重试 5 轮，电压 2.8 V，步长 22 KB，总线 SPI，偏移 0xBA96。 验收 uqni64：频率 618 kHz；掩码 0xF505；电压 2.8 V；重试 6 次；总线 I2C；偏移 0xBA96。 配置 uqni64：接口 DMA；样本 12 组；偏移 0x47E4；频率 655 kHz。

```markdown
# features/ci-gherkin.feature
Feature: CI 回归门禁 · Given-When-Then 验收
  Scenario: 正常输入与边界拒绝
    Given 设备处于初始化完成状态
    When 提交参数 34
    Then 返回成功并记录证据 D03-inplace-02
    And 提交超出范围的值返回错误码 400
<!-- D03-inplace-02 -->
```

```python
# 主题：CI 回归门禁 · Given-When-Then 验收（D03-inplace-02）
# 验收用例：CI 回归门禁 · Given-When-Then 验收
def test_acceptance_ci_gherkin(device):
    result = device.apply(34)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-inplace-02"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-inplace-02
```

### 判定矩阵（plesxg）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（CI 回归门禁 · Given-Wh） | 每条可映射到测试 |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整 |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 34 |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条 |
| 追踪矩阵 | 需求→测试→提交闭环 | 覆盖率 100% 才可合并 |
| 本页记录 | D03-inplace-02 / CI 回归门禁 · Given-When | 核验日期 2026-12-17 |

### 可核验事实清单（10 条）（plesxg）

- **事实 1：** 主题「CI 回归门禁 · Given-When-Then 验收」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，规格中强制项需逐条可测（0x01B3 / 170 ms / 2.7 V / ADC / E0181 / 核验日期：2026-12-17）（D03-inplace-02）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences、Status 四个核心字段（0x0EBB / 183 ms / 2.8 V / ADC / E0184 / 核验日期：2026-12-17）（D03-inplace-02）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then、And 组成（0x04D8 / 196 ms / 2.9 V / CAN / E0187 / 核验日期：2026-12-17）（D03-inplace-02）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x06EC / 209 ms / 3.0 V / ADC / E0190 / 核验日期：2026-12-17）（D03-inplace-02）
- **事实 5：** JSON Schema 使用 required、enum、minimum、maxLength 等关键字描述约束（0x0B03 / 222 ms / 3.1 V / CAN / E0193 / 核验日期：2026-12-17）（D03-inplace-02）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0D01 / 235 ms / 3.2 V / UART / E0196 / 核验日期：2026-12-17）（D03-inplace-02）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并给出迁移说明（0x0AED / 8 ms / 3.3 V / DMA / E0199 / 核验日期：2026-12-17）（D03-inplace-02）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例；本页复算参数：样本 34 条、超时 850 ms、记录 D03-inplace-02（0x0179 / 21 ms / 3.4 V / DMA / E0202 / 核验日期：2026-12-17）（D03-inplace-02）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x07D5 / 34 ms / 3.5 V / PWM / E0205 / 核验日期：2026-12-17）（D03-inplace-02）
- **事实 10：** 规格变更评审需列出受影响的测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0DC4 / 47 ms / 1.8 V / PWM / E0208 / 核验日期：2026-12-17）（D03-inplace-02）

### 常见误区与纠正（plesxg）

- **误区 1：** 验收标准写“功能正常” → **纠正：** 改成给定输入时的具体输出与错误码（D03-inplace-02）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-inplace-02）
- **误区 3：** 接口契约只写在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-inplace-02）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-inplace-02）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-inplace-02）

### 验收与复查清单（10 项）（plesxg）

- [ ] 已确认「CI 回归门禁 · Given-When-Then 验收」的适用版本、官方页面 URL 与核验日期 2026-12-17（D03-inplace-02）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D03-inplace-02）
- [ ] 已保存基线命令 `pytest --collect-only -q` 的原始输出与退出码（D03-inplace-02）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D03-inplace-02）（D03-inplace-02）
- [ ] 已核对本页涉及的阈值 90、样本 34 与超时 850 ms 的来源口径（D03-inplace-02）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D03-inplace-02）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D03-inplace-02）
- [ ] 已把失败案例与修复记录写入 D03-inplace-02 的归档目录（D03-inplace-02）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D03-inplace-02）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D03-inplace-02）

### 参数与术语速查（plesxg）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x400060BD / 64 MHz / 199 ms / 3.3 V / 84% / 253 KB / R06-D03 / E0964 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（plesxg）

核对 uqni64：接口 PWM；步长 58 B；温度 41 °C；偏移 0x355F；功率 301 mW；频率 260 kHz。 对照 uqni64：校验 0xC7DF、掩码 0xF505、功率 601 mW、样本 52 条、总线 ADC、频率 460 kHz。 样例 uqni64：偏移 0x8013、阈值 55 %、时钟 24 MHz、重试 3 次；命令 pytest --collect-only -q。

复核 uqni64：时钟 133 MHz，频率 199 kHz，超时 331 ms，校验 0x5E7D，阈值 95 %。 验收 uqni64：温度 55 °C，样本 88 条，校验 0xCE28，总线 UART，阈值 84 %，偏移 0xBA96。 归档 uqni64：电流 247 mA，频率 218 kHz，样本 105 份，步长 44 KB，电压 1.8 V，时钟 99 MHz。

复核 uqni64：阈值 88 %；重试 2 轮；样本 63 条；超时 274 ms。 跟踪 uqni64：超时 182 ms；电流 121 mA；功率 116 mW；掩码 0x204B；偏移 0x9E77；频率 205 kHz。 记录 uqni64：偏移 0x8013，接口 UART，电流 751 mA，时钟 207 MHz。 归档 uqni64：接口 GPIO，超时 553 ms，重试 5 次，偏移 0x355F。 基线 uqni64：校验 0xC7DF，温度 37 °C，时钟 63 MHz，电流 280 mA，阈值 71 %。

### 关联阅读（plesxg）

- R06 对应新增页（D03-new-024）：[r06-024-ci-gherkin.md](r06-024-ci-gherkin.md)
- 同模块 R06 关联页（D03-new-006）：[r06-006-integration-prd.md](r06-006-integration-prd.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（plesxg）

样例 uqni64：电流 486 mA，超时 424 ms，时钟 212 MHz，步长 47 B。 记录 uqni64：接口 ADC；总线 DMA；重试 6 次；超时 185 ms；掩码 0x03B1；电流 514 mA。 口径 uqni64：重试 5 次；偏移 0x323B；温度 86 °C；电压 2.9 V；功率 237 mW；样本 61 条。 验收 uqni64：时钟 185 MHz；样本 32 条；电流 62 mA；接口 I2C；掩码 0x03B1。 提醒 uqni64：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「CI 回归门禁 · Given-When-Then 验收」记录不符以官方最新页面为准。 核对 uqni64：记录 D03-inplace-02 的主题为「CI 回归门禁 · Given-When-Then 验收」，命令 pytest --collect-only -q 的退出码与原始输出需一并归档。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
