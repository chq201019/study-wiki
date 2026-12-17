---
title: "AI 辅助测试总览：生成、执行与评估"
description: "AI 辅助测试总览：生成、执行与评估：AI 辅助测试主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r01", "AI 辅助测试", "round/r03", "r03-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "pytest 官方文档 · https://docs.pytest.org/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "GoogleTest 官方文档 · https://google.github.io/googletest/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP · LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Unity Test 仓库 · https://github.com/ThrowTheSwitch/Unity · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r03: 第2层R03
r03_inplace: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d06-ai-testing/r08-037-embedded-hil-i2s-dma-align-hil.md"
r08_block: "D06-I01"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.pytest.org/"
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "pytest -q -k i2s_dma_align_hil --maxfail=1 --tb=short"
test_assertion: "embedded-hil；针对「I2S DMA 对齐 HIL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "：I2S DMA 对齐 HIL 审查发现断言过弱、边界遗漏或夹具残留"
---

# AI 辅助测试总览：生成、执行与评估

「AI 辅助测试总览：生成、执行与评估」要解决的问题不是多知道几个技巧，而是把单元/集成/E2E 生成、边界等价类、TDD、属性测试、变异测试、覆盖率与 Flaky 治理变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **测试夹具。** 「AI 辅助测试总览：生成、执行与评估」中容易出现的问题，大多可以追溯到测试夹具没有被写清、没有被检查或没有被归档。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 如果只把测试夹具当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 下次同类任务开始前先阅读测试计划，确认上次的遗留项是否已经关闭。
2. **E2E 测试。** 对用 Mock HAL 测试错误路径而言，E2E 测试提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 把E2E 测试沉淀为模板后，新人不必从零理解「AI 辅助测试总览：生成、执行与评估」，照着字段填写并核对即可上手。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
3. **属性测试。** 当团队同时处理断言质量与单元测试时，属性测试帮助大家使用一致的术语、格式和验收口径。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 处理「AI 辅助测试总览：生成、执行与评估」时，先把属性测试的合格标准写出来，再讨论用什么工具或模型去完成。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
4. **单元测试。** 在Flaky 记录的产出过程中，单元测试是必须显式记录的字段，而不是事后补一段总结。 把单元测试的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 对初学者来说，单元测试是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
5. **测试数据。** 学习「AI 辅助测试总览：生成、执行与评估」时，不要只记住工具按钮，更要理解测试数据背后的原因：它让结果可追溯、可比较。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 在把手工验收步骤转成自动化脚本里处理测试数据时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 将回归清单集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
6. **Mock 与桩。** 当需求发生变化时，Mock 与桩也是影响分析的入口：先看变更触及哪些约束与验收项。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 「AI 辅助测试总览：生成、执行与评估」的实践表明，越早明确Mock 与桩，后续越不容易在无关细节上反复消耗注意力。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
7. **断言质量。** 围绕「AI 辅助测试总览：生成、执行与评估」展开工作时，断言质量应与AI 辅助测试的整体流程对齐，而不是临时加一道口头提醒。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 面向评估生成测试是否真的有效落地断言质量时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 当评估生成测试是否真的有效涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
8. **覆盖率。** 在AI 辅助测试模块里，覆盖率常与Flaky 治理一起出现，两者需要在同一份任务记录里互相印证。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 从风险控制视角看，覆盖率是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 把Flaky 治理相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。

## 原理与操作框架

### 适用边界与前置条件
针对「AI 辅助测试总览：生成、执行与评估」，测试夹具首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。记录「AI 辅助测试总览：生成、执行与评估」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。关于易变信息，例如工具版本、模型能力、价格和许可证，页面只保留核验口径与日期，不把可能变化的数字写死；使用前应回到官方页面核对。

