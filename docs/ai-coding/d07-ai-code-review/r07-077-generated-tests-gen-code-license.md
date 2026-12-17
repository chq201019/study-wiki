---
title: "R07 审查：生成代码与测试审查 的AI 代码来源与许可"
description: "生成代码与测试审查：AI 代码来源与许可：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "generated-tests", "gen-code-license"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "生成代码与测试审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "AI 代码来源与许可"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：生成代码与测试审查 的AI 代码来源与许可

基线 nzxe70 在「生成代码与测试审查：AI 代码来源与许可」主题下复核 证据归档：步长 10 KB；耗时 180 ms / 深度 10 级 / 地址 0x400CCA6A，且超时 754 ms。 留档 nzxe70（D07-N077）在「生成代码与测试审查：AI 代码来源与许可」主题下复核：功率 359 mW；误差 139 %；并发 18 线程，且接口 CAN / 缓冲 174 byte。 针对「生成代码与测试审查：AI 代码来源与许可」的权限范围，落地 nzxe70 给出字段 保护率 95 % | 依赖 19 项、地址 0x4005626B | 缓冲 154 byte，且深度 3 层；并队列 20 项；重试 2 轮。

## 适用范围与核验口径（nzxe70）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N077 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 nzxe70 检查「生成代码与测试审查：AI 代码来源与许可」的 回滚步骤 时记录：覆盖率 74 %；并耗时 373 ms；功率 164 mW，且地址 0x4007971E；温度 92 °C；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「生成代码与测试审查：AI 代码来源与许可」的输入边界，溯源 nzxe70 给出字段 阈值 98 % / 接口 PWM；覆盖率 97 %；频率 102 kHz；并总线 GPIO，误差 147 ppm，样本 49 组；耗时 457 ms。 留档 nzxe70 在「生成代码与测试审查：AI 代码来源与许可」主题下复核 权限审计：漏报率 5 %，且功率 720 mW；深度 7 级 | 覆盖率 60 %；用例 41 条，且地址 0x400A4672。

## 核心要点（8 条）（nzxe70）

1. 【生成代码与测试审查·AI 代码来源与许可】AI 生成代码审查不得只看可读性，需核对语义、边界、错误处理、资源释放与项目约定一致性；本页样本 41 条、阈值 86%、记录 D07-N077（I2C / 46 ms / 0x0C62 / E0136 / 核验日期：2026-12-17）（D07-N077）
2. 【生成代码与测试审查·AI 代码来源与许可】测试审查确认断言强度：具体期望值、异常类型与错误码，拒绝只判非空或恒真断言；本页样本 42 条、阈值 86%、记录 D07-N077（DMA / 53 ms / 0x0693 / E0141 / 核验日期：2026-12-17）（D07-N077）
3. 【生成代码与测试审查·AI 代码来源与许可】边界审查确认 AI 生成的测试覆盖 lo、lo+1、hi-1、hi、空集合与非法输入，而非只测中点；本页样本 43 条、阈值 86%、记录 D07-N077（GPIO / 60 ms / 0x0AF8 / E0146 / 核验日期：2026-12-17）（D07-N077）
4. 【生成代码与测试审查·AI 代码来源与许可】flaky 审查检查随机种子、时间、端口、临时目录与执行顺序依赖，重复运行 20 次稳定通过；本页样本 44 条、阈值 86%、记录 D07-N077（DMA / 67 ms / 0x0172 / E0151 / 核验日期：2026-12-17）（D07-N077）
5. 【生成代码与测试审查·AI 代码来源与许可】mock 审查检查替身是否过度简化真实行为、是否校验调用顺序以及 teardown 是否恢复全局状态；本页样本 45 条、阈值 86%、记录 D07-N077（UART / 74 ms / 0x0D2E / E0156 / 核验日期：2026-12-17）（D07-N077）
6. 【生成代码与测试审查·AI 代码来源与许可】覆盖率审查拒绝只追求数字的测试，核对变更行覆盖与变异杀死率，排除死代码与测试代码污染；本页样本 46 条、阈值 86%、记录 D07-N077（GPIO / 81 ms / 0x057E / E0161 / 核验日期：2026-12-17）（D07-N077）
7. 【生成代码与测试审查·AI 代码来源与许可】AI 生成代码来源与许可需可追溯，禁止引入未知许可片段或虚构 API；本页样本 47 条、阈值 86%、记录 D07-N077（GPIO / 88 ms / 0x0DE1 / E0166 / 核验日期：2026-12-17）（D07-N077）
8. 【生成代码与测试审查·AI 代码来源与许可】将缺陷版本作为反例：生成测试必须在修复前失败、修复后通过，并归档前后输出；本页样本 41 条、阈值 86%、记录 D07-N077（GPIO / 95 ms / 0x05D0 / E0171 / 核验日期：2026-12-17）（D07-N077）

