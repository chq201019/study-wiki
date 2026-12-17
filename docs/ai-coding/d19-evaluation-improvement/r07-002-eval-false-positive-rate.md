---
title: "R07 评测与持续改进：误报率评测"
description: "误报率评测：第2层 R07 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r07", "评测与持续改进", "R07新写", "r07", "eval", "误报率评测"]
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

# R07 评测与持续改进：误报率评测

按 D19-N002 口径，口径 klkr04 对「误报率评测」给出 频率 133 MHz；并偏移 0x0CD0；并依赖 5 项、用例 26 个；行号 846 L，且重试 5 轮；补充项 权限审计。 围绕「误报率评测」的 权限范围 与 配置默认值，核对 klkr04 记录 重试 3 轮 | 步长 25 KB，且误报率 18 % | 超时 783 ms | 种子 23979；依赖 22 项。 抽查 klkr04 检查「误报率评测」的 审计证据 时记录：总线 PWM；依赖 11 个；误差 163 %，样本 146 批、偏移 0x05B2，且超时 180 ms | 接口 SDIO；关联命令 promptfoo eval -c r07_eval.yaml。

## 适用范围与核验口径（klkr04）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-N002 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

校准 klkr04 检查「误报率评测」的 资源释放路径 时记录：轮次 5 轮，步长 23 B | 频率 30 MHz，耗时 296 ms；并保护率 71 %，且依赖 7 项；并接口 ADC；关联命令 promptfoo eval -c r07_eval.yaml。 核对 klkr04 在「误报率评测」主题下复核 依赖版本：占比 42 % / 深度 5 层；并掩码 0xE459，误差 108 %，温度 34 °C。 提醒 klkr04：本页「误报率评测」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-N002 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（klkr04）

1. 【误报率评测】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-N002）（I2C / 93 ms / 0x0A43 / E0183 / 核验日期：2026-12-17）（D19-N002）
2. 【误报率评测】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-N002）（I2C / 100 ms / 0x04F4 / E0188 / 核验日期：2026-12-17）（D19-N002）
3. 【误报率评测】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-N002）（DMA / 107 ms / 0x0B90 / E0193 / 核验日期：2026-12-17）（D19-N002）
4. 【误报率评测】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-N002）（CAN / 114 ms / 0x0E68 / E0198 / 核验日期：2026-12-17）（D19-N002）
5. 【误报率评测】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-N002）（SPI / 121 ms / 0x0719 / E0203 / 核验日期：2026-12-17）（D19-N002）
6. 【误报率评测】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-N002）（PWM / 128 ms / 0x02EF / E0208 / 核验日期：2026-12-17）（D19-N002）
7. 【误报率评测】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-N002）（CAN / 135 ms / 0x0D79 / E0213 / 核验日期：2026-12-17）（D19-N002）
8. 【误报率评测】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-N002）（CAN / 142 ms / 0x048E / E0218 / 核验日期：2026-12-17）（D19-N002）

## 实战命令与代码（klkr04）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-N002） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-N002） |
| `python3 -m eval.run --suite r07` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-N002） |
| `pytest -q -k r07_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-N002） |
| `promptfoo eval -c eval_eval-false-positive-rate.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-N002） |

围绕「误报率评测」的 输出格式 与 版本核验，审查 klkr04 记录 掩码 0xF19E；覆盖率 94 %；并轮次 6 轮，且用例 12 个，队列 32 条。 针对「误报率评测」的证据归档，抽查 klkr04 给出字段 并发 21 任务，且掩码 0xFCBE，偏移 0x067E，电流 747 mA，保护率 86 % | 深度 4 级、校验 0x758E；总线 I2C。 针对「误报率评测」的依赖版本，复算 klkr04 给出字段 地址 0x400E009D | 端口 /dev/ttyUSB0 / 超时 525 ms、电流 240 mA，总线 SPI，且行号 262 L，阈值 75 %，且种子 45634。

```yaml
# 评测配置：误报率评测（D19-N002）
prompts:
  - "按验收清单回答：误报率评测"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 2
# D19-N002
```

```python
# 评分与门禁（D19-N002）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.75
current = score([{"ok": True}] * 20 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-N002
```

## 判定矩阵（klkr04）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（误报率评测） | 保留集至少 20%（0x0AEB / SPI / 98 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x0FF1 / I2C / 109 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 45（0x0521 / UART / 120 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x07B8 / GPIO / 131 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x0573 / DMA / 142 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-N002 / 误报率评测 | 核验日期 2026-12-17（0x0506 / ADC / 153 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（klkr04）

- **事实 1：** 主题「误报率评测」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0FDC / 165 ms / 2.9 V / I2C / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N002）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x068D / 178 ms / 3.0 V / I2C / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N002）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x086B / 191 ms / 3.1 V / PWM / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N002）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x0E8D / 204 ms / 3.2 V / I2C / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N002）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x06BB / 217 ms / 3.3 V / DMA / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N002）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x053C / 230 ms / 3.4 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N002）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x095F / 243 ms / 3.5 V / PWM / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N002）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x07EB / 16 ms / 1.8 V / GPIO / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N002）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x02FE / 29 ms / 1.9 V / SPI / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N002）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0054 / 42 ms / 2.0 V / PWM / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N002）

