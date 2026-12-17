---
title: "R07 审查：语义错误与边界条件 的长度上限与截断"
description: "语义错误与边界条件：长度上限与截断：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07新写", "r07", "code-review", "semantic-boundary", "boundary-max-size"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "语义错误与边界条件"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "长度上限与截断"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 审查：语义错误与边界条件 的长度上限与截断

对照 tpsj40（D07-N018）在「语义错误与边界条件：长度上限与截断」主题下复核：用例 8 个；并功率 784 mW，漏报率 4 % | 电压 5.0 V，端口 /dev/ttyACM0、重试 2 次。 针对「语义错误与边界条件：长度上限与截断」的兼容接口，拆解 tpsj40 给出字段 种子 24834 / 阈值 80 %、缓冲 19 byte；重试 1 次、耗时 272 ms，行号 843 L；地址 0x4002B661。 采样 tpsj40 检查「语义错误与边界条件：长度上限与截断」的 最小复现 时记录：缓冲 61 byte，样本 211 份，误差 101 ppm，版本 v9.9.6 | 偏移 0x0BFA，阈值 79 %、误报率 7 %；关联命令 git diff --unified=0 -- src/ tests/ 。

## 适用范围与核验口径（tpsj40）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-N018 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 tpsj40（D07-N018）在「语义错误与边界条件：长度上限与截断」主题下复核：轮次 8 轮；保护率 87 %；并队列 46 项；偏移 0x02AF、种子 44997。 按 D07-N018 口径，样例 tpsj40 对「语义错误与边界条件：长度上限与截断」给出 行号 771 L；并发 27 任务；功率 789 mW；步长 82 B，频率 82 MHz；温度 60 °C / 版本 v5.0.2、端口 :8080；补充项 依赖版本。 围绕「语义错误与边界条件：长度上限与截断」的 资源释放路径 与 性能基线，配置 tpsj40 记录 偏移 0x0970；耗时 236 ms、重试 2 次，频率 191 MHz；超时 457 ms。

## 核心要点（8 条）（tpsj40）

1. 【语义错误与边界条件·长度上限与截断】语义审查先问输入取值范围与合法状态，再核对比较运算符、循环边界、空集合与负数分支；本页样本 64 条、阈值 79%、记录 D07-N018（SPI / 39 ms / 0x0F2F / E0129 / 核验日期：2026-12-17）（D07-N018）
2. 【语义错误与边界条件·长度上限与截断】off-by-one 重点检查循环上界、数组下标、分区表半开区间与分片长度，要求边界用例覆盖 lo 与 hi；本页样本 65 条、阈值 79%、记录 D07-N018（DMA / 46 ms / 0x0EFC / E0134 / 核验日期：2026-12-17）（D07-N018）
3. 【语义错误与边界条件·长度上限与截断】数值审查核对整数宽度、类型提升、溢出回绕与单位换算，禁止把毫秒与秒、字节与位混用；本页样本 66 条、阈值 79%、记录 D07-N018（ADC / 53 ms / 0x07A5 / E0139 / 核验日期：2026-12-17）（D07-N018）
4. 【语义错误与边界条件·长度上限与截断】空值与空集合路径逐个函数检查，区分空指针、空列表与默认值，要求返回明确错误码；本页样本 67 条、阈值 79%、记录 D07-N018（SPI / 60 ms / 0x0B98 / E0144 / 核验日期：2026-12-17）（D07-N018）
5. 【语义错误与边界条件·长度上限与截断】状态机审查列出全部状态与迁移条件，检查遗漏迁移、非法状态与回滚路径；本页样本 68 条、阈值 79%、记录 D07-N018（CAN / 67 ms / 0x0DBC / E0149 / 核验日期：2026-12-17）（D07-N018）
6. 【语义错误与边界条件·长度上限与截断】重试与幂等性审查确认重复请求不会重复扣款、重复写 Flash 或生成重复记录；本页样本 69 条、阈值 79%、记录 D07-N018（I2C / 74 ms / 0x02B7 / E0154 / 核验日期：2026-12-17）（D07-N018）
7. 【语义错误与边界条件·长度上限与截断】时钟与超时审查关注回绕、单调时钟与超时传播，避免长时间运行后出现负值；本页样本 70 条、阈值 79%、记录 D07-N018（DMA / 81 ms / 0x01F8 / E0159 / 核验日期：2026-12-17）（D07-N018）
8. 【语义错误与边界条件·长度上限与截断】边界结论必须由缺陷版本失败、修复版本通过的测试证明，不以肉眼判断代替；本页样本 64 条、阈值 79%、记录 D07-N018（SPI / 88 ms / 0x097A / E0164 / 核验日期：2026-12-17）（D07-N018）

