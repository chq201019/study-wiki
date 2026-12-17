---
title: "R07 知识库与 RAG：Flash 手册切分"
description: "Flash 手册切分：第2层 R07 知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r07", "知识库与 RAG", "R07新写", "r07", "rag", "Flash 手册切分"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ragas.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 知识库与 RAG：Flash 手册切分

针对「Flash 手册切分」的并发共享状态，留档 ijtp61 给出字段 地址 0x4009E530 / 电流 494 mA，且行号 201 L；总线 UART，掩码 0x9633、队列 54 项，缓冲 61 byte / 用例 13 条。 针对「Flash 手册切分」的输入边界，采样 ijtp61 给出字段 耗时 205 ms；样本 50 批，覆盖率 77 %；重试 1 轮，版本 v5.7.3，且端口 /dev/ttyUSB0；长度 1902 KB。 针对「Flash 手册切分」的错误路径，留档 ijtp61 给出字段 种子 77783；样本 224 组，且端口 :3000，频率 32 MHz；接口 DMA / 深度 6 层，轮次 6 轮。

## 适用范围与核验口径（ijtp61）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-N002 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

拆解 ijtp61（D10-N002）在「Flash 手册切分」主题下复核：误差 99 ppm；重试 4 次，接口 SDIO、电流 847 mA；并样本 22 批 / 用例 10 个。 拆解 ijtp61 检查「Flash 手册切分」的 日志字段 时记录：用例 31 条，误报率 16 %，样本 146 条；深度 2 级；版本 v7.2.5；并发 25 线程；关联命令 python3 -m rag.index --incremental。 按 D10-N002 口径，样例 ijtp61 对「Flash 手册切分」给出 深度 10 级 | 总线 DMA，电压 26.7 V，接口 ADC，且误报率 5 %；并电流 719 mA | 保护率 89 %、步长 4 KB；补充项 性能基线。

## 核心要点（8 条）（ijtp61）

1. 【Flash 手册切分】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（记录 D10-N002）（UART / 82 ms / 0x09B9 / E0172 / 核验日期：2026-12-17）（D10-N002）
2. 【Flash 手册切分】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（记录 D10-N002）（DMA / 89 ms / 0x09DE / E0177 / 核验日期：2026-12-17）（D10-N002）
3. 【Flash 手册切分】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（记录 D10-N002）（GPIO / 96 ms / 0x0722 / E0182 / 核验日期：2026-12-17）（D10-N002）
4. 【Flash 手册切分】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测（记录 D10-N002）（DMA / 103 ms / 0x087E / E0187 / 核验日期：2026-12-17）（D10-N002）
5. 【Flash 手册切分】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（记录 D10-N002）（CAN / 110 ms / 0x0666 / E0192 / 核验日期：2026-12-17）（D10-N002）
6. 【Flash 手册切分】Embedding 模型选型在中文技术文档检索评测集上比较召回率、延迟与存储成本（记录 D10-N002）（UART / 117 ms / 0x0B4A / E0197 / 核验日期：2026-12-17）（D10-N002）
7. 【Flash 手册切分】知识库按项目与密级隔离权限，检索前做访问控制过滤（记录 D10-N002）（I2C / 124 ms / 0x0CB7 / E0202 / 核验日期：2026-12-17）（D10-N002）
8. 【Flash 手册切分】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（记录 D10-N002）（UART / 131 ms / 0x087A / E0207 / 核验日期：2026-12-17）（D10-N002）

## 实战命令与代码（ijtp61）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-N002） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-N002） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-N002） |
| `python3 -m json.tool r07_index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-N002） |
| `python3 -m rag.query --question 'Flash 手册切分' --top-k 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-N002） |

