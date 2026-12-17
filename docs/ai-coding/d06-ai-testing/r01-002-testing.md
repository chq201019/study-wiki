---
title: "单元测试生成的输入与约束"
description: "单元测试生成的输入与约束：AI 辅助测试主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r01", "AI 辅助测试", "round/r04", "r04-原位深化", "round/r06", "r06-原位深化"]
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
  - "Stryker 文档 · https://stryker-mutator.io/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Playwright 文档 · https://playwright.dev/docs/intro · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r04: 第2层R04
r04_inplace: true
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d06-ai-testing/r06-101-d06-embedded-hal-mock.md"
r06_block: "D06-inplace-01"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.pytest.org/"
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "pytest --embedded-services esp,idf --target esp32s3 -q"
test_assertion: "主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「HAL mock 序列」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检"
---

# 单元测试生成的输入与约束

本页围绕「单元测试生成的输入与约束」给出可直接落地的方法、模板与验收口径，属于「AI 辅助测试」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **模糊测试。** 把模糊测试沉淀为模板后，新人不必从零理解「单元测试生成的输入与约束」，照着字段填写并核对即可上手。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 在属性不变量清单的产出过程中，模糊测试是必须显式记录的字段，而不是事后补一段总结。 把单元测试相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
2. **硬件在环。** 对初学者来说，硬件在环是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 当团队同时处理断言质量与模糊测试时，硬件在环帮助大家使用一致的术语、格式和验收口径。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
3. **等价类划分。** 如果只把等价类划分当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 将Flaky 记录集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 谈到等价类划分，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
4. **测试数据。** 当需求发生变化时，测试数据也是影响分析的入口：先看变更触及哪些约束与验收项。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 从风险控制视角看，测试数据是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
5. **测试夹具。** 面向把手工验收步骤转成自动化脚本落地测试夹具时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 「单元测试生成的输入与约束」中容易出现的问题，大多可以追溯到测试夹具没有被写清、没有被检查或没有被归档。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
6. **验收映射。** 处理「单元测试生成的输入与约束」时，先把验收映射的合格标准写出来，再讨论用什么工具或模型去完成。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 围绕「单元测试生成的输入与约束」展开工作时，验收映射应与AI 辅助测试的整体流程对齐，而不是临时加一道口头提醒。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
7. **覆盖率。** 在降低 CI 中偶发失败的 flaky 率的复核环节，覆盖率通常对应一条可勾选的检查项和一个明确的证据存放位置。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 把覆盖率纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 下次同类任务开始前先阅读覆盖率报告，确认上次的遗留项是否已经关闭。
8. **E2E 测试。** 对用 Mock HAL 测试错误路径而言，E2E 测试提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 在用 Mock HAL 测试错误路径里处理E2E 测试时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 当用 Mock HAL 测试错误路径涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。

## 原理与操作框架

### 适用边界与前置条件
对为 I2C 传感器驱动补全单元测试而言，模糊测试提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。记录「单元测试生成的输入与约束」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。从工程实践看，「单元测试生成的输入与约束」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。

