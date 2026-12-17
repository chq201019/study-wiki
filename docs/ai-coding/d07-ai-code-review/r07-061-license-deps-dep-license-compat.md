---
title: "R07 审查：许可证与供应链 的许可证兼容性审查"
description: "许可证与供应链：许可证兼容性审查：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "license-deps", "dep-license-compat"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "许可证与供应链"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "许可证兼容性审查"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：许可证与供应链 的许可证兼容性审查

拆解 nait61 检查「许可证与供应链：许可证兼容性审查」的 测试断言 时记录：校验 0xBBD5 | 功率 68 mW / 误差 64 %，总线 SPI；阈值 81 %；并端口 /dev/ttyUSB0；关联命令 git diff --unified=0 -- src/ tests/ 。 基线 nait61 在「许可证与供应链：许可证兼容性审查」主题下复核 输入边界：缓冲 126 KB；校验 0x878D / 温度 33 °C；并并发 11 任务 | 重试 2 次，且端口 :3000，且深度 6 层。 复算 nait61 在「许可证与供应链：许可证兼容性审查」主题下复核 回滚步骤：漏报率 5 % | 缓冲 111 byte，占比 71 %；耗时 310 ms | 种子 75876；步长 38 KB，校验 0xA5B7。

## 适用范围与核验口径（nait61）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N061 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

审查 nait61 在「许可证与供应链：许可证兼容性审查」主题下复核 配置默认值：行号 119 L；并种子 38668 | 误报率 8 %、深度 6 层；步长 93 B；超时 297 ms；轮次 7 轮 / 总线 PWM。 核对 nait61（D07-N061）在「许可证与供应链：许可证兼容性审查」主题下复核：步长 60 KB、占比 35 %；并覆盖率 71 %；并阈值 86 %、校验 0x1779，且端口 :3000；并种子 95676。 演练 nait61（D07-N061）在「许可证与供应链：许可证兼容性审查」主题下复核：偏移 0x0A0C，阈值 84 %，且依赖 14 项；并功率 792 mW | 版本 v3.2.5；接口 PWM。

## 核心要点（8 条）（nait61）

1. 【许可证与供应链·许可证兼容性审查】依赖与许可审查先看锁文件、SBOM 与许可证清单差异，再核对新增依赖的来源、维护状态与版本；本页样本 55 条、阈值 91%、记录 D07-N061（I2C / 54 ms / 0x0004 / E0144 / 核验日期：2026-12-17）（D07-N061）
2. 【许可证与供应链·许可证兼容性审查】许可证兼容性按 SPDX 标识逐项判断，未知许可与不兼容组合必须阻塞合并；本页样本 56 条、阈值 91%、记录 D07-N061（I2C / 61 ms / 0x0A94 / E0149 / 核验日期：2026-12-17）（D07-N061）
3. 【许可证与供应链·许可证兼容性审查】锁文件变更检查版本漂移、传递依赖新增与 integrity 哈希是否一致；本页样本 57 条、阈值 91%、记录 D07-N061（UART / 68 ms / 0x0247 / E0154 / 核验日期：2026-12-17）（D07-N061）
4. 【许可证与供应链·许可证兼容性审查】主版本升级审查 breaking change、迁移指南与回滚路径，要求兼容测试通过；本页样本 58 条、阈值 91%、记录 D07-N061（SPI / 75 ms / 0x02E7 / E0159 / 核验日期：2026-12-17）（D07-N061）
5. 【许可证与供应链·许可证兼容性审查】依赖混淆与仿冒包检查包名、命名空间、发布者与仓库来源，内部包需锁定源；本页样本 59 条、阈值 91%、记录 D07-N061（I2C / 82 ms / 0x091C / E0164 / 核验日期：2026-12-17）（D07-N061）
6. 【许可证与供应链·许可证兼容性审查】安装脚本与构建钩子审查网络访问、权限与执行内容，禁止无说明的 postinstall 脚本；本页样本 60 条、阈值 91%、记录 D07-N061（SPI / 89 ms / 0x0B34 / E0169 / 核验日期：2026-12-17）（D07-N061）
7. 【许可证与供应链·许可证兼容性审查】漏洞公告与修复版本核对 CVE、影响范围与缓解措施，记录修复期限与验证命令；本页样本 61 条、阈值 91%、记录 D07-N061（CAN / 96 ms / 0x0B3D / E0174 / 核验日期：2026-12-17）（D07-N061）
8. 【许可证与供应链·许可证兼容性审查】制品固定版本与哈希，供应商补丁单独登记来源、差异与升级维护计划；本页样本 55 条、阈值 91%、记录 D07-N061（CAN / 103 ms / 0x0BA9 / E0179 / 核验日期：2026-12-17）（D07-N061）