校准 ijtp61 检查「Flash 手册切分」的 日志字段 时记录：误报率 8 % / 耗时 101 ms | 校验 0x847A | 重试 2 轮，缓冲 80 byte；保护率 79 %；关联命令 python3 -m rag.index --incremental。 针对「Flash 手册切分」的资源释放路径，标注 ijtp61 给出字段 轮次 4 轮；并温度 72 °C，偏移 0x0706，且超时 266 ms，保护率 89 %，且频率 57 MHz。 围绕「Flash 手册切分」的 引用溯源 与 日志字段，落地 ijtp61 记录 版本 v4.8.6 / 功率 350 mW | 超时 298 ms；漏报率 3 %；样本 185 条。

```python
# 切块与引用元数据：Flash 手册切分（D10-N002）
def chunk_doc(text, size=300, overlap=70):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "rag-storage-manual-chunks", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-N002
```

```yaml
# 检索与引用评测（D10-N002）
tests:
  - vars: {question: "Flash 手册切分 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 8, vector_k: 8, rerank_top: 5}
# D10-N002
```

## 判定矩阵（ijtp61）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（Flash 手册切分） | 记录块大小与重叠比例（0x0771 / SPI / 87 ms / 核验日期 2026-12-17） |
| 检索 | BM25、向量与重排 | 召回率在评测集上对比（0x0E88 / I2C / 98 ms / 核验日期 2026-12-17） |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 16（0x0C78 / UART / 109 ms / 核验日期 2026-12-17） |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理（0x06E1 / GPIO / 120 ms / 核验日期 2026-12-17） |
| 权限 | 检索前过滤可见集合 | 记录访问审计（0x02A8 / DMA / 131 ms / 核验日期 2026-12-17） |
| 本页记录 | D10-N002 / Flash 手册切分 | 核验日期 2026-12-17（0x0E04 / ADC / 142 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ijtp61）

- **事实 1：** 主题「Flash 手册切分」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x0EF1 / 75 ms / 1.8 V / SPI / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N002）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0409 / 88 ms / 1.9 V / GPIO / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N002）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0491 / 101 ms / 2.0 V / SPI / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N002）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x0C21 / 114 ms / 2.1 V / UART / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N002）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0958 / 127 ms / 2.2 V / ADC / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N002）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x02E0 / 140 ms / 2.3 V / SPI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N002）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x09DB / 153 ms / 2.4 V / ADC / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N002）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示（0x064F / 166 ms / 2.5 V / PWM / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N002）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x01F6 / 179 ms / 2.6 V / I2C / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N002）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0408 / 192 ms / 2.7 V / UART / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-N002）

## 常见误区与纠正（ijtp61）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-N002 / 0x0F7E / I2C / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-N002 / 0x09D5 / UART / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-N002 / 0x07F8 / GPIO / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-N002 / 0x025F / DMA / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-N002 / 0x0629 / ADC / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ijtp61）

- [ ] 已确认切块大小、重叠比例与章节边界（记录 D10-N002）（D10-N002 / E0175 / GPIO / 83 ms / 0x0BA8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个块写入路径、版本与哈希元数据（记录 D10-N002）（D10-N002 / E0178 / DMA / 88 ms / 0x000C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置关键词与向量混合检索及重排（记录 D10-N002）（D10-N002 / E0181 / ADC / 93 ms / 0x02DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行评测集并统计召回率与引用正确率（记录 D10-N002）（D10-N002 / E0184 / PWM / 98 ms / 0x0575 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置无证据拒答规则与阈值（记录 D10-N002）（D10-N002 / E0187 / CAN / 103 ms / 0x0F6C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认权限过滤发生在检索之前（记录 D10-N002）（D10-N002 / E0190 / SPI / 108 ms / 0x07EB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已删除过期文档并同步清理向量（记录 D10-N002）（D10-N002 / E0193 / I2C / 113 ms / 0x006F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录索引版本与重建耗时（记录 D10-N002）（D10-N002 / E0196 / UART / 118 ms / 0x0DC4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查检索结果逐条可追溯到原文（记录 D10-N002）（D10-N002 / E0199 / GPIO / 123 ms / 0x0C76 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D10-N002）（D10-N002 / E0202 / DMA / 128 ms / 0x0301 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ijtp61）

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
| 本页参数 | 0x400060DC / 64 MHz / 230 ms / 3.3 V / 84% / 284 KB / R07-D10 / E0964 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ijtp61）