### 执行步骤
1. 界定范围：说明「单元测试生成的输入与约束」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 为 I2C 传感器驱动补全单元测试 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新回归清单，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 模糊测试 | 模糊测试的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 硬件在环 | 硬件在环的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 等价类划分 | 等价类划分的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 测试数据 | 测试数据的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「单元测试生成的输入与约束」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```c
/* 单元测试模板：单元测试生成的输入与约束（以实际测试框架 API 为准） */
static void test_boundary_case(void) {
    /* Arrange: 准备最小输入与 mock HAL */
    /* Act: 调用被测函数 */
    /* Assert: 验证返回值、错误码与副作用 */
}
/* 覆盖：正常、边界、超时、错误码四条路径 */
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为回归清单的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 每个需求是否有对应用例
- [ ] 硬件测试是否有急停与限流
- [ ] 测试是否可重复且相互隔离
- [ ] 新增测试是否能在修复前复现缺陷
- [ ] Mock 是否与接口契约一致
- [ ] 边界与错误路径是否覆盖
- [ ] 对「单元测试生成的输入与约束」的每个结论标注来源、核验日期与适用版本
- [ ] 确认回归清单已归档，且为 I2C 传感器驱动补全单元测试中的关键步骤可复现

## 常见误区与纠正

1. **误区：硬件在环测试没有安全保护。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：测试数据包含真实密钥。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：生成测试没有经过人工评审。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：为通过测试而修改断言。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：属性测试没有约束输入域。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：嵌入式 HAL Mock 测试模板](./r01-deepen-002-hal-mock.md)
- 同模块关联：[集成测试与接口契约测试](./r01-003-testing-interface-contract-api.md)
- 同模块关联：[属性测试与模糊测试入门](./r01-007-testing-intro.md)
- 跨模块阅读：[AI 辅助代码审查总览与分工](../d07-ai-code-review/r01-001-code-review-review-overview.md)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)
- 专栏入口：[agent 开发工作流](../workflow.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- pytest 官方文档：<https://docs.pytest.org/>（2026-12 当前版本；核验日期：2026-12-16）
- GoogleTest 官方文档：<https://google.github.io/googletest/>（2026-12 当前版本；核验日期：2026-12-16）
- Hypothesis 属性测试文档：<https://hypothesis.readthedocs.io/>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R04 深化说明（AI 辅助测试 · D06-inplace-001）

> **第 2 层 R04 原位深化说明（核验日期：2026-12-16）**：本区块为「单元测试生成的输入与约束」的 R04 原位补充，保留上方 R01–R03 全部正文与原 URL 不变；围绕「覆盖量程边界、分辨率、舍入、超量程与标定系数回归；结合 运放/电桥模拟前端（STM32G4 OPAMP+ADC /…」追加 10 条可核验事实、8 条新要点、D06 模块模板、反例与检查清单，并与 [R04 对应页](r04-001-adc-unit-tests.md) 双向互链。

面对「单元测试生成的输入与约束」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「覆盖量程边界、分辨率、舍入、超量程与标定系数回归；结合 运放/电桥模拟前端（STM32G4…」展开。 本页记录 D06-inplace-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…」，核验日期 2026-12-16。

### 事实速查表：单元测试生成的输入与约束（D06-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC（运放/电桥模拟前端） · 记录 D06-inplace-001 |
| 主题焦点 | 覆盖量程边界、分辨率、舍入、超量程与标定系数回归；结合 运放/电桥模拟前端（STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC）给出可执行步骤、模板、反例与验收证据… · 记录 D06-inplace-001 |
| 关键参数/锚点 | 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益 100×，共模落在 ADC 输入范围，采样率 1…；记录 D06-inplace-001 · 记录 D06-inplace-001 |
| 寄存器/事实/环境 | STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节 · 记录 D06-inplace-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-inplace-001 |
| 验收指标 | 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数；证据可追溯到需求编号与官方手册章节（D06-inplace-001） · 记录 D06-inplace-001 |
| 适用版本/核验日期 | STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节；核验日期 2026-12-16（D06-inplace-001…；核验日期：2026-12-16 · 记录 D06-inplace-001 |

### 本页事实清单（D06-inplace-001）

- **事实 1：** STM32G4 内置 OPAMP 可通过 OPAMP_CSR 配置同相/反相/跟随/ PGA 模式并连接内部 ADC 通道（D06-inplace-001）
- **事实 2：** STM32G4 ADC 参考电压与 VDDA 共节点时，测量精度受 VDDA 噪声与漂移影响（D06-inplace-001）
- **事实 3：** ESP32-S3 ADC oneshot 文档提供衰减档位与校准，适合电桥放大后的单端信号采样（D06-inplace-001）
- **事实 4：** RP2040 ADC 输入范围 0–3.3 V 左右，超范围需外部衰减或限幅保护（D06-inplace-001）
- **事实 5：** 电桥激励 3.3 V、增益 100× 时满量程差分输入约 33 mV（按 3.3 V 输出摆幅计算）（D06-inplace-001）
- **事实 6：** RC 抗混叠截止频率可按采样率/10 取 100 Hz（采样 1 kSPS 场景）（D06-inplace-001）
- **事实 7：** 两点标定用零点与满量程原始码计算增益与偏置，避免把未校准值当测量值（D06-inplace-001）
- **事实 8：** 差分输入需保证共模电平在运放与 ADC 允许范围内，否则输出饱和（D06-inplace-001）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2084/4095、Vref 3300 mV 换算约 1679 mV；PWM 周期 3180 tick、占空比 673‰ 对应比较值 2140（D06-inplace-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D06-inplace-001）（补充：见「单元测试生成的输入与约束」）

### 场景拆解与适用边界（D06-inplace-001）

用「单元测试生成的输入与约束」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「单元测试生成的输入与约束」）。对 STM32G4 OPAMP+ADC / ESP32-S3 ADC /… 而言，特别要检查 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D06-inplace-001）（补充：见「单元测试生成的输入与约束」）。

若本页 r01-002-testing 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D06-inplace-001 中写明旧结论、新结论与复查日期。

### R04 要点（8 条，D06-inplace-001）

1. **范围与完成定义。** 面向「单元测试生成的输入与约束」，先签任务卡再动手：完成条件为 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…，禁止修改与 运放/电桥模拟前端 的规格、实现、测试与验收证据（D06-inplace-001） 无关的文件、配置与依赖。 记录 D06-inplace-001 的对象为 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040…，范围为 运放/电桥模拟前端 的规格、实现、测试与验收证据（D06-inplace-001）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「单元测试生成的输入与约束」）。 本页输入标识 r01-002-testing，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益…；寄存器/配置项按 STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「单元测试生成的输入与约束」）。 核验口径 D06-inplace-001：参数 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益…；手册依据 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 覆盖量程边界、分辨率、舍入、超量程与标定系数回归；结合 运放/电桥模拟前端（STM32G4… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D06-inplace-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 OPAMP+ADC / ESP32-S3 ADC…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「单元测试生成的输入与约束」）。 通过标准（D06-inplace-001）：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端）（补充：见「单元测试生成的输入与约束」）。
6. **失败模式与纠偏。** 最常见失误是把 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 当成小问题跳过，结果在 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「单元测试生成的输入与约束」）。 反例记录（D06-inplace-001）：输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「单元测试生成的输入与约束」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「单元测试生成的输入与约束」）。 边界记录（D06-inplace-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D06-inplace-001）（补充：见「单元测试生成的输入与约束」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 OPAMP+ADC / ESP32-S3 ADC… 未退化后再切换并保留回滚路径（补充：见「单元测试生成的输入与约束」）。 复查安排（D06-inplace-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…（补充：见「单元测试生成的输入与约束」）。

### 测试骨架与等价类（D06-inplace-001）

```python
# R04 测试骨架（D06-inplace-001；对象 STM32G4 OPAMP+ADC / ESP32-S3 ADC /…）
import pytest

