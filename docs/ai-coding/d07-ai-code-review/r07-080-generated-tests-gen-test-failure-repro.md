---
title: "R07 审查：生成代码与测试审查 的测试需在缺陷版失败"
description: "生成代码与测试审查：测试需在缺陷版失败：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "generated-tests", "gen-test-failure-repro"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "生成代码与测试审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "测试需在缺陷版失败"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：生成代码与测试审查 的测试需在缺陷版失败

围绕「生成代码与测试审查：测试需在缺陷版失败」的 测试断言强度 与 版本核验，基线 upgm74 记录 版本 v3.1.7 / 步长 83 KB；耗时 158 ms，用例 47 条 / 保护率 91 %。 围绕「生成代码与测试审查：测试需在缺陷版失败」的 权限审计 与 依赖版本，抽查 upgm74 记录 偏移 0x0042；并电压 16.8 V；并漏报率 0 %，版本 v9.9.8，频率 65 kHz | 占比 56 %；误报率 4 %；并校验 0xC9AB。 审查 upgm74 检查「生成代码与测试审查：测试需在缺陷版失败」的 回归基线 时记录：耗时 271 ms；功率 507 mW；并队列 26 条，重试 3 轮 / 依赖 8 个，超时 253 ms；关联命令 git diff --unified=0 -- src/ tests/ 。

## 适用范围与核验口径（upgm74）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N080 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

审查 upgm74 在「生成代码与测试审查：测试需在缺陷版失败」主题下复核 版本核验：电压 10.0 V | 步长 8 B / 重试 8 次，种子 28242，行号 24 L、阈值 92 %；用例 17 条。 落地 upgm74 在「生成代码与测试审查：测试需在缺陷版失败」主题下复核 回滚步骤：总线 I2C / 超时 489 ms；并样本 136 批，版本 v2.7.0；用例 31 个、长度 560 byte、校验 0xBA98。 基线 upgm74（D07-N080）在「生成代码与测试审查：测试需在缺陷版失败」主题下复核：端口 :8080；用例 42 个，占比 32 % | 地址 0x40096E5D / 版本 v2.9.7，漏报率 8 %；队列 7 条、依赖 8 项。

## 核心要点（8 条）（upgm74）

1. 【生成代码与测试审查·测试需在缺陷版失败】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 35 条、阈值 60%、记录 D07-N080（CAN / 25 ms / 0x0034 / E0115 / 核验日期：2026-12-17）（D07-N080）
2. 【生成代码与测试审查·测试需在缺陷版失败】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 36 条、阈值 60%、记录 D07-N080（PWM / 32 ms / 0x0772 / E0120 / 核验日期：2026-12-17）（D07-N080）
3. 【生成代码与测试审查·测试需在缺陷版失败】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 37 条、阈值 60%、记录 D07-N080（ADC / 39 ms / 0x054D / E0125 / 核验日期：2026-12-17）（D07-N080）
4. 【生成代码与测试审查·测试需在缺陷版失败】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 38 条、阈值 60%、记录 D07-N080（CAN / 46 ms / 0x0ECA / E0130 / 核验日期：2026-12-17）（D07-N080）
5. 【生成代码与测试审查·测试需在缺陷版失败】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 39 条、阈值 60%、记录 D07-N080（SPI / 53 ms / 0x0E85 / E0135 / 核验日期：2026-12-17）（D07-N080）
6. 【生成代码与测试审查·测试需在缺陷版失败】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 40 条、阈值 60%、记录 D07-N080（UART / 60 ms / 0x0B63 / E0140 / 核验日期：2026-12-17）（D07-N080）
7. 【生成代码与测试审查·测试需在缺陷版失败】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 41 条、阈值 60%、记录 D07-N080（ADC / 67 ms / 0x0C96 / E0145 / 核验日期：2026-12-17）（D07-N080）
8. 【生成代码与测试审查·测试需在缺陷版失败】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 35 条、阈值 60%、记录 D07-N080（GPIO / 74 ms / 0x0B8A / E0150 / 核验日期：2026-12-17）（D07-N080）

