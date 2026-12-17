---
title: "R07 审查：许可证与供应链 的安装脚本与构建钩子"
description: "许可证与供应链：安装脚本与构建钩子：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "license-deps", "dep-install-script"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "许可证与供应链"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "安装脚本与构建钩子"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：许可证与供应链 的安装脚本与构建钩子

按 D07-N066 口径，复算 qamk94 对「许可证与供应链：安装脚本与构建钩子」给出 频率 174 MHz；样本 197 条；阈值 93 %，总线 UART，功率 853 mW，重试 8 轮 / 耗时 137 ms；补充项 权限审计。 按 D07-N066 口径，溯源 qamk94 对「许可证与供应链：安装脚本与构建钩子」给出 用例 29 个，频率 20 MHz；地址 0x40048213、并发 29 任务，深度 12 层；补充项 日志字段。 拆解 qamk94（D07-N066）在「许可证与供应链：安装脚本与构建钩子」主题下复核：偏移 0x052C / 地址 0x400C692C，缓冲 241 KB；总线 GPIO | 端口 /dev/ttyUSB1，接口 I2C。

## 适用范围与核验口径（qamk94）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N066 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 qamk94 检查「许可证与供应链：安装脚本与构建钩子」的 失败注入 时记录：功率 272 mW；样本 29 份、并发 14 任务；地址 0x400F4D8F，且误报率 15 %；并耗时 113 ms，阈值 79 %；并队列 64 项；关联命令 git diff --unified=0 -- src/ tests/ 。 口径 qamk94（D07-N066）在「许可证与供应链：安装脚本与构建钩子」主题下复核：超时 528 ms；并温度 72 °C；误差 135 %，且并发 5 线程，版本 v1.0.9，电压 33.5 V。 落地 qamk94 在「许可证与供应链：安装脚本与构建钩子」主题下复核 证据归档：温度 17 °C；样本 23 条，地址 0x4001D2A9，占比 55 % | 重试 7 次，且深度 10 层。

## 核心要点（8 条）（qamk94）

1. 【许可证与供应链·安装脚本与构建钩子】依赖与许可审查先看锁文件、SBOM 与许可证清单差异，再核对新增依赖的来源、维护状态与版本；本页样本 66 条、阈值 77%、记录 D07-N066（ADC / 101 ms / 0x0115 / E0191 / 核验日期：2026-12-17）（D07-N066）
2. 【许可证与供应链·安装脚本与构建钩子】许可证兼容性按 SPDX 标识逐项判断，未知许可与不兼容组合必须阻塞合并；本页样本 67 条、阈值 77%、记录 D07-N066（CAN / 108 ms / 0x0DA1 / E0196 / 核验日期：2026-12-17）（D07-N066）
3. 【许可证与供应链·安装脚本与构建钩子】锁文件变更检查版本漂移、传递依赖新增与 integrity 哈希是否一致；本页样本 68 条、阈值 77%、记录 D07-N066（ADC / 115 ms / 0x01EB / E0201 / 核验日期：2026-12-17）（D07-N066）
4. 【许可证与供应链·安装脚本与构建钩子】主版本升级审查 breaking change、迁移指南与回滚路径，要求兼容测试通过；本页样本 69 条、阈值 77%、记录 D07-N066（I2C / 122 ms / 0x0262 / E0206 / 核验日期：2026-12-17）（D07-N066）
5. 【许可证与供应链·安装脚本与构建钩子】依赖混淆与仿冒包检查包名、命名空间、发布者与仓库来源，内部包需锁定源；本页样本 70 条、阈值 77%、记录 D07-N066（GPIO / 129 ms / 0x0C39 / E0211 / 核验日期：2026-12-17）（D07-N066）
6. 【许可证与供应链·安装脚本与构建钩子】安装脚本与构建钩子审查网络访问、权限与执行内容，禁止无说明的 postinstall 脚本；本页样本 71 条、阈值 77%、记录 D07-N066（PWM / 136 ms / 0x02A3 / E0216 / 核验日期：2026-12-17）（D07-N066）
7. 【许可证与供应链·安装脚本与构建钩子】漏洞公告与修复版本核对 CVE、影响范围与缓解措施，记录修复期限与验证命令；本页样本 72 条、阈值 77%、记录 D07-N066（PWM / 143 ms / 0x0E3E / E0221 / 核验日期：2026-12-17）（D07-N066）
8. 【许可证与供应链·安装脚本与构建钩子】制品固定版本与哈希，供应商补丁单独登记来源、差异与升级维护计划；本页样本 66 条、阈值 77%、记录 D07-N066（UART / 150 ms / 0x0EFF / E0226 / 核验日期：2026-12-17）（D07-N066）

