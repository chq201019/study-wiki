---
title: "RAG 防幻觉与拒答策略"
description: "RAG 防幻觉与拒答策略：知识库与 RAG主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r01", "知识库与 RAG", "round/r05", "r05-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "RAG 原始论文（Lewis et al.） · https://arxiv.org/abs/2005.11401 · 2020 论文，2026-12-16 访问 · 核验日期：2026-12-16"
  - "LlamaIndex 官方文档 · https://docs.llamaindex.ai/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "LangChain 官方文档 · https://python.langchain.com/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/ · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "STM32 参考手册索引 · https://www.st.com/en/microcontrollers-microprocessors/stm32-32-bit-arm-cortex-mcus.html · 2026-12 产品与文档入口 · 核验日期：2026-12-16"
deepened_in_r05: 第2层R05
r05_inplace: true
---

# RAG 防幻觉与拒答策略

本页围绕「RAG 防幻觉与拒答策略」给出可直接落地的方法、模板与验收口径，属于「知识库与 RAG」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **评测指标。** 面向增量更新固件 API 文档落地评测指标时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 把评测指标沉淀为模板后，新人不必从零理解「RAG 防幻觉与拒答策略」，照着字段填写并核对即可上手。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
2. **数据手册检索。** 处理「RAG 防幻觉与拒答策略」时，先把数据手册检索的合格标准写出来，再讨论用什么工具或模型去完成。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 在增量更新固件 API 文档的复核环节，数据手册检索通常对应一条可勾选的检查项和一个明确的证据存放位置。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
3. **增量索引。** 针对「RAG 防幻觉与拒答策略」，增量索引首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 对为内部规范文档做离线检索而言，增量索引提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 把关键词检索的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
4. **答案忠实度。** 把答案忠实度纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 围绕「RAG 防幻觉与拒答策略」展开工作时，答案忠实度应与知识库与 RAG的整体流程对齐，而不是临时加一道口头提醒。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
5. **召回率。** 「RAG 防幻觉与拒答策略」的实践表明，越早明确召回率，后续越不容易在无关细节上反复消耗注意力。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 在元数据模板的产出过程中，召回率是必须显式记录的字段，而不是事后补一段总结。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 下次同类任务开始前先阅读元数据模板，确认上次的遗留项是否已经关闭。
6. **脱敏。** 当需求发生变化时，脱敏也是影响分析的入口：先看变更触及哪些约束与验收项。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 从风险控制视角看，脱敏是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
7. **重排。** 当团队同时处理答案忠实度与Embedding 模型时，重排帮助大家使用一致的术语、格式和验收口径。 将拒答策略集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 如果只把重排当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
8. **离线部署。** 学习「RAG 防幻觉与拒答策略」时，不要只记住工具按钮，更要理解离线部署背后的原因：它让结果可追溯、可比较。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 对初学者来说，离线部署是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把离线部署相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。

## 原理与操作框架

### 适用边界与前置条件
对为芯片数据手册建立可引用知识库而言，评测指标提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。在索引更新记录中，低置信度拒答与Embedding 模型的取舍需要写进决策记录：说明为什么选当前方案、放弃了哪些替代方案、在什么条件下需要重新评估。记录「RAG 防幻觉与拒答策略」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。

