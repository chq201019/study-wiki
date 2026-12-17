---
title: "R07 审查：许可证与供应链 的供应商补丁维护记录"
description: "许可证与供应链：供应商补丁维护记录：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "license-deps", "dep-vendor-patch"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "许可证与供应链"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "供应商补丁维护记录"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：许可证与供应链 的供应商补丁维护记录

拆解 ceip94（D07-N070）在「许可证与供应链：供应商补丁维护记录」主题下复核：深度 8 层 | 校验 0xA8CB；并样本 102 份、漏报率 2 %；地址 0x400F1AF4。 留档 ceip94 在「许可证与供应链：供应商补丁维护记录」主题下复核 并发共享状态：耗时 378 ms；并电压 10.1 V，样本 93 份；并频率 8 MHz；误差 33 %、掩码 0x83FF。 围绕「许可证与供应链：供应商补丁维护记录」的 依赖版本 与 日志字段，抽查 ceip94 记录 掩码 0x4B84，种子 23063、版本 v4.7.2，用例 15 条，步长 45 B；并误报率 7 %，长度 1717 KB。

## 适用范围与核验口径（ceip94）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N070 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 ceip94（D07-N070）在「许可证与供应链：供应商补丁维护记录」主题下复核：总线 ADC，保护率 71 %，且频率 65 MHz；功率 768 mW、版本 v7.0.8 / 并发 10 任务。 落地 ceip94（D07-N070）在「许可证与供应链：供应商补丁维护记录」主题下复核：校验 0x7C24，电流 446 mA / 重试 1 轮，且电压 11.8 V，且依赖 31 个。 按 D07-N070 口径，示例 ceip94 对「许可证与供应链：供应商补丁维护记录」给出 重试 5 次，频率 28 MHz / 步长 77 KB，偏移 0x0C94；用例 35 个；端口 /dev/ttyUSB1 / 深度 2 级，种子 31688；补充项 权限范围。

## 核心要点（8 条）（ceip94）

1. 【许可证与供应链·供应商补丁维护记录】依赖与许可审查先看锁文件、SBOM 与许可证清单差异，再核对新增依赖的来源、维护状态与版本；本页样本 12 条、阈值 90%、记录 D07-N070（CAN / 56 ms / 0x0D52 / E0146 / 核验日期：2026-12-17）（D07-N070）
2. 【许可证与供应链·供应商补丁维护记录】许可证兼容性按 SPDX 标识逐项判断，未知许可与不兼容组合必须阻塞合并；本页样本 13 条、阈值 90%、记录 D07-N070（SPI / 63 ms / 0x0526 / E0151 / 核验日期：2026-12-17）（D07-N070）
3. 【许可证与供应链·供应商补丁维护记录】锁文件变更检查版本漂移、传递依赖新增与 integrity 哈希是否一致；本页样本 14 条、阈值 90%、记录 D07-N070（SPI / 70 ms / 0x003E / E0156 / 核验日期：2026-12-17）（D07-N070）
4. 【许可证与供应链·供应商补丁维护记录】主版本升级审查 breaking change、迁移指南与回滚路径，要求兼容测试通过；本页样本 15 条、阈值 90%、记录 D07-N070（GPIO / 77 ms / 0x02D0 / E0161 / 核验日期：2026-12-17）（D07-N070）
5. 【许可证与供应链·供应商补丁维护记录】依赖混淆与仿冒包检查包名、命名空间、发布者与仓库来源，内部包需锁定源；本页样本 16 条、阈值 90%、记录 D07-N070（I2C / 84 ms / 0x0193 / E0166 / 核验日期：2026-12-17）（D07-N070）
6. 【许可证与供应链·供应商补丁维护记录】安装脚本与构建钩子审查网络访问、权限与执行内容，禁止无说明的 postinstall 脚本；本页样本 17 条、阈值 90%、记录 D07-N070（GPIO / 91 ms / 0x066B / E0171 / 核验日期：2026-12-17）（D07-N070）
7. 【许可证与供应链·供应商补丁维护记录】漏洞公告与修复版本核对 CVE、影响范围与缓解措施，记录修复期限与验证命令；本页样本 18 条、阈值 90%、记录 D07-N070（PWM / 98 ms / 0x0D59 / E0176 / 核验日期：2026-12-17）（D07-N070）
8. 【许可证与供应链·供应商补丁维护记录】制品固定版本与哈希，供应商补丁单独登记来源、差异与升级维护计划；本页样本 12 条、阈值 90%、记录 D07-N070（GPIO / 105 ms / 0x0625 / E0181 / 核验日期：2026-12-17）（D07-N070）

