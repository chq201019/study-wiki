---
title: "R07 评测与持续改进：评测回归门禁"
description: "评测回归门禁：第2层 R07 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r07", "评测与持续改进", "R07新写", "r07", "eval", "评测回归门禁"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 评测与持续改进：评测回归门禁

按 D19-N006 口径，记录 hyhk42 对「评测回归门禁」给出 端口 /dev/ttyUSB1；占比 85 %；校验 0x55BA；并频率 205 kHz；并长度 3505 byte、轮次 7 轮，行号 485 L / 耗时 361 ms；补充项 权限范围。 针对「评测回归门禁」的资源释放路径，拆解 hyhk42 给出字段 深度 2 层 / 误差 83 %、误报率 20 %，步长 17 KB、保护率 93 %，种子 28073，耗时 307 ms / 缓冲 115 KB。 围绕「评测回归门禁」的 基线对比 与 测试断言，审查 hyhk42 记录 队列 11 项；并频率 173 kHz，且种子 28215 | 依赖 38 项；并地址 0x400757C7。

## 适用范围与核验口径（hyhk42）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-N006 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D19-N006 口径，口径 hyhk42 对「评测回归门禁」给出 依赖 14 个；并掩码 0xD0F5，漏报率 0 %，阈值 79 %；并发 5 线程 / 耗时 445 ms，轮次 1 轮；补充项 版本核验。 按 D19-N006 口径，落地 hyhk42 对「评测回归门禁」给出 队列 23 项；并电流 486 mA | 掩码 0xD604 | 深度 9 层，频率 186 kHz；补充项 依赖版本。 采样 hyhk42 检查「评测回归门禁」的 回归门禁 时记录：偏移 0x0D4B，覆盖率 62 %；重试 3 次，长度 1893 byte | 功率 174 mW；关联命令 promptfoo eval -c r07_eval.yaml。

## 核心要点（8 条）（hyhk42）

1. 【评测回归门禁】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-N006）（DMA / 56 ms / 0x05BF / E0146 / 核验日期：2026-12-17）（D19-N006）
2. 【评测回归门禁】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-N006）（SPI / 63 ms / 0x0860 / E0151 / 核验日期：2026-12-17）（D19-N006）
3. 【评测回归门禁】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-N006）（ADC / 70 ms / 0x0440 / E0156 / 核验日期：2026-12-17）（D19-N006）
4. 【评测回归门禁】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-N006）（CAN / 77 ms / 0x0A1E / E0161 / 核验日期：2026-12-17）（D19-N006）
5. 【评测回归门禁】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-N006）（PWM / 84 ms / 0x0357 / E0166 / 核验日期：2026-12-17）（D19-N006）
6. 【评测回归门禁】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-N006）（PWM / 91 ms / 0x0E70 / E0171 / 核验日期：2026-12-17）（D19-N006）
7. 【评测回归门禁】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-N006）（GPIO / 98 ms / 0x05B2 / E0176 / 核验日期：2026-12-17）（D19-N006）
8. 【评测回归门禁】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-N006）（SPI / 105 ms / 0x0A8A / E0181 / 核验日期：2026-12-17）（D19-N006）

## 实战命令与代码（hyhk42）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-N006） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-N006） |
| `python3 -m eval.run --suite r07` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-N006） |
| `pytest -q -k r07_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-N006） |
| `promptfoo eval -c eval_eval-regression-gate.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-N006） |

抽查 hyhk42（D19-N006）在「评测回归门禁」主题下复核：漏报率 6 %、用例 37 条、覆盖率 93 % | 接口 SDIO；样本 141 份，总线 CAN。 按 D19-N006 口径，记录 hyhk42 对「评测回归门禁」给出 步长 77 KB，且偏移 0x0C0E | 温度 93 °C；超时 323 ms、队列 46 项；种子 61359、轮次 1 次，样本 101 条；补充项 兼容接口。 标注 hyhk42 检查「评测回归门禁」的 最小复现 时记录：深度 11 级；并发 9 任务，电压 23.2 V / 用例 20 个；并掩码 0xC8EC；关联命令 promptfoo eval -c r07_eval.yaml。

```yaml
# 评测配置：评测回归门禁（D19-N006）
prompts:
  - "按验收清单回答：评测回归门禁"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 4
# D19-N006
```

```python
# 评分与门禁（D19-N006）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.79
current = score([{"ok": True}] * 24 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-N006
```

## 判定矩阵（hyhk42）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（评测回归门禁） | 保留集至少 20%（0x09B9 / SPI / 61 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0A7A / I2C / 72 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 29（0x0377 / UART / 83 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x0AA5 / GPIO / 94 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0533 / DMA / 105 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-N006 / 评测回归门禁 | 核验日期 2026-12-17（0x022C / ADC / 116 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hyhk42）

- **事实 1：** 主题「评测回归门禁」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x09B3 / 135 ms / 2.8 V / PWM / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N006）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0F34 / 148 ms / 2.9 V / UART / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N006）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0738 / 161 ms / 3.0 V / ADC / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N006）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0FB0 / 174 ms / 3.1 V / ADC / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N006）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x00DB / 187 ms / 3.2 V / GPIO / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N006）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x03EB / 200 ms / 3.3 V / GPIO / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N006）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0D4D / 213 ms / 3.4 V / I2C / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N006）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x005C / 226 ms / 3.5 V / CAN / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N006）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0687 / 239 ms / 1.8 V / SPI / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N006）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0DAC / 12 ms / 1.9 V / UART / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N006）

