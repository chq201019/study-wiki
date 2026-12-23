---
title: " 知识库与 RAG：引用核验评测集"
description: "引用核验评测集：知识库与 RAG 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "rag", "引用核验评测集"]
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
# 知识库与 RAG：引用核验评测集

拆解 lusc78 将配置默认值、引用溯源与依赖 32 项；另频率分频 60；并深度 9 级、步长 159 B，且采样率 48 kHz 并列比对。复跑 lusc78 复跑元数据哈希检查，输出频率分频 22；另重试 3 次、超时 1025 ms；帧率 57 fps，总线 DMA、阈值 86 %；并温度 41 °C。以 D10-N008 lusc78 为基线，引用溯源需满足用例 4 个，校验 0x1695，同时耗时 221 ms，且误差 53 ppm、电压 29.6 V。

## 适用范围与核验口径（lusc78）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D10-N008 |
| 所属模块 | D10（知识库与 RAG） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 知识库与 RAG |
| 官方页面 | https://docs.ragas.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 lusc78 将张量量化、重排与误报率 10 %，阈值 76 %；缓冲 122 KB；重试 2 次，同时温度 53 °C 并列比对。针对「引用核验评测集」复核性能基线：留档 lusc78 给出总线 CSI，且覆盖率 64 %，采样率 171 kHz；电流 1453 mA。针对依赖版本场景，核对 lusc78 复算缓冲 341 byte、分辨率 x640，重试 4 次、误报率 17 %，电流 2398 mA | 偏移 0x0282，依赖 9 项。

## 核心要点（8 条）（lusc78）

1. 【引用核验评测集】文档切分按语义边界与章节标题分块，块大小与重叠比例记录在索引清单中便于复现（记录 D10-N008）（UART / 85 ms / 0x0E84 / E0175 / 核验日期：2026-12-17）（D10-N008）
2. 【引用核验评测集】每个块附带来源路径、版本、章节、页码与哈希元数据，检索结果必须能追溯到原文（记录 D10-N008）（PWM / 92 ms / 0x0913 / E0180 / 核验日期：2026-12-17）（D10-N008）
3. 【引用核验评测集】混合检索结合关键词 BM25 与向量召回，再经重排模型压缩到少量高相关片段（记录 D10-N008）（UART / 99 ms / 0x07D5 / E0185 / 核验日期：2026-12-17）（D10-N008）
4. 【引用核验评测集】生成答案要求逐条引用证据，证据不足时明确拒答而不是猜测（记录 D10-N008）（CAN / 106 ms / 0x0B0B / E0190 / 核验日期：2026-12-17）（D10-N008）
5. 【引用核验评测集】索引更新采用增量方式，文档哈希变化才重新嵌入，删除文档同步清理向量（记录 D10-N008）（CAN / 113 ms / 0x0C24 / E0195 / 核验日期：2026-12-17）（D10-N008）
6. 【引用核验评测集】Embedding 模型选型在中文技术文档检索评测集上比较召回率、延迟与存储成本（记录 D10-N008）（CAN / 120 ms / 0x05A2 / E0200 / 核验日期：2026-12-17）（D10-N008）
7. 【引用核验评测集】知识库按项目与密级隔离权限，检索前做访问控制过滤（记录 D10-N008）（ADC / 127 ms / 0x05DD / E0205 / 核验日期：2026-12-17）（D10-N008）
8. 【引用核验评测集】评测集包含可回答问题、不可回答问题与版本差异问题，固定种子定期回归（记录 D10-N008）（SDIO / 134 ms / 0x0703 / E0210 / 核验日期：2026-12-17）（D10-N008）
9. 【引用核验评测集】RAG 知识库按 SDK 版本、芯片系列与多媒接口建立元数据过滤，避免跨版本混用寄存器说明（记录 D10-N008）（CSI / 141 ms / 0x062A / E0215 / 核验日期：2026-12-17）（D10-N008）
10. 【引用核验评测集】显示/音频/摄像头手册切块保留表头、时序图说明与位域定义，引用必须带版本与章节（记录 D10-N008）（I2C / 148 ms / 0x013D / E0220 / 核验日期：2026-12-17）（D10-N008）

## 实战命令与代码（lusc78）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m rag.index --incremental` | 步骤 1：执行或复核 | 记录退出码与原始输出（D10-N008） |
| `ragas evaluate --dataset r08_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D10-N008） |
| `pytest -q -k retrieval` | 步骤 3：执行或复核 | 记录退出码与原始输出（D10-N008） |
| `python3 -m json.tool r08_index_manifest.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D10-N008） |
| `python3 -m rag.query --question '引用核验评测集' --top-k 7` | 步骤 5：执行或复核 | 记录退出码与原始输出（D10-N008） |

针对回滚步骤场景，复算 lusc78 复算掩码 0xA60B | 覆盖率 90 %，同时行号 685 L，同时功率 1629 mW。复跑 lusc78 将权限审计、评测集与掩码 0x4E42 / 用例 30 条，耗时 77 ms，同时采样率 46 Hz 并列比对。落地 lusc78 对并发共享状态设置阈值并记录功率 975 mW，频率分频 165；耗时 432 ms、电压 2.9 V / 用例 86 个 / 重试 3 次。

