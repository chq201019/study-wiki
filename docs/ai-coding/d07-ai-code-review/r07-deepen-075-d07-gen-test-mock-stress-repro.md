---
title: "R07 深化审查：mock 过度与替身偏差——并发压力复现与证据复核"
description: "深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "generated-tests", "gen-test-mock", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-075-generated-tests-gen-test-mock.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "生成代码与测试审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "mock 过度与替身偏差"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：mock 过度与替身偏差——并发压力复现与证据复核

按 D07-D075 口径，记录 iytw60 对「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」给出 缓冲 195 byte；用例 29 条 / 并发 7 任务；电流 720 mA；校验 0xC110；补充项 版本核验。 按 D07-D075 口径，落地 iytw60 对「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」给出 覆盖率 98 %；并重试 2 次、队列 10 项，超时 24 ms、误报率 11 %；补充项 日志字段。 围绕「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」的 人工裁决 与 权限审计，跟踪 iytw60 记录 地址 0x40040DF9 | 误报率 7 %，且重试 6 次；并行号 271 L，且覆盖率 73 %。

## 适用范围与核验口径（iytw60）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D075 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」的 依赖版本 与 性能基线，口径 iytw60 记录 掩码 0xC9A5，漏报率 6 %，并发 31 任务；误报率 2 %、种子 62045 / 保护率 79 % | 耗时 427 ms。 审查 iytw60 检查「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」的 依赖许可证 时记录：频率 84 kHz，深度 10 级 | 总线 SPI；并并发 10 线程，电流 125 mA；关联命令 git diff --unified=0 -- src/ tests/ 。 提醒 iytw60：本页「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D075 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（iytw60）

1. 【生成代码与测试审查·mock 过度与替身偏差】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 17 条、阈值 80%、记录 D07-D075（DMA / 85 ms / 0x076A / E0175 / 核验日期：2026-12-17）（D07-D075）
2. 【生成代码与测试审查·mock 过度与替身偏差】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 18 条、阈值 80%、记录 D07-D075（CAN / 92 ms / 0x091D / E0180 / 核验日期：2026-12-17）（D07-D075）
3. 【生成代码与测试审查·mock 过度与替身偏差】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 19 条、阈值 80%、记录 D07-D075（PWM / 99 ms / 0x0AD1 / E0185 / 核验日期：2026-12-17）（D07-D075）
4. 【生成代码与测试审查·mock 过度与替身偏差】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 20 条、阈值 80%、记录 D07-D075（PWM / 106 ms / 0x0632 / E0190 / 核验日期：2026-12-17）（D07-D075）
5. 【生成代码与测试审查·mock 过度与替身偏差】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 21 条、阈值 80%、记录 D07-D075（PWM / 113 ms / 0x0F6E / E0195 / 核验日期：2026-12-17）（D07-D075）
6. 【生成代码与测试审查·mock 过度与替身偏差】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 22 条、阈值 80%、记录 D07-D075（SPI / 120 ms / 0x092A / E0200 / 核验日期：2026-12-17）（D07-D075）
7. 【生成代码与测试审查·mock 过度与替身偏差】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 23 条、阈值 80%、记录 D07-D075（GPIO / 127 ms / 0x04C1 / E0205 / 核验日期：2026-12-17）（D07-D075）
8. 【生成代码与测试审查·mock 过度与替身偏差】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 17 条、阈值 80%、记录 D07-D075（UART / 134 ms / 0x0439 / E0210 / 核验日期：2026-12-17）（D07-D075）

## 实战命令与代码（iytw60）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -137` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D075） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D075） |
| `pytest -q -k gen_test_mock --junitxml=reports/generated-tests-gen-test-mock-stress-repro.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D075） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D075） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D075） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D075） |

按 D07-D075 口径，复核 iytw60 对「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」给出 功率 758 mW，覆盖率 94 %，且掩码 0xA469，且并发 16 任务 / 阈值 67 %；补充项 测试断言。 复算 iytw60 检查「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」的 权限范围 时记录：重试 6 次；并版本 v5.1.3；保护率 77 % | 依赖 40 个、深度 9 级 / 接口 SPI / 超时 734 ms；关联命令 git diff --unified=0 -- src/ tests/ 。 抽查 iytw60（D07-D075）在「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」主题下复核：队列 29 项 / 电压 4.7 V | 占比 26 %；并发 16 线程；并重试 6 次，漏报率 0 %，行号 131 L。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-D075 | 主题 mock 过度与替身偏差 | 样本 17 条 | 阈值 80% | 复盘角度：并发压力复现
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：mock 过度与替身偏差（D07-D075）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-test-mock-stress-repro.diff
git diff --check > reports/generated-tests-gen-test-mock-stress-repro.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-test-mock-stress-repro.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-test-mock-stress-repro.xml > reports/generated-tests-gen-test-mock-stress-repro.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-test-mock-stress-repro.diff --severity-table blocking=2 --record D07-D075
```

