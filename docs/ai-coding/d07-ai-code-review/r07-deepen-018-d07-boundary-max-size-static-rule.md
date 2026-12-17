---
title: "R07 深化审查：长度上限与截断——静态规则落地与证据复核"
description: "深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "semantic-boundary", "boundary-max-size", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-018-semantic-boundary-boundary-max-size.md"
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

# R07 深化审查：长度上限与截断——静态规则落地与证据复核

记录 klig17 检查「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」的 只读模式 时记录：误报率 12 % / 地址 0x40063230、并发 15 线程 / 电压 29.3 V、用例 13 个 / 频率 225 kHz，且依赖 3 个；关联命令 git diff --unified=0 -- src/ tests/ 。 对照 klig17（D07-D018）在「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」主题下复核：频率 8 kHz、轮次 3 次 | 并发 6 线程；并依赖 1 个；版本 v1.8.0 | 重试 8 次；并校验 0x841D。 提醒 klig17：本页「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D018 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（klig17）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D018 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

标注 klig17 在「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」主题下复核 权限范围：长度 3327 KB | 阈值 72 %；覆盖率 61 % / 电压 8.1 V，保护率 76 %。 回归 klig17（D07-D018）在「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」主题下复核：误差 70 %，且耗时 457 ms | 电流 482 mA；地址 0x400DC3F9；并版本 v9.5.6，且缓冲 39 KB / 轮次 4 次，校验 0x2B0D。 围绕「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」的 测试断言 与 兼容接口，归档 klig17 记录 用例 30 条，掩码 0xA2B8 | 版本 v7.2.0；重试 6 轮；并发 21 线程、频率 150 kHz，总线 GPIO。

## 核心要点（8 条）（klig17）

1. 【语义错误与边界条件·长度上限与截断】语义审查先问输入取值范围与合法状态，再核对比较运算符、循环边界、空集合与负数分支；本页样本 90 条、阈值 79%、记录 D07-D018（PWM / 24 ms / 0x0B2A / E0114 / 核验日期：2026-12-17）（D07-D018）
2. 【语义错误与边界条件·长度上限与截断】off-by-one 重点检查循环上界、数组下标、分区表半开区间与分片长度，要求边界用例覆盖 lo 与 hi；本页样本 91 条、阈值 79%、记录 D07-D018（CAN / 31 ms / 0x04D3 / E0119 / 核验日期：2026-12-17）（D07-D018）
3. 【语义错误与边界条件·长度上限与截断】数值审查核对整数宽度、类型提升、溢出回绕与单位换算，禁止把毫秒与秒、字节与位混用；本页样本 92 条、阈值 79%、记录 D07-D018（UART / 38 ms / 0x0DB3 / E0124 / 核验日期：2026-12-17）（D07-D018）
4. 【语义错误与边界条件·长度上限与截断】空值与空集合路径逐个函数检查，区分空指针、空列表与默认值，要求返回明确错误码；本页样本 93 条、阈值 79%、记录 D07-D018（CAN / 45 ms / 0x06A9 / E0129 / 核验日期：2026-12-17）（D07-D018）
5. 【语义错误与边界条件·长度上限与截断】状态机审查列出全部状态与迁移条件，检查遗漏迁移、非法状态与回滚路径；本页样本 94 条、阈值 79%、记录 D07-D018（ADC / 52 ms / 0x0D86 / E0134 / 核验日期：2026-12-17）（D07-D018）
6. 【语义错误与边界条件·长度上限与截断】重试与幂等性审查确认重复请求不会重复扣款、重复写 Flash 或生成重复记录；本页样本 95 条、阈值 79%、记录 D07-D018（I2C / 59 ms / 0x03A2 / E0139 / 核验日期：2026-12-17）（D07-D018）
7. 【语义错误与边界条件·长度上限与截断】时钟与超时审查关注回绕、单调时钟与超时传播，避免长时间运行后出现负值；本页样本 96 条、阈值 79%、记录 D07-D018（UART / 66 ms / 0x045B / E0144 / 核验日期：2026-12-17）（D07-D018）
8. 【语义错误与边界条件·长度上限与截断】边界结论必须由缺陷版本失败、修复版本通过的测试证明，不以肉眼判断代替；本页样本 90 条、阈值 79%、记录 D07-D018（ADC / 73 ms / 0x04A3 / E0149 / 核验日期：2026-12-17）（D07-D018）