### 执行步骤
1. 界定范围：说明「RAG 防幻觉与拒答策略」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 为芯片数据手册建立可引用知识库 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新索引更新记录，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 评测指标 | 评测指标的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 数据手册检索 | 数据手册检索的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 增量索引 | 增量索引的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 答案忠实度 | 答案忠实度的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「RAG 防幻觉与拒答策略」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```python
# 最小 RAG 索引记录结构：RAG 防幻觉与拒答策略
# 核验日期：2026-12-16
chunk = {
    "id": "doc-001-p12-c03",
    "source": "reference-manual.pdf",
    "page": 12,
    "section": "RCC registers",
    "chip": "example-mcu",
    "rev": "rev-1",
    "text": "...",
    "verified_at": "2026-12-16"
}
# 检索时必须按 chip/rev 过滤，并在答案中返回 citation。
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为索引更新记录的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 权限是否在检索层过滤
- [ ] 索引更新是否原子切换
- [ ] 是否同时启用关键词与向量检索
- [ ] 型号与版本是否进入元数据过滤
- [ ] 回答是否逐条引用来源
- [ ] 低置信度是否触发拒答
- [ ] 对「RAG 防幻觉与拒答策略」的每个结论标注来源、核验日期与适用版本
- [ ] 确认索引更新记录已归档，且为芯片数据手册建立可引用知识库中的关键步骤可复现

## 常见误区与纠正

1. **误区：没有拒答阈值。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：切分过大导致召回噪声。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：忽略 PDF 表格结构导致数值错位。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：索引更新后旧版本未清理。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：只做向量检索忽略关键词与型号过滤。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：Embedding 模型选型对照](./r01-deepen-008-embedding.md)
- 同模块关联：[知识库权限与敏感数据隔离](./r01-009-knowledge-base-permissions.md)
- 同模块关联：[Embedding 模型与向量库选型](./r01-003-embedding.md)
- 跨模块阅读：[本地与云端模型选型总览](../d11-model-selection/r01-001-model-selection-cloud-model-selection.md)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)
- 专栏入口：[AI 辅助开发导读](../index.mdx)

## 补充说明

从工程实践看，「RAG 防幻觉与拒答策略」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- RAG 原始论文（Lewis et al.）：<https://arxiv.org/abs/2005.11401>（2020 论文，2026-12-16 访问；核验日期：2026-12-16）
- LlamaIndex 官方文档：<https://docs.llamaindex.ai/>（2026-12 当前版本；核验日期：2026-12-16）
- LangChain 官方文档：<https://python.langchain.com/>（2026-12 当前版本；核验日期：2026-12-16）
- ESP-IDF 文档：<https://docs.espressif.com/projects/esp-idf/en/latest/>（2026-12 当前文档；核验日期：2026-12-16）
- STM32 参考手册索引：<https://www.st.com/en/microcontrollers-microprocessors/stm32-32-bit-arm-cortex-mcus.html>（2026-12 产品与文档入口；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（知识库与 RAG · D10-inplace-002）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「RAG 防幻觉与拒答策略」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「索引数据手册/参考手册中的寄存器表、位域与复位值，按型号隔离；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE…」追加 10 条可核验事实、8 条新要点、寄存器手册索引 模板、反例与检查清单，并与 [R05 对应页](r05-002-rag-register-manual-index.md) 双向互链。

「RAG 防幻觉与拒答策略」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-inplace-002）。 本页按 寄存器手册索引 组织：验收命令为 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head`，通过标准为「型号过滤生效」，核验日期 2026-12-16；算例口径 种子 340 示例：帧长 108 B、CRC16=0x9F14、RSSI -50 dBm、退避 1 s、输入约 660 token/输出约 460 token（示例单价折算 USD 0.00075）。

### 事实速查与参数表：RAG 防幻觉与拒答策略（D10-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D10-inplace-002 |
| 主题焦点 | 索引数据手册/参考手册中的寄存器表、位域与复位值，按型号隔离；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 /… · 记录 D10-inplace-002 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D10-inplace-002 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D10-inplace-002 |
| 主验证命令 | `pdftotext -layout stm32g4_rm0440.pdf - \| grep -n 'ADC_CR' \| head` · 记录 D10-inplace-002 |
| 验收指标 | 型号过滤生效 · 记录 D10-inplace-002 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D10-inplace-002 |

### 关键字段与命令速查表：RAG 防幻觉与拒答策略（D10-inplace-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D10-inplace-002） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 340 示例：帧长 108 B、CRC16=0x9F14、RSSI -50 dBm、退避 1 s、输入约 660 token/输出约 460 token（示例单价折算 USD 0.00075） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-inplace-002 的版本、链接与复查周期 |

### 10 条具体事实（D10-inplace-002）

- **事实 1：** 寄存器表按（型号, 外设, 寄存器, 地址）建结构化索引，同时保留原文页/章节。（D10-inplace-002）
- **事实 2：** 位域表要保留 bit 范围、名称、访问类型与复位值，解析失败标记人工复核。（D10-inplace-002）
- **事实 3：** 不同型号手册分开索引，检索时强制过滤型号，防止地址串用。（D10-inplace-002）
- **事实 4：** 答案必须带手册名/版本/章节，并提示以最新勘误为准。（D10-inplace-002）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D10-inplace-002）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D10-inplace-002）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D10-inplace-002）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D10-inplace-002）
- **事实 9：** 索引数据手册/参考手册中的寄存器表、位域与复位值，按型号隔离：本页采用 BLE GATT/GAP 连接与通知 作为落地对象，示例值均标注条件（D10-inplace-002）
- **事实 10：** 种子 324 示例：帧长 92 B、CRC16=0x0404、RSSI -89 dBm、退避 16 s、输入约 644 token/输出约 444 token（示例单价折算 USD 0.000726）（D10-inplace-002）