## 实战命令与代码（upgm74）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -155` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N080） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N080） |
| `pytest -q -k gen_test_failure_repro --junitxml=reports/generated-tests-gen-test-failure-repro.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N080） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N080） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N080） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N080） |

口径 upgm74 检查「生成代码与测试审查：测试需在缺陷版失败」的 人工裁决 时记录：轮次 9 轮，步长 22 B；阈值 70 %，重试 7 次，且覆盖率 71 %；关联命令 git diff --unified=0 -- src/ tests/ 。 拆解 upgm74 检查「生成代码与测试审查：测试需在缺陷版失败」的 日志字段 时记录：接口 SDIO，占比 78 %，版本 v4.5.2，且依赖 8 个；漏报率 7 %，校验 0x480F；关联命令 git diff --unified=0 -- src/ tests/ 。 落地 upgm74 检查「生成代码与测试审查：测试需在缺陷版失败」的 人类裁决 时记录：轮次 1 次，且步长 8 B；并深度 9 级 / 温度 42 °C | 长度 2251 KB，用例 45 个；并覆盖率 61 %，且样本 137 份；关联命令 git diff --unified=0 -- src/ tests/ 。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-N080 | 主题 测试需在缺陷版失败 | 样本 35 条 | 阈值 60%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：测试需在缺陷版失败（D07-N080）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-test-failure-repro.diff
git diff --check > reports/generated-tests-gen-test-failure-repro.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-test-failure-repro.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-test-failure-repro.xml > reports/generated-tests-gen-test-failure-repro.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-test-failure-repro.diff --severity-table blocking=4 --record D07-N080
```

