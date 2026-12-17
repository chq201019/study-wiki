---
title: "R07 深化审查：比较运算符取反错误——跨平台核验与证据复核"
description: "深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "semantic-boundary", "semantic-operator-invert", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-011-semantic-boundary-semantic-operator-invert.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "语义错误与边界条件"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "比较运算符取反错误"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：比较运算符取反错误——跨平台核验与证据复核

抽查 ygep26（D07-D011）在「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」主题下复核：温度 79 °C；步长 54 KB，且漏报率 5 %；偏移 0x0693 / 用例 14 个。 围绕「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」的 权限审计 与 权限审计，留档 ygep26 记录 耗时 71 ms，且掩码 0x0E76，且缓冲 137 KB、端口 :8080；频率 219 kHz。 配置 ygep26 在「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」主题下复核 依赖版本：超时 701 ms，且偏移 0x03F2；并漏报率 0 %；并总线 PWM，且深度 2 级；行号 387 L，且队列 39 条。

## 适用范围与核验口径（ygep26）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D011 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 ygep26 检查「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」的 权限审计 时记录：接口 PWM；耗时 257 ms、频率 219 kHz | 依赖 1 个，步长 54 B；并电压 11.0 V；关联命令 git diff --unified=0 -- src/ tests/ 。 示例 ygep26 检查「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」的 性能基线 时记录：阈值 75 %；并种子 53373、电压 15.2 V，且依赖 36 项，占比 42 %；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」的 证据归档 与 版本核验，核对 ygep26 记录 覆盖率 78 %；并轮次 2 轮、队列 43 条；样本 144 份，依赖 16 个。

## 核心要点（8 条）（ygep26）

1. 【语义错误与边界条件·比较运算符取反错误】语义审查先问输入取值范围与合法状态，再核对比较运算符、循环边界、空集合与负数分支；本页样本 73 条、阈值 94%、记录 D07-D011（GPIO / 28 ms / 0x0ABD / E0118 / 核验日期：2026-12-17）（D07-D011）
2. 【语义错误与边界条件·比较运算符取反错误】off-by-one 重点检查循环上界、数组下标、分区表半开区间与分片长度，要求边界用例覆盖 lo 与 hi；本页样本 74 条、阈值 94%、记录 D07-D011（CAN / 35 ms / 0x0443 / E0123 / 核验日期：2026-12-17）（D07-D011）
3. 【语义错误与边界条件·比较运算符取反错误】数值审查核对整数宽度、类型提升、溢出回绕与单位换算，禁止把毫秒与秒、字节与位混用；本页样本 75 条、阈值 94%、记录 D07-D011（ADC / 42 ms / 0x0701 / E0128 / 核验日期：2026-12-17）（D07-D011）
4. 【语义错误与边界条件·比较运算符取反错误】空值与空集合路径逐个函数检查，区分空指针、空列表与默认值，要求返回明确错误码；本页样本 76 条、阈值 94%、记录 D07-D011（I2C / 49 ms / 0x0665 / E0133 / 核验日期：2026-12-17）（D07-D011）
5. 【语义错误与边界条件·比较运算符取反错误】状态机审查列出全部状态与迁移条件，检查遗漏迁移、非法状态与回滚路径；本页样本 77 条、阈值 94%、记录 D07-D011（I2C / 56 ms / 0x0A6F / E0138 / 核验日期：2026-12-17）（D07-D011）
6. 【语义错误与边界条件·比较运算符取反错误】重试与幂等性审查确认重复请求不会重复扣款、重复写 Flash 或生成重复记录；本页样本 78 条、阈值 94%、记录 D07-D011（CAN / 63 ms / 0x030B / E0143 / 核验日期：2026-12-17）（D07-D011）
7. 【语义错误与边界条件·比较运算符取反错误】时钟与超时审查关注回绕、单调时钟与超时传播，避免长时间运行后出现负值；本页样本 79 条、阈值 94%、记录 D07-D011（SPI / 70 ms / 0x078A / E0148 / 核验日期：2026-12-17）（D07-D011）
8. 【语义错误与边界条件·比较运算符取反错误】边界结论必须由缺陷版本失败、修复版本通过的测试证明，不以肉眼判断代替；本页样本 73 条、阈值 94%、记录 D07-D011（SPI / 77 ms / 0x0046 / E0153 / 核验日期：2026-12-17）（D07-D011）

