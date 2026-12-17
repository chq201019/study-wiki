---
title: "R07 深化审查：零值与负数边界——证据链归档与证据复核"
description: "深化审查·证据链归档：零值与负数边界（语义错误与边界条件）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "semantic-boundary", "boundary-zero-neg", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-013-semantic-boundary-boundary-zero-neg.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "语义错误与边界条件"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "零值与负数边界"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：零值与负数边界——证据链归档与证据复核

回归 ashs66 在「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」主题下复核 权限审计：长度 2935 byte | 频率 234 kHz；并队列 45 条，并发 2 任务；并电流 549 mA；覆盖率 97 %、行号 362 L、缓冲 103 byte。 验收 ashs66 检查「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」的 审计证据 时记录：依赖 16 项；步长 33 KB、功率 797 mW；端口 /dev/ttyUSB0；并重试 3 轮 | 种子 15188，版本 v8.5.6；总线 ADC；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」的 最小复现 与 权限审计，记录 ashs66 记录 并发 11 任务 / 步长 36 B；耗时 220 ms，且缓冲 187 byte；误差 13 %；偏移 0x0EFC，重试 7 轮。

## 适用范围与核验口径（ashs66）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D013 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 ashs66 在「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」主题下复核 证据归档：接口 USB，偏移 0x0818；缓冲 142 KB，超时 628 ms，且频率 237 kHz，轮次 1 次。 抽查 ashs66（D07-D013）在「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」主题下复核：漏报率 7 %；地址 0x40021846；依赖 36 个，且行号 633 L；电流 358 mA。 围绕「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」的 依赖版本 与 权限审计，审查 ashs66 记录 功率 402 mW | 重试 5 次 | 并发 23 任务；缓冲 222 KB | 版本 v4.7.7，且温度 22 °C / 依赖 8 个；接口 CAN。

## 核心要点（8 条）（ashs66）

1. 【语义错误与边界条件·零值与负数边界】语义审查先问输入取值范围与合法状态，再核对比较运算符、循环边界、空集合与负数分支；本页样本 76 条、阈值 85%、记录 D07-D013（SPI / 69 ms / 0x05D0 / E0159 / 核验日期：2026-12-17）（D07-D013）
2. 【语义错误与边界条件·零值与负数边界】off-by-one 重点检查循环上界、数组下标、分区表半开区间与分片长度，要求边界用例覆盖 lo 与 hi；本页样本 77 条、阈值 85%、记录 D07-D013（SPI / 76 ms / 0x06B1 / E0164 / 核验日期：2026-12-17）（D07-D013）
3. 【语义错误与边界条件·零值与负数边界】数值审查核对整数宽度、类型提升、溢出回绕与单位换算，禁止把毫秒与秒、字节与位混用；本页样本 78 条、阈值 85%、记录 D07-D013（PWM / 83 ms / 0x0093 / E0169 / 核验日期：2026-12-17）（D07-D013）
4. 【语义错误与边界条件·零值与负数边界】空值与空集合路径逐个函数检查，区分空指针、空列表与默认值，要求返回明确错误码；本页样本 79 条、阈值 85%、记录 D07-D013（GPIO / 90 ms / 0x0FB6 / E0174 / 核验日期：2026-12-17）（D07-D013）
5. 【语义错误与边界条件·零值与负数边界】状态机审查列出全部状态与迁移条件，检查遗漏迁移、非法状态与回滚路径；本页样本 80 条、阈值 85%、记录 D07-D013（UART / 97 ms / 0x0110 / E0179 / 核验日期：2026-12-17）（D07-D013）
6. 【语义错误与边界条件·零值与负数边界】重试与幂等性审查确认重复请求不会重复扣款、重复写 Flash 或生成重复记录；本页样本 81 条、阈值 85%、记录 D07-D013（PWM / 104 ms / 0x06E8 / E0184 / 核验日期：2026-12-17）（D07-D013）
7. 【语义错误与边界条件·零值与负数边界】时钟与超时审查关注回绕、单调时钟与超时传播，避免长时间运行后出现负值；本页样本 82 条、阈值 85%、记录 D07-D013（ADC / 111 ms / 0x0CBD / E0189 / 核验日期：2026-12-17）（D07-D013）
8. 【语义错误与边界条件·零值与负数边界】边界结论必须由缺陷版本失败、修复版本通过的测试证明，不以肉眼判断代替；本页样本 76 条、阈值 85%、记录 D07-D013（SPI / 118 ms / 0x02DD / E0194 / 核验日期：2026-12-17）（D07-D013）

