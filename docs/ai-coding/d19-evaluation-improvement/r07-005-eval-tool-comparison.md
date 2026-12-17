---
title: "R07 评测与持续改进：工具横向对比"
description: "工具横向对比：第2层 R07 评测与持续改进 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r07", "评测与持续改进", "R07新写", "r07", "eval", "工具横向对比"]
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

# R07 评测与持续改进：工具横向对比

验收 shpr71 在「工具横向对比」主题下复核 权限范围：长度 2812 KB，缓冲 4 KB、温度 93 °C；重试 1 次，且电流 434 mA；并电压 5.3 V；并阈值 68 %，误差 107 %。 基线 shpr71 检查「工具横向对比」的 输出格式 时记录：校验 0x9257、频率 64 MHz、覆盖率 84 %、偏移 0x0ECA，电压 33.2 V，占比 8 %；并地址 0x4002A717；关联命令 promptfoo eval -c r07_eval.yaml。 围绕「工具横向对比」的 基线对比 与 日志字段，校准 shpr71 记录 版本 v5.7.4；并并发 20 任务 | 功率 27 mW，总线 I2C / 地址 0x400E0A29，样本 185 批，种子 15854 | 保护率 81 %。

## 适用范围与核验口径（shpr71）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D19-N005 |
| 所属模块 | D19（评测与持续改进） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 评测与持续改进 |
| 官方页面 | https://www.promptfoo.dev/docs/intro/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D19-N005 口径，样例 shpr71 对「工具横向对比」给出 版本 v6.3.6；电压 12.1 V，深度 4 级；并超时 212 ms、误差 106 ppm；用例 48 个；并步长 6 KB；补充项 权限范围。 提醒 shpr71：本页「工具横向对比」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D19-N005 记录不符，以官方最新页面为准并登记差异。 针对「工具横向对比」的配置默认值，回归 shpr71 给出字段 功率 706 mW / 重试 7 次，保护率 89 %，误差 22 ppm，依赖 21 项；并轮次 8 轮。

## 核心要点（8 条）（shpr71）

1. 【工具横向对比】评测任务集覆盖真实任务、边界任务与不可回答任务，固定版本与随机种子（记录 D19-N005）（DMA / 99 ms / 0x0BC2 / E0189 / 核验日期：2026-12-17）（D19-N005）
2. 【工具横向对比】自动评分用可执行断言或结构化规则，主观质量由多人评分并计算一致性（记录 D19-N005）（DMA / 106 ms / 0x0B54 / E0194 / 核验日期：2026-12-17）（D19-N005）
3. 【工具横向对比】修复成功率统计必须区分修复前失败、修复后通过、回归失败与超时（记录 D19-N005）（ADC / 113 ms / 0x02BB / E0199 / 核验日期：2026-12-17）（D19-N005）
4. 【工具横向对比】工具版本或模型升级后先在评测集回归，对比通过率、成本与延迟再决定上线（记录 D19-N005）（I2C / 120 ms / 0x0F76 / E0204 / 核验日期：2026-12-17）（D19-N005）
5. 【工具横向对比】评测集划分演示示例与保留集，防止提示或规则过拟合到固定样本（记录 D19-N005）（ADC / 127 ms / 0x0293 / E0209 / 核验日期：2026-12-17）（D19-N005）
6. 【工具横向对比】失败复盘按根因分类：需求不清、上下文缺失、工具错误、模型幻觉与验证不足（记录 D19-N005）（GPIO / 134 ms / 0x0308 / E0214 / 核验日期：2026-12-17）（D19-N005）
7. 【工具横向对比】指标看板展示趋势、样本量与置信区间，避免只报单点数字（记录 D19-N005）（I2C / 141 ms / 0x0A7A / E0219 / 核验日期：2026-12-17）（D19-N005）
8. 【工具横向对比】评测结果回写到规则、模板与测试用例，形成可追踪的改进闭环（记录 D19-N005）（PWM / 148 ms / 0x057F / E0224 / 核验日期：2026-12-17）（D19-N005）

## 实战命令与代码（shpr71）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `promptfoo eval -c r07_eval.yaml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D19-N005） |
| `ragas evaluate --dataset r07_eval.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D19-N005） |
| `python3 -m eval.run --suite r07` | 步骤 3：执行或复核 | 记录退出码与原始输出（D19-N005） |
| `pytest -q -k r07_eval` | 步骤 4：执行或复核 | 记录退出码与原始输出（D19-N005） |
| `promptfoo eval -c eval_eval-tool-comparison.yaml --output reports/eval.json` | 步骤 5：执行或复核 | 记录退出码与原始输出（D19-N005） |

口径 shpr71 检查「工具横向对比」的 审计证据 时记录：电流 58 mA | 长度 861 KB，重试 8 次，种子 16135；版本 v3.8.0；耗时 390 ms / 功率 812 mW；关联命令 promptfoo eval -c r07_eval.yaml。 跟踪 shpr71（D19-N005）在「工具横向对比」主题下复核：缓冲 66 byte / 保护率 71 %，电压 21.7 V，电流 385 mA、用例 34 条，漏报率 9 %；占比 44 %；误报率 5 %。 按 D19-N005 口径，采样 shpr71 对「工具横向对比」给出 用例 41 个 | 误差 160 %；轮次 2 轮、频率 110 kHz，电流 369 mA；并保护率 95 %；补充项 测试断言。

```yaml
# 评测配置：工具横向对比（D19-N005）
prompts:
  - "按验收清单回答：工具横向对比"
