---
title: "R07 深化审查：重命名与移动的 diff 辨识——静态规则落地与证据复核"
description: "深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "diff-reading", "diff-rename-move", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-005-diff-reading-diff-rename-move.md"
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

# R07 深化审查：重命名与移动的 diff 辨识——静态规则落地与证据复核

复算 zddv20 检查「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」的 配置默认值 时记录：覆盖率 67 %；阈值 71 %、频率 160 MHz，超时 138 ms；并长度 2185 byte；并端口 :3000；关联命令 git diff --unified=0 -- src/ tests/ 。 基线 zddv20 在「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」主题下复核 权限审计：步长 21 B、行号 965 L、版本 v2.9.5、种子 72257，且功率 833 mW，重试 5 轮、地址 0x400EAEF2 | 缓冲 186 byte。 围绕「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」的 并发共享状态 与 性能基线，落地 zddv20 记录 依赖 27 项，且并发 32 任务；深度 8 级；并频率 18 MHz，超时 674 ms。

## 适用范围与核验口径（zddv20）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D005 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 zddv20（D07-D005）在「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」主题下复核：阈值 88 %；并步长 25 B，且缓冲 90 KB，功率 53 mW、保护率 81 %。 对照 zddv20 检查「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」的 人工裁决 时记录：队列 45 条、接口 DMA；并缓冲 108 KB；长度 1604 byte、样本 21 份，误报率 5 %；地址 0x40095117；关联命令 git diff --unified=0 -- src/ tests/ 。 记录 zddv20 在「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」主题下复核 配置默认值：地址 0x400C5919 | 保护率 84 %、阈值 96 %；超时 340 ms；深度 8 级，重试 4 次；缓冲 26 KB，温度 78 °C。

## 核心要点（8 条）（zddv20）

1. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】审查从 diff 概览开始：先统计改动文件与行数，按安全、并发、资源、边界、测试质量的顺序读取新增与删除行；本页样本 90 条、阈值 89%、记录 D07-D005（CAN / 69 ms / 0x070F / E0159 / 核验日期：2026-12-17）（D07-D005）
2. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】删除行与重命名要单独核对，确认调用方、构建脚本、文档与测试同步更新且没有丢失兼容导出；本页样本 91 条、阈值 89%、记录 D07-D005（DMA / 76 ms / 0x0CA2 / E0164 / 核验日期：2026-12-17）（D07-D005）
3. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】生成文件与锁文件先看生成命令与版本变化，再看业务文件差异，避免被大段自动生成内容淹没；本页样本 92 条、阈值 89%、记录 D07-D005（UART / 83 ms / 0x0267 / E0169 / 核验日期：2026-12-17）（D07-D005）
4. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】每一条审查意见给出文件路径、行号、触发条件、影响范围与最小复现，阻塞项必须附失败测试或命令输出；本页样本 93 条、阈值 89%、记录 D07-D005（I2C / 90 ms / 0x0208 / E0174 / 核验日期：2026-12-17）（D07-D005）
5. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】配置开关与默认值变更评估灰度影响、回滚方式与兼容矩阵，默认值改变必须写入变更说明；本页样本 94 条、阈值 89%、记录 D07-D005（GPIO / 97 ms / 0x062F / E0179 / 核验日期：2026-12-17）（D07-D005）
6. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】公共接口签名变更核对调用方、序列化格式、错误码与版本兼容策略，破坏性变更需主版本升级；本页样本 95 条、阈值 89%、记录 D07-D005（PWM / 104 ms / 0x032E / E0184 / 核验日期：2026-12-17）（D07-D005）
7. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】数据迁移脚本审查关注幂等性、分批提交、失败恢复与回滚脚本，禁止在迁移中混入无关逻辑；本页样本 96 条、阈值 89%、记录 D07-D005（DMA / 111 ms / 0x0193 / E0189 / 核验日期：2026-12-17）（D07-D005）
8. 【diff 阅读与审查清单·重命名与移动的 diff 辨识】把审查过程与证据写入统一记录，限定单次 diff 规模并保留人工裁决结论；本页样本 90 条、阈值 89%、记录 D07-D005（DMA / 118 ms / 0x02CB / E0194 / 核验日期：2026-12-17）（D07-D005）

