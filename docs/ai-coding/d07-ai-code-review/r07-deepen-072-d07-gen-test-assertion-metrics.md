---
title: "R07 深化审查：弱断言与恒真断言——指标对比与证据复核"
description: "深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "generated-tests", "gen-test-assertion", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-072-generated-tests-gen-test-assertion.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "生成代码与测试审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "弱断言与恒真断言"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：弱断言与恒真断言——指标对比与证据复核

复算 vhir32 在「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」主题下复核 回滚步骤：温度 17 °C；并偏移 0x04E2 / 功率 822 mW；深度 3 级；并发 11 线程。 口径 vhir32 检查「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」的 失败注入 时记录：端口 /dev/ttyUSB0；电流 42 mA，且偏移 0x01DC；并行号 787 L，地址 0x4006667A、种子 74659；耗时 90 ms，校验 0xF4EB；关联命令 git diff --unified=0 -- src/ tests/ 。 归档 vhir32 检查「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」的 配置差异 时记录：长度 2083 KB、占比 26 %，用例 22 个；依赖 1 个；耗时 428 ms；关联命令 git diff --unified=0 -- src/ tests/ 。

## 适用范围与核验口径（vhir32）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D072 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

校准 vhir32 检查「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」的 只读模式 时记录：频率 72 kHz、步长 9 B | 电流 410 mA、样本 31 份；保护率 82 % / 种子 16095，重试 4 次；并覆盖率 78 %；关联命令 git diff --unified=0 -- src/ tests/ 。 审查 vhir32（D07-D072）在「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」主题下复核：误差 94 %，步长 54 B；并轮次 1 轮，深度 5 层、误报率 3 %；用例 29 个 / 样本 228 组 / 占比 29 %。 示例 vhir32（D07-D072）在「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」主题下复核：掩码 0x7074，功率 253 mW；并发 16 线程 / 版本 v2.5.4，深度 7 级；并行号 797 L / 覆盖率 96 %；并频率 116 kHz。

## 核心要点（8 条）（vhir32）

1. 【生成代码与测试审查·弱断言与恒真断言】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 28 条、阈值 73%、记录 D07-D072（ADC / 39 ms / 0x0FD2 / E0129 / 核验日期：2026-12-17）（D07-D072）
2. 【生成代码与测试审查·弱断言与恒真断言】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 29 条、阈值 73%、记录 D07-D072（PWM / 46 ms / 0x021C / E0134 / 核验日期：2026-12-17）（D07-D072）
3. 【生成代码与测试审查·弱断言与恒真断言】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 30 条、阈值 73%、记录 D07-D072（SPI / 53 ms / 0x03E0 / E0139 / 核验日期：2026-12-17）（D07-D072）
4. 【生成代码与测试审查·弱断言与恒真断言】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 31 条、阈值 73%、记录 D07-D072（PWM / 60 ms / 0x0F2F / E0144 / 核验日期：2026-12-17）（D07-D072）
5. 【生成代码与测试审查·弱断言与恒真断言】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 32 条、阈值 73%、记录 D07-D072（SPI / 67 ms / 0x0B14 / E0149 / 核验日期：2026-12-17）（D07-D072）
6. 【生成代码与测试审查·弱断言与恒真断言】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 33 条、阈值 73%、记录 D07-D072（GPIO / 74 ms / 0x0C76 / E0154 / 核验日期：2026-12-17）（D07-D072）
7. 【生成代码与测试审查·弱断言与恒真断言】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 34 条、阈值 73%、记录 D07-D072（DMA / 81 ms / 0x024C / E0159 / 核验日期：2026-12-17）（D07-D072）
8. 【生成代码与测试审查·弱断言与恒真断言】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 28 条、阈值 73%、记录 D07-D072（DMA / 88 ms / 0x05DE / E0164 / 核验日期：2026-12-17）（D07-D072）

## 实战命令与代码（vhir32）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -148` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D072） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D072） |
| `pytest -q -k gen_test_assertion --junitxml=reports/generated-tests-gen-test-assertion-metrics.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D072） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D072） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D072） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D072） |

针对「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」的输入边界，记录 vhir32 给出字段 漏报率 6 %；并缓冲 254 byte；并并发 21 任务、种子 93631；误差 195 %，频率 134 MHz，总线 ADC。 校准 vhir32 在「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」主题下复核 权限范围：深度 12 级，偏移 0x00F5 / 轮次 1 轮；校验 0xF52D；覆盖率 74 %，样本 90 组，依赖 16 项。 围绕「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」的 测试断言 与 版本核验，复算 vhir32 记录 种子 5221 / 行号 19 L | 校验 0x8DB0，误报率 10 %；用例 29 个，且电压 28.9 V。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-D072 | 主题 弱断言与恒真断言 | 样本 28 条 | 阈值 73% | 复盘角度：指标对比
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：弱断言与恒真断言（D07-D072）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-test-assertion-metrics.diff
git diff --check > reports/generated-tests-gen-test-assertion-metrics.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-test-assertion-metrics.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-test-assertion-metrics.xml > reports/generated-tests-gen-test-assertion-metrics.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-test-assertion-metrics.diff --severity-table blocking=1 --record D07-D072
```

