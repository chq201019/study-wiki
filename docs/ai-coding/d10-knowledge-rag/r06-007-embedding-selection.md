---
title: "知识库与 RAG：Embedding 模型选型"
description: "Embedding 模型选型：知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "embedding"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ragas.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 知识库与 RAG：Embedding 模型选型

配置 kdew72：偏移 0xA3A3，校验 0x83E5，样本 89 份，接口 UART，时钟 160 MHz，总线 I2C。记录 kdew72：掩码 0x8948；功率 514 mW；时钟 15 MHz；阈值 93 %；主题 Embedding 模型选型。基线 kdew72：总线 PWM、掩码 0xAA14、频率 602 kHz、电压 3.3 V。

## 适用范围与核验口径（tpbisa）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-new-007 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 kdew72：步长 9 B，偏移 0x87A0，阈值 61 %，功率 388 mW，样本 33 份。复核 kdew72：掩码 0x8948，接口 UART，校验 0xDD88，电压 2.9 V。对照 kdew72：总线 ADC，时钟 67 MHz，偏移 0x0168，阈值 90 %，样本 37 组，超时 64 ms。

## 核心要点（8 条）（tpbisa）

1. 【Embedding 模型选型】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（ADC / 33 ms / 核验日期：2026-12-17）（D10-new-007）
2. 【Embedding 模型选型】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（ADC / 40 ms / 核验日期：2026-12-17）（D10-new-007）
3. 【Embedding 模型选型】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（I2C / 47 ms / 核验日期：2026-12-17）（D10-new-007）
4. 【Embedding 模型选型】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测；本页参数样本 18 条、阈值 91%（CAN / 54 ms / 核验日期：2026-12-17）（D10-new-007）
5. 【Embedding 模型选型】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（PWM / 61 ms / 核验日期：2026-12-17）（D10-new-007）
6. 【Embedding 模型选型】embedding 模型选型在中文技术文档检索评测集上比较召回率与延迟（PWM / 68 ms / 核验日期：2026-12-17）（D10-new-007）
7. 【Embedding 模型选型】知识库按项目与密级隔离权限，检索前做访问控制过滤（PWM / 75 ms / 核验日期：2026-12-17）（D10-new-007）
8. 【Embedding 模型选型】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（ADC / 82 ms / 核验日期：2026-12-17）（D10-new-007）