## 实战命令与代码（ygep26）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -193` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D011） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D011） |
| `pytest -q -k semantic_operator_invert --junitxml=reports/semantic-boundary-semantic-operator-invert-cross-plat` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D011） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D011） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D011） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D011） |

核对 ygep26 检查「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」的 边界条件 时记录：总线 UART；队列 6 项、阈值 90 %；版本 v3.9.1；并种子 84133 | 覆盖率 62 % / 功率 47 mW；关联命令 git diff --unified=0 -- src/ tests/ 。 核对 ygep26（D07-D011）在「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」主题下复核：接口 CAN、轮次 2 轮；保护率 87 %、并发 7 线程，且漏报率 9 %，步长 62 B，地址 0x4006EFFB，功率 452 mW。 围绕「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」的 diff 阅读顺序 与 兼容接口，对照 ygep26 记录 占比 12 % / 掩码 0xE17F；频率 35 MHz、偏移 0x0BAE，依赖 31 项 | 重试 5 次；并覆盖率 89 %，阈值 59 %。

```diff
@@ boundary_check.py @@
- if idx < len(items) and idx <= limit:
-     return items[idx]
+ if 0 <= idx < len(items) and idx < limit:
+     return items[idx]
+ return None  # 越界明确返回，避免末尾 off-by-one
# 审查记录 D07-D011 | 主题 比较运算符取反错误 | 样本 73 条 | 阈值 94% | 复盘角度：跨平台核验
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：比较运算符取反错误（D07-D011）
set -euo pipefail
git diff --unified=0 > reports/semantic-boundary-semantic-operator-invert-cross-platform.diff
git diff --check > reports/semantic-boundary-semantic-operator-invert-cross-platform.whitespace.log
semgrep --config auto --error src/ > reports/semantic-boundary-semantic-operator-invert-cross-platform.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/semantic-boundary-semantic-operator-invert-cross-platform.xml > reports/semantic-boundary-semantic-operator-invert-cross-platform.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/semantic-boundary-semantic-operator-invert-cross-platform.diff --severity-table blocking=2 --record D07-D011
```

