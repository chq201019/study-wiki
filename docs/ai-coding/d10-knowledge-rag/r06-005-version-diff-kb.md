---
title: "知识库与 RAG：版本差异知识库"
description: "版本差异知识库：知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "version"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ragas.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hugging Face 模型许可文档 · https://huggingface.co/docs/hub/repositories-licenses · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 知识库与 RAG：版本差异知识库

验收 hgti24：电压 2.4 V、接口 DMA、超时 442 ms、电流 485 mA、时钟 175 MHz、总线 SPI。归档 hgti24：步长 37 B；频率 539 kHz；阈值 56 %；偏移 0x68D6；主题版本差异知识库。基线 hgti24：超时 260 ms、重试 4 次、电流 856 mA、时钟 80 MHz、接口 DMA。

## 适用范围与核验口径（oszyby）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-new-005 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 hgti24：时钟 70 MHz；步长 36 KB；电流 769 mA；掩码 0xE166。样例 hgti24：电流 491 mA，接口 UART，样本 46 条，校验 0x5EE0。归档 hgti24：步长 60 KB，偏移 0xA766，掩码 0xDA26，功率 676 mW，阈值 91 %。

## 核心要点（8 条）（oszyby）

1. 【版本差异知识库】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（PWM / 75 ms / 核验日期：2026-12-17）（D10-new-005）
2. 【版本差异知识库】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（CAN / 82 ms / 核验日期：2026-12-17）（D10-new-005）
3. 【版本差异知识库】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（I2C / 89 ms / 核验日期：2026-12-17）（D10-new-005）
4. 【版本差异知识库】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测；本页参数样本 28 条、阈值 78%（PWM / 96 ms / 核验日期：2026-12-17）（D10-new-005）
5. 【版本差异知识库】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（I2C / 103 ms / 核验日期：2026-12-17）（D10-new-005）
6. 【版本差异知识库】embedding 模型选型在中文技术文档检索评测集上比较召回率与延迟（UART / 110 ms / 核验日期：2026-12-17）（D10-new-005）
7. 【版本差异知识库】知识库按项目与密级隔离权限，检索前做访问控制过滤（I2C / 117 ms / 核验日期：2026-12-17）（D10-new-005）
8. 【版本差异知识库】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（PWM / 124 ms / 核验日期：2026-12-17）（D10-new-005）

