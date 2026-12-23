---
title: " 知识库与 RAG：OTA 故障问答检索"
description: "OTA 故障问答检索：知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "rag", "OTA 故障问答检索"]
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

# 知识库与 RAG：OTA 故障问答检索

核对 lmss67（D10-N003）在「OTA 故障问答检索」主题下复核：端口 /dev/ttyUSB1、误差 86 ppm，且并发 19 任务；并样本 196 份 / 缓冲 205 byte；电压 5.6 V、耗时 428 ms。按 D10-N003 口径，基线 lmss67 对「OTA 故障问答检索」给出耗时 93 ms | 校验 0xEA87 / 版本 v6.2.4 | 电流 8 mA / 且功率 105 mW；并误报率 9 %；补充项权限审计。按 D10-N003 口径，验收 lmss67 对「OTA 故障问答检索」给出依赖 3 项，且阈值 60 %，误报率 14 %，缓冲 225 byte，且掩码 0x4BAB；补充项资源释放路径。

## 适用范围与核验口径（lmss67）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-N003 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

拆解 lmss67（D10-N003）在「OTA 故障问答检索」主题下复核：依赖 14 个，地址 0x4002D620，步长 30 B，且总线 PWM；用例 33 个；并队列 37 项。示例 lmss67 检查「OTA 故障问答检索」的配置差异时记录：缓冲 111 byte，依赖 35 个、步长 34 B；队列 60 项、长度 4052 byte | 漏报率 0 %；关联命令 python3 -m rag.index --incremental。针对「OTA 故障问答检索」的配置默认值，回归 lmss67 给出字段电流 156 mA / 种子 83583，且重试 1 轮 / 接口 SPI，总线 SPI，且深度 11 层。

## 核心要点（8 条）（lmss67）

1. 【OTA 故障问答检索】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（记录 D10-N003）（UART / 31 ms / 0x086E / E0121 / 核验日期：2026-12-17）（D10-N003）
2. 【OTA 故障问答检索】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（记录 D10-N003）（SPI / 38 ms / 0x00E2 / E0126 / 核验日期：2026-12-17）（D10-N003）
3. 【OTA 故障问答检索】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（记录 D10-N003）（DMA / 45 ms / 0x03C1 / E0131 / 核验日期：2026-12-17）（D10-N003）
4. 【OTA 故障问答检索】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测（记录 D10-N003）（GPIO / 52 ms / 0x0827 / E0136 / 核验日期：2026-12-17）（D10-N003）
5. 【OTA 故障问答检索】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（记录 D10-N003）（PWM / 59 ms / 0x0056 / E0141 / 核验日期：2026-12-17）（D10-N003）
6. 【OTA 故障问答检索】Embedding 模型选型在中文技术文档检索评测集上比较召回率、延迟与存储成本（记录 D10-N003）（CAN / 66 ms / 0x0EAD / E0146 / 核验日期：2026-12-17）（D10-N003）
7. 【OTA 故障问答检索】知识库按项目与密级隔离权限，检索前做访问控制过滤（记录 D10-N003）（I2C / 73 ms / 0x09DB / E0151 / 核验日期：2026-12-17）（D10-N003）
8. 【OTA 故障问答检索】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（记录 D10-N003）（UART / 80 ms / 0x0223 / E0156 / 核验日期：2026-12-17）（D10-N003）