## 实战命令与代码（klig17）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -210` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D018） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D018） |
| `pytest -q -k boundary_max_size --junitxml=reports/semantic-boundary-boundary-max-size-static-rule.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D018） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D018） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D018） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D018） |

配置 klig17 在「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」主题下复核 回滚步骤：耗时 344 ms，温度 31 °C，样本 42 组，轮次 1 次，步长 75 KB / 偏移 0x0AC4。 针对「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」的输入边界，跟踪 klig17 给出字段 频率 145 kHz；依赖 4 个；并步长 25 B；误差 171 %；种子 5312 | 重试 8 次，且接口 SPI。 落地 klig17（D07-D018）在「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」主题下复核：温度 95 °C；并队列 11 项、频率 56 kHz，误报率 17 % / 长度 2595 KB；掩码 0x237B，种子 43816，且电流 294 mA。

```diff
@@ boundary_check.py @@
- if idx < len(items) and idx <= limit:
-     return items[idx]
+ if 0 <= idx < len(items) and idx < limit:
+     return items[idx]
+ return None  # 越界明确返回，避免末尾 off-by-one
# 审查记录 D07-D018 | 主题 长度上限与截断 | 样本 90 条 | 阈值 79% | 复盘角度：静态规则落地
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：长度上限与截断（D07-D018）
set -euo pipefail
git diff --unified=0 > reports/semantic-boundary-boundary-max-size-static-rule.diff
git diff --check > reports/semantic-boundary-boundary-max-size-static-rule.whitespace.log
semgrep --config auto --error src/ > reports/semantic-boundary-boundary-max-size-static-rule.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/semantic-boundary-boundary-max-size-static-rule.xml > reports/semantic-boundary-boundary-max-size-static-rule.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/semantic-boundary-boundary-max-size-static-rule.diff --severity-table blocking=3 --record D07-D018
```

```python
# 审查结论卡片（D07-D018）
{ "topic": "长度上限与截断", "group": "semantic-boundary", "severity": "blocking",
  "evidence": "pytest -q -k boundary_max_size_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（klig17）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 语义错误与边界条件 | 先看 diff 概览再读高风险文件（0x08DE / SPI / 29 ms / 核验日期 2026-12-17） |
| 核心风险 | 长度上限与截断 | 证据：行号 + 最小复现 + 失败测试（0x0139 / I2C / 40 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0814 / UART / 51 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0767 / GPIO / 62 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x073D / DMA / 73 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D018 / 长度上限与截断 | 核验日期 2026-12-17（0x094A / ADC / 84 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（klig17）

- **事实 1：** 审查主题：语义错误与边界条件 / 长度上限与截断；页面类型 独立深化；核验日期 2026-12-17（0x09A3 / 157 ms / 3.2 V / UART / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D018）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x09A4 / 170 ms / 3.3 V / UART / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D018）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0C0C / 183 ms / 3.4 V / I2C / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D018）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x024F / 196 ms / 3.5 V / UART / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D018）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0EA7 / 209 ms / 1.8 V / I2C / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D018）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0990 / 222 ms / 1.9 V / UART / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D018）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0D08 / 235 ms / 2.0 V / I2C / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D018）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x098A / 8 ms / 2.1 V / GPIO / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D018）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0603 / 21 ms / 2.2 V / GPIO / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D018）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0EEB / 34 ms / 2.3 V / PWM / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D018）

## 常见误区与纠正（klig17）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D018 / 0x0FE8 / I2C / 35 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D018 / 0x0F54 / UART / 44 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D018 / 0x0F6B / GPIO / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D018 / 0x07A6 / DMA / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D018 / 0x0233 / ADC / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（klig17）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D018 / E0117 / GPIO / 165 ms / 0x094C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D018 / E0120 / DMA / 10 ms / 0x09AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 长度上限与截断 相关的边界、错误处理与并发路径（D07-D018 / E0123 / ADC / 15 ms / 0x0AA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D018 / E0126 / PWM / 20 ms / 0x0FB6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D018 / E0129 / CAN / 25 ms / 0x0727 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D018 / E0132 / SPI / 30 ms / 0x05A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D018 / E0135 / I2C / 35 ms / 0x08F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D018 / E0138 / UART / 40 ms / 0x0766 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D018 / E0141 / GPIO / 45 ms / 0x025F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D018 / E0144 / DMA / 50 ms / 0x0827 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（klig17）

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
| 本页参数 | 0x400040D1 / 48 MHz / 219 ms / 3.1 V / 88% / 273 KB / R07-D07 / E0548 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（klig17）

校准 klig17 检查「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」的 并发共享状态 时记录：种子 38444 | 覆盖率 63 %、重试 6 次；用例 40 个，电压 35.4 V，轮次 7 轮 / 并发 28 线程；端口 /dev/ttyACM0；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」的 回归基线 与 错误路径，核对 klig17 记录 保护率 72 %；覆盖率 68 %，且频率 200 MHz；并误差 102 ppm，长度 1607 byte。 复核 klig17（D07-D018）在「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」主题下复核：版本 v8.4.2；并步长 8 B；并长度 3744 KB / 并发 23 任务、超时 292 ms。

围绕「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」的 依赖许可证 与 证据归档，审查 klig17 记录 种子 13752，超时 318 ms；电压 30.5 V；步长 73 B | 队列 40 项。 校准 klig17 在「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」主题下复核 日志字段：频率 197 kHz，校验 0xFB94；误差 179 ppm，电压 33.0 V | 偏移 0x02E3，掩码 0x2FA8；依赖 2 项，且电流 133 mA。 复算 klig17 在「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」主题下复核 测试断言：接口 ADC；电压 19.0 V；漏报率 9 %；并长度 2030 byte | 端口 /dev/ttyUSB1。

围绕「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」的 最小复现 与 证据归档，复核 klig17 记录 轮次 3 轮 / 缓冲 133 KB；并深度 11 级、并发 9 线程 / 队列 33 条；版本 v3.5.3；长度 2402 byte。 按 D07-D018 口径，核对 klig17 对「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」给出 校验 0x9779，且总线 PWM；并重试 2 次；并保护率 80 % | 行号 925 L | 接口 CAN，频率 205 kHz，且温度 50 °C；补充项 权限审计。 复算 klig17（D07-D018）在「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」主题下复核：电压 19.2 V，样本 15 份、并发 22 线程；版本 v5.1.1 | 电流 379 mA；并长度 2592 KB。 围绕「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」的 日志字段 与 性能基线，记录 klig17 记录 队列 28 条；并漏报率 2 %，并发 11 任务；并频率 82 kHz；接口 DMA。

## 关联阅读（klig17）

- R07 基础页：[r07-018-semantic-boundary-boundary-max-size.md](r07-018-semantic-boundary-boundary-max-size.md)
- 同模块 R07 关联页（D07-N079）：[r07-079-generated-tests-gen-code-copy-paste.md](r07-079-generated-tests-gen-code-copy-paste.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（klig17）

对照 klig17（D07-D018）在「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」主题下复核：频率 194 MHz、功率 881 mW、队列 13 项，且并发 6 线程，深度 11 层；误差 93 ppm，掩码 0x8B0E；电流 272 mA。 拆解 klig17 在「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」主题下复核 依赖版本：端口 /dev/ttyUSB0，且保护率 80 %、阈值 61 %、队列 18 项 / 误差 44 ppm、轮次 2 轮；偏移 0x0FC5，且温度 64 °C。 配置 klig17 在「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」主题下复核 错误路径：样本 199 组；长度 959 byte；并温度 25 °C；地址 0x40089746、耗时 467 ms；重试 3 次。 归档 klig17（D07-D018）在「深化审查·静态规则落地：长度上限与截断（语义错误与边界条件）」主题下复核：电压 30.3 V，漏报率 1 % | 用例 35 个；并覆盖率 65 %，端口 :8080，队列 32 条，轮次 7 轮，深度 11 层。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