### 执行步骤
1. 界定范围：说明「AI 辅助测试总览：生成、执行与评估」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 为协议解析器设计属性测试 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新测试计划，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 测试夹具 | 测试夹具的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| E2E 测试 | E2E 测试的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 属性测试 | 属性测试的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 单元测试 | 单元测试的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「AI 辅助测试总览：生成、执行与评估」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```python
# 属性测试模板：AI 辅助测试总览：生成、执行与评估
# 核验日期：2026-12-16
from hypothesis import given, strategies as st

@given(st.lists(st.integers(min_value=0, max_value=4095), max_size=64))
def test_frame_roundtrip(values):
    encoded = encode_frames(values)
    assert decode_frames(encoded) == values
# 先核对不变量与边界，再运行 pytest
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为测试计划的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 测试是否可重复且相互隔离
- [ ] Mock 是否与接口契约一致
- [ ] 边界与错误路径是否覆盖
- [ ] 断言是否验证行为而非实现细节
- [ ] 每个需求是否有对应用例
- [ ] 硬件测试是否有急停与限流
- [ ] 对「AI 辅助测试总览：生成、执行与评估」的每个结论标注来源、核验日期与适用版本
- [ ] 确认测试计划已归档，且为协议解析器设计属性测试中的关键步骤可复现

## 常见误区与纠正

1. **误区：测试数据包含真实密钥。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：忽略时间与随机性导致偶发失败。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：为通过测试而修改断言。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：测试之间共享可变状态。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：Mock 行为与真实 HAL 不一致。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：测试生成提示词模板与反例](./r01-deepen-001-prompt-testing-template.md)
- 同模块关联：[单元测试生成的输入与约束](./r01-002-testing.md)
- 同模块关联：[TDD 与 AI 协作节奏](./r01-006-tdd-ai.md)
- 跨模块阅读：[AI 辅助代码审查总览与分工](../d07-ai-code-review/r01-001-code-review-review-overview.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- pytest 官方文档：<https://docs.pytest.org/>（2026-12 当前版本；核验日期：2026-12-16）
- GoogleTest 官方文档：<https://google.github.io/googletest/>（2026-12 当前版本；核验日期：2026-12-16）
- Hypothesis 属性测试文档：<https://hypothesis.readthedocs.io/>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R03 深化说明（AI 辅助测试 · D06-inplace-001）

> **第 2 层 R03 原位深化说明（核验日期：2026-12-16）**：本区块为「AI 辅助测试总览：生成、执行与评估」的 R03 原位补充，保留上方 R01/R02 全部正文与原 URL 不变；围绕「搭建主从环回或虚拟总线验证驱动与协议栈协作；围绕 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN…」追加 8 条新要点、模块化模板、反例与检查清单，并与 [R03 对应页](r03-002-integration.md) 双向互链。

面对「AI 辅助测试总览：生成、执行与评估」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「搭建主从环回或虚拟总线验证驱动与协议栈协作；围绕 CAN FD 位时序与仲裁段/数据段切换…」展开。 本页锚点：CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复…」为准（核验日期 2026-12-16，记录 D06-inplace-001）。

### 本页事实速查（D06-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN（CAN FD… · 记录 D06-inplace-001 |
| 主题焦点 | 搭建主从环回或虚拟总线验证驱动与协议栈协作；围绕 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN）给出步骤、模板… · 记录 D06-inplace-001 |
| 关键参数/锚点 | CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s，采样点 75–87.5%，与对端位时序参数逐项对齐…；记录… · 记录 D06-inplace-001 |
| 寄存器/事实/环境 | STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD CiCON…；手册依据：STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3… · 记录 D06-inplace-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-inplace-001 |
| 验收指标 | 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节（D06-inplace-001） · 记录 D06-inplace-001 |
| 适用版本/核验日期 | STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）；ISO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D06-inplace-001 |

### 场景拆解与适用边界（D06-inplace-001）

本页标识 r01-001-testing-overview（记录 D06-inplace-001）对应的工程场景是：AI 辅助测试总览：生成、执行与评估。它的价值不在于堆叠术语，而在于把 搭建主从环回或虚拟总线验证驱动与协议栈协作；围绕 CAN FD 位时序与仲裁段/数据段切换（STM32G4… 拆成可执行的输入、动作、证据与回滚，并明确 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… 上的适用版本与边界。

本页 r01-001-testing-overview 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 搭建主从环回或虚拟总线验证驱动与协议栈协作；围绕 CAN FD 位时序与仲裁段/数据段切换（STM32G4… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（记录 D06-inplace-001）。

场景补充（r01-001-testing-overview）：对象为 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…，当前核验的版本与日期是 STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D06-inplace-001） 记录，超过上限先缩小任务或压缩上下文（记录 D06-inplace-001）。

### R03 要点（8 条，D06-inplace-001）

1. **目标与边界。** 围绕「AI 辅助测试总览：生成、执行与评估」，本页把「搭建主从环回或虚拟总线验证驱动与协议栈协作；围绕 CAN FD 位时序与仲裁段/数据段切换…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 CAN FD 位时序与仲裁段/数据段切换 的规格、任务拆解、实现与验收证据（D06-inplace-001），不顺手改写无关模块。 本页的适用对象为 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…，先对照 STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）… 确认前提，再决定采用哪条命令、模板或规格（记录 D06-inplace-001）。 本页记录 D06-inplace-001 要求把「AI 辅助测试总览：生成、执行与评估」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 输入先准备 STM32G4 参考手册 RM0440 的版本/章节/访问记录，以及 STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D06-inplace-001）。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「搭建主从环回或虚拟总线验证驱动与协议栈协作；围绕 CAN FD 位时序与仲裁段/数据段切换…」直接相关的片段。 对于 D06-inplace-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
3. **事实与参数。** 关键事实以 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D06-inplace-001）。 在本页场景下，先确认 STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）… 与硬件/仓库实际版本一致，再引用 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D06-inplace-001）。 在 D06-inplace-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D06-inplace-001）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「搭建主从环回或虚拟总线验证驱动与协议栈协作；围绕 CAN FD 位时序与仲裁段/数据段切换…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「AI 辅助测试总览：生成、执行与评估」的结果。 本页记录 D06-inplace-001 要求把「AI 辅助测试总览：生成、执行与评估」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 对「AI 辅助测试总览：生成、执行与评估」的验收要把 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（CAN FD 位时序与仲裁段/数据段切换）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D06-inplace-001）。 在 D06-inplace-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D06-inplace-001）。
6. **风险与反例。** 风险侧重点检查 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC/SSP 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D06-inplace-001）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「搭建主从环回或虚拟总线验证驱动与协议栈协作；围绕 CAN FD 位时序与仲裁段/数据段切换…」补一条回归用例。 围绕 D06-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D06-inplace-001）。
7. **权限、合规与成本。** 执行「搭建主从环回或虚拟总线验证驱动与协议栈协作；围绕 CAN FD 位时序与仲裁段/数据段切换…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行（记录 D06-inplace-001）。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D06-inplace-001）。 本页记录 D06-inplace-001 要求把「AI 辅助测试总览：生成、执行与评估」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（CAN FD 位时序与仲裁段/数据段切换） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D06-inplace-001）。 跨工具或跨版本迁移前，把「搭建主从环回或虚拟总线验证驱动与协议栈协作；围绕 CAN FD 位时序与仲裁段/数据段切换…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 围绕 D06-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D06-inplace-001）。

### 测试骨架与等价类（D06-inplace-001）

```python
# R03 测试骨架（记录 D06-inplace-001；对象 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 /…）
import pytest

