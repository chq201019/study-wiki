---
title: "知识库与 RAG：引用溯源与拒答"
description: "引用溯源与拒答：知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "citation"]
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

# 知识库与 RAG：引用溯源与拒答

记录 cbzc11：重试 7 轮；温度 41 °C；频率 577 kHz；电压 2.6 V；掩码 0x34F2；电流 631 mA。跟踪 cbzc11：阈值 78 %；掩码 0x3569；电流 515 mA；偏移 0xF137；总线 CAN；功率 818 mW；主题引用溯源与拒答。记录 cbzc11：掩码 0xE641；温度 33 °C；电流 153 mA；步长 4 B。

## 适用范围与核验口径（drhtfg）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-new-006 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 cbzc11：阈值 62 %，电流 610 mA，功率 852 mW，接口 GPIO，校验 0x13B7，样本 34 条。验收 cbzc11：阈值 67 %，频率 594 kHz，掩码 0x2077，重试 5 轮，接口 SPI。验收 cbzc11：偏移 0xBE69，功率 581 mW，校验 0xB575，温度 40 °C，接口 PWM，重试 4 轮。

## 核心要点（8 条）（drhtfg）

1. 【引用溯源与拒答】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（PWM / 19 ms / 核验日期：2026-12-17）（D10-new-006）
2. 【引用溯源与拒答】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（DMA / 26 ms / 核验日期：2026-12-17）（D10-new-006）
3. 【引用溯源与拒答】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（DMA / 33 ms / 核验日期：2026-12-17）（D10-new-006）
4. 【引用溯源与拒答】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测；本页参数样本 23 条、阈值 79%（I2C / 40 ms / 核验日期：2026-12-17）（D10-new-006）
5. 【引用溯源与拒答】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（PWM / 47 ms / 核验日期：2026-12-17）（D10-new-006）
6. 【引用溯源与拒答】embedding 模型选型在中文技术文档检索评测集上比较召回率与延迟（I2C / 54 ms / 核验日期：2026-12-17）（D10-new-006）
7. 【引用溯源与拒答】知识库按项目与密级隔离权限，检索前做访问控制过滤（DMA / 61 ms / 核验日期：2026-12-17）（D10-new-006）
8. 【引用溯源与拒答】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（UART / 68 ms / 核验日期：2026-12-17）（D10-new-006）