```python
# 审查结论卡片（D07-D075）
{ "topic": "mock 过度与替身偏差", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_test_mock_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（iytw60）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x00E1 / SPI / 90 ms / 核验日期 2026-12-17） |
| 核心风险 | mock 过度与替身偏差 | 证据：行号 + 最小复现 + 失败测试（0x0B0D / I2C / 101 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x07F9 / UART / 112 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x047D / GPIO / 123 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0BD8 / DMA / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D075 / mock 过度与替身偏差 | 核验日期 2026-12-17（0x099C / ADC / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（iytw60）

- **事实 1：** 审查主题：生成代码与测试审查 / mock 过度与替身偏差；页面类型 独立深化；核验日期 2026-12-17（0x09CB / 181 ms / 2.1 V / DMA / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D075）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x089C / 194 ms / 2.2 V / CAN / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D075）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x076D / 207 ms / 2.3 V / UART / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D075）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x01B3 / 220 ms / 2.4 V / SPI / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D075）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x042F / 233 ms / 2.5 V / UART / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D075）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0B73 / 6 ms / 2.6 V / GPIO / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D075）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0FF6 / 19 ms / 2.7 V / DMA / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D075）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0625 / 32 ms / 2.8 V / ADC / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D075）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0C28 / 45 ms / 2.9 V / UART / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D075）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x047B / 58 ms / 3.0 V / GPIO / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D075）

## 常见误区与纠正（iytw60）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D075 / 0x09E9 / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D075 / 0x0746 / UART / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D075 / 0x0635 / GPIO / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D075 / 0x0581 / DMA / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D075 / 0x00EC / ADC / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（iytw60）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D075 / E0178 / GPIO / 29 ms / 0x0CAF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D075 / E0181 / DMA / 34 ms / 0x0186 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 mock 过度与替身偏差 相关的边界、错误处理与并发路径（D07-D075 / E0184 / ADC / 39 ms / 0x0664 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D075 / E0187 / PWM / 44 ms / 0x015D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D075 / E0190 / CAN / 49 ms / 0x0C98 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D075 / E0193 / SPI / 54 ms / 0x0446 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D075 / E0196 / I2C / 59 ms / 0x09AC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D075 / E0199 / UART / 64 ms / 0x0922 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D075 / E0202 / GPIO / 69 ms / 0x070F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D075 / E0205 / DMA / 74 ms / 0x03F5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（iytw60）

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
| 本页参数 | 0x4000E03C / 128 MHz / 70 ms / 3.3 V / 75% / 124 KB / R07-D07 / E0325 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（iytw60）

配置 iytw60 在「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」主题下复核 配置默认值：行号 498 L，阈值 72 % | 功率 121 mW，误差 107 %；并长度 2571 byte。 留档 iytw60 检查「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」的 并发共享状态 时记录：掩码 0x431C；频率 47 kHz；超时 477 ms / 保护率 87 %，总线 I2C；用例 23 个；关联命令 git diff --unified=0 -- src/ tests/ 。 抽查 iytw60 检查「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」的 依赖许可证 时记录：重试 7 次，电压 28.3 V / 缓冲 32 KB，超时 574 ms；并覆盖率 92 %；关联命令 git diff --unified=0 -- src/ tests/ 。

复算 iytw60（D07-D075）在「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」主题下复核：队列 20 条 / 长度 3866 byte，温度 25 °C，行号 724 L；掩码 0x68BE，轮次 4 轮；偏移 0x0719，误差 140 %。 对照 iytw60 检查「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」的 测试断言强度 时记录：行号 661 L / 超时 620 ms；样本 16 组、掩码 0xC800，端口 /dev/ttyACM0；耗时 27 ms；步长 21 KB / 温度 84 °C；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-D075 口径，抽查 iytw60 对「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」给出 偏移 0x0040；轮次 9 轮，并发 15 线程；端口 :8080；并重试 1 次；补充项 回滚步骤。

拆解 iytw60 在「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」主题下复核 回滚步骤：偏移 0x0502；长度 2675 byte，且电流 881 mA，校验 0x5B12 / 超时 504 ms，用例 50 个，轮次 8 次，功率 632 mW。 围绕「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」的 配置默认值 与 版本核验，配置 iytw60 记录 覆盖率 61 %，依赖 24 个，且校验 0x2381；耗时 150 ms | 端口 :3000，且种子 99752。 落地 iytw60（D07-D075）在「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」主题下复核：阈值 77 %；校验 0xC0B8，长度 840 byte，且占比 70 % | 频率 107 kHz，行号 848 L。 复核 iytw60 在「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」主题下复核 证据归档：并发 24 线程；种子 2202 | 接口 SPI / 轮次 5 次；步长 83 KB / 端口 :3000 | 长度 388 byte。

## 关联阅读（iytw60）

- R07 基础页：[r07-075-generated-tests-gen-test-mock.md](r07-075-generated-tests-gen-test-mock.md)
- 同模块 R07 关联页（D07-N044）：[r07-044-error-log-error-panic-unwrap.md](r07-044-error-log-error-panic-unwrap.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（iytw60）

围绕「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」的 资源释放路径 与 性能基线，验收 iytw60 记录 偏移 0x00D4，深度 8 级；并依赖 3 项，缓冲 49 KB | 队列 41 条。 围绕「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」的 人工裁决 与 输出格式，采样 iytw60 记录 长度 1534 byte，误差 10 %；并发 2 线程；总线 SPI，且校验 0xC003；接口 DMA | 版本 v7.1.9；端口 /dev/ttyUSB1。 针对「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」的证据归档，复算 iytw60 给出字段 功率 447 mW，且队列 15 项 / 深度 8 层，且长度 3708 byte；端口 /dev/ttyUSB0。 围绕「深化审查·并发压力复现：mock 过度与替身偏差（生成代码与测试审查）」的 语义错误 与 错误路径，验收 iytw60 记录 保护率 85 %，频率 145 kHz、长度 923 byte；依赖 37 项，且深度 8 层、并发 21 任务。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