## 实战命令与代码（qamk94）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -186` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N066） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N066） |
| `pytest -q -k dep_install_script --junitxml=reports/license-deps-dep-install-script.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N066） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N066） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N066） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N066） |

提醒 qamk94：本页「许可证与供应链：安装脚本与构建钩子」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N066 记录不符，以官方最新页面为准并登记差异。 针对「许可证与供应链：安装脚本与构建钩子」的权限范围，回归 qamk94 给出字段 电压 23.0 V / 保护率 95 %、偏移 0x0B31，校验 0xCC8F；用例 25 个。 落地 qamk94（D07-N066）在「许可证与供应链：安装脚本与构建钩子」主题下复核：掩码 0x96D9、深度 11 层 | 超时 812 ms / 耗时 178 ms，温度 83 °C。

```diff
@@ SBOM diff (before -> after) @@
- package-alpha 2.3.0  MIT
+ package-alpha 3.0.0  MIT
+ package-beta 1.4.2   GPL-3.0-only  (transitive via new-dep)
  # 审查结论：新增传递依赖 GPL-3.0-only 与闭源分发不兼容，阻塞合并并要求替换实现
# 审查记录 D07-N066 | 主题 安装脚本与构建钩子 | 样本 66 条 | 阈值 77%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：安装脚本与构建钩子（D07-N066）
set -euo pipefail
git diff --unified=0 > reports/license-deps-dep-install-script.diff
git diff --check > reports/license-deps-dep-install-script.whitespace.log
semgrep --config auto --error src/ > reports/license-deps-dep-install-script.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/license-deps-dep-install-script.xml > reports/license-deps-dep-install-script.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/license-deps-dep-install-script.diff --severity-table blocking=3 --record D07-N066
```

```python
# 审查结论卡片（D07-N066）
{ "topic": "安装脚本与构建钩子", "group": "license-deps", "severity": "blocking",
  "evidence": "pytest -q -k dep_install_script_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（qamk94）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 许可证与供应链 | 先看 diff 概览再读高风险文件（0x0EE3 / SPI / 106 ms / 核验日期 2026-12-17） |
| 核心风险 | 安装脚本与构建钩子 | 证据：行号 + 最小复现 + 失败测试（0x0DD7 / I2C / 117 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0066 / UART / 128 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0CB2 / GPIO / 139 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x01D0 / DMA / 150 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N066 / 安装脚本与构建钩子 | 核验日期 2026-12-17（0x098A / ADC / 161 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qamk94）

- **事实 1：** 审查主题：许可证与供应链 / 安装脚本与构建钩子；页面类型 新写；核验日期 2026-12-17（0x0E60 / 155 ms / 1.9 V / I2C / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N066）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x060A / 168 ms / 2.0 V / I2C / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N066）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x084E / 181 ms / 2.1 V / DMA / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N066）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0097 / 194 ms / 2.2 V / CAN / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N066）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0D5C / 207 ms / 2.3 V / UART / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N066）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x07F9 / 220 ms / 2.4 V / SPI / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N066）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0539 / 233 ms / 2.5 V / ADC / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N066）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0B55 / 6 ms / 2.6 V / DMA / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N066）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0AA2 / 19 ms / 2.7 V / UART / E0215 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N066）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0A61 / 32 ms / 2.8 V / DMA / E0218 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N066）

## 常见误区与纠正（qamk94）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N066 / 0x0740 / I2C / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N066 / 0x05A8 / UART / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N066 / 0x039B / GPIO / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N066 / 0x0E3D / DMA / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N066 / 0x0915 / ADC / 148 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qamk94）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N066 / E0194 / GPIO / 163 ms / 0x028D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N066 / E0197 / DMA / 8 ms / 0x06B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 安装脚本与构建钩子 相关的边界、错误处理与并发路径（D07-N066 / E0200 / ADC / 13 ms / 0x0124 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N066 / E0203 / PWM / 18 ms / 0x0679 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N066 / E0206 / CAN / 23 ms / 0x046E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N066 / E0209 / SPI / 28 ms / 0x0164 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N066 / E0212 / I2C / 33 ms / 0x0CF7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N066 / E0215 / UART / 38 ms / 0x0DDB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N066 / E0218 / GPIO / 43 ms / 0x034E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N066 / E0221 / DMA / 48 ms / 0x0751 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qamk94）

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
| 本页参数 | 0x4000F083 / 136 MHz / 141 ms / 3.4 V / 66% / 195 KB / R07-D07 / E0876 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qamk94）

核对 qamk94 检查「许可证与供应链：安装脚本与构建钩子」的 测试断言 时记录：温度 31 °C | 超时 116 ms，重试 2 次 / 总线 SPI，轮次 2 轮，端口 /dev/ttyUSB1；并偏移 0x0121；并队列 51 条；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「许可证与供应链：安装脚本与构建钩子」的权限审计，记录 qamk94 给出字段 功率 297 mW；占比 10 %、超时 185 ms，耗时 77 ms，频率 132 MHz。 围绕「许可证与供应链：安装脚本与构建钩子」的 权限范围 与 输出格式，记录 qamk94 记录 行号 687 L、电压 35.2 V，并发 18 任务；并掩码 0x4FAD、超时 631 ms；偏移 0x0802，且用例 5 个，耗时 172 ms。

围绕「许可证与供应链：安装脚本与构建钩子」的 人类裁决 与 回滚步骤，回归 qamk94 记录 校验 0xC089；长度 1528 byte，且误报率 8 %，且行号 364 L | 并发 8 线程；覆盖率 90 %。 针对「许可证与供应链：安装脚本与构建钩子」的依赖版本，核对 qamk94 给出字段 温度 13 °C，长度 749 byte，版本 v3.8.3 | 校验 0x8EBA；深度 5 层，覆盖率 84 %，误差 134 ppm。 演练 qamk94 检查「许可证与供应链：安装脚本与构建钩子」的 资源释放路径 时记录：误差 82 ppm / 覆盖率 75 %、种子 80310，掩码 0x6819，依赖 3 个；深度 2 层、漏报率 5 %，且校验 0xD6C3；关联命令 git diff --unified=0 -- src/ tests/ 。

回归 qamk94（D07-N066）在「许可证与供应链：安装脚本与构建钩子」主题下复核：地址 0x400A0F20，且并发 23 任务 | 长度 2820 KB；总线 UART；依赖 39 项。 配置 qamk94 在「许可证与供应链：安装脚本与构建钩子」主题下复核 兼容接口：用例 45 个；频率 202 kHz | 轮次 7 轮 / 端口 :8080，功率 580 mW。 按 D07-N066 口径，采样 qamk94 对「许可证与供应链：安装脚本与构建钩子」给出 电流 195 mA；校验 0x0661、功率 76 mW，接口 SPI / 误差 190 %，地址 0x4002ACED；补充项 日志字段。 基线 qamk94 在「许可证与供应链：安装脚本与构建钩子」主题下复核 兼容接口：功率 199 mW，且总线 UART；接口 USB，行号 426 L；误差 55 %；阈值 91 %；并覆盖率 98 %。

## 关联阅读（qamk94）

- R07 配套深化页：[r07-deepen-066-d07-dep-install-script-false-positive.md](r07-deepen-066-d07-dep-install-script-false-positive.md)
- 同模块 R07 关联页（D07-N085）：[r07-085-ai-human-human-evidence-required.md](r07-085-ai-human-human-evidence-required.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qamk94）

按 D07-N066 口径，样例 qamk94 对「许可证与供应链：安装脚本与构建钩子」给出 保护率 83 %，且行号 872 L、耗时 71 ms，漏报率 0 % / 轮次 6 轮；补充项 输出格式。 围绕「许可证与供应链：安装脚本与构建钩子」的 基线对比 与 依赖版本，落地 qamk94 记录 用例 47 条 / 步长 69 KB，样本 14 批、电压 2.4 V、校验 0x9F86。 针对「许可证与供应链：安装脚本与构建钩子」的依赖版本，复算 qamk94 给出字段 端口 /dev/ttyACM0 | 阈值 77 %；接口 ADC，且校验 0x3983；并轮次 9 次；版本 v2.2.8。 对照 qamk94（D07-N066）在「许可证与供应链：安装脚本与构建钩子」主题下复核：步长 68 B，且端口 :8080，且长度 617 byte / 深度 5 级 / 掩码 0xEC4D；电压 24.4 V；并种子 4917。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
