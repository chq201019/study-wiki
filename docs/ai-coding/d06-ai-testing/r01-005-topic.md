---
title: "边界值与等价类设计"
description: "边界值与等价类设计：AI 辅助测试主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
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
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GoogleTest 文档 · https://google.github.io/googletest/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d06-ai-testing/r06-102-d06-embedded-hil-pytest.md"
r06_block: "D06-inplace-02"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.pytest.org/"
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "renode --execute tests/hil.resc"
test_assertion: "主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「HIL 台架 pytest」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检"
---

# 边界值与等价类设计

本页围绕「边界值与等价类设计」给出可直接落地的方法、模板与验收口径，属于「AI 辅助测试」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **Mock 与桩。** 对为 I2C 传感器驱动补全单元测试而言，Mock 与桩提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 把回归集相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 处理「边界值与等价类设计」时，先把Mock 与桩的合格标准写出来，再讨论用什么工具或模型去完成。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
2. **单元测试。** 把单元测试纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 从风险控制视角看，单元测试是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 下次同类任务开始前先阅读属性不变量清单，确认上次的遗留项是否已经关闭。
3. **覆盖率。** 在属性不变量清单的产出过程中，覆盖率是必须显式记录的字段，而不是事后补一段总结。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 在用 Mock HAL 测试错误路径里处理覆盖率时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
4. **硬件在环。** 当需求发生变化时，硬件在环也是影响分析的入口：先看变更触及哪些约束与验收项。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 在为 I2C 传感器驱动补全单元测试的复核环节，硬件在环通常对应一条可勾选的检查项和一个明确的证据存放位置。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
5. **E2E 测试。** 当团队同时处理TDD 节奏与TDD 节奏时，E2E 测试帮助大家使用一致的术语、格式和验收口径。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 对初学者来说，E2E 测试是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 当评估生成测试是否真的有效涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
6. **TDD 节奏。** 针对「边界值与等价类设计」，TDD 节奏首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 学习「边界值与等价类设计」时，不要只记住工具按钮，更要理解TDD 节奏背后的原因：它让结果可追溯、可比较。 将测试计划集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
7. **验收映射。** 面向为边界输入构造测试数据落地验收映射时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 围绕「边界值与等价类设计」展开工作时，验收映射应与AI 辅助测试的整体流程对齐，而不是临时加一道口头提醒。 把等价类划分的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
8. **变异测试。** 「边界值与等价类设计」中容易出现的问题，大多可以追溯到变异测试没有被写清、没有被检查或没有被归档。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 把变异测试沉淀为模板后，新人不必从零理解「边界值与等价类设计」，照着字段填写并核对即可上手。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。

## 原理与操作框架

### 适用边界与前置条件
在变异测试报告的产出过程中，Mock 与桩是必须显式记录的字段，而不是事后补一段总结。不要把「边界值与等价类设计」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。记录「边界值与等价类设计」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。