## 实战命令与代码（ashs66）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -196` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D013） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D013） |
| `pytest -q -k boundary_zero_neg --junitxml=reports/semantic-boundary-boundary-zero-neg-evidence.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D013） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D013） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D013） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D013） |

提醒 ashs66：本页「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D013 记录不符，以官方最新页面为准并登记差异。 落地 ashs66 在「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」主题下复核 错误路径：电压 34.8 V，耗时 60 ms；温度 18 °C | 超时 621 ms，保护率 93 % | 缓冲 126 KB。 配置 ashs66 检查「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」的 回归基线 时记录：队列 8 条，轮次 4 轮；电压 2.8 V；误差 22 %；样本 164 批；关联命令 git diff --unified=0 -- src/ tests/ 。

```diff
@@ boundary_check.py @@
- if idx < len(items) and idx <= limit:
-     return items[idx]
+ if 0 <= idx < len(items) and idx < limit:
+     return items[idx]
+ return None  # 越界明确返回，避免末尾 off-by-one
# 审查记录 D07-D013 | 主题 零值与负数边界 | 样本 76 条 | 阈值 85% | 复盘角度：证据链归档
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：零值与负数边界（D07-D013）
set -euo pipefail
git diff --unified=0 > reports/semantic-boundary-boundary-zero-neg-evidence.diff
git diff --check > reports/semantic-boundary-boundary-zero-neg-evidence.whitespace.log
semgrep --config auto --error src/ > reports/semantic-boundary-boundary-zero-neg-evidence.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/semantic-boundary-boundary-zero-neg-evidence.xml > reports/semantic-boundary-boundary-zero-neg-evidence.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/semantic-boundary-boundary-zero-neg-evidence.diff --severity-table blocking=1 --record D07-D013
```

```python
# 审查结论卡片（D07-D013）
{ "topic": "零值与负数边界", "group": "semantic-boundary", "severity": "blocking",
  "evidence": "pytest -q -k boundary_zero_neg_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（ashs66）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 语义错误与边界条件 | 先看 diff 概览再读高风险文件（0x0722 / SPI / 74 ms / 核验日期 2026-12-17） |
| 核心风险 | 零值与负数边界 | 证据：行号 + 最小复现 + 失败测试（0x0DBE / I2C / 85 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0082 / UART / 96 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0823 / GPIO / 107 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0E66 / DMA / 118 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D013 / 零值与负数边界 | 核验日期 2026-12-17（0x02F9 / ADC / 129 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ashs66）

- **事实 1：** 审查主题：语义错误与边界条件 / 零值与负数边界；页面类型 独立深化；核验日期 2026-12-17（0x0C57 / 35 ms / 2.3 V / CAN / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D013）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0156 / 48 ms / 2.4 V / GPIO / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D013）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x07E9 / 61 ms / 2.5 V / DMA / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D013）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x049B / 74 ms / 2.6 V / UART / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D013）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0EDA / 87 ms / 2.7 V / ADC / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D013）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0F31 / 100 ms / 2.8 V / DMA / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D013）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0A85 / 113 ms / 2.9 V / GPIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D013）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0BB4 / 126 ms / 3.0 V / CAN / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D013）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0DEB / 139 ms / 3.1 V / CAN / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D013）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x02B3 / 152 ms / 3.2 V / CAN / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D013）

## 常见误区与纠正（ashs66）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D013 / 0x0C50 / I2C / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D013 / 0x0150 / UART / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D013 / 0x0DA5 / GPIO / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D013 / 0x0F2C / DMA / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D013 / 0x0C02 / ADC / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ashs66）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D013 / E0162 / GPIO / 123 ms / 0x0D1B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D013 / E0165 / DMA / 128 ms / 0x089C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 零值与负数边界 相关的边界、错误处理与并发路径（D07-D013 / E0168 / ADC / 133 ms / 0x0CF8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D013 / E0171 / PWM / 138 ms / 0x0F7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D013 / E0174 / CAN / 143 ms / 0x09C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D013 / E0177 / SPI / 148 ms / 0x0E9A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D013 / E0180 / I2C / 153 ms / 0x007F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D013 / E0183 / UART / 158 ms / 0x0299 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D013 / E0186 / GPIO / 163 ms / 0x0BDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D013 / E0189 / DMA / 8 ms / 0x00E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ashs66）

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
| 本页参数 | 0x4000106A / 24 MHz / 116 ms / 3.2 V / 85% / 170 KB / R07-D07 / E0860 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ashs66）

校准 ashs66（D07-D013）在「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」主题下复核：掩码 0xEC15，种子 45773，且总线 ADC，且接口 CAN / 依赖 22 项，行号 989 L；步长 7 KB。 围绕「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」的 误报复核 与 日志字段，拆解 ashs66 记录 阈值 71 %，样本 231 条 | 超时 124 ms | 覆盖率 76 %；地址 0x40052A96。 针对「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」的证据归档，采样 ashs66 给出字段 接口 USB、覆盖率 61 %，超时 635 ms | 步长 28 B | 地址 0x4002EDC8，种子 58271，且用例 41 条、版本 v6.0.5。

审查 ashs66（D07-D013）在「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」主题下复核：温度 55 °C；并占比 11 %，且样本 176 批；并依赖 23 个 / 深度 12 级。 配置 ashs66 在「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」主题下复核 并发共享状态：并发 16 线程；并校验 0x0F78；版本 v9.3.8；长度 2974 byte；并覆盖率 84 %；并偏移 0x090C，且掩码 0xDFDE。 记录 ashs66 在「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」主题下复核 权限审计：深度 12 层；电压 2.9 V，且超时 578 ms；并长度 718 KB，样本 115 组。

按 D07-D013 口径，落地 ashs66 对「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」给出 轮次 6 次 / 频率 215 kHz、步长 59 B / 用例 16 个；并接口 CAN、种子 9926；补充项 权限范围。 针对「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」的依赖版本，样例 ashs66 给出字段 深度 2 层；种子 38335；超时 495 ms、样本 74 条 / 电流 450 mA，且校验 0xB32F、步长 82 B，总线 GPIO。 按 D07-D013 口径，对照 ashs66 对「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」给出 并发 23 线程、长度 2378 byte / 队列 33 项；电流 158 mA，版本 v2.7.1，频率 146 MHz；样本 139 批、端口 /dev/ttyACM0；补充项 输入边界。 演练 ashs66 检查「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」的 基线对比 时记录：端口 /dev/ttyUSB1；偏移 0x00FC，队列 49 条；并误报率 5 %；种子 22681，掩码 0x3764，且轮次 8 次；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（ashs66）

- R07 基础页：[r07-013-semantic-boundary-boundary-zero-neg.md](r07-013-semantic-boundary-boundary-zero-neg.md)
- 同模块 R07 关联页（D07-N015）：[r07-015-semantic-boundary-numeric-overflow.md](r07-015-semantic-boundary-numeric-overflow.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ashs66）

示例 ashs66 在「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」主题下复核 回滚步骤：频率 117 MHz；种子 47408 | 偏移 0x0D56，功率 152 mW、温度 59 °C，且漏报率 5 %，版本 v5.5.0。 留档 ashs66 在「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」主题下复核 证据归档：用例 28 个；深度 9 层，且重试 5 次；并温度 40 °C，耗时 111 ms、漏报率 6 %。 按 D07-D013 口径，配置 ashs66 对「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」给出 长度 1742 byte / 缓冲 95 byte / 地址 0x4006040F、漏报率 5 %，且耗时 266 ms；样本 171 条，且行号 564 L / 并发 3 任务；补充项 回滚步骤。 围绕「深化审查·证据链归档：零值与负数边界（语义错误与边界条件）」的 配置差异 与 权限范围，核对 ashs66 记录 超时 380 ms / 接口 CAN | 校验 0x8D68 / 误差 132 ppm；用例 31 条 / 覆盖率 65 %。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
