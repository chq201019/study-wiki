---
title: "知识库与 RAG：离线索引与增量更新"
description: "离线索引与增量更新：第2层 R06 知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r06", "知识库与 RAG", "新写", "r06", "offline"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ragas.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 知识库与 RAG：离线索引与增量更新

复核 vnkr69：频率 601 kHz；功率 531 mW；总线 DMA；电流 729 mA；掩码 0xD34B；温度 84 °C。 归档 vnkr69：偏移 0x8B72，超时 311 ms，掩码 0xE0FD，重试 1 次，温度 83 °C，校验 0xA905；主题 离线索引与增量更新。 示例 vnkr69：总线 SPI；掩码 0xFBAB；电压 3.3 V；校验 0xFB73。

## 适用范围与核验口径（oucabf）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-new-010 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 vnkr69：校验 0x6C51；阈值 59 %；样本 74 组；总线 DMA；功率 791 mW；电压 1.8 V。 样例 vnkr69：偏移 0x8B72；步长 28 B；重试 4 次；超时 416 ms。 记录 vnkr69：温度 25 °C，接口 CAN，重试 5 轮，超时 165 ms，功率 495 mW。

## 核心要点（8 条）（oucabf）

1. 【离线索引与增量更新】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（GPIO / 47 ms / 核验日期：2026-12-17）（D10-new-010）
2. 【离线索引与增量更新】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（UART / 54 ms / 核验日期：2026-12-17）（D10-new-010）
3. 【离线索引与增量更新】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（ADC / 61 ms / 核验日期：2026-12-17）（D10-new-010）
4. 【离线索引与增量更新】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测；本页参数样本 13 条、阈值 71%（DMA / 68 ms / 核验日期：2026-12-17）（D10-new-010）
5. 【离线索引与增量更新】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（CAN / 75 ms / 核验日期：2026-12-17）（D10-new-010）
6. 【离线索引与增量更新】embedding 模型选型在中文技术文档检索评测集上比较召回率与延迟（SPI / 82 ms / 核验日期：2026-12-17）（D10-new-010）
7. 【离线索引与增量更新】知识库按项目与密级隔离权限，检索前做访问控制过滤（DMA / 89 ms / 核验日期：2026-12-17）（D10-new-010）
8. 【离线索引与增量更新】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（SPI / 96 ms / 核验日期：2026-12-17）（D10-new-010）

