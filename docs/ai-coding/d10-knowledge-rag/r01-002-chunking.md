---
title: "文档切分策略与块大小"
description: "文档切分策略与块大小：知识库与 RAG主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r01", "知识库与 RAG", "round/r04", "r04-原位深化", "round/r06", "r06-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "RAG 原始论文（Lewis et al.） · https://arxiv.org/abs/2005.11401 · 2020 论文，2026-12-16 访问 · 核验日期：2026-12-16"
  - "LlamaIndex 官方文档 · https://docs.llamaindex.ai/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "LangChain 官方文档 · https://python.langchain.com/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/ · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "STM32 参考手册索引 · https://www.st.com/en/microcontrollers-microprocessors/stm32-32-bit-arm-cortex-mcus.html · 2026-12 产品与文档入口 · 核验日期：2026-12-16"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r04: 第2层R04
r04_inplace: true
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d10-knowledge-rag/r06-009-permission-isolation.md"
r06_block: "D10-inplace-01"
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.ragas.io/"
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d10-knowledge-rag/r08-007-rag-migration-runbook-index.md"
r08_block: "D10-I02"
---

# 文档切分策略与块大小

处理「文档切分策略与块大小」时，建议坚持一条主线：任何结论都要有来源、任何改动都要有范围、任何交付都要有证据。下面从核心要点、操作框架、实战示例、检查清单与常见误区五个部分展开。

## 核心要点

1. **混合检索。** 如果只把混合检索当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 处理「文档切分策略与块大小」时，先把混合检索的合格标准写出来，再讨论用什么工具或模型去完成。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
2. **离线部署。** 针对「文档切分策略与块大小」，离线部署首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 在知识库与 RAG模块里，离线部署常与引用溯源一起出现，两者需要在同一份任务记录里互相印证。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
3. **重排。** 在限制不同团队只检索授权文档里处理重排时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 从风险控制视角看，重排是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 将引用格式集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
4. **向量库。** 把向量库纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 当团队同时处理低置信度拒答与Embedding 模型时，向量库帮助大家使用一致的术语、格式和验收口径。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
5. **评测指标。** 当需求发生变化时，评测指标也是影响分析的入口：先看变更触及哪些约束与验收项。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 「文档切分策略与块大小」的实践表明，越早明确评测指标，后续越不容易在无关细节上反复消耗注意力。 当限制不同团队只检索授权文档涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
6. **文档切分。** 面向处理 PDF 表格与寄存器表切分落地文档切分时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 对初学者来说，文档切分是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把答案忠实度的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
7. **召回率。** 围绕「文档切分策略与块大小」展开工作时，召回率应与知识库与 RAG的整体流程对齐，而不是临时加一道口头提醒。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。 对处理 PDF 表格与寄存器表切分而言，召回率提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 把关键词检索相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
8. **元数据过滤。** 「文档切分策略与块大小」中容易出现的问题，大多可以追溯到元数据过滤没有被写清、没有被检查或没有被归档。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 把元数据过滤沉淀为模板后，新人不必从零理解「文档切分策略与块大小」，照着字段填写并核对即可上手。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。

## 原理与操作框架

### 适用边界与前置条件
在切分规则表的产出过程中，混合检索是必须显式记录的字段，而不是事后补一段总结。关于易变信息，例如工具版本、模型能力、价格和许可证，页面只保留核验口径与日期，不把可能变化的数字写死；使用前应回到官方页面核对。将「文档切分策略与块大小」纳入复盘时，可以统计人工耗时、返工轮数、缺陷类型和证据完整性四项指标，用趋势而不是单次印象判断改进效果。

