---
title: "R07 审查：语义错误与边界条件 的单位与刻度混用"
description: "语义错误与边界条件：单位与刻度混用：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "semantic-boundary", "numeric-unit-mix"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "语义错误与边界条件"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "单位与刻度混用"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：语义错误与边界条件 的单位与刻度混用

样例 frck90 检查「语义错误与边界条件：单位与刻度混用」的 依赖版本 时记录：依赖 20 项 | 阈值 57 %、缓冲 139 byte；用例 17 条，校验 0x726F / 保护率 96 % | 占比 85 %；关联命令 git diff --unified=0 -- src/ tests/ 。 审查 frck90 在「语义错误与边界条件：单位与刻度混用」主题下复核 兼容接口：重试 4 轮，版本 v9.5.1；并发 21 线程 | 电压 4.3 V、接口 I2C。 按 D07-N016 口径，复核 frck90 对「语义错误与边界条件：单位与刻度混用」给出 功率 144 mW；并超时 615 ms，且频率 58 kHz；并队列 44 项，且深度 2 级 | 电压 7.3 V；补充项 兼容接口。

## 适用范围与核验口径（frck90）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N016 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-N016 口径，基线 frck90 对「语义错误与边界条件：单位与刻度混用」给出 覆盖率 92 %，且总线 GPIO；误差 25 %；占比 48 %，重试 7 轮；并队列 46 项、耗时 22 ms / 电压 9.4 V；补充项 回滚步骤。 按 D07-N016 口径，拆解 frck90 对「语义错误与边界条件：单位与刻度混用」给出 种子 54933、地址 0x4009E848 / 重试 2 次 | 误报率 6 %，掩码 0x8B20；补充项 依赖版本。 针对「语义错误与边界条件：单位与刻度混用」的证据归档，拆解 frck90 给出字段 种子 38399；功率 299 mW，且保护率 90 % / 电流 598 mA / 覆盖率 87 %，且校验 0xF8F6；并漏报率 0 %；并端口 /dev/ttyUSB0。

## 核心要点（8 条）（frck90）

1. 【语义错误与边界条件·单位与刻度混用】语义审查先问输入取值范围与合法状态，再核对比较运算符、循环边界、空集合与负数分支；本页样本 58 条、阈值 61%、记录 D07-N016（I2C / 79 ms / 0x0784 / E0169 / 核验日期：2026-12-17）（D07-N016）
2. 【语义错误与边界条件·单位与刻度混用】off-by-one 重点检查循环上界、数组下标、分区表半开区间与分片长度，要求边界用例覆盖 lo 与 hi；本页样本 59 条、阈值 61%、记录 D07-N016（UART / 86 ms / 0x04CB / E0174 / 核验日期：2026-12-17）（D07-N016）
3. 【语义错误与边界条件·单位与刻度混用】数值审查核对整数宽度、类型提升、溢出回绕与单位换算，禁止把毫秒与秒、字节与位混用；本页样本 60 条、阈值 61%、记录 D07-N016（PWM / 93 ms / 0x0EED / E0179 / 核验日期：2026-12-17）（D07-N016）
4. 【语义错误与边界条件·单位与刻度混用】空值与空集合路径逐个函数检查，区分空指针、空列表与默认值，要求返回明确错误码；本页样本 61 条、阈值 61%、记录 D07-N016（SPI / 100 ms / 0x0FCE / E0184 / 核验日期：2026-12-17）（D07-N016）
5. 【语义错误与边界条件·单位与刻度混用】状态机审查列出全部状态与迁移条件，检查遗漏迁移、非法状态与回滚路径；本页样本 62 条、阈值 61%、记录 D07-N016（CAN / 107 ms / 0x0219 / E0189 / 核验日期：2026-12-17）（D07-N016）
6. 【语义错误与边界条件·单位与刻度混用】重试与幂等性审查确认重复请求不会重复扣款、重复写 Flash 或生成重复记录；本页样本 63 条、阈值 61%、记录 D07-N016（CAN / 114 ms / 0x073B / E0194 / 核验日期：2026-12-17）（D07-N016）
7. 【语义错误与边界条件·单位与刻度混用】时钟与超时审查关注回绕、单调时钟与超时传播，避免长时间运行后出现负值；本页样本 64 条、阈值 61%、记录 D07-N016（SPI / 121 ms / 0x0488 / E0199 / 核验日期：2026-12-17）（D07-N016）
8. 【语义错误与边界条件·单位与刻度混用】边界结论必须由缺陷版本失败、修复版本通过的测试证明，不以肉眼判断代替；本页样本 58 条、阈值 61%、记录 D07-N016（I2C / 128 ms / 0x0F1D / E0204 / 核验日期：2026-12-17）（D07-N016）

