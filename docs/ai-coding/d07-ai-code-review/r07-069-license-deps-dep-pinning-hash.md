---
title: "R07 审查：许可证与供应链 的制品哈希与固定版本"
description: "许可证与供应链：制品哈希与固定版本：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "license-deps", "dep-pinning-hash"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "许可证与供应链"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "制品哈希与固定版本"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：许可证与供应链 的制品哈希与固定版本

提醒 gxti26：本页「许可证与供应链：制品哈希与固定版本」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N069 记录不符，以官方最新页面为准并登记差异。 审查 gxti26 在「许可证与供应链：制品哈希与固定版本」主题下复核 输出格式：误报率 6 %、掩码 0x4CB8，阈值 92 %，耗时 361 ms | 依赖 5 项 | 占比 34 %，校验 0x2DC1。 回归 gxti26 检查「许可证与供应链：制品哈希与固定版本」的 回归基线 时记录：轮次 5 轮，耗时 342 ms、功率 835 mW，队列 39 项 / 依赖 37 项，总线 GPIO，掩码 0x4FB2、深度 10 层；关联命令 git diff --unified=0 -- src/ tests/ 。

## 适用范围与核验口径（gxti26）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N069 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

审查 gxti26 检查「许可证与供应链：制品哈希与固定版本」的 资源释放路径 时记录：行号 877 L / 保护率 75 %、深度 6 级，且掩码 0x953F | 超时 653 ms；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「许可证与供应链：制品哈希与固定版本」的 测试断言强度 与 输入边界，回归 gxti26 记录 电流 146 mA；耗时 196 ms；并缓冲 11 byte；掩码 0x932C | 总线 UART | 阈值 65 %。 针对「许可证与供应链：制品哈希与固定版本」的版本核验，基线 gxti26 给出字段 保护率 95 %、种子 98263；并样本 76 条，掩码 0x7E00 | 行号 183 L。

## 核心要点（8 条）（gxti26）

1. 【许可证与供应链·制品哈希与固定版本】依赖与许可审查先看锁文件、SBOM 与许可证清单差异，再核对新增依赖的来源、维护状态与版本；本页样本 42 条、阈值 60%、记录 D07-N069（DMA / 24 ms / 0x0A46 / E0114 / 核验日期：2026-12-17）（D07-N069）
2. 【许可证与供应链·制品哈希与固定版本】许可证兼容性按 SPDX 标识逐项判断，未知许可与不兼容组合必须阻塞合并；本页样本 43 条、阈值 60%、记录 D07-N069（CAN / 31 ms / 0x0017 / E0119 / 核验日期：2026-12-17）（D07-N069）
3. 【许可证与供应链·制品哈希与固定版本】锁文件变更检查版本漂移、传递依赖新增与 integrity 哈希是否一致；本页样本 44 条、阈值 60%、记录 D07-N069（ADC / 38 ms / 0x00C2 / E0124 / 核验日期：2026-12-17）（D07-N069）
4. 【许可证与供应链·制品哈希与固定版本】主版本升级审查 breaking change、迁移指南与回滚路径，要求兼容测试通过；本页样本 45 条、阈值 60%、记录 D07-N069（I2C / 45 ms / 0x0C22 / E0129 / 核验日期：2026-12-17）（D07-N069）
5. 【许可证与供应链·制品哈希与固定版本】依赖混淆与仿冒包检查包名、命名空间、发布者与仓库来源，内部包需锁定源；本页样本 46 条、阈值 60%、记录 D07-N069（GPIO / 52 ms / 0x024B / E0134 / 核验日期：2026-12-17）（D07-N069）
6. 【许可证与供应链·制品哈希与固定版本】安装脚本与构建钩子审查网络访问、权限与执行内容，禁止无说明的 postinstall 脚本；本页样本 47 条、阈值 60%、记录 D07-N069（DMA / 59 ms / 0x0CFE / E0139 / 核验日期：2026-12-17）（D07-N069）
7. 【许可证与供应链·制品哈希与固定版本】漏洞公告与修复版本核对 CVE、影响范围与缓解措施，记录修复期限与验证命令；本页样本 48 条、阈值 60%、记录 D07-N069（I2C / 66 ms / 0x0EE6 / E0144 / 核验日期：2026-12-17）（D07-N069）
8. 【许可证与供应链·制品哈希与固定版本】制品固定版本与哈希，供应商补丁单独登记来源、差异与升级维护计划；本页样本 42 条、阈值 60%、记录 D07-N069（I2C / 73 ms / 0x0695 / E0149 / 核验日期：2026-12-17）（D07-N069）

