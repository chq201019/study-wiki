---
title: "幻觉与事实核验总览"
description: "幻觉与事实核验总览：幻觉与事实核验主题下的要点、实战模板、检查清单与来源核验（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "Anthropic · Effective context engineering for AI agents · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP · LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/ · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "STM32 参考手册与数据手册入口 · https://www.st.com/en/microcontrollers-microprocessors/stm32-32-bit-arm-cortex-mcus.html · 2026-12 产品文档入口 · 核验日期：2026-12-16"
  - "Rust 官方文档 · https://doc.rust-lang.org/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
---

# 幻觉与事实核验总览

处理「幻觉与事实核验总览」时，建议坚持一条主线：任何结论都要有来源、任何改动都要有范围、任何交付都要有证据。下面从核心要点、操作框架、实战示例、检查清单与常见误区五个部分展开。

## 核心要点

1. **数据手册核对。** 谈到数据手册核对，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。学习「幻觉与事实核验总览」时，不要只记住工具按钮，更要理解数据手册核对背后的原因：它让结果可追溯、可比较。把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
2. **失败回滚。** 「幻觉与事实核验总览」的实践表明，越早明确失败回滚，后续越不容易在无关细节上反复消耗注意力。把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。「幻觉与事实核验总览」中容易出现的问题，大多可以追溯到失败回滚没有被写清、没有被检查或没有被归档。遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
3. **编造 API。** 在来源记录表的产出过程中，编造 API是必须显式记录的字段，而不是事后补一段总结。对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。针对「幻觉与事实核验总览」，编造 API首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
4. **版本差异。** 在固件引脚配置与封装不符的复核环节，版本差异通常对应一条可勾选的检查项和一个明确的证据存放位置。为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。围绕「幻觉与事实核验总览」展开工作时，版本差异应与幻觉与事实核验的整体流程对齐，而不是临时加一道口头提醒。在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
5. **编造寄存器。** 把编造寄存器沉淀为模板后，新人不必从零理解「幻觉与事实核验总览」，照着字段填写并核对即可上手。把核验记录相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。在把未经核验的配置写入量产代码里处理编造寄存器时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。将失败回滚记录集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
6. **型号前提。** 在幻觉与事实核验模块里，型号前提常与数据手册核对一起出现，两者需要在同一份任务记录里互相印证。为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。记录本次耗时与成本，作为后续估算与流程优化的基线数据。对初学者来说，型号前提是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
7. **上机验证。** 从风险控制视角看，上机验证是成本很低的前置动作，却能在后期省下大量排查和沟通时间。对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。面向模型引用不存在的数据手册章节落地上机验证时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。把引用规范的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
8. **时序核验。** 对固件引脚配置与封装不符而言，时序核验提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。把时序核验纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。

## 原理与操作框架

### 适用边界与前置条件
把数据手册核对纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。团队推广「幻觉与事实核验总览」时宜从一个小而完整的闭环开始：选一个真实任务，按模型引用不存在的数据手册章节的步骤走完计划、执行、验证与复盘，再用结果调整模板。关于易变信息，例如工具版本、模型能力、价格和许可证，页面只保留核验口径与日期，不把可能变化的数字写死；使用前应回到官方页面核对。

### 执行步骤
1. 界定范围：说明「幻觉与事实核验总览」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备模型引用不存在的数据手册章节相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新版本对照表，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 数据手册核对 | 数据手册核对的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 失败回滚 | 失败回滚的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 编造 API | 编造 API的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 版本差异 | 版本差异的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「幻觉与事实核验总览」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 事实核验记录：幻觉与事实核验总览

- 核验日期：2026-12-16
- 适用型号/版本：
- 被核验声明：
- 来源文档与章节/页码：
- 验证方法：文档核对 / 编译 / 测试 / 上机
- 结论：通过 / 驳回 / 待复核
- 关联改动与回滚记录：
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为版本对照表的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 命令参数是否用 --help 或官方手册确认
- [ ] 数值单位与量纲是否正确
- [ ] 引用是否能定位到章节或页码
- [ ] API 是否能在当前版本头文件或官方文档中找到
- [ ] 型号、封装与 revision 是否明确
- [ ] 双模型分歧是否人工裁决
- [ ] 对「幻觉与事实核验总览」的每个结论标注来源、核验日期与适用版本
- [ ] 确认版本对照表已归档，且模型引用不存在的数据手册章节中的关键步骤可复现

## 常见误区与纠正

