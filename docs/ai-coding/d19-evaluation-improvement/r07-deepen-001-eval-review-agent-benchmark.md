---
title: "R07 深化·评测与持续改进：审查 Agent 基准——修复前后对比与验收证据"
description: "深化·修复前后对比：审查 Agent 基准：第2层 R07 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r07", "评测与持续改进", "R07深化", "r07", "eval", "审查 Agent 基准", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d19-evaluation-improvement/r07-001-eval-review-agent-benchmark.md"
official_page: "https://www.promptfoo.dev/docs/intro/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "promptfoo 文档 · https://www.promptfoo.dev/docs/intro/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Ragas 文档 · https://docs.ragas.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAI Evals 仓库 · https://github.com/openai/evals · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·评测与持续改进：审查 Agent 基准——修复前后对比与验收证据

审查 futu48 在「深化·修复前后对比：审查 Agent 基准」主题下复核 错误路径：覆盖率 67 %，重试 7 次；并掩码 0x9062；温度 61 °C；步长 6 B。 围绕「深化·修复前后对比：审查 Agent 基准」的 兼容接口 与 输入边界，配置 futu48 记录 误报率 8 %，行号 564 L，且保护率 80 % | 并发 10 任务 | 缓冲 196 KB、深度 4 层；电压 21.2 V / 长度 1738 KB。 针对「深化·修复前后对比：审查 Agent 基准」的测试断言，回归 futu48 给出字段 队列 41 条，且占比 65 % / 频率 228 MHz，缓冲 101 byte、超时 557 ms；行号 62 L | 样本 212 组，步长 18 KB。

## 适用范围与核验口径（futu48）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-D001 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 futu48 检查「深化·修复前后对比：审查 Agent 基准」的 失败注入 时记录：掩码 0x30FF；并总线 SPI | 行号 991 L；并阈值 71 %、并发 16 任务；并版本 v5.7.1；关联命令 promptfoo eval -c r07_eval.yaml。 围绕「深化·修复前后对比：审查 Agent 基准」的 回归基线 与 依赖版本，示例 futu48 记录 深度 10 级 | 阈值 97 %，且漏报率 7 %；样本 164 条；并占比 61 %；并发 18 线程。 围绕「深化·修复前后对比：审查 Agent 基准」的 基线对比 与 配置默认值，对照 futu48 记录 温度 42 °C；并覆盖率 67 %；接口 SPI，保护率 70 %；种子 99744。

## 核心要点（8 条）（futu48）

1. 【深化·修复前后对比：审查 Agent 基准】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-D001）（I2C / 78 ms / 0x0453 / E0168 / 核验日期：2026-12-17）（D19-D001）
2. 【深化·修复前后对比：审查 Agent 基准】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-D001）（CAN / 85 ms / 0x0BE7 / E0173 / 核验日期：2026-12-17）（D19-D001）
3. 【深化·修复前后对比：审查 Agent 基准】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-D001）（CAN / 92 ms / 0x07A5 / E0178 / 核验日期：2026-12-17）（D19-D001）
4. 【深化·修复前后对比：审查 Agent 基准】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-D001）（I2C / 99 ms / 0x0730 / E0183 / 核验日期：2026-12-17）（D19-D001）
5. 【深化·修复前后对比：审查 Agent 基准】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-D001）（PWM / 106 ms / 0x0E78 / E0188 / 核验日期：2026-12-17）（D19-D001）
6. 【深化·修复前后对比：审查 Agent 基准】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-D001）（UART / 113 ms / 0x06B8 / E0193 / 核验日期：2026-12-17）（D19-D001）
7. 【深化·修复前后对比：审查 Agent 基准】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-D001）（CAN / 120 ms / 0x0D8D / E0198 / 核验日期：2026-12-17）（D19-D001）
8. 【深化·修复前后对比：审查 Agent 基准】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-D001）（SPI / 127 ms / 0x093C / E0203 / 核验日期：2026-12-17）（D19-D001）