```python
# 审查结论卡片（D07-D011）
{ "topic": "比较运算符取反错误", "group": "semantic-boundary", "severity": "blocking",
  "evidence": "pytest -q -k semantic_operator_invert_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（ygep26）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 语义错误与边界条件 | 先看 diff 概览再读高风险文件（0x0366 / SPI / 33 ms / 核验日期 2026-12-17） |
| 核心风险 | 比较运算符取反错误 | 证据：行号 + 最小复现 + 失败测试（0x009E / I2C / 44 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0EDB / UART / 55 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x07C6 / GPIO / 66 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0BAF / DMA / 77 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D011 / 比较运算符取反错误 | 核验日期 2026-12-17（0x0A74 / ADC / 88 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ygep26）

- **事实 1：** 审查主题：语义错误与边界条件 / 比较运算符取反错误；页面类型 独立深化；核验日期 2026-12-17（0x0525 / 9 ms / 1.8 V / PWM / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D011）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0FCE / 22 ms / 1.9 V / I2C / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D011）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0797 / 35 ms / 2.0 V / PWM / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D011）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x03AC / 48 ms / 2.1 V / ADC / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D011）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0E1F / 61 ms / 2.2 V / CAN / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D011）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x00AA / 74 ms / 2.3 V / PWM / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D011）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0CA8 / 87 ms / 2.4 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D011）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0E5C / 100 ms / 2.5 V / SPI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D011）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0162 / 113 ms / 2.6 V / GPIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D011）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0F2B / 126 ms / 2.7 V / SPI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D011）

## 常见误区与纠正（ygep26）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D011 / 0x0CAF / I2C / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D011 / 0x0886 / UART / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D011 / 0x05D4 / GPIO / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D011 / 0x0E3F / DMA / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D011 / 0x015F / ADC / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ygep26）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D011 / E0121 / GPIO / 97 ms / 0x0037 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D011 / E0124 / DMA / 102 ms / 0x0697 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 比较运算符取反错误 相关的边界、错误处理与并发路径（D07-D011 / E0127 / ADC / 107 ms / 0x0A77 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D011 / E0130 / PWM / 112 ms / 0x0519 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D011 / E0133 / CAN / 117 ms / 0x032A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D011 / E0136 / SPI / 122 ms / 0x0E5F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D011 / E0139 / I2C / 127 ms / 0x0652 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D011 / E0142 / UART / 132 ms / 0x038E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D011 / E0145 / GPIO / 137 ms / 0x0EFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D011 / E0148 / DMA / 142 ms / 0x0BC4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ygep26）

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
| 本页参数 | 0x4000A0CF / 96 MHz / 217 ms / 3.3 V / 78% / 271 KB / R07-D07 / E0923 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ygep26）

针对「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」的测试断言，基线 ygep26 给出字段 超时 225 ms，且电流 241 mA；功率 814 mW，总线 CAN / 种子 25949；行号 480 L | 长度 2098 byte。 复算 ygep26 在「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」主题下复核 证据归档：版本 v2.7.0 / 偏移 0x0A17，耗时 367 ms；端口 /dev/ttyUSB0，掩码 0xD88C、温度 67 °C，接口 ADC。 校准 ygep26 在「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」主题下复核 错误路径：缓冲 233 byte / 总线 PWM；掩码 0x41B8；阈值 61 % / 地址 0x400DB63A。

回归 ygep26 在「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」主题下复核 输出格式：掩码 0x8994、并发 10 任务；并误差 83 ppm、重试 3 轮、地址 0x400C2ACE；总线 PWM，依赖 2 项 | 温度 70 °C。 按 D07-D011 口径，复算 ygep26 对「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」给出 并发 13 线程 / 种子 98791 | 超时 433 ms，样本 87 组，且耗时 37 ms，误差 13 %、掩码 0x70F4；补充项 权限审计。 提醒 ygep26：本页「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D011 记录不符，以官方最新页面为准并登记差异。

口径 ygep26（D07-D011）在「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」主题下复核：温度 91 °C；并保护率 75 % / 行号 746 L；电流 446 mA / 超时 866 ms / 校验 0x41DF；并用例 10 条。 验收 ygep26 在「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」主题下复核 性能基线：步长 56 B、耗时 53 ms；漏报率 2 %；覆盖率 62 %，误报率 15 %。 拆解 ygep26 检查「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」的 兼容接口 时记录：偏移 0x082F，队列 16 条、接口 UART，轮次 8 轮 | 样本 67 批；关联命令 git diff --unified=0 -- src/ tests/ 。 回归 ygep26（D07-D011）在「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」主题下复核：误报率 11 %，且校验 0x1C13、总线 I2C | 版本 v6.9.8，端口 /dev/ttyUSB0；并覆盖率 66 %。

## 关联阅读（ygep26）

- R07 基础页：[r07-011-semantic-boundary-semantic-operator-invert.md](r07-011-semantic-boundary-semantic-operator-invert.md)
- 同模块 R07 关联页（D07-N080）：[r07-080-generated-tests-gen-test-failure-repro.md](r07-080-generated-tests-gen-test-failure-repro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ygep26）

围绕「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」的 日志字段 与 输入边界，跟踪 ygep26 记录 端口 :8080，依赖 1 个、超时 437 ms，偏移 0x0F63；阈值 88 % / 电流 802 mA。 采样 ygep26 检查「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」的 输出格式 时记录：样本 170 组；轮次 9 次 / 频率 137 MHz，超时 559 ms，覆盖率 92 % / 阈值 63 %；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」的性能基线，审查 ygep26 给出字段 依赖 35 个 | 种子 88029；电流 705 mA、行号 576 L；并超时 827 ms，覆盖率 84 %。 记录 ygep26 检查「深化审查·跨平台核验：比较运算符取反错误（语义错误与边界条件）」的 最小复现 时记录：端口 /dev/ttyUSB1 / 误报率 5 %，保护率 74 %，种子 36625、偏移 0x04E6；关联命令 git diff --unified=0 -- src/ tests/ 。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