### 对象拆解与边界（D10-inplace-002）

D10-inplace-002 记录的对象为 BLE GATT/GAP 连接与通知，主验证命令 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head`；本文用 寄存器手册索引 组织事实、操作与反例，种子 340 示例：帧长 108 B、CRC16=0x9F14、RSSI -50 dBm、退避 1 s、输入约 660 token/输出约 460 token（示例单价折算 USD 0.00075）。（记录 S0324-1833/1） 若日志或抓包与预期不符，先复核 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 与版本信息，再调整假设（D10-inplace-002）。（记录 S0324-1833/2）

具体到 D10-inplace-002：不同型号手册分开索引，检索时强制过滤型号，防止地址串用。（D10-inplace-002）。 复核 D10-inplace-002 时逐字确认：ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D10-inplace-002）（S0324-1833）。 复核清单第 D10-inplace-002 项：CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D10-inplace-002）（编号 S0324-1833）。

另一条可核验信息：连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D10-inplace-002）；它决定 BLE GATT/GAP 连接与通知 的排错顺序与回退点（D10-inplace-002 / S0324-1833）（补充：见「RAG 防幻觉与拒答策略」）。 面向 BLE GATT/GAP 连接与通知 的交叉验证：种子 324 示例：帧长 92 B、CRC16=0x0404、RSSI -89 dBm、退避 16 s、输入约 644 token/输出约 444 token（示例单价折算 USD 0.000726）（D10-inplace-002），与 S0324-1833 对应的日志/抓包时间窗一并归档（D10-inplace-002）。 本页 S0324-1833 复算样例：0x9F14（CRC16）、108 B 载荷、-50 dBm、1 s、660/460 token、USD 0.00075，记录于 D10-inplace-002。

风险前置检查：型号混用返回错误地址；同时避免 位域表解析错位。两项都要写成失败注入或回归用例（补充：见「RAG 防幻觉与拒答策略」）。（记录 S0324-1833/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S0324-1833/4）

将 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F 列为 D10-inplace-002 的必填证据（编号 S0324-1833）。 从风险控制角度，nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流；在 D10-inplace-002 中把它写成失败注入或回归用例（S0324-1833）。 将 典型故障现象：写特征返回 ATT 0x0D 列为 D10-inplace-002 的必填证据（编号 S0324-1833）。 示例值核对行（D10-inplace-002 / S0324-1833）：108 B、CRC16=0x9F14、-50 dBm、退避 1 s、token 660/460、费用 USD 0.00075。

页面 D10-inplace-002 以 BLE GATT/GAP 连接与通知 为中心，不做范围外改动；主线 寄存器手册索引，种子 340 示例：帧长 108 B、CRC16=0x9F14、RSSI -50 dBm、退避 1 s、输入约 660 token/输出约 460 token（示例单价折算 USD 0.00075）。（记录 S0324-1833/5） 示例值核对行（D10-inplace-002 / S0324-1833）：108 B、CRC16=0x9F14、-50 dBm、退避 1 s、token 660/460、费用 USD 0.00075。 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「RAG 防幻觉与拒答策略」）。（记录 S0324-1833/6）

复核清单第 D10-inplace-002 项：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms（编号 S0324-1833）。 执行 寄存器手册索引 时注意：日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024；最终由 D10-inplace-002 的清单核验（S0324-1833）。 记录 D10-inplace-002 的关键前提：建结构化寄存器库+全文索引；对应 S0324-1833 的证据文件。

### 核心操作要点（8 条）（D10-inplace-002）

1. **范围与完成定义。** 「RAG 防幻觉与拒答策略」的第一约束是边界：对象 BLE GATT/GAP 连接与通知，方法 寄存器手册索引，禁止把示例值当实测，任何范围外优化另立任务。 记录 D10-inplace-002：对象 BLE GATT/GAP 连接与通知，方法 寄存器手册索引，验收命令 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head`。
2. **输入证据与上下文。** 把 Bluetooth SIG 规范页 的适用版本、章节与本地 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 rag-register-manual-index，来源锚点 Bluetooth SIG 规范页，算例/预算 种子 340 示例：帧长 108 B、CRC16=0x9F14、RSSI -50 dBm、退避 1 s、输入约 660 token/输出约 460 token（示例单价折算 USD 0.00075）。
3. **事实参数与口径。** 参数与寄存器以 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 为准，写清单位、位宽与条件（如 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节）；涉及写 1 清除/只读位需回读确认。 核验口径 D10-inplace-002：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D10-inplace-002：先执行 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 型号过滤生效 与异常路径；保留 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D10-inplace-002）：型号过滤生效；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D10-inplace-002）：型号混用返回错误地址；次级风险 位域表解析错位。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D10-inplace-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D10-inplace-002）：下次重跑 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D10-inplace-002）

