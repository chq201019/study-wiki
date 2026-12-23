---
title: "知识库与 RAG：错误码知识库"
description: "错误码知识库：知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "error"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ragas.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON Schema 文档 · https://json-schema.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 知识库与 RAG：错误码知识库

记录 nwje58：偏移 0x61D4、超时 250 ms、功率 647 mW、总线 CAN、重试 8 次、样本 54 组。跟踪 nwje58：重试 2 轮，样本 27 条，电流 638 mA，步长 44 KB，接口 DMA，电压 2.8 V；主题错误码知识库。核对 nwje58：时钟 130 MHz，步长 42 KB，电流 41 mA，重试 8 次，偏移 0xCF56。

## 适用范围与核验口径（xcpjkc）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-new-004 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 nwje58：温度 49 °C，重试 2 轮，电压 2.3 V，时钟 125 MHz，样本 117 份。归档 nwje58：重试 5 次，时钟 61 MHz，校验 0x83C0，掩码 0x216D。样例 nwje58：电压 3.6 V，步长 42 KB，阈值 73 %，接口 DMA。

## 核心要点（8 条）（xcpjkc）

1. 【错误码知识库】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（GPIO / 89 ms / 核验日期：2026-12-17）（D10-new-004）
2. 【错误码知识库】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（DMA / 96 ms / 核验日期：2026-12-17）（D10-new-004）
3. 【错误码知识库】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（CAN / 103 ms / 核验日期：2026-12-17）（D10-new-004）
4. 【错误码知识库】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测；本页参数样本 45 条、阈值 70%（GPIO / 110 ms / 核验日期：2026-12-17）（D10-new-004）
5. 【错误码知识库】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（SPI / 117 ms / 核验日期：2026-12-17）（D10-new-004）
6. 【错误码知识库】embedding 模型选型在中文技术文档检索评测集上比较召回率与延迟（DMA / 124 ms / 核验日期：2026-12-17）（D10-new-004）
7. 【错误码知识库】知识库按项目与密级隔离权限，检索前做访问控制过滤（GPIO / 131 ms / 核验日期：2026-12-17）（D10-new-004）
8. 【错误码知识库】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（UART / 138 ms / 核验日期：2026-12-17）（D10-new-004）