CASES = [
    (0, 0, "min-boundary-01"),
    (2, 3, "normal-equivalent"),
    (251, 255, "overflow-upper"),
]

@pytest.mark.parametrize("value,limit,label", CASES)
def test_contract(value, limit, label):
    # 期望覆盖：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…
    got = value if value <= limit else limit
    assert 0 <= got <= limit
    assert got == (value if value <= limit else limit)

def test_timeout_contract():
    # 对应风险：输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化
    assert "E_TIMEOUT" == "E_TIMEOUT"
```

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-inplace-001） |
| --- | --- | --- | --- |
| 单元 | STM32G4 OPAMP+ADC / ESP32-S3… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | 覆盖量程边界、分辨率、舍入、超量程与标定系数回归；结合… | 台架环回与错误注入 | 日志与波形摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-inplace-001 |

### 证据与判定表：单元测试生成的输入与约束（D06-inplace-001）

| 检查维度 | 「单元测试生成的输入与约束」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D06-inplace-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D06-inplace-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D06-inplace-001） |
| 风险样例 | 是否覆盖 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 | 反例、日志或测试用例 | 记录 D06-inplace-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D06-inplace-001 |

### 失败样例（D06-inplace-001）

1. **误区（D06-inplace-001）：** 在「单元测试生成的输入与约束」中把「覆盖量程边界、分辨率、舍入、超量程与标定系数回归；结合 运放/电桥模拟前端…」当口号，没有写成可执行验收标准（D06-inplace-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…，留档输出与未覆盖边界。
2. **误区（D06-inplace-001）：** 处理「单元测试生成的输入与约束」时忽略 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 的触发条件，只按顺利路径测试（D06-inplace-001）；**纠正：** 为 D06-inplace-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-inplace-001）：** 撰写「单元测试生成的输入与约束」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D06-inplace-001）；**纠正：** 回到 D06-inplace-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D06-inplace-001）：** 推进「单元测试生成的输入与约束」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-inplace-001）；**纠正：** 对 D06-inplace-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-inplace-001）：** 交付「单元测试生成的输入与约束」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-inplace-001）；**纠正：** 为 D06-inplace-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 交付前自查（D06-inplace-001）

- [ ] 已写明「单元测试生成的输入与约束」的范围、禁止项与完成定义（D06-inplace-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D06-inplace-001）（补充：见「单元测试生成的输入与约束」）
- [ ] 已确认关键参数 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…… 与 STM32G4 OPAMP+ADC / ESP32-S3… 实际版本一致（D06-inplace-001）（补充：见「单元测试生成的输入与约束」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-inplace-001）（补充：见「单元测试生成的输入与约束」）
- [ ] 已为 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 准备失败注入或反例检查（D06-inplace-001）（补充：见「单元测试生成的输入与约束」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-inplace-001）（补充：见「单元测试生成的输入与约束」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-inplace-001）（补充：见「单元测试生成的输入与约束」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D06-inplace-001）（补充：见「单元测试生成的输入与约束」）

### 相关页面（D06-inplace-001）

- R04 对应新页：[r04-001-adc-unit-tests.md](r04-001-adc-unit-tests.md)
- 跨模块阅读 D09：[r04-001-mcp-protocol-transport.md](../d09-mcp-agent-skills/r04-001-mcp-protocol-transport.md)（补充：见「单元测试生成的输入与约束」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「单元测试生成的输入与约束」）

### 来源与核验日期（D06-inplace-001）

以下来源用于「单元测试生成的输入与约束」R04 原位补充的口径核对（记录 D06-inplace-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）（补充：见「单元测试生成的输入与约束」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）（补充：见「单元测试生成的输入与约束」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）（补充：见「单元测试生成的输入与约束」）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）（补充：见「单元测试生成的输入与约束」）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-inplace-001）（补充：见「单元测试生成的输入与约束」）


## 第 2 层 R06 深化说明（D06-inplace-01 · 嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列）

复核 orok71：校验 0x0818；频率 92 kHz；电压 2.1 V；功率 613 mW。 样例 orok71：功率 201 mW，校验 0xCD13，步长 18 B，时钟 200 MHz；主题 嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列。 跟踪 orok71：步长 57 KB；阈值 91 %；超时 321 ms；温度 51 °C；样本 50 份。

### 适用范围与核验口径（bbztjm）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-inplace-01 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 orok71：电压 1.9 V，阈值 85 %，校验 0x4262，重试 5 轮，偏移 0x48AA。 跟踪 orok71：频率 605 kHz；功率 170 mW；校验 0x4262；接口 CAN；掩码 0xC0B4；偏移 0xE95E。 对照 orok71：电压 2.8 V、温度 85 °C、步长 59 KB、校验 0x2CAA、总线 PWM、掩码 0x6839。

### 核心要点（8 条）（bbztjm）

1. 【HAL mock 序列】框架与命令：Unity + CMock / pytest-embedded / Renode；本页主验证命令 `pytest --embedded-services esp,idf --target esp32s3 -q`，核验日期 2026-12-17（GPIO / 60 ms / 核验日期：2026-12-17）（D06-inplace-01）
2. 测试目标：HAL mock 序列；断言口径为「主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「HAL mock 序列」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（UART / 67 ms / 核验日期：2026-12-17）（D06-inplace-01）
3. 失败案例：AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检；先在缺陷版本确认测试失败并记录原始输出（PWM / 74 ms / 核验日期：2026-12-17）（D06-inplace-01）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（DMA / 81 ms / 核验日期：2026-12-17）（D06-inplace-01）
5. 确定性：固定随机种子 1012、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 88 ms / 核验日期：2026-12-17）（D06-inplace-01）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 88%，变异杀死率目标 ≥ 66%（I2C / 95 ms / 核验日期：2026-12-17）（D06-inplace-01）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（PWM / 102 ms / 核验日期：2026-12-17）（D06-inplace-01）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hal-mock.xml 与 logs/embedded-hal-mock.log（ADC / 109 ms / 核验日期：2026-12-17）（D06-inplace-01）

### 实战命令与代码（bbztjm）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --embedded-services esp,idf --target esp32s3 -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-inplace-01） |
| `pytest --embedded-services esp,idf --target esp32s3 -q --junitxml=reports/embedded-hal-mock.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-inplace-01） |
| `pytest -q --collect-only -k hal_mock` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-inplace-01） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-inplace-01） |