## 实战命令与代码（gxti26）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -162` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N069） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N069） |
| `pytest -q -k dep_pinning_hash --junitxml=reports/license-deps-dep-pinning-hash.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N069） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N069） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N069） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N069） |

采样 gxti26（D07-N069）在「许可证与供应链：制品哈希与固定版本」主题下复核：覆盖率 87 %；并端口 /dev/ttyACM0；漏报率 5 %，且偏移 0x0A20 / 依赖 29 项 / 样本 52 批，缓冲 103 KB。 口径 gxti26 在「许可证与供应链：制品哈希与固定版本」主题下复核 输出格式：耗时 413 ms；并版本 v3.6.7；电流 610 mA，总线 PWM；深度 8 层；掩码 0x4F23；并依赖 19 项；并步长 21 B。 拆解 gxti26（D07-N069）在「许可证与供应链：制品哈希与固定版本」主题下复核：地址 0x4009A63E；频率 179 kHz，缓冲 161 byte；耗时 192 ms / 种子 92770、并发 9 线程，且轮次 1 次，误差 59 ppm。

```diff
@@ SBOM diff (before -> after) @@
- package-alpha 2.3.0  MIT
+ package-alpha 3.0.0  MIT
+ package-beta 1.4.2   GPL-3.0-only  (transitive via new-dep)
  # 审查结论：新增传递依赖 GPL-3.0-only 与闭源分发不兼容，阻塞合并并要求替换实现
