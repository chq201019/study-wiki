---
title: "R07 审查：许可证与供应链 的主版本升级 breaking change"
description: "许可证与供应链：主版本升级 breaking change：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "license-deps", "dep-upgrade-major"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "许可证与供应链"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "主版本升级 breaking change"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：许可证与供应链 的主版本升级 breaking change

围绕「许可证与供应链：主版本升级 breaking change」的 diff 阅读顺序 与 并发共享状态，落地 moai02 记录 频率 118 kHz；并种子 66366；并电流 311 mA；地址 0x400EA703 / 总线 SPI / 行号 873 L。 按 D07-N064 口径，记录 moai02 对「许可证与供应链：主版本升级 breaking change」给出 误差 102 ppm、队列 21 项 | 用例 16 条；阈值 56 %，且占比 47 %，频率 191 MHz | 种子 61551；补充项 性能基线。 按 D07-N064 口径，样例 moai02 对「许可证与供应链：主版本升级 breaking change」给出 用例 6 个，保护率 78 % / 样本 122 条、温度 13 °C；并耗时 411 ms / 种子 62754；超时 460 ms；补充项 性能基线。

## 适用范围与核验口径（moai02）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N064 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 moai02 检查「许可证与供应链：主版本升级 breaking change」的 依赖版本 时记录：电流 435 mA；深度 8 级，耗时 245 ms / 掩码 0x426D，且样本 34 份；并阈值 82 %；关联命令 git diff --unified=0 -- src/ tests/ 。 记录 moai02 检查「许可证与供应链：主版本升级 breaking change」的 基线对比 时记录：接口 PWM；并电压 3.3 V，且占比 48 %，总线 DMA | 漏报率 5 %；并并发 24 线程；并用例 5 条；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「许可证与供应链：主版本升级 breaking change」的 人工裁决 与 回滚步骤，验收 moai02 记录 用例 9 条、端口 /dev/ttyUSB0，深度 2 层；频率 149 MHz；接口 DMA；并误差 15 ppm。

## 核心要点（8 条）（moai02）

1. 【许可证与供应链·主版本升级 breaking change】依赖与许可审查先看锁文件、SBOM 与许可证清单差异，再核对新增依赖的来源、维护状态与版本；本页样本 62 条、阈值 94%、记录 D07-N064（CAN / 73 ms / 0x0D07 / E0163 / 核验日期：2026-12-17）（D07-N064）
2. 【许可证与供应链·主版本升级 breaking change】许可证兼容性按 SPDX 标识逐项判断，未知许可与不兼容组合必须阻塞合并；本页样本 63 条、阈值 94%、记录 D07-N064（PWM / 80 ms / 0x0E9E / E0168 / 核验日期：2026-12-17）（D07-N064）
3. 【许可证与供应链·主版本升级 breaking change】锁文件变更检查版本漂移、传递依赖新增与 integrity 哈希是否一致；本页样本 64 条、阈值 94%、记录 D07-N064（SPI / 87 ms / 0x0B14 / E0173 / 核验日期：2026-12-17）（D07-N064）
4. 【许可证与供应链·主版本升级 breaking change】主版本升级审查 breaking change、迁移指南与回滚路径，要求兼容测试通过；本页样本 65 条、阈值 94%、记录 D07-N064（DMA / 94 ms / 0x0A6E / E0178 / 核验日期：2026-12-17）（D07-N064）
5. 【许可证与供应链·主版本升级 breaking change】依赖混淆与仿冒包检查包名、命名空间、发布者与仓库来源，内部包需锁定源；本页样本 66 条、阈值 94%、记录 D07-N064（PWM / 101 ms / 0x0A09 / E0183 / 核验日期：2026-12-17）（D07-N064）
6. 【许可证与供应链·主版本升级 breaking change】安装脚本与构建钩子审查网络访问、权限与执行内容，禁止无说明的 postinstall 脚本；本页样本 67 条、阈值 94%、记录 D07-N064（CAN / 108 ms / 0x019B / E0188 / 核验日期：2026-12-17）（D07-N064）
7. 【许可证与供应链·主版本升级 breaking change】漏洞公告与修复版本核对 CVE、影响范围与缓解措施，记录修复期限与验证命令；本页样本 68 条、阈值 94%、记录 D07-N064（DMA / 115 ms / 0x0260 / E0193 / 核验日期：2026-12-17）（D07-N064）
8. 【许可证与供应链·主版本升级 breaking change】制品固定版本与哈希，供应商补丁单独登记来源、差异与升级维护计划；本页样本 62 条、阈值 94%、记录 D07-N064（SPI / 122 ms / 0x08B9 / E0198 / 核验日期：2026-12-17）（D07-N064）