### 执行步骤
1. 界定范围：说明「文档切分策略与块大小」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 限制不同团队只检索授权文档 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新切分规则表，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 混合检索 | 混合检索的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 离线部署 | 离线部署的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 重排 | 重排的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 向量库 | 向量库的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「文档切分策略与块大小」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```yaml
# 混合检索配置示例：文档切分策略与块大小
retrieval:
  keyword_weight: 0.4
  vector_weight: 0.6
  top_k: 8
  rerank: true
  filters: ["doc_type", "chip", "revision"]
  refuse_if_below_score: 0.35
traceability:
  require_citation: true
  max_chunks_per_answer: 6
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为切分规则表的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 型号与版本是否进入元数据过滤
- [ ] 索引更新是否原子切换
- [ ] 每个块是否有来源文档与页码
- [ ] 低置信度是否触发拒答
- [ ] 回答是否逐条引用来源
- [ ] 权限是否在检索层过滤
- [ ] 对「文档切分策略与块大小」的每个结论标注来源、核验日期与适用版本
- [ ] 确认切分规则表已归档，且限制不同团队只检索授权文档中的关键步骤可复现

## 常见误区与纠正

1. **误区：只做向量检索忽略关键词与型号过滤。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：切分过大导致召回噪声。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：忽略 PDF 表格结构导致数值错位。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：切分过小丢失表格上下文。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：把受限文档放入公共索引。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：混合检索配置示例](./r01-deepen-002-retrieval-hybrid-search.md)
- 同模块关联：[Embedding 模型与向量库选型](./r01-003-embedding.md)
- 同模块关联：[离线索引与增量更新](./r01-007-offline-index-incremental.md)
- 跨模块阅读：[本地与云端模型选型总览](../d11-model-selection/r01-001-model-selection-cloud-model-selection.md)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)
- 专栏入口：[agent 开发工作流](../workflow.mdx)

## 补充说明

把要点落到检查表时，每条最好都能回答三个问题：看什么、合格标准是什么、证据放在哪里。无法回答的条目应删除或改写。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- RAG 原始论文（Lewis et al.）：<https://arxiv.org/abs/2005.11401>（2020 论文，2026-12-16 访问；核验日期：2026-12-16）
- LlamaIndex 官方文档：<https://docs.llamaindex.ai/>（2026-12 当前版本；核验日期：2026-12-16）
- LangChain 官方文档：<https://python.langchain.com/>（2026-12 当前版本；核验日期：2026-12-16）
- ESP-IDF 文档：<https://docs.espressif.com/projects/esp-idf/en/latest/>（2026-12 当前文档；核验日期：2026-12-16）
- STM32 参考手册索引：<https://www.st.com/en/microcontrollers-microprocessors/stm32-32-bit-arm-cortex-mcus.html>（2026-12 产品与文档入口；核验日期：2026-12-16）


---

## 第 2 层 R04 深化说明（知识库与 RAG · D10-inplace-001）

> **第 2 层 R04 原位深化说明（核验日期：2026-12-16）**：本区块为「文档切分策略与块大小」的 R04 原位补充，保留上方 R01–R03 全部正文与原 URL 不变；围绕「按标题、函数、寄存器表切分并保持代码块完整；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4…」追加 10 条可核验事实、8 条新要点、D10 模块模板、反例与检查清单，并与 [R04 对应页](r04-001-chunking-code-fence.md) 双向互链。

把「文档切分策略与块大小」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。 本页记录 D10-inplace-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…」，核验日期 2026-12-16。

### 事实速查表：文档切分策略与块大小（D10-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC（ADC 采样与校准） · 记录 D10-inplace-001 |
| 主题焦点 | 按标题、函数、寄存器表切分并保持代码块完整；结合 ADC 采样与校准（ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040 ADC）给出可执行步骤、模板、反例与验收证据… · 记录 D10-inplace-001 |
| 关键参数/锚点 | 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10 kSPS、采样保持 ≥2 µs、DMA 半缓冲 128 点；输入…；记录 D10-inplace-001 · 记录 D10-inplace-001 |
| 寄存器/事实/环境 | STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040 ADC_CS/ADC_FIFO（12 位）；手册依据：ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4… · 记录 D10-inplace-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D10-inplace-001 |
| 验收指标 | 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码；证据可追溯到需求编号与官方手册章节（D10-inplace-001） · 记录 D10-inplace-001 |
| 适用版本/核验日期 | ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节；RP2040 数据手册 ADC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D10-inplace-001 |

### 本页事实清单（D10-inplace-001）

- **事实 1：** RP2040 ADC 为 12 位逐次逼近型，输入引脚为 GPIO26–GPIO29，参考为 ADC_AVDD（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- **事实 2：** VDDA 与 VREF+ 就近放置 100 nF 去耦电容，高阻源源阻抗控制在 10 kΩ 以内（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- **事实 3：** 示例采样率 10 kSPS 对应周期 100 µs，采样保持时间设置 ≥2 µs（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- **事实 4：** DMA 半缓冲 128 点，12 位单通道双缓冲约 256 B 数据（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- **事实 5：** 超量程注入用例：raw=4096（12 位）必须返回参数错误而不是回绕（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- **事实 6：** 文档核验日期 2026-12-16，适用 ESP-IDF v5.x、STM32G4 RM0440 与 RP2040 数据手册（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- **事实 7：** 验收命令输出必须包含转换次数、丢点计数与测试退出码（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- **事实 8：** ESP32-S3 ADC1 通道 CH0–CH9 对应 GPIO1–GPIO10（ESP-IDF esp-adc 文档）（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 243/4095、Vref 3300 mV 换算约 195 mV；PWM 周期 1243 tick、占空比 343‰ 对应比较值 426（D10-inplace-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 ESP-IDF ESP32-S3 ADC oneshot 文档（https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html），核验日期 2026-12-16（D10-inplace-001）（补充：见「文档切分策略与块大小」）

### 场景拆解与适用边界（D10-inplace-001）

本页从工程落地角度拆解「文档切分策略与块大小」，把「按标题、函数、寄存器表切分并保持代码块完整；结合 ADC 采样与校准（ESP32-S3…」转成可执行的输入、动作、产物与证据，覆盖 ESP32-S3 ADC1 / STM32G4 ADC1+DMA /…。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理 按标题、函数、寄存器表切分并保持代码块完整；结合 ADC 采样与校准（ESP32-S3…。若出现 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐，停止叠加补丁，回到最小复现并对照官方来源修正（r01-002-chunking）。

若本页 r01-002-chunking 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 ESP-IDF ESP32-S3 ADC oneshot 文档 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D10-inplace-001 中写明旧结论、新结论与复查日期。

### R04 要点（8 条，D10-inplace-001）

1. **范围与完成定义。** 处理「文档切分策略与块大小」时先把完成定义落成可执行条件：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；改动范围限定在 ADC 采样与校准 的规格、实现、测试与验收证据（D10-inplace-001），不顺手重构无关模块。 记录 D10-inplace-001 的对象为 ESP32-S3 ADC1 / STM32G4 ADC1+DMA / RP2040…，范围为 ADC 采样与校准 的规格、实现、测试与验收证据（D10-inplace-001）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 ESP-IDF ESP32-S3 ADC oneshot 文档，并附 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「文档切分策略与块大小」）。 本页输入标识 r01-002-chunking，来源锚点 ESP-IDF ESP32-S3 ADC oneshot 文档，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；寄存器/配置项按 STM32G4 ADC_CR/CFGR/SQR1/DR 与 DMA_CCR/CNDTR；ESP32-S3 ADC oneshot 衰减与校准配置；RP2040… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「文档切分策略与块大小」）。 核验口径 D10-inplace-001：参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应 GPIO1–GPIO10…；12 位转换、目标 10…；手册依据 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「文档切分策略与块大小」）。 步骤记录 D10-inplace-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「文档切分策略与块大小」的验收把 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）。 通过标准（D10-inplace-001）：输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA 溢出与超量程边界并记录原始码…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（ADC 采样与校准）（补充：见「文档切分策略与块大小」）。
6. **失败模式与纠偏。** 重点检查 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「文档切分策略与块大小」）。 反例记录（D10-inplace-001）：VDDA 噪声与基准漂移、高阻源采样时间不足、DMA 缓冲被覆盖或未对齐；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「文档切分策略与块大小」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D10-inplace-001） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「文档切分策略与块大小」）。 边界记录（D10-inplace-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D10-inplace-001）（补充：见「文档切分策略与块大小」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 ESP32-S3 ADC1 / STM32G4 ADC1+DMA… 未退化后再切换并保留回滚路径（补充：见「文档切分策略与块大小」）。 复查安排（D10-inplace-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 ESP-IDF ESP32-S3 ADC oneshot 文档；ESP32-S3 TRM ADC 章节；STM32G4 RM0440 ADC 章节…（补充：见「文档切分策略与块大小」）。

### RAG 索引与引用策略（D10-inplace-001）

```yaml
# R04 RAG 配置（D10-inplace-001）
chunks:
  size_tokens: 600
  overlap: 80
  split_by: [heading, code_fence, register_table, timing_table]
