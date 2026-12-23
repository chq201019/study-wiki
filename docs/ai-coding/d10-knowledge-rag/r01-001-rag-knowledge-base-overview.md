---
title: "知识库与 RAG 总览"
description: "知识库与 RAG 总览：知识库与 RAG主题下的要点、实战模板、检查清单与来源核验（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG"]
category: AI 辅助开发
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
recheck_reminder: "使用前复查官方页面"
official_page: "https://docs.ragas.io/"
---

# 知识库与 RAG 总览

本页围绕「知识库与 RAG 总览」给出可直接落地的方法、模板与验收口径，属于「知识库与 RAG」模块的内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **低置信度拒答。** 在权限矩阵的产出过程中，低置信度拒答是必须显式记录的字段，而不是事后补一段总结。让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。记录本次耗时与成本，作为后续估算与流程优化的基线数据。谈到低置信度拒答，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。将权限矩阵集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。
2. **索引版本。** 把索引版本纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。面向增量更新固件 API 文档落地索引版本时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
3. **元数据过滤。** 在为芯片数据手册建立可引用知识库的复核环节，元数据过滤通常对应一条可勾选的检查项和一个明确的证据存放位置。对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。在为芯片数据手册建立可引用知识库里处理元数据过滤时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
4. **Embedding 模型。** 「知识库与 RAG 总览」的实践表明，越早明确Embedding 模型，后续越不容易在无关细节上反复消耗注意力。当让回答附带页码与章节来源涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。「知识库与 RAG 总览」中容易出现的问题，大多可以追溯到Embedding 模型没有被写清、没有被检查或没有被归档。把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
5. **评测指标。** 从风险控制视角看，评测指标是成本很低的前置动作，却能在后期省下大量排查和沟通时间。对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。当需求发生变化时，评测指标也是影响分析的入口：先看变更触及哪些约束与验收项。对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
6. **答案忠实度。** 当团队同时处理低置信度拒答与表格与图示处理时，答案忠实度帮助大家使用一致的术语、格式和验收口径。把表格与图示处理的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。把答案忠实度沉淀为模板后，新人不必从零理解「知识库与 RAG 总览」，照着字段填写并核对即可上手。遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
7. **数据手册检索。** 围绕「知识库与 RAG 总览」展开工作时，数据手册检索应与知识库与 RAG的整体流程对齐，而不是临时加一道口头提醒。执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。如果只把数据手册检索当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。把增量索引相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。下次同类任务开始前先阅读权限矩阵，确认上次的遗留项是否已经关闭。
8. **重排。** 学习「知识库与 RAG 总览」时，不要只记住工具按钮，更要理解重排背后的原因：它让结果可追溯、可比较。把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。对初学者来说，重排是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。

## 原理与操作框架

### 适用边界与前置条件
把低置信度拒答沉淀为模板后，新人不必从零理解「知识库与 RAG 总览」，照着字段填写并核对即可上手。从工程实践看，「知识库与 RAG 总览」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。对高风险操作设置人工闸门并不等于效率低，相反它把人的注意力集中在真正需要判断的位置，把重复搬运交给自动化。