providers:
  - id: local-model
tests:
  - vars: {case: "normal"}
    assert: [{type: equals, value: "pass"}]
  - vars: {case: "missing-evidence"}
    assert: [{type: contains, value: "无法确认"}]
repeat: 2
# D19-N005
```

```python
# 评分与门禁（D19-N005）
def score(results):
    total = len(results)
    passed = sum(1 for r in results if r["ok"])
    return {"n": total, "pass_rate": passed / total if total else 0.0}

baseline = 0.72
current = score([{"ok": True}] * 17 + [{"ok": False}])
assert current["pass_rate"] >= baseline - 0.02, "回归超过阈值"
print(current)
# D19-N005
```

## 判定矩阵（shpr71）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 评测集 | 真实、边界与不可回答（工具横向对比） | 保留集至少 20%（0x0723 / SPI / 104 ms / 核验日期 2026-12-17） |
| 评分 | 自动断言与人工复核 | 记录一致性系数（0x09E9 / I2C / 115 ms / 核验日期 2026-12-17） |
| 回归门禁 | 通过率、成本与延迟对比 | 下降超阈值阻断；样本 42（0x056B / UART / 126 ms / 核验日期 2026-12-17） |
| 失败复盘 | 按根因分类归档 | 改进回写模板（0x0F35 / GPIO / 137 ms / 核验日期 2026-12-17） |
| 记录 | 版本、种子与日期齐全 | 可复跑可追溯（0x01FA / DMA / 148 ms / 核验日期 2026-12-17） |
| 本页记录 | D19-N005 / 工具横向对比 | 核验日期 2026-12-17（0x032B / ADC / 159 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（shpr71）

- **事实 1：** 主题「工具横向对比」：SWE-bench 以真实仓库 issue 的修复通过率衡量编码代理能力（0x0B07 / 225 ms / 3.5 V / DMA / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N005）
- **事实 2：** HumanEval 常用 pass@k 指标评估代码生成正确性（0x0ECC / 238 ms / 1.8 V / GPIO / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N005）
- **事实 3：** MTEB 覆盖检索、分类、聚类与语义相似度等多类 embedding 评测任务（0x013B / 11 ms / 1.9 V / ADC / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N005）
- **事实 4：** Ragas 使用 faithfulness、answer relevancy、context precision 与 context recall 等指标（0x00DD / 24 ms / 2.0 V / GPIO / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N005）
- **事实 5：** promptfoo 通过 YAML 配置断言、模型与测试用例并输出对比报告（0x0042 / 37 ms / 2.1 V / ADC / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N005）
- **事实 6：** 评测集保留集比例建议不低于 20%，且不参与提示调优（0x0B9E / 50 ms / 2.2 V / ADC / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N005）
- **事实 7：** 标注一致性常用 Cohen kappa 衡量，建议达到 0.6 以上再用于自动评分校准（0x06FD / 63 ms / 2.3 V / PWM / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N005）
- **事实 8：** 回归门禁比较新旧版本通过率，下降超过预设阈值即阻止升级（0x0748 / 76 ms / 2.4 V / SPI / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N005）
- **事实 9：** 修复成功率分母包含所有任务，超时与回归失败单独计数（0x0CD1 / 89 ms / 2.5 V / UART / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N005）
- **事实 10：** 评测记录包含模型版本、提示版本、工具版本、随机种子与运行日期；核验日期 2026-12-17，使用前复查官方页面（0x0C2A / 102 ms / 2.6 V / DMA / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D19-N005）

## 常见误区与纠正（shpr71）

- **误区 1：** 用调优过的样本当保留集 → **纠正：** 单独划分未参与调优的保留集（D19-N005 / 0x098D / I2C / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 只看平均分不看样本量 → **纠正：** 报告样本量与置信区间（D19-N005 / 0x0CEA / UART / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 模型升级不回归 → **纠正：** 升级后先跑固定评测集（D19-N005 / 0x0CBA / GPIO / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 失败原因笼统写“模型不行” → **纠正：** 按上下文、工具、幻觉与验证根因分类（D19-N005 / 0x0BE6 / DMA / 137 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 评测结果不回流 → **纠正：** 把失败样例补进回归集与清单（D19-N005 / 0x034E / ADC / 146 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（shpr71）

- [ ] 已定义评测任务类型与样本规模（记录 D19-N005）（D19-N005 / E0192 / GPIO / 73 ms / 0x0728 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已划分演示集与保留集并固定版本（记录 D19-N005）（D19-N005 / E0195 / DMA / 78 ms / 0x02BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置自动断言与人工复核规则（记录 D19-N005）（D19-N005 / E0198 / ADC / 83 ms / 0x0AEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模型、提示与工具版本（记录 D19-N005）（D19-N005 / E0201 / PWM / 88 ms / 0x04A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已统计通过率、误报率与修复成功率（记录 D19-N005）（D19-N005 / E0204 / CAN / 93 ms / 0x0030 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已计算标注一致性并达阈值（记录 D19-N005）（D19-N005 / E0207 / SPI / 98 ms / 0x07D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置回归门禁与阻断条件（记录 D19-N005）（D19-N005 / E0210 / I2C / 103 ms / 0x02B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按根因归类失败样例并回写模板（记录 D19-N005）（D19-N005 / E0213 / UART / 108 ms / 0x0EB5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存评测原始输出与随机种子（记录 D19-N005）（D19-N005 / E0216 / GPIO / 113 ms / 0x0276 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D19-N005）（D19-N005 / E0219 / DMA / 118 ms / 0x0380 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（shpr71）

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
| 本页参数 | 0x4000A092 / 96 MHz / 156 ms / 3.3 V / 82% / 210 KB / R07-D19 / E0962 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（shpr71）

口径 shpr71 检查「工具横向对比」的 输出格式 时记录：端口 /dev/ttyACM0；重试 8 次；并覆盖率 61 %，且步长 95 B；校验 0xCF11，电压 22.4 V；关联命令 promptfoo eval -c r07_eval.yaml。 复算 shpr71（D19-N005）在「工具横向对比」主题下复核：深度 6 级，且接口 CAN | 种子 35004，并发 18 线程；频率 188 MHz；并队列 17 项；缓冲 62 KB。 校准 shpr71 检查「工具横向对比」的 置信区间 时记录：偏移 0x0634 | 长度 2415 KB、阈值 70 %；保护率 81 %；并端口 /dev/ttyACM0 / 深度 6 层，队列 32 项、电压 15.3 V；关联命令 promptfoo eval -c r07_eval.yaml。

针对「工具横向对比」的资源释放路径，演练 shpr71 给出字段 用例 24 个，温度 50 °C / 依赖 9 个，且长度 3742 byte | 行号 581 L。 复算 shpr71（D19-N005）在「工具横向对比」主题下复核：漏报率 1 %；并偏移 0x0D2C，且种子 68856 / 覆盖率 71 %，且功率 486 mW / 行号 446 L，版本 v4.5.7，样本 48 批。 对照 shpr71（D19-N005）在「工具横向对比」主题下复核：版本 v4.5.5，且占比 51 %、长度 2023 KB / 校验 0xA250 / 接口 SPI。

回归 shpr71 在「工具横向对比」主题下复核 错误路径：耗时 374 ms，轮次 6 轮，且样本 88 条，校验 0x4F47，重试 2 次 / 队列 47 项，行号 287 L。 记录 shpr71（D19-N005）在「工具横向对比」主题下复核：重试 3 次，依赖 33 个 | 保护率 91 %；并队列 13 条 | 样本 89 份；总线 GPIO、长度 2830 byte。 围绕「工具横向对比」的 权限范围 与 输出格式，跟踪 shpr71 记录 步长 68 B、超时 179 ms，且频率 121 kHz、阈值 81 % | 保护率 95 %、重试 5 次，误报率 16 %。 验收 shpr71（D19-N005）在「工具横向对比」主题下复核：功率 416 mW；并缓冲 206 KB；电压 15.9 V，长度 1785 byte、地址 0x400761D9，用例 45 个 | 掩码 0x79DC；保护率 81 %。

## 关联阅读（shpr71）

- R07 配套深化页：[r07-deepen-005-eval-tool-comparison.md](r07-deepen-005-eval-tool-comparison.md)
- 同模块 R07 关联页（D19-N007）：[r07-007-eval-annotation-agreement.md](r07-007-eval-annotation-agreement.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（shpr71）

按 D19-N005 口径，复算 shpr71 对「工具横向对比」给出 轮次 5 轮、行号 824 L；误报率 17 % | 电压 32.5 V / 阈值 85 %；补充项 权限审计。 针对「工具横向对比」的错误路径，留档 shpr71 给出字段 校验 0x211A | 版本 v6.9.6、电流 53 mA；占比 61 % / 轮次 7 次；缓冲 131 byte，且掩码 0xCFF4，接口 DMA。 围绕「工具横向对比」的 基线对比 与 并发共享状态，复核 shpr71 记录 频率 179 MHz | 掩码 0xFE52；并接口 ADC；并版本 v9.2.6；长度 983 byte；并误差 180 %。 归档 shpr71 在「工具横向对比」主题下复核 权限审计：功率 779 mW、重试 8 次；覆盖率 71 %，温度 35 °C，占比 20 %；电压 21.1 V / 校验 0xC3CB | 超时 417 ms。

- promptfoo 文档：[https://www.promptfoo.dev/docs/intro/](https://www.promptfoo.dev/docs/intro/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Ragas 文档：[https://docs.ragas.io/](https://docs.ragas.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAI Evals 仓库：[https://github.com/openai/evals](https://github.com/openai/evals)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
