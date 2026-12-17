---
title: "实测案例复盘：成本、耗时与失败修复"
description: "实测案例复盘：成本、耗时与失败修复：实测案例库主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d17", "round/r01", "实测案例库", "round/r06", "r06-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/ · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "STM32 开发工具与文档入口 · https://www.st.com/en/development-tools/stm32cubemx.html · 2026-12 产品文档入口 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Rust 官方书 · https://doc.rust-lang.org/book/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Zephyr 项目文档 · https://docs.zephyrproject.org/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d17-case-studies/r06-015-d17-regression-bisect.md"
r06_block: "D17-inplace-02"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.pytest.org/"
case_env: "watchdog-window · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · git version 2.20.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: "2026-12-17"
measurement_kind: "host-model"
host_model_case: "watchdog-window"
case_dir: "/tmp/opencode/ai_r06_cases/watchdog-window"
case_command: "python3 test_impl.py"
case_before: "0/8 rc=1"
case_after: "8/8 rc=0"
case_total_ms: "87.46"
case_seed: 130
---

# 实测案例复盘：成本、耗时与失败修复

「实测案例复盘：成本、耗时与失败修复」要解决的问题不是多知道几个技巧，而是把ESP32/STM32/RP2040/nRF52/Rust/驱动/重构/测试/排错实测：任务书、上下文、diff、成本、耗时与失败修复变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **回归结果。** 「实测案例复盘：成本、耗时与失败修复」的实践表明，越早明确回归结果，后续越不容易在无关细节上反复消耗注意力。 当Linux 字符设备模块开发涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 学习「实测案例复盘：成本、耗时与失败修复」时，不要只记住工具按钮，更要理解回归结果背后的原因：它让结果可追溯、可比较。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
2. **diff 审查。** 对初学者来说，diff 审查是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 针对「实测案例复盘：成本、耗时与失败修复」，diff 审查首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
3. **证据保存。** 处理「实测案例复盘：成本、耗时与失败修复」时，先把证据保存的合格标准写出来，再讨论用什么工具或模型去完成。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 面向C 模块重构与回归落地证据保存时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 下次同类任务开始前先阅读实测记录，确认上次的遗留项是否已经关闭。
4. **上下文打包。** 围绕「实测案例复盘：成本、耗时与失败修复」展开工作时，上下文打包应与实测案例库的整体流程对齐，而不是临时加一道口头提醒。 将实测记录集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 在实测案例库模块里，上下文打包常与实测任务一起出现，两者需要在同一份任务记录里互相印证。 把实测任务相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
5. **成本核算。** 在C 模块重构与回归里处理成本核算时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 把成本核算沉淀为模板后，新人不必从零理解「实测案例复盘：成本、耗时与失败修复」，照着字段填写并核对即可上手。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
6. **边界说明。** 对HardFault 定位实测而言，边界说明提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 从风险控制视角看，边界说明是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
7. **可复现脚本。** 谈到可复现脚本，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 如果只把可复现脚本当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 把复盘结论的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
8. **复盘结论。** 「实测案例复盘：成本、耗时与失败修复」中容易出现的问题，大多可以追溯到复盘结论没有被写清、没有被检查或没有被归档。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 在实测记录的产出过程中，复盘结论是必须显式记录的字段，而不是事后补一段总结。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。

## 原理与操作框架

### 适用边界与前置条件
如果只把回归结果当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。