### 执行步骤
1. 界定范围：说明「边界值与等价类设计」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 为边界输入构造测试数据 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新变异测试报告，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| Mock 与桩 | Mock 与桩的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 单元测试 | 单元测试的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 覆盖率 | 覆盖率的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 硬件在环 | 硬件在环的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「边界值与等价类设计」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```python
# 属性测试模板：边界值与等价类设计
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

- [ ] 硬件测试是否有急停与限流
- [ ] Mock 是否与接口契约一致
- [ ] 每个需求是否有对应用例
- [ ] 断言是否验证行为而非实现细节
- [ ] 测试是否可重复且相互隔离
- [ ] 新增测试是否能在修复前复现缺陷
- [ ] 对「边界值与等价类设计」的每个结论标注来源、核验日期与适用版本
- [ ] 确认变异测试报告已归档，且为边界输入构造测试数据中的关键步骤可复现

## 常见误区与纠正

1. **误区：硬件在环测试没有安全保护。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：测试之间共享可变状态。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：只追求覆盖率数字。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：为通过测试而修改断言。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：生成测试没有经过人工评审。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：变异测试报告模板](./r01-deepen-005-testing-template.md)
- 同模块关联：[TDD 与 AI 协作节奏](./r01-006-tdd-ai.md)
- 同模块关联：[Flaky 测试治理与稳定性](./r01-010-flaky.md)
- 跨模块阅读：[AI 辅助代码审查总览与分工](../d07-ai-code-review/r01-001-code-review-review-overview.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 补充说明

在用例表中，属性测试与单元测试的取舍需要写进决策记录：说明为什么选当前方案、放弃了哪些替代方案、在什么条件下需要重新评估。

不要把「边界值与等价类设计」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- pytest 官方文档：<https://docs.pytest.org/>（2026-12 当前版本；核验日期：2026-12-16）
- GoogleTest 官方文档：<https://google.github.io/googletest/>（2026-12 当前版本；核验日期：2026-12-16）
- Hypothesis 属性测试文档：<https://hypothesis.readthedocs.io/>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）


## 第 2 层 R06 深化说明（D06-inplace-02 · 嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest）

样例 emnj27：总线 CAN，掩码 0xBCAF，样本 60 组，接口 CAN，功率 635 mW，校验 0x24E0。 跟踪 emnj27：总线 UART；频率 618 kHz；阈值 77 %；功率 613 mW；主题 嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest。 复核 emnj27：频率 432 kHz；功率 695 mW；电压 3.3 V；重试 6 轮。

### 适用范围与核验口径（qyhqtn）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-inplace-02 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 emnj27：功率 382 mW；步长 42 B；频率 356 kHz；偏移 0x05E5。 核对 emnj27：样本 18 组；阈值 89 %；接口 SPI；步长 23 B。 核对 emnj27：温度 40 °C、步长 46 KB、超时 363 ms、掩码 0xFBCA、电压 2.6 V。

### 核心要点（8 条）（qyhqtn）

1. 【HIL 台架 pytest】框架与命令：Unity + CMock / pytest-embedded / Renode；本页主验证命令 `renode --execute tests/hil.resc`，核验日期 2026-12-17（DMA / 44 ms / 核验日期：2026-12-17）（D06-inplace-02）
2. 测试目标：HIL 台架 pytest；断言口径为「主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「HIL 台架 pytest」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（CAN / 51 ms / 核验日期：2026-12-17）（D06-inplace-02）
3. 失败案例：AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检；先在缺陷版本确认测试失败并记录原始输出（DMA / 58 ms / 核验日期：2026-12-17）（D06-inplace-02）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（GPIO / 65 ms / 核验日期：2026-12-17）（D06-inplace-02）
5. 确定性：固定随机种子 1021、清理临时目录、禁用外网，重复运行 20 次结果一致（CAN / 72 ms / 核验日期：2026-12-17）（D06-inplace-02）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 85%，变异杀死率目标 ≥ 78%（PWM / 79 ms / 核验日期：2026-12-17）（D06-inplace-02）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（ADC / 86 ms / 核验日期：2026-12-17）（D06-inplace-02）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-hil-pytest.xml 与 logs/embedded-hil-pytest.log（CAN / 93 ms / 核验日期：2026-12-17）（D06-inplace-02）

### 实战命令与代码（qyhqtn）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `renode --execute tests/hil.resc` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-inplace-02） |
| `renode --execute tests/hil.resc --junitxml=reports/embedded-hil-pytest.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-inplace-02） |
| `pytest -q --collect-only -k hil_pytest` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-inplace-02） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-inplace-02） |

对照 emnj27：步长 36 KB；校验 0x8CFE；超时 593 ms；重试 8 轮。 核对 emnj27：重试 6 次；步长 18 B；温度 76 °C；掩码 0xFBCA。 口径 emnj27：偏移 0x1E89、步长 13 KB、阈值 89 %、超时 544 ms、电压 2.1 V、校验 0x24E0。

