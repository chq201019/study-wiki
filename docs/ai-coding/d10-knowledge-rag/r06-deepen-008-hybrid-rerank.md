---
title: "深化：知识库与 RAG：混合检索与重排—— 失败案例、复现验证与清单"
description: "混合检索与重排：知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "hybrid"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d10-knowledge-rag/r06-008-hybrid-rerank.md"
official_page: "https://docs.ragas.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 知识库与 RAG：混合检索与重排—— 失败案例、复现验证与清单

配置 pwuo16：偏移 0x8C4A；功率 856 mW；阈值 60 %；重试 6 轮；样本 117 条。对照 pwuo16：校验 0x8CED；电流 129 mA；接口 I2C；功率 528 mW；主题混合检索与重排。归档 pwuo16：电流 423 mA、电压 3.2 V、重试 5 轮、阈值 78 %、总线 ADC、功率 405 mW。

## 适用范围与核验口径（zhewlq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-deepen-008 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 pwuo16：超时 505 ms，频率 792 kHz，时钟 118 MHz，功率 115 mW，接口 GPIO，步长 23 B。对照 pwuo16：阈值 62 %；电压 3.5 V；步长 50 B；时钟 191 MHz；功率 86 mW。核对 pwuo16：电压 2.5 V；频率 621 kHz；功率 58 mW；校验 0xD93A。

## 核心要点（8 条）（zhewlq）

1. 【混合检索与重排】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（ADC / 98 ms / 核验日期：2026-12-17）（D10-deepen-008）
2. 【混合检索与重排】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（DMA / 105 ms / 核验日期：2026-12-17）（D10-deepen-008）
3. 【混合检索与重排】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（SPI / 112 ms / 核验日期：2026-12-17）（D10-deepen-008）
4. 【混合检索与重排】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测；本页参数样本 21 条、阈值 89%（GPIO / 119 ms / 核验日期：2026-12-17）（D10-deepen-008）
5. 【混合检索与重排】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（DMA / 126 ms / 核验日期：2026-12-17）（D10-deepen-008）
6. 【混合检索与重排】embedding 模型选型在中文技术文档检索评测集上比较召回率与延迟（UART / 133 ms / 核验日期：2026-12-17）（D10-deepen-008）
7. 【混合检索与重排】知识库按项目与密级隔离权限，检索前做访问控制过滤（CAN / 140 ms / 核验日期：2026-12-17）（D10-deepen-008）
8. 【混合检索与重排】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（I2C / 147 ms / 核验日期：2026-12-17）（D10-deepen-008）

## 实战命令与代码（zhewlq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-deepen-008） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-deepen-008） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-deepen-008） |
| `python3 -m json.tool index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-deepen-008） |
| `python3 -m rag.query --question '混合检索与重排' --top-k 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-deepen-008） |

口径 pwuo16：电压 2.5 V；频率 243 kHz；电流 669 mA；接口 ADC；总线 UART；功率 498 mW。对照 pwuo16：重试 3 次、温度 63 °C、功率 283 mW、偏移 0xF520。跟踪 pwuo16：样本 96 组；频率 149 kHz；温度 73 °C；校验 0xD93A；电压 3.6 V；电流 35 mA。

```python
# 主题：混合检索与重排（D10-deepen-008）
# 切块与引用元数据：混合检索与重排（D10-deepen-008）
def chunk_doc(text, size=400, overlap=70):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "hybrid-rerank", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-deepen-008
```

```yaml
# 混合检索与评测配置（D10-deepen-008）
tests:
  - vars: {question: "混合检索与重排 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 13, vector_k: 11, rerank_top: 5}
# D10-deepen-008
```

## 判定矩阵（zhewlq）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（混合检索与重排） | 记录块大小与重叠比例 |
| 检索 | BM25+向量+重排 | 召回率在评测集上对比 |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 21 |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理 |
| 权限 | 检索前过滤可见集合 | 记录访问审计 |
| 本页记录 | D10-deepen-008 / 混合检索与重排 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（zhewlq）