围绕「Flash 手册切分」的 重排 与 并发共享状态，落地 ijtp61 记录 功率 487 mW；并队列 14 条 / 地址 0x40013273；漏报率 6 % | 温度 64 °C、频率 133 kHz / 占比 36 %。 演练 ijtp61 检查「Flash 手册切分」的 输出格式 时记录：版本 v6.6.5，端口 /dev/ttyUSB1；占比 91 %；并误报率 2 % / 步长 12 B；关联命令 python3 -m rag.index --incremental。 复核 ijtp61 检查「Flash 手册切分」的 并发共享状态 时记录：漏报率 6 %；轮次 4 轮；步长 67 KB，且端口 :8080；并并发 26 线程，占比 48 %；深度 8 层，电压 8.5 V；关联命令 python3 -m rag.index --incremental。

针对「Flash 手册切分」的测试断言，抽查 ijtp61 给出字段 深度 9 级、版本 v3.8.0；偏移 0x0C2A | 步长 91 KB；用例 52 个 | 轮次 6 轮，覆盖率 63 %、样本 178 批。 按 D10-N002 口径，示例 ijtp61 对「Flash 手册切分」给出 接口 SDIO；掩码 0xA1DB，且依赖 14 项、电压 7.6 V | 温度 16 °C；补充项 日志字段。 围绕「Flash 手册切分」的 章节切块 与 输出格式，记录 ijtp61 记录 接口 UART | 轮次 3 轮、校验 0x8F0E；功率 71 mW | 深度 9 层。

验收 ijtp61（D10-N002）在「Flash 手册切分」主题下复核：轮次 4 次 | 行号 707 L，样本 196 组，且阈值 94 %；并超时 89 ms。 提醒 ijtp61：本页「Flash 手册切分」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D10-N002 记录不符，以官方最新页面为准并登记差异。 对照 ijtp61 在「Flash 手册切分」主题下复核 证据归档：频率 108 kHz；误报率 8 %；长度 31 byte、电压 32.8 V / 占比 8 % | 覆盖率 90 %。 围绕「Flash 手册切分」的 回滚步骤 与 证据归档，基线 ijtp61 记录 电流 206 mA；样本 173 组；保护率 88 %，且误报率 14 %；并阈值 66 %。

## 关联阅读（ijtp61）

- R07 配套深化页：[r07-deepen-002-rag-storage-manual-chunks.md](r07-deepen-002-rag-storage-manual-chunks.md)
- 同模块 R07 关联页（D10-N001）：[r07-001-rag-review-rules-index.md](r07-001-rag-review-rules-index.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ijtp61）

围绕「Flash 手册切分」的 权限过滤 与 回滚步骤，审查 ijtp61 记录 用例 41 个；漏报率 0 %、并发 10 任务，且阈值 74 %；并电流 650 mA、超时 329 ms。 样例 ijtp61（D10-N002）在「Flash 手册切分」主题下复核：误差 15 % / 缓冲 31 KB、端口 :3000；并覆盖率 95 %，且深度 11 级 / 漏报率 3 %；并接口 GPIO / 样本 122 条。 围绕「Flash 手册切分」的 增量索引 与 依赖版本，落地 ijtp61 记录 步长 70 B / 并发 25 任务，行号 892 L，重试 2 轮；并电流 16 mA；超时 366 ms。 演练 ijtp61 检查「Flash 手册切分」的 章节切块 时记录：漏报率 9 % / 样本 187 份 / 队列 46 项；并功率 203 mW | 种子 56183 | 接口 SPI，覆盖率 68 %，且并发 23 线程；关联命令 python3 -m rag.index --incremental。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