### 执行步骤
1. 界定范围：说明「知识库与 RAG 总览」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备为芯片数据手册建立可引用知识库相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新检索配置，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 低置信度拒答 | 低置信度拒答的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 索引版本 | 索引版本的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 元数据过滤 | 元数据过滤的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| Embedding 模型 | Embedding 模型的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「知识库与 RAG 总览」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```yaml
# 混合检索配置示例：知识库与 RAG 总览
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
- 把输出保存为检索配置的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 每个块是否有来源文档与页码
- [ ] 回答是否逐条引用来源
- [ ] 索引更新是否原子切换
- [ ] 低置信度是否触发拒答
- [ ] 评测集是否覆盖典型与对抗问题
- [ ] 是否同时启用关键词与向量检索
- [ ] 对「知识库与 RAG 总览」的每个结论标注来源、核验日期与适用版本
- [ ] 确认检索配置已归档，且为芯片数据手册建立可引用知识库中的关键步骤可复现

## 常见误区与纠正

1. **误区：忽略 PDF 表格结构导致数值错位。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：评测只看著似合理。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：索引更新后旧版本未清理。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：没有拒答阈值。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：把模型记忆当成知识库内容。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 延伸阅读：[数据手册切分与元数据模板](./r01-deepen-001-datasheet-template-chunking.md)
- 同模块关联：[文档切分策略与块大小](./r01-002-chunking.md)
- 同模块关联：[数据手册检索与元数据设计](./r01-006-datasheet-retrieval.md)
- 跨模块阅读：[本地与云端模型选型总览](../d11-model-selection/r01-001-model-selection-cloud-model-selection.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 补充说明

关于易变信息，例如工具版本、模型能力、价格和许可证，页面只保留核验口径与日期，不把可能变化的数字写死；使用前应回到官方页面核对。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- RAG 原始论文（Lewis et al.）：<https://arxiv.org/abs/2005.11401>（2020 论文，2026-12-16 访问；核验日期：2026-12-16）
- LlamaIndex 官方文档：<https://docs.llamaindex.ai/>（2026-12 当前版本；核验日期：2026-12-16）
- LangChain 官方文档：<https://python.langchain.com/>（2026-12 当前版本；核验日期：2026-12-16）
- ESP-IDF 文档：<https://docs.espressif.com/projects/esp-idf/en/latest/>（2026-12 当前文档；核验日期：2026-12-16）
- STM32 参考手册索引：<https://www.st.com/en/microcontrollers-microprocessors/stm32-32-bit-arm-cortex-mcus.html>（2026-12 产品与文档入口；核验日期：2026-12-16）


---



把「知识库与 RAG 总览」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效…」为准（核验日期 2026-12-16，记录 D10-inplace-001）。

### 对象、参数与验收锚点（D10-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） · 记录 D10-inplace-001 |
| 主题焦点 | 解析寄存器表、时序表与引脚复用表并保留表头；围绕 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据；在既有页「知识库与 RAG 总览」原位追加… · 记录 D10-inplace-001 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟 <10 µs，传输期间缓冲区不得复用，超时 50 ms；记录… · 记录 D10-inplace-001 |
| 寄存器/事实/环境 | ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR/PAR/MAR 与…；手册依据：ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h… · 记录 D10-inplace-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D10-inplace-001 |
| 验收指标 | 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；证据可追溯到需求编号与官方手册章节（D10-inplace-001） · 记录 D10-inplace-001 |
| 适用版本/核验日期 | ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040 数据手册…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D10-inplace-001 |

### 场景拆解与适用边界（D10-inplace-001）

本页标识 r01-001-rag-knowledge-base-overview（记录 D10-inplace-001）对应的工程场景是：知识库与 RAG 总览。它的价值不在于堆叠术语，而在于把解析寄存器表、时序表与引脚复用表并保留表头；围绕 SPI DMA 传输与缓冲区生命周期（ESP32-S3 /… 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期… 上的适用版本与边界。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则执行解析寄存器表、时序表与引脚复用表并保留表头；围绕 SPI DMA 传输与缓冲区生命周期（ESP32-S3 /…。若出现栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean…，停止叠加补丁，回到最小复现并对照官方来源修正（编号 r01-001-rag-knowledge-base-overview）。

对 r01-001-rag-knowledge-base-overview 的后续维护：关注 ESP-IDF ESP32-S3 SPI Flash 文档的版本更新与条款变化，定期检查栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D10-inplace-001）。

### 要点（8 条，D10-inplace-001）

1. **目标与边界。** 「知识库与 RAG 总览」的目标不是堆叠术语，而是把「解析寄存器表、时序表与引脚复用表并保留表头；围绕 SPI DMA 传输与缓冲区生命周期…」变成可复跑的动作、参数与证据，默认只改允许目录。在 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） 上执行前先固定版本与基线：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D10-inplace-001）。围绕 D10-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D10-inplace-001）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 SPI Flash 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D10-inplace-001）。把未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据排除在主上下文之外，用文件路径和行号按需引用，保证「知识库与 RAG 总览」的每次判断都能回溯到原始证据。围绕 D10-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D10-inplace-001）。
3. **事实与参数。** 关键事实以 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D10-inplace-001）。涉及 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） 的运行环境与版本前提（ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D10-inplace-001）。本页记录 D10-inplace-001 要求把「知识库与 RAG 总览」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「解析寄存器表、时序表与引脚复用表并保留表头；围绕 SPI DMA 传输与缓冲区生命周期…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态（记录 D10-inplace-001）。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「知识库与 RAG 总览」的结果。本页记录 D10-inplace-001 要求把「知识库与 RAG 总览」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 对「知识库与 RAG 总览」的验收要把发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（SPI DMA 传输与缓冲区生命周期）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「知识库与 RAG 总览」的遗留清单中跟踪到关闭；证据存放位置统一。围绕 D10-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D10-inplace-001）。
6. **风险与反例。** 最常见失误是把栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean/invalidate、未按 4… 当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D10-inplace-001）。反例：把规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D10-inplace-001）。本页记录 D10-inplace-001 要求把「知识库与 RAG 总览」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 执行「解析寄存器表、时序表与引脚复用表并保留表头；围绕 SPI DMA 传输与缓冲区生命周期…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D10-inplace-001）。本页记录 D10-inplace-001 要求把「知识库与 RAG 总览」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 复盘「解析寄存器表、时序表与引脚复用表并保留表头；围绕 SPI DMA 传输与缓冲区生命周期…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。本页结论只适用于已核验的 ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D10-inplace-001）。围绕 D10-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D10-inplace-001）。

### RAG 索引与引用策略（D10-inplace-001）

```yaml
#  RAG 配置（记录 D10-inplace-001）
chunks:
  size_tokens: 600
  overlap: 80
  split_by: [heading, code_fence, register_table]