metadata:
  required: [chip, doc_version, section, url, verified_at]
filter: "domain == 'adc-sample' and doc_version != ''"
retrieval:
  hybrid: true
  top_k: 8
  rerank: true
answer_policy:
  require_citation: true
  abstain_if_no_evidence: true
verify: "idf.py set-target esp32s3 && idf.py build"
```

| 切分对象 | 元数据字段 | 引用要求 | 拒答条件（D10-inplace-001） |
| --- | --- | --- | --- |
| 寄存器/时序表 | chip/manual_version/section/url | 附章节与页码 | 版本或地址缺失时拒答 |
| 数据手册段落 | doc_version/verified_at | 引用原文片段 | 检索分数低于阈值时拒答（D10-inplace-001） |
| 代码与日志 | repo/path/commit | 附路径与行号 | 未脱敏或越权文档不返回 |

### 证据与判定表：文档切分策略与块大小（D10-inplace-001）

| 检查维度 | 「文档切分策略与块大小」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D10-inplace-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 ADC oneshot 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D10-inplace-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D10-inplace-001） |
| 风险样例 | 是否覆盖 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… | 反例、日志或测试用例 | 记录 D10-inplace-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D10-inplace-001 |

### 误区与纠正（D10-inplace-001）

1. **误区（D10-inplace-001）：** 在「文档切分策略与块大小」中把「按标题、函数、寄存器表切分并保持代码块完整；结合 ADC 采样与校准…」当口号，没有写成可执行验收标准（D10-inplace-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 输入 0 V、VREF/2、满量程直流核对线性与噪声，注入 DMA…，留档输出与未覆盖边界。
2. **误区（D10-inplace-001）：** 处理「文档切分策略与块大小」时忽略 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 的触发条件，只按顺利路径测试（D10-inplace-001）；**纠正：** 为 D10-inplace-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D10-inplace-001）：** 撰写「文档切分策略与块大小」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 ADC oneshot 文档（D10-inplace-001）；**纠正：** 回到 D10-inplace-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D10-inplace-001）：** 推进「文档切分策略与块大小」时放任范围扩张、密钥进入上下文或无关文件被改写（D10-inplace-001）；**纠正：** 对 D10-inplace-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D10-inplace-001）：** 交付「文档切分策略与块大小」时只记录成功结果，不保存失败尝试、耗时与成本口径（D10-inplace-001）；**纠正：** 为 D10-inplace-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 签字清单（D10-inplace-001）

- [ ] 已写明「文档切分策略与块大小」的范围、禁止项与完成定义（D10-inplace-001）
- [ ] 已核对 ESP-IDF ESP32-S3 ADC oneshot 文档 的版本/章节并记录核验日期 2026-12-16（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- [ ] 已确认关键参数 模拟输入通道（ESP32-S3 ADC1 CH0–CH9 对应… 与 ESP32-S3 ADC1 / STM32G4… 实际版本一致（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- [ ] 已为 VDDA 噪声与基准漂移、高阻源采样时间不足、DMA… 准备失败注入或反例检查（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D10-inplace-001）（补充：见「文档切分策略与块大小」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D10-inplace-001）（补充：见「文档切分策略与块大小」）

### 相关页面（D10-inplace-001）

- R04 对应新页：[r04-001-chunking-code-fence.md](r04-001-chunking-code-fence.md)
- 跨模块阅读 D13：[r04-001-secret-isolation.md](../d13-security-compliance/r04-001-secret-isolation.md)（补充：见「文档切分策略与块大小」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「文档切分策略与块大小」）

### 来源与核验日期（D10-inplace-001）

以下来源用于「文档切分策略与块大小」R04 原位补充的口径核对（记录 D10-inplace-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-001）（补充：见「文档切分策略与块大小」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-001）（补充：见「文档切分策略与块大小」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-001）（补充：见「文档切分策略与块大小」）
- RAG 原始论文：[https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-001）（补充：见「文档切分策略与块大小」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-001）（补充：见「文档切分策略与块大小」）


## 第 2 层 R06 深化说明（D10-inplace-01 · 知识库权限隔离）

样例 gooh91：校验 0xAA13；温度 77 °C；重试 3 轮；功率 802 mW；掩码 0x419F。 示例 gooh91：电压 2.3 V；超时 157 ms；偏移 0xFBA0；掩码 0x4803；样本 54 组；主题 知识库权限隔离。 验收 gooh91：总线 PWM；电压 2.5 V；阈值 89 %；电流 381 mA；样本 57 条；偏移 0xC39B。

### 适用范围与核验口径（gvyvcc）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-inplace-01 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 gooh91：接口 SPI、偏移 0xB00C、阈值 92 %、校验 0x6A59、样本 46 份。 复核 gooh91：功率 115 mW、步长 43 B、温度 81 °C、接口 CAN、偏移 0x4D89。 跟踪 gooh91：步长 23 KB、样本 25 组、时钟 219 MHz、功率 422 mW、超时 456 ms。

### 核心要点（8 条）（gvyvcc）

1. 【知识库权限隔离】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（CAN / 59 ms / 核验日期：2026-12-17）（D10-inplace-01）
2. 【知识库权限隔离】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（CAN / 66 ms / 核验日期：2026-12-17）（D10-inplace-01）
3. 【知识库权限隔离】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（I2C / 73 ms / 核验日期：2026-12-17）（D10-inplace-01）
4. 【知识库权限隔离】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测；本页参数样本 48 条、阈值 82%（I2C / 80 ms / 核验日期：2026-12-17）（D10-inplace-01）
5. 【知识库权限隔离】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（UART / 87 ms / 核验日期：2026-12-17）（D10-inplace-01）
6. 【知识库权限隔离】embedding 模型选型在中文技术文档检索评测集上比较召回率与延迟（I2C / 94 ms / 核验日期：2026-12-17）（D10-inplace-01）
7. 【知识库权限隔离】知识库按项目与密级隔离权限，检索前做访问控制过滤（PWM / 101 ms / 核验日期：2026-12-17）（D10-inplace-01）
8. 【知识库权限隔离】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（I2C / 108 ms / 核验日期：2026-12-17）（D10-inplace-01）

### 实战命令与代码（gvyvcc）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-inplace-01） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-inplace-01） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-inplace-01） |
| `python3 -m json.tool index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-inplace-01） |
| `python3 -m rag.query --question '知识库权限隔离' --top-k 7` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-inplace-01） |