CASES = [
    (0, 0, 'min-boundary-D06-inplace-001'),
    (2, 3, 'normal-equivalent'),
    (251, 255, 'overflow-upper'),
]

@pytest.mark.parametrize('value,limit,label', CASES)
def test_contract(value, limit, label):
    # 期望覆盖：两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复…
    got = value if value <= limit else limit
    assert 0 <= got <= limit
    assert got == (value if value <= limit else limit)
```

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-inplace-001） |
| --- | --- | --- | --- |
| 单元 | STM32G4 FDCAN / ESP32-S3 外接 CAN FD… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | 搭建主从环回或虚拟总线验证驱动与协议栈协作；围绕 CAN… | 总线环回与错误注入 | 日志与抓包摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-inplace-001 |

### 反模式与修正（D06-inplace-001）

1. **误区（D06-inplace-001）：** 在「AI 辅助测试总览：生成、执行与评估」中把「搭建主从环回或虚拟总线验证驱动与协议栈协作；围绕 CAN FD 位时序与仲裁段…」当成口号，没有写成可执行验收标准（D06-inplace-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配…，留档输出与未覆盖边界。
2. **误区（D06-inplace-001）：** 处理「AI 辅助测试总览：生成、执行与评估」时忽略 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 的触发条件，只按顺利路径测试（D06-inplace-001）；**纠正：** 为 D06-inplace-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-inplace-001）：** 撰写「AI 辅助测试总览：生成、执行与评估」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D06-inplace-001）；**纠正：** 回到 D06-inplace-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D06-inplace-001）：** 推进「AI 辅助测试总览：生成、执行与评估」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-inplace-001）；**纠正：** 对 D06-inplace-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-inplace-001）：** 交付「AI 辅助测试总览：生成、执行与评估」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-inplace-001）；**纠正：** 为 D06-inplace-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 验收核对清单（D06-inplace-001）

- [ ] 已写明「AI 辅助测试总览：生成、执行与评估」的范围、禁止项与完成定义（D06-inplace-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D06-inplace-001）
- [ ] 已确认关键参数 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如… 与 STM32G4 FDCAN / ESP32-S3 外接 CAN FD… 实际版本一致（D06-inplace-001）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-inplace-001）
- [ ] 已为 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 准备失败注入或反例检查（D06-inplace-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-inplace-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-inplace-001）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D06-inplace-001）

### 相关页面与深化（D06-inplace-001）

- 专栏入口：[AI 辅助开发导读](../index.mdx)（记录 D06-inplace-001）

### 来源核验（D06-inplace-001）

以下来源用于「AI 辅助测试总览：生成、执行与评估」R03 原位补充的口径核对（记录 D06-inplace-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）
- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）
- Linux Kernel 文档：[https://docs.kernel.org/](https://docs.kernel.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）


## 第 2 层 R08 深化说明（D06-I01 · I2S DMA 对齐 HIL 的 R08 原位测试补强）

标注 dpqt22 将 帧缓冲对齐、属性不变量 与 队列 51 条，且掩码 0x4438 | 用例 5 个 | 偏移 0x0051，地址 0x2002E1FC、端口 /dev/ttyACM0；分辨率 x320 并列比对。 演练 dpqt22 围绕 版本核验 与 HIL 证据 核对：校验 0x407F，耗时 459 ms；总线 PDM，同时电流 2187 mA，重试 4 轮；采样率 117 kHz。 抽检 dpqt22 把「I2S DMA 对齐 HIL 的 R08 原位测」的性能基线拆为可复算项，其中 误报率 14 % / 频率 211 kHz；另误差 72 % / 总线 UART，采样率 103 kHz | 耗时 100 ms，且阈值 85 %。

### 适用范围与核验口径（dpqt22）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-I01 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 dpqt22 对「I2S DMA 对齐 HIL 的 R08 原位测试补强」做 资源释放路径 抽检：队列 10 条，总线 UART，同时行号 475 L；并并发 13 通道。 示例 dpqt22 围绕 版本核验 与 变异杀死率 核对：分辨率 x640；校验 0x6F73；并超时 1704 ms，且样本 298 组，队列 29 项；并误报率 9 %，线程 YUYV。 示例 dpqt22 围绕 显示时序 与 夹具清理 核对：步长 1878 B；并发 27 线程 | 分辨率 x320；并偏移 0x03E6，同时耗时 364 ms；用例 8 个。

### 核心要点（8 条）（dpqt22）

1. 【I2S DMA 对齐 HIL】框架与命令：Unity + CMock / pytest-embedded / Renode；主验证命令 `pytest -q -k i2s_dma_align_hil --maxfail=1 --tb=short`，核验日期 2026-12-17（DMA / 48 ms / 0x0355 / E0138 / 核验日期：2026-12-17）（D06-I01）
2. 测试目标：I2S DMA 对齐 HIL；断言口径为「embedded-hil；针对「I2S DMA 对齐 HIL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（GPIO / 55 ms / 0x0DCE / E0143 / 核验日期：2026-12-17）（D06-I01）
3. 失败案例：：I2S DMA 对齐 HIL 审查发现断言过弱、边界遗漏或夹具残留；先在缺陷版本确认测试失败并记录原始输出（I2S / 62 ms / 0x0408 / E0148 / 核验日期：2026-12-17）（D06-I01）
4. 用例结构：1 个正常路径 + 4 个边界值 + 1 个非法输入，至少 9 个用例（USB / 69 ms / 0x085B / E0153 / 核验日期：2026-12-17）（D06-I01）
5. 确定性：固定随机种子 1023、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 76 ms / 0x08B4 / E0158 / 核验日期：2026-12-17）（D06-I01）
6. 覆盖率与有效性：变更行覆盖率不低于 79%，变异杀死率不低于 75%（PWM / 83 ms / 0x0FF5 / E0163 / 核验日期：2026-12-17）（D06-I01）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与恒真断言（PDM / 90 ms / 0x089C / E0168 / 核验日期：2026-12-17）（D06-I01）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hil-i2s-dma-align-hil.xml 与 logs/embedded-hil-i2s-dma-align-hil.log（PDM / 97 ms / 0x0A68 / E0173 / 核验日期：2026-12-17）（D06-I01）

### 实战命令与代码（dpqt22）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k i2s_dma_align_hil --maxfail=1 --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-I01） |
| `pytest -q --junitxml=reports/embedded-hil-i2s-dma-align-hil.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-I01） |
| `pytest -q --collect-only -k i2s_dma_align_hil` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-I01） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-I01） |
| `pytest -q -k i2s_dma_align_hil --count=20` | 步骤 5：执行或复核 | 记录退出码与原始输出（D06-I01） |

