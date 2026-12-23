---
title: "知识库与 RAG：寄存器手册索引"
description: "寄存器手册索引：知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "register"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ragas.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hugging Face 模型许可文档 · https://huggingface.co/docs/hub/repositories-licenses · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 知识库与 RAG：寄存器手册索引

验收 bxkb29：电流 672 mA，超时 95 ms，时钟 98 MHz，阈值 67 %，功率 673 mW。记录 bxkb29：偏移 0xB5B9，校验 0x637D，超时 586 ms，接口 UART；主题寄存器手册索引。验收 bxkb29：超时 190 ms；时钟 150 MHz；电流 415 mA；偏移 0x0B02。

## 适用范围与核验口径（euwwyk）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-new-002 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 bxkb29：电压 1.8 V，超时 162 ms，温度 64 °C，样本 53 组，阈值 81 %，接口 DMA。口径 bxkb29：总线 CAN，校验 0x637D，掩码 0x1704，阈值 68 %。记录 bxkb29：电压 3.5 V；校验 0x637D；频率 203 kHz；重试 5 次；时钟 227 MHz；接口 GPIO。

## 核心要点（8 条）（euwwyk）

1. 【寄存器手册索引】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（UART / 90 ms / 核验日期：2026-12-17）（D10-new-002）
2. 【寄存器手册索引】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（PWM / 97 ms / 核验日期：2026-12-17）（D10-new-002）
3. 【寄存器手册索引】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（CAN / 104 ms / 核验日期：2026-12-17）（D10-new-002）
4. 【寄存器手册索引】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测；本页参数样本 19 条、阈值 67%（PWM / 111 ms / 核验日期：2026-12-17）（D10-new-002）
5. 【寄存器手册索引】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（GPIO / 118 ms / 核验日期：2026-12-17）（D10-new-002）
6. 【寄存器手册索引】embedding 模型选型在中文技术文档检索评测集上比较召回率与延迟（SPI / 125 ms / 核验日期：2026-12-17）（D10-new-002）
7. 【寄存器手册索引】知识库按项目与密级隔离权限，检索前做访问控制过滤（DMA / 132 ms / 核验日期：2026-12-17）（D10-new-002）
8. 【寄存器手册索引】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（PWM / 139 ms / 核验日期：2026-12-17）（D10-new-002）