```c
#include <stdint.h>
#include <stdbool.h>
/* HIL 台架 pytest（Unity + CMock，D06-inplace-02） */
#include "unity.h"
#include "mock_hal.h"
void test_hil_pytest_register_write(void) {
    uint32_t reg = 0x40001500u;
    reg_set_field(&reg, 28, 4, 0x5);
    TEST_ASSERT_EQUAL_HEX32(0x50001500u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* 预期写入掩码 0xF0000000，边界：值越界须返回错误码 -EINVAL */
```

```bash
#!/usr/bin/env bash
# HAL/HIL/CI 门禁（HIL 台架 pytest）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k hil_pytest --junitxml=reports/embedded-hil-pytest.xml
renode --execute tests/embedded-hil-pytest.resc > logs/embedded-hil-pytest_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 26 --diff-coverage 0.85 --report reports/embedded-hil-pytest.xml
```

### 判定矩阵（qyhqtn）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | HIL 台架 pytest | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `renode --execute tests/hil.resc` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1021 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 85% / 变异杀死 ≥ 78% | 报告归档到 reports/ |
| 本页记录 | D06-inplace-02 / HIL 台架 pytest | 核验日期 2026-12-17 |

### 可核验事实清单（10 条）（qyhqtn）

- **事实 1：** 记录 D06-inplace-02：HIL 台架 pytest 使用 Unity + CMock / pytest-embedded / Renode，主命令 `renode --execute tests/hil.resc`（0x01E2 / 138 ms / 3.4 V / SPI / E0134 / 核验日期：2026-12-17）（D06-inplace-02）
- **事实 2：** 测试断言：主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「HIL 台架 pytest」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0DBA / 151 ms / 3.5 V / PWM / E0137 / 核验日期：2026-12-17）（D06-inplace-02）
- **事实 3：** 失败模式：AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检（0x0932 / 164 ms / 1.8 V / GPIO / E0140 / 核验日期：2026-12-17）（D06-inplace-02）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x02D8 / 177 ms / 1.9 V / CAN / E0143 / 核验日期：2026-12-17）（D06-inplace-02）
- **事实 5：** 随机种子固定为 1021，重复运行 20 次目标 0 次抖动（0x0AE5 / 190 ms / 2.0 V / GPIO / E0146 / 核验日期：2026-12-17）（D06-inplace-02）
- **事实 6：** 变更行覆盖率目标 0.85，变异杀死率目标 0.78（0x0E1D / 203 ms / 2.1 V / ADC / E0149 / 核验日期：2026-12-17）（D06-inplace-02）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0C6A / 216 ms / 2.2 V / PWM / E0152 / 核验日期：2026-12-17）（D06-inplace-02）
- **事实 8：** JUnit XML 写入 reports/embedded-hil-pytest.xml，CI 解析 failure/error 与 skipped 计数（0x0D93 / 229 ms / 2.3 V / CAN / E0155 / 核验日期：2026-12-17）（D06-inplace-02）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x00F4 / 242 ms / 2.4 V / GPIO / E0158 / 核验日期：2026-12-17）（D06-inplace-02）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x0F5B / 15 ms / 2.5 V / DMA / E0161 / 核验日期：2026-12-17）（D06-inplace-02）

### 常见误区与纠正（qyhqtn）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-inplace-02）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-inplace-02）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-inplace-02）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-inplace-02）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-inplace-02）

### 验收与复查清单（10 项）（qyhqtn）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-inplace-02）
- [ ] 已确认主验证命令 `renode --execute tests/hil.resc` 的退出码含义与报告路径（D06-inplace-02）
- [ ] 已为「HIL 台架 pytest」写出正常、边界、非法输入三类用例（D06-inplace-02）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-inplace-02）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-inplace-02）
- [ ] 已固定随机种子 1021 并清理临时目录与全局状态（D06-inplace-02）
- [ ] 已统计变更行覆盖率 ≥ 85% 与变异杀死率 ≥ 78%（D06-inplace-02）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-inplace-02）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-inplace-02）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-inplace-02）