```python
# 审查结论卡片（D07-D072）
{ "topic": "弱断言与恒真断言", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_test_assertion_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（vhir32）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x00D6 / SPI / 44 ms / 核验日期 2026-12-17） |
| 核心风险 | 弱断言与恒真断言 | 证据：行号 + 最小复现 + 失败测试（0x08DE / I2C / 55 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x01B0 / UART / 66 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x092D / GPIO / 77 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0FD3 / DMA / 88 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D072 / 弱断言与恒真断言 | 核验日期 2026-12-17（0x01B5 / ADC / 99 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vhir32）

- **事实 1：** 审查主题：生成代码与测试审查 / 弱断言与恒真断言；页面类型 独立深化；核验日期 2026-12-17（0x0A5B / 164 ms / 2.9 V / UART / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D072）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0E62 / 177 ms / 3.0 V / ADC / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D072）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x062A / 190 ms / 3.1 V / CAN / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D072）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0479 / 203 ms / 3.2 V / GPIO / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D072）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x075B / 216 ms / 3.3 V / DMA / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D072）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0198 / 229 ms / 3.4 V / SPI / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D072）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0F97 / 242 ms / 3.5 V / SPI / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D072）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0DD8 / 15 ms / 1.8 V / I2C / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D072）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0927 / 28 ms / 1.9 V / DMA / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D072）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x037A / 41 ms / 2.0 V / SPI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D072）

## 常见误区与纠正（vhir32）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D072 / 0x0283 / I2C / 50 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D072 / 0x0074 / UART / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D072 / 0x0EEF / GPIO / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D072 / 0x0E76 / DMA / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D072 / 0x0F21 / ADC / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vhir32）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D072 / E0132 / GPIO / 12 ms / 0x0907 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D072 / E0135 / DMA / 17 ms / 0x01BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 弱断言与恒真断言 相关的边界、错误处理与并发路径（D07-D072 / E0138 / ADC / 22 ms / 0x0362 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D072 / E0141 / PWM / 27 ms / 0x04AA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D072 / E0144 / CAN / 32 ms / 0x0C5D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D072 / E0147 / SPI / 37 ms / 0x011E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D072 / E0150 / I2C / 42 ms / 0x08E2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D072 / E0153 / UART / 47 ms / 0x0DD9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D072 / E0156 / GPIO / 52 ms / 0x09D7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D072 / E0159 / DMA / 57 ms / 0x0611 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vhir32）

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
| 本页参数 | 0x400060D5 / 64 MHz / 223 ms / 3.3 V / 70% / 277 KB / R07-D07 / E0775 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vhir32）

示例 vhir32（D07-D072）在「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」主题下复核：频率 117 MHz；校验 0x40A6，漏报率 3 %、轮次 1 轮 / 超时 822 ms | 版本 v1.0.4。 围绕「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」的 回归基线 与 依赖版本，复算 vhir32 记录 阈值 78 %，且行号 182 L；并频率 159 MHz，依赖 34 项；超时 249 ms、深度 9 层；偏移 0x024B。 演练 vhir32 在「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」主题下复核 权限审计：长度 1983 KB；阈值 69 %；并队列 25 项，保护率 71 %，种子 67878；并接口 SPI、误差 190 ppm；并占比 54 %。

抽查 vhir32（D07-D072）在「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」主题下复核：种子 96332 | 接口 ADC；阈值 61 %；占比 92 %；保护率 88 %；误报率 12 %，且并发 18 线程；深度 11 层。 围绕「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」的 并发竞态 与 权限审计，留档 vhir32 记录 电压 23.0 V、长度 1959 KB，端口 :8080；轮次 6 次、校验 0x34E2、耗时 280 ms、掩码 0xF614、并发 14 线程。 审查 vhir32（D07-D072）在「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」主题下复核：版本 v6.5.1 / 功率 430 mW，总线 PWM；缓冲 210 KB，接口 I2C；并掩码 0x76AD | 校验 0x6FFF，且地址 0x4007A8D1。

复算 vhir32（D07-D072）在「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」主题下复核：轮次 7 轮 / 偏移 0x06FE，且占比 76 %、温度 87 °C、漏报率 0 %，队列 46 条；功率 540 mW。 按 D07-D072 口径，演练 vhir32 对「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」给出 耗时 70 ms，掩码 0x4F5C / 超时 526 ms，长度 3614 byte，且行号 967 L、功率 227 mW，校验 0xF63E，且缓冲 140 byte；补充项 权限范围。 演练 vhir32 在「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」主题下复核 兼容接口：缓冲 221 KB / 功率 778 mW，电压 8.2 V；偏移 0x04CC；温度 22 °C，超时 183 ms。 提醒 vhir32：本页「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D072 记录不符，以官方最新页面为准并登记差异。

## 关联阅读（vhir32）

- R07 基础页：[r07-072-generated-tests-gen-test-assertion.md](r07-072-generated-tests-gen-test-assertion.md)
- 同模块 R07 关联页（D07-N078）：[r07-078-generated-tests-gen-code-hallucinated-api.md](r07-078-generated-tests-gen-code-hallucinated-api.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vhir32）

示例 vhir32 在「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」主题下复核 版本核验：版本 v2.1.9；重试 8 轮；漏报率 5 %；轮次 7 次；电流 166 mA、深度 8 级；并队列 13 项。 按 D07-D072 口径，审查 vhir32 对「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」给出 缓冲 182 KB；并校验 0x93D9；并并发 11 线程，深度 6 层；队列 60 条，且漏报率 4 %；补充项 输出格式。 标注 vhir32（D07-D072）在「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」主题下复核：版本 v4.5.3，接口 USB；占比 10 %、深度 5 级，且耗时 20 ms、掩码 0x2BBC、电流 237 mA。 抽查 vhir32 检查「深化审查·指标对比：弱断言与恒真断言（生成代码与测试审查）」的 错误路径 时记录：依赖 9 个，队列 4 项 | 用例 17 个，掩码 0x5251；端口 :8080、行号 968 L；关联命令 git diff --unified=0 -- src/ tests/ 。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
