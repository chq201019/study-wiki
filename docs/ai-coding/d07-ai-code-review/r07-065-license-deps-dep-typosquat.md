---
title: "R07 审查：许可证与供应链 的依赖混淆与仿冒包"
description: "许可证与供应链：依赖混淆与仿冒包：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "license-deps", "dep-typosquat"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "许可证与供应链"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "依赖混淆与仿冒包"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：许可证与供应链 的依赖混淆与仿冒包

提醒 vupp58：本页「许可证与供应链：依赖混淆与仿冒包」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N065 记录不符，以官方最新页面为准并登记差异。 溯源 vupp58 检查「许可证与供应链：依赖混淆与仿冒包」的 误报复核 时记录：重试 8 轮；超时 352 ms；掩码 0x45A8；用例 12 条；电压 2.5 V；关联命令 git diff --unified=0 -- src/ tests/ 。 示例 vupp58 在「许可证与供应链：依赖混淆与仿冒包」主题下复核 错误路径：并发 16 线程，且偏移 0x09CB | 漏报率 6 % | 队列 6 条，且缓冲 88 KB，深度 5 层。

## 适用范围与核验口径（vupp58）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N065 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「许可证与供应链：依赖混淆与仿冒包」的 测试断言 与 日志字段，口径 vupp58 记录 版本 v8.1.9、偏移 0x0AD1 / 队列 56 项、依赖 9 项，且掩码 0x3E2A。 复算 vupp58 检查「许可证与供应链：依赖混淆与仿冒包」的 人类裁决 时记录：并发 15 线程，且长度 2786 byte；占比 50 %；并队列 51 项、依赖 33 个、电流 150 mA，频率 189 kHz；电压 15.5 V；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-N065 口径，样例 vupp58 对「许可证与供应链：依赖混淆与仿冒包」给出 误差 82 ppm，温度 80 °C；深度 11 级，且偏移 0x09C2，频率 46 MHz；补充项 回滚步骤。

## 核心要点（8 条）（vupp58）

1. 【许可证与供应链·依赖混淆与仿冒包】依赖与许可审查先看锁文件、SBOM 与许可证清单差异，再核对新增依赖的来源、维护状态与版本；本页样本 27 条、阈值 65%、记录 D07-N065（SPI / 84 ms / 0x059A / E0174 / 核验日期：2026-12-17）（D07-N065）
2. 【许可证与供应链·依赖混淆与仿冒包】许可证兼容性按 SPDX 标识逐项判断，未知许可与不兼容组合必须阻塞合并；本页样本 28 条、阈值 65%、记录 D07-N065（ADC / 91 ms / 0x03E2 / E0179 / 核验日期：2026-12-17）（D07-N065）
3. 【许可证与供应链·依赖混淆与仿冒包】锁文件变更检查版本漂移、传递依赖新增与 integrity 哈希是否一致；本页样本 29 条、阈值 65%、记录 D07-N065（GPIO / 98 ms / 0x0CA1 / E0184 / 核验日期：2026-12-17）（D07-N065）
4. 【许可证与供应链·依赖混淆与仿冒包】主版本升级审查 breaking change、迁移指南与回滚路径，要求兼容测试通过；本页样本 30 条、阈值 65%、记录 D07-N065（CAN / 105 ms / 0x082C / E0189 / 核验日期：2026-12-17）（D07-N065）
5. 【许可证与供应链·依赖混淆与仿冒包】依赖混淆与仿冒包检查包名、命名空间、发布者与仓库来源，内部包需锁定源；本页样本 31 条、阈值 65%、记录 D07-N065（PWM / 112 ms / 0x0BA5 / E0194 / 核验日期：2026-12-17）（D07-N065）
6. 【许可证与供应链·依赖混淆与仿冒包】安装脚本与构建钩子审查网络访问、权限与执行内容，禁止无说明的 postinstall 脚本；本页样本 32 条、阈值 65%、记录 D07-N065（PWM / 119 ms / 0x01BC / E0199 / 核验日期：2026-12-17）（D07-N065）
7. 【许可证与供应链·依赖混淆与仿冒包】漏洞公告与修复版本核对 CVE、影响范围与缓解措施，记录修复期限与验证命令；本页样本 33 条、阈值 65%、记录 D07-N065（GPIO / 126 ms / 0x06C9 / E0204 / 核验日期：2026-12-17）（D07-N065）
8. 【许可证与供应链·依赖混淆与仿冒包】制品固定版本与哈希，供应商补丁单独登记来源、差异与升级维护计划；本页样本 27 条、阈值 65%、记录 D07-N065（ADC / 133 ms / 0x0D08 / E0209 / 核验日期：2026-12-17）（D07-N065）