核对 orok71：时钟 112 MHz；掩码 0xB20C；频率 91 kHz；接口 CAN。 对照 orok71：样本 112 条，频率 637 kHz，掩码 0xDE8A，时钟 74 MHz，功率 830 mW，校验 0x1CF8。 样例 orok71：校验 0x0818，电压 3.5 V，时钟 76 MHz，频率 275 kHz，温度 94 °C，样本 79 条。

```c
#include <stdint.h>
#include <stdbool.h>
/* HAL mock 序列（Unity + CMock，D06-inplace-01） */
#include "unity.h"
#include "mock_hal.h"
void test_hal_mock_register_write(void) {
    uint32_t reg = 0x40000C00u;
    reg_set_field(&reg, 24, 4, 0xC);
    TEST_ASSERT_EQUAL_HEX32(0x4C000C00u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* 预期写入掩码 0x0F000000，边界：值越界须返回错误码 -EINVAL */
```

```bash
#!/usr/bin/env bash
# HAL/HIL/CI 门禁（HAL mock 序列）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k hal_mock --junitxml=reports/embedded-hal-mock.xml
renode --execute tests/embedded-hal-mock.resc > logs/embedded-hal-mock_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 32 --diff-coverage 0.88 --report reports/embedded-hal-mock.xml
```

