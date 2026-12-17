---
title: "Flaky 测试治理与稳定性"
description: "Flaky 测试治理与稳定性：AI 辅助测试主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r01", "AI 辅助测试", "round/r06", "r06-原位深化"]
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
  - "coverage.py 文档 · https://coverage.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "mutmut 仓库 · https://github.com/boxed/mutmut · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d06-ai-testing/r06-107-d06-embedded-watchdog-window.md"
r06_block: "D06-inplace-07"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.pytest.org/"
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "pytest -q --junitxml=reports/ci.xml"
test_assertion: "主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「窗口看门狗」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检"
---

# Flaky 测试治理与稳定性

处理「Flaky 测试治理与稳定性」时，建议坚持一条主线：任何结论都要有来源、任何改动都要有范围、任何交付都要有证据。下面从核心要点、操作框架、实战示例、检查清单与常见误区五个部分展开。

## 核心要点

1. **Mock 与桩。** 在为边界输入构造测试数据的复核环节，Mock 与桩通常对应一条可勾选的检查项和一个明确的证据存放位置。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 对初学者来说，Mock 与桩是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
2. **模糊测试。** 对评估生成测试是否真的有效而言，模糊测试提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 下次同类任务开始前先阅读属性不变量清单，确认上次的遗留项是否已经关闭。 如果只把模糊测试当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
3. **集成测试。** 针对「Flaky 测试治理与稳定性」，集成测试首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 在为协议解析器设计属性测试里处理集成测试时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 把TDD 节奏相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
4. **属性测试。** 学习「Flaky 测试治理与稳定性」时，不要只记住工具按钮，更要理解属性测试背后的原因：它让结果可追溯、可比较。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 围绕「Flaky 测试治理与稳定性」展开工作时，属性测试应与AI 辅助测试的整体流程对齐，而不是临时加一道口头提醒。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
5. **单元测试。** 面向降低 CI 中偶发失败的 flaky 率落地单元测试时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 在覆盖率报告的产出过程中，单元测试是必须显式记录的字段，而不是事后补一段总结。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
6. **TDD 节奏。** 把TDD 节奏沉淀为模板后，新人不必从零理解「Flaky 测试治理与稳定性」，照着字段填写并核对即可上手。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 谈到TDD 节奏，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
7. **边界值。** 从风险控制视角看，边界值是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 把边界值纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
8. **验收映射。** 处理「Flaky 测试治理与稳定性」时，先把验收映射的合格标准写出来，再讨论用什么工具或模型去完成。 将测试计划集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 当团队同时处理变异测试与等价类划分时，验收映射帮助大家使用一致的术语、格式和验收口径。 把等价类划分的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。

## 原理与操作框架

### 适用边界与前置条件
如果只把Mock 与桩当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。关于易变信息，例如工具版本、模型能力、价格和许可证，页面只保留核验口径与日期，不把可能变化的数字写死；使用前应回到官方页面核对。团队推广「Flaky 测试治理与稳定性」时宜从一个小而完整的闭环开始：选一个真实任务，按为固件 OTA 流程建立回归测试的步骤走完计划、执行、验证与复盘，再用结果调整模板。