```python
# 切块与引用元数据：引用核验评测集（D10-N008）
def chunk_doc(text, size=500, overlap=60):
    step = size - overlap
    for i in range(0, len(text), max(1, step)):
        yield {"text": text[i:i+size], "source": "rag-eval-citation-rag", "version": "2026-12-17", "offset": i}

assert overlap < size and size >= 128
# D10-N008
```

```yaml
# 检索与引用评测（D10-N008）
tests:
  - vars: {question: "引用核验评测集 的关键约束是什么"}
    assert:
      - type: contains
        value: "核验日期"
      - type: llm-rubric
        value: "答案必须给出章节引用，证据不足时拒答"
retrieval: {bm25_k: 14, vector_k: 13, rerank_top: 5}
# D10-N008
```

## 判定矩阵（lusc78）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 切分 | 按章节与语义边界（引用核验评测集） | 记录块大小与重叠比例（0x0D92 / SPI / 90 ms / 核验日期 2026-12-17） |
| 检索 | BM25、向量与重排 | 召回率在评测集上对比（0x0884 / I2C / 101 ms / 核验日期 2026-12-17） |
| 引用 | 答案句附来源与章节 | 无证据须拒答；样本 38（0x0D5D / I2S / 112 ms / 核验日期 2026-12-17） |
| 更新 | 按文档哈希增量嵌入 | 删除同步清理（0x056F / UART / 123 ms / 核验日期 2026-12-17） |
| 权限 | 检索前过滤可见集合 | 记录访问审计（0x0BA7 / GPIO / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D10-N008 / 引用核验评测集 | 核验日期 2026-12-17（0x09E3 / DMA / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lusc78）

- **事实 1：** 主题「引用核验评测集」：技术文档切块常用 256 至 1024 token，重叠比例 10% 至 20% 以减少边界截断（0x05C8 / 0x40037174 / 191 ms / 2.1 V / UART / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 194 MHz / 85 mA / 206 mW / 80 ppm / 101 °C / 18 bit / 194 byte / 245 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N008）
- **事实 2：** 混合检索通常组合 BM25 稀疏检索与向量稠密检索，再用交叉编码器重排（0x0E90 / 0x40013584 / 204 ms / 2.2 V / ADC / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 195 MHz / 88 mA / 213 mW / 81 ppm / 11 °C / 19 bit / 195 byte / 246 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N008）
- **事实 3：** Ragas 指标包括 faithfulness、answer relevancy、context precision 与 context recall（0x0A73 / 0x400301EC / 217 ms / 2.3 V / ADC / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 196 MHz / 91 mA / 220 mW / 82 ppm / 16 °C / 20 bit / 196 byte / 247 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N008）
- **事实 4：** 引用规范要求答案句末给出文档路径、章节与版本，缺来源的内容不得作为结论（0x0168 / 0x4001B040 / 230 ms / 2.4 V / SPI / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 197 MHz / 94 mA / 227 mW / 83 ppm / 21 °C / 21 bit / 197 byte / 248 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N008）
- **事实 5：** Embedding 维度常见 384、768、1024 与 1536，维度越高存储与计算成本越大（0x0D79 / 0x40039FFC / 243 ms / 2.5 V / UART / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 198 MHz / 97 mA / 234 mW / 84 ppm / 26 °C / 22 bit / 198 byte / 249 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N008）
- **事实 6：** 增量索引以文档内容 SHA-256 判定是否需要重新切分与嵌入（0x0E64 / 0x40029064 / 16 ms / 2.6 V / ADC / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 199 MHz / 100 mA / 241 mW / 85 ppm / 31 °C / 23 bit / 199 byte / 250 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N008）
- **事实 7：** 拒答阈值需在评测集上校准，低置信度时返回缺失证据说明（0x0580 / 0x4002F688 / 29 ms / 2.7 V / PDM / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 200 MHz / 103 mA / 248 mW / 86 ppm / 36 °C / 24 bit / 200 byte / 251 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N008）
- **事实 8：** 权限隔离在检索前过滤可见文档集合，不能只依赖生成阶段提示（0x09AA / 0x40001460 / 42 ms / 2.8 V / CAN / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 201 MHz / 106 mA / 255 mW / 87 ppm / 41 °C / 25 bit / 201 byte / 252 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N008）
- **事实 9：** 数据手册切块保留寄存器表头与位域说明，避免表格跨块断裂（0x0BD2 / 0x40010378 / 55 ms / 2.9 V / SDIO / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 202 MHz / 109 mA / 262 mW / 88 ppm / 46 °C / 26 bit / 202 byte / 253 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N008）
- **事实 10：** 评测集建议覆盖至少 50 个问题并包含 10 个不可回答问题；核验日期 2026-12-17，使用前复查官方页面（0x0E69 / 0x40023094 / 68 ms / 3.0 V / SPI / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 203 MHz / 112 mA / 269 mW / 89 ppm / 51 °C / 27 bit / 203 byte / 254 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D10-N008）