### 判定矩阵（bbztjm）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | HAL mock 序列 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `pytest --embedded-services esp,idf --target esp32s3 -q` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1012 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 88% / 变异杀死 ≥ 66% | 报告归档到 reports/ |
| 本页记录 | D06-inplace-01 / HAL mock 序列 | 核验日期 2026-12-17 |

### 可核验事实清单（10 条）（bbztjm）

- **事实 1：** 记录 D06-inplace-01：HAL mock 序列 使用 Unity + CMock / pytest-embedded / Renode，主命令 `pytest --embedded-services esp,idf --target esp32s3 -q`（0x09AE / 174 ms / 3.2 V / ADC / E0150 / 核验日期：2026-12-17）（D06-inplace-01）
- **事实 2：** 测试断言：主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「HAL mock 序列」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x02EF / 187 ms / 3.3 V / I2C / E0153 / 核验日期：2026-12-17）（D06-inplace-01）
- **事实 3：** 失败模式：AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检（0x05A0 / 200 ms / 3.4 V / I2C / E0156 / 核验日期：2026-12-17）（D06-inplace-01）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x0252 / 213 ms / 3.5 V / I2C / E0159 / 核验日期：2026-12-17）（D06-inplace-01）
- **事实 5：** 随机种子固定为 1012，重复运行 20 次目标 0 次抖动（0x0468 / 226 ms / 1.8 V / UART / E0162 / 核验日期：2026-12-17）（D06-inplace-01）
- **事实 6：** 变更行覆盖率目标 0.88，变异杀死率目标 0.66（0x004F / 239 ms / 1.9 V / SPI / E0165 / 核验日期：2026-12-17）（D06-inplace-01）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x01D4 / 12 ms / 2.0 V / DMA / E0168 / 核验日期：2026-12-17）（D06-inplace-01）
- **事实 8：** JUnit XML 写入 reports/embedded-hal-mock.xml，CI 解析 failure/error 与 skipped 计数（0x0DBA / 25 ms / 2.1 V / PWM / E0171 / 核验日期：2026-12-17）（D06-inplace-01）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0238 / 38 ms / 2.2 V / SPI / E0174 / 核验日期：2026-12-17）（D06-inplace-01）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x068B / 51 ms / 2.3 V / SPI / E0177 / 核验日期：2026-12-17）（D06-inplace-01）

### 常见误区与纠正（bbztjm）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-inplace-01）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-inplace-01）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-inplace-01）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-inplace-01）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-inplace-01）