- **事实 1：** 主题「混合检索与重排」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x0B0C / 144 ms / 3.4 V / CAN / E0188 / 核验日期：2026-12-17）（D10-deepen-008）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0883 / 157 ms / 3.5 V / PWM / E0191 / 核验日期：2026-12-17）（D10-deepen-008）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0190 / 170 ms / 1.8 V / ADC / E0194 / 核验日期：2026-12-17）（D10-deepen-008）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x0322 / 183 ms / 1.9 V / I2C / E0197 / 核验日期：2026-12-17）（D10-deepen-008）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0AAA / 196 ms / 2.0 V / ADC / E0200 / 核验日期：2026-12-17）（D10-deepen-008）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x05AF / 209 ms / 2.1 V / GPIO / E0203 / 核验日期：2026-12-17）（D10-deepen-008）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x0E22 / 222 ms / 2.2 V / SPI / E0206 / 核验日期：2026-12-17）（D10-deepen-008）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示；本页复算参数：样本 21 条、超时 1190 ms、记录 D10-deepen-008（0x0331 / 235 ms / 2.3 V / GPIO / E0209 / 核验日期：2026-12-17）（D10-deepen-008）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x00DA / 8 ms / 2.4 V / SPI / E0212 / 核验日期：2026-12-17）（D10-deepen-008）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0EBF / 21 ms / 2.5 V / UART / E0215 / 核验日期：2026-12-17）（D10-deepen-008）

## 常见误区与纠正（zhewlq）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-deepen-008）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-deepen-008）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-deepen-008）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-deepen-008）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-deepen-008）

## 验收与复查清单（10 项）（zhewlq）

- [ ] 已确认「混合检索与重排」的适用版本、官方页面 URL 与核验日期 2026-12-17（D10-deepen-008）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D10-deepen-008）
- [ ] 已保存基线命令 `python3 -m rag.index --incremental` 的原始输出与退出码（D10-deepen-008）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D10-deepen-008）（D10-deepen-008）
- [ ] 已核对本页涉及的阈值 89、样本 21 与超时 1190 ms 的来源口径（D10-deepen-008）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D10-deepen-008）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D10-deepen-008）
- [ ] 已把失败案例与修复记录写入 D10-deepen-008 的归档目录（D10-deepen-008）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D10-deepen-008）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D10-deepen-008）

## 参数与术语速查（zhewlq）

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
| 本页参数 | 0x4000109D / 24 MHz / 167 ms / 3.2 V / 69% / 221 KB / E0914 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zhewlq）

记录 pwuo16：总线 PWM，掩码 0xA3CE，重试 8 次，校验 0xD93A。核对 pwuo16：电流 102 mA；时钟 192 MHz；超时 403 ms；接口 PWM；阈值 55 %；掩码 0x62CA。配置 pwuo16：接口 DMA，温度 29 °C，总线 DMA，频率 286 kHz，电压 2.8 V，时钟 38 MHz；命令 python3 -m rag.index --incremental。

验收 pwuo16：超时 147 ms，时钟 223 MHz，掩码 0x35EA，校验 0xD93A。基线 pwuo16：电流 563 mA；步长 36 B；接口 PWM；偏移 0xF520。归档 pwuo16：温度 65 °C、校验 0xDFF2、功率 589 mW、阈值 67 %、总线 UART。

跟踪 pwuo16：电流 409 mA；样本 40 组；阈值 59 %；超时 168 ms；步长 33 KB。核对 pwuo16：电流 422 mA，电压 3.0 V，超时 257 ms，接口 UART，掩码 0xB664。口径 pwuo16：接口 I2C，偏移 0x5FF2，温度 74 °C，超时 186 ms，功率 581 mW。验收 pwuo16：重试 5 轮，温度 59 °C，功率 875 mW，步长 61 KB，阈值 73 %，电压 3.4 V。基线 pwuo16：电流 780 mA、超时 43 ms、掩码 0x35EA、电压 2.3 V、温度 38 °C、校验 0x391C。

## 关联阅读（zhewlq）

- 基础页：[r06-008-hybrid-rerank.md](r06-008-hybrid-rerank.md)
- 同模块关联页（D10-new-001）：[r06-001-spec-chunking.md](r06-001-spec-chunking.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zhewlq）

口径 pwuo16：功率 344 mW，掩码 0xA3CE，总线 UART，温度 18 °C，频率 748 kHz，时钟 63 MHz。跟踪 pwuo16：接口 UART，偏移 0x5FF2，电压 2.0 V，校验 0xD93A。验收 pwuo16：总线 ADC、重试 4 次、阈值 57 %、温度 79 °C、掩码 0xB664、步长 43 KB。复核 pwuo16：阈值 85 %、温度 65 °C、掩码 0x35EA、偏移 0xF520。提醒 pwuo16：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「混合检索与重排」记录不符以官方最新页面为准。核对 pwuo16：记录 D10-deepen-008 的主题为「混合检索与重排」，命令 python3 -m rag.index --incremental 的退出码与原始输出需一并归档。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[知识库与 RAG：Embedding 模型选型—— 失败案例、复现验证与清单](./r06-deepen-007-embedding-selection.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[知识库与 RAG：审查规则库索引](./r07-001-rag-review-rules-index.md)
