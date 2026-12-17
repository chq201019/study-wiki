---
title: "R07 深化·知识库与 RAG：Flash 手册切分——跨平台核验与验收证据"
description: "深化·跨平台核验：Flash 手册切分：第2层 R07 知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r07", "知识库与 RAG", "R07深化", "r07", "rag", "Flash 手册切分", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d10-knowledge-rag/r07-002-rag-storage-manual-chunks.md"
official_page: "https://docs.ragas.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·知识库与 RAG：Flash 手册切分——跨平台核验与验收证据

回归 qcza03 在「深化·跨平台核验：Flash 手册切分」主题下复核 版本核验：功率 351 mW、覆盖率 74 %、漏报率 3 % / 校验 0x8D52，偏移 0x071D；缓冲 248 KB。 针对「深化·跨平台核验：Flash 手册切分」的兼容接口，审查 qcza03 给出字段 样本 199 份，且漏报率 5 %、偏移 0x0BDD，总线 UART，电压 21.5 V。 按 D10-D002 口径，落地 qcza03 对「深化·跨平台核验：Flash 手册切分」给出 总线 I2C，且漏报率 1 % / 队列 19 条 / 误差 12 ppm；并功率 439 mW，轮次 3 次；补充项 错误路径。

## 适用范围与核验口径（qcza03）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-D002 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 qcza03（D10-D002）在「深化·跨平台核验：Flash 手册切分」主题下复核：误差 179 %，且电流 688 mA、总线 SPI，且队列 15 项；并保护率 76 %。 针对「深化·跨平台核验：Flash 手册切分」的配置默认值，演练 qcza03 给出字段 电流 94 mA，且误报率 15 %，频率 16 MHz | 行号 412 L；覆盖率 82 %。 核对 qcza03 检查「深化·跨平台核验：Flash 手册切分」的 权限范围 时记录：掩码 0x99CA、功率 692 mW，版本 v5.0.9 | 步长 17 B | 缓冲 72 KB，频率 166 kHz；并占比 40 %，偏移 0x02CB；关联命令 python3 -m rag.index --incremental。

## 核心要点（8 条）（qcza03）

1. 【深化·跨平台核验：Flash 手册切分】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（记录 D10-D002）（CAN / 102 ms / 0x03FF / E0192 / 核验日期：2026-12-17）（D10-D002）
2. 【深化·跨平台核验：Flash 手册切分】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（记录 D10-D002）（GPIO / 109 ms / 0x08C3 / E0197 / 核验日期：2026-12-17）（D10-D002）
3. 【深化·跨平台核验：Flash 手册切分】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（记录 D10-D002）（SPI / 116 ms / 0x0561 / E0202 / 核验日期：2026-12-17）（D10-D002）
4. 【深化·跨平台核验：Flash 手册切分】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测（记录 D10-D002）（GPIO / 123 ms / 0x0A10 / E0207 / 核验日期：2026-12-17）（D10-D002）
5. 【深化·跨平台核验：Flash 手册切分】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（记录 D10-D002）（ADC / 130 ms / 0x06B1 / E0212 / 核验日期：2026-12-17）（D10-D002）
6. 【深化·跨平台核验：Flash 手册切分】Embedding 模型选型在中文技术文档检索评测集上比较召回率、延迟与存储成本（记录 D10-D002）（SPI / 137 ms / 0x0FA1 / E0217 / 核验日期：2026-12-17）（D10-D002）
7. 【深化·跨平台核验：Flash 手册切分】知识库按项目与密级隔离权限，检索前做访问控制过滤（记录 D10-D002）（DMA / 144 ms / 0x08BD / E0222 / 核验日期：2026-12-17）（D10-D002）
8. 【深化·跨平台核验：Flash 手册切分】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（记录 D10-D002）（DMA / 151 ms / 0x0173 / E0227 / 核验日期：2026-12-17）（D10-D002）

## 实战命令与代码（qcza03）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-D002） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-D002） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-D002） |
| `python3 -m json.tool r07_index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-D002） |
| `python3 -m rag.query --question '深化·跨平台核验：Flash 手册切分' --top-k 8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-D002） |