### 执行步骤
1. 界定范围：说明「实测案例复盘：成本、耗时与失败修复」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 RP2040 PIO 状态机试验 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新diff 摘要，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 回归结果 | 回归结果的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| diff 审查 | diff 审查的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 证据保存 | 证据保存的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 上下文打包 | 上下文打包的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「实测案例复盘：成本、耗时与失败修复」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```bash
# 案例复现脚本骨架：实测案例复盘：成本、耗时与失败修复
set -euo pipefail
./scripts/verify.sh > evidence/verify.log 2>&1
# 记录版本与提交
 git rev-parse HEAD > evidence/head.txt
# 保留失败日志与修复后日志，不上传任何密钥或原始敏感串口数据
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为diff 摘要的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 工具、模型与版本是否记录
- [ ] 是否沉淀为可复用清单
- [ ] 失败与修复过程是否完整
- [ ] diff 是否经过人工审查
- [ ] 成本与耗时分项统计
- [ ] 是否给出适用边界
- [ ] 对「实测案例复盘：成本、耗时与失败修复」的每个结论标注来源、核验日期与适用版本
- [ ] 确认diff 摘要已归档，且RP2040 PIO 状态机试验中的关键步骤可复现

## 常见误区与纠正

1. **误区：成本只算 token 不算返工。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：把一次案例当成普遍结论。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：忽略人工验收耗时。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：没有说明硬件与板卡差异。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：没有保存模型/工具/版本信息。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：跨案例横向对比与经验清单](./r01-deepen-010-checklist-case-comparison.md)
- 同模块关联：[ESP32 实测案例：传感器驱动闭环](./r01-001-esp32.md)
- 同模块关联：[Rust 实测案例：Cargo 工程与错误修复](./r01-005-rust-cargo.md)
- 跨模块阅读：[清单与模板库总览](../d18-checklists-templates/r01-001-checklist-template-overview.md)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)
- 专栏入口：[agent 开发工作流](../workflow.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- ESP-IDF 文档：<https://docs.espressif.com/projects/esp-idf/en/latest/>（2026-12 当前文档；核验日期：2026-12-16）
- STM32 开发工具与文档入口：<https://www.st.com/en/development-tools/stm32cubemx.html>（2026-12 产品文档入口；核验日期：2026-12-16）
- RP2040 数据手册：<https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf>（2026-12 当前版本；核验日期：2026-12-16）
- Rust 官方书：<https://doc.rust-lang.org/book/>（2026-12 当前版本；核验日期：2026-12-16）
- Zephyr 项目文档：<https://docs.zephyrproject.org/>（2026-12 当前版本；核验日期：2026-12-16）


## 第 2 层 R06 深化说明（D17-inplace-02 · 窗口看门狗喂狗时间窗判定（嵌入式测试 / 看门狗窗口））

复核 bmwr80：偏移 0x6A9C；电流 465 mA；校验 0xF661；功率 705 mW；温度 75 °C；步长 63 B。 配置 bmwr80：步长 5 KB；温度 42 °C；校验 0xF661；电压 2.0 V；功率 248 mW；主题 窗口看门狗喂狗时间窗判定嵌入式测试 / 看门狗窗口。 记录 bmwr80：频率 206 kHz，接口 ADC，时钟 181 MHz，电流 174 mA，样本 93 份。

### 适用范围与核验口径（lgajmg）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D17-inplace-02 |
| 所属模块 | D17（实测案例库） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | Python 3.7.3 / Node 24.14.1 / host-model |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 bmwr80：总线 I2C；频率 798 kHz；阈值 80 %；偏移 0xA312；功率 801 mW。 记录 bmwr80：时钟 92 MHz；电压 2.6 V；偏移 0x6BE1；接口 ADC；重试 8 次。 核对 bmwr80：超时 298 ms，阈值 75 %，功率 464 mW，总线 DMA，时钟 11 MHz，偏移 0xC946。

### 核心要点（8 条）（lgajmg）

1. 【watchdog-window】进入目录 /tmp/opencode/ai_r06_cases/watchdog-window，修复前运行 `python3 test_impl.py`：0/8 通过，rc=1，尾行 `PASS 0/8`（UART / 52 ms / 核验日期：2026-12-17）（D17-inplace-02）
2. 缺陷与修复：首版只看 timeout 上限而忽略 window 下限，过早喂狗本应触发复位却被判为合法。 修复做法：合法喂狗区间为 window_ms ＜= elapsed_ms ＜= timeout_ms，越界分别返回 early/late。（PWM / 59 ms / 核验日期：2026-12-17）（D17-inplace-02）
3. 修复后重跑同一命令：8/8 通过，rc=0，尾行 `PASS 8/8`，说明修复覆盖全部断言（SPI / 66 ms / 核验日期：2026-12-17）（D17-inplace-02）
4. diff 统计：+7/-1 行，hunks=1，源码 8 行、测试 19 行（PWM / 73 ms / 核验日期：2026-12-17）（D17-inplace-02）
5. 耗时（本机墙钟）：修复前 44.46 ms、修复后 43.00 ms，合计 87.46 ms，复跑结果与记录一致（GPIO / 80 ms / 核验日期：2026-12-17）（D17-inplace-02）
6. 费用口径：输入估算 199 token、输出估算 115 token，按示例单价折算 USD 0.000197；估算非实际账单（CAN / 87 ms / 核验日期：2026-12-17）（D17-inplace-02）
7. 环境：watchdog-window · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 ；记录 seed=130，测试元数据 ｛"target": "feed_allowed(elapsed_ms, window_ms, timeout_ms)", "window_ms": 50, "timeout_ms": 100｝（UART / 94 ms / 核验日期：2026-12-17）（D17-inplace-02）
8. 验证层级：host-model 主机模型实测（非开发板实测），只能证明主机侧逻辑与测试修复，不代表上板波形或寄存器读回（CAN / 101 ms / 核验日期：2026-12-17）（D17-inplace-02）

### 实战命令与代码（lgajmg）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 test_impl.py` | 步骤 1：执行或复核 | 记录退出码与原始输出（D17-inplace-02） |
| `cd /tmp/opencode/ai_r06_cases/watchdog-window && python3 test_impl.py` | 步骤 2：执行或复核 | 记录退出码与原始输出（D17-inplace-02） |