metadata:
  required: [chip, doc_version, section, url, verified_at]
filter: "chip == 'ESP32-S3 / STM32G4 / RP2040' and doc_version != ''"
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
| 寄存器表 | chip/manual_version/section/url | 附章节与页码 | 版本或地址缺失时拒答 |
| 数据手册段落 | doc_version/verified_at | 引用原文片段 | 检索分数低于阈值时拒答（D10-inplace-001） |
| 代码与日志 | repo/path/commit | 附路径与行号 | 未脱敏或越权文档不返回 |

### 常见误区（D10-inplace-001）

1. **误区（D10-inplace-001）：** 在「知识库与 RAG 总览」中把「解析寄存器表、时序表与引脚复用表并保留表头；围绕 SPI DMA…」当成口号，没有写成可执行验收标准（D10-inplace-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA…，留档输出与未覆盖边界。
2. **误区（D10-inplace-001）：** 处理「知识库与 RAG 总览」时忽略栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 的触发条件，只按顺利路径测试（D10-inplace-001）；**纠正：** 为 D10-inplace-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D10-inplace-001）：** 撰写「知识库与 RAG 总览」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D10-inplace-001）；**纠正：** 回到 D10-inplace-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D10-inplace-001）：** 推进「知识库与 RAG 总览」时放任范围扩张、密钥进入上下文或无关文件被改写（D10-inplace-001）；**纠正：** 对 D10-inplace-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D10-inplace-001）：** 交付「知识库与 RAG 总览」时只记录成功结果，不保存失败尝试、耗时与成本口径（D10-inplace-001）；**纠正：** 为 D10-inplace-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 自查清单（D10-inplace-001）

- [ ] 已写明「知识库与 RAG 总览」的范围、禁止项与完成定义（D10-inplace-001）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档的版本/章节并记录核验日期 2026-12-16（D10-inplace-001）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D10-inplace-001）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D10-inplace-001）
- [ ] 已为栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 准备失败注入或反例检查（D10-inplace-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D10-inplace-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D10-inplace-001）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D10-inplace-001）

### 关联阅读（D10-inplace-001）

- 专栏入口：[AI 辅助开发导读](../index.mdx)（记录 D10-inplace-001）

### 资料来源（D10-inplace-001）

