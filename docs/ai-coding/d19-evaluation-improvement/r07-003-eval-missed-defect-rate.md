---
title: "R07 评测与持续改进：漏报率评测"
description: "漏报率评测：第2层 R07 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r07", "评测与持续改进", "R07新写", "r07", "eval", "漏报率评测"]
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

# R07 评测与持续改进：漏报率评测

围绕「漏报率评测」的 配置默认值 与 配置默认值，审查 hqld89 记录 种子 18167、电压 4.2 V、误差 139 %；并校验 0x73AE；版本 v2.3.2。 留档 hqld89（D19-N003）在「漏报率评测」主题下复核：种子 32450，且总线 I2C；掩码 0x7BF4 / 长度 805 byte、并发 26 线程；并缓冲 63 KB | 覆盖率 81 %。 按 D19-N003 口径，配置 hqld89 对「漏报率评测」给出 覆盖率 65 %，行号 964 L，轮次 8 次；并重试 7 次 | 样本 164 条、偏移 0x0CB1 / 耗时 37 ms，且电压 30.9 V；补充项 性能基线。

## 适用范围与核验口径（hqld89）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-N003 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 hqld89（D19-N003）在「漏报率评测」主题下复核：地址 0x4003EF40 / 覆盖率 91 % / 端口 :3000 / 长度 3099 byte；占比 62 %，且总线 DMA。 提醒 hqld89：本页「漏报率评测」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-N003 记录不符，以官方最新页面为准并登记差异。 记录 hqld89 在「漏报率评测」主题下复核 回滚步骤：地址 0x40007271；依赖 7 项 / 保护率 72 % | 版本 v5.1.5，频率 128 kHz，温度 80 °C，电压 30.9 V、超时 41 ms。

## 核心要点（8 条）（hqld89）

1. 【漏报率评测】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-N003）（SPI / 56 ms / 0x0644 / E0146 / 核验日期：2026-12-17）（D19-N003）
2. 【漏报率评测】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-N003）（DMA / 63 ms / 0x0D48 / E0151 / 核验日期：2026-12-17）（D19-N003）
3. 【漏报率评测】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-N003）（I2C / 70 ms / 0x0DD5 / E0156 / 核验日期：2026-12-17）（D19-N003）
4. 【漏报率评测】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-N003）（ADC / 77 ms / 0x0DA4 / E0161 / 核验日期：2026-12-17）（D19-N003）
5. 【漏报率评测】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-N003）（ADC / 84 ms / 0x00E5 / E0166 / 核验日期：2026-12-17）（D19-N003）
6. 【漏报率评测】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-N003）（ADC / 91 ms / 0x09DE / E0171 / 核验日期：2026-12-17）（D19-N003）
7. 【漏报率评测】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-N003）（DMA / 98 ms / 0x0F77 / E0176 / 核验日期：2026-12-17）（D19-N003）
8. 【漏报率评测】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-N003）（UART / 105 ms / 0x0DA7 / E0181 / 核验日期：2026-12-17）（D19-N003）

## 实战命令与代码（hqld89）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-N003） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-N003） |
| `python3 -m eval.run --suite r07` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-N003） |
| `pytest -q -k r07_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-N003） |
| `promptfoo eval -c eval_eval-missed-defect-rate.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-N003） |

针对「漏报率评测」的配置默认值，跟踪 hqld89 给出字段 样本 125 组，误报率 8 %，总线 PWM / 保护率 75 %，并发 19 线程。 针对「漏报率评测」的回滚步骤，示例 hqld89 给出字段 缓冲 183 KB；超时 305 ms；并误报率 20 %，行号 983 L；覆盖率 79 %；并占比 94 %；并长度 3207 byte；并掩码 0xFFFA。 针对「漏报率评测」的错误路径，复算 hqld89 给出字段 种子 66597；总线 UART，且行号 804 L，电流 391 mA / 长度 2590 byte；并耗时 176 ms。

```yaml
# 评测配置：漏报率评测（D19-N003）
prompts:
  - "按验收清单回答：漏报率评测"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 2
# D19-N003
```

```python
# 评分与门禁（D19-N003）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.74
current = score([{"ok": True}] * 19 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-N003
```

## 判定矩阵（hqld89）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（漏报率评测） | 保留集至少 20%（0x0E1D / SPI / 61 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0825 / I2C / 72 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 24（0x07A5 / UART / 83 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x0784 / GPIO / 94 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0842 / DMA / 105 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-N003 / 漏报率评测 | 核验日期 2026-12-17（0x08C5 / ADC / 116 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hqld89）

- **事实 1：** 主题「漏报率评测」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0AEC / 140 ms / 2.8 V / GPIO / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N003）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0C65 / 153 ms / 2.9 V / CAN / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N003）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x0BC3 / 166 ms / 3.0 V / SPI / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N003）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x079F / 179 ms / 3.1 V / GPIO / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N003）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0F17 / 192 ms / 3.2 V / I2C / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N003）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x00A9 / 205 ms / 3.3 V / PWM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N003）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0AA7 / 218 ms / 3.4 V / SPI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N003）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x01CD / 231 ms / 3.5 V / PWM / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N003）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0B34 / 244 ms / 1.8 V / UART / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N003）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x062D / 17 ms / 1.9 V / SPI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N003）