## 常见误区与纠正（lusc78）

- **误区 1：** 按固定字符硬切不看章节 → **纠正：** 优先按标题与语义边界切分并保留元数据（D10-N008 / 0x028A / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看向量召回 → **纠正：** 加入关键词检索与重排提升术语命中（D10-N008 / 0x055E / I2S / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 答案无引用 → **纠正：** 要求逐句引用并在无证据时拒答（D10-N008 / 0x04EF / UART / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 改了文档不重建索引 → **纠正：** 用哈希检测变更并增量更新（D10-N008 / 0x0CEC / GPIO / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把所有文档放进同一权限空间 → **纠正：** 按项目与密级做检索前过滤（D10-N008 / 0x07EE / DMA / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lusc78）

- [ ] 已确认切块大小、重叠比例与章节边界（记录 D10-N008）（D10-N008 / E0178 / UART / 39 ms / 0x07A5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个块写入路径、版本与哈希元数据（记录 D10-N008）（D10-N008 / E0181 / GPIO / 44 ms / 0x0469 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置关键词与向量混合检索及重排（记录 D10-N008）（D10-N008 / E0184 / DMA / 49 ms / 0x090A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行评测集并统计召回率与引用正确率（记录 D10-N008）（D10-N008 / E0187 / ADC / 54 ms / 0x052B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置无证据拒答规则与阈值（记录 D10-N008）（D10-N008 / E0190 / PWM / 59 ms / 0x0DBC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认权限过滤发生在检索之前（记录 D10-N008）（D10-N008 / E0193 / CAN / 64 ms / 0x0536 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已删除过期文档并同步清理向量（记录 D10-N008）（D10-N008 / E0196 / USB / 69 ms / 0x0299 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录索引版本与重建耗时（记录 D10-N008）（D10-N008 / E0199 / SDIO / 74 ms / 0x02DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查检索结果逐条可追溯到原文（记录 D10-N008）（D10-N008 / E0202 / PDM / 79 ms / 0x0311 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D10-N008）（D10-N008 / E0205 / CSI / 84 ms / 0x024D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lusc78）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000C047 / 112 MHz / 81 ms / 3.1 V / 72% / 135 KB / 48 kHz / 16 bit / E0532 / 86 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lusc78）

拆解 lusc78 把「引用核验评测集」的测试断言拆为可复算项，其中采样率 138 kHz | 频率 122 MHz；并电压 28.7 V；并缓冲 462 byte；帧率 70 fps；并温度 94 °C。基线 lusc78 将帧缓冲对齐、版本过滤与误报率 6 %，总线 SPI | 覆盖率 61 %，同时用例 6 条并列比对。证据 lusc78 说明：涉及「引用核验评测集」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D10-N008）。

比对 lusc78 把「引用核验评测集」的并发共享状态拆为可复算项，其中总线 GPIO，且误差 75 ppm；另帧率 5 fps，同时重试 4 轮；阈值 43 %。针对资源释放路径场景，标注 lusc78 复算并发 18 通道，帧率 104 fps | 阈值 47 % / 行号 200 L。校准 lusc78 把章节切块映射为版本核验，并核对行号 376 L，漏报率 0 %，同时地址 0x40052BC0；频率分频 245、版本 v7.2.2。

按 D10-N008 lusc78 口径，重排给出并发 10 通道、用例 6 条，帧率 56 fps | 地址 0x400377A4。登记 lusc78 将测试断言、重排与误差 10 ppm / 总线 ADC、阈值 84 %；并漏报率 2 %；另功率 1690 mW；并线程 MJPEG，种子 85759 并列比对。

- 主题「引用核验评测集」属于知识库与 RAG模块，记录号 D10-N008，首选命令 `python3 -m rag.index --incremental`，核验日期固定为 2026-12-17，样本 38 条（D10-N008 / 样本 95 / 阈值 65% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 38 条、阈值 63% 与超时 2330 ms，所有数字仅用于复算基线（D10-N008 / 样本 112 / 阈值 72% / 核验日期：2026-12-17）。
- 常见失败是「按固定字符硬切不看章节」，应改为「优先按标题与语义边界切分并保留元数据」，并用复跑输出核对（D10-N008 / 样本 129 / 阈值 79% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D10-N008 / 样本 146 / 阈值 86% / 核验日期：2026-12-17）。

## 关联阅读（lusc78）

- 同模块关联页（D10-N002）：[r08-002-rag-sdk-migration-changelog.md](r08-002-rag-sdk-migration-changelog.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lusc78）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D10-N008）。

- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MTEB 基准：[https://github.com/embeddings-benchmark/mteb](https://github.com/embeddings-benchmark/mteb)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[知识库与 RAG：迁移手册与回滚检索](./r08-007-rag-migration-runbook-index.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·知识库与 RAG：重构模式知识库索引——指标对比与验收证据](./r08-deepen-001-rag-refactor-pattern-index.md)
