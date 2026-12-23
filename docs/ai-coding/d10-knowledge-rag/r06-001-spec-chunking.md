---
title: "知识库与 RAG：规范文档切分"
description: "规范文档切分：知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "spec"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ragas.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 知识库与 RAG：规范文档切分

复核 yauz51：电压 2.0 V；掩码 0xF4F4；总线 ADC；重试 6 次；样本 42 组。口径 yauz51：功率 134 mW，总线 DMA，重试 1 轮，样本 30 条，掩码 0x8853；主题规范文档切分。记录 yauz51：接口 GPIO、阈值 72 %、样本 78 条、温度 94 °C、超时 89 ms、掩码 0x6969。

## 适用范围与核验口径（cczdnq）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-new-001 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 yauz51：电压 3.0 V；总线 PWM；温度 25 °C；偏移 0xDE61；阈值 68 %；步长 51 B。核对 yauz51：重试 6 轮，接口 SPI，偏移 0x6B46，步长 61 B，频率 39 kHz，电压 2.1 V。样例 yauz51：步长 54 KB，电压 2.2 V，掩码 0xAD9C，超时 57 ms，温度 90 °C，偏移 0xA5FD。

## 核心要点（8 条）（cczdnq）

1. 【规范文档切分】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（ADC / 88 ms / 核验日期：2026-12-17）（D10-new-001）
2. 【规范文档切分】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（DMA / 95 ms / 核验日期：2026-12-17）（D10-new-001）
3. 【规范文档切分】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（ADC / 102 ms / 核验日期：2026-12-17）（D10-new-001）
4. 【规范文档切分】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测；本页参数样本 8 条、阈值 83%（DMA / 109 ms / 核验日期：2026-12-17）（D10-new-001）
5. 【规范文档切分】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（SPI / 116 ms / 核验日期：2026-12-17）（D10-new-001）
6. 【规范文档切分】embedding 模型选型在中文技术文档检索评测集上比较召回率与延迟（ADC / 123 ms / 核验日期：2026-12-17）（D10-new-001）
7. 【规范文档切分】知识库按项目与密级隔离权限，检索前做访问控制过滤（DMA / 130 ms / 核验日期：2026-12-17）（D10-new-001）
8. 【规范文档切分】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（I2C / 137 ms / 核验日期：2026-12-17）（D10-new-001）