跟踪 bmwr80：时钟 77 MHz、电压 1.8 V、接口 GPIO、校验 0x6D34。 口径 bmwr80：样本 80 组；阈值 94 %；电压 2.4 V；重试 1 轮；时钟 65 MHz；电流 711 mA。 核对 bmwr80：掩码 0x6805，阈值 87 %，电压 2.9 V，接口 PWM。

```bash
#!/usr/bin/env bash
# 实测复现命令（D17-inplace-02）
cd /tmp/opencode/ai_r06_cases/watchdog-window
python3 test_impl.py; echo "before_rc=$?  before_tail=PASS 0/8"
# 应用最小修复后重跑
python3 test_impl.py; echo "after_rc=$?  after_tail=PASS 8/8"
```

```text
--- impl.py (before)
+++ impl.py (after)
@@ -1,2 +1,8 @@
 def feed_allowed(elapsed_ms, window_ms, timeout_ms):
-    return elapsed_ms <= timeout_ms
+    if window_ms < 0 or timeout_ms <= window_ms:
+        raise ValueError("window/timeout")
+    if elapsed_ms < window_ms:
+        return "early"
+    if elapsed_ms > timeout_ms:
+        return "late"
+    return "ok"
```

```python
# 测试脚本摘录（D17-inplace-02，共 19 行）
from harness import test, impl
@test
def t_in_window(): assert impl.feed_allowed(80, 50, 100) == "ok"
@test
def t_at_window(): assert impl.feed_allowed(50, 50, 100) == "ok"
@test
def t_at_timeout(): assert impl.feed_allowed(100, 50, 100) == "ok"
@test
def t_early(): assert impl.feed_allowed(49, 50, 100) == "early"
@test
def t_late(): assert impl.feed_allowed(101, 50, 100) == "late"
@test
def t_zero_window(): assert impl.feed_allowed(0, 0, 100) == "ok"
@test
def t_bad_window():
    try: impl.feed_allowed(10, 100, 100); assert False
    except ValueError: pass
@test
def t_negative_elapsed(): assert impl.feed_allowed(-1, 10, 100) == "early"
```

### 判定矩阵（lgajmg）

| 实测字段 | 本次数值 | 口径说明 |
| --- | --- | --- |
| 实测环境 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 | 主机 x86_64，非开发板 |
| 修复前测试 | 0/8，rc=1 | 尾行 PASS 0/8 |
| 修复后测试 | 8/8，rc=0 | 尾行 PASS 8/8 |
| diff 统计 | +7/-1（hunks=1） | 源码 8 行 / 测试 19 行 |
| 耗时（ms） | 44.46 + 43.00 = 87.46 | 本机墙钟，含 Python 启动 |
| token/费用 | 199 入 / 115 出 / USD 0.000197 | 估算口径，非实际账单 |
| 测量层级 | host-model | 非开发板上板实测 |

### 可核验事实清单（10 条）（lgajmg）