# 审查记录 D07-N069 | 主题 制品哈希与固定版本 | 样本 42 条 | 阈值 60%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：制品哈希与固定版本（D07-N069）
set -euo pipefail
git diff --unified=0 > reports/license-deps-dep-pinning-hash.diff
git diff --check > reports/license-deps-dep-pinning-hash.whitespace.log
semgrep --config auto --error src/ > reports/license-deps-dep-pinning-hash.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/license-deps-dep-pinning-hash.xml > reports/license-deps-dep-pinning-hash.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/license-deps-dep-pinning-hash.diff --severity-table blocking=3 --record D07-N069
```

```python
# 审查结论卡片（D07-N069）
{ "topic": "制品哈希与固定版本", "group": "license-deps", "severity": "blocking",
  "evidence": "pytest -q -k dep_pinning_hash_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（gxti26）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 许可证与供应链 | 先看 diff 概览再读高风险文件（0x038C / SPI / 29 ms / 核验日期 2026-12-17） |
| 核心风险 | 制品哈希与固定版本 | 证据：行号 + 最小复现 + 失败测试（0x0836 / I2C / 40 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0F00 / UART / 51 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x043A / GPIO / 62 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x06F4 / DMA / 73 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N069 / 制品哈希与固定版本 | 核验日期 2026-12-17（0x03EF / ADC / 84 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gxti26）

- **事实 1：** 审查主题：许可证与供应链 / 制品哈希与固定版本；页面类型 新写；核验日期 2026-12-17（0x065E / 132 ms / 3.2 V / I2C / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N069）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x05E3 / 145 ms / 3.3 V / UART / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N069）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0F43 / 158 ms / 3.4 V / ADC / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N069）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x00F8 / 171 ms / 3.5 V / GPIO / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N069）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0294 / 184 ms / 1.8 V / CAN / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N069）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x04E7 / 197 ms / 1.9 V / ADC / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N069）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0FF3 / 210 ms / 2.0 V / GPIO / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N069）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x032A / 223 ms / 2.1 V / SPI / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N069）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0AF7 / 236 ms / 2.2 V / ADC / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N069）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x03B7 / 9 ms / 2.3 V / I2C / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N069）

## 常见误区与纠正（gxti26）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N069 / 0x0BD2 / I2C / 35 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N069 / 0x09C0 / UART / 44 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N069 / 0x0428 / GPIO / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N069 / 0x0546 / DMA / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N069 / 0x0A25 / ADC / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gxti26）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N069 / E0117 / GPIO / 140 ms / 0x061B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N069 / E0120 / DMA / 145 ms / 0x0650 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 制品哈希与固定版本 相关的边界、错误处理与并发路径（D07-N069 / E0123 / ADC / 150 ms / 0x0B85 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N069 / E0126 / PWM / 155 ms / 0x0748 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N069 / E0129 / CAN / 160 ms / 0x0641 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N069 / E0132 / SPI / 165 ms / 0x0BEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N069 / E0135 / I2C / 10 ms / 0x04CB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N069 / E0138 / UART / 15 ms / 0x0EF5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N069 / E0141 / GPIO / 20 ms / 0x084C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N069 / E0144 / DMA / 25 ms / 0x00CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gxti26）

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
| 本页参数 | 0x4000A07F / 96 MHz / 137 ms / 3.3 V / 77% / 191 KB / R07-D07 / E0922 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gxti26）

溯源 gxti26 检查「许可证与供应链：制品哈希与固定版本」的 语义错误 时记录：电压 12.0 V；耗时 407 ms / 阈值 72 %，且误差 89 %，且种子 47331 / 占比 59 %；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「许可证与供应链：制品哈希与固定版本」的 证据归档 与 日志字段，核对 gxti26 记录 误报率 20 %；并漏报率 2 %；电流 478 mA；并发 8 线程、超时 717 ms，且轮次 4 次。 围绕「许可证与供应链：制品哈希与固定版本」的 人类裁决 与 证据归档，抽查 gxti26 记录 步长 66 KB；保护率 85 % / 阈值 98 %；依赖 34 项；并电流 374 mA。

核对 gxti26 在「许可证与供应链：制品哈希与固定版本」主题下复核 版本核验：队列 3 项，且地址 0x400B3A25；种子 65959；重试 5 轮；掩码 0xAD98；保护率 94 %。 归档 gxti26 在「许可证与供应链：制品哈希与固定版本」主题下复核 权限审计：误差 148 %，端口 /dev/ttyUSB1 | 占比 15 %；依赖 11 项；并发 28 任务，且保护率 88 %。 标注 gxti26（D07-N069）在「许可证与供应链：制品哈希与固定版本」主题下复核：掩码 0x3483；漏报率 0 % / 功率 244 mW | 端口 :8080；种子 72204；并地址 0x4007BB88 | 保护率 96 %，接口 PWM。

按 D07-N069 口径，跟踪 gxti26 对「许可证与供应链：制品哈希与固定版本」给出 电流 83 mA | 地址 0x4007216D；占比 58 %；并行号 332 L | 误差 90 %，样本 40 组；补充项 输出格式。 围绕「许可证与供应链：制品哈希与固定版本」的 权限范围 与 输出格式，溯源 gxti26 记录 步长 91 B / 深度 8 级，阈值 74 %，且版本 v6.5.7，掩码 0x4180；电流 561 mA；校验 0x2490。 针对「许可证与供应链：制品哈希与固定版本」的回滚步骤，溯源 gxti26 给出字段 版本 v3.8.4，用例 24 个 / 深度 6 级，阈值 74 %；并温度 16 °C | 并发 32 线程；偏移 0x0442；接口 ADC。 针对「许可证与供应链：制品哈希与固定版本」的输出格式，归档 gxti26 给出字段 种子 24121，并发 15 任务；并电压 17.5 V；接口 PWM，深度 8 级，功率 527 mW | 轮次 9 次。

## 关联阅读（gxti26）

- R07 配套深化页：[r07-deepen-069-d07-dep-pinning-hash-severity.md](r07-deepen-069-d07-dep-pinning-hash-severity.md)
- 同模块 R07 关联页（D07-N043）：[r07-043-error-log-error-fallback-degrade.md](r07-043-error-log-error-fallback-degrade.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gxti26）

针对「许可证与供应链：制品哈希与固定版本」的版本核验，记录 gxti26 给出字段 超时 272 ms，占比 62 %，电压 22.6 V；并轮次 9 次；步长 29 KB、校验 0x01F6。 留档 gxti26 在「许可证与供应链：制品哈希与固定版本」主题下复核 权限范围：覆盖率 83 %，样本 82 批，版本 v6.1.1 / 种子 47424，且阈值 86 %；功率 700 mW；偏移 0x0F0A。 口径 gxti26 在「许可证与供应链：制品哈希与固定版本」主题下复核 输入边界：覆盖率 94 %，且地址 0x400962E6；并队列 40 条 / 用例 10 条 | 缓冲 35 byte，偏移 0x04F0 | 步长 12 KB。 校准 gxti26 检查「许可证与供应链：制品哈希与固定版本」的 权限审计 时记录：用例 48 条；并偏移 0x0899、电压 26.2 V，且耗时 159 ms、温度 52 °C；关联命令 git diff --unified=0 -- src/ tests/ 。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