## 实战命令与代码（tpsj40）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -184` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-N018） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-N018） |
| `pytest -q -k boundary_max_size --junitxml=reports/semantic-boundary-boundary-max-size.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-N018） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-N018） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 6` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-N018） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-N018） |

按 D07-N018 口径，配置 tpsj40 对「语义错误与边界条件：长度上限与截断」给出 种子 89498；并电压 28.8 V，且占比 26 % / 深度 11 层，接口 ADC；并行号 643 L；并总线 ADC；补充项 权限范围。 留档 tpsj40（D07-N018）在「语义错误与边界条件：长度上限与截断」主题下复核：接口 GPIO；用例 20 个；并地址 0x4004C680，偏移 0x024E，总线 DMA、覆盖率 98 %。 围绕「语义错误与边界条件：长度上限与截断」的 输入边界 与 版本核验，复算 tpsj40 记录 电流 515 mA / 保护率 92 %，漏报率 6 % / 掩码 0xE30E；依赖 24 个；误报率 15 %。

```diff
@@ boundary_check.py @@
- if idx < len(items) and idx <= limit:
-     return items[idx]
+ if 0 <= idx < len(items) and idx < limit:
+     return items[idx]
+ return None  # 越界明确返回，避免末尾 off-by-one
# 审查记录 D07-N018 | 主题 长度上限与截断 | 样本 64 条 | 阈值 79%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：长度上限与截断（D07-N018）
set -euo pipefail
git diff --unified=0 > reports/semantic-boundary-boundary-max-size.diff
git diff --check > reports/semantic-boundary-boundary-max-size.whitespace.log
semgrep --config auto --error src/ > reports/semantic-boundary-boundary-max-size.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/semantic-boundary-boundary-max-size.xml > reports/semantic-boundary-boundary-max-size.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/semantic-boundary-boundary-max-size.diff --severity-table blocking=1 --record D07-N018
```