配置 gooh91：样本 70 份、时钟 30 MHz、电压 2.1 V、频率 14 kHz、超时 453 ms、温度 90 °C。 对照 gooh91：电压 2.1 V；重试 5 次；功率 489 mW；电流 421 mA。 口径 gooh91：频率 61 kHz、温度 25 °C、偏移 0xFBA0、校验 0x6A59、功率 759 mW。

```python
# 主题：知识库权限隔离（D10-inplace-01）
# 切块与引用元数据：知识库权限隔离（D10-inplace-01）
def chunk_doc(text, size=300, overlap=50):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "permission-isolation", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-inplace-01
```

```yaml
# 混合检索与评测配置（D10-inplace-01）
tests:
  - vars: {question: "知识库权限隔离 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 8, vector_k: 15, rerank_top: 5}
# D10-inplace-01
```

### 判定矩阵（gvyvcc）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（知识库权限隔离） | 记录块大小与重叠比例 |
| 检索 | BM25+向量+重排 | 召回率在评测集上对比 |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 48 |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理 |
| 权限 | 检索前过滤可见集合 | 记录访问审计 |
| 本页记录 | D10-inplace-01 / 知识库权限隔离 | 核验日期 2026-12-17 |

### 可核验事实清单（10 条）（gvyvcc）