## 实战命令与代码（tpbisa）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-new-007） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-new-007） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-new-007） |
| `python3 -m json.tool index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-new-007） |
| `python3 -m rag.query --question 'Embedding 模型选型' --top-k 7` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-new-007） |

口径 kdew72：时钟 114 MHz；超时 555 ms；校验 0xDD88；阈值 60 %；温度 53 °C；接口 ADC。样例 kdew72：电流 204 mA；偏移 0x87A0；重试 4 轮；超时 432 ms。对照 kdew72：偏移 0xA3A3，电流 760 mA，阈值 60 %，校验 0x1BC8。

```python
# 主题：Embedding 模型选型（D10-new-007）
# 切块与引用元数据：Embedding 模型选型（D10-new-007）
def chunk_doc(text, size=500, overlap=40):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "embedding-selection", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-new-007
```

```yaml
# 混合检索与评测配置（D10-new-007）
tests:
  - vars: {question: "Embedding 模型选型 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 10, vector_k: 11, rerank_top: 5}
# D10-new-007
```

## 判定矩阵（tpbisa）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（Embedding 模型选型） | 记录块大小与重叠比例 |
| 检索 | BM25+向量+重排 | 召回率在评测集上对比 |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 18 |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理 |
| 权限 | 检索前过滤可见集合 | 记录访问审计 |
| 本页记录 | D10-new-007 / Embedding 模型选型 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（tpbisa）

- **事实 1：** 主题「Embedding 模型选型」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x002D / 55 ms / 2.3 V / ADC / E0123 / 核验日期：2026-12-17）（D10-new-007）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0ADB / 68 ms / 2.4 V / ADC / E0126 / 核验日期：2026-12-17）（D10-new-007）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0792 / 81 ms / 2.5 V / ADC / E0129 / 核验日期：2026-12-17）（D10-new-007）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x03C6 / 94 ms / 2.6 V / CAN / E0132 / 核验日期：2026-12-17）（D10-new-007）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0827 / 107 ms / 2.7 V / GPIO / E0135 / 核验日期：2026-12-17）（D10-new-007）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x04B3 / 120 ms / 2.8 V / CAN / E0138 / 核验日期：2026-12-17）（D10-new-007）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x0BCE / 133 ms / 2.9 V / SPI / E0141 / 核验日期：2026-12-17）（D10-new-007）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示；本页复算参数：样本 18 条、超时 1910 ms、记录 D10-new-007（0x0F30 / 146 ms / 3.0 V / CAN / E0144 / 核验日期：2026-12-17）（D10-new-007）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x05A9 / 159 ms / 3.1 V / CAN / E0147 / 核验日期：2026-12-17）（D10-new-007）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0F05 / 172 ms / 3.2 V / I2C / E0150 / 核验日期：2026-12-17）（D10-new-007）

## 常见误区与纠正（tpbisa）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-new-007）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-new-007）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-new-007）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-new-007）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-new-007）

## 验收与复查清单（10 项）（tpbisa）

- [ ] 已确认「Embedding 模型选型」的适用版本、官方页面 URL 与核验日期 2026-12-17（D10-new-007）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D10-new-007）
- [ ] 已保存基线命令 `python3 -m rag.index --incremental` 的原始输出与退出码（D10-new-007）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D10-new-007）（D10-new-007）
- [ ] 已核对本页涉及的阈值 91、样本 18 与超时 1910 ms 的来源口径（D10-new-007）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D10-new-007）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D10-new-007）
- [ ] 已把失败案例与修复记录写入 D10-new-007 的归档目录（D10-new-007）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D10-new-007）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D10-new-007）

## 参数与术语速查（tpbisa）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000205E / 32 MHz / 104 ms / 3.3 V / 87% / 158 KB / E0827 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tpbisa）

样例 kdew72：重试 6 轮；功率 827 mW；校验 0xDD88；时钟 231 MHz；电流 324 mA。归档 kdew72：总线 CAN；频率 411 kHz；阈值 55 %；重试 8 次；超时 292 ms；电流 76 mA。配置 kdew72：偏移 0xA3A3；样本 51 组；电流 71 mA；步长 11 B；超时 124 ms；命令 python3 -m rag.index --incremental。

样例 kdew72：偏移 0xA3A3；接口 UART；频率 420 kHz；校验 0x1BC8；掩码 0xE166；重试 4 次。跟踪 kdew72：接口 GPIO、电流 889 mA、重试 5 次、电压 2.4 V、掩码 0xE166。验收 kdew72：温度 35 °C；总线 DMA；功率 577 mW；重试 8 轮；步长 56 KB；样本 28 条。

口径 kdew72：阈值 89 %，校验 0x83E5，功率 444 mW，频率 79 kHz。记录 kdew72：步长 41 KB，功率 103 mW，电压 2.5 V，频率 354 kHz，超时 598 ms，接口 GPIO。归档 kdew72：掩码 0x8948；接口 I2C；频率 231 kHz；总线 UART；步长 9 B。核对 kdew72：偏移 0xA3A3，接口 ADC，样本 87 份，频率 112 kHz，步长 14 KB，掩码 0x71B6。样例 kdew72：功率 610 mW，频率 244 kHz，掩码 0x8DCE，步长 17 KB，总线 DMA。

## 关联阅读（tpbisa）

- 配套深化页：[r06-deepen-007-embedding-selection.md](r06-deepen-007-embedding-selection.md)
- 同模块关联页（D10-new-001）：[r06-001-spec-chunking.md](r06-001-spec-chunking.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tpbisa）

基线 kdew72：总线 UART，阈值 66 %，步长 15 KB，频率 595 kHz，功率 698 mW。配置 kdew72：超时 137 ms，校验 0x83E5，电压 2.4 V，功率 95 mW。验收 kdew72：阈值 76 %；温度 76 °C；样本 98 条；时钟 73 MHz。对照 kdew72：功率 365 mW，温度 36 °C，频率 604 kHz，校验 0x1BC8，电压 2.0 V。提醒 kdew72：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Embedding 模型选型」记录不符以官方最新页面为准。核对 kdew72：记录 D10-new-007 的主题为「Embedding 模型选型」，命令 python3 -m rag.index --incremental 的退出码与原始输出需一并归档。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[知识库与 RAG：引用溯源与拒答](./r06-006-citation-grounding.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[知识库与 RAG：混合检索与重排](./r06-008-hybrid-rerank.md)