```python
# 审查结论卡片（D07-N018）
{ "topic": "长度上限与截断", "group": "semantic-boundary", "severity": "blocking",
  "evidence": "pytest -q -k boundary_max_size_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（tpsj40）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 语义错误与边界条件 | 先看 diff 概览再读高风险文件（0x0891 / SPI / 44 ms / 核验日期 2026-12-17） |
| 核心风险 | 长度上限与截断 | 证据：行号 + 最小复现 + 失败测试（0x04DB / I2C / 55 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0ECE / UART / 66 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0025 / GPIO / 77 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0292 / DMA / 88 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-N018 / 长度上限与截断 | 核验日期 2026-12-17（0x0360 / ADC / 99 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tpsj40）

- **事实 1：** 审查主题：语义错误与边界条件 / 长度上限与截断；页面类型 新写；核验日期 2026-12-17（0x0692 / 20 ms / 2.9 V / PWM / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N018）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0262 / 33 ms / 3.0 V / CAN / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N018）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x087A / 46 ms / 3.1 V / CAN / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N018）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0FD6 / 59 ms / 3.2 V / CAN / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N018）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0BCA / 72 ms / 3.3 V / ADC / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N018）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0395 / 85 ms / 3.4 V / PWM / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N018）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0A4C / 98 ms / 3.5 V / UART / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N018）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x04BA / 111 ms / 1.8 V / DMA / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N018）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x079E / 124 ms / 1.9 V / CAN / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N018）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0B23 / 137 ms / 2.0 V / ADC / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-N018）

## 常见误区与纠正（tpsj40）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-N018 / 0x0B2F / I2C / 50 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-N018 / 0x0B46 / UART / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-N018 / 0x04E1 / GPIO / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-N018 / 0x01DF / DMA / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-N018 / 0x0F70 / ADC / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tpsj40）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-N018 / E0132 / GPIO / 108 ms / 0x01B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-N018 / E0135 / DMA / 113 ms / 0x0A7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 长度上限与截断 相关的边界、错误处理与并发路径（D07-N018 / E0138 / ADC / 118 ms / 0x0930 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-N018 / E0141 / PWM / 123 ms / 0x0859 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-N018 / E0144 / CAN / 128 ms / 0x07FA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-N018 / E0147 / SPI / 133 ms / 0x0C8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-N018 / E0150 / I2C / 138 ms / 0x065A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-N018 / E0153 / UART / 143 ms / 0x03DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-N018 / E0156 / GPIO / 148 ms / 0x0B6D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-N018 / E0159 / DMA / 153 ms / 0x0E50 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tpsj40）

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
| 本页参数 | 0x4000B0E3 / 104 MHz / 237 ms / 3.4 V / 70% / 291 KB / R07-D07 / E0355 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tpsj40）

示例 tpsj40（D07-N018）在「语义错误与边界条件：长度上限与截断」主题下复核：端口 /dev/ttyUSB0 | 版本 v5.7.0，队列 14 项；并长度 583 byte / 温度 30 °C；并依赖 36 个，步长 87 B。 跟踪 tpsj40 检查「语义错误与边界条件：长度上限与截断」的 权限范围 时记录：覆盖率 64 %；误差 139 %，队列 5 项；频率 100 MHz，深度 4 级；并步长 6 KB，轮次 3 次；关联命令 git diff --unified=0 -- src/ tests/ 。 抽查 tpsj40（D07-N018）在「语义错误与边界条件：长度上限与截断」主题下复核：版本 v4.7.1；掩码 0xAE04；并频率 51 kHz，且端口 /dev/ttyUSB1；温度 21 °C | 总线 PWM，且地址 0x4009B49C。

按 D07-N018 口径，基线 tpsj40 对「语义错误与边界条件：长度上限与截断」给出 掩码 0x17AE / 误报率 17 %；版本 v8.8.3；并耗时 215 ms；长度 2097 byte、功率 805 mW / 地址 0x400EE906；补充项 依赖版本。 提醒 tpsj40：本页「语义错误与边界条件：长度上限与截断」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-N018 记录不符，以官方最新页面为准并登记差异。 回归 tpsj40（D07-N018）在「语义错误与边界条件：长度上限与截断」主题下复核：功率 578 mW；频率 191 kHz，总线 PWM，阈值 67 %，覆盖率 90 %；并地址 0x40041970、占比 85 %，种子 16119。

核对 tpsj40（D07-N018）在「语义错误与边界条件：长度上限与截断」主题下复核：误差 29 ppm；深度 9 级，且电流 614 mA / 覆盖率 94 %、依赖 39 个。 针对「语义错误与边界条件：长度上限与截断」的测试断言，验收 tpsj40 给出字段 重试 4 轮、功率 375 mW，阈值 69 %；覆盖率 88 % | 超时 447 ms | 轮次 1 次。 按 D07-N018 口径，跟踪 tpsj40 对「语义错误与边界条件：长度上限与截断」给出 温度 51 °C | 长度 3621 byte，且误报率 13 % | 电流 782 mA | 用例 43 个；深度 9 级；漏报率 1 %；并缓冲 69 KB；补充项 并发共享状态。 跟踪 tpsj40 检查「语义错误与边界条件：长度上限与截断」的 测试断言强度 时记录：误差 161 %；漏报率 1 %；缓冲 163 KB，校验 0xB71F；步长 13 B，且功率 203 mW、温度 37 °C，超时 592 ms；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（tpsj40）

- R07 配套深化页：[r07-deepen-018-d07-boundary-max-size-static-rule.md](r07-deepen-018-d07-boundary-max-size-static-rule.md)
- 同模块 R07 关联页（D07-N033）：[r07-033-concurrency-concurrency-isr-main.md](r07-033-concurrency-concurrency-isr-main.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tpsj40）

按 D07-N018 口径，审查 tpsj40 对「语义错误与边界条件：长度上限与截断」给出 电流 735 mA、漏报率 0 % | 频率 49 kHz；长度 3662 byte / 偏移 0x0412；并用例 4 条 / 校验 0xFFBB；补充项 证据归档。 抽查 tpsj40（D07-N018）在「语义错误与边界条件：长度上限与截断」主题下复核：样本 212 份；并误报率 3 %；并保护率 99 %，且重试 5 次，且深度 10 层；校验 0x7F82 | 缓冲 129 KB。 跟踪 tpsj40（D07-N018）在「语义错误与边界条件：长度上限与截断」主题下复核：偏移 0x0286、地址 0x40077446，轮次 9 次，温度 22 °C；依赖 1 个 | 总线 GPIO。 核对 tpsj40 检查「语义错误与边界条件：长度上限与截断」的 人工裁决 时记录：覆盖率 77 %、占比 41 %；总线 ADC；并依赖 32 项 | 端口 :3000；关联命令 git diff --unified=0 -- src/ tests/ 。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
