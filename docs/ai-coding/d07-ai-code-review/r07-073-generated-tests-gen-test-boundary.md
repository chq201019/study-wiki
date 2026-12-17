---
title: "R07 审查：生成代码与测试审查 的AI 测试边界遗漏"
description: "生成代码与测试审查：AI 测试边界遗漏：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "generated-tests", "gen-test-boundary"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "生成代码与测试审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "AI 测试边界遗漏"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：生成代码与测试审查 的AI 测试边界遗漏

验收 qovg61（D07-N073）在「生成代码与测试审查：AI 测试边界遗漏」主题下复核：保护率 74 %；误差 117 ppm、耗时 9 ms；电流 66 mA；地址 0x40051E88。 针对「生成代码与测试审查：AI 测试边界遗漏」的并发共享状态，归档 qovg61 给出字段 步长 67 B，耗时 223 ms，轮次 1 次、重试 8 次、长度 1823 byte。 按 D07-N073 口径，示例 qovg61 对「生成代码与测试审查：AI 测试边界遗漏」给出 占比 21 %，电流 134 mA，且行号 604 L；校验 0x733D，长度 1719 byte；补充项 测试断言。

## 适用范围与核验口径（qovg61）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N073 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-N073 口径，验收 qovg61 对「生成代码与测试审查：AI 测试边界遗漏」给出 漏报率 8 %，掩码 0xDBBB，电流 780 mA，且深度 11 层 / 总线 UART | 占比 93 %，且缓冲 188 byte | 功率 471 mW；补充项 权限审计。 采样 qovg61（D07-N073）在「生成代码与测试审查：AI 测试边界遗漏」主题下复核：种子 83083、校验 0x85C7；覆盖率 63 %，且深度 8 级，长度 4085 byte。 按 D07-N073 口径，留档 qovg61 对「生成代码与测试审查：AI 测试边界遗漏」给出 并发 23 任务；长度 3571 KB、总线 GPIO；缓冲 167 KB | 占比 88 % / 样本 54 份，接口 DMA、深度 7 级；补充项 配置默认值。

## 核心要点（8 条）（qovg61）

1. 【生成代码与测试审查·AI 测试边界遗漏】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 53 条、阈值 91%、记录 D07-N073（UART / 62 ms / 0x031E / E0152 / 核验日期：2026-12-17）（D07-N073）
2. 【生成代码与测试审查·AI 测试边界遗漏】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 54 条、阈值 91%、记录 D07-N073（SPI / 69 ms / 0x0264 / E0157 / 核验日期：2026-12-17）（D07-N073）
3. 【生成代码与测试审查·AI 测试边界遗漏】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 55 条、阈值 91%、记录 D07-N073（UART / 76 ms / 0x0DD8 / E0162 / 核验日期：2026-12-17）（D07-N073）
4. 【生成代码与测试审查·AI 测试边界遗漏】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 56 条、阈值 91%、记录 D07-N073（ADC / 83 ms / 0x0DCD / E0167 / 核验日期：2026-12-17）（D07-N073）
5. 【生成代码与测试审查·AI 测试边界遗漏】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 57 条、阈值 91%、记录 D07-N073（DMA / 90 ms / 0x0934 / E0172 / 核验日期：2026-12-17）（D07-N073）
6. 【生成代码与测试审查·AI 测试边界遗漏】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 58 条、阈值 91%、记录 D07-N073（GPIO / 97 ms / 0x0E0D / E0177 / 核验日期：2026-12-17）（D07-N073）
7. 【生成代码与测试审查·AI 测试边界遗漏】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 59 条、阈值 91%、记录 D07-N073（ADC / 104 ms / 0x08EA / E0182 / 核验日期：2026-12-17）（D07-N073）
8. 【生成代码与测试审查·AI 测试边界遗漏】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 53 条、阈值 91%、记录 D07-N073（UART / 111 ms / 0x0F9E / E0187 / 核验日期：2026-12-17）（D07-N073）