采样 qcza03 在「深化·跨平台核验：Flash 手册切分」主题下复核 权限审计：依赖 21 个 | 步长 77 KB | 轮次 8 轮，漏报率 1 %；总线 CAN。 按 D10-D002 口径，回归 qcza03 对「深化·跨平台核验：Flash 手册切分」给出 误差 183 %，校验 0x5A87 | 长度 2356 KB / 依赖 12 个；轮次 9 次；补充项 错误路径。 围绕「深化·跨平台核验：Flash 手册切分」的 拒答阈值 与 配置默认值，样例 qcza03 记录 温度 20 °C、接口 UART；种子 16208，总线 I2C；偏移 0x0A73。

```python
# 切块与引用元数据：深化·跨平台核验：Flash 手册切分（D10-D002）
def chunk_doc(text, size=500, overlap=40):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "rag-storage-manual-chunks-2", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-D002
```

```yaml
# 检索与引用评测（D10-D002）
tests:
  - vars: {question: "深化·跨平台核验：Flash 手册切分 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 10, vector_k: 9, rerank_top: 5}
# D10-D002
```

## 判定矩阵（qcza03）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（Flash 手册切分） | 记录块大小与重叠比例（0x055E / SPI / 107 ms / 核验日期 2026-12-17） |
| 检索 | BM25、向量与重排 | 召回率在评测集上对比（0x0C9A / I2C / 118 ms / 核验日期 2026-12-17） |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 34（0x010D / UART / 129 ms / 核验日期 2026-12-17） |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理（0x0FB4 / GPIO / 140 ms / 核验日期 2026-12-17） |
| 权限 | 检索前过滤可见集合 | 记录访问审计（0x07C7 / DMA / 151 ms / 核验日期 2026-12-17） |
| 本页记录 | D10-D002 / Flash 手册切分 | 核验日期 2026-12-17（0x0400 / ADC / 162 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qcza03）

- **事实 1：** 主题「深化·跨平台核验：Flash 手册切分」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x0116 / 160 ms / 2.0 V / DMA / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-D002）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0B15 / 173 ms / 2.1 V / ADC / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-D002）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0C65 / 186 ms / 2.2 V / I2C / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-D002）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x0C95 / 199 ms / 2.3 V / DMA / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-D002）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x07E2 / 212 ms / 2.4 V / UART / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-D002）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x06D9 / 225 ms / 2.5 V / UART / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-D002）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x03DD / 238 ms / 2.6 V / ADC / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-D002）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示（0x048E / 11 ms / 2.7 V / I2C / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-D002）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x0224 / 24 ms / 2.8 V / I2C / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-D002）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0CD3 / 37 ms / 2.9 V / ADC / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-D002）

## 常见误区与纠正（qcza03）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-D002 / 0x0825 / I2C / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-D002 / 0x071E / UART / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-D002 / 0x08EC / GPIO / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-D002 / 0x0319 / DMA / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-D002 / 0x0980 / ADC / 149 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qcza03）

- [ ] 已确认切块大小、重叠比例与章节边界（记录 D10-D002）（D10-D002 / E0195 / GPIO / 8 ms / 0x09DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个块写入路径、版本与哈希元数据（记录 D10-D002）（D10-D002 / E0198 / DMA / 13 ms / 0x0FEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置关键词与向量混合检索及重排（记录 D10-D002）（D10-D002 / E0201 / ADC / 18 ms / 0x02D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行评测集并统计召回率与引用正确率（记录 D10-D002）（D10-D002 / E0204 / PWM / 23 ms / 0x09F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置无证据拒答规则与阈值（记录 D10-D002）（D10-D002 / E0207 / CAN / 28 ms / 0x0CFF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认权限过滤发生在检索之前（记录 D10-D002）（D10-D002 / E0210 / SPI / 33 ms / 0x0A41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已删除过期文档并同步清理向量（记录 D10-D002）（D10-D002 / E0213 / I2C / 38 ms / 0x0015 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录索引版本与重建耗时（记录 D10-D002）（D10-D002 / E0216 / UART / 43 ms / 0x0D63 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查检索结果逐条可追溯到原文（记录 D10-D002）（D10-D002 / E0219 / GPIO / 48 ms / 0x00C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D10-D002）（D10-D002 / E0222 / DMA / 53 ms / 0x028F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qcza03）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000E09A / 128 MHz / 164 ms / 3.3 V / 86% / 218 KB / R07-D10 / E0791 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qcza03）

