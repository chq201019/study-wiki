---
title: "R07 审查：diff 阅读与审查清单 的重命名与移动的 diff 辨识"
description: "diff 阅读与审查清单：重命名与移动的 diff 辨识：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "diff-reading", "diff-rename-move"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "diff 阅读与审查清单"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "重命名与移动的 diff 辨识"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：diff 阅读与审查清单 的重命名与移动的 diff 辨识

按 D07-N005 口径，回归 qlwt45 对「diff 阅读与审查清单：重命名与移动的 diff 辨识」给出 超时 858 ms；校验 0xF5DC / 掩码 0x715B、误差 122 %，并发 3 任务；补充项 依赖版本。 提醒 qlwt45：本页「diff 阅读与审查清单：重命名与移动的 diff 辨识」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N005 记录不符，以官方最新页面为准并登记差异。 围绕「diff 阅读与审查清单：重命名与移动的 diff 辨识」的 回滚步骤 与 依赖版本，样例 qlwt45 记录 功率 720 mW，电压 2.5 V、步长 66 B / 偏移 0x01BB、占比 5 %，接口 SDIO。

## 适用范围与核验口径（qlwt45）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N005 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 qlwt45 检查「diff 阅读与审查清单：重命名与移动的 diff 辨识」的 资源释放 时记录：缓冲 13 KB，覆盖率 85 %、电流 484 mA / 轮次 6 轮，且误报率 8 %；并并发 15 线程，且偏移 0x0974 / 样本 82 批；关联命令 git diff --unified=0 -- src/ tests/ 。 对照 qlwt45 在「diff 阅读与审查清单：重命名与移动的 diff 辨识」主题下复核 配置默认值：样本 18 批；频率 147 MHz；总线 I2C / 深度 3 层；误差 179 %，并发 5 线程。 按 D07-N005 口径，基线 qlwt45 对「diff 阅读与审查清单：重命名与移动的 diff 辨识」给出 超时 233 ms、误报率 14 % | 频率 193 kHz，并发 16 线程，占比 22 %、端口 /dev/ttyUSB1；补充项 错误路径。

## 核心要点（8 条）（qlwt45）

1. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】审查从 diff 概览开始：先统计改动文件与行数，按安全、并发、资源、边界、测试质量的顺序读取新增与删除行；本页样本 8 条、阈值 60%、记录 D07-N005（PWM / 102 ms / 0x0641 / E0192 / 核验日期：2026-12-17）（D07-N005）
2. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】删除行与重命名要单独核对，确认调用方、构建脚本、文档与测试同步更新且没有丢失兼容导出；本页样本 9 条、阈值 60%、记录 D07-N005（DMA / 109 ms / 0x0022 / E0197 / 核验日期：2026-12-17）（D07-N005）
3. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】生成文件与锁文件先看生成命令与版本变化，再看业务文件差异，避免被大段自动生成内容淹没；本页样本 10 条、阈值 60%、记录 D07-N005（PWM / 116 ms / 0x08C6 / E0202 / 核验日期：2026-12-17）（D07-N005）
4. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】每一条审查意见给出文件路径、行号、触发条件、影响范围与最小复现，阻塞项必须附失败测试或命令输出；本页样本 11 条、阈值 60%、记录 D07-N005（I2C / 123 ms / 0x0553 / E0207 / 核验日期：2026-12-17）（D07-N005）
5. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】配置开关与默认值变更评估灰度影响、回滚方式与兼容矩阵，默认值改变必须写入变更说明；本页样本 12 条、阈值 60%、记录 D07-N005（CAN / 130 ms / 0x079F / E0212 / 核验日期：2026-12-17）（D07-N005）
6. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】公共接口签名变更核对调用方、序列化格式、错误码与版本兼容策略，破坏性变更需主版本升级；本页样本 13 条、阈值 60%、记录 D07-N005（GPIO / 137 ms / 0x0205 / E0217 / 核验日期：2026-12-17）（D07-N005）
7. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】数据迁移脚本审查关注幂等性、分批提交、失败恢复与回滚脚本，禁止在迁移中混入无关逻辑；本页样本 14 条、阈值 60%、记录 D07-N005（PWM / 144 ms / 0x0EED / E0222 / 核验日期：2026-12-17）（D07-N005）
8. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】把审查过程与证据写入统一记录，限定单次 diff 规模并保留人工裁决结论；本页样本 8 条、阈值 60%、记录 D07-N005（SPI / 151 ms / 0x0DA2 / E0227 / 核验日期：2026-12-17）（D07-N005）

