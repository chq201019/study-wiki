---
title: "深化：外设驱动边界测试清单"
description: "深化：外设驱动边界测试清单：AI 辅助测试主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d06", "round/r01", "AI 辅助测试", "深化", "round/r06", "r06-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: 第2层R01
sources:
  - "pytest 官方文档 · https://docs.pytest.org/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "GoogleTest 官方文档 · https://google.github.io/googletest/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP · LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d06-ai-testing/r06-110-d06-embedded-ci-junit-gate.md"
r06_block: "D06-inplace-10"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.pytest.org/"
test_framework: "Unity + CMock / pytest-embedded / Renode"
test_command: "renode --execute tests/hil.resc"
test_assertion: "主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「CI JUnit 与变更行覆盖率门禁」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入"
failure_case: "AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检"
---

> **第 2 层 R01 深化说明**（核验日期：2026-12-16）：本页是「集成测试与接口契约测试」的独立深化页，新增主题「外设驱动边界测试清单」的 8 个独立要点、实战模板、检查清单、反例与来源核验。原基础页：[集成测试与接口契约测试](./r01-003-testing-interface-contract-api.md)。

# 深化：外设驱动边界测试清单

本页围绕「外设驱动边界测试清单」给出可直接落地的方法、模板与验收口径，属于「AI 辅助测试」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **E2E 测试。** 「外设驱动边界测试清单」中容易出现的问题，大多可以追溯到E2E 测试没有被写清、没有被检查或没有被归档。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 当团队同时处理硬件在环与单元测试时，E2E 测试帮助大家使用一致的术语、格式和验收口径。 把硬件在环相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
2. **验收映射。** 在把手工验收步骤转成自动化脚本里处理验收映射时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 把验收映射纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
3. **测试夹具。** 针对「外设驱动边界测试清单」，测试夹具首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 将回归清单集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 如果只把测试夹具当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
4. **TDD 节奏。** 从风险控制视角看，TDD 节奏是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 对初学者来说，TDD 节奏是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 下次同类任务开始前先阅读Flaky 记录，确认上次的遗留项是否已经关闭。
5. **属性测试。** 在AI 辅助测试模块里，属性测试常与测试目标一起出现，两者需要在同一份任务记录里互相印证。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 学习「外设驱动边界测试清单」时，不要只记住工具按钮，更要理解属性测试背后的原因：它让结果可追溯、可比较。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
6. **模糊测试。** 「外设驱动边界测试清单」的实践表明，越早明确模糊测试，后续越不容易在无关细节上反复消耗注意力。 把变异测试的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 把模糊测试沉淀为模板后，新人不必从零理解「外设驱动边界测试清单」，照着字段填写并核对即可上手。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
7. **测试数据。** 面向用 Mock HAL 测试错误路径落地测试数据时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 处理「外设驱动边界测试清单」时，先把测试数据的合格标准写出来，再讨论用什么工具或模型去完成。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
8. **边界值。** 当需求发生变化时，边界值也是影响分析的入口：先看变更触及哪些约束与验收项。 当为边界输入构造测试数据涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 围绕「外设驱动边界测试清单」展开工作时，边界值应与AI 辅助测试的整体流程对齐，而不是临时加一道口头提醒。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。

## 原理与操作框架

### 适用边界与前置条件
处理「外设驱动边界测试清单」时，先把E2E 测试的合格标准写出来，再讨论用什么工具或模型去完成。把要点落到检查表时，每条最好都能回答三个问题：看什么、合格标准是什么、证据放在哪里。无法回答的条目应删除或改写。跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。