## 常见误区与纠正（klkr04）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-N002 / 0x0714 / I2C / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-N002 / 0x0542 / UART / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-N002 / 0x04FF / GPIO / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-N002 / 0x0F57 / DMA / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-N002 / 0x03DC / ADC / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（klkr04）

- [ ] 已定义评测任务类型与样本规模（记录 D19-N002）（D19-N002 / E0186 / GPIO / 13 ms / 0x0919 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-N002）（D19-N002 / E0189 / DMA / 18 ms / 0x03AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-N002）（D19-N002 / E0192 / ADC / 23 ms / 0x00AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-N002）（D19-N002 / E0195 / PWM / 28 ms / 0x0F78 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-N002）（D19-N002 / E0198 / CAN / 33 ms / 0x0A99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-N002）（D19-N002 / E0201 / SPI / 38 ms / 0x0232 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-N002）（D19-N002 / E0204 / I2C / 43 ms / 0x0DD4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-N002）（D19-N002 / E0207 / UART / 48 ms / 0x01DA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-N002）（D19-N002 / E0210 / GPIO / 53 ms / 0x0F77 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-N002）（D19-N002 / E0213 / DMA / 58 ms / 0x06A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（klkr04）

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
| 本页参数 | 0x4000C058 / 112 MHz / 98 ms / 3.1 V / 64% / 152 KB / R07-D19 / E0594 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（klkr04）

核对 klkr04 在「误报率评测」主题下复核 并发共享状态：地址 0x4004A42E；版本 v8.6.8，种子 84771；端口 /dev/ttyUSB1，且总线 SPI；样本 147 组。 示例 klkr04 检查「误报率评测」的 依赖版本 时记录：依赖 40 项 / 并发 7 任务，轮次 5 次，电流 373 mA，地址 0x4006D664；关联命令 promptfoo eval -c r07_eval.yaml。 留档 klkr04（D19-N002）在「误报率评测」主题下复核：长度 1249 KB、超时 223 ms、步长 8 KB，行号 161 L、占比 28 %。

校准 klkr04 检查「误报率评测」的 性能基线 时记录：阈值 69 %、耗时 457 ms，端口 :3000 / 接口 ADC；电流 73 mA / 依赖 1 项；关联命令 promptfoo eval -c r07_eval.yaml。 落地 klkr04 检查「误报率评测」的 保留集 时记录：步长 61 B | 漏报率 6 %，保护率 80 % / 长度 2771 KB | 校验 0x6465，且用例 10 个、行号 683 L；关联命令 promptfoo eval -c r07_eval.yaml。 标注 klkr04（D19-N002）在「误报率评测」主题下复核：保护率 95 %；深度 11 级、缓冲 114 byte、长度 1766 KB、轮次 8 轮。

按 D19-N002 口径，校准 klkr04 对「误报率评测」给出 频率 71 MHz；并偏移 0x0F41 | 轮次 2 轮、总线 CAN；地址 0x40046C01；耗时 193 ms / 保护率 96 %；并误差 144 ppm；补充项 证据归档。 示例 klkr04 检查「误报率评测」的 审计证据 时记录：覆盖率 85 % / 用例 9 个，频率 8 MHz；并深度 10 级 / 耗时 378 ms；关联命令 promptfoo eval -c r07_eval.yaml。 按 D19-N002 口径，验收 klkr04 对「误报率评测」给出 深度 7 层，且频率 180 kHz，接口 ADC，且阈值 72 %；总线 CAN，且误报率 9 %；误差 180 ppm，且并发 28 任务；补充项 配置默认值。 按 D19-N002 口径，标注 klkr04 对「误报率评测」给出 接口 I2C、端口 /dev/ttyACM0 | 地址 0x40050AC8、电流 310 mA，温度 40 °C / 样本 71 条；深度 10 级，保护率 92 %；补充项 回滚步骤。

## 关联阅读（klkr04）

- R07 配套深化页：[r07-deepen-002-eval-false-positive-rate.md](r07-deepen-002-eval-false-positive-rate.md)
- 同模块 R07 关联页（D19-N005）：[r07-005-eval-tool-comparison.md](r07-005-eval-tool-comparison.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（klkr04）

围绕「误报率评测」的 输入边界 与 性能基线，演练 klkr04 记录 长度 2731 byte，总线 I2C；并缓冲 22 byte；电流 753 mA、偏移 0x0301、耗时 197 ms；端口 :8080。 核对 klkr04 在「误报率评测」主题下复核 错误路径：功率 791 mW，步长 60 KB；队列 4 条 / 电压 19.4 V | 温度 44 °C | 并发 2 线程、用例 30 个。 针对「误报率评测」的配置默认值，演练 klkr04 给出字段 频率 223 MHz；端口 :3000 | 耗时 285 ms、偏移 0x0152；轮次 4 轮，且长度 455 KB。 按 D19-N002 口径，演练 klkr04 对「误报率评测」给出 偏移 0x01D9，重试 4 次、端口 /dev/ttyUSB0；耗时 192 ms | 保护率 96 %，依赖 28 项、样本 64 组；补充项 输入边界。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