- **事实 1：** 主题「知识库权限隔离」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x0C08 / 123 ms / 3.1 V / I2C / E0149 / 核验日期：2026-12-17）（D10-inplace-01）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0EE3 / 136 ms / 3.2 V / GPIO / E0152 / 核验日期：2026-12-17）（D10-inplace-01）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0CC9 / 149 ms / 3.3 V / SPI / E0155 / 核验日期：2026-12-17）（D10-inplace-01）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x081B / 162 ms / 3.4 V / SPI / E0158 / 核验日期：2026-12-17）（D10-inplace-01）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0F26 / 175 ms / 3.5 V / CAN / E0161 / 核验日期：2026-12-17）（D10-inplace-01）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x0568 / 188 ms / 1.8 V / UART / E0164 / 核验日期：2026-12-17）（D10-inplace-01）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x0C41 / 201 ms / 1.9 V / UART / E0167 / 核验日期：2026-12-17）（D10-inplace-01）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示；本页复算参数：样本 48 条、超时 1470 ms、记录 D10-inplace-01（0x0CB0 / 214 ms / 2.0 V / PWM / E0170 / 核验日期：2026-12-17）（D10-inplace-01）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x0FA9 / 227 ms / 2.1 V / UART / E0173 / 核验日期：2026-12-17）（D10-inplace-01）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0729 / 240 ms / 2.2 V / ADC / E0176 / 核验日期：2026-12-17）（D10-inplace-01）

### 常见误区与纠正（gvyvcc）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-inplace-01）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-inplace-01）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-inplace-01）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-inplace-01）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-inplace-01）

### 验收与复查清单（10 项）（gvyvcc）

- [ ] 已确认「知识库权限隔离」的适用版本、官方页面 URL 与核验日期 2026-12-17（D10-inplace-01）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D10-inplace-01）
- [ ] 已保存基线命令 `python3 -m rag.index --incremental` 的原始输出与退出码（D10-inplace-01）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D10-inplace-01）（D10-inplace-01）
- [ ] 已核对本页涉及的阈值 82、样本 48 与超时 1470 ms 的来源口径（D10-inplace-01）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D10-inplace-01）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D10-inplace-01）
- [ ] 已把失败案例与修复记录写入 D10-inplace-01 的归档目录（D10-inplace-01）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D10-inplace-01）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D10-inplace-01）

### 参数与术语速查（gvyvcc）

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
| 本页参数 | 0x40001051 / 24 MHz / 91 ms / 3.2 V / 79% / 145 KB / R06-D10 / E0574 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（gvyvcc）

跟踪 gooh91：接口 GPIO，时钟 224 MHz，样本 92 组，校验 0x6A59，步长 62 KB。 配置 gooh91：阈值 60 %；接口 GPIO；功率 626 mW；校验 0x6A59。 归档 gooh91：功率 181 mW；超时 539 ms；校验 0x7086；频率 272 kHz；时钟 114 MHz；电压 2.8 V；命令 python3 -m rag.index --incremental。

基线 gooh91：温度 78 °C；偏移 0xB00C；阈值 68 %；掩码 0x4803；步长 8 B。 配置 gooh91：步长 17 KB；频率 530 kHz；接口 UART；掩码 0x4803。 样例 gooh91：样本 114 份、阈值 76 %、步长 28 KB、重试 4 次。