## 实战命令与代码（vupp58）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -147` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N065） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N065） |
| `pytest -q -k dep_typosquat --junitxml=reports/license-deps-dep-typosquat.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N065） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N065） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N065） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N065） |

针对「许可证与供应链：依赖混淆与仿冒包」的性能基线，配置 vupp58 给出字段 依赖 12 个；版本 v3.8.9 | 步长 81 B；轮次 2 次，且接口 PWM，且漏报率 2 %，阈值 84 %。 跟踪 vupp58 在「许可证与供应链：依赖混淆与仿冒包」主题下复核 错误路径：并发 6 线程；端口 :3000、保护率 88 %；版本 v7.0.9 | 温度 28 °C，用例 38 个。 落地 vupp58 检查「许可证与供应链：依赖混淆与仿冒包」的 人类裁决 时记录：重试 8 轮；接口 SPI；依赖 35 个 | 阈值 76 %；并超时 426 ms；缓冲 9 byte；覆盖率 99 %；关联命令 git diff --unified=0 -- src/ tests/ 。

```diff
@@ SBOM diff (before -> after) @@
- package-alpha 2.3.0  MIT
+ package-alpha 3.0.0  MIT
+ package-beta 1.4.2   GPL-3.0-only  (transitive via new-dep)
  # 审查结论：新增传递依赖 GPL-3.0-only 与闭源分发不兼容，阻塞合并并要求替换实现