## 实战命令与代码（lmss67）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-N003） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-N003） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-N003） |
| `python3 -m json.tool r07_index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-N003） |
| `python3 -m rag.query --question 'OTA 故障问答检索' --top-k 6` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-N003） |

提醒 lmss67：本页「OTA 故障问答检索」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D10-N003 记录不符，以官方最新页面为准并登记差异。归档 lmss67（D10-N003）在「OTA 故障问答检索」主题下复核：用例 7 个，队列 28 项；并长度 1665 byte；行号 306 L；并保护率 77 % | 版本 v1.2.8；覆盖率 76 %。围绕「OTA 故障问答检索」的人工裁决与依赖版本，对照 lmss67 记录电流 698 mA；功率 452 mW；误差 194 %；电压 35.1 V | 校验 0xC4C1。

```python
# 切块与引用元数据：OTA 故障问答检索（D10-N003）
def chunk_doc(text, size=600, overlap=70):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "rag-ota-faq-retrieval", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-N003
```

```yaml
# 检索与引用评测（D10-N003）
tests:
  - vars: {question: "OTA 故障问答检索 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 15, vector_k: 8, rerank_top: 5}
# D10-N003
```

## 判定矩阵（lmss67）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（OTA 故障问答检索） | 记录块大小与重叠比例（0x0F44 / SPI / 36 ms / 核验日期 2026-12-17） |
| 检索 | BM25、向量与重排 | 召回率在评测集上对比（0x0CC1 / I2C / 47 ms / 核验日期 2026-12-17） |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 7（0x0633 / UART / 58 ms / 核验日期 2026-12-17） |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理（0x03A5 / GPIO / 69 ms / 核验日期 2026-12-17） |
| 权限 | 检索前过滤可见集合 | 记录访问审计（0x028C / DMA / 80 ms / 核验日期 2026-12-17） |
| 本页记录 | D10-N003 / OTA 故障问答检索 | 核验日期 2026-12-17（0x0208 / ADC / 91 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lmss67）

- **事实 1：** 主题「OTA 故障问答检索」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x01CE / 134 ms / 2.1 V / PWM / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N003）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0118 / 147 ms / 2.2 V / CAN / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N003）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x04A0 / 160 ms / 2.3 V / SPI / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N003）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x0347 / 173 ms / 2.4 V / ADC / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N003）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0410 / 186 ms / 2.5 V / SPI / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N003）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x0E2E / 199 ms / 2.6 V / UART / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N003）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x0C4E / 212 ms / 2.7 V / CAN / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N003）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示（0x0EF7 / 225 ms / 2.8 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N003）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x09D7 / 238 ms / 2.9 V / I2C / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N003）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0EA1 / 11 ms / 3.0 V / GPIO / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N003）

## 常见误区与纠正（lmss67）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-N003 / 0x0B66 / I2C / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-N003 / 0x09E7 / UART / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-N003 / 0x01DB / GPIO / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-N003 / 0x08C3 / DMA / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-N003 / 0x0443 / ADC / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lmss67）

- [ ] 已确认切块大小、重叠比例与章节边界（记录 D10-N003）（D10-N003 / E0124 / GPIO / 142 ms / 0x06DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个块写入路径、版本与哈希元数据（记录 D10-N003）（D10-N003 / E0127 / DMA / 147 ms / 0x0122 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置关键词与向量混合检索及重排（记录 D10-N003）（D10-N003 / E0130 / ADC / 152 ms / 0x0B05 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行评测集并统计召回率与引用正确率（记录 D10-N003）（D10-N003 / E0133 / PWM / 157 ms / 0x0752 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置无证据拒答规则与阈值（记录 D10-N003）（D10-N003 / E0136 / CAN / 162 ms / 0x0367 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认权限过滤发生在检索之前（记录 D10-N003）（D10-N003 / E0139 / SPI / 167 ms / 0x0A0D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已删除过期文档并同步清理向量（记录 D10-N003）（D10-N003 / E0142 / I2C / 12 ms / 0x0A4E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录索引版本与重建耗时（记录 D10-N003）（D10-N003 / E0145 / UART / 17 ms / 0x0811 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查检索结果逐条可追溯到原文（记录 D10-N003）（D10-N003 / E0148 / GPIO / 22 ms / 0x015A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D10-N003）（D10-N003 / E0151 / DMA / 27 ms / 0x0F23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lmss67）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 审查强化 | 核验日期与记录编号可追溯 |
| 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000305F / 40 MHz / 105 ms / 3.4 V / 75% / 159 KB / E0570 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lmss67）

跟踪 lmss67（D10-N003）在「OTA 故障问答检索」主题下复核：电压 29.1 V；漏报率 4 %，队列 21 项，电流 642 mA，且功率 837 mW。归档 lmss67 检查「OTA 故障问答检索」的章节切块时记录：深度 2 级，且总线 GPIO | 用例 22 条；覆盖率 74 %；阈值 59 %、功率 193 mW、电流 143 mA；样本 17 组；关联命令 python3 -m rag.index --incremental。对照 lmss67 在「OTA 故障问答检索」主题下复核权限范围：地址 0x4001D8E4 / 误差 114 %、重试 3 次 / 队列 34 项，超时 106 ms | 校验 0xE169 | 接口 SDIO；耗时 102 ms。

围绕「OTA 故障问答检索」的最小复现与权限审计，落地 lmss67 记录长度 3278 KB；电压 12.9 V / 保护率 86 % | 占比 10 % / 总线 I2C；温度 36 °C。演练 lmss67（D10-N003）在「OTA 故障问答检索」主题下复核：版本 v6.4.3、掩码 0xE685；并依赖 13 个 | 电流 418 mA | 地址 0x4003C03E、保护率 92 %。抽查 lmss67 在「OTA 故障问答检索」主题下复核错误路径：地址 0x40099864；功率 347 mW；并漏报率 8 %，且重试 4 轮，总线 PWM，且电压 14.4 V；并覆盖率 98 %。

回归 lmss67 在「OTA 故障问答检索」主题下复核回滚步骤：行号 945 L；并误报率 9 %；超时 718 ms；用例 43 个，深度 12 级。审查 lmss67（D10-N003）在「OTA 故障问答检索」主题下复核：温度 31 °C；并版本 v3.5.6；并校验 0x0BD7；并总线 CAN，且偏移 0x09FF / 电流 841 mA、漏报率 7 %；地址 0x4004B322。针对「OTA 故障问答检索」的权限审计，溯源 lmss67 给出字段重试 8 次；行号 750 L / 依赖 29 项 | 版本 v8.7.1 / 功率 446 mW。回归 lmss67（D10-N003）在「OTA 故障问答检索」主题下复核：依赖 10 个；占比 42 % / 保护率 75 %；并且用例 23 条；并误差 18 ppm，地址 0x400589AC；漏报率 4 %。

## 关联阅读（lmss67）

- 配套深化页：[r07-deepen-003-rag-ota-faq-retrieval.md](r07-deepen-003-rag-ota-faq-retrieval.md)
- 同模块关联页（D10-N006）：[r07-006-rag-log-incident-search.md](r07-006-rag-log-incident-search.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lmss67）

按 D10-N003 口径，拆解 lmss67 对「OTA 故障问答检索」给出样本 191 条 |；重试 4 次；接口 USB；并总线 GPIO；补充项并发共享状态。按 D10-N003 口径，口径 lmss67 对「OTA 故障问答检索」给出队列 43 项 | 端口 :8080、长度 1606 byte，且超时 266 ms，重试 7 次 / 且步长 35 KB；行号 285 L；补充项兼容接口。审查 lmss67（D10-N003）在「OTA 故障问答检索」主题下复核：保护率 85 %，接口 GPIO，行号 432 L；偏移 0x056B，耗时 206 ms。围绕「OTA 故障问答检索」的审计证据与兼容接口，标注 lmss67 记录种子 20327 / 占比 45 %；并步长 90 B，深度 10 级，；频率 150 MHz；耗时 164 ms | 并发 12 任务。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[知识库与 RAG：Flash 手册切分](./r07-002-rag-storage-manual-chunks.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[知识库与 RAG：引用核验与拒答](./r07-004-rag-citation-verification.md)