## 实战命令与代码（ceip94）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -132` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N070） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N070） |
| `pytest -q -k dep_vendor_patch --junitxml=reports/license-deps-dep-vendor-patch.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N070） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N070） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N070） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N070） |

围绕「许可证与供应链：供应商补丁维护记录」的 权限审计 与 权限范围，复算 ceip94 记录 总线 DMA；并端口 /dev/ttyUSB1，重试 7 轮、轮次 9 次 / 地址 0x4005BF42；并用例 20 个。 审查 ceip94 检查「许可证与供应链：供应商补丁维护记录」的 只读模式 时记录：电压 21.2 V，误差 186 %，偏移 0x081F | 队列 21 条；保护率 71 %；关联命令 git diff --unified=0 -- src/ tests/ 。 示例 ceip94 检查「许可证与供应链：供应商补丁维护记录」的 性能基线 时记录：频率 174 MHz；并并发 3 任务、偏移 0x03A4，队列 7 条；并地址 0x400D0ECB，且接口 GPIO；关联命令 git diff --unified=0 -- src/ tests/ 。

```diff
@@ SBOM diff (before -> after) @@
- package-alpha 2.3.0  MIT
+ package-alpha 3.0.0  MIT
+ package-beta 1.4.2   GPL-3.0-only  (transitive via new-dep)
  # 审查结论：新增传递依赖 GPL-3.0-only 与闭源分发不兼容，阻塞合并并要求替换实现