以下命令按 BLE GATT/GAP 连接与通知 与 寄存器手册索引 的路径改写后执行，输出与版本需保存到证据目录（记录 D10-inplace-002）（补充：见「RAG 防幻觉与拒答策略」）。

```bash
pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head
python3 tools/reg_index.py --model stm32g4 --periph ADC --reg ADC_CR
python3 -m tools.rag_eval --suite register --topk 5
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 340 示例：帧长 108 B、CRC16=0x9F14、RSSI -50 dBm、退避 1 s、输入约 660 token/输出约 460 token（示例单价折算 USD 0.00075）
sha256sum evidence_D10-inplace-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-inplace-002）

```json
{
  "topic": "rag-register-manual-index",
  "domain": "ble-gatt",
  "steps": [
    "提取 PDF 表格与标题，按芯片型号分区。",
    "建结构化寄存器库+全文索引。"
  ],
  "checks": [
    "型号过滤生效",
    "寄存器抽样一致",
    "无结果明确拒答"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D10-inplace-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「RAG 防幻觉与拒答策略」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「RAG 防幻觉与拒答策略」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「RAG 防幻觉与拒答策略」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「RAG 防幻觉与拒答策略」核对：型号过滤生效 | 是否满足「型号过滤生效」 | 命令 `pdftotext -layout stm32g4_rm0440.pdf - \|… | 通过 / 需复核（D10-inplace-002） |
| 检查维度 5 | 「RAG 防幻觉与拒答策略」核对：寄存器抽样一致 | 是否满足「寄存器抽样一致」 | 命令 `pdftotext -layout stm32g4_rm0440.pdf - \|… | 通过 / 需复核（D10-inplace-002） |

## 预算与权限边界表（D10-inplace-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 660 token / 输出约 460 token | 按示例单价折算 USD 0.00075；种子 340 示例：帧长 108 B、CRC16=0x9F14、RSSI -50 dBm、退避 1 s、输入约 660 token/输出约 460 token（示例单价折算 USD 0.00075） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -50 dBm，帧长 108 B，CRC16=0x9F14 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-inplace-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反模式提醒（D10-inplace-002）

- **误区 1：** 把「型号混用返回错误地址」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-inplace-002）。 纠正：位域表解析错位（记录 D10-inplace-002）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页 的适用版本/章节需与 BLE GATT/GAP 连接与通知 匹配（D10-inplace-002）。 纠正：旧手册版本未标注（记录 D10-inplace-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 位域表解析错位，必须保留失败输出与 diff（D10-inplace-002）。 纠正：没有结果时编造寄存器（记录 D10-inplace-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 340 示例：帧长 108 B、CRC16=0x9F14、RSSI -50 dBm、退避 1 s、输入约 660 token/输出约 460 token（示例单价折算 USD 0.00075） 仅作口径说明，上板需仪器与环境记录（D10-inplace-002）。 纠正：连接参数与手机策略不兼容导致监督超时（记录 D10-inplace-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-inplace-002）。 纠正：CCCD 没有写入或写入了错误句柄（记录 D10-inplace-002）。

### 放行检查（D10-inplace-002）

- [ ] 型号过滤生效（D10-inplace-002）
- [ ] 寄存器抽样一致（D10-inplace-002）
- [ ] 无结果明确拒答（D10-inplace-002）
- [ ] 答案附章节/版本（D10-inplace-002）
- [ ] 连接保持 10 min 无断开（D10-inplace-002）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D10-inplace-002）
- [ ] 已保存 `pdftotext -layout stm32g4_rm0440.pdf - | grep -n 'ADC_CR' | head` 的原始输出、退出码与版本/日期…（D10-inplace-002）
- [ ] 已核对 Bluetooth SIG 规范页 的适用版本/章节并标注来源（D10-inplace-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-inplace-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-inplace-002）

### 关联页面（D10-inplace-002）

- R05 对应新增页：[r05-002-rag-register-manual-index.md](r05-002-rag-register-manual-index.md)
- 同模块关联：[r01-006-datasheet-retrieval.md](r01-006-datasheet-retrieval.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

### 来源与核验日期（D10-inplace-002）

以下来源用于「RAG 防幻觉与拒答策略」R05 原位补充的口径核对（记录 D10-inplace-002），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-002）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-002）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-002）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-002）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-inplace-002）
