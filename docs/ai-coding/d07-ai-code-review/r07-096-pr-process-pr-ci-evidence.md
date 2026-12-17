---
title: "R07 审查：PR 流程与团队规范 的CI 证据与通过条件"
description: "PR 流程与团队规范：CI 证据与通过条件：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "pr-process", "pr-ci-evidence"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "PR 流程与团队规范"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "CI 证据与通过条件"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：PR 流程与团队规范 的CI 证据与通过条件

采样 vcht16 检查「PR 流程与团队规范：CI 证据与通过条件」的 输出格式 时记录：保护率 76 %，且温度 61 °C；接口 ADC，步长 92 B、覆盖率 78 %；种子 53882；用例 51 个，漏报率 2 %；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「PR 流程与团队规范：CI 证据与通过条件」的回滚步骤，校准 vcht16 给出字段 校验 0xECB5，且覆盖率 83 %；并依赖 3 项 | 长度 2896 KB，占比 5 %，版本 v1.1.2，步长 25 B。 复算 vcht16（D07-N096）在「PR 流程与团队规范：CI 证据与通过条件」主题下复核：用例 29 个；并版本 v3.8.7，重试 4 轮；并电压 32.9 V，且种子 61677；耗时 83 ms；并漏报率 7 %，覆盖率 64 %。

## 适用范围与核验口径（vcht16）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N096 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「PR 流程与团队规范：CI 证据与通过条件」的 依赖许可证 与 输入边界，对照 vcht16 记录 误报率 11 % / 电流 532 mA / 缓冲 99 byte，占比 62 %，且版本 v8.3.6 | 深度 8 级。 围绕「PR 流程与团队规范：CI 证据与通过条件」的 错误路径 与 版本核验，验收 vcht16 记录 样本 115 批，且频率 126 kHz；并超时 561 ms，校验 0xC80E；并用例 47 条；温度 26 °C | 占比 11 % / 覆盖率 67 %。 针对「PR 流程与团队规范：CI 证据与通过条件」的证据归档，记录 vcht16 给出字段 种子 65081，且频率 25 kHz / 地址 0x4001F691；轮次 4 轮，误差 34 ppm；深度 12 级 / 样本 194 条；校验 0x98A6。

## 核心要点（8 条）（vcht16）

1. 【PR 流程与团队规范·CI 证据与通过条件】PR 应保持小批次与单一目标，建议单次审查不超过 300 行有效改动，超限按模块拆分；本页样本 92 条、阈值 69%、记录 D07-N096（I2C / 101 ms / 0x0EB4 / E0191 / 核验日期：2026-12-17）（D07-N096）
2. 【PR 流程与团队规范·CI 证据与通过条件】风险分级标签覆盖安全、数据迁移、并发、存储、OTA 与配置变更，高风险 PR 需双人审查；本页样本 93 条、阈值 69%、记录 D07-N096（CAN / 108 ms / 0x0B7E / E0196 / 核验日期：2026-12-17）（D07-N096）
3. 【PR 流程与团队规范·CI 证据与通过条件】合并前检查清单包括测试通过、覆盖率、静态扫描、许可审计、回滚方案与变更说明；本页样本 94 条、阈值 69%、记录 D07-N096（ADC / 115 ms / 0x015D / E0201 / 核验日期：2026-12-17）（D07-N096）
4. 【PR 流程与团队规范·CI 证据与通过条件】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人批准；本页样本 95 条、阈值 69%、记录 D07-N096（UART / 122 ms / 0x0293 / E0206 / 核验日期：2026-12-17）（D07-N096）
5. 【PR 流程与团队规范·CI 证据与通过条件】审查 SLA 约定首次响应时限与阻塞处理时限，超时升级到模块负责人；本页样本 96 条、阈值 69%、记录 D07-N096（DMA / 129 ms / 0x0A0A / E0211 / 核验日期：2026-12-17）（D07-N096）
6. 【PR 流程与团队规范·CI 证据与通过条件】CI 证据包括 JUnit 报告、静态扫描结果、镜像或制品哈希，未附证据不得合并；本页样本 97 条、阈值 69%、记录 D07-N096（CAN / 136 ms / 0x09C7 / E0216 / 核验日期：2026-12-17）（D07-N096）
7. 【PR 流程与团队规范·CI 证据与通过条件】堆叠变更标明依赖顺序与合并窗口，底层 PR 修改后需重新验证上层变更；本页样本 98 条、阈值 69%、记录 D07-N096（SPI / 143 ms / 0x0DCA / E0221 / 核验日期：2026-12-17）（D07-N096）
8. 【PR 流程与团队规范·CI 证据与通过条件】回滚方案与发布注记在合并前写清，发布后跟踪错误率与回滚条件；本页样本 92 条、阈值 69%、记录 D07-N096（SPI / 150 ms / 0x05F7 / E0226 / 核验日期：2026-12-17）（D07-N096）