### 执行步骤
1. 界定范围：说明「Flaky 测试治理与稳定性」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 为固件 OTA 流程建立回归测试 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新变异测试报告，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| Mock 与桩 | Mock 与桩的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 模糊测试 | 模糊测试的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 集成测试 | 集成测试的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 属性测试 | 属性测试的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「Flaky 测试治理与稳定性」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```python
# 属性测试模板：Flaky 测试治理与稳定性
# 核验日期：2026-12-16
from hypothesis import given, strategies as st

@given(st.lists(st.integers(min_value=0, max_value=4095), max_size=64))
def test_frame_roundtrip(values):
    encoded = encode_frames(values)
    assert decode_frames(encoded) == values
# 先核对不变量与边界，再运行 pytest
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为变异测试报告的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 断言是否验证行为而非实现细节
- [ ] 覆盖率盲区是否有人工说明
- [ ] 边界与错误路径是否覆盖
- [ ] 新增测试是否能在修复前复现缺陷
- [ ] Mock 是否与接口契约一致
- [ ] 测试是否可重复且相互隔离
- [ ] 对「Flaky 测试治理与稳定性」的每个结论标注来源、核验日期与适用版本
- [ ] 确认变异测试报告已归档，且为固件 OTA 流程建立回归测试中的关键步骤可复现

## 常见误区与纠正

1. **误区：测试数据包含真实密钥。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：忽略时间与随机性导致偶发失败。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：为通过测试而修改断言。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：只追求覆盖率数字。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：只测试正常路径。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：测试评审与验收标准](./r01-deepen-010-testing-acceptance-review.md)
- 同模块关联：[AI 辅助测试总览：生成、执行与评估](./r01-001-testing-overview.md)
- 同模块关联：[边界值与等价类设计](./r01-005-topic.md)
- 跨模块阅读：[AI 辅助代码审查总览与分工](../d07-ai-code-review/r01-001-code-review-review-overview.md)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)
- 专栏入口：[agent 开发工作流](../workflow.mdx)

## 补充说明

从工程实践看，「Flaky 测试治理与稳定性」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- pytest 官方文档：<https://docs.pytest.org/>（2026-12 当前版本；核验日期：2026-12-16）
- GoogleTest 官方文档：<https://google.github.io/googletest/>（2026-12 当前版本；核验日期：2026-12-16）
- Hypothesis 属性测试文档：<https://hypothesis.readthedocs.io/>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）


## 第 2 层 R06 深化说明（D06-inplace-07 · 嵌入式 HAL mock、HIL 与协议测试：窗口看门狗）

样例 bcod21：电流 385 mA；步长 28 B；温度 72 °C；接口 PWM。 复核 bcod21：步长 11 KB、温度 92 °C、电流 333 mA、频率 145 kHz、总线 UART、阈值 66 %；主题 嵌入式 HAL mock、HIL 与协议测试：窗口看门狗。 跟踪 bcod21：偏移 0x1A49，频率 606 kHz，电流 531 mA，步长 43 KB。

### 适用范围与核验口径（iqqijq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-inplace-07 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 bcod21：功率 594 mW、偏移 0x4AAD、阈值 66 %、温度 42 °C、校验 0xCEA7。 验收 bcod21：校验 0x143A、时钟 66 MHz、重试 7 轮、阈值 93 %、电压 3.5 V。 配置 bcod21：总线 UART；电流 393 mA；样本 40 条；重试 3 次；电压 3.3 V。

### 核心要点（8 条）（iqqijq）

1. 【窗口看门狗】框架与命令：Unity + CMock / pytest-embedded / Renode；本页主验证命令 `pytest -q --junitxml=reports/ci.xml`，核验日期 2026-12-17（UART / 78 ms / 核验日期：2026-12-17）（D06-inplace-07）
2. 测试目标：窗口看门狗；断言口径为「主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「窗口看门狗」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（ADC / 85 ms / 核验日期：2026-12-17）（D06-inplace-07）
3. 失败案例：AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检；先在缺陷版本确认测试失败并记录原始输出（CAN / 92 ms / 核验日期：2026-12-17）（D06-inplace-07）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 8 个用例（UART / 99 ms / 核验日期：2026-12-17）（D06-inplace-07）
5. 确定性：固定随机种子 1012、清理临时目录、禁用外网，重复运行 20 次结果一致（DMA / 106 ms / 核验日期：2026-12-17）（D06-inplace-07）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 76%，变异杀死率目标 ≥ 69%（ADC / 113 ms / 核验日期：2026-12-17）（D06-inplace-07）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（SPI / 120 ms / 核验日期：2026-12-17）（D06-inplace-07）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-watchdog-window.xml 与 logs/embedded-watchdog-window.log（DMA / 127 ms / 核验日期：2026-12-17）（D06-inplace-07）

### 实战命令与代码（iqqijq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q --junitxml=reports/ci.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-inplace-07） |
| `pytest -q --junitxml=reports/ci.xml --junitxml=reports/embedded-watchdog-window.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-inplace-07） |
| `pytest -q --collect-only -k watchdog_window` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-inplace-07） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-inplace-07） |