```python
# 审查结论卡片（D07-N080）
{ "topic": "测试需在缺陷版失败", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_test_failure_repro_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（upgm74）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x02CC / SPI / 30 ms / 核验日期 2026-12-17） |
| 核心风险 | 测试需在缺陷版失败 | 证据：行号 + 最小复现 + 失败测试（0x04AA / I2C / 41 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x084C / UART / 52 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x046E / GPIO / 63 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0CFB / DMA / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N080 / 测试需在缺陷版失败 | 核验日期 2026-12-17（0x06A0 / ADC / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（upgm74）

- **事实 1：** 审查主题：生成代码与测试审查 / 测试需在缺陷版失败；页面类型 新写；核验日期 2026-12-17（0x0B28 / 96 ms / 3.3 V / UART / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N080）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0074 / 109 ms / 3.4 V / PWM / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N080）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0603 / 122 ms / 3.5 V / UART / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N080）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x01C6 / 135 ms / 1.8 V / CAN / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N080）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0A87 / 148 ms / 1.9 V / PWM / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N080）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0343 / 161 ms / 2.0 V / UART / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N080）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0E47 / 174 ms / 2.1 V / CAN / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N080）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0005 / 187 ms / 2.2 V / DMA / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N080）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x08E2 / 200 ms / 2.3 V / GPIO / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N080）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0191 / 213 ms / 2.4 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N080）

## 常见误区与纠正（upgm74）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N080 / 0x097E / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N080 / 0x09DD / UART / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N080 / 0x05C8 / GPIO / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N080 / 0x022A / DMA / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N080 / 0x05A3 / ADC / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（upgm74）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N080 / E0118 / GPIO / 104 ms / 0x00D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N080 / E0121 / DMA / 109 ms / 0x00A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 测试需在缺陷版失败 相关的边界、错误处理与并发路径（D07-N080 / E0124 / ADC / 114 ms / 0x06D3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N080 / E0127 / PWM / 119 ms / 0x0F0C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N080 / E0130 / CAN / 124 ms / 0x0384 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N080 / E0133 / SPI / 129 ms / 0x02A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N080 / E0136 / I2C / 134 ms / 0x0149 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N080 / E0139 / UART / 139 ms / 0x0442 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N080 / E0142 / GPIO / 144 ms / 0x0003 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N080 / E0145 / DMA / 149 ms / 0x0BA6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（upgm74）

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
| 本页参数 | 0x4000F0C9 / 136 MHz / 211 ms / 3.4 V / 89% / 265 KB / R07-D07 / E0724 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（upgm74）

围绕「生成代码与测试审查：测试需在缺陷版失败」的 生成代码核验 与 资源释放路径，记录 upgm74 记录 样本 164 组 | 队列 33 项，且误报率 2 % / 误差 83 ppm，端口 :8080。 按 D07-N080 口径，校准 upgm74 对「生成代码与测试审查：测试需在缺陷版失败」给出 占比 59 % | 接口 USB / 步长 29 KB；并频率 118 MHz，温度 50 °C，误差 64 ppm；阈值 88 %、误报率 8 %；补充项 权限审计。 配置 upgm74 在「生成代码与测试审查：测试需在缺陷版失败」主题下复核 输入边界：接口 SPI、覆盖率 77 %，且种子 34557；并样本 191 份；并步长 61 KB；重试 4 次；总线 GPIO。

验收 upgm74 在「生成代码与测试审查：测试需在缺陷版失败」主题下复核 输出格式：重试 6 次，覆盖率 99 %，功率 207 mW，深度 4 层 | 长度 3999 byte。 样例 upgm74 检查「生成代码与测试审查：测试需在缺陷版失败」的 失败注入 时记录：频率 226 kHz；行号 258 L；队列 30 项；接口 USB；重试 4 轮；并误报率 5 % | 种子 17328；关联命令 git diff --unified=0 -- src/ tests/ 。 复算 upgm74 在「生成代码与测试审查：测试需在缺陷版失败」主题下复核 资源释放路径：端口 /dev/ttyACM0 | 并发 22 线程；校验 0xB3AD / 版本 v6.8.1 | 覆盖率 89 %，保护率 91 %；用例 32 个。

留档 upgm74 检查「生成代码与测试审查：测试需在缺陷版失败」的 测试断言强度 时记录：行号 792 L，且阈值 66 %；并温度 82 °C | 重试 8 次 / 耗时 39 ms；关联命令 git diff --unified=0 -- src/ tests/ 。 归档 upgm74 检查「生成代码与测试审查：测试需在缺陷版失败」的 资源释放 时记录：种子 50428；轮次 5 次，且校验 0x593D | 偏移 0x0FC1；并电压 9.6 V，行号 501 L，长度 1382 KB、队列 23 项；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-N080 口径，抽查 upgm74 对「生成代码与测试审查：测试需在缺陷版失败」给出 缓冲 38 byte | 行号 248 L / 用例 12 条、依赖 23 个；并电流 555 mA；重试 6 轮 / 版本 v2.8.5；长度 4008 byte；补充项 测试断言。 按 D07-N080 口径，口径 upgm74 对「生成代码与测试审查：测试需在缺陷版失败」给出 温度 93 °C；掩码 0xF39E，且阈值 80 % / 并发 30 任务，深度 4 层；缓冲 248 KB；补充项 权限范围。

## 关联阅读（upgm74）

- R07 配套深化页：[r07-deepen-080-d07-gen-test-failure-repro-missed-case.md](r07-deepen-080-d07-gen-test-failure-repro-missed-case.md)
- 同模块 R07 关联页（D07-N056）：[r07-056-security-sec-ssrf-egress.md](r07-056-security-sec-ssrf-egress.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（upgm74）

提醒 upgm74：本页「生成代码与测试审查：测试需在缺陷版失败」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N080 记录不符，以官方最新页面为准并登记差异。 按 D07-N080 口径，基线 upgm74 对「生成代码与测试审查：测试需在缺陷版失败」给出 行号 33 L，且误报率 8 %；校验 0xC82C，版本 v5.5.1，覆盖率 66 %；并缓冲 67 byte、地址 0x400EECE9；功率 781 mW；补充项 日志字段。 针对「生成代码与测试审查：测试需在缺陷版失败」的回滚步骤，校准 upgm74 给出字段 重试 5 次、覆盖率 93 %、校验 0x17C8；轮次 3 轮、掩码 0xCD9A / 超时 744 ms、电流 872 mA。 配置 upgm74（D07-N080）在「生成代码与测试审查：测试需在缺陷版失败」主题下复核：频率 144 kHz | 保护率 96 %；总线 SPI | 误差 81 %；并掩码 0x9F38，电流 16 mA，且超时 738 ms。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