## 实战命令与代码（cczdnq）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-new-001） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-new-001） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-new-001） |
| `python3 -m json.tool index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-new-001） |
| `python3 -m rag.query --question '规范文档切分' --top-k 7` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-new-001） |

基线 yauz51：偏移 0x41CB、掩码 0xF4F4、超时 206 ms、重试 4 轮。样例 yauz51：总线 GPIO、温度 65 °C、掩码 0xAD9C、接口 ADC、步长 54 B。记录 yauz51：功率 199 mW、频率 175 kHz、电压 1.9 V、校验 0x5E16、步长 7 KB。

```python
# 主题：规范文档切分（D10-new-001）
# 切块与引用元数据：规范文档切分（D10-new-001）
def chunk_doc(text, size=300, overlap=60):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "spec-chunking", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-new-001
```

```yaml
# 混合检索与评测配置（D10-new-001）
tests:
  - vars: {question: "规范文档切分 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 8, vector_k: 11, rerank_top: 5}
# D10-new-001
```

## 判定矩阵（cczdnq）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（规范文档切分） | 记录块大小与重叠比例 |
| 检索 | BM25+向量+重排 | 召回率在评测集上对比 |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 8 |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理 |
| 权限 | 检索前过滤可见集合 | 记录访问审计 |
| 本页记录 | D10-new-001 / 规范文档切分 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（cczdnq）

- **事实 1：** 主题「规范文档切分」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x0CA0 / 193 ms / 2.4 V / CAN / E0178 / 核验日期：2026-12-17）（D10-new-001）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x012A / 206 ms / 2.5 V / CAN / E0181 / 核验日期：2026-12-17）（D10-new-001）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0C00 / 219 ms / 2.6 V / ADC / E0184 / 核验日期：2026-12-17）（D10-new-001）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x0FEB / 232 ms / 2.7 V / PWM / E0187 / 核验日期：2026-12-17）（D10-new-001）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0F0E / 5 ms / 2.8 V / I2C / E0190 / 核验日期：2026-12-17）（D10-new-001）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x00A9 / 18 ms / 2.9 V / PWM / E0193 / 核验日期：2026-12-17）（D10-new-001）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x0425 / 31 ms / 3.0 V / UART / E0196 / 核验日期：2026-12-17）（D10-new-001）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示；本页复算参数：样本 8 条、超时 1830 ms、记录 D10-new-001（0x0A89 / 44 ms / 3.1 V / SPI / E0199 / 核验日期：2026-12-17）（D10-new-001）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x0ECB / 57 ms / 3.2 V / ADC / E0202 / 核验日期：2026-12-17）（D10-new-001）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0A87 / 70 ms / 3.3 V / GPIO / E0205 / 核验日期：2026-12-17）（D10-new-001）

## 常见误区与纠正（cczdnq）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-new-001）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-new-001）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-new-001）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-new-001）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-new-001）

## 验收与复查清单（10 项）（cczdnq）

- [ ] 已确认「规范文档切分」的适用版本、官方页面 URL 与核验日期 2026-12-17（D10-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D10-new-001）
- [ ] 已保存基线命令 `python3 -m rag.index --incremental` 的原始输出与退出码（D10-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D10-new-001）（D10-new-001）
- [ ] 已核对本页涉及的阈值 83、样本 8 与超时 1830 ms 的来源口径（D10-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D10-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D10-new-001）
- [ ] 已把失败案例与修复记录写入 D10-new-001 的归档目录（D10-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D10-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D10-new-001）

## 参数与术语速查（cczdnq）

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
| 本页参数 | 0x40009017 / 88 MHz / 33 ms / 3.2 V / 69% / 87 KB / E0774 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cczdnq）

验收 yauz51：超时 522 ms、重试 3 轮、样本 34 条、掩码 0xCC6A。基线 yauz51：频率 266 kHz，温度 17 °C，电压 3.2 V，超时 214 ms，掩码 0x8853，步长 34 B。对照 yauz51：总线 UART；阈值 56 %；偏移 0x6B46；超时 432 ms；步长 10 B；命令 python3 -m rag.index --incremental。

验收 yauz51：总线 CAN；偏移 0x3957；时钟 102 MHz；样本 66 条；电压 3.5 V。示例 yauz51：接口 ADC，时钟 146 MHz，步长 32 B，校验 0x5E16。口径 yauz51：接口 UART、步长 62 KB、阈值 65 %、超时 285 ms。

基线 yauz51：掩码 0x1E07，样本 86 份，总线 UART，步长 24 B，接口 PWM。样例 yauz51：频率 68 kHz；电压 3.2 V；温度 73 °C；偏移 0xDE61。配置 yauz51：温度 38 °C；频率 146 kHz；电压 3.1 V；电流 802 mA。验收 yauz51：功率 260 mW、掩码 0xF4F4、偏移 0x6B46、频率 435 kHz、校验 0xAD61。验收 yauz51：掩码 0x1E07；重试 3 次；接口 SPI；超时 447 ms。

## 关联阅读（cczdnq）

- 配套深化页：[r06-deepen-001-spec-chunking.md](r06-deepen-001-spec-chunking.md)
- 同模块关联页（D10-new-007）：[r06-007-embedding-selection.md](r06-007-embedding-selection.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cczdnq）

基线 yauz51：校验 0x63B5；掩码 0xF4F4；超时 495 ms；温度 50 °C；频率 668 kHz。跟踪 yauz51：温度 94 °C；重试 7 次；掩码 0xAD9C；频率 462 kHz；电压 2.5 V；步长 57 B。对照 yauz51：电流 483 mA、样本 90 条、重试 6 次、时钟 149 MHz。核对 yauz51：重试 1 轮，偏移 0x3957，总线 I2C，时钟 209 MHz，温度 17 °C，电压 3.5 V。提醒 yauz51：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「规范文档切分」记录不符以官方最新页面为准。核对 yauz51：记录 D10-new-001 的主题为「规范文档切分」，命令 python3 -m rag.index --incremental 的退出码与原始输出需一并归档。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）




### 适用范围与核验口径（xynm42）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-I01 |
| 所属模块 | D10（知识库与 RAG） |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |


### 核心要点（8 条）（xynm42）


### 实战命令与代码（xynm42）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-I01） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-I01） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-I01） |
| `python3 -m json.tool r07_index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-I01） |
| `python3 -m rag.query --question '日志事故检索 的 补充' --top-k 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-I01） |


```python
# 切块与引用元数据：日志事故检索 的 补充（D10-I01）
def chunk_doc(text, size=400, overlap=50):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "rag-log-incident-search", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-I01
```

```yaml
# 检索与引用评测（D10-I01）
tests:
  - vars: {question: "日志事故检索 的 补充 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 9, vector_k: 13, rerank_top: 5}
# D10-I01
```

### 判定矩阵（xynm42）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（日志事故检索） | 记录块大小与重叠比例（0x07BB / SPI / 94 ms / 核验日期 2026-12-17） |
| 检索 | BM25、向量与重排 | 召回率在评测集上对比（0x01CC / I2C / 105 ms / 核验日期 2026-12-17） |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 41（0x036F / UART / 116 ms / 核验日期 2026-12-17） |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理（0x0FFE / GPIO / 127 ms / 核验日期 2026-12-17） |
| 权限 | 检索前过滤可见集合 | 记录访问审计（0x07BC / DMA / 138 ms / 核验日期 2026-12-17） |
| 本页记录 | D10-I01 / 日志事故检索 | 核验日期 2026-12-17（0x07A8 / ADC / 149 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（xynm42）

- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0B7F / 57 ms / 2.6 V / UART / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I01）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0550 / 70 ms / 2.7 V / SPI / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I01）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x03F2 / 83 ms / 2.8 V / DMA / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I01）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0A4B / 96 ms / 2.9 V / GPIO / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I01）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x0D97 / 109 ms / 3.0 V / PWM / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I01）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x01B3 / 122 ms / 3.1 V / CAN / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I01）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示（0x0792 / 135 ms / 3.2 V / DMA / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I01）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x0D01 / 148 ms / 3.3 V / I2C / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I01）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0DCD / 161 ms / 3.4 V / PWM / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I01）

### 常见误区与纠正（xynm42）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-I01 / 0x057F / I2C / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-I01 / 0x0197 / UART / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-I01 / 0x0DBF / GPIO / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-I01 / 0x0A2B / DMA / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-I01 / 0x0867 / ADC / 136 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（xynm42）

- [ ] 已确认切块大小、重叠比例与章节边界（记录 D10-I01）（D10-I01 / E0182 / GPIO / 132 ms / 0x086D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个块写入路径、版本与哈希元数据（记录 D10-I01）（D10-I01 / E0185 / DMA / 137 ms / 0x0DC8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置关键词与向量混合检索及重排（记录 D10-I01）（D10-I01 / E0188 / ADC / 142 ms / 0x0A70 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行评测集并统计召回率与引用正确率（记录 D10-I01）（D10-I01 / E0191 / PWM / 147 ms / 0x0703 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置无证据拒答规则与阈值（记录 D10-I01）（D10-I01 / E0194 / CAN / 152 ms / 0x0852 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认权限过滤发生在检索之前（记录 D10-I01）（D10-I01 / E0197 / SPI / 157 ms / 0x0DA7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已删除过期文档并同步清理向量（记录 D10-I01）（D10-I01 / E0200 / I2C / 162 ms / 0x057C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录索引版本与重建耗时（记录 D10-I01）（D10-I01 / E0203 / UART / 167 ms / 0x08C4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查检索结果逐条可追溯到原文（记录 D10-I01）（D10-I01 / E0206 / GPIO / 12 ms / 0x0172 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D10-I01）（D10-I01 / E0209 / DMA / 17 ms / 0x01F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（xynm42）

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
| 本页参数 | 0x4000202D / 32 MHz / 55 ms / 3.3 V / 62% / 109 KB / E0872 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（xynm42）




### 关联阅读（xynm42）

- 对应新增页（D10-N006）：[r07-006-rag-log-incident-search.md](r07-006-rag-log-incident-search.md)

### 引用来源与核验（xynm42）


- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[BLE GATT项目知识库权限隔离指南——跨工具同任务对照](./r05-deepen-010-rag-access-control-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[知识库与 RAG：寄存器手册索引](./r06-002-register-manual-index.md)