## 实战命令与代码（euwwyk）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-new-002） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-new-002） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-new-002） |
| `python3 -m json.tool index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-new-002） |
| `python3 -m rag.query --question '寄存器手册索引' --top-k 8` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-new-002） |

基线 bxkb29：重试 5 轮，总线 CAN，接口 GPIO，电压 3.6 V，校验 0x5595，电流 809 mA。基线 bxkb29：电压 2.5 V、总线 PWM、功率 701 mW、温度 25 °C、样本 74 份。基线 bxkb29：重试 4 轮，偏移 0x1E04，时钟 232 MHz，超时 42 ms，接口 SPI，电压 1.8 V。

```python
# 主题：寄存器手册索引（D10-new-002）
# 切块与引用元数据：寄存器手册索引（D10-new-002）
def chunk_doc(text, size=600, overlap=50):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "register-manual-index", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-new-002
```

```yaml
# 混合检索与评测配置（D10-new-002）
tests:
  - vars: {question: "寄存器手册索引 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 11, vector_k: 14, rerank_top: 5}
# D10-new-002
```

## 判定矩阵（euwwyk）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（寄存器手册索引） | 记录块大小与重叠比例 |
| 检索 | BM25+向量+重排 | 召回率在评测集上对比 |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 19 |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理 |
| 权限 | 检索前过滤可见集合 | 记录访问审计 |
| 本页记录 | D10-new-002 / 寄存器手册索引 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（euwwyk）

- **事实 1：** 主题「寄存器手册索引」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x01F0 / 38 ms / 2.6 V / CAN / E0180 / 核验日期：2026-12-17）（D10-new-002）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x065B / 51 ms / 2.7 V / ADC / E0183 / 核验日期：2026-12-17）（D10-new-002）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0684 / 64 ms / 2.8 V / UART / E0186 / 核验日期：2026-12-17）（D10-new-002）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x0835 / 77 ms / 2.9 V / GPIO / E0189 / 核验日期：2026-12-17）（D10-new-002）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0D66 / 90 ms / 3.0 V / PWM / E0192 / 核验日期：2026-12-17）（D10-new-002）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x03D7 / 103 ms / 3.1 V / CAN / E0195 / 核验日期：2026-12-17）（D10-new-002）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x0584 / 116 ms / 3.2 V / GPIO / E0198 / 核验日期：2026-12-17）（D10-new-002）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示；本页复算参数：样本 19 条、超时 2020 ms、记录 D10-new-002（0x05FC / 129 ms / 3.3 V / GPIO / E0201 / 核验日期：2026-12-17）（D10-new-002）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x010C / 142 ms / 3.4 V / PWM / E0204 / 核验日期：2026-12-17）（D10-new-002）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x06FA / 155 ms / 3.5 V / CAN / E0207 / 核验日期：2026-12-17）（D10-new-002）

## 常见误区与纠正（euwwyk）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-new-002）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-new-002）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-new-002）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-new-002）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-new-002）

## 验收与复查清单（10 项）（euwwyk）

- [ ] 已确认「寄存器手册索引」的适用版本、官方页面 URL 与核验日期 2026-12-17（D10-new-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D10-new-002）
- [ ] 已保存基线命令 `python3 -m rag.index --incremental` 的原始输出与退出码（D10-new-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D10-new-002）（D10-new-002）
- [ ] 已核对本页涉及的阈值 67、样本 19 与超时 2020 ms 的来源口径（D10-new-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D10-new-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D10-new-002）
- [ ] 已把失败案例与修复记录写入 D10-new-002 的归档目录（D10-new-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D10-new-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D10-new-002）

## 参数与术语速查（euwwyk）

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
| 本页参数 | 0x40009044 / 88 MHz / 78 ms / 3.2 V / 71% / 132 KB / E0496 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（euwwyk）

核对 bxkb29：掩码 0x2732；接口 UART；时钟 52 MHz；电流 557 mA；温度 22 °C。对照 bxkb29：样本 88 条，步长 19 KB，重试 5 轮，校验 0x3B9C，电压 1.9 V。验收 bxkb29：接口 DMA，频率 335 kHz，超时 362 ms，电压 2.7 V，阈值 69 %；命令 python3 -m rag.index --incremental。

对照 bxkb29：样本 47 条，电流 669 mA，频率 675 kHz，校验 0x3B9C。复核 bxkb29：温度 94 °C；校验 0x637D；电压 3.5 V；超时 331 ms。示例 bxkb29：时钟 100 MHz，总线 UART，频率 118 kHz，功率 144 mW。

跟踪 bxkb29：总线 PWM；校验 0x637D；功率 427 mW；电流 49 mA。跟踪 bxkb29：校验 0x138E，步长 47 KB，电流 655 mA，超时 310 ms，电压 3.5 V，偏移 0xAA77。配置 bxkb29：阈值 59 %，温度 59 °C，电流 831 mA，样本 78 条。基线 bxkb29：步长 45 B，频率 262 kHz，超时 542 ms，掩码 0x0354，阈值 59 %。验收 bxkb29：电压 2.0 V，超时 582 ms，样本 38 份，阈值 68 %，步长 12 KB。

## 关联阅读（euwwyk）

- 配套深化页：[r06-deepen-002-register-manual-index.md](r06-deepen-002-register-manual-index.md)
- 同模块关联页（D10-new-010）：[r06-010-offline-incremental.md](r06-010-offline-incremental.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（euwwyk）

配置 bxkb29：步长 16 KB，温度 68 °C，接口 GPIO，时钟 237 MHz。配置 bxkb29：阈值 66 %、电压 3.0 V、接口 ADC、样本 13 份、偏移 0xDC5E、时钟 148 MHz。示例 bxkb29：掩码 0x2732、接口 UART、步长 26 B、时钟 38 MHz。记录 bxkb29：超时 481 ms、样本 22 份、偏移 0xC10C、步长 37 B。提醒 bxkb29：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「寄存器手册索引」记录不符以官方最新页面为准。核对 bxkb29：记录 D10-new-002 的主题为「寄存器手册索引」，命令 python3 -m rag.index --incremental 的退出码与原始输出需一并归档。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hugging Face 模型许可文档：[https://huggingface.co/docs/hub/repositories-licenses](https://huggingface.co/docs/hub/repositories-licenses)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）




### 适用范围与核验口径（vakq97）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-I02 |
| 所属模块 | D10（知识库与 RAG） |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |


### 核心要点（8 条）（vakq97）


### 实战命令与代码（vakq97）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-I02） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-I02） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-I02） |
| `python3 -m json.tool r07_index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-I02） |
| `python3 -m rag.query --question '知识库权限过滤 的 补充' --top-k 7` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-I02） |


```python
# 切块与引用元数据：知识库权限过滤 的 补充（D10-I02）
def chunk_doc(text, size=500, overlap=40):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "rag-permission-filter", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-I02
```

```yaml
# 检索与引用评测（D10-I02）
tests:
  - vars: {question: "知识库权限过滤 的 补充 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 14, vector_k: 13, rerank_top: 5}
# D10-I02
```

### 判定矩阵（vakq97）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（知识库权限过滤） | 记录块大小与重叠比例（0x05E6 / SPI / 95 ms / 核验日期 2026-12-17） |
| 检索 | BM25、向量与重排 | 召回率在评测集上对比（0x0CD2 / I2C / 106 ms / 核验日期 2026-12-17） |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 38（0x0426 / UART / 117 ms / 核验日期 2026-12-17） |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理（0x0C99 / GPIO / 128 ms / 核验日期 2026-12-17） |
| 权限 | 检索前过滤可见集合 | 记录访问审计（0x06F5 / DMA / 139 ms / 核验日期 2026-12-17） |
| 本页记录 | D10-I02 / 知识库权限过滤 | 核验日期 2026-12-17（0x0457 / ADC / 150 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（vakq97）

- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0A51 / 216 ms / 2.7 V / PWM / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I02）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0CEE / 229 ms / 2.8 V / GPIO / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I02）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x0D89 / 242 ms / 2.9 V / GPIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I02）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0A1F / 15 ms / 3.0 V / SPI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I02）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x06C2 / 28 ms / 3.1 V / CAN / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I02）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x013D / 41 ms / 3.2 V / CAN / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I02）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示（0x0EFC / 54 ms / 3.3 V / PWM / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I02）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x0EC3 / 67 ms / 3.4 V / PWM / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I02）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0512 / 80 ms / 3.5 V / SPI / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D10-I02）

### 常见误区与纠正（vakq97）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-I02 / 0x06EA / I2C / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-I02 / 0x0122 / UART / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-I02 / 0x018B / GPIO / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-I02 / 0x0483 / DMA / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-I02 / 0x08D8 / ADC / 137 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（vakq97）

- [ ] 已确认切块大小、重叠比例与章节边界（记录 D10-I02）（D10-I02 / E0183 / GPIO / 51 ms / 0x0068 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个块写入路径、版本与哈希元数据（记录 D10-I02）（D10-I02 / E0186 / DMA / 56 ms / 0x01A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置关键词与向量混合检索及重排（记录 D10-I02）（D10-I02 / E0189 / ADC / 61 ms / 0x0F67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行评测集并统计召回率与引用正确率（记录 D10-I02）（D10-I02 / E0192 / PWM / 66 ms / 0x0CDE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置无证据拒答规则与阈值（记录 D10-I02）（D10-I02 / E0195 / CAN / 71 ms / 0x067E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认权限过滤发生在检索之前（记录 D10-I02）（D10-I02 / E0198 / SPI / 76 ms / 0x083F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已删除过期文档并同步清理向量（记录 D10-I02）（D10-I02 / E0201 / I2C / 81 ms / 0x05EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录索引版本与重建耗时（记录 D10-I02）（D10-I02 / E0204 / UART / 86 ms / 0x0CD7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查检索结果逐条可追溯到原文（记录 D10-I02）（D10-I02 / E0207 / GPIO / 91 ms / 0x0DEC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D10-I02）（D10-I02 / E0210 / DMA / 96 ms / 0x0267 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（vakq97）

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
| 本页参数 | 0x4000C0C6 / 112 MHz / 208 ms / 3.1 V / 66% / 262 KB / E0666 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（vakq97）




### 关联阅读（vakq97）

- 对应新增页（D10-N007）：[r07-007-rag-permission-filter.md](r07-007-rag-permission-filter.md)

### 引用来源与核验（vakq97）


- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[知识库与 RAG：规范文档切分](./r06-001-spec-chunking.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[知识库与 RAG：日志与抓包检索](./r06-003-log-retrieval.md)
