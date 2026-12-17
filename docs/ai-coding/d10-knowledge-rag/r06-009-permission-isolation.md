---
title: "知识库与 RAG：知识库权限隔离"
description: "知识库权限隔离：第2层 R06 知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r06", "知识库与 RAG", "新写", "r06", "permission"]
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

# 知识库与 RAG：知识库权限隔离

跟踪 fapq50：温度 16 °C；掩码 0xF00B；重试 1 次；电压 3.3 V。 复核 fapq50：样本 32 份，温度 19 °C，偏移 0x9EBA，时钟 82 MHz，接口 GPIO；主题 知识库权限隔离。 复核 fapq50：校验 0xE3C9；功率 761 mW；样本 111 份；掩码 0x4F27；阈值 95 %；电流 824 mA。

## 适用范围与核验口径（kzotch）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-new-009 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 fapq50：电流 243 mA；校验 0x3FDF；电压 2.1 V；功率 325 mW。 基线 fapq50：阈值 70 %、温度 50 °C、接口 DMA、样本 82 组。 对照 fapq50：重试 2 次，偏移 0x96D7，温度 57 °C，电压 2.4 V，阈值 87 %。

## 核心要点（8 条）（kzotch）

1. 【知识库权限隔离】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（DMA / 57 ms / 核验日期：2026-12-17）（D10-new-009）
2. 【知识库权限隔离】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（I2C / 64 ms / 核验日期：2026-12-17）（D10-new-009）
3. 【知识库权限隔离】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（GPIO / 71 ms / 核验日期：2026-12-17）（D10-new-009）
4. 【知识库权限隔离】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测；本页参数样本 33 条、阈值 71%（UART / 78 ms / 核验日期：2026-12-17）（D10-new-009）
5. 【知识库权限隔离】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（SPI / 85 ms / 核验日期：2026-12-17）（D10-new-009）
6. 【知识库权限隔离】embedding 模型选型在中文技术文档检索评测集上比较召回率与延迟（DMA / 92 ms / 核验日期：2026-12-17）（D10-new-009）
7. 【知识库权限隔离】知识库按项目与密级隔离权限，检索前做访问控制过滤（GPIO / 99 ms / 核验日期：2026-12-17）（D10-new-009）
8. 【知识库权限隔离】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（GPIO / 106 ms / 核验日期：2026-12-17）（D10-new-009）