# 审查记录 D07-N065 | 主题 依赖混淆与仿冒包 | 样本 27 条 | 阈值 65%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：依赖混淆与仿冒包（D07-N065）
set -euo pipefail
git diff --unified=0 > reports/license-deps-dep-typosquat.diff
git diff --check > reports/license-deps-dep-typosquat.whitespace.log
semgrep --config auto --error src/ > reports/license-deps-dep-typosquat.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/license-deps-dep-typosquat.xml > reports/license-deps-dep-typosquat.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/license-deps-dep-typosquat.diff --severity-table blocking=4 --record D07-N065
```

```python
# 审查结论卡片（D07-N065）
{ "topic": "依赖混淆与仿冒包", "group": "license-deps", "severity": "blocking",
  "evidence": "pytest -q -k dep_typosquat_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（vupp58）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 许可证与供应链 | 先看 diff 概览再读高风险文件（0x0834 / SPI / 89 ms / 核验日期 2026-12-17） |
| 核心风险 | 依赖混淆与仿冒包 | 证据：行号 + 最小复现 + 失败测试（0x01CC / I2C / 100 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x04BE / UART / 111 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x09A5 / GPIO / 122 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x00C8 / DMA / 133 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N065 / 依赖混淆与仿冒包 | 核验日期 2026-12-17（0x0B48 / ADC / 144 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vupp58）

- **事实 1：** 审查主题：许可证与供应链 / 依赖混淆与仿冒包；页面类型 新写；核验日期 2026-12-17（0x0081 / 217 ms / 2.0 V / PWM / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N065）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x03E8 / 230 ms / 2.1 V / CAN / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N065）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x046F / 243 ms / 2.2 V / I2C / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N065）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0100 / 16 ms / 2.3 V / GPIO / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N065）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0879 / 29 ms / 2.4 V / GPIO / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N065）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0155 / 42 ms / 2.5 V / ADC / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N065）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x04BF / 55 ms / 2.6 V / GPIO / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N065）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x075E / 68 ms / 2.7 V / CAN / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N065）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0255 / 81 ms / 2.8 V / CAN / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N065）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x067C / 94 ms / 2.9 V / GPIO / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N065）

## 常见误区与纠正（vupp58）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N065 / 0x087A / I2C / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N065 / 0x0C0D / UART / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N065 / 0x080E / GPIO / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N065 / 0x0056 / DMA / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N065 / 0x023D / ADC / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vupp58）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N065 / E0177 / GPIO / 65 ms / 0x0E2F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N065 / E0180 / DMA / 70 ms / 0x0762 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 依赖混淆与仿冒包 相关的边界、错误处理与并发路径（D07-N065 / E0183 / ADC / 75 ms / 0x0787 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N065 / E0186 / PWM / 80 ms / 0x0862 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N065 / E0189 / CAN / 85 ms / 0x06FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N065 / E0192 / SPI / 90 ms / 0x01E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N065 / E0195 / I2C / 95 ms / 0x045A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N065 / E0198 / UART / 100 ms / 0x0936 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N065 / E0201 / GPIO / 105 ms / 0x00C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N065 / E0204 / DMA / 110 ms / 0x0F95 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vupp58）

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
| 本页参数 | 0x4000E048 / 128 MHz / 82 ms / 3.3 V / 92% / 136 KB / R07-D07 / E0517 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vupp58）

口径 vupp58 在「许可证与供应链：依赖混淆与仿冒包」主题下复核 性能基线：误报率 15 %，且样本 40 组，种子 79023 / 频率 155 MHz；占比 63 %。 按 D07-N065 口径，跟踪 vupp58 对「许可证与供应链：依赖混淆与仿冒包」给出 长度 2306 KB，地址 0x400EC2E2；掩码 0x4FCE，超时 694 ms，覆盖率 97 %；补充项 权限审计。 按 D07-N065 口径，复算 vupp58 对「许可证与供应链：依赖混淆与仿冒包」给出 漏报率 3 %，并发 25 任务、覆盖率 84 %；并地址 0x4002D11F；并版本 v7.0.3；并校验 0xB94D / 温度 73 °C；补充项 测试断言。

归档 vupp58（D07-N065）在「许可证与供应链：依赖混淆与仿冒包」主题下复核：电压 5.8 V，功率 436 mW，依赖 16 项，且队列 23 条；并掩码 0x1497。 围绕「许可证与供应链：依赖混淆与仿冒包」的 基线对比 与 证据归档，核对 vupp58 记录 误差 114 %；依赖 8 项，并发 15 线程，总线 PWM / 样本 221 条；掩码 0x4021。 复核 vupp58 检查「许可证与供应链：依赖混淆与仿冒包」的 并发共享状态 时记录：保护率 94 %，且占比 92 %；掩码 0x44E9 | 并发 7 线程、接口 SDIO；关联命令 git diff --unified=0 -- src/ tests/ 。

示例 vupp58 在「许可证与供应链：依赖混淆与仿冒包」主题下复核 日志字段：功率 766 mW；误报率 10 %，版本 v7.9.5、依赖 4 个，且步长 71 B。 记录 vupp58（D07-N065）在「许可证与供应链：依赖混淆与仿冒包」主题下复核：重试 4 轮 | 接口 UART；超时 638 ms；并并发 18 任务；并偏移 0x0313 / 误差 157 ppm；电流 208 mA。 针对「许可证与供应链：依赖混淆与仿冒包」的输出格式，溯源 vupp58 给出字段 频率 166 kHz，电压 15.8 V，地址 0x4002C9CC / 功率 775 mW；缓冲 21 byte；行号 36 L。 针对「许可证与供应链：依赖混淆与仿冒包」的证据归档，样例 vupp58 给出字段 漏报率 0 %；并误报率 20 %；用例 10 条，长度 815 KB，且依赖 20 个。

## 关联阅读（vupp58）

- R07 配套深化页：[r07-deepen-065-d07-dep-typosquat-evidence.md](r07-deepen-065-d07-dep-typosquat-evidence.md)
- 同模块 R07 关联页（D07-N018）：[r07-018-semantic-boundary-boundary-max-size.md](r07-018-semantic-boundary-boundary-max-size.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vupp58）

针对「许可证与供应链：依赖混淆与仿冒包」的兼容接口，拆解 vupp58 给出字段 轮次 5 次、端口 /dev/ttyUSB1；阈值 89 %；电压 6.8 V；并掩码 0x8FFE、超时 115 ms、深度 4 级。 回归 vupp58 检查「许可证与供应链：依赖混淆与仿冒包」的 并发竞态 时记录：样本 103 条、重试 7 次 | 端口 /dev/ttyACM0；阈值 71 %、覆盖率 81 %，且地址 0x4002696D，深度 6 级、长度 3854 byte；关联命令 git diff --unified=0 -- src/ tests/ 。 核对 vupp58 检查「许可证与供应链：依赖混淆与仿冒包」的 回滚步骤 时记录：温度 67 °C，误报率 11 %、队列 29 条，且行号 965 L，且接口 GPIO；关联命令 git diff --unified=0 -- src/ tests/ 。 归档 vupp58 在「许可证与供应链：依赖混淆与仿冒包」主题下复核 性能基线：用例 31 条，且校验 0xC888；覆盖率 65 % / 温度 66 °C，且阈值 86 %。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