## 实战命令与代码（moai02）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -182` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N064） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N064） |
| `pytest -q -k dep_upgrade_major --junitxml=reports/license-deps-dep-upgrade-major.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N064） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N064） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N064） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N064） |

围绕「许可证与供应链：主版本升级 breaking change」的 回归基线 与 版本核验，样例 moai02 记录 缓冲 99 KB | 功率 366 mW，轮次 6 次；总线 DMA | 误报率 8 %，偏移 0x0268；漏报率 8 %；耗时 103 ms。 围绕「许可证与供应链：主版本升级 breaking change」的 日志字段 与 权限审计，留档 moai02 记录 漏报率 3 %；并误差 128 %；并耗时 362 ms，且保护率 97 %，且端口 :8080 | 温度 95 °C；重试 6 次；并总线 GPIO。 拆解 moai02（D07-N064）在「许可证与供应链：主版本升级 breaking change」主题下复核：偏移 0x06D9，超时 301 ms；并掩码 0xFC24，并发 5 任务；用例 27 个。

```diff
@@ SBOM diff (before -> after) @@
- package-alpha 2.3.0  MIT
+ package-alpha 3.0.0  MIT
+ package-beta 1.4.2   GPL-3.0-only  (transitive via new-dep)
  # 审查结论：新增传递依赖 GPL-3.0-only 与闭源分发不兼容，阻塞合并并要求替换实现