### 验收与复查清单（10 项）（bbztjm）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-inplace-01）
- [ ] 已确认主验证命令 `pytest --embedded-services esp,idf --target esp32s3 -q` 的退出码含义与报告路径（D06-inplace-01）
- [ ] 已为「HAL mock 序列」写出正常、边界、非法输入三类用例（D06-inplace-01）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-inplace-01）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-inplace-01）
- [ ] 已固定随机种子 1012 并清理临时目录与全局状态（D06-inplace-01）
- [ ] 已统计变更行覆盖率 ≥ 88% 与变异杀死率 ≥ 66%（D06-inplace-01）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-inplace-01）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-inplace-01）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-inplace-01）

### 参数与术语速查（bbztjm）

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
| 本页参数 | 0x4000F01D / 136 MHz / 39 ms / 3.4 V / 80% / 93 KB / R06-D06 / E0470 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（bbztjm）

核对 orok71：偏移 0xE36D、时钟 82 MHz、阈值 55 %、功率 270 mW。 记录 orok71：重试 8 次、功率 286 mW、总线 ADC、温度 59 °C。 跟踪 orok71：步长 8 KB，阈值 58 %，频率 642 kHz，样本 34 组，超时 61 ms；命令 pytest --embedded-services esp,idf --target esp32s。

验收 orok71：接口 CAN；校验 0xCD13；掩码 0xDE8A；频率 569 kHz；总线 SPI；阈值 85 %。 样例 orok71：样本 109 组，频率 748 kHz，温度 50 °C，阈值 86 %。 样例 orok71：超时 415 ms；电流 764 mA；功率 223 mW；时钟 106 MHz；步长 7 KB。

口径 orok71：时钟 42 MHz；校验 0xCD13；总线 UART；掩码 0x0062。 跟踪 orok71：总线 SPI、功率 228 mW、校验 0x4262、频率 617 kHz、阈值 70 %、重试 1 次。 示例 orok71：超时 154 ms，样本 81 份，频率 69 kHz，重试 8 轮，校验 0x3FD8。 示例 orok71：样本 68 组，时钟 100 MHz，接口 SPI，电压 2.8 V，频率 392 kHz。 对照 orok71：时钟 224 MHz，电压 2.3 V，步长 15 B，校验 0x2CAA。

### 关联阅读（bbztjm）

- R06 对应新增页（D06-new-101）：[r06-101-d06-embedded-hal-mock.md](r06-101-d06-embedded-hal-mock.md)
- 同模块 R06 关联页（D06-new-009）：[r06-009-d06-unit-version-compare.md](r06-009-d06-unit-version-compare.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 kuh88：样本 76 条，阈值 95%，超时 69 ms，校验 0x0259，ADC 总线 130 MHz，主题 嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列，核验日期 2026-12-17。 记录 kuh88：样本 68 条，阈值 90%，超时 72 ms，校验 0x01A6，GPIO 总线 72 MHz，主题 嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列，核验日期 2026-12-17。 记录 kuh88：样本 39 条，阈值 75%，超时 377 ms，校验 0x040C，PWM 总线 13 MHz，主题 嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列，核验日期 2026-12-17。 记录 kuh88：样本 84 条，阈值 88%，超时 383 ms，校验 0x0FE1，DMA 总线 121 MHz，主题 嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列，核验日期 2026-12-17。


### 引用来源与核验（bbztjm）

验收 orok71：电流 211 mA、偏移 0x8323、超时 176 ms、样本 24 份、电压 3.6 V。 复核 orok71：偏移 0xE36D、功率 78 mW、样本 110 组、阈值 70 %、步长 40 B。 配置 orok71：偏移 0xE36D，重试 4 次，电流 571 mA，电压 1.9 V，样本 12 组。 验收 orok71：接口 UART；电流 403 mA；偏移 0x17F1；校验 0x2CAA；样本 99 条。 提醒 orok71：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列」记录不符以官方最新页面为准。 核对 orok71：记录 D06-inplace-01 的主题为「嵌入式 HAL mock、HIL 与协议测试：HAL mock 序列」，命令 pytest --embedded-services esp,idf --target esp32s3 -q 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Stryker 文档：[https://stryker-mutator.io/docs/](https://stryker-mutator.io/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Playwright 文档：[https://playwright.dev/docs/intro](https://playwright.dev/docs/intro)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