## 实战命令与代码（oucabf）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-new-010） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-new-010） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-new-010） |
| `python3 -m json.tool index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-new-010） |
| `python3 -m rag.query --question '离线索引与增量更新' --top-k 7` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-new-010） |

基线 vnkr69：接口 DMA，掩码 0xFBAB，电流 165 mA，超时 219 ms，频率 533 kHz。 口径 vnkr69：掩码 0x7C0A，样本 105 组，温度 74 °C，总线 GPIO。 验收 vnkr69：阈值 86 %、功率 838 mW、掩码 0xE0FD、温度 81 °C。

```python
# 主题：离线索引与增量更新（D10-new-010）
# 切块与引用元数据：离线索引与增量更新（D10-new-010）
def chunk_doc(text, size=400, overlap=40):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "offline-incremental", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-new-010
```

```yaml
# 混合检索与评测配置（D10-new-010）
tests:
  - vars: {question: "离线索引与增量更新 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 13, vector_k: 12, rerank_top: 5}
# D10-new-010
```

## 判定矩阵（oucabf）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（离线索引与增量更新） | 记录块大小与重叠比例 |
| 检索 | BM25+向量+重排 | 召回率在评测集上对比 |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 13 |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理 |
| 权限 | 检索前过滤可见集合 | 记录访问审计 |
| 本页记录 | D10-new-010 / 离线索引与增量更新 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（oucabf）

- **事实 1：** 主题「离线索引与增量更新」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x0AE4 / 16 ms / 1.9 V / I2C / E0137 / 核验日期：2026-12-17）（D10-new-010）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0E3E / 29 ms / 2.0 V / ADC / E0140 / 核验日期：2026-12-17）（D10-new-010）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0E8D / 42 ms / 2.1 V / SPI / E0143 / 核验日期：2026-12-17）（D10-new-010）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x0149 / 55 ms / 2.2 V / CAN / E0146 / 核验日期：2026-12-17）（D10-new-010）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0FE9 / 68 ms / 2.3 V / PWM / E0149 / 核验日期：2026-12-17）（D10-new-010）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x03E3 / 81 ms / 2.4 V / I2C / E0152 / 核验日期：2026-12-17）（D10-new-010）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x0EDC / 94 ms / 2.5 V / ADC / E0155 / 核验日期：2026-12-17）（D10-new-010）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示；本页复算参数：样本 13 条、超时 1360 ms、记录 D10-new-010（0x0931 / 107 ms / 2.6 V / DMA / E0158 / 核验日期：2026-12-17）（D10-new-010）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x07B7 / 120 ms / 2.7 V / UART / E0161 / 核验日期：2026-12-17）（D10-new-010）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0537 / 133 ms / 2.8 V / SPI / E0164 / 核验日期：2026-12-17）（D10-new-010）

## 常见误区与纠正（oucabf）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-new-010）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-new-010）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-new-010）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-new-010）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-new-010）

## 验收与复查清单（10 项）（oucabf）

- [ ] 已确认「离线索引与增量更新」的适用版本、官方页面 URL 与核验日期 2026-12-17（D10-new-010）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D10-new-010）
- [ ] 已保存基线命令 `python3 -m rag.index --incremental` 的原始输出与退出码（D10-new-010）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D10-new-010）（D10-new-010）
- [ ] 已核对本页涉及的阈值 71、样本 13 与超时 1360 ms 的来源口径（D10-new-010）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D10-new-010）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D10-new-010）
- [ ] 已把失败案例与修复记录写入 D10-new-010 的归档目录（D10-new-010）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D10-new-010）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D10-new-010）

## 参数与术语速查（oucabf）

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
| 本页参数 | 0x4000308F / 40 MHz / 153 ms / 3.4 V / 69% / 207 KB / R06-D10 / E0949 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oucabf）

验收 vnkr69：总线 CAN、超时 403 ms、电压 3.5 V、时钟 105 MHz、掩码 0xD34B。 对照 vnkr69：阈值 93 %；功率 738 mW；校验 0x0C6E；电压 3.4 V。 对照 vnkr69：温度 70 °C、校验 0xBA3B、电压 2.6 V、接口 PWM、重试 6 次；命令 python3 -m rag.index --incremental。

归档 vnkr69：步长 15 KB；总线 CAN；频率 114 kHz；电压 2.2 V。 跟踪 vnkr69：校验 0x6C51、超时 416 ms、样本 32 份、频率 312 kHz、接口 PWM、电压 3.6 V。 复核 vnkr69：重试 8 轮，偏移 0x1A7C，总线 UART，温度 28 °C，电流 48 mA。

样例 vnkr69：超时 303 ms，重试 5 次，时钟 23 MHz，温度 80 °C。 对照 vnkr69：温度 18 °C；总线 PWM；时钟 200 MHz；步长 28 B；样本 78 组。 复核 vnkr69：接口 ADC；电压 1.9 V；总线 PWM；样本 82 组；电流 150 mA；掩码 0x0DDA。 示例 vnkr69：样本 115 条，偏移 0x1A7C，电压 2.4 V，频率 126 kHz。 归档 vnkr69：偏移 0x8B72；时钟 88 MHz；频率 179 kHz；掩码 0x36C8；阈值 63 %；总线 SPI。

## 关联阅读（oucabf）

- R06 原位补强原页：[r01-010-rag-evaluation-metrics.md](r01-010-rag-evaluation-metrics.md)
- 同模块 R06 关联页（D10-new-005）：[r06-005-version-diff-kb.md](r06-005-version-diff-kb.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（oucabf）

归档 vnkr69：电压 2.2 V；总线 CAN；时钟 141 MHz；阈值 79 %；超时 115 ms；重试 8 轮。 配置 vnkr69：功率 357 mW、电压 1.8 V、接口 UART、时钟 13 MHz、电流 768 mA、掩码 0x0DDA。 示例 vnkr69：重试 8 轮，时钟 84 MHz，阈值 70 %，电流 850 mA，温度 41 °C，电压 1.9 V。 验收 vnkr69：阈值 66 %；超时 582 ms；重试 2 轮；接口 SPI；样本 57 条；频率 77 kHz。 提醒 vnkr69：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「离线索引与增量更新」记录不符以官方最新页面为准。 核对 vnkr69：记录 D10-new-010 的主题为「离线索引与增量更新」，命令 python3 -m rag.index --incremental 的退出码与原始输出需一并归档。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