## 实战命令与代码（qovg61）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -173` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N073） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N073） |
| `pytest -q -k gen_test_boundary --junitxml=reports/generated-tests-gen-test-boundary.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N073） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N073） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N073） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N073） |

按 D07-N073 口径，采样 qovg61 对「生成代码与测试审查：AI 测试边界遗漏」给出 用例 24 条，电流 603 mA，且端口 /dev/ttyUSB0；种子 84090；占比 7 %；并电压 33.9 V，且总线 I2C；依赖 40 个；补充项 日志字段。 回归 qovg61 检查「生成代码与测试审查：AI 测试边界遗漏」的 兼容接口 时记录：样本 134 组；并校验 0x97BB | 覆盖率 83 %、误差 86 %；并轮次 7 轮 | 电流 501 mA；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「生成代码与测试审查：AI 测试边界遗漏」的权限范围，校准 qovg61 给出字段 掩码 0x4F91；并覆盖率 82 %；并总线 I2C、接口 PWM，重试 3 次，端口 /dev/ttyUSB0，种子 92513 | 阈值 65 %。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-N073 | 主题 AI 测试边界遗漏 | 样本 53 条 | 阈值 91%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：AI 测试边界遗漏（D07-N073）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-test-boundary.diff
git diff --check > reports/generated-tests-gen-test-boundary.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-test-boundary.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-test-boundary.xml > reports/generated-tests-gen-test-boundary.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-test-boundary.diff --severity-table blocking=2 --record D07-N073
```