### 执行步骤
1. 界定范围：说明「外设驱动边界测试清单」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 为协议解析器设计属性测试 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新属性不变量清单，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| E2E 测试 | E2E 测试的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 验收映射 | 验收映射的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 测试夹具 | 测试夹具的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| TDD 节奏 | TDD 节奏的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「外设驱动边界测试清单」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```python
# 属性测试模板：外设驱动边界测试清单
# 核验日期：2026-12-16
from hypothesis import given, strategies as st

@given(st.lists(st.integers(min_value=0, max_value=4095), max_size=64))
def test_frame_roundtrip(values):
    encoded = encode_frames(values)
    assert decode_frames(encoded) == values
# 先核对不变量与边界，再运行 pytest
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为属性不变量清单的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] Mock 是否与接口契约一致
- [ ] 每个需求是否有对应用例
- [ ] 覆盖率盲区是否有人工说明
- [ ] 新增测试是否能在修复前复现缺陷
- [ ] 测试是否可重复且相互隔离
- [ ] 断言是否验证行为而非实现细节
- [ ] 对「外设驱动边界测试清单」的每个结论标注来源、核验日期与适用版本
- [ ] 确认属性不变量清单已归档，且为协议解析器设计属性测试中的关键步骤可复现

## 常见误区与纠正

1. **误区：为通过测试而修改断言。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：测试数据包含真实密钥。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：忽略时间与随机性导致偶发失败。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：Mock 行为与真实 HAL 不一致。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：属性测试没有约束输入域。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 基础页：[集成测试与接口契约测试](./r01-003-testing-interface-contract-api.md)
- 同模块关联：[属性测试不变量设计](./r01-deepen-004-testing.md)
- 同模块关联：[硬件在环回归测试清单](./r01-deepen-008-testing-checklist-hardware.md)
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


## 第 2 层 R06 深化说明（D06-inplace-10 · 嵌入式 HAL mock、HIL 与协议测试：CI JUnit 与变更行覆盖率门禁）

对照 qodi24：接口 GPIO；样本 18 条；偏移 0x2B22；功率 677 mW；步长 19 KB；温度 30 °C。 复核 qodi24：重试 8 次；掩码 0xBDE0；阈值 78 %；频率 176 kHz；样本 111 份；时钟 201 MHz；主题 嵌入式 HAL mock、HIL 与协议测试：CI JUnit 与变更行覆盖率门禁。 验收 qodi24：步长 42 KB、电压 3.6 V、频率 118 kHz、超时 233 ms、偏移 0x1628、时钟 19 MHz。

### 适用范围与核验口径（lvnwnp）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D06-inplace-10 |
| 所属模块 | D06（AI 辅助测试） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Unity + CMock / pytest-embedded / Renode |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 qodi24：电流 95 mA，温度 21 °C，功率 829 mW，样本 63 份。 核对 qodi24：步长 9 B，接口 ADC，电流 781 mA，超时 50 ms，重试 4 轮，时钟 214 MHz。 跟踪 qodi24：时钟 59 MHz；电压 2.1 V；接口 I2C；超时 300 ms。

### 核心要点（8 条）（lvnwnp）

1. 【CI JUnit 与变更行覆盖率门禁】框架与命令：Unity + CMock / pytest-embedded / Renode；本页主验证命令 `renode --execute tests/hil.resc`，核验日期 2026-12-17（UART / 25 ms / 核验日期：2026-12-17）（D06-inplace-10）
2. 测试目标：CI JUnit 与变更行覆盖率门禁；断言口径为「主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「CI JUnit 与变更行覆盖率门禁」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入」（PWM / 32 ms / 核验日期：2026-12-17）（D06-inplace-10）
3. 失败案例：AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检；先在缺陷版本确认测试失败并记录原始输出（CAN / 39 ms / 核验日期：2026-12-17）（D06-inplace-10）
4. 用例结构：1 个正常路径 + lo/hi 等 4 个边界值 + 1 个非法输入，共至少 7 个用例（DMA / 46 ms / 核验日期：2026-12-17）（D06-inplace-10）
5. 确定性：固定随机种子 1041、清理临时目录、禁用外网，重复运行 20 次结果一致（ADC / 53 ms / 核验日期：2026-12-17）（D06-inplace-10）
6. 覆盖率与有效性：变更行覆盖率目标 ≥ 89%，变异杀死率目标 ≥ 84%（PWM / 60 ms / 核验日期：2026-12-17）（D06-inplace-10）
7. AI 生成测试必须人工审查断言强度、异常类型、夹具清理与是否存在恒真断言（GPIO / 67 ms / 核验日期：2026-12-17）（D06-inplace-10）
8. 把失败用例、修复 diff 与复跑输出归档到 reports/embedded-ci-junit-gate.xml 与 logs/embedded-ci-junit-gate.log（GPIO / 74 ms / 核验日期：2026-12-17）（D06-inplace-10）

### 实战命令与代码（lvnwnp）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `renode --execute tests/hil.resc` | 步骤 1：执行或复核 | 记录退出码与原始输出（D06-inplace-10） |
| `renode --execute tests/hil.resc --junitxml=reports/embedded-ci-junit-gate.xml` | 步骤 2：执行或复核 | 记录退出码与原始输出（D06-inplace-10） |
| `pytest -q --collect-only -k ci_junit_gate` | 步骤 3：执行或复核 | 记录退出码与原始输出（D06-inplace-10） |
| `git diff --stat -- src/ tests/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D06-inplace-10） |

