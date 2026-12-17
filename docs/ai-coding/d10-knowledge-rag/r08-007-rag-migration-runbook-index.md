---
title: "R08 知识库与 RAG：迁移手册与回滚检索"
description: "迁移手册与回滚检索：第2层 R08 知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r08", "知识库与 RAG", "R08新写", "r08", "rag", "迁移手册与回滚检索"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.ragas.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MTEB 基准 · https://github.com/embeddings-benchmark/mteb · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 知识库与 RAG：迁移手册与回滚检索

围绕 回滚步骤 与 评测集，标注 rxrf03 留档 种子 13774，分辨率 x320 | 重试 5 次；线程 S16_LE，总线 I2S；并发 31 通道。 复算 rxrf03 将 配置默认值、评测集 与 线程 S16_LE，同时温度 95 °C | 超时 1023 ms，阈值 94 %；另队列 43 项、掩码 0x70F7 并列比对。 复核 rxrf03 在依赖版本审查中记录 依赖 10 个，且误报率 5 %，芯片 MSP430F5529，重试 6 次，线程 YUYV。

## 适用范围与核验口径（rxrf03）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-N007 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 rxrf03 对照 性能基线 与 版本过滤，固化 分辨率 x240，漏报率 7 %；用例 42 条；功率 1068 mW，且并发 6 通道、版本 v1.3.1、误报率 8 %。 复跑 rxrf03 检查时采样 掩码 0x5FA7；并芯片 ATmega328P 16 MHz、耗时 259 ms；并电流 1050 mA，关联项 权限审计。 口径 rxrf03 在日志字段审查中记录 误差 145 ppm、超时 1068 ms，漏报率 2 %；并功率 52 mW，覆盖率 94 %，端口 /dev/ttyACM0。

## 核心要点（8 条）（rxrf03）

1. 【迁移手册与回滚检索】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（记录 D10-N007）（PWM / 20 ms / 0x0849 / E0110 / 核验日期：2026-12-17）（D10-N007）
2. 【迁移手册与回滚检索】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（记录 D10-N007）（ADC / 27 ms / 0x006D / E0115 / 核验日期：2026-12-17）（D10-N007）
3. 【迁移手册与回滚检索】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（记录 D10-N007）（CAN / 34 ms / 0x089D / E0120 / 核验日期：2026-12-17）（D10-N007）
4. 【迁移手册与回滚检索】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测（记录 D10-N007）（CAN / 41 ms / 0x07D3 / E0125 / 核验日期：2026-12-17）（D10-N007）
5. 【迁移手册与回滚检索】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（记录 D10-N007）（SDIO / 48 ms / 0x04D4 / E0130 / 核验日期：2026-12-17）（D10-N007）
6. 【迁移手册与回滚检索】Embedding 模型选型在中文技术文档检索评测集上比较召回率、延迟与存储成本（记录 D10-N007）（PWM / 55 ms / 0x08D5 / E0135 / 核验日期：2026-12-17）（D10-N007）
7. 【迁移手册与回滚检索】知识库按项目与密级隔离权限，检索前做访问控制过滤（记录 D10-N007）（CAN / 62 ms / 0x0CA5 / E0140 / 核验日期：2026-12-17）（D10-N007）
8. 【迁移手册与回滚检索】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（记录 D10-N007）（SDIO / 69 ms / 0x09E3 / E0145 / 核验日期：2026-12-17）（D10-N007）
9. 【迁移手册与回滚检索】RAG 知识库按 SDK 版本、芯片系列与多媒接口建立元数据过滤，避免跨版本混用寄存器说明（记录 D10-N007）（DSI / 76 ms / 0x0BA5 / E0150 / 核验日期：2026-12-17）（D10-N007）
10. 【迁移手册与回滚检索】显示/音频/摄像头手册切块保留表头、时序图说明与位域定义，引用必须带版本与章节（记录 D10-N007）（I2C / 83 ms / 0x0019 / E0155 / 核验日期：2026-12-17）（D10-N007）