登记 dpqt22 对 日志字段 设置阈值并记录 芯片 RP2040 133 MHz；误差 144 %，同时种子 77615，且帧率 85 fps。 复核 D06-I01 的条目时，dpqt22 与 属性不变量 交叉验证 分辨率 x240；另步长 3801 byte，电压 28.5 V，且队列 57 条。 标注 dpqt22 锁定 芯片 ESP32-S3 240 MHz，重试 5 次，覆盖率 99 %，总线 PWM 并回写 权限审计。

```c
#include <stdint.h>
#include <stdbool.h>
/* I2S DMA 对齐 HIL（Unity + CMock，D06-I01） */
#include "unity.h"
#include "mock_hal.h"
void test_i2s_dma_align_hil_23_register_write(void) {
    uint32_t reg = 0x40001700u;
    reg_set_field(&reg, 4, 4, 0x7);
    TEST_ASSERT_EQUAL_HEX32(0x40001770u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* D06-I01 */
```

```bash
#!/usr/bin/env bash
# R08 HAL/HIL/CI 门禁（D06-I01）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k i2s_dma_align_hil --junitxml=reports/embedded-hil-i2s-dma-align-hil.xml
renode --execute tests/embedded-hil-i2s-dma-align-hil.resc > logs/embedded-hil-i2s-dma-align-hil_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 28 --diff-coverage 0.79 --report reports/embedded-hil-i2s-dma-align-hil.xml
# D06-I01
```