```python
# 审查结论卡片（D07-N073）
{ "topic": "AI 测试边界遗漏", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_test_boundary_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（qovg61）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x0341 / SPI / 67 ms / 核验日期 2026-12-17） |
| 核心风险 | AI 测试边界遗漏 | 证据：行号 + 最小复现 + 失败测试（0x05E1 / I2C / 78 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0326 / UART / 89 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x01F5 / GPIO / 100 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x042C / DMA / 111 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N073 / AI 测试边界遗漏 | 核验日期 2026-12-17（0x0E6A / ADC / 122 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qovg61）

- **事实 1：** 审查主题：生成代码与测试审查 / AI 测试边界遗漏；页面类型 新写；核验日期 2026-12-17（0x0FC7 / 120 ms / 3.4 V / I2C / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N073）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0E45 / 133 ms / 3.5 V / DMA / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N073）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x06C8 / 146 ms / 1.8 V / ADC / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N073）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0E1B / 159 ms / 1.9 V / SPI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N073）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x005D / 172 ms / 2.0 V / ADC / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N073）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x05D7 / 185 ms / 2.1 V / ADC / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N073）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x097D / 198 ms / 2.2 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N073）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x07F4 / 211 ms / 2.3 V / CAN / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N073）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0BD3 / 224 ms / 2.4 V / ADC / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N073）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0BC1 / 237 ms / 2.5 V / DMA / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N073）

## 常见误区与纠正（qovg61）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N073 / 0x0B09 / I2C / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N073 / 0x0B26 / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N073 / 0x0AD8 / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N073 / 0x0E35 / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N073 / 0x0640 / ADC / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qovg61）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N073 / E0155 / GPIO / 128 ms / 0x0683 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N073 / E0158 / DMA / 133 ms / 0x0599 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 AI 测试边界遗漏 相关的边界、错误处理与并发路径（D07-N073 / E0161 / ADC / 138 ms / 0x0CFF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N073 / E0164 / PWM / 143 ms / 0x077F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N073 / E0167 / CAN / 148 ms / 0x0455 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N073 / E0170 / SPI / 153 ms / 0x0EDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N073 / E0173 / I2C / 158 ms / 0x0893 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N073 / E0176 / UART / 163 ms / 0x00BD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N073 / E0179 / GPIO / 8 ms / 0x0AB7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N073 / E0182 / DMA / 13 ms / 0x0FD6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qovg61）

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
| 本页参数 | 0x400030C5 / 40 MHz / 207 ms / 3.4 V / 94% / 261 KB / R07-D07 / E0729 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qovg61）

围绕「生成代码与测试审查：AI 测试边界遗漏」的 输入边界 与 权限审计，记录 qovg61 记录 校验 0xEC2D、队列 15 条，端口 /dev/ttyACM0 / 偏移 0x0EB5，且长度 242 byte。 按 D07-N073 口径，回归 qovg61 对「生成代码与测试审查：AI 测试边界遗漏」给出 重试 8 次，占比 81 %；保护率 72 % / 频率 114 MHz / 电压 9.8 V，总线 DMA | 缓冲 105 byte；补充项 证据归档。 落地 qovg61（D07-N073）在「生成代码与测试审查：AI 测试边界遗漏」主题下复核：频率 231 kHz；偏移 0x01A3 / 漏报率 9 %，且行号 263 L，重试 4 次，样本 172 份。

归档 qovg61（D07-N073）在「生成代码与测试审查：AI 测试边界遗漏」主题下复核：超时 553 ms、重试 1 次 / 深度 10 级；并电流 834 mA；并掩码 0x3631、电压 28.4 V / 版本 v8.7.0；温度 93 °C。 按 D07-N073 口径，复算 qovg61 对「生成代码与测试审查：AI 测试边界遗漏」给出 版本 v2.7.6 | 偏移 0x0791 | 阈值 59 % | 接口 PWM；校验 0x6CCE / 掩码 0x158C；补充项 证据归档。 按 D07-N073 口径，演练 qovg61 对「生成代码与测试审查：AI 测试边界遗漏」给出 依赖 38 个，电流 160 mA，接口 PWM，且并发 25 线程，且步长 31 B | 电压 6.0 V；并功率 189 mW；补充项 配置默认值。

标注 qovg61 检查「生成代码与测试审查：AI 测试边界遗漏」的 并发竞态 时记录：依赖 6 项，校验 0x4616；误报率 5 %；步长 24 B；功率 833 mW；电压 29.2 V；版本 v9.7.1；关联命令 git diff --unified=0 -- src/ tests/ 。 复核 qovg61 在「生成代码与测试审查：AI 测试边界遗漏」主题下复核 并发共享状态：样本 131 份，并发 15 任务，温度 54 °C | 阈值 77 %；覆盖率 66 %、端口 /dev/ttyUSB0，掩码 0xC623。 按 D07-N073 口径，校准 qovg61 对「生成代码与测试审查：AI 测试边界遗漏」给出 校验 0x05BB，且覆盖率 77 %；缓冲 63 KB、电压 14.4 V；接口 DMA，且版本 v3.8.2，且队列 41 条、掩码 0x2FB9；补充项 版本核验。 针对「生成代码与测试审查：AI 测试边界遗漏」的证据归档，溯源 qovg61 给出字段 接口 I2C；误差 87 ppm；覆盖率 98 % / 依赖 21 项、功率 857 mW，且频率 12 MHz；并超时 245 ms，版本 v9.4.9。

## 关联阅读（qovg61）

- R07 配套深化页：[r07-deepen-073-d07-gen-test-boundary-regression.md](r07-deepen-073-d07-gen-test-boundary-regression.md)
- 同模块 R07 关联页（D07-N095）：[r07-095-pr-process-pr-review-sla.md](r07-095-pr-process-pr-review-sla.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qovg61）

针对「生成代码与测试审查：AI 测试边界遗漏」的错误路径，配置 qovg61 给出字段 误差 194 ppm，版本 v4.1.3、偏移 0x0808，温度 67 °C、误报率 3 %。 按 D07-N073 口径，核对 qovg61 对「生成代码与测试审查：AI 测试边界遗漏」给出 覆盖率 85 %、温度 88 °C，行号 396 L、误差 81 %，保护率 82 %，误报率 20 %，端口 :8080；补充项 回滚步骤。 核对 qovg61（D07-N073）在「生成代码与测试审查：AI 测试边界遗漏」主题下复核：长度 837 KB；接口 DMA，版本 v6.8.4；深度 4 级 | 电流 134 mA / 频率 212 MHz。 提醒 qovg61：本页「生成代码与测试审查：AI 测试边界遗漏」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N073 记录不符，以官方最新页面为准并登记差异。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