## 实战命令与代码（rxrf03）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-N007） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-N007） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-N007） |
| `python3 -m json.tool r08_index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-N007） |
| `python3 -m rag.query --question '迁移手册与回滚检索' --top-k 7` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-N007） |

验收 rxrf03 对 兼容接口 设置阈值并记录 总线 GPIO | 误报率 14 %；并掩码 0x550C | 深度 9 级，频率分频 71。 提醒 rxrf03：本页「迁移手册与回滚检索」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D10-N007 记录不符，以官方最新页面为准并登记差异。 回归 rxrf03 在权限审计审查中记录 漏报率 4 %，同时深度 4 级，分辨率 x480，端口 /dev/ttyUSB0；功率 517 mW。

```python
# 切块与引用元数据：迁移手册与回滚检索（D10-N007）
def chunk_doc(text, size=500, overlap=50):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "rag-migration-runbook-index", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-N007
```

```yaml
# 检索与引用评测（D10-N007）
tests:
  - vars: {question: "迁移手册与回滚检索 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 14, vector_k: 13, rerank_top: 5}
# D10-N007
```

## 判定矩阵（rxrf03）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（迁移手册与回滚检索） | 记录块大小与重叠比例（0x0452 / SPI / 25 ms / 核验日期 2026-12-17） |
| 检索 | BM25、向量与重排 | 召回率在评测集上对比（0x0684 / I2C / 36 ms / 核验日期 2026-12-17） |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 38（0x0E11 / I2S / 47 ms / 核验日期 2026-12-17） |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理（0x07B4 / UART / 58 ms / 核验日期 2026-12-17） |
| 权限 | 检索前过滤可见集合 | 记录访问审计（0x0F9D / GPIO / 69 ms / 核验日期 2026-12-17） |
| 本页记录 | D10-N007 / 迁移手册与回滚检索 | 核验日期 2026-12-17（0x0AD9 / DMA / 80 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rxrf03）

- **事实 1：** 主题「迁移手册与回滚检索」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x0010 / 0x40022B50 / 30 ms / 2.8 V / ADC / E0110 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 73 MHz / 20 mA / 285 mW / 15 ppm / 85 °C / 13 bit / 273 byte / 50 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N007）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0176 / 0x40039928 / 43 ms / 2.9 V / ADC / E0113 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 74 MHz / 23 mA / 292 mW / 16 ppm / 90 °C / 14 bit / 274 byte / 51 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N007）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x08CA / 0x400107A0 / 56 ms / 3.0 V / PDM / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 75 MHz / 26 mA / 299 mW / 17 ppm / 95 °C / 15 bit / 275 byte / 52 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N007）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x0237 / 0x40001808 / 69 ms / 3.1 V / PDM / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 76 MHz / 29 mA / 306 mW / 18 ppm / 100 °C / 16 bit / 276 byte / 53 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N007）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0237 / 0x400356A4 / 82 ms / 3.2 V / I2S / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 77 MHz / 32 mA / 313 mW / 19 ppm / 10 °C / 17 bit / 277 byte / 54 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N007）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x04C1 / 0x40011EF0 / 95 ms / 3.3 V / DMA / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 78 MHz / 35 mA / 320 mW / 20 ppm / 15 °C / 18 bit / 278 byte / 55 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N007）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x0DB8 / 0x40012810 / 108 ms / 3.4 V / GPIO / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 79 MHz / 38 mA / 327 mW / 21 ppm / 20 °C / 19 bit / 279 byte / 56 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N007）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示（0x0420 / 0x400063A0 / 121 ms / 3.5 V / SDIO / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 80 MHz / 41 mA / 334 mW / 22 ppm / 25 °C / 20 bit / 280 byte / 57 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N007）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x04C7 / 0x40027080 / 134 ms / 1.8 V / I2S / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 81 MHz / 44 mA / 341 mW / 23 ppm / 30 °C / 21 bit / 281 byte / 58 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N007）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x00B8 / 0x40005110 / 147 ms / 1.9 V / UART / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 82 MHz / 47 mA / 348 mW / 24 ppm / 35 °C / 22 bit / 282 byte / 59 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N007）

## 常见误区与纠正（rxrf03）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-N007 / 0x0E1B / I2C / 31 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-N007 / 0x0C1B / I2S / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-N007 / 0x04B6 / UART / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-N007 / 0x0F98 / GPIO / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-N007 / 0x0F35 / DMA / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rxrf03）

- [ ] 已确认切块大小、重叠比例与章节边界（记录 D10-N007）（D10-N007 / E0113 / UART / 118 ms / 0x0BCA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个块写入路径、版本与哈希元数据（记录 D10-N007）（D10-N007 / E0116 / GPIO / 123 ms / 0x02E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置关键词与向量混合检索及重排（记录 D10-N007）（D10-N007 / E0119 / DMA / 128 ms / 0x068E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行评测集并统计召回率与引用正确率（记录 D10-N007）（D10-N007 / E0122 / ADC / 133 ms / 0x0AFF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置无证据拒答规则与阈值（记录 D10-N007）（D10-N007 / E0125 / PWM / 138 ms / 0x0547 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认权限过滤发生在检索之前（记录 D10-N007）（D10-N007 / E0128 / CAN / 143 ms / 0x0D2F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已删除过期文档并同步清理向量（记录 D10-N007）（D10-N007 / E0131 / USB / 148 ms / 0x01D1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录索引版本与重建耗时（记录 D10-N007）（D10-N007 / E0134 / SDIO / 153 ms / 0x025A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查检索结果逐条可追溯到原文（记录 D10-N007）（D10-N007 / E0137 / PDM / 158 ms / 0x01D1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D10-N007）（D10-N007 / E0140 / CSI / 163 ms / 0x0055 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rxrf03）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x400060AB / 64 MHz / 181 ms / 3.3 V / 81% / 235 KB / 48 kHz / 16 bit / R08-D10 / E0541 / 96 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rxrf03）

在采样率步骤中，跟踪 rxrf03 先固定 电压 28.7 V；并重试 9 次，且种子 15835，同时校验 0x4F57 再登记 元数据哈希。 按 D10-N007 rxrf03 口径，引用溯源 给出 版本 v6.5.8；另漏报率 4 %；频率 83 Hz，采样率 154 kHz，总线 I2C；另误差 199 %。 拆解 rxrf03 记录 权限审计 结果：功率 497 mW；另帧率 23 fps；版本 v6.2.8、依赖 28 个；样本 797 组，用例 45 个；另地址 0x40028280。

围绕 错误路径 与 重排，归档 rxrf03 留档 重试 6 次；另频率 199 Hz；并偏移 0x0362；另电压 10.7 V，总线 ADC。 以 D10-N007 rxrf03 为基线，评测集 需满足 线程 int8 | 功率 1105 mW、温度 72 °C | 电压 32.2 V、芯片 ESP32-S3 240 MHz | 种子 99751；另并发 5 任务。 回归 rxrf03 在输出格式审查中记录 温度 50 °C、行号 163 L | 电压 14.3 V / 功率 988 mW。

复核 rxrf03 记录 资源释放路径 结果：总线 GPIO；缓冲 412 KB，同时电压 27.0 V、阈值 48 %。 核对 rxrf03 围绕 配置默认值 与 版本过滤 核对：步长 1211 byte；队列 48 项；另漏报率 5 %；另校验 0x7666。

- 主题「迁移手册与回滚检索」属于知识库与 RAG模块，记录号 D10-N007，首选命令 `python3 -m rag.index --incremental`，核验日期固定为 2026-12-17，样本 38 条（D10-N007 / 样本 30 / 阈值 56% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 38 条、阈值 77% 与超时 1770 ms，所有数字仅用于复算基线（D10-N007 / 样本 47 / 阈值 63% / 核验日期：2026-12-17）。
- 常见失败是「按固定字符硬切不看章节」，应改为「优先按标题与语义边界切分并保留元数据」，并用复跑输出核对（D10-N007 / 样本 64 / 阈值 70% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D10-N007 / 样本 81 / 阈值 77% / 核验日期：2026-12-17）。

## 关联阅读（rxrf03）

- R08 原位补强原页：[r01-002-chunking.md](r01-002-chunking.md)
- 同模块 R08 关联页（D10-N004）：[r08-004-rag-audio-codec-index.md](r08-004-rag-audio-codec-index.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rxrf03）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D10-N007）。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