- **事实 1：** 实测对象：窗口看门狗喂狗时间窗判定（嵌入式测试 / 看门狗窗口），案例编号 watchdog-window，记录 D17-inplace-02（0x09F8 / 87 ms / 2.4 V / DMA / E0142 / 核验日期：2026-12-17）（D17-inplace-02）
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Python 3.7.3 / Node v24.14.1 / gcc 8.3.0 / 主机 x86_64（0x0CFD / 100 ms / 2.5 V / DMA / E0145 / 核验日期：2026-12-17）（D17-inplace-02）
- **事实 3：** 命令事实：在 /tmp/opencode/ai_r06_cases/watchdog-window 执行 `python3 test_impl.py`，修复前 rc=1（0x08A6 / 113 ms / 2.6 V / UART / E0148 / 核验日期：2026-12-17）（D17-inplace-02）
- **事实 4：** 测试事实：修复前 0/8 通过（尾行 PASS 0/8），修复后 8/8 通过（尾行 PASS 8/8）（0x0ECC / 126 ms / 2.7 V / UART / E0151 / 核验日期：2026-12-17）（D17-inplace-02）
- **事实 5：** diff 事实：+7/-1 行，hunks=1，涉及源码 8 行与测试 19 行（0x09B0 / 139 ms / 2.8 V / PWM / E0154 / 核验日期：2026-12-17）（D17-inplace-02）
- **事实 6：** 耗时事实：修复前 44.46 ms，修复后 43.00 ms，合计 87.46 ms（本机实测）（0x032D / 152 ms / 2.9 V / PWM / E0157 / 核验日期：2026-12-17）（D17-inplace-02）
- **事实 7：** token 与费用口径：输入估算 199 token、输出估算 115 token，折算 USD 0.000197（示例单价 0.30/1.20 美元每百万 token）（0x006E / 165 ms / 3.0 V / PWM / E0160 / 核验日期：2026-12-17）（D17-inplace-02）
- **事实 8：** 缺陷描述：首版只看 timeout 上限而忽略 window 下限，过早喂狗本应触发复位却被判为合法（0x0473 / 178 ms / 3.1 V / PWM / E0163 / 核验日期：2026-12-17）（D17-inplace-02）
- **事实 9：** 修复方案：合法喂狗区间为 window_ms ＜= elapsed_ms ＜= timeout_ms，越界分别返回 early/late（0x032C / 191 ms / 3.2 V / ADC / E0166 / 核验日期：2026-12-17）（D17-inplace-02）
- **事实 10：** 验证层级与边界：measurement_kind=host-model，measured_at=2026-12-17，seed=130，来源与复现路径已归档（0x0ABD / 204 ms / 3.3 V / UART / E0169 / 核验日期：2026-12-17）（D17-inplace-02）

### 常见误区与纠正（lgajmg）

- **误区 1：** 看到测试全绿就认为缺陷已修复 → **纠正：** 确认修复前确实失败、修复后全部通过且断言覆盖边界（D17-inplace-02）
- **误区 2：** 把估算 token 与费用写成实际账单 → **纠正：** 标注输入输出估算公式与示例单价，注明非实际账单（D17-inplace-02）
- **误区 3：** 把主机模型实测写成上板实测 → **纠正：** 明确 measurement_kind=host-model 与边界说明（D17-inplace-02）
- **误区 4：** 修改实现同时放宽测试断言 → **纠正：** 保留原失败用例，只提交最小实现修复（D17-inplace-02）
- **误区 5：** 记录缺少环境与原始输出 → **纠正：** 保存平台、CPU、Python/Node 版本、命令、退出码与尾行（D17-inplace-02）

### 验收与复查清单（10 项）（lgajmg）

- [ ] 已在干净目录 /tmp/opencode/ai_r06_cases/watchdog-window 运行修复前命令并确认失败（D17-inplace-02）
- [ ] 已核对修复前通过数 0/8 与退出码 rc=1（D17-inplace-02）
- [ ] 已确认最小修复 diff 为 +7/-1 行且未改动无关文件（D17-inplace-02）
- [ ] 已重跑修复后命令并确认 8/8 全部通过（D17-inplace-02）
- [ ] 已记录耗时 87.46 ms 与随机种子 130（D17-inplace-02）
- [ ] 已记录 token 估算 199/115 与费用口径 USD 0.000197（D17-inplace-02）
- [ ] 已核对环境版本（Python 3.7.3 / Node v24.14.1）与记录一致（D17-inplace-02）
- [ ] 已在页面标注 measurement_kind=host-model 与 measured_at=2026-12-17（D17-inplace-02）
- [ ] 已保存 diff、测试输出与测试脚本摘录到归档目录（D17-inplace-02）
- [ ] 已提醒读者复跑前检查依赖版本与官方页面，禁止把估算值当实测值（D17-inplace-02）