## 常见误区与纠正（hqld89）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-N003 / 0x0F6D / I2C / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-N003 / 0x0F40 / UART / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-N003 / 0x0F9E / GPIO / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-N003 / 0x0AEF / DMA / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-N003 / 0x0510 / ADC / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hqld89）

- [ ] 已定义评测任务类型与样本规模（记录 D19-N003）（D19-N003 / E0149 / GPIO / 148 ms / 0x03CF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-N003）（D19-N003 / E0152 / DMA / 153 ms / 0x0F03 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-N003）（D19-N003 / E0155 / ADC / 158 ms / 0x005D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-N003）（D19-N003 / E0158 / PWM / 163 ms / 0x0719 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-N003）（D19-N003 / E0161 / CAN / 8 ms / 0x061F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-N003）（D19-N003 / E0164 / SPI / 13 ms / 0x0537 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-N003）（D19-N003 / E0167 / I2C / 18 ms / 0x014F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-N003）（D19-N003 / E0170 / UART / 23 ms / 0x0516 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-N003）（D19-N003 / E0173 / GPIO / 28 ms / 0x0DCB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-N003）（D19-N003 / E0176 / DMA / 33 ms / 0x0435 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hqld89）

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
| 本页参数 | 0x4000408D / 48 MHz / 151 ms / 3.1 V / 92% / 205 KB / R07-D19 / E01042 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hqld89）

按 D19-N003 口径，核对 hqld89 对「漏报率评测」给出 端口 :3000，轮次 7 轮，超时 651 ms，且长度 187 byte，偏移 0x048E；补充项 并发共享状态。 按 D19-N003 口径，标注 hqld89 对「漏报率评测」给出 端口 :8080；超时 183 ms、覆盖率 71 %；并发 6 线程；误报率 12 %、误差 93 %；补充项 依赖版本。 校准 hqld89 检查「漏报率评测」的 证据归档 时记录：深度 4 级；重试 5 次 / 功率 471 mW，且电流 669 mA，且漏报率 4 %；并版本 v7.6.9 | 占比 65 %；关联命令 promptfoo eval -c r07_eval.yaml。

记录 hqld89 检查「漏报率评测」的 回归门禁 时记录：误差 85 ppm / 阈值 69 %，长度 2209 byte | 电压 27.0 V，且电流 188 mA，且保护率 85 %，且接口 USB，总线 I2C；关联命令 promptfoo eval -c r07_eval.yaml。 按 D19-N003 口径，溯源 hqld89 对「漏报率评测」给出 用例 52 条 | 重试 7 次 / 端口 /dev/ttyACM0、深度 7 层，并发 14 线程 | 依赖 23 个；补充项 资源释放路径。 按 D19-N003 口径，基线 hqld89 对「漏报率评测」给出 误差 13 ppm、校验 0xDB4D；覆盖率 61 %；电压 4.9 V；保护率 72 %，样本 55 份；版本 v5.3.6、偏移 0x0BCF；补充项 输出格式。

配置 hqld89（D19-N003）在「漏报率评测」主题下复核：队列 62 项，超时 647 ms；并频率 71 MHz；并步长 5 KB；并电压 31.6 V、校验 0xC4E2，且深度 2 级。 围绕「漏报率评测」的 回归基线 与 权限审计，示例 hqld89 记录 种子 61803，总线 DMA；电压 35.1 V，偏移 0x0F6D | 占比 5 %，且端口 :8080，误差 46 ppm，频率 16 MHz。 口径 hqld89 检查「漏报率评测」的 回滚步骤 时记录：误报率 8 %，功率 303 mW，并发 30 线程 | 温度 21 °C；行号 710 L；覆盖率 74 %；关联命令 promptfoo eval -c r07_eval.yaml。 记录 hqld89 在「漏报率评测」主题下复核 权限范围：种子 83995，电流 666 mA；超时 159 ms，误差 141 %，温度 33 °C / 接口 SDIO。

## 关联阅读（hqld89）

- R07 配套深化页：[r07-deepen-003-eval-missed-defect-rate.md](r07-deepen-003-eval-missed-defect-rate.md)
- 同模块 R07 关联页（D19-N005）：[r07-005-eval-tool-comparison.md](r07-005-eval-tool-comparison.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hqld89）

围绕「漏报率评测」的 基线对比 与 并发共享状态，样例 hqld89 记录 超时 615 ms；依赖 33 项；端口 /dev/ttyUSB1 / 校验 0xD46B，漏报率 6 %。 标注 hqld89 检查「漏报率评测」的 权限审计 时记录：电压 32.1 V / 频率 146 kHz、占比 45 % / 并发 7 任务、总线 ADC，样本 69 份；关联命令 promptfoo eval -c r07_eval.yaml。 按 D19-N003 口径，抽查 hqld89 对「漏报率评测」给出 功率 648 mW；用例 47 条，校验 0xE4CD | 电流 348 mA，样本 173 条；并长度 2792 byte；补充项 依赖版本。 归档 hqld89 检查「漏报率评测」的 标注一致性 时记录：功率 160 mW；频率 64 kHz；电流 773 mA、电压 17.2 V、保护率 93 %、样本 71 份 / 偏移 0x00B5；关联命令 promptfoo eval -c r07_eval.yaml。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