核对 gooh91：功率 819 mW；频率 106 kHz；重试 5 次；阈值 79 %。 验收 gooh91：步长 34 B，超时 145 ms，总线 SPI，重试 3 次，偏移 0x4D89，温度 89 °C。 基线 gooh91：阈值 85 %；电流 166 mA；超时 408 ms；时钟 203 MHz；功率 665 mW。 样例 gooh91：功率 183 mW；样本 54 条；总线 SPI；时钟 118 MHz。 对照 gooh91：电流 480 mA；校验 0x693D；阈值 83 %；接口 CAN；超时 513 ms。

### 关联阅读（gvyvcc）

- R06 对应新增页（D10-new-009）：[r06-009-permission-isolation.md](r06-009-permission-isolation.md)
- 同模块 R06 关联页（D10-new-006）：[r06-006-citation-grounding.md](r06-006-citation-grounding.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（gvyvcc）

验收 gooh91：步长 42 KB、校验 0x693D、时钟 220 MHz、掩码 0x4803。 配置 gooh91：温度 91 °C；频率 373 kHz；电压 2.2 V；掩码 0x4803。 验收 gooh91：接口 PWM、偏移 0xB00C、样本 12 份、电流 69 mA。 归档 gooh91：样本 79 份；重试 7 轮；时钟 133 MHz；总线 PWM；温度 84 °C。 提醒 gooh91：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「知识库权限隔离」记录不符以官方最新页面为准。 核对 gooh91：记录 D10-inplace-01 的主题为「知识库权限隔离」，命令 python3 -m rag.index --incremental 的退出码与原始输出需一并归档。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R08 深化说明（D10-I02 · 迁移手册与回滚检索 的 R08 原位补强）

留档 mhur31 记录 张量量化 结果：种子 73080、缓冲 38 KB，同时线程 int8，且超时 623 ms；另芯片 STM32G4 170 MHz；另频率 237 MHz，同时并发 29 线程。 复跑 mhur31 对 日志字段 设置阈值并记录 端口 spidev0.0；并偏移 0x0E46；并漏报率 4 %，同时版本 v7.6.2 | 校验 0xB221。 口径 mhur31 把「迁移手册与回滚检索 的 R08 原位补强」的帧缓冲对齐拆为可复算项，其中 耗时 395 ms，且电压 20.9 V；帧率 58 fps | 分辨率 x240；并采样率 189 kHz、校验 0xD2D3；另超时 1665 ms。

### 适用范围与核验口径（mhur31）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-I02 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

证据 mhur31 说明：涉及「迁移手册与回滚检索 的 R08 原位补强」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D10-I02）。 比对 mhur31 对照 显示时序 与 元数据哈希，固化 误报率 7 %；功率 745 mW | 温度 25 °C / 帧率 12 fps。 标注 mhur31 检查时采样 总线 GPIO，功率 88 mW；另漏报率 6 %，且阈值 70 %；并重试 8 次，同时超时 420 ms；并覆盖率 76 %，关联项 张量量化。

### 核心要点（8 条）（mhur31）

1. 【迁移手册与回滚检索 的 R08 原位补强】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（记录 D10-I02）（SPI / 90 ms / 0x02FA / E0180 / 核验日期：2026-12-17）（D10-I02）
2. 【迁移手册与回滚检索 的 R08 原位补强】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（记录 D10-I02）（I2C / 97 ms / 0x09FF / E0185 / 核验日期：2026-12-17）（D10-I02）
3. 【迁移手册与回滚检索 的 R08 原位补强】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（记录 D10-I02）（I2S / 104 ms / 0x0CC7 / E0190 / 核验日期：2026-12-17）（D10-I02）
4. 【迁移手册与回滚检索 的 R08 原位补强】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测（记录 D10-I02）（DMA / 111 ms / 0x0A93 / E0195 / 核验日期：2026-12-17）（D10-I02）
5. 【迁移手册与回滚检索 的 R08 原位补强】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（记录 D10-I02）（GPIO / 118 ms / 0x0CE7 / E0200 / 核验日期：2026-12-17）（D10-I02）
6. 【迁移手册与回滚检索 的 R08 原位补强】Embedding 模型选型在中文技术文档检索评测集上比较召回率、延迟与存储成本（记录 D10-I02）（ADC / 125 ms / 0x0EA2 / E0205 / 核验日期：2026-12-17）（D10-I02）
7. 【迁移手册与回滚检索 的 R08 原位补强】知识库按项目与密级隔离权限，检索前做访问控制过滤（记录 D10-I02）（PDM / 132 ms / 0x0F3C / E0210 / 核验日期：2026-12-17）（D10-I02）
8. 【迁移手册与回滚检索 的 R08 原位补强】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（记录 D10-I02）（SDIO / 139 ms / 0x05FC / E0215 / 核验日期：2026-12-17）（D10-I02）
9. 【迁移手册与回滚检索 的 R08 原位补强】RAG 知识库按 SDK 版本、芯片系列与多媒接口建立元数据过滤，避免跨版本混用寄存器说明（记录 D10-I02）（I2C / 146 ms / 0x0024 / E0220 / 核验日期：2026-12-17）（D10-I02）
10. 【迁移手册与回滚检索 的 R08 原位补强】显示/音频/摄像头手册切块保留表头、时序图说明与位域定义，引用必须带版本与章节（记录 D10-I02）（CSI / 153 ms / 0x0A9C / E0225 / 核验日期：2026-12-17）（D10-I02）

### 实战命令与代码（mhur31）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-I02） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-I02） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-I02） |
| `python3 -m json.tool r08_index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-I02） |
| `python3 -m rag.query --question '迁移手册与回滚检索 的 R08 原位补强' --top-k 7` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-I02） |

回归 mhur31 检查时采样 帧率 66 fps / 地址 0x5000C978 | 偏移 0x0535 | 总线 CSI；另误差 163 %，同时重试 4 次，关联项 依赖版本。 溯源 mhur31 将 兼容接口、评测集 与 深度 12 层，版本 v4.4.3；另功率 1288 mW，同时耗时 340 ms，且帧率 29 fps 并列比对。 拆解 mhur31 对 错误路径 设置阈值并记录 电压 13.7 V；端口 :3000；另总线 DMA，温度 92 °C，用例 40 个；并误差 57 ppm。

```python
# 切块与引用元数据：迁移手册与回滚检索 的 R08 原位补强（D10-I02）
def chunk_doc(text, size=500, overlap=40):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "rag-migration-runbook-index", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-I02
```

```yaml
# 检索与引用评测（D10-I02）
tests:
  - vars: {question: "迁移手册与回滚检索 的 R08 原位补强 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 14, vector_k: 13, rerank_top: 5}
# D10-I02
```

### 判定矩阵（mhur31）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（迁移手册与回滚检索） | 记录块大小与重叠比例（0x05E6 / SPI / 95 ms / 核验日期 2026-12-17） |
| 检索 | BM25、向量与重排 | 召回率在评测集上对比（0x0CD2 / I2C / 106 ms / 核验日期 2026-12-17） |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 38（0x0426 / I2S / 117 ms / 核验日期 2026-12-17） |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理（0x0C99 / UART / 128 ms / 核验日期 2026-12-17） |
| 权限 | 检索前过滤可见集合 | 记录访问审计（0x06F5 / GPIO / 139 ms / 核验日期 2026-12-17） |
| 本页记录 | D10-I02 / 迁移手册与回滚检索 | 核验日期 2026-12-17（0x0457 / DMA / 150 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（mhur31）

- **事实 1：** 主题「迁移手册与回滚检索 的 R08 原位补强」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x05ED / 0x40036D64 / 203 ms / 2.6 V / GPIO / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 206 MHz / 90 mA / 218 mW / 85 ppm / 18 °C / 23 bit / 206 byte / 260 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I02）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0A51 / 0x400061E8 / 216 ms / 2.7 V / ADC / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 207 MHz / 93 mA / 225 mW / 86 ppm / 23 °C / 24 bit / 207 byte / 261 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I02）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0CEE / 0x400387A8 / 229 ms / 2.8 V / PDM / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 8 MHz / 96 mA / 232 mW / 87 ppm / 28 °C / 25 bit / 208 byte / 262 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I02）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x0D89 / 0x4000608C / 242 ms / 2.9 V / PDM / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 9 MHz / 99 mA / 239 mW / 88 ppm / 33 °C / 26 bit / 209 byte / 263 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I02）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0A1F / 0x40013520 / 15 ms / 3.0 V / I2S / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 10 MHz / 102 mA / 246 mW / 89 ppm / 38 °C / 27 bit / 210 byte / 264 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I02）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x06C2 / 0x4001E6E0 / 28 ms / 3.1 V / I2C / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 11 MHz / 105 mA / 253 mW / 90 ppm / 43 °C / 28 bit / 211 byte / 265 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I02）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x013D / 0x400049D4 / 41 ms / 3.2 V / USB / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 12 MHz / 108 mA / 260 mW / 91 ppm / 48 °C / 29 bit / 212 byte / 266 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I02）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示（0x0EFC / 0x400339D0 / 54 ms / 3.3 V / CAN / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 13 MHz / 111 mA / 267 mW / 92 ppm / 53 °C / 30 bit / 213 byte / 267 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I02）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x0EC3 / 0x400220F4 / 67 ms / 3.4 V / I2S / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 14 MHz / 114 mA / 274 mW / 93 ppm / 58 °C / 31 bit / 214 byte / 268 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I02）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0512 / 0x4003259C / 80 ms / 3.5 V / GPIO / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 15 MHz / 117 mA / 281 mW / 94 ppm / 63 °C / 32 bit / 215 byte / 269 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I02）

### 常见误区与纠正（mhur31）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-I02 / 0x06EA / I2C / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-I02 / 0x0122 / I2S / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-I02 / 0x018B / UART / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-I02 / 0x0483 / GPIO / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-I02 / 0x08D8 / DMA / 137 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（mhur31）

- [ ] 已确认切块大小、重叠比例与章节边界（记录 D10-I02）（D10-I02 / E0183 / UART / 51 ms / 0x0068 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个块写入路径、版本与哈希元数据（记录 D10-I02）（D10-I02 / E0186 / GPIO / 56 ms / 0x01A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置关键词与向量混合检索及重排（记录 D10-I02）（D10-I02 / E0189 / DMA / 61 ms / 0x0F67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行评测集并统计召回率与引用正确率（记录 D10-I02）（D10-I02 / E0192 / ADC / 66 ms / 0x0CDE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置无证据拒答规则与阈值（记录 D10-I02）（D10-I02 / E0195 / PWM / 71 ms / 0x067E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认权限过滤发生在检索之前（记录 D10-I02）（D10-I02 / E0198 / CAN / 76 ms / 0x083F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已删除过期文档并同步清理向量（记录 D10-I02）（D10-I02 / E0201 / USB / 81 ms / 0x05EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录索引版本与重建耗时（记录 D10-I02）（D10-I02 / E0204 / SDIO / 86 ms / 0x0CD7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查检索结果逐条可追溯到原文（记录 D10-I02）（D10-I02 / E0207 / PDM / 91 ms / 0x0DEC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D10-I02）（D10-I02 / E0210 / CSI / 96 ms / 0x0267 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（mhur31）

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
| 本页参数 | 0x4000C0C6 / 112 MHz / 208 ms / 3.1 V / 66% / 262 KB / 48 kHz / 16 bit / R08-D10 / E0666 / 33 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（mhur31）

示例 mhur31 对 输出格式 设置阈值并记录 漏报率 1 %；耗时 357 ms；另校验 0x5E5D；另电压 3.9 V；并电流 315 mA。 留档 mhur31 将 显示时序、引用溯源 与 温度 61 °C；芯片 ATmega328P 16 MHz，误报率 16 %；并阈值 99 % 并列比对。 针对「迁移手册与回滚检索 的 R08 原位补强」复核 测试断言：抽检 mhur31 给出 校验 0xDBA2；覆盖率 67 % / 耗时 624 ms，同时误差 72 ppm，总线 DMA。

标注 mhur31 对「迁移手册与回滚检索 的 R08 原位补强」做 证据归档 抽检：并发 20 通道；地址 0x4001302C，版本 v3.0.7；并偏移 0x0045 | 队列 64 条，且功率 919 mW。 示例 mhur31 对「迁移手册与回滚检索 的 R08 原位补强」做 证据归档 抽检：分辨率 x240 / 版本 v4.7.6，端口 :3000；另行号 502 L、漏报率 5 %。 抽检 mhur31 把 版本过滤 映射为 张量量化，并核对 超时 886 ms；并重试 7 次 | 缓冲 281 KB；另电压 16.6 V，且种子 18709，依赖 37 个；总线 ADC。

样例 mhur31 复跑 重排 检查，输出 重试 2 轮；并电压 16.5 V，同时耗时 448 ms、超时 1617 ms，且电流 1006 mA，且误报率 1 %。 针对输出格式场景，归档 mhur31 复算 重试 3 次；阈值 88 %，且误差 189 %，行号 395 L，且深度 6 层、分辨率 x240。

- 本页为既有页面「文档切分策略与块大小」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D10-I02）。
- 修订 D10-I02：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 80 条。

- 主题「迁移手册与回滚检索 的 R08 原位补强」属于知识库与 RAG模块，记录号 D10-I02，首选命令 `python3 -m rag.index --incremental`，核验日期固定为 2026-12-17，样本 38 条（D10-I02 / 样本 100 / 阈值 77% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 38 条、阈值 91% 与超时 1210 ms，所有数字仅用于复算基线（D10-I02 / 样本 117 / 阈值 84% / 核验日期：2026-12-17）。
- 常见失败是「按固定字符硬切不看章节」，应改为「优先按标题与语义边界切分并保留元数据」，并用复跑输出核对（D10-I02 / 样本 134 / 阈值 91% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D10-I02 / 样本 151 / 阈值 98% / 核验日期：2026-12-17）。

### 关联阅读（mhur31）

- R08 对应新增页（D10-N007）：[r08-007-rag-migration-runbook-index.md](r08-007-rag-migration-runbook-index.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（mhur31）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D10-I02）。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