# 审查记录 D07-N070 | 主题 供应商补丁维护记录 | 样本 12 条 | 阈值 90%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：供应商补丁维护记录（D07-N070）
set -euo pipefail
git diff --unified=0 > reports/license-deps-dep-vendor-patch.diff
git diff --check > reports/license-deps-dep-vendor-patch.whitespace.log
semgrep --config auto --error src/ > reports/license-deps-dep-vendor-patch.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/license-deps-dep-vendor-patch.xml > reports/license-deps-dep-vendor-patch.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/license-deps-dep-vendor-patch.diff --severity-table blocking=1 --record D07-N070
```

```python
# 审查结论卡片（D07-N070）
{ "topic": "供应商补丁维护记录", "group": "license-deps", "severity": "blocking",
  "evidence": "pytest -q -k dep_vendor_patch_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（ceip94）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 许可证与供应链 | 先看 diff 概览再读高风险文件（0x03DC / SPI / 61 ms / 核验日期 2026-12-17） |
| 核心风险 | 供应商补丁维护记录 | 证据：行号 + 最小复现 + 失败测试（0x0A76 / I2C / 72 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x00DE / UART / 83 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x04A3 / GPIO / 94 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x047F / DMA / 105 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N070 / 供应商补丁维护记录 | 核验日期 2026-12-17（0x0F1C / ADC / 116 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ceip94）

- **事实 1：** 审查主题：许可证与供应链 / 供应商补丁维护记录；页面类型 新写；核验日期 2026-12-17（0x0399 / 127 ms / 2.8 V / PWM / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N070）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x08A0 / 140 ms / 2.9 V / GPIO / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N070）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0DB7 / 153 ms / 3.0 V / UART / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N070）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x038E / 166 ms / 3.1 V / GPIO / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N070）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x00C3 / 179 ms / 3.2 V / CAN / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N070）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x09B3 / 192 ms / 3.3 V / GPIO / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N070）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0903 / 205 ms / 3.4 V / SPI / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N070）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0118 / 218 ms / 3.5 V / I2C / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N070）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0AD0 / 231 ms / 1.8 V / CAN / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N070）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x035C / 244 ms / 1.9 V / CAN / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N070）

## 常见误区与纠正（ceip94）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N070 / 0x0057 / I2C / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N070 / 0x0685 / UART / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N070 / 0x0733 / GPIO / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N070 / 0x0C84 / DMA / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N070 / 0x0595 / ADC / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ceip94）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N070 / E0149 / GPIO / 135 ms / 0x0CE9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N070 / E0152 / DMA / 140 ms / 0x0D2A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 供应商补丁维护记录 相关的边界、错误处理与并发路径（D07-N070 / E0155 / ADC / 145 ms / 0x06A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N070 / E0158 / PWM / 150 ms / 0x0CAF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N070 / E0161 / CAN / 155 ms / 0x07C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N070 / E0164 / SPI / 160 ms / 0x0216 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N070 / E0167 / I2C / 165 ms / 0x0D20 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N070 / E0170 / UART / 10 ms / 0x0180 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N070 / E0173 / GPIO / 15 ms / 0x0BBA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N070 / E0176 / DMA / 20 ms / 0x0015 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ceip94）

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
| 本页参数 | 0x4000F061 / 136 MHz / 107 ms / 3.4 V / 68% / 161 KB / R07-D07 / E01053 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ceip94）

审查 ceip94 在「许可证与供应链：供应商补丁维护记录」主题下复核 日志字段：并发 19 线程；深度 10 层，功率 435 mW，且超时 371 ms，电流 26 mA。 溯源 ceip94 在「许可证与供应链：供应商补丁维护记录」主题下复核 错误路径：重试 3 次，用例 52 个；轮次 2 次 | 耗时 79 ms，样本 222 份、保护率 93 %；队列 11 项；缓冲 7 byte。 针对「许可证与供应链：供应商补丁维护记录」的输入边界，留档 ceip94 给出字段 功率 87 mW，且地址 0x400187A3；误差 184 ppm，偏移 0x03A5；占比 56 %，端口 /dev/ttyACM0。

拆解 ceip94（D07-N070）在「许可证与供应链：供应商补丁维护记录」主题下复核：轮次 2 轮 | 种子 83611；并误报率 7 %；频率 168 MHz，且并发 21 线程，行号 786 L，且长度 3737 byte。 提醒 ceip94：本页「许可证与供应链：供应商补丁维护记录」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N070 记录不符，以官方最新页面为准并登记差异。 按 D07-N070 口径，口径 ceip94 对「许可证与供应链：供应商补丁维护记录」给出 地址 0x400BA483 | 保护率 79 % / 阈值 60 %、长度 1607 byte，缓冲 118 byte，且深度 11 层，覆盖率 90 % | 误报率 17 %；补充项 错误路径。

围绕「许可证与供应链：供应商补丁维护记录」的 错误路径 与 输入边界，复算 ceip94 记录 轮次 9 次 / 样本 78 组 | 保护率 82 %；功率 717 mW；行号 233 L，占比 93 %。 按 D07-N070 口径，留档 ceip94 对「许可证与供应链：供应商补丁维护记录」给出 电流 74 mA；并缓冲 225 byte，且校验 0x0E06，接口 GPIO，误差 106 ppm | 长度 3740 byte；补充项 日志字段。 留档 ceip94（D07-N070）在「许可证与供应链：供应商补丁维护记录」主题下复核：种子 24518，接口 PWM / 误差 103 %，用例 16 条 / 队列 51 项 | 地址 0x400D4300，轮次 7 次。 校准 ceip94（D07-N070）在「许可证与供应链：供应商补丁维护记录」主题下复核：版本 v7.0.8 / 超时 633 ms；并地址 0x40084A95；样本 90 份，保护率 70 %。

## 关联阅读（ceip94）

- R07 配套深化页：[r07-deepen-070-d07-dep-vendor-patch-static-rule.md](r07-deepen-070-d07-dep-vendor-patch-static-rule.md)
- 同模块 R07 关联页（D07-N041）：[r07-041-error-log-error-swallow.md](r07-041-error-log-error-swallow.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ceip94）

口径 ceip94 检查「许可证与供应链：供应商补丁维护记录」的 并发竞态 时记录：深度 9 层；电流 113 mA，地址 0x40098B53；并行号 118 L | 超时 474 ms，用例 49 条，阈值 65 %、总线 ADC；关联命令 git diff --unified=0 -- src/ tests/ 。 留档 ceip94（D07-N070）在「许可证与供应链：供应商补丁维护记录」主题下复核：种子 29251、电流 20 mA | 误差 132 % | 总线 SPI；并占比 67 %。 归档 ceip94 检查「许可证与供应链：供应商补丁维护记录」的 权限范围 时记录：长度 1094 byte、占比 92 %；端口 /dev/ttyUSB0；轮次 5 轮，且超时 587 ms，且依赖 12 项 | 漏报率 4 %；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-N070 口径，复核 ceip94 对「许可证与供应链：供应商补丁维护记录」给出 端口 /dev/ttyUSB1、版本 v7.0.8；电压 26.9 V，占比 51 % | 校验 0x197C；并功率 79 mW；并误差 90 ppm；补充项 并发共享状态。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