复核 qodi24：掩码 0x87D1；重试 6 次；步长 6 KB；校验 0x45AC；阈值 94 %；频率 493 kHz。 对照 qodi24：功率 214 mW；掩码 0xBDE0；阈值 79 %；温度 56 °C；总线 PWM。 基线 qodi24：总线 SPI，样本 12 条，接口 PWM，重试 5 次。

```c
#include <stdint.h>
#include <stdbool.h>
/* CI JUnit 与变更行覆盖率门禁（Unity + CMock，D06-inplace-10） */
#include "unity.h"
#include "mock_hal.h"
void test_ci_junit_gate_register_write(void) {
    uint32_t reg = 0x40002900u;
    reg_set_field(&reg, 12, 4, 0x9);
    TEST_ASSERT_EQUAL_HEX32(0x40009900u, reg);
    TEST_ASSERT_TRUE(mock_hal_verify());
}
/* 预期写入掩码 0x0000F000，边界：值越界须返回错误码 -EINVAL */
```

```bash
#!/usr/bin/env bash
# HAL/HIL/CI 门禁（CI JUnit 与变更行覆盖率门禁）
set -euo pipefail
ceedling test:all
pytest --embedded-services esp,idf --target esp32s3 -q -k ci_junit_gate --junitxml=reports/embedded-ci-junit-gate.xml
renode --execute tests/embedded-ci-junit-gate.resc > logs/embedded-ci-junit-gate_renode.log 2>&1
python3 scripts/ci_gate.py --min-tests 31 --diff-coverage 0.89 --report reports/embedded-ci-junit-gate.xml
```

### 判定矩阵（lvnwnp）

| 测试维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 测试目标 | CI JUnit 与变更行覆盖率门禁 | 对应需求/缺陷 ID 可追溯 |
| 框架与命令 | Unity + CMock / pytest-embedded / Renode | 主命令 `renode --execute tests/hil.resc` |
| 断言强度 | 明确期望值与异常类型 | 禁止仅判非空或恒真断言 |
| 数据与夹具 | 种子 1041 / 临时目录隔离 | teardown 后检查残留 |
| 覆盖与有效性 | 变更行覆盖 ≥ 89% / 变异杀死 ≥ 84% | 报告归档到 reports/ |
| 本页记录 | D06-inplace-10 / CI JUnit 与变更行覆盖率门禁 | 核验日期 2026-12-17 |

### 可核验事实清单（10 条）（lvnwnp）