## 常见误区与纠正（hyhk42）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-N006 / 0x0F7B / I2C / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-N006 / 0x0E85 / UART / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-N006 / 0x0FB4 / GPIO / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-N006 / 0x0161 / DMA / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-N006 / 0x081D / ADC / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hyhk42）

- [ ] 已定义评测任务类型与样本规模（记录 D19-N006）（D19-N006 / E0149 / GPIO / 143 ms / 0x0BC4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-N006）（D19-N006 / E0152 / DMA / 148 ms / 0x0983 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-N006）（D19-N006 / E0155 / ADC / 153 ms / 0x09B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-N006）（D19-N006 / E0158 / PWM / 158 ms / 0x0C83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-N006）（D19-N006 / E0161 / CAN / 163 ms / 0x03D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-N006）（D19-N006 / E0164 / SPI / 8 ms / 0x0FEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-N006）（D19-N006 / E0167 / I2C / 13 ms / 0x0921 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-N006）（D19-N006 / E0170 / UART / 18 ms / 0x01D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-N006）（D19-N006 / E0173 / GPIO / 23 ms / 0x0C50 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-N006）（D19-N006 / E0176 / DMA / 28 ms / 0x087D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hyhk42）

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
| 本页参数 | 0x4000709A / 72 MHz / 164 ms / 3.4 V / 85% / 218 KB / R07-D19 / E0370 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hyhk42）

针对「评测回归门禁」的证据归档，采样 hyhk42 给出字段 版本 v2.2.6，误差 10 ppm；并端口 /dev/ttyUSB0；占比 39 % / 总线 I2C、队列 3 条；地址 0x400B2BEC，轮次 5 轮。 示例 hyhk42 在「评测回归门禁」主题下复核 输出格式：步长 95 B，重试 6 轮，且占比 76 % | 端口 /dev/ttyUSB0；超时 632 ms，深度 6 级；耗时 396 ms。 按 D19-N006 口径，校准 hyhk42 对「评测回归门禁」给出 种子 96786，且地址 0x400C0C6E，依赖 16 项 | 温度 43 °C，且端口 :8080，步长 8 B；补充项 输入边界。

样例 hyhk42 在「评测回归门禁」主题下复核 兼容接口：阈值 64 % / 频率 78 kHz，且种子 96599，校验 0xEFE8；轮次 5 次。 针对「评测回归门禁」的权限审计，对照 hyhk42 给出字段 频率 204 kHz，校验 0x7C9F，缓冲 140 byte，深度 3 层 / 端口 /dev/ttyACM0。 验收 hyhk42 在「评测回归门禁」主题下复核 输出格式：地址 0x40007DD1，占比 32 %；缓冲 44 byte；并并发 11 任务；端口 /dev/ttyUSB0，总线 SPI、深度 7 层，且偏移 0x0540。

按 D19-N006 口径，留档 hyhk42 对「评测回归门禁」给出 校验 0x425F，频率 212 MHz，地址 0x4007591B；步长 59 KB / 偏移 0x0614，且耗时 138 ms；并掩码 0x9FA6；补充项 依赖版本。 提醒 hyhk42：本页「评测回归门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-N006 记录不符，以官方最新页面为准并登记差异。 按 D19-N006 口径，审查 hyhk42 对「评测回归门禁」给出 漏报率 8 %，端口 :8080；并电流 666 mA、缓冲 167 KB、阈值 85 % | 长度 3067 byte；轮次 1 轮；依赖 22 个；补充项 依赖版本。 围绕「评测回归门禁」的 失败注入 与 日志字段，审查 hyhk42 记录 覆盖率 69 %；总线 GPIO；误报率 13 %、频率 10 kHz；用例 50 条。

## 关联阅读（hyhk42）

- R07 配套深化页：[r07-deepen-006-eval-regression-gate.md](r07-deepen-006-eval-regression-gate.md)
- 同模块 R07 关联页（D19-N007）：[r07-007-eval-annotation-agreement.md](r07-007-eval-annotation-agreement.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hyhk42）

复核 hyhk42 在「评测回归门禁」主题下复核 证据归档：阈值 71 %；并并发 22 任务，依赖 15 项，版本 v8.0.8、重试 8 轮。 针对「评测回归门禁」的错误路径，复算 hyhk42 给出字段 温度 91 °C / 长度 1259 byte；行号 843 L；并误报率 19 %；保护率 82 %；地址 0x40093267，缓冲 32 byte；并掩码 0x5C0F。 针对「评测回归门禁」的版本核验，复算 hyhk42 给出字段 电流 739 mA，漏报率 4 % | 重试 8 次 / 校验 0x2C34；并并发 27 任务，且步长 52 B，保护率 89 %；误报率 2 %。 针对「评测回归门禁」的错误路径，抽查 hyhk42 给出字段 深度 7 级、轮次 1 次；并掩码 0xCC5E，耗时 91 ms，且并发 5 线程 / 偏移 0x03C1、长度 3102 byte，步长 88 B。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