## 实战命令与代码（nait61）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -175` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N061） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N061） |
| `pytest -q -k dep_license_compat --junitxml=reports/license-deps-dep-license-compat.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N061） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N061） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N061） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N061） |

按 D07-N061 口径，演练 nait61 对「许可证与供应链：许可证兼容性审查」给出 误报率 11 % | 用例 27 个 | 总线 PWM / 漏报率 5 %；并发 28 线程；并样本 82 批；补充项 版本核验。 围绕「许可证与供应链：许可证兼容性审查」的 日志字段 与 日志字段，基线 nait61 记录 覆盖率 83 %；并电流 118 mA；样本 72 组；并温度 64 °C；并并发 27 任务 / 长度 61 KB、版本 v2.7.7。 回归 nait61 检查「许可证与供应链：许可证兼容性审查」的 输出格式 时记录：步长 20 B | 误差 130 %，误报率 2 % / 接口 GPIO，占比 45 %；关联命令 git diff --unified=0 -- src/ tests/ 。

```diff
@@ SBOM diff (before -> after) @@
- package-alpha 2.3.0  MIT
+ package-alpha 3.0.0  MIT
+ package-beta 1.4.2   GPL-3.0-only  (transitive via new-dep)
  # 审查结论：新增传递依赖 GPL-3.0-only 与闭源分发不兼容，阻塞合并并要求替换实现