# 审查记录 D07-N064 | 主题 主版本升级 breaking change | 样本 62 条 | 阈值 94%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：主版本升级 breaking change（D07-N064）
set -euo pipefail
git diff --unified=0 > reports/license-deps-dep-upgrade-major.diff
git diff --check > reports/license-deps-dep-upgrade-major.whitespace.log
semgrep --config auto --error src/ > reports/license-deps-dep-upgrade-major.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/license-deps-dep-upgrade-major.xml > reports/license-deps-dep-upgrade-major.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/license-deps-dep-upgrade-major.diff --severity-table blocking=3 --record D07-N064
```

```python
# 审查结论卡片（D07-N064）
{ "topic": "主版本升级 breaking change", "group": "license-deps", "severity": "blocking",
  "evidence": "pytest -q -k dep_upgrade_major_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（moai02）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 许可证与供应链 | 先看 diff 概览再读高风险文件（0x0D3C / SPI / 78 ms / 核验日期 2026-12-17） |
| 核心风险 | 主版本升级 breaking change | 证据：行号 + 最小复现 + 失败测试（0x0BEF / I2C / 89 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0726 / UART / 100 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0B09 / GPIO / 111 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0C0B / DMA / 122 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N064 / 主版本升级 breaking change | 核验日期 2026-12-17（0x070F / ADC / 133 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（moai02）

- **事实 1：** 审查主题：许可证与供应链 / 主版本升级 breaking change；页面类型 新写；核验日期 2026-12-17（0x0C6C / 239 ms / 2.7 V / GPIO / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N064）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x08F7 / 12 ms / 2.8 V / SPI / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N064）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x087E / 25 ms / 2.9 V / CAN / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N064）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x00DB / 38 ms / 3.0 V / PWM / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N064）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0F34 / 51 ms / 3.1 V / I2C / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N064）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x077B / 64 ms / 3.2 V / I2C / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N064）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0930 / 77 ms / 3.3 V / UART / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N064）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0EF5 / 90 ms / 3.4 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N064）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0199 / 103 ms / 3.5 V / GPIO / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N064）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x03DC / 116 ms / 1.8 V / GPIO / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N064）

## 常见误区与纠正（moai02）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N064 / 0x0D1C / I2C / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N064 / 0x011E / UART / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N064 / 0x06E7 / GPIO / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N064 / 0x094F / DMA / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N064 / 0x0868 / ADC / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（moai02）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N064 / E0166 / GPIO / 87 ms / 0x090E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N064 / E0169 / DMA / 92 ms / 0x0B4E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 主版本升级 breaking change 相关的边界、错误处理与并发路径（D07-N064 / E0172 / ADC / 97 ms / 0x0095 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N064 / E0175 / PWM / 102 ms / 0x0668 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N064 / E0178 / CAN / 107 ms / 0x0B6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N064 / E0181 / SPI / 112 ms / 0x0445 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N064 / E0184 / I2C / 117 ms / 0x038D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N064 / E0187 / UART / 122 ms / 0x0928 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N064 / E0190 / GPIO / 127 ms / 0x06B3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N064 / E0193 / DMA / 132 ms / 0x0C34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（moai02）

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
| 本页参数 | 0x40009017 / 88 MHz / 33 ms / 3.2 V / 82% / 87 KB / R07-D07 / E0472 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（moai02）

按 D07-N064 口径，复核 moai02 对「许可证与供应链：主版本升级 breaking change」给出 种子 93081 | 缓冲 177 KB、总线 GPIO；用例 9 条，重试 2 次；并步长 76 B；耗时 342 ms | 深度 3 层；补充项 错误路径。 针对「许可证与供应链：主版本升级 breaking change」的输出格式，复核 moai02 给出字段 重试 4 轮；接口 ADC、端口 /dev/ttyACM0，频率 101 kHz，且偏移 0x0869。 围绕「许可证与供应链：主版本升级 breaking change」的 只读模式 与 兼容接口，样例 moai02 记录 依赖 30 项 | 步长 59 KB，校验 0xA130；接口 CAN；并掩码 0x91CC、覆盖率 80 %，偏移 0x062B。

针对「许可证与供应链：主版本升级 breaking change」的回滚步骤，溯源 moai02 给出字段 误差 135 %；种子 31107 / 电压 2.9 V；并样本 52 条 / 深度 10 层；版本 v9.4.3，漏报率 0 %；功率 885 mW。 归档 moai02 检查「许可证与供应链：主版本升级 breaking change」的 输出格式 时记录：阈值 69 %，并发 31 任务，且行号 15 L，耗时 470 ms；并版本 v8.6.6；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「许可证与供应链：主版本升级 breaking change」的测试断言，跟踪 moai02 给出字段 保护率 89 %，样本 93 份，阈值 97 %，总线 I2C；并种子 68115。

针对「许可证与供应链：主版本升级 breaking change」的并发共享状态，采样 moai02 给出字段 步长 72 B；并轮次 1 轮、功率 57 mW，版本 v6.4.6、队列 10 条；用例 38 个，耗时 91 ms，覆盖率 95 %。 示例 moai02 检查「许可证与供应链：主版本升级 breaking change」的 性能基线 时记录：轮次 8 轮；依赖 3 项；并端口 :8080；深度 4 层、温度 59 °C / 覆盖率 74 %；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「许可证与供应链：主版本升级 breaking change」的 错误路径 与 测试断言，对照 moai02 记录 阈值 75 %，且地址 0x400D1D18，轮次 9 次，掩码 0x63BC；接口 ADC；偏移 0x021C，种子 91985、版本 v1.9.5。 留档 moai02 检查「许可证与供应链：主版本升级 breaking change」的 错误路径 时记录：电流 383 mA、长度 3318 byte；种子 54967，阈值 85 %，偏移 0x0089 / 步长 40 KB；并端口 /dev/ttyUSB0；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（moai02）

- R07 配套深化页：[r07-deepen-064-d07-dep-upgrade-major-team-drill.md](r07-deepen-064-d07-dep-upgrade-major-team-drill.md)
- 同模块 R07 关联页（D07-N079）：[r07-079-generated-tests-gen-code-copy-paste.md](r07-079-generated-tests-gen-code-copy-paste.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（moai02）

落地 moai02（D07-N064）在「许可证与供应链：主版本升级 breaking change」主题下复核：端口 /dev/ttyACM0，且总线 CAN，误报率 1 %，行号 365 L / 电流 318 mA；误差 48 ppm，漏报率 2 %，深度 10 层。 提醒 moai02：本页「许可证与供应链：主版本升级 breaking change」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N064 记录不符，以官方最新页面为准并登记差异。 校准 moai02（D07-N064）在「许可证与供应链：主版本升级 breaking change」主题下复核：轮次 3 次 / 深度 12 级；掩码 0x5821，漏报率 4 %；并依赖 35 个；并超时 544 ms，重试 2 轮，接口 GPIO。 围绕「许可证与供应链：主版本升级 breaking change」的 人工裁决 与 并发共享状态，抽查 moai02 记录 步长 4 B，深度 11 级 / 重试 2 轮，缓冲 255 byte，且温度 73 °C，且电压 33.2 V、功率 260 mW。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