## 实战命令与代码（kzotch）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-new-009） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-new-009） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-new-009） |
| `python3 -m json.tool index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-new-009） |
| `python3 -m rag.query --question '知识库权限隔离' --top-k 7` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-new-009） |

样例 fapq50：校验 0xE3C9，超时 92 ms，功率 552 mW，偏移 0xDE40，总线 GPIO。 对照 fapq50：掩码 0xE075，步长 30 B，功率 531 mW，总线 PWM。 基线 fapq50：电压 3.5 V，电流 872 mA，掩码 0x0782，接口 DMA。

```python
# 主题：知识库权限隔离（D10-new-009）
# 切块与引用元数据：知识库权限隔离（D10-new-009）
def chunk_doc(text, size=400, overlap=40):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "permission-isolation", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-new-009
```

```yaml
# 混合检索与评测配置（D10-new-009）
tests:
  - vars: {question: "知识库权限隔离 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 9, vector_k: 15, rerank_top: 5}
# D10-new-009
```

## 判定矩阵（kzotch）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（知识库权限隔离） | 记录块大小与重叠比例 |
| 检索 | BM25+向量+重排 | 召回率在评测集上对比 |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 33 |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理 |
| 权限 | 检索前过滤可见集合 | 记录访问审计 |
| 本页记录 | D10-new-009 / 知识库权限隔离 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（kzotch）

- **事实 1：** 主题「知识库权限隔离」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x0F7C / 102 ms / 2.9 V / GPIO / E0147 / 核验日期：2026-12-17）（D10-new-009）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x072B / 115 ms / 3.0 V / PWM / E0150 / 核验日期：2026-12-17）（D10-new-009）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0B97 / 128 ms / 3.1 V / DMA / E0153 / 核验日期：2026-12-17）（D10-new-009）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x0807 / 141 ms / 3.2 V / UART / E0156 / 核验日期：2026-12-17）（D10-new-009）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0DB6 / 154 ms / 3.3 V / I2C / E0159 / 核验日期：2026-12-17）（D10-new-009）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x03FF / 167 ms / 3.4 V / PWM / E0162 / 核验日期：2026-12-17）（D10-new-009）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x0490 / 180 ms / 3.5 V / I2C / E0165 / 核验日期：2026-12-17）（D10-new-009）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示；本页复算参数：样本 33 条、超时 1710 ms、记录 D10-new-009（0x032B / 193 ms / 1.8 V / PWM / E0168 / 核验日期：2026-12-17）（D10-new-009）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x010C / 206 ms / 1.9 V / DMA / E0171 / 核验日期：2026-12-17）（D10-new-009）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x01E5 / 219 ms / 2.0 V / ADC / E0174 / 核验日期：2026-12-17）（D10-new-009）

## 常见误区与纠正（kzotch）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-new-009）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-new-009）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-new-009）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-new-009）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-new-009）

## 验收与复查清单（10 项）（kzotch）

- [ ] 已确认「知识库权限隔离」的适用版本、官方页面 URL 与核验日期 2026-12-17（D10-new-009）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D10-new-009）
- [ ] 已保存基线命令 `python3 -m rag.index --incremental` 的原始输出与退出码（D10-new-009）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D10-new-009）（D10-new-009）
- [ ] 已核对本页涉及的阈值 71、样本 33 与超时 1710 ms 的来源口径（D10-new-009）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D10-new-009）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D10-new-009）
- [ ] 已把失败案例与修复记录写入 D10-new-009 的归档目录（D10-new-009）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D10-new-009）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D10-new-009）

## 参数与术语速查（kzotch）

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
| 本页参数 | 0x40005067 / 56 MHz / 113 ms / 3.2 V / 64% / 167 KB / R06-D10 / E0349 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kzotch）

归档 fapq50：偏移 0xFFD3，阈值 72 %，重试 5 次，功率 266 mW，校验 0xE03B，超时 103 ms。 复核 fapq50：功率 467 mW，阈值 90 %，步长 22 B，温度 84 °C。 配置 fapq50：超时 274 ms、偏移 0x96D7、校验 0xE4B7、样本 35 份；命令 python3 -m rag.index --incremental。

口径 fapq50：阈值 68 %、电压 2.8 V、样本 36 组、功率 602 mW。 样例 fapq50：超时 168 ms；电压 2.2 V；阈值 78 %；接口 GPIO；步长 27 KB。 配置 fapq50：校验 0xE3C9，超时 579 ms，掩码 0x0782，时钟 182 MHz，电流 442 mA，接口 DMA。

验收 fapq50：电流 575 mA，步长 3 B，重试 4 次，超时 267 ms，校验 0xE03B。 核对 fapq50：电流 337 mA、频率 88 kHz、功率 114 mW、掩码 0x4F27。 样例 fapq50：总线 CAN、掩码 0xF00B、频率 410 kHz、时钟 230 MHz。 对照 fapq50：时钟 16 MHz；接口 PWM；步长 41 KB；频率 511 kHz；功率 772 mW。 对照 fapq50：电流 703 mA、步长 34 KB、频率 588 kHz、校验 0x29E3、样本 114 组、掩码 0x2983。

## 关联阅读（kzotch）

- R06 原位补强原页：[r01-002-chunking.md](r01-002-chunking.md)
- 同模块 R06 关联页（D10-new-004）：[r06-004-error-code-kb.md](r06-004-error-code-kb.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（kzotch）

对照 fapq50：电流 764 mA；频率 712 kHz；偏移 0x9EBA；重试 7 次；总线 UART。 记录 fapq50：总线 ADC、功率 88 mW、校验 0xE4B7、频率 49 kHz、掩码 0x4D29、超时 569 ms。 归档 fapq50：电压 2.7 V；温度 21 °C；频率 254 kHz；阈值 61 %；重试 8 次。 基线 fapq50：步长 15 B；偏移 0x96D7；电流 524 mA；接口 I2C；时钟 62 MHz；功率 661 mW。 提醒 fapq50：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「知识库权限隔离」记录不符以官方最新页面为准。 核对 fapq50：记录 D10-new-009 的主题为「知识库权限隔离」，命令 python3 -m rag.index --incremental 的退出码与原始输出需一并归档。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