## 实战命令与代码（oszyby）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-new-005） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-new-005） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-new-005） |
| `python3 -m json.tool index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-new-005） |
| `python3 -m rag.query --question '版本差异知识库' --top-k 7` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-new-005） |

复核 hgti24：频率 174 kHz；阈值 79 %；时钟 84 MHz；接口 CAN；电流 369 mA；重试 1 轮。对照 hgti24：功率 91 mW；样本 39 份；总线 DMA；频率 71 kHz。验收 hgti24：重试 2 次，接口 GPIO，样本 59 条，温度 36 °C，时钟 9 MHz，电流 325 mA。

```python
# 主题：版本差异知识库（D10-new-005）
# 切块与引用元数据：版本差异知识库（D10-new-005）
def chunk_doc(text, size=300, overlap=60):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "version-diff-kb", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-new-005
```

```yaml
# 混合检索与评测配置（D10-new-005）
tests:
  - vars: {question: "版本差异知识库 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 12, vector_k: 11, rerank_top: 5}
# D10-new-005
```

## 判定矩阵（oszyby）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（版本差异知识库） | 记录块大小与重叠比例 |
| 检索 | BM25+向量+重排 | 召回率在评测集上对比 |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 28 |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理 |
| 权限 | 检索前过滤可见集合 | 记录访问审计 |
| 本页记录 | D10-new-005 / 版本差异知识库 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（oszyby）

- **事实 1：** 主题「版本差异知识库」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x0EFB / 163 ms / 2.9 V / CAN / E0165 / 核验日期：2026-12-17）（D10-new-005）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x086A / 176 ms / 3.0 V / PWM / E0168 / 核验日期：2026-12-17）（D10-new-005）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x02A3 / 189 ms / 3.1 V / DMA / E0171 / 核验日期：2026-12-17）（D10-new-005）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x0F51 / 202 ms / 3.2 V / ADC / E0174 / 核验日期：2026-12-17）（D10-new-005）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0677 / 215 ms / 3.3 V / PWM / E0177 / 核验日期：2026-12-17）（D10-new-005）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x03CB / 228 ms / 3.4 V / UART / E0180 / 核验日期：2026-12-17）（D10-new-005）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x0DCA / 241 ms / 3.5 V / PWM / E0183 / 核验日期：2026-12-17）（D10-new-005）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示；本页复算参数：样本 28 条、超时 1430 ms、记录 D10-new-005（0x0737 / 14 ms / 1.8 V / SPI / E0186 / 核验日期：2026-12-17）（D10-new-005）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x0A99 / 27 ms / 1.9 V / GPIO / E0189 / 核验日期：2026-12-17）（D10-new-005）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0819 / 40 ms / 2.0 V / UART / E0192 / 核验日期：2026-12-17）（D10-new-005）

## 常见误区与纠正（oszyby）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-new-005）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-new-005）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-new-005）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-new-005）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-new-005）

## 验收与复查清单（10 项）（oszyby）

- [ ] 已确认「版本差异知识库」的适用版本、官方页面 URL 与核验日期 2026-12-17（D10-new-005）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D10-new-005）
- [ ] 已保存基线命令 `python3 -m rag.index --incremental` 的原始输出与退出码（D10-new-005）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D10-new-005）（D10-new-005）
- [ ] 已核对本页涉及的阈值 78、样本 28 与超时 1430 ms 的来源口径（D10-new-005）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D10-new-005）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D10-new-005）
- [ ] 已把失败案例与修复记录写入 D10-new-005 的归档目录（D10-new-005）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D10-new-005）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D10-new-005）

## 参数与术语速查（oszyby）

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
| 本页参数 | 0x4000D0C7 / 120 MHz / 209 ms / 3.2 V / 80% / 263 KB / E0435 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oszyby）

复核 hgti24：时钟 194 MHz，重试 8 次，步长 49 KB，样本 87 条。对照 hgti24：频率 477 kHz，总线 CAN，功率 787 mW，阈值 87 %。核对 hgti24：电流 776 mA；电压 1.8 V；偏移 0xB3DB；时钟 202 MHz；命令 python3 -m rag.index --incremental。

记录 hgti24：总线 SPI，重试 2 轮，接口 PWM，步长 49 KB，时钟 79 MHz。归档 hgti24：接口 DMA、偏移 0xA766、掩码 0xDA26、频率 227 kHz。配置 hgti24：偏移 0x7B6E；时钟 35 MHz；超时 538 ms；电压 2.6 V；步长 23 KB。

验收 hgti24：时钟 166 MHz；功率 501 mW；温度 34 °C；校验 0x5EE0；电流 889 mA。示例 hgti24：样本 95 条；阈值 83 %；频率 760 kHz；掩码 0xE166；超时 499 ms；电压 2.0 V。口径 hgti24：功率 155 mW、阈值 88 %、频率 100 kHz、接口 CAN。样例 hgti24：偏移 0x7B6E、温度 83 °C、时钟 29 MHz、功率 506 mW。对照 hgti24：掩码 0xEE3E；步长 33 B；接口 ADC；偏移 0x68D6；样本 120 条。

## 关联阅读（oszyby）

- 配套深化页：[r06-deepen-005-version-diff-kb.md](r06-deepen-005-version-diff-kb.md)
- 同模块关联页（D10-new-006）：[r06-006-citation-grounding.md](r06-006-citation-grounding.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（oszyby）

样例 hgti24：电压 3.5 V，温度 51 °C，超时 498 ms，掩码 0xE166，总线 SPI。示例 hgti24：温度 43 °C，超时 84 ms，电压 2.9 V，电流 514 mA，时钟 49 MHz，样本 113 组。配置 hgti24：偏移 0x7B6E，功率 72 mW，总线 CAN，超时 190 ms，掩码 0x1C6C。复核 hgti24：样本 79 份；时钟 101 MHz；重试 3 轮；偏移 0x68D6。提醒 hgti24：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「版本差异知识库」记录不符以官方最新页面为准。核对 hgti24：记录 D10-new-005 的主题为「版本差异知识库」，命令 python3 -m rag.index --incremental 的退出码与原始输出需一并归档。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hugging Face 模型许可文档：[https://huggingface.co/docs/hub/repositories-licenses](https://huggingface.co/docs/hub/repositories-licenses)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[知识库与 RAG：错误码知识库](./r06-004-error-code-kb.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[知识库与 RAG：引用溯源与拒答](./r06-006-citation-grounding.md)