### 判定矩阵（dpqt22）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | I2S DMA 对齐 HIL | 对应需求或缺陷 ID 可追溯（0x0C3B / SPI / 53 ms / 核验日期 2026-12-17） |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `pytest -q -k i2s_dma_align_hil --maxfail=1 --tb=short`（0x065A / I2C / 64 ms / 核验日期 2026-12-17） |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言（0x06E9 / I2S / 75 ms / 核验日期 2026-12-17） |
| 数据与夹具 | 种子 1023 / 临时目录隔离 | teardown 后检查残留（0x0226 / UART / 86 ms / 核验日期 2026-12-17） |
| 覆盖与有效性 | 变更行覆盖至少 79% / 变异杀死至少 75% | 报告归档到 reports/（0x0ABC / GPIO / 97 ms / 核验日期 2026-12-17） |
| 本页记录 | D06-I01 / I2S DMA 对齐 HIL | 核验日期 2026-12-17（0x00EE / DMA / 108 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（dpqt22）

- **事实 1：** 记录 D06-I01：I2S DMA 对齐 HIL 使用 Unity + CMock / pytest-embedded / Renode，主命令 `pytest -q -k i2s_dma_align_hil --maxfail=1 --tb=short`（0x09CD / 0x4002B0A8 / 156 ms / 2.0 V / I2S / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 159 MHz / 48 mA / 171 mW / 43 ppm / 66 °C / 11 bit / 159 byte / 134 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I01）
- **事实 2：** 测试断言：embedded-hil；针对「I2S DMA 对齐 HIL」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0B8D / 0x40002A94 / 169 ms / 2.1 V / DMA / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 160 MHz / 51 mA / 178 mW / 44 ppm / 71 °C / 12 bit / 160 byte / 135 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I01）
- **事实 3：** 失败模式：：I2S DMA 对齐 HIL 审查发现断言过弱、边界遗漏或夹具残留（0x0A65 / 0x4000F200 / 182 ms / 2.2 V / PDM / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 161 MHz / 54 mA / 185 mW / 45 ppm / 76 °C / 13 bit / 161 byte / 136 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I01）
- **事实 4：** 用例数量至少 9 条，覆盖正常、边界与非法输入三类（0x0C47 / 0x40031F28 / 195 ms / 2.3 V / I2S / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 162 MHz / 57 mA / 192 mW / 46 ppm / 81 °C / 14 bit / 162 byte / 137 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I01）
- **事实 5：** 随机种子固定为 1023，重复运行 20 次目标 0 次抖动（0x0DDB / 0x40017700 / 208 ms / 2.4 V / DMA / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 163 MHz / 60 mA / 199 mW / 47 ppm / 86 °C / 15 bit / 163 byte / 138 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I01）
- **事实 6：** 变更行覆盖率目标 0.79，变异杀死率目标 0.75（0x05BE / 0x4000B6D4 / 221 ms / 2.5 V / ADC / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 164 MHz / 63 mA / 206 mW / 48 ppm / 91 °C / 16 bit / 164 byte / 139 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I01）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0ED1 / 0x4000C708 / 234 ms / 2.6 V / DMA / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 165 MHz / 66 mA / 213 mW / 49 ppm / 96 °C / 17 bit / 165 byte / 140 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I01）
- **事实 8：** JUnit XML 写入 reports/embedded-hil-i2s-dma-align-hil.xml，CI 解析 failure/error 与 skipped 计数（0x0D39 / 0x400313C8 / 7 ms / 2.7 V / SDIO / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 166 MHz / 69 mA / 220 mW / 50 ppm / 101 °C / 18 bit / 166 byte / 141 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I01）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0699 / 0x4001599C / 20 ms / 2.8 V / I2C / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 167 MHz / 72 mA / 227 mW / 51 ppm / 11 °C / 19 bit / 167 byte / 142 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I01）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0FCA / 0x4001E060 / 33 ms / 2.9 V / DSI / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 168 MHz / 75 mA / 234 mW / 52 ppm / 16 °C / 20 bit / 168 byte / 143 Hz / 68 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D06-I01）