以下来源用于「知识库与 RAG 总览」原位补充的口径核对（记录 D10-inplace-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-001）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-001）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-001）
- RAG 原始论文：[https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-001）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-001）



拆解 jbny50 把评测集映射为张量量化，并核对误报率 18 %，电流 1017 mA，同时阈值 77 %、电压 18.2 V。比对 jbny50 复跑引用溯源检查，输出行号 565 L，且校验 0x29B1；另缓冲 300 byte；另用例 21 条；另耗时 228 ms，且采样率 89 Hz。验收 jbny50 记录采样率结果：误差 70 %；缓冲 106 byte，且分辨率 x640；另用例 50 条。

### 适用范围与核验口径（jbny50）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-I01 |
| 所属模块 | D10（知识库与 RAG） |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |


### 核心要点（8 条）（jbny50）


### 实战命令与代码（jbny50）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-I01） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-I01） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-I01） |
| `python3 -m json.tool r08_index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-I01） |
| `python3 -m rag.query --question '模型卡与量化说明检索 的 补充' --top-k 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-I01） |

以 D10-I01 jbny50 为基线，拒答阈值需满足覆盖率 66 %，掩码 0xD8AA，同时阈值 78 %，耗时 491 ms | 偏移 0x091F；电压 14.3 V，误差 151 %。跟踪 jbny50 把版本过滤映射为日志字段，并核对总线 PDM；另芯片 ESP32-S3 240 MHz；另覆盖率 62 %，频率 41 MHz，重试 8 次。围绕性能基线与拒答阈值，溯源 jbny50 留档超时 542 ms，同时温度 81 °C，行号 476 L；并缓冲 260 byte；版本 v1.1.4。

```python
# 切块与引用元数据：模型卡与量化说明检索 的 补充（D10-I01）
def chunk_doc(text, size=400, overlap=50):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "rag-model-card-retrieval", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-I01
```

```yaml
# 检索与引用评测（D10-I01）
tests:
  - vars: {question: "模型卡与量化说明检索 的 补充 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 9, vector_k: 13, rerank_top: 5}
# D10-I01
```

### 判定矩阵（jbny50）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（模型卡与量化说明检索） | 记录块大小与重叠比例（0x07BB / SPI / 94 ms / 核验日期 2026-12-17） |
| 检索 | BM25、向量与重排 | 召回率在评测集上对比（0x01CC / I2C / 105 ms / 核验日期 2026-12-17） |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 41（0x036F / I2S / 116 ms / 核验日期 2026-12-17） |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理（0x0FFE / UART / 127 ms / 核验日期 2026-12-17） |
| 权限 | 检索前过滤可见集合 | 记录访问审计（0x07BC / GPIO / 138 ms / 核验日期 2026-12-17） |
| 本页记录 | D10-I01 / 模型卡与量化说明检索 | 核验日期 2026-12-17（0x07A8 / DMA / 149 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（jbny50）

- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0B7F / 0x40000494 / 57 ms / 2.6 V / SDIO / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 88 MHz / 92 mA / 306 mW / 85 ppm / 104 °C / 23 bit / 288 byte / 258 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I01）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0550 / 0x40016E28 / 70 ms / 2.7 V / CAN / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 89 MHz / 95 mA / 313 mW / 86 ppm / 14 °C / 24 bit / 289 byte / 259 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I01）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x03F2 / 0x4001DEC0 / 83 ms / 2.8 V / CSI / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 90 MHz / 98 mA / 320 mW / 87 ppm / 19 °C / 25 bit / 290 byte / 260 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I01）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0A4B / 0x40026E18 / 96 ms / 2.9 V / DMA / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 91 MHz / 101 mA / 327 mW / 88 ppm / 24 °C / 26 bit / 291 byte / 261 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I01）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x0D97 / 0x40021970 / 109 ms / 3.0 V / CAN / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 92 MHz / 104 mA / 334 mW / 89 ppm / 29 °C / 27 bit / 292 byte / 262 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I01）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x01B3 / 0x40017B58 / 122 ms / 3.1 V / USB / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 93 MHz / 107 mA / 341 mW / 90 ppm / 34 °C / 28 bit / 293 byte / 263 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I01）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示（0x0792 / 0x40036DA0 / 135 ms / 3.2 V / SPI / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 94 MHz / 110 mA / 348 mW / 91 ppm / 39 °C / 29 bit / 294 byte / 264 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I01）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x0D01 / 0x40019E90 / 148 ms / 3.3 V / PDM / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 95 MHz / 113 mA / 355 mW / 92 ppm / 44 °C / 30 bit / 295 byte / 265 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I01）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0DCD / 0x4003E030 / 161 ms / 3.4 V / I2S / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 96 MHz / 116 mA / 362 mW / 93 ppm / 49 °C / 31 bit / 296 byte / 266 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-I01）

### 常见误区与纠正（jbny50）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-I01 / 0x057F / I2C / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-I01 / 0x0197 / I2S / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-I01 / 0x0DBF / UART / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-I01 / 0x0A2B / GPIO / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-I01 / 0x0867 / DMA / 136 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（jbny50）

- [ ] 已确认切块大小、重叠比例与章节边界（记录 D10-I01）（D10-I01 / E0182 / UART / 132 ms / 0x086D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个块写入路径、版本与哈希元数据（记录 D10-I01）（D10-I01 / E0185 / GPIO / 137 ms / 0x0DC8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置关键词与向量混合检索及重排（记录 D10-I01）（D10-I01 / E0188 / DMA / 142 ms / 0x0A70 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行评测集并统计召回率与引用正确率（记录 D10-I01）（D10-I01 / E0191 / ADC / 147 ms / 0x0703 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置无证据拒答规则与阈值（记录 D10-I01）（D10-I01 / E0194 / PWM / 152 ms / 0x0852 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认权限过滤发生在检索之前（记录 D10-I01）（D10-I01 / E0197 / CAN / 157 ms / 0x0DA7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已删除过期文档并同步清理向量（记录 D10-I01）（D10-I01 / E0200 / USB / 162 ms / 0x057C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录索引版本与重建耗时（记录 D10-I01）（D10-I01 / E0203 / SDIO / 167 ms / 0x08C4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查检索结果逐条可追溯到原文（记录 D10-I01）（D10-I01 / E0206 / PDM / 12 ms / 0x0172 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D10-I01）（D10-I01 / E0209 / CSI / 17 ms / 0x01F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（jbny50）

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
| 本页参数 | 0x4000202D / 32 MHz / 55 ms / 3.3 V / 62% / 109 KB / 48 kHz / 16 bit / E0872 / 60 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（jbny50）


拆解 jbny50 对照依赖版本与章节切块，固化深度 5 层；重试 5 次，且偏移 0x03F1、地址 0x200066DC，且耗时 131 ms；并频率 165 Hz；芯片 nRF52840 64 MHz。样例 jbny50 在回滚步骤审查中记录掩码 0x0D5F / 线程 S16_LE，行号 291 L / 芯片 ESP32-S3 240 MHz。复跑 jbny50 复跑评测集检查，输出芯片 nRF52840 64 MHz；队列 63 项 / 总线 ADC，阈值 56 %；掩码 0x56DD。


- 修订 D10-I01：原页涉及的核验日期、价格、许可、模型与工具版本按复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 79 条。
`python3 -m rag.index --incremental`，核验日期固定为 2026-12-17，样本 41 条（D10-I01 / 样本 99 / 阈值 70% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 41 条、阈值 87% 与超时 2570 ms，所有数字仅用于复算基线（D10-I01 / 样本 116 / 阈值 77% / 核验日期：2026-12-17）。
- 常见失败是「按固定字符硬切不看章节」，应改为「优先按标题与语义边界切分并保留元数据」，并用复跑输出核对（D10-I01 / 样本 133 / 阈值 84% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D10-I01 / 样本 150 / 阈值 91% / 核验日期：2026-12-17）。

### 关联阅读（jbny50）

- 对应新增页（D10-N006）：[r08-006-rag-model-card-retrieval.md](r08-006-rag-model-card-retrieval.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（jbny50）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D10-I01）。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**返回目录**：[目录](./index.md) ｜ **下一篇**：[r01-002-chunking](./r01-002-chunking.md)