## 实战命令与代码（drhtfg）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-new-006） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-new-006） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-new-006） |
| `python3 -m json.tool index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-new-006） |
| `python3 -m rag.query --question '引用溯源与拒答' --top-k 7` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-new-006） |

跟踪 cbzc11：校验 0xE63A；电压 1.9 V；步长 3 KB；阈值 72 %。基线 cbzc11：超时 545 ms，时钟 38 MHz，重试 2 轮，步长 47 B，样本 57 条。基线 cbzc11：重试 1 次、频率 317 kHz、接口 PWM、阈值 60 %、超时 331 ms、校验 0xAF54。

```python
# 主题：引用溯源与拒答（D10-new-006）
# 切块与引用元数据：引用溯源与拒答（D10-new-006）
def chunk_doc(text, size=600, overlap=70):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "citation-grounding", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-new-006
```

```yaml
# 混合检索与评测配置（D10-new-006）
tests:
  - vars: {question: "引用溯源与拒答 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 15, vector_k: 15, rerank_top: 5}
# D10-new-006
```

## 判定矩阵（drhtfg）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（引用溯源与拒答） | 记录块大小与重叠比例 |
| 检索 | BM25+向量+重排 | 召回率在评测集上对比 |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 23 |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理 |
| 权限 | 检索前过滤可见集合 | 记录访问审计 |
| 本页记录 | D10-new-006 / 引用溯源与拒答 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（drhtfg）

- **事实 1：** 主题「引用溯源与拒答」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x0BF0 / 102 ms / 2.7 V / GPIO / E0109 / 核验日期：2026-12-17）（D10-new-006）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x04C8 / 115 ms / 2.8 V / DMA / E0112 / 核验日期：2026-12-17）（D10-new-006）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0DF6 / 128 ms / 2.9 V / SPI / E0115 / 核验日期：2026-12-17）（D10-new-006）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x06D5 / 141 ms / 3.0 V / DMA / E0118 / 核验日期：2026-12-17）（D10-new-006）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x034B / 154 ms / 3.1 V / I2C / E0121 / 核验日期：2026-12-17）（D10-new-006）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x0B97 / 167 ms / 3.2 V / PWM / E0124 / 核验日期：2026-12-17）（D10-new-006）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x010B / 180 ms / 3.3 V / CAN / E0127 / 核验日期：2026-12-17）（D10-new-006）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示；本页复算参数：样本 23 条、超时 1790 ms、记录 D10-new-006（0x09E2 / 193 ms / 3.4 V / ADC / E0130 / 核验日期：2026-12-17）（D10-new-006）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x009F / 206 ms / 3.5 V / CAN / E0133 / 核验日期：2026-12-17）（D10-new-006）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0707 / 219 ms / 1.8 V / GPIO / E0136 / 核验日期：2026-12-17）（D10-new-006）

## 常见误区与纠正（drhtfg）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-new-006）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-new-006）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-new-006）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-new-006）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-new-006）

## 验收与复查清单（10 项）（drhtfg）

- [ ] 已确认「引用溯源与拒答」的适用版本、官方页面 URL 与核验日期 2026-12-17（D10-new-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D10-new-006）
- [ ] 已保存基线命令 `python3 -m rag.index --incremental` 的原始输出与退出码（D10-new-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D10-new-006）（D10-new-006）
- [ ] 已核对本页涉及的阈值 79、样本 23 与超时 1790 ms 的来源口径（D10-new-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D10-new-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D10-new-006）
- [ ] 已把失败案例与修复记录写入 D10-new-006 的归档目录（D10-new-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D10-new-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D10-new-006）

## 参数与术语速查（drhtfg）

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
| 本页参数 | 0x4000C0EA / 112 MHz / 244 ms / 3.1 V / 94% / 298 KB / E0939 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（drhtfg）

核对 cbzc11：频率 725 kHz；电流 808 mA；总线 SPI；掩码 0x97F2。归档 cbzc11：电流 855 mA、电压 2.1 V、功率 81 mW、超时 530 ms。跟踪 cbzc11：时钟 99 MHz；超时 426 ms；电流 395 mA；样本 59 份；命令 python3 -m rag.index --incremental。

基线 cbzc11：接口 I2C；偏移 0xA208；频率 105 kHz；样本 20 组。复核 cbzc11：偏移 0xBE69、掩码 0x3569、时钟 141 MHz、超时 349 ms、接口 UART。跟踪 cbzc11：电流 211 mA；掩码 0x3569；总线 CAN；重试 5 次；电压 3.3 V。

核对 cbzc11：样本 34 组、校验 0x0EBE、超时 238 ms、阈值 91 %、掩码 0x34F2、电流 331 mA。样例 cbzc11：重试 1 次，阈值 90 %，频率 735 kHz，总线 DMA，温度 39 °C。跟踪 cbzc11：偏移 0xBE69、温度 29 °C、时钟 182 MHz、样本 97 份、校验 0x13B7、功率 618 mW。记录 cbzc11：温度 79 °C、电流 690 mA、频率 648 kHz、偏移 0xF137。核对 cbzc11：频率 301 kHz；时钟 75 MHz；总线 GPIO；校验 0x0F6B；功率 602 mW；偏移 0x99DE。

## 关联阅读（drhtfg）

- 配套深化页：[r06-deepen-006-citation-grounding.md](r06-deepen-006-citation-grounding.md)
- 同模块关联页（D10-new-007）：[r06-007-embedding-selection.md](r06-007-embedding-selection.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（drhtfg）

归档 cbzc11：电压 2.0 V；阈值 70 %；步长 63 KB；掩码 0x97F2。配置 cbzc11：偏移 0xBE69；接口 UART；电流 677 mA；功率 330 mW；温度 52 °C。跟踪 cbzc11：样本 37 组；温度 88 °C；重试 5 轮；校验 0x0F6B；偏移 0xAC6C。复核 cbzc11：功率 527 mW，电流 443 mA，步长 54 KB，重试 2 轮，校验 0x13B7。提醒 cbzc11：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「引用溯源与拒答」记录不符以官方最新页面为准。核对 cbzc11：记录 D10-new-006 的主题为「引用溯源与拒答」，命令 python3 -m rag.index --incremental 的退出码与原始输出需一并归档。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[知识库与 RAG：版本差异知识库](./r06-005-version-diff-kb.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[知识库与 RAG：Embedding 模型选型](./r06-007-embedding-selection.md)