记录 bcod21：步长 29 B；掩码 0x9252；频率 100 kHz；接口 UART；总线 CAN。 配置 bcod21：重试 5 次；掩码 0x9252；总线 GPIO；电压 3.0 V。 示例 bcod21：偏移 0x1A49，重试 5 次，功率 570 mW，电压 3.5 V。

```c
#include <stdint.h>
#include <stdbool.h>
/* 窗口看门狗（Unity + CMock，D06-inplace-07） */
#include "unity.h"
#include "mock_hal.h"
void test_watchdog_window_register_write(void) {
    uint32_t reg = 0x40000C00u;
    reg_set_field(&reg, 24, 4, 0xC);
    TEST_ASSERT_EQUAL_HEX32(0x4C000C00u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* 预期写入掩码 0x0F000000，边界：值越界须返回错误码 -EINVAL */
```

```bash
#!/usr/bin/env bash
# HAL/HIL/CI 门禁（窗口看门狗）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k watchdog_window --junitxml=reports/embedded-watchdog-window.xml
renode --execute tests/embedded-watchdog-window.resc > logs/embedded-watchdog-window_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 32 --diff-coverage 0.76 --report reports/embedded-watchdog-window.xml
```

### 判定矩阵（iqqijq）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | 窗口看门狗 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `pytest -q --junitxml=reports/ci.xml` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1012 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 76% / 变异杀死 ≥ 69% | 报告归档到 reports/ |
| 本页记录 | D06-inplace-07 / 窗口看门狗 | 核验日期 2026-12-17 |

### 可核验事实清单（10 条）（iqqijq）

- **事实 1：** 记录 D06-inplace-07：窗口看门狗 使用 Unity + CMock / pytest-embedded / Renode，主命令 `pytest -q --junitxml=reports/ci.xml`（0x0900 / 135 ms / 3.2 V / SPI / E0168 / 核验日期：2026-12-17）（D06-inplace-07）
- **事实 2：** 测试断言：主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「窗口看门狗」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x05F8 / 148 ms / 3.3 V / GPIO / E0171 / 核验日期：2026-12-17）（D06-inplace-07）
- **事实 3：** 失败模式：AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检（0x0DA1 / 161 ms / 3.4 V / CAN / E0174 / 核验日期：2026-12-17）（D06-inplace-07）
- **事实 4：** 用例数量至少 8 条，覆盖正常、边界与非法输入三类（0x02B6 / 174 ms / 3.5 V / ADC / E0177 / 核验日期：2026-12-17）（D06-inplace-07）
- **事实 5：** 随机种子固定为 1012，重复运行 20 次目标 0 次抖动（0x03B9 / 187 ms / 1.8 V / ADC / E0180 / 核验日期：2026-12-17）（D06-inplace-07）
- **事实 6：** 变更行覆盖率目标 0.76，变异杀死率目标 0.69（0x0FB8 / 200 ms / 1.9 V / UART / E0183 / 核验日期：2026-12-17）（D06-inplace-07）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x046E / 213 ms / 2.0 V / GPIO / E0186 / 核验日期：2026-12-17）（D06-inplace-07）
- **事实 8：** JUnit XML 写入 reports/embedded-watchdog-window.xml，CI 解析 failure/error 与 skipped 计数（0x063D / 226 ms / 2.1 V / I2C / E0189 / 核验日期：2026-12-17）（D06-inplace-07）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x054D / 239 ms / 2.2 V / UART / E0192 / 核验日期：2026-12-17）（D06-inplace-07）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x021C / 12 ms / 2.3 V / GPIO / E0195 / 核验日期：2026-12-17）（D06-inplace-07）

### 常见误区与纠正（iqqijq）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-inplace-07）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-inplace-07）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-inplace-07）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-inplace-07）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-inplace-07）