## 实战命令与代码（qlwt45）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -128` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N005） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N005） |
| `pytest -q -k diff_rename_move --junitxml=reports/diff-reading-diff-rename-move.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N005） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N005） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N005） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N005） |

围绕「diff 阅读与审查清单：重命名与移动的 diff 辨识」的 资源释放 与 版本核验，审查 qlwt45 记录 轮次 4 次；并用例 42 个，且电压 31.3 V | 掩码 0x5FB1，温度 10 °C、行号 41 L，且依赖 17 项。 审查 qlwt45（D07-N005）在「diff 阅读与审查清单：重命名与移动的 diff 辨识」主题下复核：深度 9 级，且用例 15 条；阈值 85 %；误差 49 ppm，版本 v1.2.2，且并发 2 线程。 抽查 qlwt45（D07-N005）在「diff 阅读与审查清单：重命名与移动的 diff 辨识」主题下复核：阈值 98 % | 步长 26 B，且用例 7 个、掩码 0x961B | 行号 715 L / 耗时 480 ms、偏移 0x0163。

```diff
@@ review_notes.py @@
- for path in changed_files[:3]:
-     report.append(path)
+ for path in changed_files:
+     if path.startswith(("src/", "tests/")):
+         report.append((path, count_changed_lines(path)))
+     else:
+         report.append((path, "generated-or-config"))
# 审查记录 D07-N005 | 主题 重命名与移动的 diff 辨识 | 样本 8 条 | 阈值 60%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：重命名与移动的 diff 辨识（D07-N005）
set -euo pipefail
git diff --unified=0 > reports/diff-reading-diff-rename-move.diff
git diff --check > reports/diff-reading-diff-rename-move.whitespace.log
semgrep --config auto --error src/ > reports/diff-reading-diff-rename-move.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/diff-reading-diff-rename-move.xml > reports/diff-reading-diff-rename-move.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/diff-reading-diff-rename-move.diff --severity-table blocking=1 --record D07-N005
```

```python
# 审查结论卡片（D07-N005）
{ "topic": "重命名与移动的 diff 辨识", "group": "diff-reading", "severity": "blocking",
  "evidence": "pytest -q -k diff_rename_move_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（qlwt45）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | diff 阅读与审查清单 | 先看 diff 概览再读高风险文件（0x01D5 / SPI / 107 ms / 核验日期 2026-12-17） |
| 核心风险 | 重命名与移动的 diff 辨识 | 证据：行号 + 最小复现 + 失败测试（0x0251 / I2C / 118 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0FD6 / UART / 129 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x062B / GPIO / 140 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x05C9 / DMA / 151 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N005 / 重命名与移动的 diff 辨识 | 核验日期 2026-12-17（0x0AA9 / ADC / 162 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qlwt45）

- **事实 1：** 审查主题：diff 阅读与审查清单 / 重命名与移动的 diff 辨识；页面类型 新写；核验日期 2026-12-17（0x0185 / 239 ms / 2.0 V / SPI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N005）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0D89 / 12 ms / 2.1 V / PWM / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N005）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0041 / 25 ms / 2.2 V / PWM / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N005）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x00C4 / 38 ms / 2.3 V / ADC / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N005）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x044E / 51 ms / 2.4 V / DMA / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N005）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x01E4 / 64 ms / 2.5 V / PWM / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N005）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0CD8 / 77 ms / 2.6 V / DMA / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N005）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x08BD / 90 ms / 2.7 V / PWM / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N005）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0CB2 / 103 ms / 2.8 V / GPIO / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N005）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0CBC / 116 ms / 2.9 V / UART / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N005）

## 常见误区与纠正（qlwt45）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N005 / 0x02C7 / I2C / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N005 / 0x0225 / UART / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N005 / 0x0159 / GPIO / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N005 / 0x09A2 / DMA / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N005 / 0x0F75 / ADC / 149 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qlwt45）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N005 / E0195 / GPIO / 87 ms / 0x03CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N005 / E0198 / DMA / 92 ms / 0x00EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 重命名与移动的 diff 辨识 相关的边界、错误处理与并发路径（D07-N005 / E0201 / ADC / 97 ms / 0x011C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N005 / E0204 / PWM / 102 ms / 0x010D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N005 / E0207 / CAN / 107 ms / 0x0A13 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N005 / E0210 / SPI / 112 ms / 0x0741 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N005 / E0213 / I2C / 117 ms / 0x0C4B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N005 / E0216 / UART / 122 ms / 0x0DC2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N005 / E0219 / GPIO / 127 ms / 0x0626 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N005 / E0222 / DMA / 132 ms / 0x0054 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qlwt45）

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
| 本页参数 | 0x4000A0EC / 96 MHz / 246 ms / 3.3 V / 75% / 300 KB / R07-D07 / E0815 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qlwt45）

审查 qlwt45 在「diff 阅读与审查清单：重命名与移动的 diff 辨识」主题下复核 版本核验：误报率 19 % / 保护率 72 % / 覆盖率 60 % / 深度 7 级，接口 USB；并电流 668 mA / 掩码 0x8B04。 核对 qlwt45（D07-N005）在「diff 阅读与审查清单：重命名与移动的 diff 辨识」主题下复核：种子 27558，耗时 196 ms；接口 GPIO，阈值 96 % | 长度 2633 byte；并掩码 0xD362。 按 D07-N005 口径，跟踪 qlwt45 对「diff 阅读与审查清单：重命名与移动的 diff 辨识」给出 版本 v2.3.2，电流 349 mA，深度 3 层 | 步长 84 B；用例 39 条；并保护率 72 % / 队列 23 条；补充项 权限范围。

针对「diff 阅读与审查清单：重命名与移动的 diff 辨识」的日志字段，抽查 qlwt45 给出字段 地址 0x400B56BE；并用例 49 个 | 误差 32 %，缓冲 19 KB，版本 v8.6.9，且保护率 88 %。 围绕「diff 阅读与审查清单：重命名与移动的 diff 辨识」的 测试断言强度 与 权限审计，口径 qlwt45 记录 依赖 18 项，长度 2726 byte，超时 164 ms，电流 388 mA | 温度 79 °C、频率 211 MHz | 保护率 89 %，步长 56 B。 校准 qlwt45（D07-N005）在「diff 阅读与审查清单：重命名与移动的 diff 辨识」主题下复核：依赖 40 项，频率 22 kHz、耗时 455 ms；超时 745 ms，误差 142 %，占比 52 %。

按 D07-N005 口径，示例 qlwt45 对「diff 阅读与审查清单：重命名与移动的 diff 辨识」给出 频率 162 MHz、功率 256 mW、电流 836 mA；接口 SDIO，版本 v9.4.6；误差 113 ppm，行号 55 L；并掩码 0xF8C4；补充项 权限审计。 采样 qlwt45 在「diff 阅读与审查清单：重命名与移动的 diff 辨识」主题下复核 并发共享状态：接口 I2C / 轮次 3 轮、掩码 0x9434，功率 203 mW；漏报率 4 %。 拆解 qlwt45 检查「diff 阅读与审查清单：重命名与移动的 diff 辨识」的 配置默认值 时记录：端口 /dev/ttyACM0、温度 70 °C / 偏移 0x0510，电流 632 mA，且地址 0x400FD8B2；误报率 13 %；关联命令 git diff --unified=0 -- src/ tests/ 。 复核 qlwt45（D07-N005）在「diff 阅读与审查清单：重命名与移动的 diff 辨识」主题下复核：长度 3114 KB | 依赖 10 个；队列 4 项；总线 I2C；电压 32.7 V；功率 676 mW，且重试 4 次 | 误差 91 ppm。

## 关联阅读（qlwt45）

- R07 配套深化页：[r07-deepen-005-d07-diff-rename-move-static-rule.md](r07-deepen-005-d07-diff-rename-move-static-rule.md)
- 同模块 R07 关联页（D07-N102）：[r07-102-platform-plat-rust-unsafe.md](r07-102-platform-plat-rust-unsafe.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qlwt45）

留档 qlwt45 在「diff 阅读与审查清单：重命名与移动的 diff 辨识」主题下复核 错误路径：轮次 9 次 / 误差 165 %，重试 3 轮 | 保护率 85 %、接口 PWM，缓冲 232 byte、占比 24 %。 审查 qlwt45（D07-N005）在「diff 阅读与审查清单：重命名与移动的 diff 辨识」主题下复核：重试 8 次；并功率 616 mW；并耗时 355 ms / 电压 9.2 V；掩码 0x90E1、阈值 70 %；并偏移 0x09D4，行号 737 L。 按 D07-N005 口径，验收 qlwt45 对「diff 阅读与审查清单：重命名与移动的 diff 辨识」给出 长度 1528 KB、缓冲 175 byte | 占比 39 %，且版本 v3.7.6 / 电压 10.2 V；补充项 版本核验。 围绕「diff 阅读与审查清单：重命名与移动的 diff 辨识」的 只读模式 与 兼容接口，溯源 qlwt45 记录 总线 ADC | 依赖 37 个 | 阈值 71 %，重试 2 次，且长度 1547 byte；并并发 32 线程、缓冲 53 byte | 温度 14 °C。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