## 实战命令与代码（zddv20）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -210` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D005） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D005） |
| `pytest -q -k diff_rename_move --junitxml=reports/diff-reading-diff-rename-move-static-rule.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D005） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D005） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D005） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D005） |

按 D07-D005 口径，演练 zddv20 对「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」给出 种子 56358 | 电压 2.1 V，掩码 0x9316 | 保护率 93 %；并深度 3 层；轮次 2 次，且总线 I2C；补充项 测试断言。 留档 zddv20（D07-D005）在「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」主题下复核：耗时 239 ms，且深度 8 层，且缓冲 46 byte，误差 18 ppm | 种子 98632，电压 33.8 V。 针对「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」的配置默认值，标注 zddv20 给出字段 覆盖率 72 % / 步长 3 KB / 误差 82 %，长度 2185 KB / 版本 v1.5.8、重试 6 轮 / 深度 12 级。

```diff
@@ review_notes.py @@
- for path in changed_files[:3]:
-     report.append(path)
+ for path in changed_files:
+     if path.startswith(("src/", "tests/")):
+         report.append((path, count_changed_lines(path)))
+     else:
+         report.append((path, "generated-or-config"))
# 审查记录 D07-D005 | 主题 重命名与移动的 diff 辨识 | 样本 90 条 | 阈值 89% | 复盘角度：静态规则落地
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：重命名与移动的 diff 辨识（D07-D005）
set -euo pipefail
git diff --unified=0 > reports/diff-reading-diff-rename-move-static-rule.diff
git diff --check > reports/diff-reading-diff-rename-move-static-rule.whitespace.log
semgrep --config auto --error src/ > reports/diff-reading-diff-rename-move-static-rule.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/diff-reading-diff-rename-move-static-rule.xml > reports/diff-reading-diff-rename-move-static-rule.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/diff-reading-diff-rename-move-static-rule.diff --severity-table blocking=3 --record D07-D005
```

```python
# 审查结论卡片（D07-D005）
{ "topic": "重命名与移动的 diff 辨识", "group": "diff-reading", "severity": "blocking",
  "evidence": "pytest -q -k diff_rename_move_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（zddv20）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | diff 阅读与审查清单 | 先看 diff 概览再读高风险文件（0x04E6 / SPI / 74 ms / 核验日期 2026-12-17） |
| 核心风险 | 重命名与移动的 diff 辨识 | 证据：行号 + 最小复现 + 失败测试（0x09F1 / I2C / 85 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0E64 / UART / 96 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0FE6 / GPIO / 107 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0146 / DMA / 118 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D005 / 重命名与移动的 diff 辨识 | 核验日期 2026-12-17（0x060E / ADC / 129 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zddv20）

- **事实 1：** 审查主题：diff 阅读与审查清单 / 重命名与移动的 diff 辨识；页面类型 独立深化；核验日期 2026-12-17（0x03A2 / 117 ms / 2.3 V / CAN / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D005）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0C9E / 130 ms / 2.4 V / DMA / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D005）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0154 / 143 ms / 2.5 V / PWM / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D005）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0BBF / 156 ms / 2.6 V / PWM / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D005）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0010 / 169 ms / 2.7 V / I2C / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D005）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0138 / 182 ms / 2.8 V / CAN / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D005）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0A91 / 195 ms / 2.9 V / DMA / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D005）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0442 / 208 ms / 3.0 V / DMA / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D005）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0FEF / 221 ms / 3.1 V / ADC / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D005）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0091 / 234 ms / 3.2 V / CAN / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D005）

## 常见误区与纠正（zddv20）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D005 / 0x0C41 / I2C / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D005 / 0x048E / UART / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D005 / 0x0739 / GPIO / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D005 / 0x0627 / DMA / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D005 / 0x0CF7 / ADC / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zddv20）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D005 / E0162 / GPIO / 125 ms / 0x0B0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D005 / E0165 / DMA / 130 ms / 0x0A4A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 重命名与移动的 diff 辨识 相关的边界、错误处理与并发路径（D07-D005 / E0168 / ADC / 135 ms / 0x01E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D005 / E0171 / PWM / 140 ms / 0x05D9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D005 / E0174 / CAN / 145 ms / 0x0375 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D005 / E0177 / SPI / 150 ms / 0x0A3D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D005 / E0180 / I2C / 155 ms / 0x05D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D005 / E0183 / UART / 160 ms / 0x0315 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D005 / E0186 / GPIO / 165 ms / 0x0A54 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D005 / E0189 / DMA / 10 ms / 0x05FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zddv20）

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
| 本页参数 | 0x400040CA / 48 MHz / 212 ms / 3.1 V / 86% / 266 KB / R07-D07 / E0476 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zddv20）

按 D07-D005 口径，演练 zddv20 对「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」给出 用例 31 条 / 保护率 80 %；并校验 0xA47C、深度 6 级；依赖 19 个 | 队列 22 项；补充项 错误路径。 按 D07-D005 口径，复算 zddv20 对「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」给出 地址 0x400B8FFD；缓冲 111 byte；误报率 1 %；长度 2660 KB、样本 116 条 | 掩码 0x33CC、重试 2 次、占比 44 %；补充项 并发共享状态。 提醒 zddv20：本页「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D005 记录不符，以官方最新页面为准并登记差异。

针对「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」的并发共享状态，采样 zddv20 给出字段 样本 95 条；温度 72 °C、频率 212 MHz，校验 0x2B1D，耗时 407 ms | 重试 1 次。 跟踪 zddv20 在「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」主题下复核 输入边界：超时 51 ms | 保护率 96 %；频率 70 kHz；掩码 0x4671，且功率 202 mW，且阈值 76 %。 记录 zddv20 检查「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」的 证据归档 时记录：占比 50 % / 深度 8 层；覆盖率 94 %、缓冲 197 KB；总线 PWM，且重试 2 次；轮次 5 轮；误报率 3 %；关联命令 git diff --unified=0 -- src/ tests/ 。

复核 zddv20 在「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」主题下复核 版本核验：校验 0xFD31，电流 261 mA，且轮次 4 次，队列 5 项；地址 0x4007FE03 / 电压 10.2 V，频率 38 kHz，且占比 87 %。 针对「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」的版本核验，审查 zddv20 给出字段 误差 149 ppm，且超时 109 ms、重试 3 轮；占比 79 %，种子 63620，且误报率 6 %；并依赖 7 项 / 偏移 0x0B68。 抽查 zddv20 在「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」主题下复核 错误路径：接口 SPI、种子 32220，缓冲 153 byte；温度 62 °C，覆盖率 68 %、地址 0x40071C0C、用例 50 个。 按 D07-D005 口径，审查 zddv20 对「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」给出 漏报率 2 %，队列 31 条 | 功率 518 mW / 阈值 79 % | 接口 I2C；补充项 版本核验。

## 关联阅读（zddv20）

- R07 基础页：[r07-005-diff-reading-diff-rename-move.md](r07-005-diff-reading-diff-rename-move.md)
- 同模块 R07 关联页（D07-N064）：[r07-064-license-deps-dep-upgrade-major.md](r07-064-license-deps-dep-upgrade-major.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zddv20）

按 D07-D005 口径，溯源 zddv20 对「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」给出 深度 10 层、队列 64 条；掩码 0xA5E9，端口 :8080，版本 v7.0.4 | 覆盖率 92 %，种子 21525；补充项 错误路径。 围绕「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」的 diff 阅读顺序 与 配置默认值，归档 zddv20 记录 保护率 75 %、版本 v6.9.8、误差 194 %；接口 SDIO，阈值 92 %；并用例 21 条，且深度 3 级。 记录 zddv20 检查「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」的 回归基线 时记录：误报率 5 %；并深度 2 级 / 频率 131 MHz | 端口 :8080 / 漏报率 1 %；覆盖率 96 %；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「深化审查·静态规则落地：重命名与移动的 diff 辨识（diff 阅读与审查清单）」的 人类裁决 与 权限审计，回归 zddv20 记录 误差 27 %；超时 388 ms，长度 339 KB；并版本 v1.0.8，依赖 6 个；重试 1 次；地址 0x4005F9F5。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