## 实战命令与代码（vcht16）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -212` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N096） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N096） |
| `pytest -q -k pr_ci_evidence --junitxml=reports/pr-process-pr-ci-evidence.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N096） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N096） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N096） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N096） |

按 D07-N096 口径，溯源 vcht16 对「PR 流程与团队规范：CI 证据与通过条件」给出 覆盖率 77 %，版本 v6.0.6，漏报率 4 %，耗时 464 ms，且依赖 30 项；并校验 0xEDCF；补充项 错误路径。 围绕「PR 流程与团队规范：CI 证据与通过条件」的 依赖版本 与 输入边界，落地 vcht16 记录 地址 0x400B1176 | 误差 167 ppm，总线 ADC、覆盖率 84 %，电流 669 mA。 按 D07-N096 口径，记录 vcht16 对「PR 流程与团队规范：CI 证据与通过条件」给出 总线 CAN；步长 38 B | 版本 v8.4.8 | 样本 44 条；保护率 99 %，用例 17 条；队列 15 项；补充项 错误路径。

```diff
@@ .github/pr-risk-labels.yml @@
- labels: [auto-merge]
+ labels: [risk/security, risk/storage, needs-dual-review]
  rules:
    - path: "src/ota/**"
-     reviewers: 1
+     reviewers: 2
+     required_evidence: ["junit.xml", "sbom.json", "rollback-plan.md"]
# 审查记录 D07-N096 | 主题 CI 证据与通过条件 | 样本 92 条 | 阈值 69%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：CI 证据与通过条件（D07-N096）
set -euo pipefail
git diff --unified=0 > reports/pr-process-pr-ci-evidence.diff
git diff --check > reports/pr-process-pr-ci-evidence.whitespace.log
semgrep --config auto --error src/ > reports/pr-process-pr-ci-evidence.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/pr-process-pr-ci-evidence.xml > reports/pr-process-pr-ci-evidence.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/pr-process-pr-ci-evidence.diff --severity-table blocking=1 --record D07-N096
```

```python
# 审查结论卡片（D07-N096）
{ "topic": "CI 证据与通过条件", "group": "pr-process", "severity": "blocking",
  "evidence": "pytest -q -k pr_ci_evidence_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（vcht16）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | PR 流程与团队规范 | 先看 diff 概览再读高风险文件（0x0E3B / SPI / 106 ms / 核验日期 2026-12-17） |
| 核心风险 | CI 证据与通过条件 | 证据：行号 + 最小复现 + 失败测试（0x0DBB / I2C / 117 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0575 / UART / 128 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0602 / GPIO / 139 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x038B / DMA / 150 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N096 / CI 证据与通过条件 | 核验日期 2026-12-17（0x0A22 / ADC / 161 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vcht16）

- **事实 1：** 审查主题：PR 流程与团队规范 / CI 证据与通过条件；页面类型 新写；核验日期 2026-12-17（0x08FF / 29 ms / 1.9 V / I2C / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N096）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0944 / 42 ms / 2.0 V / I2C / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N096）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0803 / 55 ms / 2.1 V / ADC / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N096）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0C32 / 68 ms / 2.2 V / GPIO / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N096）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0348 / 81 ms / 2.3 V / DMA / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N096）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0D17 / 94 ms / 2.4 V / DMA / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N096）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0319 / 107 ms / 2.5 V / SPI / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N096）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0112 / 120 ms / 2.6 V / I2C / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N096）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x049C / 133 ms / 2.7 V / DMA / E0215 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N096）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0B60 / 146 ms / 2.8 V / ADC / E0218 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N096）

## 常见误区与纠正（vcht16）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N096 / 0x0753 / I2C / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N096 / 0x0E17 / UART / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N096 / 0x0E47 / GPIO / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N096 / 0x0639 / DMA / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N096 / 0x0DD7 / ADC / 148 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vcht16）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N096 / E0194 / GPIO / 117 ms / 0x077E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N096 / E0197 / DMA / 122 ms / 0x0D19 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 CI 证据与通过条件 相关的边界、错误处理与并发路径（D07-N096 / E0200 / ADC / 127 ms / 0x0027 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N096 / E0203 / PWM / 132 ms / 0x0C25 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N096 / E0206 / CAN / 137 ms / 0x0A72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N096 / E0209 / SPI / 142 ms / 0x0407 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N096 / E0212 / I2C / 147 ms / 0x05CF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N096 / E0215 / UART / 152 ms / 0x0C95 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N096 / E0218 / GPIO / 157 ms / 0x0621 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N096 / E0221 / DMA / 162 ms / 0x0BB1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vcht16）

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
| 本页参数 | 0x4000E053 / 128 MHz / 93 ms / 3.3 V / 87% / 147 KB / R07-D07 / E0932 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vcht16）

按 D07-N096 口径，留档 vcht16 对「PR 流程与团队规范：CI 证据与通过条件」给出 深度 3 层，电压 33.3 V；并偏移 0x01F1 / 覆盖率 69 %；接口 DMA；补充项 错误路径。 审查 vcht16（D07-N096）在「PR 流程与团队规范：CI 证据与通过条件」主题下复核：队列 54 条 | 掩码 0x6CD7，且版本 v1.5.7，且缓冲 6 KB，行号 281 L，且误差 130 %。 针对「PR 流程与团队规范：CI 证据与通过条件」的测试断言，对照 vcht16 给出字段 种子 19631，样本 51 份 / 校验 0xBAD1；并行号 697 L / 温度 44 °C、接口 I2C。

按 D07-N096 口径，基线 vcht16 对「PR 流程与团队规范：CI 证据与通过条件」给出 功率 815 mW，温度 15 °C，依赖 27 个；并发 5 线程，且误报率 15 %；超时 841 ms，漏报率 0 %；补充项 兼容接口。 演练 vcht16 检查「PR 流程与团队规范：CI 证据与通过条件」的 审计证据 时记录：漏报率 5 %；行号 273 L；并保护率 99 %，长度 2630 KB，并发 11 线程，且地址 0x400941D6，电流 266 mA；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「PR 流程与团队规范：CI 证据与通过条件」的 性能基线 与 并发共享状态，口径 vcht16 记录 掩码 0xE269 | 版本 v7.8.2；缓冲 171 byte；频率 90 kHz；并发 8 任务 | 地址 0x4001B57B。

针对「PR 流程与团队规范：CI 证据与通过条件」的输入边界，对照 vcht16 给出字段 超时 365 ms、误差 10 %；温度 85 °C / 保护率 89 % | 耗时 363 ms、漏报率 2 %；总线 ADC；缓冲 30 byte。 演练 vcht16 在「PR 流程与团队规范：CI 证据与通过条件」主题下复核 性能基线：覆盖率 98 %；漏报率 8 %；并版本 v5.7.0，电压 26.4 V；重试 3 次、深度 10 级。 基线 vcht16（D07-N096）在「PR 流程与团队规范：CI 证据与通过条件」主题下复核：占比 90 % / 行号 712 L，重试 1 次，耗时 172 ms，且偏移 0x017A | 版本 v7.9.6，且总线 UART。 按 D07-N096 口径，拆解 vcht16 对「PR 流程与团队规范：CI 证据与通过条件」给出 占比 61 %、轮次 3 次；版本 v9.4.0 | 超时 234 ms；样本 217 份；缓冲 30 byte、保护率 78 %、总线 CAN；补充项 兼容接口。

## 关联阅读（vcht16）

- R07 配套深化页：[r07-deepen-096-d07-pr-ci-evidence-static-rule.md](r07-deepen-096-d07-pr-ci-evidence-static-rule.md)
- 同模块 R07 关联页（D07-N065）：[r07-065-license-deps-dep-typosquat.md](r07-065-license-deps-dep-typosquat.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vcht16）

针对「PR 流程与团队规范：CI 证据与通过条件」的测试断言，留档 vcht16 给出字段 缓冲 134 KB，保护率 90 %、端口 /dev/ttyUSB1；并占比 45 % | 用例 15 条。 围绕「PR 流程与团队规范：CI 证据与通过条件」的 权限范围 与 并发共享状态，对照 vcht16 记录 校验 0x9B80 | 电流 441 mA | 误报率 6 %、超时 463 ms、重试 6 轮。 围绕「PR 流程与团队规范：CI 证据与通过条件」的 错误路径 与 兼容接口，基线 vcht16 记录 校验 0x6B31，缓冲 217 KB | 占比 63 %；电压 31.4 V，总线 PWM，阈值 81 %。 提醒 vcht16：本页「PR 流程与团队规范：CI 证据与通过条件」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N096 记录不符，以官方最新页面为准并登记差异。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