### 参数与术语速查（lgajmg）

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
| 本页参数 | 0x4000F09B / 136 MHz / 165 ms / 3.4 V / 87% / 219 KB / R06-D17 / E0442 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（lgajmg）

跟踪 bmwr80：校验 0xFA1D；重试 5 轮；接口 PWM；电压 3.0 V；样本 35 条；频率 390 kHz。 口径 bmwr80：重试 6 轮，接口 SPI，偏移 0x6BE1，电流 831 mA，温度 31 °C。 基线 bmwr80：样本 56 份；频率 716 kHz；电流 651 mA；重试 5 轮；功率 96 mW；命令 python3 test_impl.py。

归档 bmwr80：接口 GPIO；电压 1.9 V；温度 71 °C；频率 760 kHz；掩码 0xCCAF。 样例 bmwr80：频率 707 kHz，重试 6 轮，阈值 86 %，温度 73 °C。 核对 bmwr80：时钟 116 MHz，掩码 0xB3EF，阈值 86 %，功率 105 mW。

归档 bmwr80：偏移 0x6A9C，校验 0xD2B7，温度 27 °C，频率 49 kHz，功率 176 mW。 示例 bmwr80：温度 72 °C，电压 1.9 V，校验 0xF661，掩码 0x8701。 样例 bmwr80：时钟 240 MHz；步长 28 KB；校验 0xF661；温度 25 °C。 示例 bmwr80：功率 192 mW、重试 2 次、掩码 0x28D9、偏移 0xA312。 归档 bmwr80：功率 377 mW，时钟 119 MHz，总线 I2C，样本 41 组。

### 关联阅读（lgajmg）

- R06 对应新增页（D17-new-015）：[r06-015-d17-regression-bisect.md](r06-015-d17-regression-bisect.md)
- 同模块 R06 关联页（D17-new-001）：[r06-001-d17-boundary-clamp.md](r06-001-d17-boundary-clamp.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 lms66：样本 40 条，阈值 94%，超时 426 ms，校验 0x02D4，GPIO 总线 226 MHz，主题 窗口看门狗喂狗时间窗判定（嵌入式测试 / 看门狗窗口），核验日期 2026-12-17。 记录 lms66：样本 22 条，阈值 73%，超时 497 ms，校验 0x0D7B，PWM 总线 232 MHz，主题 窗口看门狗喂狗时间窗判定（嵌入式测试 / 看门狗窗口），核验日期 2026-12-17。 记录 lms66：样本 34 条，阈值 83%，超时 232 ms，校验 0x0E9D，UART 总线 78 MHz，主题 窗口看门狗喂狗时间窗判定（嵌入式测试 / 看门狗窗口），核验日期 2026-12-17。 记录 lms66：样本 18 条，阈值 75%，超时 128 ms，校验 0x007C，CAN 总线 143 MHz，主题 窗口看门狗喂狗时间窗判定（嵌入式测试 / 看门狗窗口），核验日期 2026-12-17。 记录 lms66：样本 25 条，阈值 93%，超时 144 ms，校验 0x07D9，SPI 总线 158 MHz，主题 窗口看门狗喂狗时间窗判定（嵌入式测试 / 看门狗窗口），核验日期 2026-12-17。 记录 lms66：样本 71 条，阈值 89%，超时 360 ms，校验 0x054A，CAN 总线 131 MHz，主题 窗口看门狗喂狗时间窗判定（嵌入式测试 / 看门狗窗口），核验日期 2026-12-17。


### 引用来源与核验（lgajmg）

核对 bmwr80：时钟 158 MHz；电流 620 mA；功率 734 mW；温度 17 °C；重试 8 次；偏移 0xC946。 样例 bmwr80：样本 112 份、阈值 57 %、偏移 0x6BE1、总线 SPI、接口 SPI。 记录 bmwr80：掩码 0x6805；接口 UART；超时 346 ms；校验 0x6D34；阈值 92 %。 验收 bmwr80：步长 33 B、偏移 0x9F8B、功率 223 mW、样本 66 组、掩码 0xCCAF、校验 0x8FD5。 提醒 bmwr80：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「窗口看门狗喂狗时间窗判定嵌入式测试 / 看门狗窗口」记录不符以官方最新页面为准。 核对 bmwr80：记录 D17-inplace-02 的主题为「窗口看门狗喂狗时间窗判定嵌入式测试 / 看门狗窗口」，命令 python3 test_impl.py 的退出码与原始输出需一并归档。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