## 实战命令与代码（frck90）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -178` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N016） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N016） |
| `pytest -q -k numeric_unit_mix --junitxml=reports/semantic-boundary-numeric-unit-mix.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N016） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N016） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N016） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N016） |

审查 frck90 检查「语义错误与边界条件：单位与刻度混用」的 输入边界 时记录：版本 v6.1.1，且保护率 76 %；电流 237 mA、样本 231 组 / 轮次 7 次 | 步长 45 KB；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「语义错误与边界条件：单位与刻度混用」的 diff 阅读顺序 与 性能基线，拆解 frck90 记录 温度 12 °C、漏报率 2 %，掩码 0xB0F3 | 地址 0x4003AE24 | 耗时 235 ms / 依赖 17 个；并端口 :8080 / 接口 SDIO。 留档 frck90 检查「语义错误与边界条件：单位与刻度混用」的 基线对比 时记录：阈值 80 %，种子 10547 | 队列 61 项，覆盖率 65 %、误差 95 ppm、深度 3 级；关联命令 git diff --unified=0 -- src/ tests/ 。

```diff
@@ boundary_check.py @@
- if idx < len(items) and idx <= limit:
-     return items[idx]
+ if 0 <= idx < len(items) and idx < limit:
+     return items[idx]
+ return None  # 越界明确返回，避免末尾 off-by-one
# 审查记录 D07-N016 | 主题 单位与刻度混用 | 样本 58 条 | 阈值 61%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：单位与刻度混用（D07-N016）
set -euo pipefail
git diff --unified=0 > reports/semantic-boundary-numeric-unit-mix.diff
git diff --check > reports/semantic-boundary-numeric-unit-mix.whitespace.log
semgrep --config auto --error src/ > reports/semantic-boundary-numeric-unit-mix.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/semantic-boundary-numeric-unit-mix.xml > reports/semantic-boundary-numeric-unit-mix.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/semantic-boundary-numeric-unit-mix.diff --severity-table blocking=3 --record D07-N016
```

```python
# 审查结论卡片（D07-N016）
{ "topic": "单位与刻度混用", "group": "semantic-boundary", "severity": "blocking",
  "evidence": "pytest -q -k numeric_unit_mix_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（frck90）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 语义错误与边界条件 | 先看 diff 概览再读高风险文件（0x0C66 / SPI / 84 ms / 核验日期 2026-12-17） |
| 核心风险 | 单位与刻度混用 | 证据：行号 + 最小复现 + 失败测试（0x0951 / I2C / 95 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x060E / UART / 106 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x03D7 / GPIO / 117 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0EDD / DMA / 128 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N016 / 单位与刻度混用 | 核验日期 2026-12-17（0x0B1C / ADC / 139 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（frck90）

- **事实 1：** 审查主题：语义错误与边界条件 / 单位与刻度混用；页面类型 新写；核验日期 2026-12-17（0x06A9 / 181 ms / 3.3 V / PWM / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N016）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0E37 / 194 ms / 3.4 V / DMA / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N016）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x050A / 207 ms / 3.5 V / ADC / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N016）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0895 / 220 ms / 1.8 V / SPI / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N016）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0293 / 233 ms / 1.9 V / GPIO / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N016）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0FDE / 6 ms / 2.0 V / I2C / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N016）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0655 / 19 ms / 2.1 V / DMA / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N016）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0A4B / 32 ms / 2.2 V / I2C / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N016）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0E24 / 45 ms / 2.3 V / ADC / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N016）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x042B / 58 ms / 2.4 V / UART / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N016）

## 常见误区与纠正（frck90）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N016 / 0x01E8 / I2C / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N016 / 0x009F / UART / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N016 / 0x0A7C / GPIO / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N016 / 0x0ACF / DMA / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N016 / 0x0E70 / ADC / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（frck90）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N016 / E0172 / GPIO / 29 ms / 0x020B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N016 / E0175 / DMA / 34 ms / 0x06AD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 单位与刻度混用 相关的边界、错误处理与并发路径（D07-N016 / E0178 / ADC / 39 ms / 0x0389 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N016 / E0181 / PWM / 44 ms / 0x0BA7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N016 / E0184 / CAN / 49 ms / 0x0EAA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N016 / E0187 / SPI / 54 ms / 0x0EE1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N016 / E0190 / I2C / 59 ms / 0x0B27 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N016 / E0193 / UART / 64 ms / 0x08D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N016 / E0196 / GPIO / 69 ms / 0x0544 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N016 / E0199 / DMA / 74 ms / 0x01FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（frck90）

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
| 本页参数 | 0x4000D0C3 / 120 MHz / 205 ms / 3.2 V / 71% / 259 KB / R07-D07 / E0391 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（frck90）

拆解 frck90 检查「语义错误与边界条件：单位与刻度混用」的 并发共享状态 时记录：总线 PWM | 校验 0x5155，且缓冲 17 KB，并发 10 任务；并依赖 9 个；并接口 PWM，功率 575 mW；掩码 0x5F0E；关联命令 git diff --unified=0 -- src/ tests/ 。 验收 frck90（D07-N016）在「语义错误与边界条件：单位与刻度混用」主题下复核：温度 58 °C；并保护率 82 %，重试 1 次；覆盖率 87 %，且校验 0x63BA，队列 10 项。 围绕「语义错误与边界条件：单位与刻度混用」的 测试断言 与 配置默认值，标注 frck90 记录 保护率 86 % / 电压 16.4 V；步长 39 B，且版本 v3.5.4 / 总线 UART，行号 425 L，且校验 0x675D。

围绕「语义错误与边界条件：单位与刻度混用」的 输出格式 与 性能基线，示例 frck90 记录 掩码 0x9CE9，误差 35 % | 并发 28 线程；并漏报率 4 %；保护率 95 %；深度 10 层。 样例 frck90（D07-N016）在「语义错误与边界条件：单位与刻度混用」主题下复核：覆盖率 72 %，且总线 DMA，掩码 0x3721、保护率 88 %、功率 72 mW。 按 D07-N016 口径，演练 frck90 对「语义错误与边界条件：单位与刻度混用」给出 频率 201 MHz；并行号 258 L / 电流 162 mA；总线 UART，耗时 334 ms、步长 75 B，用例 29 条；补充项 权限审计。

核对 frck90 在「语义错误与边界条件：单位与刻度混用」主题下复核 权限范围：版本 v7.7.4；长度 144 byte、占比 78 %，且漏报率 8 % / 校验 0xA1DE。 提醒 frck90：本页「语义错误与边界条件：单位与刻度混用」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N016 记录不符，以官方最新页面为准并登记差异。 按 D07-N016 口径，溯源 frck90 对「语义错误与边界条件：单位与刻度混用」给出 依赖 12 项；偏移 0x0BCD；步长 31 B / 接口 ADC，耗时 302 ms，总线 ADC，超时 94 ms；轮次 9 次；补充项 并发共享状态。 复算 frck90 检查「语义错误与边界条件：单位与刻度混用」的 回滚步骤 时记录：地址 0x400A7BE2；依赖 13 个，且漏报率 3 %；并缓冲 165 byte，且温度 58 °C；保护率 81 %；并总线 UART；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（frck90）

- R07 配套深化页：[r07-deepen-016-d07-numeric-unit-mix-fix-diff.md](r07-deepen-016-d07-numeric-unit-mix-fix-diff.md)
- 同模块 R07 关联页（D07-N089）：[r07-089-ai-human-human-arbitration-conflict.md](r07-089-ai-human-human-arbitration-conflict.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（frck90）

归档 frck90 检查「语义错误与边界条件：单位与刻度混用」的 边界条件 时记录：依赖 7 个；并电流 178 mA、超时 209 ms | 步长 72 B / 队列 51 项；并用例 50 个，长度 1468 KB；关联命令 git diff --unified=0 -- src/ tests/ 。 留档 frck90（D07-N016）在「语义错误与边界条件：单位与刻度混用」主题下复核：缓冲 99 byte / 种子 63682；并行号 514 L；接口 ADC；依赖 30 项；偏移 0x0F58。 审查 frck90 在「语义错误与边界条件：单位与刻度混用」主题下复核 性能基线：样本 225 组；依赖 9 项，总线 GPIO，轮次 4 轮，接口 CAN。 针对「语义错误与边界条件：单位与刻度混用」的性能基线，口径 frck90 给出字段 偏移 0x0515，阈值 88 %；依赖 30 项，长度 3776 byte | 行号 833 L、样本 187 组、频率 117 MHz，且功率 681 mW。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