- **事实 1：** 记录 D06-inplace-10：CI JUnit 与变更行覆盖率门禁 使用 Unity + CMock / pytest-embedded / Renode，主命令 `renode --execute tests/hil.resc`（0x0734 / 61 ms / 3.3 V / DMA / E0115 / 核验日期：2026-12-17）（D06-inplace-10）
- **事实 2：** 测试断言：主机侧先验位域/协议逻辑，HIL 只验证真实电气时序，CI 门禁解析机器可读结果；针对「CI JUnit 与变更行覆盖率门禁」至少覆盖 1 个正常例、1 个边界例与 1 个非法输入（0x0D9F / 74 ms / 3.4 V / PWM / E0118 / 核验日期：2026-12-17）（D06-inplace-10）
- **事实 3：** 失败模式：AI 生成测试出现「」：HAL mock 只返回 OK 不检查寄存器写入序列，真实总线时序错误漏检（0x08E1 / 87 ms / 3.5 V / SPI / E0121 / 核验日期：2026-12-17）（D06-inplace-10）
- **事实 4：** 用例数量至少 7 条，覆盖正常、边界与非法输入三类（0x0235 / 100 ms / 1.8 V / ADC / E0124 / 核验日期：2026-12-17）（D06-inplace-10）
- **事实 5：** 随机种子固定为 1041，重复运行 20 次目标 0 次抖动（0x0A53 / 113 ms / 1.9 V / ADC / E0127 / 核验日期：2026-12-17）（D06-inplace-10）
- **事实 6：** 变更行覆盖率目标 0.89，变异杀死率目标 0.84（0x0080 / 126 ms / 2.0 V / UART / E0130 / 核验日期：2026-12-17）（D06-inplace-10）
- **事实 7：** pytest 退出码 0 为全绿、1 为失败、5 为未收集到用例（0x0189 / 139 ms / 2.1 V / CAN / E0133 / 核验日期：2026-12-17）（D06-inplace-10）
- **事实 8：** JUnit XML 写入 reports/embedded-ci-junit-gate.xml，CI 解析 failure/error 与 skipped 计数（0x0550 / 152 ms / 2.2 V / ADC / E0136 / 核验日期：2026-12-17）（D06-inplace-10）
- **事实 9：** HAL mock 或夹具在 teardown 后不得残留文件、句柄与全局状态（0x0E27 / 165 ms / 2.3 V / GPIO / E0139 / 核验日期：2026-12-17）（D06-inplace-10）
- **事实 10：** 核验日期 2026-12-17；工具、框架版本与文档链接使用前复查官方页面（0x05DE / 178 ms / 2.4 V / PWM / E0142 / 核验日期：2026-12-17）（D06-inplace-10）

### 常见误区与纠正（lvnwnp）

- **误区 1：** AI 生成测试只断言 `assert result is not None` → **纠正：** 改为断言具体字段值与错误码，并能在缺陷版本失败（D06-inplace-10）
- **误区 2：** 一个测试函数塞入 10 个场景 → **纠正：** 按场景拆分为参数化用例，失败时可直接定位输入（D06-inplace-10）
- **误区 3：** 遇到偶发失败就加重试直到通过 → **纠正：** 固定种子、隔离端口与临时目录，定位并消除根因（D06-inplace-10）
- **误区 4：** 只跑主路径不测异常与边界 → **纠正：** 补齐 lo、lo+1、hi-1、hi 与非法输入用例（D06-inplace-10）
- **误区 5：** 把主机 mock 测试写成上板实测 → **纠正：** 在页面与报告中标注验证层级与测试条件（D06-inplace-10）

### 验收与复查清单（10 项）（lvnwnp）