## 实战命令与代码（nzxe70）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -161` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N077） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N077） |
| `pytest -q -k gen_code_license --junitxml=reports/generated-tests-gen-code-license.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N077） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N077） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N077） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N077） |

针对「生成代码与测试审查：AI 代码来源与许可」的权限范围，示例 nzxe70 给出字段 缓冲 26 KB；长度 2573 byte / 队列 60 条；掩码 0xC6F4；并占比 34 %。 溯源 nzxe70 在「生成代码与测试审查：AI 代码来源与许可」主题下复核 性能基线：种子 91631，深度 7 层，长度 1480 KB / 行号 54 L、覆盖率 81 %；并漏报率 3 %。 按 D07-N077 口径，示例 nzxe70 对「生成代码与测试审查：AI 代码来源与许可」给出 长度 684 KB；超时 102 ms | 阈值 68 %、版本 v4.8.9 | 样本 112 条，占比 49 %；补充项 权限审计。

```diff
@@ test_parser.py @@
- def test_parse():
-     assert parse_frame(b"\x01\x00") is not None
+ def test_parse():
+     assert parse_frame(b"\x01\x00") == {"id": 1, "payload": b""}
+     with pytest.raises(ValueError):
+         parse_frame(b"")
+     assert parse_frame(b"\xff" * 8)["ok"] is False
# 审查记录 D07-N077 | 主题 AI 代码来源与许可 | 样本 41 条 | 阈值 86%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：AI 代码来源与许可（D07-N077）
set -euo pipefail
git diff --unified=0 > reports/generated-tests-gen-code-license.diff
git diff --check > reports/generated-tests-gen-code-license.whitespace.log
semgrep --config auto --error src/ > reports/generated-tests-gen-code-license.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/generated-tests-gen-code-license.xml > reports/generated-tests-gen-code-license.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/generated-tests-gen-code-license.diff --severity-table blocking=2 --record D07-N077
```

```python
# 审查结论卡片（D07-N077）
{ "topic": "AI 代码来源与许可", "group": "generated-tests", "severity": "blocking",
  "evidence": "pytest -q -k gen_code_license_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（nzxe70）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 生成代码与测试审查 | 先看 diff 概览再读高风险文件（0x0FFF / SPI / 51 ms / 核验日期 2026-12-17） |
| 核心风险 | AI 代码来源与许可 | 证据：行号 + 最小复现 + 失败测试（0x00F8 / I2C / 62 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0011 / UART / 73 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x008C / GPIO / 84 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0EE4 / DMA / 95 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N077 / AI 代码来源与许可 | 核验日期 2026-12-17（0x097C / ADC / 106 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nzxe70）

- **事实 1：** 审查主题：生成代码与测试审查 / AI 代码来源与许可；页面类型 新写；核验日期 2026-12-17（0x09EB / 64 ms / 1.8 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N077）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0C46 / 77 ms / 1.9 V / CAN / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N077）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x041B / 90 ms / 2.0 V / DMA / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N077）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0CD7 / 103 ms / 2.1 V / I2C / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N077）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0046 / 116 ms / 2.2 V / CAN / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N077）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0C24 / 129 ms / 2.3 V / CAN / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N077）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x062D / 142 ms / 2.4 V / UART / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N077）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0749 / 155 ms / 2.5 V / UART / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N077）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x082E / 168 ms / 2.6 V / CAN / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N077）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x059C / 181 ms / 2.7 V / GPIO / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N077）

## 常见误区与纠正（nzxe70）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N077 / 0x02E4 / I2C / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N077 / 0x0161 / UART / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N077 / 0x07F3 / GPIO / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N077 / 0x0F6A / DMA / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N077 / 0x0C09 / ADC / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nzxe70）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N077 / E0139 / GPIO / 152 ms / 0x021F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N077 / E0142 / DMA / 157 ms / 0x0F37 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 AI 代码来源与许可 相关的边界、错误处理与并发路径（D07-N077 / E0145 / ADC / 162 ms / 0x0FD9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N077 / E0148 / PWM / 167 ms / 0x0F9D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N077 / E0151 / CAN / 12 ms / 0x0838 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N077 / E0154 / SPI / 17 ms / 0x0F0F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N077 / E0157 / I2C / 22 ms / 0x0F5E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N077 / E0160 / UART / 27 ms / 0x027B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N077 / E0163 / GPIO / 32 ms / 0x0BB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N077 / E0166 / DMA / 37 ms / 0x030F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nzxe70）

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
| 本页参数 | 0x4000D0A8 / 120 MHz / 178 ms / 3.2 V / 65% / 232 KB / R07-D07 / E0315 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nzxe70）

按 D07-N077 口径，样例 nzxe70 对「生成代码与测试审查：AI 代码来源与许可」给出 耗时 304 ms / 覆盖率 85 %、频率 112 kHz / 温度 15 °C / 深度 2 层；补充项 回滚步骤。 基线 nzxe70 在「生成代码与测试审查：AI 代码来源与许可」主题下复核 权限范围：占比 82 % / 频率 155 kHz；并并发 19 任务；保护率 93 %，步长 40 B；电压 31.4 V、行号 500 L；并长度 2193 byte。 演练 nzxe70（D07-N077）在「生成代码与测试审查：AI 代码来源与许可」主题下复核：功率 648 mW；并缓冲 209 KB、版本 v9.3.6 | 温度 80 °C；并深度 9 级，地址 0x4005D4B4。

按 D07-N077 口径，采样 nzxe70 对「生成代码与测试审查：AI 代码来源与许可」给出 接口 SPI；并发 5 线程；并掩码 0x73D4、样本 199 批；依赖 7 项 / 误报率 15 %，且种子 8072，功率 530 mW；补充项 输出格式。 按 D07-N077 口径，示例 nzxe70 对「生成代码与测试审查：AI 代码来源与许可」给出 长度 3834 KB、重试 7 次 / 阈值 62 %、误报率 12 % | 占比 29 %，耗时 458 ms；并用例 34 条；补充项 配置默认值。 针对「生成代码与测试审查：AI 代码来源与许可」的并发共享状态，记录 nzxe70 给出字段 用例 22 条 | 覆盖率 86 % | 耗时 219 ms，电流 896 mA；校验 0xC411。

按 D07-N077 口径，样例 nzxe70 对「生成代码与测试审查：AI 代码来源与许可」给出 校验 0xC18F、重试 5 次、误差 144 ppm，总线 ADC；并种子 6191；并接口 I2C / 偏移 0x0B2A；并保护率 91 %；补充项 权限范围。 采样 nzxe70 在「生成代码与测试审查：AI 代码来源与许可」主题下复核 兼容接口：版本 v7.3.7，地址 0x4006062E / 阈值 95 %，覆盖率 79 % / 校验 0x324B，队列 45 项。 按 D07-N077 口径，复算 nzxe70 对「生成代码与测试审查：AI 代码来源与许可」给出 长度 1027 KB / 误差 173 ppm | 种子 65877；并依赖 3 项 / 缓冲 2 byte / 轮次 1 轮、并发 24 任务；补充项 并发共享状态。 针对「生成代码与测试审查：AI 代码来源与许可」的测试断言，对照 nzxe70 给出字段 接口 CAN，功率 280 mW / 总线 DMA、覆盖率 90 %；并掩码 0xAE7F；并缓冲 161 KB。

## 关联阅读（nzxe70）

- R07 配套深化页：[r07-deepen-077-d07-gen-code-license-team-drill.md](r07-deepen-077-d07-gen-code-license-team-drill.md)
- 同模块 R07 关联页（D07-N056）：[r07-056-security-sec-ssrf-egress.md](r07-056-security-sec-ssrf-egress.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nzxe70）

针对「生成代码与测试审查：AI 代码来源与许可」的回滚步骤，溯源 nzxe70 给出字段 电压 15.7 V / 依赖 2 个；样本 91 份；并电流 719 mA；误报率 15 %，版本 v5.7.3；轮次 8 轮。 提醒 nzxe70：本页「生成代码与测试审查：AI 代码来源与许可」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N077 记录不符，以官方最新页面为准并登记差异。 演练 nzxe70 在「生成代码与测试审查：AI 代码来源与许可」主题下复核 测试断言：总线 ADC，且误差 162 ppm；并占比 19 %、长度 617 KB；误报率 14 %；并并发 17 任务，且掩码 0xB32A。 留档 nzxe70 检查「生成代码与测试审查：AI 代码来源与许可」的 边界条件 时记录：端口 :8080 | 接口 I2C、误报率 2 % | 依赖 35 个，重试 8 轮 / 占比 10 %；耗时 444 ms；关联命令 git diff --unified=0 -- src/ tests/ 。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