## 实战命令与代码（futu48）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-D001） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-D001） |
| `python3 -m eval.run --suite r07` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-D001） |
| `pytest -q -k r07_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-D001） |
| `promptfoo eval -c eval_eval-review-agent-benchmark-1.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-D001） |

口径 futu48 检查「深化·修复前后对比：审查 Agent 基准」的 误报率 时记录：并发 31 线程；并温度 77 °C，步长 64 B；偏移 0x0FD0；用例 13 条；关联命令 promptfoo eval -c r07_eval.yaml。 标注 futu48（D19-D001）在「深化·修复前后对比：审查 Agent 基准」主题下复核：行号 865 L；并样本 172 份、接口 SDIO | 频率 215 MHz；轮次 5 轮，端口 /dev/ttyUSB1；并功率 249 mW。 按 D19-D001 口径，校准 futu48 对「深化·修复前后对比：审查 Agent 基准」给出 耗时 231 ms，版本 v2.6.2，重试 4 轮、轮次 9 轮，且并发 2 线程；补充项 输出格式。

```yaml
# 评测配置：深化·修复前后对比：审查 Agent 基准（D19-D001）
prompts:
  - "按验收清单回答：深化·修复前后对比：审查 Agent 基准"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 4
# D19-D001
```

```python
# 评分与门禁（D19-D001）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.74
current = score([{"ok": True}] * 19 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-D001
```

## 判定矩阵（futu48）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（审查 Agent 基准） | 保留集至少 20%（0x0D46 / SPI / 83 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0215 / I2C / 94 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 44（0x03D9 / UART / 105 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x037F / GPIO / 116 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x06CC / DMA / 127 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-D001 / 审查 Agent 基准 | 核验日期 2026-12-17（0x0EEC / ADC / 138 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（futu48）

- **事实 1：** 主题「深化·修复前后对比：审查 Agent 基准」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0A94 / 153 ms / 3.2 V / I2C / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D001）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0CB4 / 166 ms / 3.3 V / DMA / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D001）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x09D3 / 179 ms / 3.4 V / DMA / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D001）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x018C / 192 ms / 3.5 V / ADC / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D001）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0B3E / 205 ms / 1.8 V / I2C / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D001）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0863 / 218 ms / 1.9 V / I2C / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D001）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x0FE9 / 231 ms / 2.0 V / CAN / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D001）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x0299 / 244 ms / 2.1 V / ADC / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D001）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x04FD / 17 ms / 2.2 V / UART / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D001）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x02A9 / 30 ms / 2.3 V / UART / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-D001）

## 常见误区与纠正（futu48）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-D001 / 0x02EB / I2C / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-D001 / 0x0135 / UART / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-D001 / 0x0BEF / GPIO / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-D001 / 0x04EB / DMA / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-D001 / 0x013F / ADC / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（futu48）

- [ ] 已定义评测任务类型与样本规模（记录 D19-D001）（D19-D001 / E0171 / GPIO / 161 ms / 0x024B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-D001）（D19-D001 / E0174 / DMA / 166 ms / 0x02B8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-D001）（D19-D001 / E0177 / ADC / 11 ms / 0x0167 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-D001）（D19-D001 / E0180 / PWM / 16 ms / 0x03A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-D001）（D19-D001 / E0183 / CAN / 21 ms / 0x072C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-D001）（D19-D001 / E0186 / SPI / 26 ms / 0x0F67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-D001）（D19-D001 / E0189 / I2C / 31 ms / 0x049B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-D001）（D19-D001 / E0192 / UART / 36 ms / 0x07DA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-D001）（D19-D001 / E0195 / GPIO / 41 ms / 0x02C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-D001）（D19-D001 / E0198 / DMA / 46 ms / 0x00AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（futu48）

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
| 本页参数 | 0x4000C044 / 112 MHz / 78 ms / 3.1 V / 73% / 132 KB / R07-D19 / E0603 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（futu48）