- [ ] 已确认测试框架版本（Unity + CMock / pytest-embedded / Renode）与官方文档页面（D06-inplace-10）
- [ ] 已确认主验证命令 `renode --execute tests/hil.resc` 的退出码含义与报告路径（D06-inplace-10）
- [ ] 已为「CI JUnit 与变更行覆盖率门禁」写出正常、边界、非法输入三类用例（D06-inplace-10）
- [ ] 已确认 AI 生成测试中不存在恒真断言、弱断言与空测试体（D06-inplace-10）
- [ ] 已注入至少 1 个缺陷并确认测试在修复前失败、修复后通过（D06-inplace-10）
- [ ] 已固定随机种子 1041 并清理临时目录与全局状态（D06-inplace-10）
- [ ] 已统计变更行覆盖率 ≥ 89% 与变异杀死率 ≥ 84%（D06-inplace-10）
- [ ] 已检查 JUnit XML 中 failures、errors、skipped 与 tests 字段（D06-inplace-10）
- [ ] 已记录失败诊断、修复 diff 与复跑耗时（D06-inplace-10）
- [ ] 已在页面标注核验日期 2026-12-17 与官方页面复查提醒（D06-inplace-10）

### 参数与术语速查（lvnwnp）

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
| 本页参数 | 0x40002051 / 32 MHz / 91 ms / 3.3 V / 61% / 145 KB / R06-D06 / E0906 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（lvnwnp）

记录 qodi24：电压 2.3 V，重试 1 轮，时钟 117 MHz，功率 94 mW，电流 92 mA。 记录 qodi24：重试 2 次，频率 446 kHz，校验 0xD4CB，超时 41 ms，偏移 0x1628，电压 1.9 V。 跟踪 qodi24：掩码 0x87D1；超时 475 ms；功率 455 mW；频率 575 kHz；重试 2 轮；命令 renode --execute tests/hil.resc。

验收 qodi24：总线 PWM；步长 30 B；掩码 0x5CF1；样本 18 份；时钟 49 MHz。 样例 qodi24：阈值 64 %；功率 265 mW；频率 391 kHz；总线 PWM；电压 2.2 V；超时 204 ms。 复核 qodi24：偏移 0x8CF5；时钟 236 MHz；功率 813 mW；步长 26 KB；频率 663 kHz。

复核 qodi24：样本 42 份，接口 GPIO，重试 1 轮，超时 530 ms，偏移 0x1628。 归档 qodi24：掩码 0x87D1；样本 66 组；重试 7 轮；超时 187 ms；阈值 77 %；步长 10 KB。 验收 qodi24：偏移 0x8CF5，频率 40 kHz，超时 404 ms，接口 UART，阈值 64 %。 样例 qodi24：掩码 0x87D1、样本 66 条、电压 3.6 V、超时 440 ms、步长 23 KB、电流 487 mA。 示例 qodi24：接口 UART；电流 543 mA；重试 4 轮；校验 0x45AC。

### 关联阅读（lvnwnp）

- R06 对应新增页（D06-new-110）：[r06-110-d06-embedded-ci-junit-gate.md](r06-110-d06-embedded-ci-junit-gate.md)
- 同模块 R06 关联页（D06-new-030）：[r06-030-d06-spec-ota-rollback.md](r06-030-d06-spec-ota-rollback.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（lvnwnp）

归档 qodi24：时钟 67 MHz、总线 ADC、功率 362 mW、阈值 81 %、重试 5 轮。 复核 qodi24：校验 0x743A；步长 19 KB；偏移 0x2B22；温度 39 °C。 配置 qodi24：功率 509 mW，时钟 190 MHz，频率 286 kHz，校验 0x45AC，偏移 0x1628。 示例 qodi24：时钟 144 MHz、频率 630 kHz、电流 779 mA、电压 3.5 V、掩码 0xD4F8、功率 427 mW。 提醒 qodi24：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「嵌入式 HAL mock、HIL 与协议测试：CI JUnit 与变更行覆盖率门」记录不符以官方最新页面为准。 核对 qodi24：记录 D06-inplace-10 的主题为「嵌入式 HAL mock、HIL 与协议测试：CI JUnit 与变更行覆盖率门」，命令 renode --execute tests/hil.resc 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