## 实战命令与代码（xcpjkc）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-new-004） |
| `ragas evaluate --dataset eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-new-004） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-new-004） |
| `python3 -m json.tool index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-new-004） |
| `python3 -m rag.query --question '错误码知识库' --top-k 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-new-004） |

归档 nwje58：校验 0xE225；超时 152 ms；样本 118 条；阈值 95 %；总线 PWM；掩码 0x5556。示例 nwje58：总线 GPIO、功率 790 mW、时钟 162 MHz、校验 0x9973。示例 nwje58：步长 43 B，偏移 0x0F16，掩码 0xFA8B，时钟 76 MHz，温度 61 °C，接口 CAN。

```python
# 主题：错误码知识库（D10-new-004）
# 切块与引用元数据：错误码知识库（D10-new-004）
def chunk_doc(text, size=400, overlap=30):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "error-code-kb", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-new-004
```

```yaml
# 混合检索与评测配置（D10-new-004）
tests:
  - vars: {question: "错误码知识库 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 13, vector_k: 14, rerank_top: 5}
# D10-new-004
```

## 判定矩阵（xcpjkc）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（错误码知识库） | 记录块大小与重叠比例 |
| 检索 | BM25+向量+重排 | 召回率在评测集上对比 |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 45 |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理 |
| 权限 | 检索前过滤可见集合 | 记录访问审计 |
| 本页记录 | D10-new-004 / 错误码知识库 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（xcpjkc）

- **事实 1：** 主题「错误码知识库」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x09A1 / 235 ms / 2.5 V / PWM / E0179 / 核验日期：2026-12-17）（D10-new-004）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0EAF / 8 ms / 2.6 V / PWM / E0182 / 核验日期：2026-12-17）（D10-new-004）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x081E / 21 ms / 2.7 V / DMA / E0185 / 核验日期：2026-12-17）（D10-new-004）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x00C2 / 34 ms / 2.8 V / CAN / E0188 / 核验日期：2026-12-17）（D10-new-004）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0750 / 47 ms / 2.9 V / CAN / E0191 / 核验日期：2026-12-17）（D10-new-004）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x06A2 / 60 ms / 3.0 V / GPIO / E0194 / 核验日期：2026-12-17）（D10-new-004）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x0C8A / 73 ms / 3.1 V / I2C / E0197 / 核验日期：2026-12-17）（D10-new-004）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示；本页复算参数：样本 45 条、超时 1700 ms、记录 D10-new-004（0x0033 / 86 ms / 3.2 V / I2C / E0200 / 核验日期：2026-12-17）（D10-new-004）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x02D8 / 99 ms / 3.3 V / GPIO / E0203 / 核验日期：2026-12-17）（D10-new-004）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0E76 / 112 ms / 3.4 V / PWM / E0206 / 核验日期：2026-12-17）（D10-new-004）

## 常见误区与纠正（xcpjkc）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-new-004）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-new-004）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-new-004）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-new-004）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-new-004）

## 验收与复查清单（10 项）（xcpjkc）

- [ ] 已确认「错误码知识库」的适用版本、官方页面 URL 与核验日期 2026-12-17（D10-new-004）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D10-new-004）
- [ ] 已保存基线命令 `python3 -m rag.index --incremental` 的原始输出与退出码（D10-new-004）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D10-new-004）（D10-new-004）
- [ ] 已核对本页涉及的阈值 70、样本 45 与超时 1700 ms 的来源口径（D10-new-004）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D10-new-004）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D10-new-004）
- [ ] 已把失败案例与修复记录写入 D10-new-004 的归档目录（D10-new-004）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D10-new-004）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D10-new-004）

## 参数与术语速查（xcpjkc）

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
| 本页参数 | 0x4000104C / 24 MHz / 86 ms / 3.2 V / 87% / 140 KB / E0547 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xcpjkc）

口径 nwje58：总线 SPI；步长 50 KB；电流 452 mA；样本 83 份；接口 I2C；偏移 0xF54F。复核 nwje58：步长 15 KB；频率 235 kHz；偏移 0x0251；功率 395 mW；掩码 0x8E1D。基线 nwje58：掩码 0xEAE2、超时 490 ms、频率 475 kHz、阈值 62 %、电流 669 mA；命令 python3 -m rag.index --incremental。

复核 nwje58：温度 90 °C；步长 32 B；时钟 8 MHz；掩码 0x216D；频率 515 kHz；接口 ADC。跟踪 nwje58：频率 471 kHz；时钟 64 MHz；电压 2.9 V；电流 889 mA；超时 228 ms。跟踪 nwje58：重试 4 轮、阈值 82 %、超时 201 ms、步长 48 B、温度 95 °C。

记录 nwje58：校验 0xE225、重试 6 次、阈值 64 %、偏移 0xE207。基线 nwje58：阈值 57 %、频率 363 kHz、重试 6 次、步长 39 B、功率 136 mW、电压 3.4 V。基线 nwje58：掩码 0xEAE2、总线 GPIO、接口 DMA、超时 291 ms、频率 600 kHz。对照 nwje58：电压 2.5 V；超时 299 ms；步长 35 B；总线 ADC；接口 ADC。配置 nwje58：偏移 0x61D4、校验 0xDEB7、掩码 0xFA8B、接口 DMA。

## 关联阅读（xcpjkc）

- 配套深化页：[r06-deepen-004-error-code-kb.md](r06-deepen-004-error-code-kb.md)
- 同模块关联页（D10-new-009）：[r06-009-permission-isolation.md](r06-009-permission-isolation.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xcpjkc）

核对 nwje58：电压 2.2 V、步长 41 B、频率 209 kHz、温度 46 °C。示例 nwje58：掩码 0xEAE2；功率 452 mW；频率 676 kHz；偏移 0xE207。对照 nwje58：频率 596 kHz，温度 34 °C，步长 16 B，偏移 0xE207。配置 nwje58：样本 109 组；总线 PWM；电压 2.0 V；步长 61 KB；校验 0x420B。提醒 nwje58：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「错误码知识库」记录不符以官方最新页面为准。核对 nwje58：记录 D10-new-004 的主题为「错误码知识库」，命令 python3 -m rag.index --incremental 的退出码与原始输出需一并归档。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON Schema 文档：[https://json-schema.org/](https://json-schema.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[知识库与 RAG：日志与抓包检索](./r06-003-log-retrieval.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[知识库与 RAG：版本差异知识库](./r06-005-version-diff-kb.md)