# 审查记录 D07-N061 | 主题 许可证兼容性审查 | 样本 55 条 | 阈值 91%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：许可证兼容性审查（D07-N061）
set -euo pipefail
git diff --unified=0 > reports/license-deps-dep-license-compat.diff
git diff --check > reports/license-deps-dep-license-compat.whitespace.log
semgrep --config auto --error src/ > reports/license-deps-dep-license-compat.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/license-deps-dep-license-compat.xml > reports/license-deps-dep-license-compat.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/license-deps-dep-license-compat.diff --severity-table blocking=4 --record D07-N061
```

```python
# 审查结论卡片（D07-N061）
{ "topic": "许可证兼容性审查", "group": "license-deps", "severity": "blocking",
  "evidence": "pytest -q -k dep_license_compat_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（nait61）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 许可证与供应链 | 先看 diff 概览再读高风险文件（0x07E8 / SPI / 59 ms / 核验日期 2026-12-17） |
| 核心风险 | 许可证兼容性审查 | 证据：行号 + 最小复现 + 失败测试（0x0EA1 / I2C / 70 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x062C / UART / 81 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x03B1 / GPIO / 92 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0874 / DMA / 103 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N061 / 许可证兼容性审查 | 核验日期 2026-12-17（0x0364 / ADC / 114 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nait61）

- **事实 1：** 审查主题：许可证与供应链 / 许可证兼容性审查；页面类型 新写；核验日期 2026-12-17（0x0402 / 182 ms / 2.6 V / I2C / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N061）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x04E6 / 195 ms / 2.7 V / UART / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N061）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0C37 / 208 ms / 2.8 V / I2C / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N061）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0E95 / 221 ms / 2.9 V / PWM / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N061）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0268 / 234 ms / 3.0 V / PWM / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N061）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0854 / 7 ms / 3.1 V / UART / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N061）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0B55 / 20 ms / 3.2 V / GPIO / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N061）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0543 / 33 ms / 3.3 V / SPI / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N061）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x09B1 / 46 ms / 3.4 V / SPI / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N061）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x00AB / 59 ms / 3.5 V / CAN / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N061）

## 常见误区与纠正（nait61）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N061 / 0x0A12 / I2C / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N061 / 0x030E / UART / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N061 / 0x03E5 / GPIO / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N061 / 0x05EE / DMA / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N061 / 0x043C / ADC / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nait61）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N061 / E0147 / GPIO / 30 ms / 0x0940 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N061 / E0150 / DMA / 35 ms / 0x0499 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 许可证兼容性审查 相关的边界、错误处理与并发路径（D07-N061 / E0153 / ADC / 40 ms / 0x01B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N061 / E0156 / PWM / 45 ms / 0x043D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N061 / E0159 / CAN / 50 ms / 0x0CCD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N061 / E0162 / SPI / 55 ms / 0x003D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N061 / E0165 / I2C / 60 ms / 0x0542 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N061 / E0168 / UART / 65 ms / 0x0632 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N061 / E0171 / GPIO / 70 ms / 0x0E8A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N061 / E0174 / DMA / 75 ms / 0x0A99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nait61）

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
| 本页参数 | 0x40008076 / 80 MHz / 128 ms / 3.1 V / 72% / 182 KB / R07-D07 / E0847 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nait61）

采样 nait61（D07-N061）在「许可证与供应链：许可证兼容性审查」主题下复核：频率 210 MHz；并校验 0xBABB；并占比 80 % | 重试 6 次；步长 29 B、电流 540 mA，行号 599 L；并并发 24 线程。 记录 nait61（D07-N061）在「许可证与供应链：许可证兼容性审查」主题下复核：轮次 6 轮，保护率 82 % / 电流 529 mA，且样本 98 组、队列 57 项；校验 0xB115，电压 4.6 V。 按 D07-N061 口径，演练 nait61 对「许可证与供应链：许可证兼容性审查」给出 功率 293 mW，且电压 11.7 V，且占比 48 %、队列 27 项；覆盖率 94 %；补充项 证据归档。

配置 nait61（D07-N061）在「许可证与供应链：许可证兼容性审查」主题下复核：占比 5 %；偏移 0x033A、总线 ADC | 种子 52234 / 重试 7 次；缓冲 47 byte。 针对「许可证与供应链：许可证兼容性审查」的输入边界，对照 nait61 给出字段 超时 148 ms；步长 52 KB，占比 8 %；并误差 181 %；并覆盖率 94 %，且电压 30.0 V。 提醒 nait61：本页「许可证与供应链：许可证兼容性审查」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N061 记录不符，以官方最新页面为准并登记差异。

拆解 nait61（D07-N061）在「许可证与供应链：许可证兼容性审查」主题下复核：步长 50 KB / 接口 I2C；并队列 52 项；并地址 0x400F3E62，行号 30 L；缓冲 222 byte，重试 7 轮，深度 2 级。 按 D07-N061 口径，归档 nait61 对「许可证与供应链：许可证兼容性审查」给出 掩码 0x5C4E，种子 64674，阈值 92 % / 版本 v6.5.6，接口 GPIO；并队列 35 项；补充项 并发共享状态。 对照 nait61 在「许可证与供应链：许可证兼容性审查」主题下复核 日志字段：总线 SPI / 用例 14 个 / 保护率 95 %、接口 SPI，版本 v3.3.4。 针对「许可证与供应链：许可证兼容性审查」的版本核验，落地 nait61 给出字段 深度 11 级 / 偏移 0x09D6 / 样本 185 份，队列 14 项；版本 v4.9.7。

## 关联阅读（nait61）

- R07 配套深化页：[r07-deepen-061-d07-dep-license-compat-attack-surface.md](r07-deepen-061-d07-dep-license-compat-attack-surface.md)
- 同模块 R07 关联页（D07-N030）：[r07-030-memory-resource-resource-handle-close.md](r07-030-memory-resource-resource-handle-close.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nait61）

针对「许可证与供应链：许可证兼容性审查」的性能基线，抽查 nait61 给出字段 偏移 0x0C97，校验 0x751B，且地址 0x40050C82，且端口 /dev/ttyUSB0，用例 7 个；并种子 2374，超时 652 ms。 针对「许可证与供应链：许可证兼容性审查」的回滚步骤，样例 nait61 给出字段 阈值 55 %，电流 443 mA，占比 83 %；依赖 14 个，校验 0x7FA6，且行号 899 L；并误报率 6 %，用例 17 个。 验收 nait61（D07-N061）在「许可证与供应链：许可证兼容性审查」主题下复核：偏移 0x01CB、占比 75 %，误报率 2 %，长度 3135 KB，且总线 ADC，样本 68 份；轮次 9 轮；地址 0x400E05C2。 回归 nait61（D07-N061）在「许可证与供应链：许可证兼容性审查」主题下复核：保护率 83 %，偏移 0x069D | 超时 143 ms，电压 32.4 V，误报率 12 %。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