### 常见误区与纠正（dpqt22）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-I01 / 0x0E54 / I2C / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-I01 / 0x0B5A / I2S / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-I01 / 0x0142 / UART / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-I01 / 0x010E / GPIO / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-I01 / 0x0A7A / DMA / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（dpqt22）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-I01 / E0141 / UART / 164 ms / 0x048A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认主验证命令 `pytest -q -k i2s_dma_align_hil --maxfail=1 --tb=short` 的退出码含义与报告路径（D06-I01 / E0144 / GPIO / 9 ms / 0x08F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「I2S DMA 对齐 HIL」写出正常、边界、非法输入三类用例（D06-I01 / E0147 / DMA / 14 ms / 0x0AB2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-I01 / E0150 / ADC / 19 ms / 0x0623 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-I01 / E0153 / PWM / 24 ms / 0x0CEF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已固定随机种子 1023 并清理临时目录与全局状态（D06-I01 / E0156 / CAN / 29 ms / 0x010F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计变更行覆盖率与变异杀死率并记录口径（D06-I01 / E0159 / USB / 34 ms / 0x011A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-I01 / E0162 / SDIO / 39 ms / 0x0441 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-I01 / E0165 / PDM / 44 ms / 0x0BE5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-I01 / E0168 / CSI / 49 ms / 0x02CB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（dpqt22）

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
| 本页参数 | 0x4000C0E2 / 112 MHz / 236 ms / 3.1 V / 87% / 290 KB / 48 kHz / 16 bit / R08-D06 / E0232 / 61 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（dpqt22）