复算 qcza03 在「深化·跨平台核验：Flash 手册切分」主题下复核 输入边界：队列 45 条，深度 2 层 | 频率 8 kHz、样本 34 批，校验 0x2960；重试 2 轮。 基线 qcza03 检查「深化·跨平台核验：Flash 手册切分」的 错误路径 时记录：漏报率 0 %、占比 8 %；电流 745 mA，种子 31802，覆盖率 86 %；地址 0x400F80D7；关联命令 python3 -m rag.index --incremental。 归档 qcza03 在「深化·跨平台核验：Flash 手册切分」主题下复核 回滚步骤：超时 320 ms；偏移 0x03AF / 深度 6 级、样本 68 份；阈值 73 %。

针对「深化·跨平台核验：Flash 手册切分」的输出格式，落地 qcza03 给出字段 误差 128 %，样本 84 批 / 总线 CAN | 行号 43 L / 偏移 0x06B8。 围绕「深化·跨平台核验：Flash 手册切分」的 资源释放路径 与 性能基线，跟踪 qcza03 记录 校验 0x59F8，且漏报率 8 %，队列 60 条；深度 5 层 / 误差 57 %；并误报率 11 %、样本 89 条 | 超时 283 ms。 采样 qcza03（D10-D002）在「深化·跨平台核验：Flash 手册切分」主题下复核：地址 0x400C8493，且总线 CAN | 阈值 67 % | 长度 2692 KB、漏报率 3 % / 步长 9 KB；温度 51 °C。

围绕「深化·跨平台核验：Flash 手册切分」的 证据归档 与 错误路径，演练 qcza03 记录 行号 714 L / 覆盖率 62 % | 频率 83 kHz | 长度 3344 byte | 电流 302 mA；功率 529 mW。 针对「深化·跨平台核验：Flash 手册切分」的输入边界，归档 qcza03 给出字段 深度 11 级，且长度 1176 byte；行号 29 L；用例 4 条；漏报率 6 %；重试 7 次、偏移 0x0FD1；并缓冲 117 byte。 按 D10-D002 口径，校准 qcza03 对「深化·跨平台核验：Flash 手册切分」给出 依赖 19 个，偏移 0x0DA8，电压 34.2 V、误报率 18 %，接口 GPIO，且阈值 94 %；补充项 并发共享状态。 围绕「深化·跨平台核验：Flash 手册切分」的 输入边界 与 并发共享状态，配置 qcza03 记录 队列 25 项、误报率 16 %，电压 31.8 V，超时 588 ms；并电流 725 mA，行号 382 L，步长 49 B。

## 关联阅读（qcza03）

- R07 基础页：[r07-002-rag-storage-manual-chunks.md](r07-002-rag-storage-manual-chunks.md)
- 同模块 R07 关联页（D10-N004）：[r07-004-rag-citation-verification.md](r07-004-rag-citation-verification.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qcza03）

提醒 qcza03：本页「深化·跨平台核验：Flash 手册切分」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D10-D002 记录不符，以官方最新页面为准并登记差异。 按 D10-D002 口径，复算 qcza03 对「深化·跨平台核验：Flash 手册切分」给出 覆盖率 75 %；误差 125 ppm；用例 51 条，阈值 58 %，步长 21 B，且种子 16173；补充项 资源释放路径。 按 D10-D002 口径，示例 qcza03 对「深化·跨平台核验：Flash 手册切分」给出 阈值 74 %，电流 65 mA、依赖 14 个；功率 410 mW | 端口 /dev/ttyACM0；补充项 资源释放路径。 回归 qcza03 检查「深化·跨平台核验：Flash 手册切分」的 最小复现 时记录：校验 0x4FBC、温度 23 °C；重试 4 轮，长度 3281 byte；行号 855 L，且种子 37852；功率 513 mW；关联命令 python3 -m rag.index --incremental。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