### 参数与术语速查（qyhqtn）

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
| 本页参数 | 0x4000B0F0 / 104 MHz / 250 ms / 3.4 V / 90% / 304 KB / R06-D06 / E0200 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（qyhqtn）

归档 emnj27：电流 121 mA；样本 120 条；时钟 143 MHz；电压 1.9 V；功率 883 mW；掩码 0xDA5D。 示例 emnj27：总线 GPIO，掩码 0xBCAF，样本 40 份，阈值 83 %，步长 15 B。 口径 emnj27：步长 15 KB，重试 3 次，功率 205 mW，校验 0xFA51，超时 139 ms；命令 renode --execute tests/hil.resc。

对照 emnj27：超时 481 ms；步长 46 KB；掩码 0xC93A；样本 104 条；校验 0xE624；温度 64 °C。 验收 emnj27：样本 27 条，掩码 0xBCAF，电流 282 mA，重试 8 次，功率 84 mW，超时 126 ms。 示例 emnj27：总线 CAN；校验 0x8CFE；重试 3 轮；电流 628 mA；接口 PWM；阈值 93 %。

口径 emnj27：总线 SPI，阈值 63 %，步长 48 KB，接口 GPIO，校验 0xE624。 基线 emnj27：步长 40 B，偏移 0x8065，重试 8 轮，校验 0xFA51。 样例 emnj27：功率 430 mW、频率 753 kHz、电压 2.1 V、接口 DMA、时钟 72 MHz。 归档 emnj27：超时 272 ms，重试 1 次，样本 17 份，电压 2.6 V，总线 UART，步长 3 KB。 口径 emnj27：功率 809 mW；频率 529 kHz；总线 PWM；偏移 0x05E5；电压 2.4 V。

### 关联阅读（qyhqtn）

- R06 对应新增页（D06-new-102）：[r06-102-d06-embedded-hil-pytest.md](r06-102-d06-embedded-hil-pytest.md)
- 同模块 R06 关联页（D06-new-078）：[r06-078-d06-coverage-config-matrix.md](r06-078-d06-coverage-config-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 stv47：样本 47 条，阈值 76%，超时 256 ms，校验 0x0548，PWM 总线 190 MHz，主题 嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest，核验日期 2026-12-17。 记录 stv47：样本 70 条，阈值 66%，超时 461 ms，校验 0x0BF6，GPIO 总线 215 MHz，主题 嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest，核验日期 2026-12-17。 记录 stv47：样本 20 条，阈值 84%，超时 145 ms，校验 0x03ED，GPIO 总线 136 MHz，主题 嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest，核验日期 2026-12-17。 记录 stv47：样本 84 条，阈值 93%，超时 85 ms，校验 0x07B5，GPIO 总线 154 MHz，主题 嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest，核验日期 2026-12-17。


### 引用来源与核验（qyhqtn）

样例 emnj27：频率 406 kHz；重试 5 次；电压 1.8 V；温度 69 °C；功率 120 mW；总线 UART。 口径 emnj27：掩码 0x0F03，电压 2.1 V，温度 15 °C，校验 0xFA51，样本 96 条。 配置 emnj27：接口 SPI，温度 46 °C，总线 DMA，超时 247 ms。 复核 emnj27：步长 43 B、校验 0x8CFE、时钟 111 MHz、重试 7 轮、总线 SPI。 提醒 emnj27：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest」记录不符以官方最新页面为准。 核对 emnj27：记录 D06-inplace-02 的主题为「嵌入式 HAL mock、HIL 与协议测试：HIL 台架 pytest」，命令 renode --execute tests/hil.resc 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GoogleTest 文档：[https://google.github.io/googletest/](https://google.github.io/googletest/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