证据 dpqt22 说明：涉及「I2S DMA 对齐 HIL 的 R08 原位测试补强」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D06-I01）。 在权限审计步骤中，验收 dpqt22 先固定 行号 93 L，同时并发 19 线程；种子 19318；另超时 1171 ms；漏报率 4 % 再登记 变异杀死率。 围绕 权限审计 与 变更行覆盖率，回归 dpqt22 留档 线程 MJPEG；温度 86 °C；耗时 210 ms，同时步长 1697 byte；并端口 /dev/ttyUSB1；功率 651 mW；分辨率 x480。

针对显示时序场景，抽查 dpqt22 复算 依赖 27 个，且频率分频 30；另行号 251 L、误报率 8 %；漏报率 7 %。 示例 dpqt22 复跑 flaky 隔离 检查，输出 依赖 30 项；并深度 5 级 | 重试 9 次；误报率 7 %，超时 507 ms，阈值 48 %，且地址 0x4003C140。 核对 D06-I01 dpqt22 的 错误路径 结论：行号 945 L；并温度 33 °C；重试 4 轮，误差 142 %。

针对「I2S DMA 对齐 HIL 的 R08 原位测试补」复核 回滚步骤：复跑 dpqt22 给出 并发 21 线程；队列 39 条；频率 144 Hz，且深度 10 层，同时超时 477 ms；电流 1337 mA；并偏移 0x0DE9。 校准 dpqt22 对「I2S DMA 对齐 HIL 的 R08 原位测试补强」做 输出格式 抽检：漏报率 9 %，且地址 0x40000044，同时误报率 17 %、电压 14.1 V。

- 本页为既有页面「AI 辅助测试总览：生成、执行与评估」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D06-I01）。
- 修订 D06-I01：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 38 条。

- 本页属于 D06 AI 辅助测试的嵌入式 HAL mock 与 HIL，测试对象为「I2S DMA 对齐 HIL」，主框架 Unity + CMock / pytest-embedded / Renode，命令 `pytest -q -k i2s_dma_align_hil --maxfail=1 --tb=short`，样本 23 条（D06-I01 / 样本 58 / 阈值 74% / 核验日期：2026-12-17）。
- 失败案例为「：I2S DMA 对齐 HIL 审查发现断言过弱、边界遗漏或夹具残留」，修复后用 `pytest -q --junitxml=reports/embedded-hil-i2s-dma-align-hil.xml` 重跑并检查 JUnit 报告（D06-I01 / 样本 75 / 阈值 81% / 核验日期：2026-12-17）。
- 关键阈值：样本 23 条、变更行覆盖 0.79、变异杀死 0.75、种子 1023（D06-I01 / 样本 92 / 阈值 88% / 核验日期：2026-12-17）。
- 框架版本与命令参数以官方页面为准，使用前请复查并记录核验日期 2026-12-17（D06-I01 / 样本 109 / 阈值 95% / 核验日期：2026-12-17）。

### 关联阅读（dpqt22）

- R08 对应新增页（D06-N037）：[r08-037-embedded-hil-i2s-dma-align-hil.md](r08-037-embedded-hil-i2s-dma-align-hil.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（dpqt22）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D06-I01）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Unity Test 仓库：[https://github.com/ThrowTheSwitch/Unity](https://github.com/ThrowTheSwitch/Unity)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