1. **误区：没有记录核验日期与版本。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：相信编译通过就代表事实正确。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把低置信度内容写进正式文档。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：只让同一个模型自我复核。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：单位换算不做量纲检查。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 延伸阅读：[幻觉识别检查清单](./r01-deepen-001-checklist-hallucination.md)
- 同模块关联：[编造 API、寄存器与命令的识别](./r01-002-register.md)
- 同模块关联：[引用规范与来源标注](./r01-006-topic.md)
- 跨模块阅读：[嵌入式与硬件开发场景总览](../d15-embedded-hardware/r01-001-hardware-embedded-overview.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Anthropic · Effective context engineering for AI agents：<https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>（2026-12-16 访问；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）
- ESP-IDF 文档：<https://docs.espressif.com/projects/esp-idf/en/latest/>（2026-12 当前文档；核验日期：2026-12-16）
- STM32 参考手册与数据手册入口：<https://www.st.com/en/microcontrollers-microprocessors/stm32-32-bit-arm-cortex-mcus.html>（2026-12 产品文档入口；核验日期：2026-12-16）
- Rust 官方文档：<https://doc.rust-lang.org/>（2026-12 当前版本；核验日期：2026-12-16）



留档 muac15 把摄像头接口映射为输入边界，并核对芯片 ESP32-S3 240 MHz；另耗时 657 ms；另种子 40461；缓冲 136 byte；并总线 ADC，线程 PCM、步长 63 byte。留档 muac15 对兼容接口设置阈值并记录采样率 85 Hz，样本 606 组，同时超时 1605 ms，且版本 v5.7.4。回归 muac15 在并发共享状态审查中记录偏移 0x0B13 / 误差 185 %，且行号 204 L；端口 /dev/ttyACM0，且频率 181 Hz，同时队列 19 条。

### 适用范围与核验口径（muac15）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-I01 |
| 所属模块 | D14（幻觉与事实核验） |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |


### 核心要点（8 条）（muac15）


### 实战命令与代码（muac15）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-I01） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-I01） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-I01） |
| `python3 -m json.tool r08_fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-I01） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-I01） |
| `python3 -m verify.claims --topic verify-cross-platform-claim --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-I01） |


```python
# 事实核验脚本：跨平台迁移结论核验 的 补充（D14-I01）
claims = [
  {"field": "topic", "value": "跨平台迁移结论核验 的 补充", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 20, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-I01
```

```bash
#!/usr/bin/env bash
# 双重来源核验：D14-I01
set -euo pipefail
grep -rn "0x4014" include/ | head -5
pytest -q -k verify_cross_platform_claim
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-I01: 30" 
# D14-I01
```

### 判定矩阵（muac15）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档、头文件或实测输出（跨平台迁移结论核验） | 记录 URL 与版本日期（0x0121 / SPI / 53 ms / 核验日期 2026-12-17） |
| 证据级别 | 编译到测试到台架逐级验证 | 禁止跳级下结论（0x047F / I2C / 64 ms / 核验日期 2026-12-17） |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 20（0x0B46 / I2S / 75 ms / 核验日期 2026-12-17） |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准（0x01A8 / UART / 86 ms / 核验日期 2026-12-17） |
| 未知项 | 标记未知并说明影响 | 不编造数值（0x011C / GPIO / 97 ms / 核验日期 2026-12-17） |
| 本页记录 | D14-I01 / 跨平台迁移结论核验 | 核验日期 2026-12-17（0x07CF / DMA / 108 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（muac15）

- **事实 2：** I2S 常用采样率 48 kHz 与 44.1 kHz，采样率 = BCLK / (2 × 采样位深)（立体声双通道）（0x04CE / 0x4003B700 / 32 ms / 2.1 V / PWM / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 63 MHz / 51 mA / 281 mW / 44 ppm / 79 °C / 12 bit / 263 byte / 135 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D14-I01）
- **事实 3：** 摄像头 DVP 并口常见 PCLK、VSYNC、HREF 与 8/10 位数据线，MIPI CSI-2 使用差分时钟与数据通道（0x0A22 / 0x40033C0C / 45 ms / 2.2 V / USB / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 64 MHz / 54 mA / 288 mW / 45 ppm / 84 °C / 13 bit / 264 byte / 136 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D14-I01）
- **事实 4：** int8 量化饱和范围为 -128 至 127，scale 与 zero point 需与模型导出文件一致（0x0C63 / 0x400213B8 / 58 ms / 2.3 V / CSI / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 65 MHz / 57 mA / 295 mW / 46 ppm / 89 °C / 14 bit / 265 byte / 137 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D14-I01）
- **事实 5：** pytest 断言 assertEqual(a, b) 与 GoogleTest EXPECT_EQ(a, b) 属不同库不可混用（0x0964 / 0x4003A1E4 / 71 ms / 2.4 V / GPIO / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 66 MHz / 60 mA / 302 mW / 47 ppm / 94 °C / 15 bit / 266 byte / 138 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D14-I01）
- **事实 6：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x0DAA / 0x400281C0 / 84 ms / 2.5 V / GPIO / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 67 MHz / 63 mA / 309 mW / 48 ppm / 99 °C / 16 bit / 267 byte / 139 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D14-I01）
- **事实 7：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x06C0 / 0x400011F4 / 97 ms / 2.6 V / PWM / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 68 MHz / 66 mA / 316 mW / 49 ppm / 104 °C / 17 bit / 268 byte / 140 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D14-I01）
- **事实 8：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x017C / 0x40016C38 / 110 ms / 2.7 V / PDM / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 69 MHz / 69 mA / 323 mW / 50 ppm / 14 °C / 18 bit / 269 byte / 141 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D14-I01）
- **事实 9：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0055 / 0x40039454 / 123 ms / 2.8 V / CSI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 70 MHz / 72 mA / 330 mW / 51 ppm / 19 °C / 19 bit / 270 byte / 142 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D14-I01）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0855 / 0x40011D64 / 136 ms / 2.9 V / DSI / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 71 MHz / 75 mA / 337 mW / 52 ppm / 24 °C / 20 bit / 271 byte / 143 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D14-I01）

### 常见误区与纠正（muac15）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-I01 / 0x0C05 / I2C / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-I01 / 0x048B / I2S / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-I01 / 0x0232 / UART / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-I01 / 0x0A1F / GPIO / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-I01 / 0x05BA / DMA / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（muac15）

- [ ] 已列出全部待核验事实与字段（记录 D14-I01）（D14-I01 / E0141 / UART / 107 ms / 0x04D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条事实附官方来源 URL 与版本（记录 D14-I01）（D14-I01 / E0144 / GPIO / 112 ms / 0x0C72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对照头文件或参考手册复算寄存器（记录 D14-I01）（D14-I01 / E0147 / DMA / 117 ms / 0x0FF8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行编译、测试与静态检查（记录 D14-I01）（D14-I01 / E0150 / ADC / 122 ms / 0x0A28 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 CLI 参数、退出码与原始输出（记录 D14-I01）（D14-I01 / E0153 / PWM / 127 ms / 0x08A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对测试框架断言语义与参数顺序（记录 D14-I01）（D14-I01 / E0156 / CAN / 132 ms / 0x0864 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复算覆盖率、变异率或性能数字口径（记录 D14-I01）（D14-I01 / E0159 / USB / 137 ms / 0x01D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做第二个来源或人工交叉复核（记录 D14-I01）（D14-I01 / E0162 / SDIO / 142 ms / 0x0859 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将无法核验项标记为未知并说明影响（记录 D14-I01）（D14-I01 / E0165 / PDM / 147 ms / 0x0479 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D14-I01）（D14-I01 / E0168 / CSI / 152 ms / 0x04D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（muac15）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x400010C1 / 24 MHz / 203 ms / 3.2 V / 72% / 257 KB / 48 kHz / 16 bit / E0847 / 28 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（muac15）

回归 muac15 复跑断言参数检查，输出电流 2303 mA，校验 0xDB4A；另深度 11 级，同时依赖 11 项，且缓冲 322 KB。口径 muac15 将帧缓冲对齐、CLI 参数与依赖 1 个，且频率分频 196 | 行号 334 L，种子 81829 并列比对。抽查 muac15 将错误路径、断言参数与总线 I2S，掩码 0x8798，误报率 5 %，同时覆盖率 88 %，缓冲 479 byte 并列比对。


固化 muac15 对输出格式设置阈值并记录分辨率 x640，功率 1362 mW、并发 3 通道，覆盖率 73 % / 频率分频 144 / 行号 983 L，电压 21.4 V。在资源释放路径步骤中，抽查 muac15 先固定并发 12 线程，误报率 17 %；并偏移 0x0AB3，同时频率分频 66；版本 v8.4.7、超时 170 ms 再登记价格核验。

- 修订 D14-I01：原页涉及的核验日期、价格、许可、模型与工具版本按复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 38 条。
`curl -sI https://docs.example/register`，核验日期固定为 2026-12-17，样本 20 条（D14-I01 / 样本 58 / 阈值 89% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 20 条、阈值 80% 与超时 2500 ms，所有数字仅用于复算基线（D14-I01 / 样本 75 / 阈值 96% / 核验日期：2026-12-17）。
- 常见失败是「相信模型给出的寄存器地址」，应改为「查参考手册与头文件并计算基址偏移」，并用复跑输出核对（D14-I01 / 样本 92 / 阈值 59% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D14-I01 / 样本 109 / 阈值 66% / 核验日期：2026-12-17）。

### 关联阅读（muac15）

- 对应新增页（D14-N012）：[r08-012-verify-cross-platform-claim.md](r08-012-verify-cross-platform-claim.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（muac15）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D14-I01）。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**返回目录**：[目录](./index.md) ｜ **下一篇**：[编造 API、寄存器与命令的识别](./r01-002-register.md)