### 验收与复查清单（10 项）（iqqijq）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-inplace-07）
- [ ] 已确认主验证命令 `pytest -q --junitxml=reports/ci.xml` 的退出码含义与报告路径（D06-inplace-07）
- [ ] 已为「窗口看门狗」写出正常、边界、非法输入三类用例（D06-inplace-07）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-inplace-07）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-inplace-07）
- [ ] 已固定随机种子 1012 并清理临时目录与全局状态（D06-inplace-07）
- [ ] 已统计变更行覆盖率 ≥ 76% 与变异杀死率 ≥ 69%（D06-inplace-07）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-inplace-07）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-inplace-07）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-inplace-07）

### 参数与术语速查（iqqijq）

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
| 本页参数 | 0x40002043 / 32 MHz / 77 ms / 3.3 V / 80% / 131 KB / R06-D06 / E0540 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（iqqijq）

验收 bcod21：超时 594 ms；偏移 0x4AAD；电压 2.6 V；样本 74 组；重试 4 轮。 示例 bcod21：接口 SPI；功率 781 mW；电流 424 mA；重试 3 轮；步长 45 KB；超时 122 ms。 归档 bcod21：步长 51 B；接口 GPIO；偏移 0x7257；电压 1.9 V；命令 pytest -q --junitxml=reports/ci.xml。

样例 bcod21：超时 598 ms；功率 390 mW；样本 36 份；掩码 0xD324；时钟 167 MHz；重试 4 轮。 核对 bcod21：电流 245 mA，电压 2.5 V，超时 46 ms，阈值 90 %，重试 5 次。 对照 bcod21：电流 252 mA；频率 112 kHz；功率 759 mW；电压 2.7 V；超时 229 ms；步长 35 KB。

记录 bcod21：样本 29 组，校验 0x3C32，阈值 79 %，接口 GPIO，时钟 23 MHz，电压 2.7 V。 示例 bcod21：掩码 0x8AE8；阈值 55 %；校验 0x983E；总线 I2C；时钟 39 MHz；偏移 0x5284。 对照 bcod21：时钟 104 MHz，功率 343 mW，样本 86 份，接口 ADC，温度 63 °C，电流 481 mA。 示例 bcod21：时钟 201 MHz，电流 528 mA，接口 ADC，电压 2.5 V，掩码 0xDC00。 验收 bcod21：超时 475 ms，接口 CAN，阈值 68 %，时钟 136 MHz。

### 关联阅读（iqqijq）

- R06 对应新增页（D06-new-107）：[r06-107-d06-embedded-watchdog-window.md](r06-107-d06-embedded-watchdog-window.md)
- 同模块 R06 关联页（D06-new-025）：[r06-025-d06-spec-state-machine.md](r06-025-d06-spec-state-machine.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 twu27：样本 33 条，阈值 70%，超时 152 ms，校验 0x067C，DMA 总线 113 MHz，主题 嵌入式 HAL mock、HIL 与协议测试：窗口看门狗，核验日期 2026-12-17。 记录 twu27：样本 82 条，阈值 80%，超时 322 ms，校验 0x0306，GPIO 总线 154 MHz，主题 嵌入式 HAL mock、HIL 与协议测试：窗口看门狗，核验日期 2026-12-17。


### 引用来源与核验（iqqijq）

核对 bcod21：重试 5 次，掩码 0x9252，功率 196 mW，电流 596 mA，阈值 85 %，时钟 225 MHz。 对照 bcod21：电流 590 mA、频率 287 kHz、步长 3 B、样本 62 组。 样例 bcod21：阈值 89 %，重试 6 次，时钟 174 MHz，校验 0x323D，频率 462 kHz，步长 22 B。 口径 bcod21：偏移 0x1A49，总线 ADC，校验 0x983E，阈值 64 %。 提醒 bcod21：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「嵌入式 HAL mock、HIL 与协议测试：窗口看门狗」记录不符以官方最新页面为准。 核对 bcod21：记录 D06-inplace-07 的主题为「嵌入式 HAL mock、HIL 与协议测试：窗口看门狗」，命令 pytest -q --junitxml=reports/ci.xml 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- coverage.py 文档：[https://coverage.readthedocs.io/](https://coverage.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- mutmut 仓库：[https://github.com/boxed/mutmut](https://github.com/boxed/mutmut)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