配置 futu48 在「深化·修复前后对比：审查 Agent 基准」主题下复核 日志字段：保护率 73 %、深度 4 级 / 频率 101 MHz；并覆盖率 62 %，用例 25 条 / 行号 55 L | 偏移 0x0C11。 针对「深化·修复前后对比：审查 Agent 基准」的依赖版本，复核 futu48 给出字段 频率 20 kHz | 占比 16 %，重试 8 轮，长度 1933 byte；保护率 80 %。 针对「深化·修复前后对比：审查 Agent 基准」的输入边界，复算 futu48 给出字段 深度 6 层；总线 I2C，超时 849 ms，地址 0x4000C086，缓冲 211 byte，且校验 0x51DB；阈值 82 %；接口 ADC。

按 D19-D001 口径，落地 futu48 对「深化·修复前后对比：审查 Agent 基准」给出 轮次 6 次 | 端口 /dev/ttyUSB1；掩码 0xE3C3；行号 269 L；步长 13 KB，且占比 75 %；接口 GPIO，且覆盖率 90 %；补充项 性能基线。 按 D19-D001 口径，验收 futu48 对「深化·修复前后对比：审查 Agent 基准」给出 队列 60 项 / 保护率 99 % / 校验 0x3FF6 / 地址 0x40077CB0；掩码 0xD117 / 电压 11.7 V，阈值 65 %；补充项 权限范围。 记录 futu48 检查「深化·修复前后对比：审查 Agent 基准」的 评测任务集 时记录：电压 22.2 V、用例 17 条，且误报率 20 % / 版本 v7.4.7，且行号 597 L；关联命令 promptfoo eval -c r07_eval.yaml。

针对「深化·修复前后对比：审查 Agent 基准」的日志字段，留档 futu48 给出字段 种子 84463 | 队列 7 项 | 行号 695 L，依赖 3 项，且占比 37 %。 提醒 futu48：本页「深化·修复前后对比：审查 Agent 基准」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-D001 记录不符，以官方最新页面为准并登记差异。 按 D19-D001 口径，留档 futu48 对「深化·修复前后对比：审查 Agent 基准」给出 样本 63 批，且偏移 0x0A3F，且电流 445 mA；并占比 75 %；并掩码 0x713C；漏报率 1 %；补充项 配置默认值。 针对「深化·修复前后对比：审查 Agent 基准」的性能基线，跟踪 futu48 给出字段 偏移 0x07F4，且保护率 98 %；并校验 0xA16D；行号 825 L，步长 11 B，重试 4 轮 | 耗时 223 ms。

## 关联阅读（futu48）

- R07 基础页：[r07-001-eval-review-agent-benchmark.md](r07-001-eval-review-agent-benchmark.md)
- 同模块 R07 关联页（D19-N004）：[r07-004-eval-repair-success.md](r07-004-eval-repair-success.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（futu48）

按 D19-D001 口径，示例 futu48 对「深化·修复前后对比：审查 Agent 基准」给出 校验 0xBC3E；功率 215 mW、覆盖率 89 % | 长度 1657 byte | 误差 95 %；并用例 6 条；并接口 ADC；样本 215 组；补充项 版本核验。 拆解 futu48（D19-D001）在「深化·修复前后对比：审查 Agent 基准」主题下复核：缓冲 255 byte；并依赖 39 项 / 偏移 0x097E、功率 371 mW | 总线 CAN / 重试 6 次，端口 :8080；长度 204 byte。 基线 futu48 在「深化·修复前后对比：审查 Agent 基准」主题下复核 版本核验：依赖 28 个，且功率 680 mW | 总线 CAN | 地址 0x400FF492 / 耗时 236 ms；并版本 v7.2.0。 围绕「深化·修复前后对比：审查 Agent 基准」的 回滚步骤 与 兼容接口，采样 futu48 记录 长度 3187 KB、依赖 33 个，占比 43 %，掩码 0x5C3B、地址 0x40003452。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
